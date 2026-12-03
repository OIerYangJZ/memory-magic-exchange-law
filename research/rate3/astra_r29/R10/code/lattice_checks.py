import os
for runtime in ("OPENBLAS_NUM_THREADS", "OMP_NUM_THREADS", "MKL_NUM_THREADS",
                "VECLIB_MAXIMUM_THREADS", "BLIS_NUM_THREADS", "NUMEXPR_NUM_THREADS"):
    os.environ[runtime] = "1"

from collections import defaultdict
from fractions import Fraction as F
from itertools import product
from math import atan, atan2, ceil, cos, floor, gcd, isqrt, log2, pi, sin, sqrt
import json
import numpy as np


ROOT = sqrt(2)
UNIT = 1+ROOT


def frame(theta, p, r):
    return cos(theta)*p+sin(theta)*r, -sin(theta)*p+cos(theta)*r


def first_scale(p, r, theta, radial, tangent, transverse):
    q,s = frame(theta,p,r)
    return transverse*np.eye(4)+(radial-transverse)*np.outer(q,q)+(tangent-transverse)*np.outer(s,s)


def order_basis(sign):
    t = sign/ROOT
    return np.array([[1,t,t,.5],[0,t,0,.5],[0,0,t,.5],[0,0,0,.5]], dtype=float)


def embedding(first, other):
    return np.block([[first,ROOT*first],[other,-ROOT*other]])


def ellipsoid(matrix, squared_radius):
    triangular = np.linalg.qr(matrix, mode="reduced")[1]
    omega = squared_radius*(1+5e-12)
    dim = triangular.shape[1]
    x = [0]*dim
    result = []

    def visit(i, left):
        if i < 0:
            if next((v for v in x if v), 0) > 0:
                result.append(tuple(x))
            return
        shift = sum(triangular[i,j]*x[j] for j in range(i+1,dim))
        diag = triangular[i,i]
        centre = -shift/diag
        half = sqrt(max(0,left))/abs(diag)
        for value in range(ceil(centre-half-1e-10),floor(centre+half+1e-10)+1):
            x[i] = value
            rem = left-(diag*value+shift)**2
            if rem >= -1e-10*max(1,omega):
                visit(i-1,rem)

    visit(dim-1,omega)
    return result


def insert(row, pivots):
    v = list(row)
    for j in sorted(pivots):
        if v[j]:
            p = pivots[j]
            v = [p[j]*a-v[j]*b for a,b in zip(v,p)]
    for j,c in enumerate(v):
        if c:
            d = gcd(*v)
            pivots[j] = [a//d for a in v]
            return True
    return False


def flag(points, sizes, k_rank):
    pivots = {}
    minima = []
    dim = len(points[0])//2
    for i in np.argsort(sizes):
        v = points[i]
        if insert(v,pivots):
            minima.append(float(sizes[i]))
            if k_rank:
                assert insert(tuple(2*b for b in v[dim:])+v[:dim],pivots)
        if len(pivots) == 2*dim:
            return minima
    raise ArithmeticError(len(pivots))


def line_key(v):
    dim = len(v)//2
    a,b = v[:dim],v[dim:]
    i = next(j for j in range(dim) if a[j] or b[j])
    den = a[i]**2-2*b[i]**2
    entries = [x*a[i]-2*y*b[i] for x,y in zip(a,b)]
    entries += [y*a[i]-x*b[i] for x,y in zip(a,b)]
    entries.append(den)
    g = gcd(*entries)*(1 if den>0 else -1)
    return tuple(z//g for z in entries)


def lattice_test(j, name, theta, plus, minus, p, r, determinant_ratio):
    e, b, radius = 2**(-3*j/8), 2**(-186*j/536), 2*2**(j/4)
    a = first_scale(p,r,theta,b*b,b,e)
    first, other = radius*a@plus, radius*minus
    mat = embedding(first,other)
    m = plus.shape[1]
    h_bound = np.max(np.linalg.norm(first,axis=0)*np.linalg.norm(other,axis=0))
    vectors = ellipsoid(mat,4*ROOT*h_bound)
    values = np.array(vectors)@mat.T
    h_vals = np.linalg.norm(values[:,:4],axis=1)*np.linalg.norm(values[:,4:],axis=1)
    l_vals = (values*values).sum(axis=1)
    mu = flag(vectors,h_vals,True)
    lam2 = flag(vectors,l_vals,True)
    real2 = flag(vectors,l_vals,False)
    assert all(2*x-1e-8 <= y <= 2*ROOT*x+1e-8 for x,y in zip(mu,lam2))
    assert all(lam2[i]-1e-8 <= real2[2*i] <= real2[2*i+1]+1e-8
               and real2[2*i+1] <= 2*lam2[i]+1e-8 for i in range(m))
    covol = float(abs(np.prod(np.diag(np.linalg.qr(mat, mode="reduced")[1]))))
    expected = (2*ROOT*radius**2)**m*b**3*(e**2 if m==4 else 1)*determinant_ratio
    assert abs(covol/expected-1) < 1e-8
    return [j, name, theta, len(vectors), float(4*ROOT*h_bound), covol, expected, mu, lam2, real2]


def phase_lines(j,p,r,H):
    e,b,rad = 2**(-3*j/8),2**(-186*j/536),2*2**(j/4)
    first = rad*first_scale(p,r,0,b*b,b*b,e)
    points = ellipsoid(embedding(first,rad*np.eye(4)),2*ROOT*H)
    lines = {}
    for x in points:
        ints,irr = np.array(x[:4]),np.array(x[4:])
        n,n2 = ints+ROOT*irr,ints-ROOT*irr
        v,t = float(n@p),float(n@r)
        perp = n-v*p-t*r
        mult = rad**4*float(n2@n2)
        d2 = mult*(b**4*(v*v+t*t)+e**2*float(perp@perp))
        f2 = mult*(b*b-b**4)*(v*v+t*t)
        if d2 <= H*H*(1+1e-11):
            key = line_key(x)
            if key not in lines or d2 < lines[key][0]:
                lines[key] = (d2,f2,atan2(t,v))
    return list(lines.values())


def frequency(j,plane,p,r,H,L):
    lines = phase_lines(j,p,r,H)
    cuts = {0.0,pi}
    for d2,f2,ang in lines:
        for bound in (L,H):
            if f2 > 0 and 0 < (bound*bound-d2)/f2 < 1:
                width = float(np.arcsin(sqrt((bound*bound-d2)/f2)))
                cuts.update(((ang-width)%pi,(ang+width)%pi))

    def event(x):
        values = [d+f*sin(x-th)**2 for d,f,th in lines]
        return any(y <= L*L*(1+1e-13) for y in values) and sum(y<H*H*(1-1e-13) for y in values) < 2

    ordered = sorted(cuts)
    mass = sum(y-x for x,y in zip(ordered,ordered[1:]) if event((x+y)/2))/pi
    count = ceil(2*pi*2**(186*j/536))
    occupied = sum(event((i+.5)*2*pi/count) for i in range(count))
    return [j,plane,L,H,L/H,len(lines),mass,count,occupied]


def shell(j):
    A,B = (4*2**(j//2),0) if j%2 == 0 else (8*2**(j//2),4*2**(j//2))
    entries = [(a,b,a*a+2*b*b,2*a*b) for a in range(-isqrt(A),isqrt(A)+1)
               for b in range(-isqrt(A//2),isqrt(A//2)+1) if a*a+2*b*b<=A]
    buckets = defaultdict(list)
    for x,y in product(entries,repeat=2):
        if x[2]+y[2]<=A:
            buckets[x[2]+y[2],x[3]+y[3]].append((x[:2],y[:2]))
    points = set()
    for (s,t), pairs in buckets.items():
        for first, last in product(pairs,buckets.get((A-s,B-t),[])):
            z = first+last
            if ((z[1][0]-z[3][0])%2 or (z[2][0]-z[3][0])%2 or
                any((z[0][h]-z[1][h]-z[2][h]+z[3][h])%2 for h in (0,1))):
                continue
            points.add(z)
    return points


def rotate_zeta(z):
    zk = ((-z[3][0],-z[3][1]),z[2],(-z[1][0],-z[1][1]),z[0])
    rows = [(b+d,(a+c)//2) for (a,b),(c,d) in zip(z,zk)]
    assert all((a+c)%2 == 0 for (a,b),(c,d) in zip(z,zk))
    return tuple(rows)


def shell_counts(j, pts):
    rot = {rotate_zeta(z) for z in pts}
    conjugate = {tuple((a-2*b,a-b) if j%2 else (a,-b) for a,b in z) for z in pts}
    assert rot == conjugate == pts
    n = 2**(j//2)*(1 if j%2==0 else 2+ROOT)
    rad = 2*sqrt(n)
    aperture = 2**(-3*j/8)
    p = np.array([2,1,0,0])/sqrt(5)
    r = np.array([0,0,-1,2])/sqrt(5)
    phase_sets = [set() for _ in range(8)]
    plane_count = 0
    central_plane_count = 0
    full_q = 0
    tight = aperture**2*rad**2
    for z in pts:
        x = np.array([a+b*ROOT for a,b in z])
        y = x-(x@p)*p-(x@r)*r
        if y@y <= tight+1e-11:
            ang = (atan2(x@r,x@p)+.037)%(2*pi)
            phase_sets[int(ang/(pi/4))%8].add(z)
        if abs(x@x-rad**2) < 1e-8:
            full_q += 1
        if z[0] == tuple(2*k for k in z[1]) and z[3] == tuple(-2*k for k in z[2]):
            plane_count += 1
        if z[1] == z[2] == (0,0):
            central_plane_count += 1
    mismatches = sum(len({rotate_zeta(z) for z in group} ^ phase_sets[(i+1)%8])
                     for i,group in enumerate(phase_sets))
    bins = [len(group) for group in phase_sets]
    assert mismatches == 0 and len(set(bins)) == 1 and full_q == len(pts)
    return [j,len(pts),len(rot),len(conjugate),plane_count,central_plane_count,sum(bins),bins,mismatches]


def mul(x,y):
    a,b = x
    c,d = y
    return (a*c+2*b*d,a*d+b*c)


def section_curve_counts(j,pts):
    n = 2**(j//2)*(1 if j%2==0 else 2+ROOT)
    radius = sqrt(n)
    aperture = radius**(-1.5)
    phase_length = aperture*radius**(3/22)
    intervals = ceil(2*pi/phase_length)
    offsets = [defaultdict(int) for _ in range(intervals)]
    levels = (1,3,9)
    residues = {m:defaultdict(int) for m in levels}
    for z in pts:
        if z[0] == z[1] and mul(z[1],z[3]) == mul(z[2],z[2]):
            for m in levels:
                residue = tuple((a%m,b%m) for a,b in z)
                residues[m][residue] += 1
        x = [(a+b*ROOT)/(2*radius) for a,b in z]
        perpendicular_squared = ((x[0]-2*x[1])**2+(2*x[2]+x[3])**2)/5
        if perpendicular_squared <= aperture**2+1e-13:
            angle = (atan2(2*x[3]-x[2],2*x[0]+x[1])+.037)%(2*pi)
            offsets[int(angle*intervals/(2*pi))%intervals][z[0]] += 1
    maxima = [max(counts.values(),default=0) for counts in offsets]
    moments = [sum(v**k for v in maxima) for k in (1,2,3,4)]
    classes = [[j,m,len(values),sum(values.values()),max(values.values(),default=0)]
               for m,values in residues.items()]
    return [j,intervals,max(maxima),*moments],classes


def subtract(x,y):
    return x[0]-y[0],x[1]-y[1]


def exact_divide(x,y):
    a,b = x
    c,d = y
    norm = c*c-2*d*d
    s,t = divmod(a*c-2*b*d,norm),divmod(b*c-a*d,norm)
    assert s[1] == t[1] == 0
    return s[0],t[0]


def independent_minor(rows, dim):
    work = [row[:] for row in rows]
    ids = list(range(len(rows)))
    previous = (1,0)
    for j in range(dim):
        i = next((i for i in range(j,len(work)) if work[i][j] != (0,0)), None)
        if i is None:
            return [],(0,0)
        work[i],work[j] = work[j],work[i]
        ids[i],ids[j] = ids[j],ids[i]
        pivot = work[j][j]
        for row in work[j+1:]:
            for k in range(j+1,dim):
                row[k] = exact_divide(subtract(mul(row[k],pivot),mul(row[j],work[j][k])),previous)
        previous = pivot
    return ids[:dim],previous


def packet_determinants(j,pts):
    e,b = 2**(-3*j/8),2**(-186*j/536)
    rad = 2*sqrt(2**(j//2))
    p = np.array([2,1,0,0])/sqrt(5)
    r = np.array([0,0,-1,2])/sqrt(5)
    theta = .19
    node = []
    for z in sorted(pts):
        x = np.array([a+c*ROOT for a,c in z])/rad
        u,v = float(x@p),float(x@r)
        arg = (atan2(v,u)-theta+pi)%(2*pi)-pi
        if abs(arg) <= 3*b and np.linalg.norm(x-u*p-v*r) <= 2*e:
            node.append(z)
    result = []
    for degree in (1,2):
        columns = sorted((s for s in product(range(degree+1),repeat=4)
                          if sum(s)<=degree and s[1]<=1), key=lambda s:(sum(s),s))
        rows = []
        for z in node:
            row = []
            for powers in columns:
                value = (1,0)
                for x,power in zip(z,powers):
                    for _ in range(power):
                        value = mul(value,x)
                row.append(value)
            rows.append(row)
        selected,delta = independent_minor(rows,len(columns))
        norm = abs(delta[0]**2-2*delta[1]**2)
        assert len(selected) == len(columns) and norm > 0
        i_sum = sum(s[1] for s in columns)
        l_sum = sum(s[0] for s in columns)
        a, eta = F(3,8),F(15,536)
        exponent = (F(3,2)-4*a+2*eta)*l_sum+(F(1,2)-a+eta)*i_sum
        h = len(columns)
        # (|U|,|X|,|Y|,|Z|) <= (17 B^2/2,3B,2e,2e), R_+ R_- = 4 sqrt(N).
        log_constant = (h*log2(h)+degree*h*log2(3*sqrt(5))+2*(3*l_sum+i_sum)
                        +l_sum*log2(17/2)+i_sum*log2(3)+2*l_sum)
        finite_bound = float(exponent)+log_constant/j
        assert log2(norm)/j <= finite_bound
        result.append([j,degree,len(node),h,delta[0],delta[1],norm,log2(norm)/j,str(exponent),finite_bound])
    return result


def primitive(m,b):
    while b != (0,0):
        a,c = m
        u,v = b
        norm = u*u-2*v*v
        n1,n2 = a*u-2*c*v,c*u-a*v
        s,t = (2*n1+norm)//(2*norm),(2*n2+norm)//(2*norm)
        m,b = b,(a-s*u-2*t*v,c-s*v-t*u)
    return abs(m[0]**2-2*m[1]**2) == 1


def directions(Q):
    keys = {}
    mcount, primitive_count = 0,0
    for a,c in product(range(Q,2*Q+1),range(-Q,Q+1)):
        if a-ROOT*abs(c)<Q or a+ROOT*abs(c)>2*Q:
            continue
        mcount += 1
        M = a*a-2*c*c
        bx,by = a+2*abs(c),a+abs(c)
        classes = 0
        for u,v in product(range(-bx,bx+1),range(-by,by+1)):
            if 0 <= u*a-2*v*c < M and 0 <= v*a-u*c < M:
                classes += 1
                if primitive((a,c),(u,v)):
                    primitive_count += 1
                    key = line_key((a,u,c,v))
                    keys[key] = atan2(u+ROOT*v,a+ROOT*c)%pi
        assert classes == M
    angles = sorted(keys.values())
    gaps = [b-a for a,b in zip(angles,angles[1:]+[angles[0]+pi])]
    return [Q,mcount,primitive_count,len(keys),min(gaps),Q**4*min(gaps)]


def logsum2(x,y):
    return max(x,y)+log2(1+2**(-abs(x-y)))


def large_model(j):
    # All logarithms in this block use base 2; j is a multiple of 1072.
    h = logsum2(2*(25*j//1072),0)
    unit_power = floor((105*j/536)/log2(UNIT))
    z = -unit_power*log2(UNIT)
    b = -186*j/536
    e = -3*j/8
    rr = 2+j/2
    denom = 2**(2*(25*j//1072))+1
    common = gcd(denom,2**(2+j//2))
    assert denom > 1 and common == 1
    hx = rr+h+(logsum2(4*b,2*b+2*z)-logsum2(0,2*z))/2
    hz = rr+h+2*b+(logsum2(0,2*z)+logsum2(0,-2*z))/2
    return [j,unit_power,h/j,hx/j,hz/j,(rr+e-h)/j,
            (3+2*rr+3*b+2*h)/j,(6+4*rr+3*b+2*e)/j,common]


def main():
    basis = np.eye(4)
    p = np.array([2,1,0,0])/sqrt(5)
    r = np.array([0,0,-1,2])/sqrt(5)
    v = np.column_stack(([2,1,0,0],[0,0,-1,2]))
    op,om = order_basis(1),order_basis(-1)
    modules = [("O4",basis,basis,1),("order",op,om,1/16),
               ("dual",np.linalg.inv(op).T,np.linalg.inv(om).T,16),("V",v,v,25)]
    results, freqs, explicit = [],[],[]
    for j in (6,12):
        for name,up,um,det in modules:
            angles = [0.19,0.19+pi/4,0.19+pi/2]
            group = [lattice_test(j,name,ang,up,um,p,r,det) for ang in angles]
            assert np.allclose(group[0][7],group[2][7], rtol=1e-9)
            assert np.allclose(group[0][8],group[2][8], rtol=1e-9)
            if name in ("order","dual"):
                assert np.allclose(group[0][7],group[1][7],rtol=1e-9)
                assert np.allclose(group[0][8],group[1][8],rtol=1e-9)
            results.extend(group)
        z = UNIT**(-floor(105*j/(536*log2(UNIT))))
        for name,up,um,det in (modules[0],modules[-1]):
            explicit.append(lattice_test(j,name,atan(z),up,um,p,r,det))
        for name,q,s,ratio in (("Hopf",basis[0],basis[3],.91),
                               ("arbitrary",basis[0],(basis[1]+basis[2])/ROOT,.65)):
            H = ratio*4*2**(j*(.5-3/8))
            for ratio2 in (.23,.40,.65):
                freqs.append(frequency(j,name,q,s,H,H*ratio2))
    counts, minors, moments, curves = [], [], [], []
    for j in range(9):
        pts = shell(j)
        counts.append(shell_counts(j,pts))
        section_row,class_rows = section_curve_counts(j,pts)
        moments.append(section_row)
        curves.extend(class_rows)
        if j in (4,8):
            minors.extend(packet_determinants(j,pts))
    tables = {
        "j,module,theta,half_ball_count,L2_cutoff,covol,formula,mu,lambda_squared,real_minima_squared":results,
        "model_j,module,theta,half_ball_count,L2_cutoff,covol,formula,mu,lambda_squared,real_minima_squared":explicit,
        "j,plane,L,H,L_over_H,lines,phase_measure,grid,selected_midpoints":freqs,
        "j,signed_shell,zeta_image,central_conjugate_image,points_in_V,points_in_span_1_k,tube,octants,zeta_packet_mismatches":counts,
        "j,degree,packet_points,columns,det_rational,det_sqrt2,norm,logN_norm,column_exponent,finite_upper_bound":minors,
        "j,intervals,max_section,sum_section,sum_section2,sum_section3,sum_section4":moments,
        "j,modulus,curve_classes,curve_points,max_curve_class":curves,
        "Q,denominators,primitive_pairs,directions,min_gap,Q4_min_gap": [directions(q) for q in (2,4,8,12)],
        "j,unit_power,logN_H,logN_Hx,logN_Hz,logN_outside_product_lb,logN_DV,logN_D4,gcd_H_4n":
            [large_model(j) for j in (1072,2144,4288,8576,17152)],
    }
    print(json.dumps({"[NUMERICAL]": tables},indent=1))


if __name__ == "__main__":
    main()
