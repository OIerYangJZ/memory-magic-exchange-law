import csv
import math
import os
from pathlib import Path
import subprocess
import sys

import numpy as np

CODE = Path(__file__).resolve().parent
OUT = CODE.parent
DATA = OUT / "data"
WORK = DATA / ".work"
BUILD = CODE / ".work"
ROOT = OUT.parent
R21 = ROOT / "research/rate3/astra_r21"
R22 = ROOT / "research/rate3/astra_r22"
TAG = "[NUMERICAL]"
CASES = [(k, t, math.exp2(t*(1 if k==3 else 2)/k)) for k, times in
         [(3, range(12, 49, 3)), (5, sorted({u for l in range(4, 17)
                                             for u in (5*l//2, (5*l+1)//2)}))]
         for t in times]
OMP = ["-Xpreprocessor", "-fopenmp", "-I/opt/homebrew/opt/libomp/include",
       "-L/opt/homebrew/opt/libomp/lib", "-lomp"]


def env(threads=12):
    return dict(os.environ, TMPDIR=str(BUILD), CLANG_MODULE_CACHE_PATH=str(BUILD),
                VECLIB_MAXIMUM_THREADS="1", OPENBLAS_NUM_THREADS="1",
                OMP_NUM_THREADS=str(threads), PYTHONDONTWRITEBYTECODE="1")


def build(src, name, shared=False):
    BUILD.mkdir(exist_ok=True)
    dst = BUILD/name
    subprocess.run(["clang", "-O3", "-ffp-contract=fast", "-fno-modules",
                    "-Wno-deprecated-declarations", *(["-L/Users/yangjinze/miniforge3/lib", "-Wl,-rpath,/Users/yangjinze/miniforge3/lib"] if shared else []), *OMP, "-framework", "Accelerate",
                    *(["-dynamiclib"] if shared else []), str(src), "-o", str(dst)],
                   check=True, env=env(), timeout=180)
    return dst


def vecpath(t, j):
    return WORK/f"v_{t}_{int(j)//2*2}.bin"


def vectors():
    WORK.mkdir(exist_ok=True)
    exe = build(CODE/"vectors.c", "vectors")
    cases = [(t, int(j)//2*2, vecpath(t,j)) for _,t,j in CASES]
    config = "".join(f"{t} {j} {p}\n" for t,j,p in cases)
    for low in range(2,65537,2048):
        high = min(low+2046,65536)
        subprocess.run([exe,str(low),str(high)],input=config,text=True,check=True,
                       env=env(14 if high<=32768 else 10),timeout=13950)
        (WORK/"vector_degree").write_text(f"{high}\n")


def table(name, fields, rows):
    with (DATA/name).open("w", newline="") as f:
        w=csv.writer(f, lineterminator="\n")
        w.writerow(["tag", *fields.split()])
        for row in rows:
            w.writerow([TAG, *row])


if __name__=="__main__" and sys.argv[1]=="vectors":
    vectors()
