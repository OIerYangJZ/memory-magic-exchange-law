import csv
import ctypes
import math
import os
from pathlib import Path
import subprocess
import sys
import tempfile

for key in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "VECLIB_MAXIMUM_THREADS",
            "MKL_NUM_THREADS", "BLIS_NUM_THREADS", "NUMEXPR_NUM_THREADS"):
    os.environ[key] = "1"

import numpy as np
from scipy.fft import dct, next_fast_len

CODE = Path(__file__).resolve().parent
DATA = CODE.parent / "data"
REFERENCE = CODE.parents[1] / "research/rate3/astra_r24/A/data/angular_bands.csv"


def read_reference():
    with REFERENCE.open() as f:
        return {(int(v["t"]), int(v["j"])): (int(v["count"]), float(v["rms_8"]))
                for v in csv.DictReader(f)}


def run(lib, t, kmax, reference, writer):
    n = 2**t
    frequency = 2**(5*t/13)
    bands = int(frequency)
    bins = min(bands, 1+int(bands*(1/math.sqrt(3)+1/frequency)))
    rmax = bands//8
    m = rmax+1
    grid = next_fast_len(max(8, 12*(bands//4)))
    fejer = np.sqrt((2/m)*(1-np.arange(1, m)/m))
    eta = (math.factorial(4)**2/math.factorial(8))*(2*rmax*math.pi/grid)**8
    energy = np.zeros((kmax+1, bins))
    mass_square = np.zeros_like(energy)
    errors = np.zeros_like(energy)
    levels = [None]*kmax
    parts = 2**kmax

    for i in range(parts):
        # a's low-order bits are the earliest branch choices.
        a = int(format(i, f"0{kmax}b")[::-1], 2) if kmax else 0
        grid_mass = np.zeros((bins, grid+1))
        scaled_mass = np.empty(bins, dtype=np.int64)
        nodes = lib.prefix(t, kmax, a, bands, bins, grid, grid_mass, scaled_mass)
        assert nodes == 2**(t-2-kmax)-1
        grid_mass[:, 1:-1] *= 0.5
        transform = dct(grid_mass, type=1, axis=1, overwrite_x=True, workers=1)
        band_mass = scaled_mass.astype(np.float64)/parts
        assert np.max(np.abs(transform[:, 0]-band_mass)) < 2e-6
        modes = transform[:, 2:2*rmax+1:2].copy()
        del grid_mass, transform
        for k in range(kmax, -1, -1):
            norms = np.linalg.norm(modes*fejer, axis=1)
            energy[k] += np.square(norms)
            mass_square[k] += np.square(band_mass)
            errors[k] += 2*norms*eta*band_mass + np.square(eta*band_mass)
            if k == 0:
                counts = np.array([reference[t,j][0] for j in range(bins)])
                rms = np.array([reference[t,j][1] for j in range(bins)])
                assert np.array_equal(band_mass, counts)
                discrepancy = np.max(np.abs(np.linalg.norm(modes, axis=1)/math.sqrt(rmax)-rms))
                assert discrepancy < 2e-6
                break
            if levels[k-1] is None:
                levels[k-1] = (band_mass, modes)
                break
            other_mass, other_modes = levels[k-1]
            levels[k-1] = None
            band_mass += other_mass
            modes += other_modes

    scaled = 2**np.arange(kmax+1)[:,None]*energy
    assert np.min(np.diff(scaled, axis=0)) >= -2e-7
    for k in range(kmax+1):
        ratio = np.divide(m*energy[k], mass_square[k], out=np.zeros(bins),
                          where=mass_square[k] > 0)
        j = int(np.argmax(scaled[k]))
        j_ratio = int(np.argmax(ratio))
        gain = scaled[k] - scaled[k-1] if k else scaled[k]
        j_gain = int(np.argmax(gain))
        writer.writerow((t, bands, bins, rmax, grid, k, j, scaled[k,j],
                         scaled[k,j]/n**(10/13), j_gain, gain[j_gain], j_ratio,
                         ratio[j_ratio], 2**k*errors[k].max(), discrepancy))


def lattice_check(t, bands, bins, k, modes, counts, eta):
    scale = 2**(t//2)
    elements = [(a,b) for a in range(-scale,scale+1) for b in range(-scale,scale+1)
                if abs(a) + math.sqrt(2)*abs(b) <= scale]
    r = np.arange(1, modes.shape[-1]+1)
    roots = {}
    xy = []
    for a,b in elements:
        a2,b2 = a*a+2*b*b, 2*a*b
        u = a+b*math.sqrt(2)
        xy.append((u,a2,b2))
        j = math.floor(bands*u/scale)
        if 0 <= j < bins:
            c = sum((((b if i%2 else a) >> (i//2)) & 1) << i for i in range(k))
            roots.setdefault((a2,b2), []).append((c,j))
    exact_count = np.zeros_like(counts)
    direct = np.zeros_like(modes)
    for x,xx,xb in xy:
        for y,yy,yb in xy:
            for c,j in roots.get((2**t-xx-yy,-xb-yb), ()):
                exact_count[c,j] += 1
                direct[c,j] += np.cos(8*r*math.atan2(y,x))
    assert np.array_equal(exact_count,counts)
    error = np.max(abs(direct-modes))
    assert error <= np.max(counts)*eta + 1e-8
    return error


def latitude_run(lib, t, reference, writer):
    n = 2**t
    frequency = 2**(5*t/13)
    bands = int(frequency)
    bins = min(bands, 1+int(bands*(1/math.sqrt(3)+1/frequency)))
    rmax = bands//8
    m = rmax+1
    kmax = 4
    parts = 2**kmax
    grid = next_fast_len(max(8, 12*(bands//4)))
    eta = (math.factorial(4)**2/math.factorial(8))*(2*rmax*math.pi/grid)**8
    modes = np.empty((parts, bins, rmax))
    counts = np.zeros((parts,bins), dtype=np.int64)
    for first in range(0,parts,8):
        size = min(8,parts-first)
        grid_mass = np.zeros((size,bins,grid+1))
        lib.latitude(t,kmax,first,size,bands,bins,grid,grid_mass,counts[first:first+size])
        for c in range(size):
            grid_mass[c,:,1:-1] *= 0.5
            spec = dct(grid_mass[c],type=1,axis=1,overwrite_x=True,workers=1)
            assert np.max(abs(spec[:,0]-counts[first+c])) < 2e-6
            modes[first+c] = spec[:,2:2*rmax+1:2]
            del spec
        del grid_mass
    lattice_error = lattice_check(t,bands,bins,kmax,modes,counts,eta) if t == 8 else None
    total = np.sum(modes, axis=0)
    rms = np.array([reference[t,j][1] for j in range(bins)])
    ref_error = np.max(np.abs(np.linalg.norm(total,axis=1)/math.sqrt(rmax)-rms))
    assert np.array_equal(counts.sum(axis=0), [reference[t,j][0] for j in range(bins)])
    assert ref_error < 2e-6
    fejer = np.sqrt((2/m)*(1-np.arange(1,m)/m))
    full = np.sum((total * fejer)**2, axis=1)
    full_mass = counts.sum(axis=0)
    full_error = 2*np.sqrt(full)*eta*full_mass + (eta*full_mass)**2
    rows = []
    for k in range(kmax,-1,-1):
        parts = 2**k
        norms = np.linalg.norm(modes*fejer, axis=2)
        same = np.sum(norms**2, axis=0)
        same_error = np.sum(2*norms*eta*counts + (eta*counts)**2, axis=0)
        zero = np.sum(counts**2,axis=0)/m
        max_same = int(same.argmax())
        cross = full-same if k else np.zeros_like(full)
        mx = int(cross.argmax())
        mn = int(cross.argmin())
        ratio = np.divide(same,zero,out=np.zeros_like(same),where=zero>0)
        mr = int(ratio.argmax())
        cross_error = np.max(full_error+same_error) if k else 0.
        rows.append((t,bands,bins,m-1,grid,(2*t)//13,k,max_same,same[max_same],
                     zero[max_same],parts*same[max_same]/n**(10/13),mx,cross[mx],
                     mn,cross[mn],mr,ratio[mr],same_error.max(),cross_error,
                     ref_error,lattice_error))
        if k:
            half = parts//2
            counts = counts[:half]+counts[half:]
            modes = modes[:half]+modes[half:]
    writer.writerows(reversed(rows))


def main():
    reference = read_reference()
    double = np.ctypeslib.ndpointer(np.float64, flags="C_CONTIGUOUS")
    integer = np.ctypeslib.ndpointer(np.int64, flags="C_CONTIGUOUS")
    if len(sys.argv) > 2 or (len(sys.argv) == 2 and sys.argv[1] not in ("prefix","latitude")):
        raise ValueError(sys.argv[1:])
    tasks = (sys.argv[1],) if len(sys.argv) == 2 else ("prefix","latitude")
    with tempfile.TemporaryDirectory(dir=CODE) as tmp:
        path = Path(tmp) / "prefix.dylib"
        subprocess.run(["clang", "-O3", "-dynamiclib", "-fPIC", str(CODE/"prefix.c"),
                        "-o", str(path)], check=True, env={**os.environ, "TMPDIR": tmp})
        lib = ctypes.CDLL(str(path))
        lib.prefix.argtypes = [ctypes.c_int]*6+[double, integer]
        lib.prefix.restype = ctypes.c_uint64
        lib.latitude.argtypes = [ctypes.c_int]*7+[double, integer]
        lib.latitude.restype = None
        if "prefix" in tasks:
            with (DATA/"prefix.csv").open("w") as f:
                writer = csv.writer(f, lineterminator="\n")
                writer.writerow(("t", "M", "bands", "m_minus_1", "G", "k", "argmax_U", "max_U",
                                 "max_U_over_N_10_13", "argmax_increment", "max_increment",
                                 "argmax_relative", "max_relative", "interp_error_U",
                                 "rms_check"))
                for t in (8,12,16,20,24,27,30):
                    run(lib, t, min(5,t-3), reference, writer)
                    f.flush()
        if "latitude" in tasks:
            with (DATA/"latitude.csv").open("w") as f:
                writer = csv.writer(f, lineterminator="\n")
                writer.writerow(("t","M","bands","m_minus_1","G","k0","k","argmax_same","max_same",
                                 "main_at_argmax","scaled_max_same_over_N_10_13","argmax_cross",
                                 "max_cross","argmin_cross","min_cross","argmax_relative",
                                 "max_relative","interp_error_same","interp_error_cross",
                                 "rms_check","lattice_check_t8"))
                for t in (8,12,16,20,24,27,30):
                    latitude_run(lib,t,reference,writer)
                    f.flush()


if __name__ == "__main__":
    main()
