import csv
import ctypes as ct
import gzip
import math
import os
from pathlib import Path
import subprocess
import sys
sys.dont_write_bytecode = True
import tempfile

for key in ("OPENBLAS_NUM_THREADS", "OMP_NUM_THREADS", "VECLIB_MAXIMUM_THREADS",
            "MKL_NUM_THREADS", "NUMEXPR_NUM_THREADS"):
    os.environ[key] = "1"
import numpy as np
from scipy.fft import dct
from scipy.stats import irwinhall

CODE = Path(__file__).resolve().parent
ROOT = CODE.parents[1]
R21 = ROOT / "research/rate3/astra_r21/data"
R24 = ROOT / "research/rate3/astra_r24/A/data"
DATA = CODE.parent / "data"
GRID = 2**19
SAMPLES = 2**21


def old_centres():
    out = {}
    with gzip.open(R21 / "cap_samples.csv.gz", "rt") as stream:
        for row in csv.DictReader(stream):
            t, count = int(row["tau"]), int(row["count"])
            if int(row["H"]) == 8 and (t not in out or count > out[t][0]):
                out[t] = count, tuple(float(row[c]) for c in "xyz"), int(row["sample"])
    return out


def centres(t, old):
    yield 0, 0, (0., 0., 1.)
    yield 1, 0, np.sqrt([1., 3., 5.])/3
    if t in old:
        _, x, i = old[t]
        yield 2, i, x
    if t in (12, 15, 18, 21, 24, 27, 30):
        yield 3, 0, (1., 0., 0.)


def check_short(lib, ints):
    sys.path.insert(0, str(ROOT / "research/rate3/numerics"))
    from check_midpoints import I, T, canon, mul, shells, transpose

    lib.check_short.argtypes = [ct.c_int, ct.c_int, ints, ints, ct.c_int, ct.c_int]
    lib.check_short.restype = ct.c_int
    powers = [I]
    for _ in range(7):
        powers.append(mul(T, powers[-1]))
    sh = shells(6)

    def column(matrix):
        return canon(matrix[0], tuple(matrix[k] for k in (5, 6, 11, 12, 17, 18)))

    def coefficients(pt, h):
        den, *coords = pt
        v = np.array(coords, dtype=np.int64).reshape(3, 2)
        if h % 2:
            v = v[:, ::-1].copy()
            v[:, 0] *= 2
        v *= 2**(h//2)
        if np.any(v % 2**den):
            return None
        return np.ascontiguousarray((v//2**den).ravel(), dtype=np.int32)

    with (DATA / "g5_checks.csv").open("w") as dest:
        wr = csv.writer(dest, lineterminator="\n")
        wr.writerow(["tag", "t", "comparisons", "short", "mismatches"])
        for t in (2, 3, 4, 5):
            u = t+1
            lift = {column(g): g for a in range(u, -1, -2) for g in sorted(sh[a])}
            points = sorted({column(g) for a in range(t, -1, -2) for g in sh[a]})
            k = 29*t//52
            ball = set.union(*sh[2*k::-2])
            positive = diff = count = 0
            for p in points[::max(1, len(points)//13)]:
                h = next(h for h in range(t+1) if coefficients(p, h) is not None)
                a = coefficients(p, h)
                g = transpose(lift[p])
                for q in points[::max(1, len(points)//19)]:
                    b = coefficients(q, t)
                    for i in range(8):
                        qi = column(mul(powers[i], lift[q]))
                        expected = mul(g, lift[qi]) in ball
                        given = lib.check_short(t, h, a, b, i, k)
                        positive += expected
                        count += 1
                        diff += expected != given
            wr.writerow(["[NUMERICAL]", t, count, positive, diff])
            assert diff == 0


def main():
    ints = np.ctypeslib.ndpointer(np.int32, flags="C_CONTIGUOUS")
    reals = np.ctypeslib.ndpointer(np.float64, flags="C_CONTIGUOUS")
    countmap = {}
    with (R24 / "angular_bands.csv").open() as src:
        for r in csv.DictReader(src):
            countmap[int(r["t"]), int(r["j"])] = int(r["count"])
    old = old_centres()
    with tempfile.TemporaryDirectory(dir=CODE) as temp:
        libfile = Path(temp) / "g5.dylib"
        subprocess.run(["clang", "-O3", "-dynamiclib", str(CODE / "g5.c"), "-o", str(libfile)],
                       env=dict(os.environ, TMPDIR=temp), check=True)
        lib = ct.CDLL(str(libfile))
        lib.compute_g5.argtypes = [ct.c_int]*3 + [ints, ints, reals, ct.c_int, reals,
                                                 ct.c_int, ct.c_uint64, reals]
        lib.compute_g5.restype = None
        check_short(lib, ints)
        with ((DATA / "g5.csv").open("w") as dest,
              (DATA / "g5_max.csv").open("w") as maxfile):
            maxwr = csv.writer(maxfile, lineterminator="\n")
            maxwr.writerow("tag t M H bands argmax_clean max_clean min_clean positive_O max_O_over_D unpruned_upper_over_N_10_13".split())
            wr = csv.writer(dest, lineterminator="\n")
            wr.writerow("tag t centre index x y z M j H B sampled exhaustive A D O E0 E1 E2 E3 E4 clean_excess stderr B2_over_H".split())
            for t in range(11, 31):
                n = 2**t
                m = math.floor(2**(5*t/13))
                h = m//16
                r = math.ceil(math.log(2*n))
                assert 16*r/h > math.pi/8
                targets = list(centres(t, old))
                bands = [int(m*min(abs(a) for a in x)) for _, _, x in targets]
                whole = [j for tt, j in countmap if tt == t]
                js = np.array(whole if t <= 16 else sorted(set(bands)), dtype=np.int32)
                bs = np.array([countmap[t, j] for j in js], dtype=np.int32)
                positive = np.arange(1, math.floor(1.75*h)+1)/h
                weights = np.r_[1., 2*irwinhall(r).sf(2*r*(positive-1.5)+r/2)]/h
                modes = len(weights)-1
                nodes = np.zeros(GRID+1)
                nodes[0], nodes[1:modes+1] = weights[0], weights[1:]/2
                kernel = np.r_[dct(nodes, type=1, workers=1), 0.]
                result = np.zeros((len(js), 10))
                lib.compute_g5(t, m, len(js), js, bs, weights, modes,
                               kernel, GRID, (2**24 if t <= 16 or t >= 28 else SAMPLES), result)
                if t <= 16:
                    assert np.all(result[:, 9] == 1)
                    cleaned = result[:, 0]-result[:, 1]-result[:, 2:7].sum(axis=1)
                    off = result[:, 0]-result[:, 1]
                    ibest = int(cleaned.argmax())
                    maxwr.writerow(["[NUMERICAL]", t, m, h, len(js), js[ibest], cleaned[ibest],
                                    min(cleaned), int(np.count_nonzero(off > 0)),
                                    max(off/result[:, 1]), max(result[:, 0])/n**(10/13)])
                else:
                    with (R24 / "angular_maxima.csv").open() as src:
                        summary = next(r for r in csv.DictReader(src) if int(r["t"]) == t)
                    nr = int(summary["modes_8"])
                    up = float(summary["max_rms_8"])+float(summary["interp_bound"])
                    maxwr.writerow(["[NUMERICAL]", t, m, h, len(whole), "", "", "", "", "",
                                    2*nr*up**2/(h*n**(10/13))])
                for j, (kind, idx, x) in zip(bands, targets):
                    b = int(np.searchsorted(js, j))
                    a, diagonal, zero, gap, gcd, short, conjugate, se, ns, exhaustive = result[b]
                    equal = diagonal+zero
                    removed = np.array([equal, gap, gcd, short, conjugate])
                    wr.writerow(["[NUMERICAL]", t, kind, idx, *x, m, j, h, int(bs[b]),
                                 int(ns), int(exhaustive), a, diagonal, a-diagonal,
                                 *removed, a-removed.sum(), se, int(bs[b])**2/h])
                dest.flush()


if __name__ == "__main__":
    main()
