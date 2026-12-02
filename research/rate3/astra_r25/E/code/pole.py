import csv
import ctypes
import math
import os
from pathlib import Path
import struct
import subprocess
import sys
import tempfile

sys.dont_write_bytecode = True
for variable in ('OMP_NUM_THREADS', 'OMP_THREAD_LIMIT', 'OPENBLAS_NUM_THREADS',
                 'MKL_NUM_THREADS', 'VECLIB_MAXIMUM_THREADS', 'NUMEXPR_NUM_THREADS'):
    os.environ[variable] = '1'

import numpy as np
import mpmath as mp

HERE = Path(__file__).resolve().parent
RATE = HERE.parents[1] / 'research' / 'rate3'
DATA = HERE.parent / 'data'
R22 = RATE / 'astra_r22'
R24C = RATE / 'astra_r24' / 'C'
sys.path[:0] = [str(R22 / 'code'), str(R24C / 'code')]
import latitude
import cap_slabs
import spectral

TAG = '[NUMERICAL]'
OMP = ['-Xpreprocessor', '-fopenmp', '-I/opt/homebrew/opt/libomp/include',
       '-L/opt/homebrew/opt/libomp/lib', '-lomp']


def stored_latitudes():
    result = {}
    for name in ('latitude.csv', 'latitude_high.csv'):
        with (R22 / 'data' / name).open() as file:
            for row in csv.DictReader(file):
                t, a, b = map(int, (row['t'], row['k_num'], row['k_den']))
                result[t, a, b] = [float(row[x]) for x in ('J', 'U', 'D')]
    return result


def small_latitudes(build, table, direct):
    lat = build / 'lat'
    diag = build / 'diag.dylib'
    subprocess.run(['clang', '-O3', *OMP, R22 / 'code' / 'latitude.c', '-o', lat],
                   check=True, timeout=60)
    subprocess.run(['clang', '-O3', '-dynamiclib', R24C / 'code' / 'cap_moments.c',
                    '-o', diag], check=True, timeout=60)
    library = ctypes.CDLL(str(diag))
    dp = cap_slabs.DOUBLE_POINTER
    library.cap_diagonal.argtypes = [ctypes.c_int, ctypes.c_int, dp, dp, dp]
    for t in range(3, 17):
        J = math.exp2(4*t/11)
        degree = 2 * math.ceil(8*J)
        grid = 1 << math.ceil(math.log2(16*degree))
        raw = subprocess.check_output([lat, str(t), str(grid)], timeout=120)
        for row in latitude.transform(t, grid, raw):
            key = tuple(map(int, row[:3]))
            values = list(map(float, row[3:6]))
            if key in table:
                assert np.allclose(table[key], values, rtol=1e-11, atol=1e-11)
            table[key] = values
        count, levels = struct.unpack_from('QQ', raw)
        assert count == 6*((2 << t)-1) and levels > 0
        first, second = np.frombuffer(raw, dtype=np.float64, offset=16).reshape(2,grid+1)
        row = cap_slabs.summarize(t, 0, J, degree, grid, first, second, library)
        direct[t] = list(row[8:13])


def normalized_moments(build):
    exe = build / 'spectral'
    subprocess.run(['clang', '-O3', '-fno-modules', *OMP, '-framework', 'Accelerate',
                    '-Wno-deprecated-declarations', R22 / 'code' / 'spectral.c', '-o', exe],
                   check=True, timeout=60)
    degrees = range(2, 2049, 2)
    raw = subprocess.check_output([exe, '40', str(len(degrees))],
                                  input=''.join(f'{d}\n' for d in degrees),
                                  text=True, timeout=1800)
    return np.asarray(sorted([list(map(float, row.split(',')))
                              for row in raw.splitlines()]))


def sharp_table(table):
    with (DATA / 'pole_pc.csv').open('w') as file:
        writer = csv.writer(file, lineterminator='\n')
        writer.writerow(('tag','t','k_num','k_den','J','energy_over_NJ','diagonal_over_NJ',
                         'signed_shift_sum_over_36NJ'))
        for (t, a, b), (cut, u, d) in sorted(table.items()):
            if (a,b) in ((1,3),(2,5)) and cut >= 2:
                writer.writerow([TAG,t,a,b,cut,u,d,u-d])


def smooth_bounds(t, buckets, qspec):
    N = 1 << t
    J = math.exp2(4*t/11)
    W = J**4
    d = 2 * max(1024, math.ceil(8*J))
    mult = cap_slabs.cap_power(1/J, d)[2::2]
    degrees = 2*np.arange(1,len(mult)+1)
    energies = (2*qspec[:,0]+1)*qspec[:,t+1]**2 * N
    known = np.cumsum(energies)
    previous_n = len(known)
    weighted = np.dot(energies, mult[:previous_n])
    previous_e = known[-1]
    diagonal_lower = 0.
    previous_dn, previous_diag = 0, 0.
    for cut, u, diag in buckets:
        n = int(cut) // 2
        energy, diagonal = (N*cut*u, N*cut*diag)
        if n <= len(known):
            value = known[n-1] if n else 0.
            assert abs(energy-value) < 2e-8*(N+abs(value))
        elif n > previous_n:
            diff = energy-previous_e
            assert diff > 0
            weighted += diff*np.max(mult[previous_n:n])
            previous_e, previous_n = energy,n
        if n > previous_dn:
            diag_inc = diagonal-previous_diag
            assert diag_inc >= -2e-8*N
            diagonal_lower += diag_inc*np.min(mult[previous_dn:n])
            previous_diag, previous_dn = diagonal,n
    assert len(mult) >= previous_n
    omitted = (t+1)**2*N*np.dot(2*degrees[previous_n:]+1, mult[previous_n:])
    tail = (t+1)**2 * N * (2*J)**16 / (7*d**14)
    upper = weighted + omitted + tail
    return [J, d, 2*previous_n, (2*N-1)**2/W, weighted/W, omitted/W,
            tail/W, upper/W, diagonal_lower/W, (upper-diagonal_lower)/W]


def latitude_ideal(build):
    libpath = build / 'ideal.dylib'
    source = r'''
#include "fibre_sample.c"

uint64_t latitude_ideal(int a,int b) {
    return norm_count((quad){a,b});
}

int latitude_primes(int a,int b,uint64_t *q,int *orders) {
    uint64_t n=llabs((int64_t)a*a-2LL*b*b);
    uint64_t g=gcd64(llabs(a),llabs(b));
    n_factor_t factors;
    n_factor(&factors,n,1);
    int k=0;
    for (int i=0;i<factors.num;i++) {
        uint64_t p=factors.p[i];
        int e=factors.exp[i];
        if (p==2) continue;
        if (p%8==1 || p%8==7) {
            int v=0;
            while (g%p==0) {g/=p; ++v;}
            if (v) {q[k]=p; orders[k++]=v;}
            if (e>v) {q[k]=p; orders[k++]=e-v;}
        } else {
            q[k]=p*p; orders[k++]=e/2;
        }
    }
    return k;
}
'''
    subprocess.run(['clang', '-O3', '-fblocks', '-dynamiclib', '-fno-modules',
                    '-I', R22 / 'code', '-I/opt/homebrew/include', '-L/opt/homebrew/lib',
                    '-lflint', '-x', 'c', '-', '-o', libpath], input=source,
                   text=True, check=True, timeout=60)
    ideal = ctypes.CDLL(str(libpath)).latitude_ideal
    ideal.argtypes, ideal.restype = [ctypes.c_int, ctypes.c_int], ctypes.c_uint64
    return ideal


def density_coefficients(limit):
    coef = np.ones(limit+1,dtype=np.int64)
    coef[0::2] = 0
    sieve = [True]*(limit+1)
    for p in range(3,limit+1,2):
        if not sieve[p]:
            continue
        for n in range(p*p,limit+1,2*p):
            sieve[n] = False
        for n in range(p,limit+1,2*p):
            m, k = n, 0
            while m%p == 0:
                m //= p
                k += 1
            if p%8 in (1,7):
                coef[n] *= 4*k*(-1 if p%4==3 and k%2 else 1)
            else:
                coef[n] *= 0 if k%2 else 2
    return np.cumsum(coef[1:] / np.arange(1,limit+1))


def truncated_sum(prime_factors, limit):
    terms = [(1,1)]
    for norm,order in prime_factors:
        previous = terms.copy()
        power = 1
        for _ in range(order):
            power *= norm
            if power>limit:
                break
            chi = 1 if power%4==1 else -1
            terms.extend((n*power,v*chi) for n,v in previous if n*power<=limit)
    return sum(v for n,v in terms)


def pole_caps(build):
    ideal = latitude_ideal(build)
    extract = ctypes.CDLL(str(build/'ideal.dylib')).latitude_primes
    extract.argtypes = [ctypes.c_int,ctypes.c_int,ctypes.POINTER(ctypes.c_uint64),
                        ctypes.POINTER(ctypes.c_int)]
    extract.restype = ctypes.c_int
    norms, orders = (ctypes.c_uint64*64)(), (ctypes.c_int*64)()
    def prime_factors(a,b):
        n = extract(a,b,norms,orders)
        return [(norms[k],orders[k]) for k in range(n)]
    density = density_coefficients(1+int(math.exp2(160/11)))
    band = []
    scale = 1 << 96
    points = {tuple((sign*(i==axis),0) for i in range(3))
              for axis in range(3) for sign in (-1,1)}
    small = {}
    for t in range(13):
        assert len(points) == 12*(1<<t)-6
        if t >= 3:
            small[t] = np.array([(p[2][0]+math.sqrt(2)*p[2][1])/math.exp2(t/2)
                                 for p in points])
        if t < 12:
            points = ({tuple((2*b,a) for a,b in p) for p in points}
                      | {spectral.move(p, axis) for p in points for axis in range(3)})
    with (DATA / 'pole_caps.csv').open('w') as file, mp.workdps(80):
        writer = csv.writer(file, lineterminator='\n')
        writer.writerow(('tag','t','k_num','k_den','J','north_latitudes','north_states',
                         'sphere_area_fraction_times_cardinality','count_over_J'))
        for t in range(3,41):
            h = 1 << ((t+1)//2)
            ks = ((4,11),(5,13),(2,5))
            js = [mp.power(2,mp.mpf(t*a)/b) for a,b in ks]
            widths = [2*h*mp.sin(1/(2*j))**2 for j in js]
            assert max(widths) < 1
            thresholds = [int(mp.floor(v*scale)) for v in widths]
            counts = [1]*len(ks)
            lowmass, boxsize = 0, 1
            limit = int(mp.floor(js[0]))
            levels = [1]*len(ks)
            for b in range(1, math.isqrt(h*h//2)+1):
                # m=A-b sqrt(2), 0<m<1, 0<m'<=2h.
                two_b2 = 2*b*b
                a = math.isqrt(two_b2) + 1
                if (t%2 and a%2) or (2*h-a)**2 < two_b2:
                    continue
                def inside(bound):
                    return ((a << 96)-bound)**2 <= two_b2 << 192
                if not inside(thresholds[0]+1):
                    continue
                factor = 8-4*((b if t%2 else h-a)%2)
                w = factor * ideal(a,b)*ideal(2*h-a,b)
                assert inside(thresholds[0])
                lowmass += 2*factor*truncated_sum(prime_factors(a,b)+prime_factors(2*h-a,b),limit)
                boxsize += 1
                for i,bound in enumerate(thresholds):
                    yes = inside(bound)
                    assert yes == inside(bound+1)
                    if yes:
                        counts[i] += w
                        levels[i] += int(w>0)
            for j,width,(ka,kb),n,levels_n in zip(js,widths,ks,counts,levels):
                if t in small:
                    assert np.sum(small[t] >= float(1-width/h)) == n
                mean = (12*(1<<t)-6)*width/(2*h)
                writer.writerow([TAG,t,ka,kb,float(j),levels_n,n,float(mean),float(n/j)])
            area = (2 << t)*widths[0]/h
            cd = density[limit-1]
            model = 12/math.sqrt(8) * cd * float(area)
            band.append((TAG,t,limit,boxsize,float(area),cd,model,lowmass,counts[0]-lowmass,
                         (lowmass-model)/(js[0]*math.log(2*limit)*math.log(2*(1<<t)))))
    with (DATA/'pole_band.csv').open('w') as file:
        writer = csv.writer(file, lineterminator='\n')
        writer.writerow(('tag','t','D_floor','box_levels','area','C_D','density_mass',
                         'small_divisor_mass','residual_mass','rectangle_error_over_DlogDlogN'))
        for row in band:
            writer.writerow([*row[:-1],float(row[-1])])


def ideal_classes(limit):
    # I=c(d,r+sqrt(2)), N(I)=c^2*d; r^2=2 mod d.
    for c in range(1, math.isqrt(limit)+1, 2):
        for d in range(1, limit//(c*c)+1, 2):
            for r in range(d):
                if (r*r-2)%d == 0:
                    yield c, d, r, 1 if d%4 == 1 else -1


def box_rows(t):
    N = 1 << t
    a_rows, b_rows = [], []
    for b in range(math.isqrt(N//2) + 1):
        top = max(0, int(math.sqrt(N)-math.sqrt(2)*b))
        def in_box(a):
            diff = N-a*a-2*b*b
            return diff >= 0 and diff*diff >= 8*a*a*b*b
        while in_box(top+1):
            top += 1
        while not in_box(top):
            top -= 1
        if b:
            a = np.arange(-top,top+1)
        else:
            a = np.arange(0,top+1)
        a_rows.append(a)
        b_rows.append(np.full(len(a),b))
    return np.concatenate(a_rows), np.concatenate(b_rows)


def smooth_divisor(t, weights, u, qspec, J, W):
    degree = min(2048, 2*math.ceil(8*J))
    grid = 1 << math.ceil(math.log2(16*degree))
    masses = np.zeros(grid+1)
    den = [(-1)**(13-i)*math.factorial(i)*math.factorial(13-i) for i in range(14)]
    for start in range(0,len(u),32768):
        stop = min(len(u),start+32768)
        pos = np.arccos(np.clip(np.abs(u[start:stop]),0.,1.)) * (2*grid/np.pi)
        lo = np.floor(pos).astype(np.int64)-6
        v = pos-lo
        left = [np.ones(len(v))]
        for i in range(13):
            left.append(left[-1]*(v-i))
        right = np.ones(len(v))
        for i in reversed(range(14)):
            loc = np.abs(lo+i)
            loc = np.minimum(2*grid-loc,loc)
            mass = left[i]*right*weights[start:stop]/(6*den[i])
            masses += np.bincount(loc, weights=mass, minlength=grid+1)
            right *= v-i
    cosines = cap_slabs.fft_moments(masses)[:degree//2+1]
    cosines -= (weights.sum()/6)/(1.-4*np.arange(len(cosines))**2)
    alpha = np.ones(degree+1)
    alpha[1:] = np.cumprod(1-0.5/np.arange(1,degree+1))
    pj = []
    for j in range(2,degree+1,2):
        k = j//2
        pj.append(2*np.dot(alpha[:k]*alpha[j:k:-1],cosines[k:0:-1])+alpha[k]**2*cosines[0])
    j = np.arange(2,degree+1,2)
    fj = qspec[:len(j),t+1]*math.sqrt(1<<t)
    pj = np.asarray(pj)
    tj = fj-pj
    factor = (2*j+1)*cap_slabs.cap_power(1/J,degree)[2::2]/W
    tail = (2*J)**16/(7*degree**14*W)
    variation = np.abs(weights).sum()/6
    return (degree,np.dot(factor,pj*pj),np.dot(factor,tj*tj),np.dot(factor,2*pj*tj),
            np.dot(factor,fj*fj),tail*variation**2,tail*(variation+(1+t)*math.sqrt(1<<t))**2,
            np.dot((2*j[j<=J]+1),pj[j<=J]**2)/W)


def short_divisor_table(qspec):
    with (DATA/'pole_band.csv').open() as file:
        band = {int(r['t']):int(r['small_divisor_mass']) for r in csv.DictReader(file)}
    with (DATA / 'pole_divisors.csv').open('w') as file:
        writer = csv.writer(file, lineterminator='\n')
        writer.writerow(('tag','t','J','W','small_ideal_classes','truncated_mass',
                         'residual_mass','truncated_energy_over_W','residual_energy_over_W',
                         'cross_over_W','total_energy_over_W','smooth_degree','smooth_truncated_over_W',
                         'smooth_residual_over_W','smooth_cross_over_W','smooth_total_over_W',
                         'truncated_tail_bound_over_W','residual_tail_bound_over_W'))
        for t in range(3,21):
            N = 1 << t
            J = math.exp2(4*t/11)
            W = J**4
            a, b = box_rows(t)
            big_a, big_b = N-a*a-2*b*b, -2*a*b
            ideals = list(ideal_classes(int(J)))
            partial = np.zeros(len(a),dtype=np.int64)
            for c,d,r,chi in ideals:
                partial += chi*((big_b%c==0) & ((big_a-r*big_b)%(c*d)==0))
            polar = (big_a==0) & (big_b==0)
            assert polar.sum() == 1
            twop = (16-8*(a%2))*partial
            twop[polar] = 0
            # One representative of {w,-w}; w=0 occurs once.
            weights = (2-((a==0)&(b==0))) * twop
            u = (a+np.sqrt(2)*b) / math.sqrt(N)
            assert twop[np.abs(u) >= math.cos(1/J)].sum() == band[t]
            pol, prev = np.ones(len(a)), u.copy()
            es = er = cross = full = 0.
            for j in range(2,int(J)+1):
                pol,prev = prev,((2*j-1)*u*prev-(j-1)*pol)/j
                if j%2:
                    continue
                pj = weights @ prev / 6
                fj = math.sqrt(N) * qspec[j//2-1,t+1]
                tj = fj-pj
                es += (2*j+1)*pj*pj/W
                er += (2*j+1)*tj*tj/W
                cross += 2*(2*j+1)*pj*tj/W
                full += (2*j+1)*fj*fj/W
            assert abs(es+er+cross-full) < 1e-11*(1+es+er)
            mass = int(weights.sum())
            *smooth, check_sharp = smooth_divisor(t, weights, u, qspec, J, W)
            assert abs(es-check_sharp) < 1e-8*(1+es)
            writer.writerow((TAG,t,J,W,len(ideals),mass,12*N-6-mass,es,er,cross,full,*smooth))


def main():
    table = stored_latitudes()
    direct = {}
    with (R24C / 'data' / 'cap_slabs.csv').open() as file:
        for row in csv.DictReader(file):
            if int(row['axis']) == 0:
                direct[int(row['t'])] = [float(row[k]) for k in
                    ('smooth_trunc_over_W','equal_trunc_over_W','unequal_centered_trunc_over_W',
                     'smooth_tail_bound_over_W','equal_tail_bound_over_W')]
    with tempfile.TemporaryDirectory(dir=HERE) as build:
        build = Path(build)
        os.environ['TMPDIR'] = os.environ['CLANG_MODULE_CACHE_PATH'] = str(build)
        small_latitudes(build, table, direct)
        moments = normalized_moments(build)
        pole_caps(build)
    np.testing.assert_array_equal(moments[:,0], np.arange(2, 2049, 2))
    sharp_table(table)
    short_divisor_table(moments)
    with (DATA / 'pole_r3.csv').open('w') as file:
        writer = csv.writer(file, lineterminator='\n')
        writer.writerow(('tag','t','J','d','last_known_degree','main_over_W',
                         'known_upper_over_W','finite_tail_over_W','tail_over_W',
                         'full_centered_upper_over_W','diag_lower_over_W',
                         'unequal_centered_upper_over_W'))
        for t in range(3,41):
            bounds = smooth_bounds(t, sorted(table[t,a,b] for a,b in latitude.curves), moments)
            if t in direct:
                smooth,diag,unequal,s_tail,d_tail = direct[t]
                assert smooth <= bounds[-3] + 1e-7
                assert diag + d_tail >= bounds[-2] - 1e-7
                assert unequal - d_tail <= bounds[-1] + 1e-7
            writer.writerow([TAG,t,*bounds])
    with (DATA / 'pole_r3_direct.csv').open('w') as file:
        writer = csv.writer(file, lineterminator='\n')
        writer.writerow(('tag','t','smooth_trunc_over_W','equal_trunc_over_W',
                         'unequal_centered_trunc_over_W','smooth_tail_over_W','equal_tail_over_W'))
        for t, values in sorted(direct.items()):
            writer.writerow([TAG,t,*values])


if __name__ == '__main__':
    main()
