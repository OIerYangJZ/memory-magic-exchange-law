import argparse
import csv
import ctypes
import math
import os
import subprocess
import tempfile
from pathlib import Path
import numpy as np
from scipy.fft import irfft

ROOT = Path(__file__).resolve().parents[1]
CURVES = [(1, 5), (1, 4), (3, 10), (1, 3), (2, 5)]
F64 = np.ctypeslib.ndpointer(dtype=np.float64, ndim=1, flags="C_CONTIGUOUS")
U32 = np.ctypeslib.ndpointer(dtype=np.uint32, ndim=1, flags="C_CONTIGUOUS")
def build(directory):
    libpath = Path(directory) / "fibres.dylib"
    env = dict(os.environ, TMPDIR=directory, CLANG_MODULE_CACHE_PATH=directory)
    subprocess.run(["clang", "-O3", "-fblocks", "-fPIC", "-dynamiclib", "-fno-modules",
                    "-I/opt/homebrew/include", "-L/opt/homebrew/lib", "-lflint",
                    str(ROOT / "code" / "fibre_sample.c"), "-o", str(libpath)], check=True, env=env)
    lib = ctypes.CDLL(str(libpath))
    lib.fibres.argtypes = [ctypes.c_int, ctypes.c_int, ctypes.c_uint64, ctypes.c_int, F64, U32]
    lib.fibres.restype = None
    return lib


def kernel_grid(n):
    size = 1 << (64 * (n + 1) - 1).bit_length()
    k = np.arange(1, n + 2)
    b = np.r_[1., np.cumprod(1. - .5/k)]
    quarter = size // 4
    theta = (2*np.pi/size) * np.arange(quarter + 1)
    cosine, sine = np.cos(theta), np.sin(theta)

    def polynomial(j):
        f = np.zeros(size//2+1)
        h = np.arange((j+1)//2, j+1)
        f[2*h-j] = b[h] * b[j-h]
        return irfft(f, n=size, norm="forward")[:quarter+1].copy()

    pn, pnext = polynomial(n), polynomial(n+1)
    # K_n(x,x)=(n+1)^2(P_n^2+((P_(n+1)-x P_n)/sin(theta))^2).
    sine[0] = cosine[-1] = 1.
    diag = (n+1)**2 * (pn**2 + ((pnext - cosine*pn)/sine)**2)
    diag[0] = (n+1)**2
    diag[-1] = (n+1)**2 * pn[-1]**2
    cross = (n+1)*pn*pnext/cosine
    cross[0] = n+1
    cross[-1] = diag[-1]
    return .5*(diag+cross)-1


def interpolate(grid, theta):
    last = len(grid)-1
    position = theta*(2/np.pi)*last
    center = np.floor(position).astype(np.int64)
    fraction = position-center
    num = np.zeros_like(theta)
    den = np.zeros_like(theta)
    exact = fraction == 0
    fraction[exact] = .5
    for shift in range(-6, 8):
        w = ((-1.)**(shift+6) * math.comb(13, shift+6))/(fraction-shift)
        loc = np.abs(center+shift)
        loc = np.minimum(loc, 2*last-loc)
        num += grid[loc] * w
        den += w
    result = num/den
    result[exact] = grid[center[exact]]
    return result


def run(lib, lo, hi, samples, repeats, threads, outfile):
    if not 1 <= lo <= hi <= 60 or min(samples, repeats, threads) < 1 or samples*repeats < 2:
        raise ValueError((lo, hi, samples, repeats, threads))
    with open(outfile, "w", newline="") as f:
        out = csv.writer(f)
        out.writerow(["t","k_num","k_den","J","n_samples","seed","batch","D","D_se"])
        for t in range(lo, hi+1):
            seed = 202611300001 + 104729*t
            curves = [(p,q,2**(t*p/q)) for p,q in CURVES if t*p <= 16*q]
            grids = [kernel_grid(2*(int(J)//2)) for _,_,J in curves]
            means = np.zeros(len(curves))
            squared = np.zeros(len(curves))
            x = np.empty(samples)
            multiplicity = np.empty(samples, np.uint32)
            for rep in range(repeats):
                lib.fibres(t, samples, (seed+rep*0x9e3779b97f4a7c15)%(1<<64), threads, x, multiplicity)
                theta = np.arccos(x)
                for i, (_,_,J) in enumerate(curves):
                    d = ((2-2.**(-t))/(6*J))*multiplicity.astype(float)*interpolate(grids[i], theta)
                    means[i] += np.sum(d)
                    squared[i] += np.dot(d,d)
            m = samples*repeats
            for i, (num,den,J) in enumerate(curves):
                avg = means[i]/m
                se = np.sqrt((squared[i]-m*avg**2)/(m*(m-1)))
                out.writerow([t,num,den,J,m,seed,samples,avg,se])
            f.flush()


if __name__ == "__main__":
    p = argparse.ArgumentParser()
    for name in ("lo", "hi", "samples", "repeats", "threads"):
        p.add_argument(name,type=int)
    p.add_argument("outfile")
    a = p.parse_args()
    with tempfile.TemporaryDirectory(dir=ROOT/"code") as tmp:
        run(build(tmp), a.lo, a.hi, a.samples, a.repeats, a.threads, a.outfile)
