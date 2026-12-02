import csv
from concurrent.futures import ThreadPoolExecutor
import ctypes as ct
import math
import os
from pathlib import Path
import subprocess
import tempfile

for var in ("OPENBLAS_NUM_THREADS", "VECLIB_MAXIMUM_THREADS", "MKL_NUM_THREADS"):
    os.environ[var] = "1"
os.environ["OMP_NUM_THREADS"] = "2"

import numpy as np
from scipy.fft import dct, next_fast_len

code = Path(__file__).resolve().parent
data = code.parent / "data"
root = code.parent.parent
double_array = np.ctypeslib.ndpointer(np.float64, flags="C_CONTIGUOUS")
int_array = np.ctypeslib.ndpointer(np.int64, flags="C_CONTIGUOUS")


def build(source, output):
    args = ["clang", "-O3", "-fPIC", "-dynamiclib"]
    subprocess.run([*args, str(source), "-o", str(output)], check=True,
                   env=dict(os.environ, TMPDIR=str(output.parent)))
    return ct.CDLL(str(output))


def verify(t, modes, bands, bins, sums, counts, caps):
    capacity = 12 * 2**t - 6
    pts = np.empty((capacity, 3))
    heights = np.empty(capacity, dtype=np.int16)
    with ThreadPoolExecutor(max_workers=1) as worker:
        assert worker.submit(caps.cap_states,t,capacity,pts,heights).result() == capacity
    # Half-open bins indexed by j=floor(bands*z), with z=0 in j=0.
    pos = pts[:, 2] * bands
    close = abs(pos - np.rint(pos)) < 1e-11
    pos[close] = np.rint(pos[close])
    ix = np.floor(pos).astype(int)
    keep = (ix >= 0) & (ix < bins)
    ix = ix[keep]
    phi = np.arctan2(pts[keep, 1], pts[keep, 0])
    count_error = int(np.max(abs(np.bincount(ix, minlength=bins) - counts)))
    error = 0.
    for k in range(1, modes+1):
        probe = np.bincount(ix, weights=np.cos(4*k*phi), minlength=bins)
        error = max(error, float(np.max(abs(probe - sums[:, k-1]))))
    assert count_error == 0
    return count_error, error


def rows(angular, caps):
    with ((data / "angular_bands.csv").open("w") as all_rows,
          (data / "angular_maxima.csv").open("w") as summary,
          (data / "angular_checks.csv").open("w") as checks):
        band_csv = csv.writer(all_rows, lineterminator="\n")
        max_csv = csv.writer(summary, lineterminator="\n")
        check_csv = csv.writer(checks, lineterminator="\n")
        band_csv.writerow(["t", "j", "count", "rms_4", "rms_8"])
        max_csv.writerow(["t", "N", "J", "H", "L", "bins", "grid", "states", "modes_4", "modes_8",
                          "argmax_4", "max_rms_4", "rms4_over_L_5_8",
                          "argmax_8", "max_rms_8", "rms8_over_L_5_8", "rms8_over_L_3_8", "interp_bound"])
        check_csv.writerow(["t","count_discrepancy","max_abs_mode_discrepancy","interp_bound"])
        for t in range(31):
            n = 2**t
            jfloat = 2**(5*t/13)
            h = math.floor(jfloat)
            k = h // 4
            bins = min(h, math.floor(h * (1 / math.sqrt(3) + 1 / jfloat)) + 1)
            grid = next_fast_len(max(8, 12*k))
            mass = np.zeros((bins, grid+1))
            counts = np.zeros(bins, dtype=np.int64)
            states = angular.angular_ball(t,h,bins,grid,mass,counts)
            assert states == 12*n-6
            mass[:, 1:-1] *= .5
            sums = dct(mass, type=1, axis=1, workers=1, overwrite_x=True)[:, :k+1]
            assert np.max(abs(sums[:, 0]-counts)) < 1e-5
            terms = sums[:, 1:]
            rms4 = np.sqrt(np.mean(terms**2, axis=1)) if k else np.zeros(bins)
            rms8 = np.sqrt(np.mean(terms[:, 1::2]**2, axis=1)) if k >= 2 else np.zeros(bins)
            imax4, imax8 = int(rms4.argmax()), int(rms8.argmax())
            length = n/h
            bound = int(counts.max()) * (math.factorial(4)**2 / math.factorial(8)) * (k*math.pi/grid)**8
            if t <= 12:
                ec, ef = verify(t,k,h,bins,terms,counts,caps)
                assert ef <= bound + 1e-8
                check_csv.writerow([t,ec,ef,bound])
                checks.flush()
            for j in range(bins):
                band_csv.writerow([t,j,counts[j],rms4[j],rms8[j]])
            max_csv.writerow([t,n,jfloat,h,length,bins,grid,states,k,k//2,imax4,rms4[imax4],
                              rms4[imax4]/length**.625,imax8,rms8[imax8],
                              rms8[imax8]/length**.625,rms8[imax8]/length**.375,bound])
            all_rows.flush()
            summary.flush()


if __name__ == "__main__":
    with tempfile.TemporaryDirectory(dir=code) as td:
        path = Path(td)
        lib = build(code / "angular.c",path / "angular.dylib")
        lib.angular_ball.argtypes = [ct.c_int]*4 + [double_array,int_array]
        lib.angular_ball.restype = ct.c_uint64
        caps = build(root / "research/rate3/astra_r21/code/caps.c",path / "caps.dylib")
        caps.cap_states.argtypes = [ct.c_int,ct.c_int64,double_array,
                                    np.ctypeslib.ndpointer(np.int16,flags="C_CONTIGUOUS")]
        caps.cap_states.restype = ct.c_int64
        rows(lib,caps)
