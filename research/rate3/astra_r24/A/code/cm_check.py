import csv
from concurrent.futures import ThreadPoolExecutor
import ctypes as ct
import math
import os
from pathlib import Path
import tempfile

for name in ("OPENBLAS_NUM_THREADS","MKL_NUM_THREADS","VECLIB_MAXIMUM_THREADS","OMP_NUM_THREADS"):
    os.environ[name]="1"

import numpy as np
from angular import build, double_array


def norm_elements(n, modes, odd):
    radius = math.isqrt(n)
    coord = np.arange(-radius,radius+1)
    c,d = np.meshgrid(coord,coord,indexing="ij")
    out = np.zeros((modes+1,n+1,2*n+1))
    for a in coord:
        for b in coord:
            A = a*a+b*b+c*c+d*d
            B = a*b+b*c+c*d-d*a
            # m=A+B sqrt(2); c_t=2 sqrt(2) for odd t and c_t=4 for even t.
            valid = ((A>0) & (A<n) & (2*B*B < (n-A)**2)
                     & (A%4 == 0) & (B%(2 if odd else 4) == 0))
            if not valid.any():
                continue
            key = A[valid], B[valid]+n
            x = a+(b-d[valid])/math.sqrt(2)
            y = c[valid]+(b+d[valid])/math.sqrt(2)
            phi = np.arctan2(y,x)
            for k,table in enumerate(out):
                np.add.at(table,key,np.cos(8*k*phi))
    return out


def convolution(t,bands,bins):
    n = 1 << (t//2+3)
    modes = bands//8
    el = norm_elements(n,modes,t%2)
    sums = np.zeros((bins,modes+1))
    mass_half = np.zeros(bins,dtype=int)
    for A,col in zip(*np.nonzero(el[0])):
        B = col-n
        other = el[:,n-A,n-B]
        if other[0] == 0:
            continue
        if t%2:
            u,v = B//2, A//4-(1<<(t//2))
        else:
            u,v = A//4-(1<<(t//2)), B//4
        # v_p(N-Z^2) is 0, 1, or >=2 according to the residues modulo (sqrt(2)) and (2).
        da,db = (1<<t)-u*u-2*v*v, -2*u*v
        factor = .5 if da%2 else 0 if db%2 else 1
        if A*2 == n and B == 0:
            index = 0
        elif B == 0:
            index = bands*(2*A-n)//n
        else:
            index = math.floor(bands*(2*(A+math.sqrt(2)*B)/n-1))
        if 0 <= index < bins:
            term = (factor/8)*el[:,A,col]*other
            sums[index] += term
            if factor == .5:
                mass_half[index] += int(term[0])
    return sums,int(mass_half.sum())


def spinor_modes(t,bands,bins,caps):
    count = 12*(1<<t)-6
    pts = np.empty((count,3))
    heights = np.empty(count,dtype=np.int16)
    with ThreadPoolExecutor(max_workers=1) as worker:
        assert worker.submit(caps.cap_states,t,count,pts,heights).result() == count
    pos = bands*pts[:,2]
    close = abs(pos-pos.round()) < 1e-11
    pos[close] = pos[close].round()
    cell = np.floor(pos).astype(int)
    keep = (0<=cell) & (cell<bins)
    phi = np.arctan2(pts[keep,1],pts[keep,0])
    return np.column_stack([np.bincount(cell[keep],weights=np.cos(8*k*phi),minlength=bins)
                            for k in range(1+bands//8)])


def check(caps):
    data = Path(__file__).resolve().parents[1]/"data"
    with (data/"angular_bands.csv").open() as f:
        rows = list(csv.DictReader(f))
    with (data/"cm_checks.csv").open("w") as f:
        writer = csv.writer(f,lineterminator="\n")
        writer.writerow(["t","n","bands","bins","modes_8","kappa_half_states","count_error",
                         "signed_mode_error","stored_rms_error"])
        for t in range(13):
            bands = math.floor(2**(5*t/13))
            bands_data = [r for r in rows if int(r["t"])==t]
            bins = len(bands_data)
            sums,half = convolution(t,bands,bins)
            direct = spinor_modes(t,bands,bins,caps)
            rms = (np.mean(sums[:,1:]**2,axis=1)**.5 if bands>=8 else np.zeros(bins))
            count_error = np.max(abs(sums[:,0]-[int(r["count"]) for r in bands_data]))
            mode_error = np.max(abs(sums-direct))
            rms_error = np.max(abs(rms-[float(r["rms_8"]) for r in bands_data]))
            assert count_error == 0 and mode_error < 1e-8 and rms_error < 4e-6
            writer.writerow([t,1<<(t//2+3),bands,bins,bands//8,half,int(count_error),
                             mode_error,rms_error])


if __name__ == "__main__":
    code = Path(__file__).resolve().parent
    with tempfile.TemporaryDirectory(dir=code) as tmp:
        caps = build(code.parents[1]/"research/rate3/astra_r21/code/caps.c",Path(tmp)/"caps.dylib")
        caps.cap_states.argtypes = [ct.c_int,ct.c_int64,double_array,
                                    np.ctypeslib.ndpointer(np.int16,flags="C_CONTIGUOUS")]
        caps.cap_states.restype = ct.c_int64
        check(caps)
