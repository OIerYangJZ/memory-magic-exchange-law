import csv
import ctypes
import math
import os
from pathlib import Path
import subprocess
import sys
import tempfile

sys.dont_write_bytecode = True
for name in ('OMP_NUM_THREADS','MKL_NUM_THREADS','OPENBLAS_NUM_THREADS','VECLIB_MAXIMUM_THREADS','NUMEXPR_NUM_THREADS'):
    os.environ[name] = '1'
import numpy as np

HERE = Path(__file__).resolve().parent
DATA = HERE.parent / 'data'
RATE = HERE.parents[1] / 'research/rate3'
sys.path[:0] = [str(RATE / 'astra_r24/C/code'),str(RATE/'numerics')]
import cap_slabs
cap_slabs.RATE = RATE
from long_pairs import exact_states, short_counts, shells
from cap_slabs import cap_power

def axes(t):
    J = 2**(4*t/11)
    W = 2**(-10*t/11)
    delta = 0.25 / J
    radii = (0, W/16, delta, .0001)
    return [(0, np.array([0.,0,1.])),
            (1, np.sqrt([1.,3.,5.])/3),
            *((i+2,np.array([-math.sin(.071)*math.sin(d), math.cos(.071)*math.sin(d), math.cos(d)]))
              for i,d in enumerate(radii[1:])),
            (5,np.array([0.,1.,1.])/math.sqrt(2)),
            (6,np.array([0.10338183182871541,-0.9244450297149812,-0.3670334915004445]))]

def compute(tlist, lib):
    sh = shells(max(tlist))
    table = DATA / 'remainder.csv'
    with table.open('w') as f:
        out = csv.writer(f,lineterminator='\n')
        out.writerow('tag t axis J x y z s0 degree full_S_over_W fold_del_over_W L_del_over_W Phi_del_over_W short_del_over_W R_minus_q2_over_W tail_over_W frontier_size'.split())
        for t in tlist:
            N = 2**t
            den = 1<<(t//2)
            q = 2*N-1
            J = N**(4/11)
            w = N**(-21/11)
            z = N**(-10/11)
            scale = N**(16/11)
            deg = 2*math.ceil(8*J)
            weights = (2*np.arange(deg+1)+1)*cap_power(1/J,deg)
            count,states = short_counts(t,sh)
            pts = np.ascontiguousarray(exact_states(sh,t,den),dtype=np.int32)
            n = len(pts)
            assert np.max(abs((pts[:,:,0]+pts[:,:,1]*math.sqrt(2))/den-states)) < 1.e-14
            rows = []
            for axis,x in axes(t):
                x = x/np.linalg.norm(x)
                folded_axes = np.sort(np.abs(x))[::-1].copy()
                # |a^bullet| in [1,1+sqrt(2)], H_perp <= Nz, H_parallel <= 2Nz/w.
                frontier = np.empty((512,2))
                size = lib.frontier(folded_axes,2*N*z/w,N*z,frontier,len(frontier))
                lat = np.clip(states@x,-1,1)
                theta = np.arccos(lat)
                P = np.ascontiguousarray(np.polynomial.legendre.legvander(lat,deg))
                rows.append((axis,x,frontier[:size].copy(),lat,theta,P,P*weights,np.zeros(6)))
            for i in range(0,n,48):
                end = min(i+48,n)
                d,dc,content = [np.empty((end-i,n)) for _ in range(3)]
                lib.geometry(n,i,end,pts,den,d,dc,content)
                for axis,x,frontier,lat,theta,P,Pw,tot in rows:
                    H = (Pw[i:end]@P.T)/36
                    support = abs(theta[i:end,None]-theta)<=16/J
                    H *= support
                    eta = abs(lat[i:end,None]-lat)
                    folded = abs(abs(lat[i:end,None])-abs(lat)) > w
                    active = folded & support
                    tot[0] += H.sum()
                    tot[1] += H[~folded].sum()
                    r = np.maximum(1/J,np.sin(theta[i:end,None]))
                    L = eta*d*d*dc**3/(content*r)
                    remove = active & (L<=w)
                    tot[2] += H[remove].sum()
                    active &= ~remove
                    ii,jj = np.nonzero(active & (dc*eta <= z*(1+1.e-11)))
                    pv = np.full(len(ii),np.inf)
                    for par,perp in frontier:
                        np.minimum(pv,dc[ii,jj]*(par*eta[ii,jj]+perp*d[ii,jj]),out=pv)
                    bad = pv <= z
                    tot[3] += H[ii[bad],jj[bad]].sum()
                    active[ii[bad],jj[bad]] = False
                    short = count[i:end][active]/16
                    tot[4] += H[active] @ short
                    tot[5] += H[active] @ (1-short)
            for axis,x,frontier,lat,theta,P,Pw,tot in rows:
                assert abs(tot[0] - sum(tot[1:])) < 2.e-12*q*q
                moments = P.sum(axis=0)/6
                spectral = np.dot(weights[2::2],moments[2::2]**2)
                tail = q*q*(2*J)**16/(7*deg**14)
                assert abs(tot[0]-q*q-spectral)<2.e-12*q*q+2*tail
                tot[0] -= q*q
                tot[5] -= q*q
                out.writerow(('[NUMERICAL]',t,axis,J,*x,(3*t)//11,deg,*(tot/scale),tail/scale,len(frontier)))
            f.flush()

if __name__=='__main__':
    arr = np.ctypeslib.ndpointer(np.float64, flags='C_CONTIGUOUS')
    ia = np.ctypeslib.ndpointer(np.int32, flags='C_CONTIGUOUS')
    with tempfile.TemporaryDirectory(dir=HERE) as tmp:
        so = Path(tmp)/'r.dylib'
        subprocess.run(['clang','-O3','-fno-modules','-dynamiclib',HERE/'remainder_phi.c','-o',so],
                       check=True,env=dict(os.environ,TMPDIR=tmp,CLANG_MODULE_CACHE_PATH=tmp))
        lib = ctypes.CDLL(str(so))
        lib.frontier.argtypes = [arr,ctypes.c_double,ctypes.c_double,arr,ctypes.c_int]
        lib.geometry.argtypes = [ctypes.c_int]*3+[ia,ctypes.c_int,arr,arr,arr]
        compute([4,6,8],lib)
