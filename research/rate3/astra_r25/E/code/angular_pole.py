import csv
import ctypes
import itertools
import math
import os
from pathlib import Path
import subprocess
import sys
import tempfile

sys.dont_write_bytecode = True
for name in ('OMP_NUM_THREADS','OMP_THREAD_LIMIT','OPENBLAS_NUM_THREADS','MKL_NUM_THREADS',
             'VECLIB_MAXIMUM_THREADS','NUMEXPR_NUM_THREADS'):
    os.environ[name] = '1'
import numpy as np
from scipy.integrate import quad
from pole import box_rows, ideal_classes, latitude_ideal, RATE
from fejer import band, move

HERE = Path(__file__).resolve().parent
DATA = HERE.parent / 'data'
SQ = math.sqrt(2)
TAG = '[NUMERICAL]'
MASS = 1.5*quad(lambda x: math.exp(-1/(1-x*x)), 0., 1., epsabs=1e-14, epsrel=1e-14)[0]


def bump(u):
    x = (4/3)*u
    value = np.zeros_like(u)
    valid = abs(x)<1
    value[valid] = np.exp(-1/(1-x[valid]**2))/MASS
    return value


def contains(ideal, a, b):
    c,d,r = ideal
    return (b%c==0) & ((a-r*b)%(c*d)==0)


def generator(ideal):
    c,d,r = ideal
    n = c*c*d
    for b in range(-2*math.isqrt(n)-3,2*math.isqrt(n)+4):
        v = n+2*b*b
        a = math.isqrt(v)
        if a*a==v and contains(ideal,a,b):
            return a,b
    raise ArithmeticError(ideal)


def roots(a,b):
    angles = []
    rng = range(-math.isqrt(a),math.isqrt(a)+1)
    for i,j,k in itertools.product(rng,repeat=3):
        rem = a-i*i-j*j-k*k
        if rem<0:
            continue
        l = math.isqrt(rem)
        if l*l!=rem:
            continue
        for ell in {l,-l}:
            if i*j+j*k+k*ell-ell*i==b:
                angles.append(math.atan2(k+(j+ell)/SQ,i+(j-ell)/SQ))
    return np.asarray(angles)


def coefficients(M, modes, ideal_count):
    ideals = sorted((row[:3] for row in ideal_classes(M)), key=lambda I:I[0]**2*I[1])
    coeffs = {}
    for I in ideals:
        a,b = generator(I)
        angles = roots(a,b)
        assert len(angles) == 8*ideal_count(a,b)
        v = np.cos(8*angles[:,None]*modes).sum(axis=0)/8
        c,d,r = I
        for K,prev in coeffs.items():
            if contains(K,c*d,0) and contains(K,c*r,c):
                v -= prev
        coeffs[I] = v
    return coeffs


def baseline(u, signals, M, bins, width):
    if width == 0:
        return np.broadcast_to((bump(u)/M)@signals,(bins,signals.shape[1]))
    out = np.empty((bins,signals.shape[1]))
    for j in range(bins):
        center = (j+0.5)/M
        assert center-0.75*width > -1 and center+0.75*width < 1
        keep = abs(u-center)<0.75*width
        weights = bump((u[keep]-center)/width)/(M*width)
        out[j] = np.dot(weights,signals[keep])
    return out


def low_terms(t, M, bins, modes, coeffs, width):
    N = 1 << t
    a,b = box_rows(t)
    A,B = N-a*a-2*b*b, -2*a*b
    valid = (A!=0)|(B!=0)
    a,b,A,B = [x[valid] for x in (a,b,A,B)]
    u = (a+b*SQ)/math.sqrt(N)
    low = np.zeros((len(u),len(modes)))
    for I,coeff in coeffs.items():
        low[contains(I,A,B)] += coeff
    low *= (8-4*(a%2))[:,None]
    index = np.array([band((int(aa),int(bb)),t,M) for aa,bb in zip(a,b)])
    neg_index = np.array([band((-int(aa),-int(bb)),t,M) for aa,bb in zip(a,b)])
    nonzero = (a!=0)|(b!=0)
    def sums(ix, mask):
        keep = (0<=ix)&(ix<bins)&mask
        return np.stack([np.bincount(ix[keep],weights=low[keep,i],minlength=bins)
                         for i in range(len(modes))],axis=1)
    local = sums(index,True)+sums(neg_index,nonzero)
    mu = (baseline(u,low,M,bins,width)
          + baseline(-u[nonzero],low[nonzero],M,bins,width))
    return local-mu,mu


def actual_terms(states, M, bins, modes, width):
    u = states[:,2]
    phase = np.arctan2(states[:,1],states[:,0])
    pos = M*u
    rounded = np.rint(pos)
    index = np.floor(np.where(abs(pos-rounded)<1e-10,rounded,pos)).astype(np.int64)
    mask = (0<=index)&(index<bins)
    weights = bump(u)/M
    local = np.empty((bins,len(modes)))
    signals = np.empty((len(phase),len(modes)))
    for i,r in enumerate(modes):
        signal = np.cos(8*r*phase)
        signals[:,i] = signal
        local[:,i] = np.bincount(index[mask], weights=signal[mask],minlength=bins)
        assert abs(np.dot(weights,np.sin(8*r*phase))) < 1e-8
    mu = baseline(u,signals,M,bins,width)
    return local-mu,mu


def build_states(build):
    exe = build/'caps.dylib'
    subprocess.run(['clang','-O3','-dynamiclib',RATE/'astra_r21'/'code'/'caps.c',
                    '-o',exe], check=True, timeout=60)
    caps = ctypes.CDLL(str(exe)).cap_states
    caps.argtypes = [ctypes.c_int,ctypes.c_int64,
                     np.ctypeslib.ndpointer(dtype=np.float64,flags='C_CONTIGUOUS'),
                     np.ctypeslib.ndpointer(dtype=np.int16,flags='C_CONTIGUOUS')]
    caps.restype = ctypes.c_int64
    return caps


def exact_checks():
    states = {tuple((int(i==j)*sgn,0) for i in range(3))
              for j in range(3) for sgn in (-1,1)}
    check = {}
    for t in range(13):
        assert len(states) == 12*(1<<t)-6
        if t>=11:
            check[t] = np.array([[(a+SQ*b)/math.exp2(t/2) for a,b in p] for p in states])
        if t<12:
            states = ({tuple((2*b,a) for a,b in p) for p in states}
                      | {move(p,i) for p in states for i in range(3)})
    return check


def main():
    check = exact_checks()
    with tempfile.TemporaryDirectory(dir=HERE) as build, (DATA/'angular_pole.csv').open('w') as outf, (DATA/'angular_modes.csv').open('w') as modef:
        build = Path(build)
        os.environ['TMPDIR'] = os.environ['CLANG_MODULE_CACHE_PATH'] = str(build)
        ideal = latitude_ideal(build)
        caps = build_states(build)
        out = csv.writer(outf,lineterminator='\n')
        diag = csv.writer(modef,lineterminator='\n')
        out.writerow(('tag','t','J','M','m','j','lambda','D','low_seminorm_over_J','tail_seminorm_over_J',
                      'baseline_true_seminorm_over_J','centered_true_seminorm_over_J',
                      'local_true_seminorm_over_J'))
        diag.writerow(('tag','t','j','r','lambda','D','low_centered','true_centered','tail_centered',
                       'low_W_over_M','true_W_over_M'))
        for t in range(11,17):
            J = math.exp2(5*t/13)
            M = int(J)
            bins = math.floor(M*(1/math.sqrt(3)+1/J))+1
            m = M//8 + 1
            modes = np.arange(1,m)
            coeffs = coefficients(M,modes,ideal)
            count = 12*(1<<t)-6
            states = np.empty((count,3))
            heights = np.empty(count,dtype=np.int16)
            assert caps(t,count,states,heights) == count
            weight = (2/m)*(1-modes/m)
            def size(v):
                return np.sqrt(np.dot(weight,v*v))/J
            for width,D in [(0.,J),(math.exp2(-15*t/104),math.exp2(79*t/208))]:
                selected = {I:d for I,d in coeffs.items() if I[0]**2*I[1] <= D}
                low,small = low_terms(t,M,bins,modes,selected,width)
                true,smooth = actual_terms(states,M,bins,modes,width)
                if t in check:
                    other,other_mu = actual_terms(check[t],M,bins,modes,width)
                    assert np.max(abs(other-true))<2e-8 and np.max(abs(other_mu-smooth))<2e-8
                tail = true-low
                for j in range(bins):
                    out.writerow((TAG,t,J,M,m,j,width,D,size(low[j]),size(tail[j]),size(smooth[j]),
                                  size(true[j]),size(true[j]+smooth[j])))
                    for i,r in enumerate(modes):
                        diag.writerow((TAG,t,j,r,width,D,low[j,i],true[j,i],tail[j,i],
                                       small[j,i],smooth[j,i]))


if __name__=='__main__':
    main()
