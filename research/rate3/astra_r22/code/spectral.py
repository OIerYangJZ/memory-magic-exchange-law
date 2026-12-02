import argparse
import csv
import math
import os
from pathlib import Path
import subprocess
import tempfile

import numpy as np
from scipy.special import eval_legendre

CODE = Path(__file__).resolve().parent
DATA = CODE.parent / 'data'
CACHE = CODE.parents[1] / 'research/rate3/numerics/data/astra_spectral/spectral_data'
FRACTIONS = ((1, 5), (1, 4), (3, 10), (1, 3), (2, 5))


def load_arrays(paths):
    q = np.full((32769, 61), np.nan)
    for path in paths:
        data = np.loadtxt(path, delimiter=',', ndmin=2)
        if len(data):
            q[(data[:, 0] / 2).astype(int), :data.shape[1]-1] = data[:, 1:]
    return q


def energies(q):
    degrees = 2*np.arange(len(q))
    with (DATA / 'spectral.csv').open('w', newline='') as f:
        out = csv.writer(f, lineterminator='\n')
        out.writerow(('tag', 't', 'kappa', 'J', 'jmax', 'U'))
        for a, b in FRACTIONS:
            for t in range(12, min(60, (16*b)//a)+1):
                cutoff = math.exp2(t*a/b)
                n = math.floor(cutoff/2)
                vals = q[1:n+1, t]
                if np.isfinite(vals).all():
                    total = np.dot(2*degrees[1:n+1]+1., vals**2)/cutoff
                    out.writerow(('[NUMERICAL]', t, f'{a}/{b}', cutoff, 2*n, total))


def move(point, axis):
    i, k = (axis+1)%3, (axis+2)%3
    a, b = point[i]
    c, d = point[k]
    v = list(point)
    v[i] = (a-c, b-d)
    v[k] = (a+c, b+d)
    v[axis] = (2*point[axis][1], point[axis][0])
    return tuple(v)


def checks(q, direct, endpoint):
    points = {tuple((s*(a==b), 0) for a in range(3)) for s in (-1, 1) for b in range(3)}
    with (DATA/'spectral_checks.csv').open('w', newline='') as f:
        out = csv.writer(f, lineterminator='\n')
        out.writerow(('tag','method','j','t','recurrence','independent','absolute_error'))
        for t in range(7):
            assert len(points)==6*(2**(t+1)-1)
            lat = np.array([a+b*math.sqrt(2.) if t%2==0 else a/math.sqrt(2.)+b
                            for p in points for a,b in [p[2]]], dtype=float)*2.**(-(t//2))
            x, w = np.unique(np.abs(lat), return_counts=True)
            for j in (4, 64, 512, 1024, 2000, 8192, 16384, 32768, 49152, 65536):
                m = q[j//2,t]
                if np.isfinite(m):
                    ref = np.dot(eval_legendre(j,x), w)/(6.*math.exp2(t/2))
                    assert abs(m-ref)<1e-8, (j,t,m,ref)
                    out.writerow(('[NUMERICAL]','axes',j,t,m,ref,abs(m-ref)))
            ids=np.flatnonzero(np.isfinite(q[1:,t]))+1
            if len(ids):
                all_ref=np.polynomial.legendre.legvander(x,2*int(ids[-1]))[:,2*ids].T@w
                all_ref=all_ref/(6.*math.exp2(t/2))
                idx=np.argmax(np.abs(q[ids,t]-all_ref))
                j=2*ids[idx]
                m,ref=q[ids[idx],t],all_ref[idx]
                assert abs(m-ref)<1e-8, (j,t,m,ref)
                out.writerow(('[NUMERICAL]','axes_max',j,t,m,ref,abs(m-ref)))
            points = ({tuple((2*b,a) for a,b in p) for p in points}
                      | {move(p,axis) for p in points for axis in range(3)})
        for j in (4,64,256,512,1000):
            with np.load(CACHE/f'j{j:04d}.npz') as d:
                x=d['lam']/math.sqrt(2.)
                w=d['F'][0]**2
            prev, cur=np.zeros_like(x), np.ones_like(x)
            for t in range(61):
                m=q[j//2,t]
                if t in (12,20,30,40,45,53,60) and np.isfinite(m):
                    ref=np.dot(w,cur)
                    assert abs(m-ref)<1e-8, (j,t,m,ref)
                    out.writerow(('[NUMERICAL]','cache',j,t,m,ref,abs(m-ref)))
                prev,cur=cur,x*cur-prev
        cache_curves=[(t,2**(t//3)) for t in range(12,28,3)] + [(40,256),(45,512)]
        cached=np.zeros(len(cache_curves))
        for j in range(2,513,2):
            with np.load(CACHE/f'j{j:04d}.npz') as d:
                x=d['lam']/math.sqrt(2.)
                weights=d['F'][0]**2
            prev,cur=np.zeros_like(x),np.ones_like(x)
            for t in range(46):
                for idx,(depth,cutoff) in enumerate(cache_curves):
                    if t==depth and j<=cutoff:
                        cached[idx]+=(2*j+1)*np.dot(weights,cur)**2/cutoff
                prev,cur=cur,x*cur-prev
        for (t,cutoff),ref in zip(cache_curves,cached):
            ids=np.arange(1,cutoff//2+1)
            m=np.dot(4*ids+1.,q[ids,t]**2)/cutoff
            assert abs(m-ref)<1e-8,(cutoff,t,m,ref)
            out.writerow(('[NUMERICAL]','cache_energy',cutoff,t,m,ref,abs(m-ref)))
        for row in direct:
            j=int(row[0])
            for t in (12,30,40,45,48,53,60):
                m=q[j//2,t]
                if np.isfinite(m):
                    ref=row[t+1]
                    assert abs(m-ref)<1e-8, (j,t,m,ref)
                    out.writerow(('[NUMERICAL]','full_matrix',j,t,m,ref,abs(m-ref)))
        if endpoint is not None:
            degrees, moment = endpoint[np.argsort(endpoint[:,0])].T
            assert np.array_equal(degrees, np.arange(2,32769,2))
            u=np.dot(2*degrees+1.,q[1:16385,45]**2)/32768
            ref=np.dot(2*degrees+1.,moment**2)/32768
            assert abs(u-ref)<1e-7, (u,ref)
            out.writerow(('[NUMERICAL]','direct_energy',32768,45,u,ref,abs(u-ref)))
            idx=np.argmax(abs(q[1:16385,45]-moment))
            j=int(degrees[idx])
            m,ref=q[j//2,45],moment[idx]
            assert abs(m-ref)<1e-8, (j,45,m,ref)
            out.writerow(('[NUMERICAL]','direct_degree_max',j,45,m,ref,abs(m-ref)))


def calculate():
    with tempfile.TemporaryDirectory(dir=CODE) as tmp:
        path=Path(tmp)
        env=dict(os.environ, TMPDIR=tmp, CLANG_MODULE_CACHE_PATH=tmp,
                 VECLIB_MAXIMUM_THREADS='1', OMP_NUM_THREADS='10')
        exe=path/'moments'
        subprocess.run(['clang','-O3','-fno-modules','-ffp-contract=fast','-Xpreprocessor',
                        '-fopenmp','-I/opt/homebrew/opt/libomp/include','-L/opt/homebrew/opt/libomp/lib',
                        '-lomp','-framework','Accelerate','-Wno-deprecated-declarations',
                        str(CODE/'spectral.c'),'-o',str(exe)],check=True,env=env)
        paths=[]
        for first in range(2,65537,2048):
            last=min(first+2046,65536)
            js=range(first,last+1,2)
            dest=path/f'{first}.csv'
            with dest.open('w') as f:
                subprocess.run([str(exe),'60',str(len(js))],input=''.join(f'{j}\n' for j in js),
                               text=True,stdout=f,check=True,env=env)
            paths.append(dest)
        degrees=(2000,8192,16384,32768,49152,65536)
        dest=path/'direct.csv'
        with dest.open('w') as f:
            subprocess.run([str(exe),'60',str(len(degrees)),'direct'],
                           input=''.join(f'{j}\n' for j in degrees),text=True,stdout=f,
                           check=True,env=dict(env,OMP_NUM_THREADS='1'))
        q=load_arrays(paths)
        assert np.isfinite(q[1:]).all()
        endpoint=path/'endpoint.csv'
        js=range(2,32769,2)
        with endpoint.open('w') as f:
            subprocess.run([str(exe),'45',str(len(js)),'direct'],
                           input=''.join(f'{j}\n' for j in js),text=True,stdout=f,check=True,env=env)
        return q, np.loadtxt(dest,delimiter=',',ndmin=2), np.loadtxt(endpoint,delimiter=',',usecols=(0,46))


def main():
    parser=argparse.ArgumentParser()
    parser.add_argument('--chunks',nargs='+',type=Path)
    parser.add_argument('--direct',type=Path)
    parser.add_argument('--direct-total',type=Path)
    args=parser.parse_args()
    if args.chunks:
        q=load_arrays(args.chunks)
        direct=np.loadtxt(args.direct,delimiter=',',ndmin=2) if args.direct else []
        endpoint=np.loadtxt(args.direct_total,delimiter=',',usecols=(0,46)) if args.direct_total else None
    else:
        q,direct,endpoint=calculate()
    energies(q)
    checks(q,direct,endpoint)


if __name__=='__main__':
    main()
