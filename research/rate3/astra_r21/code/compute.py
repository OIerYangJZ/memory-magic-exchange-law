import csv
import ctypes
import math
import os
from pathlib import Path
import resource
import signal
import subprocess
import sys
import tempfile
import time

for key in ("OPENBLAS_NUM_THREADS", "VECLIB_MAXIMUM_THREADS", "OMP_NUM_THREADS",
            "BLIS_NUM_THREADS", "MKL_NUM_THREADS"):
    os.environ[key] = "4" if key == "OMP_NUM_THREADS" else "1"
sys.dont_write_bytecode = True
import numpy as np
from scipy.linalg import eigh

CODE = Path(__file__).resolve().parent
DATA = CODE.parent / "data"
CACHE = CODE.parents[1] / "research/rate3/numerics/data/astra_spectral/spectral_data"
PYTHON = "/Users/yangjinze/miniforge3/bin/python3"
F64 = np.ctypeslib.ndpointer(dtype=np.float64, flags="C_CONTIGUOUS")
I16 = np.ctypeslib.ndpointer(dtype=np.int16, flags="C_CONTIGUOUS")
Z = np.array([0., 0., 1.])


def write_csv(name, header, rows):
    with (DATA / name).open("w", newline="") as file:
        writer = csv.writer(file, lineterminator="\n")
        writer.writerow(["tag", *header.split()])
        writer.writerows(("[NUMERICAL]", *row) for row in rows)


def compile_c(tmp, stem, shared):
    dest = Path(tmp) / (stem + (".dylib" if shared else ""))
    base = ["clang", "-O3", "-fno-modules"]
    if shared:
        base.append("-dynamiclib")
    omp = ["-Xpreprocessor", "-fopenmp", "-I/opt/homebrew/opt/libomp/include",
           "-L/opt/homebrew/opt/libomp/lib", "-lomp"]
    env = {**os.environ, "TMPDIR": str(tmp), "CLANG_MODULE_CACHE_PATH": str(tmp)}
    for flags in (([],) if shared else (omp, [])):
        trial = subprocess.run(base + flags + [str(CODE / (stem + ".c")), "-o", str(dest)],
                               capture_output=True, env=env)
        if trial.returncode == 0:
            if shared:
                lib = ctypes.CDLL(str(dest))
                if stem == "zonal":
                    lib.quarter_turn.argtypes = [ctypes.c_int, F64]
                return lib
            return dest
    raise RuntimeError(trial.stderr.decode())


def unit(p):
    a = np.asarray(p, dtype=float)
    return a / np.linalg.norm(a, axis=-1, keepdims=True)


def fold(p):
    # Even degree and Clifford-invariance allow all signed permutations.
    return np.sort(np.abs(unit(p)), axis=-1)[..., ::-1].copy()


def polar_basis(points, max_j):
    xyz = fold(points)
    z = xyz[:, 2]
    sine = np.hypot(xyz[:, 0], xyz[:, 1])
    phi = np.arctan2(xyz[:, 1], xyz[:, 0])
    orders = np.arange(0, max_j + 1, 4)
    cosines = np.cos(orders[:, None]*phi)
    cosines[1:] *= math.sqrt(2)
    prev = np.zeros_like(cosines)
    curr = np.zeros_like(cosines)
    curr[0] = 1
    diagonal = np.ones(len(z))
    for j in range(1, max_j + 1):
        diagonal *= sine * math.sqrt((2*j+1)/(2*j))
        count = (j-1)//4 + 1
        m = orders[:count]
        den = j*j-m*m
        aa = np.sqrt((4*j*j-1)/den)
        bb = np.sqrt((2*j+1)*((j-1)**2-m*m)/((2*j-3)*den))
        prev[:count] = (aa[:, None]*z)*curr[:count] - bb[:, None]*prev[:count]
        if j % 4 == 0:
            prev[count] = diagonal
        curr, prev = prev, curr
        if j % 2 == 0:
            n = j//4+1
            yield j, curr[:n]*cosines[:n]


def model(j, lib):
    n = j//4 + 1
    r = np.empty((n, n))
    if lib.quarter_turn(j, r):
        raise ValueError(j)
    q = (np.eye(n) + 2*r)/3
    asym = np.max(abs(q-q.T))
    q = (q+q.T)/2
    vals, vecs = eigh(q, driver="evd", check_finite=False)
    v = vecs[:, vals > .5]
    dim = sum((j-6*b) % 4 == 0 for b in range(j//6+1))
    err = max(asym, np.max(np.minimum(abs(vals), abs(1-vals))))
    if v.shape[1] != dim or err > 1e-9:
        raise ArithmeticError((j, dim, err))
    sign = (-1.)**np.arange(n)
    a = 3*(v.T*sign)@v
    lam, f = eigh(a, driver="evd", check_finite=False)
    if np.max(abs(lam), initial=0) > math.sqrt(8) + 1e-10:
        raise ArithmeticError(j)
    return lam, v@f, err


def energy(points, left, right, cutoffs, lib):
    by_t = {}
    for t, cutoff in cutoffs:
        by_t.setdefault(t, set()).add(cutoff)
    totals = {t: np.zeros(len(left)) for t in by_t}
    saved = {}
    errors = []
    max_j = max(c for _, c in cutoffs)
    for j, basis in polar_basis(points, max_j):
        path = CACHE / f"j{j:04d}.npz"
        if path.exists():
            with np.load(path) as data:
                lam, f = data["lam"], data["F"]
            if j in (4, 12, 128, 256, 768, 1000):
                newlam, newf, err = model(j, lib)
                diff = np.max(abs((f*lam)@f.T-(newf*newlam)@newf.T))
                if diff > 1e-9:
                    raise ArithmeticError((j, diff))
                errors.append((j, err, diff))
        else:
            lam, f, err = model(j, lib)
            errors.append((j, err, None))
        axes = f.T@basis
        products = axes[:, left]*axes[:, right]
        x = lam/math.sqrt(2)
        older, newer = np.ones_like(lam), x.copy()
        active = [t for t in by_t if j <= max(by_t[t])]
        polynomials = {}
        for t in range(max(active)+1):
            if t in active:
                polynomials[t] = older
            older, newer = newer, x*newer-older
        values = np.stack([polynomials[t] for t in active])@products
        for row, t in enumerate(active):
            totals[t] += values[row]**2/(2*j+1)
            for cap in (j, j+1):
                if cap in by_t[t]:
                    saved[t, cap] = totals[t].copy()/cap
    if set(cutoffs) != set(saved) or not all(np.all(np.isfinite(v)) for v in saved.values()):
        raise ArithmeticError("cutoff")
    return saved, errors


def validation(tmp):
    rng = np.random.default_rng(20261130)
    points = np.vstack((Z, unit(rng.normal(size=(64, 3)))))
    left = np.r_[0, np.arange(1, 65, 2)]
    right = np.r_[0, np.arange(2, 65, 2)]
    times = [12,14,15,16,18,20,21,22,24]
    cutoffs = [(t, math.floor(2**(t/3))) for t in times] + [(21, 1000), (24, 1000)]
    lib = compile_c(tmp, "zonal", True)
    saved, _ = energy(points, left, right, cutoffs, lib)
    target = {12:.914, 15:2.368, 18:2.646, 21:3.367, 24:5.874}
    rows = []
    generic_rows = []
    exe = compile_c(tmp, "zonal", False)
    for t, j in cutoffs:
        root, *randoms = saved[t, j]
        reference = target.get(t) if j != 1000 else None
        if reference is not None and abs(reference-root) >= .0005:
            raise ArithmeticError((t, j, reference, root))
        nominal = 2**(t/3) if j != 1000 else 1000.
        scale = j/nominal
        for i, v in enumerate(randoms, 1):
            enum = None
            if i == 12 and t == 21 and j == 128:
                args = [str(n) for n in (t,j,*points[left[i]],*points[right[i]])]
                result = subprocess.run([exe,*args],check=True,capture_output=True)
                last = result.stdout.splitlines()[-1].split(b",")
                enum = float(last[2])/(2**t*nominal)
                if abs(enum-v*scale) > 1e-8:
                    raise ArithmeticError(enum)
            generic_rows.append((t,nominal,j,i,*points[left[i]],*points[right[i]],v*scale,enum))
        word = []
        for i in (0, 1):
            if j != 1000 and (i == 0 or t <= 21):
                args = [str(x) for x in (t, j, *points[left[i]], *points[right[i]])]
                with subprocess.Popen([exe, *args], stdout=subprocess.PIPE) as proc:
                    series = np.loadtxt(proc.stdout, delimiter=",", ndmin=2)
                if proc.returncode or series[0,1] != 24*(2**(t+1)-1):
                    raise ArithmeticError(t)
                value = series[-1,2]/(2**t*j)
                if abs(value-saved[t,j][i]) > 1e-8:
                    raise ArithmeticError((t, j, i, value))
                word.append(value)
            else:
                word.append(None)
        rows.append((t,nominal,j,reference,root*scale,None if word[0] is None else word[0]*scale,
                     randoms[0]*scale,None if word[1] is None else word[1]*scale,
                     np.median(randoms)*scale,len(randoms)))
    if not .025 < np.median(saved[24,1000][1:]) < .05:
        raise ArithmeticError("generic")
    write_csv("validation_generic.csv","t J cutoff pair x1 x2 x3 y1 y2 y3 E_over_NJ word_E_over_NJ",generic_rows)
    write_csv("validation.csv","t J cutoff reference_root spectral_root word_root generic_pair_1 word_generic_pair_1 generic_median n_generic",rows)


def high_degrees(tmp):
    lib = compile_c(tmp,"zonal",True)
    exe = compile_c(tmp,"zonal",False)
    rng = np.random.default_rng(20261130)
    xy = unit(np.array([Z,[1e-4,3e-5,1.],*rng.normal(size=(4,3)),
                        [1.,1.,0.],[1.,1.,1.]]))
    js = (128,768,1000,1024,1536,2000)
    ts = (0,1,3,8)
    direct = {}
    for t in ts:
        for i in range(len(xy)//2):
            args = [str(n) for n in (t,max(js),*xy[2*i],*xy[2*i+1])]
            with subprocess.Popen([exe,*args],stdout=subprocess.PIPE) as proc:
                az = np.loadtxt(proc.stdout,delimiter=",")
            if proc.returncode or az[0,1] != 24*(2**(t+1)-1):
                raise ArithmeticError(t)
            for j in js:
                direct[t,i,j] = az[j,1]/(24*2**(t/2))
    rows = []
    for j,basis in polar_basis(xy,max(js)):
        if j not in js:
            continue
        lam, f, err = model(j,lib)
        values = f.T@basis
        a, b = np.ones_like(lam), lam/math.sqrt(2)
        for t in range(max(ts)+1):
            if t in ts:
                v = a@(values[:,::2]*values[:,1::2])/(2*j+1)
                for i,w in enumerate(v):
                    ref = direct[t,i,j]
                    if abs(ref-w)>2e-8:
                        raise ArithmeticError((t,j,i,ref,w))
                    rows.append((t,j,i,*xy[2*i],*xy[2*i+1],ref,w,abs(ref-w),err))
            a,b = b,lam/math.sqrt(2)*b-a
    write_csv("degree_checks.csv","t j pair x1 x2 x3 y1 y2 y3 word_value spectral_value abs_error projector_error",rows)


def main():
    start = time.monotonic()
    signal.alarm(10700)
    qos = ctypes.CDLL(None)
    if sys.platform == "darwin":
        if qos.pthread_set_qos_class_self_np(9,0):
            raise RuntimeError("QoS")
    mode = sys.argv[1]
    with tempfile.TemporaryDirectory(dir=CODE) as tmp:
        if mode == "validate":
            validation(tmp)
        elif mode == "degrees":
            high_degrees(tmp)
        else:
            from samples import run
            run(mode, tmp)
    peak = resource.getrusage(resource.RUSAGE_SELF).ru_maxrss
    children = resource.getrusage(resource.RUSAGE_CHILDREN).ru_maxrss
    run_id = {"validate":0,"energy":1,"caps":2,"degrees":3}[mode]
    measurements = DATA/"resources.csv"
    rows = {}
    if measurements.exists():
        with measurements.open() as source:
            for item in csv.DictReader(source):
                rows[int(item["run"])] = [item[k] for k in ("run","requested_nice","effective_nice",
                      "pthread_qos","seconds","peak_self_bytes","peak_child_bytes")]
    rows[run_id] = [run_id,10,os.getpriority(os.PRIO_PROCESS,0),qos.qos_class_self(),
                    time.monotonic()-start,peak,children]
    write_csv("resources.csv","run requested_nice effective_nice pthread_qos seconds peak_self_bytes peak_child_bytes",
              (rows[k] for k in sorted(rows)))
    if max(peak, children) >= 28*10**9:
        raise MemoryError(peak)


if __name__ == "__main__":
    main()
