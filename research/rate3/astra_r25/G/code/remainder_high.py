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
from remainder import HERE, DATA, RATE, cap_power, axes
sys.path.insert(0,str(RATE/'astra_r21/code'))
from compute import polar_basis
os.environ['OMP_NUM_THREADS'] = '1'

TIMES = range(3,31)

def cases():
    return [(t,axis,x) for t in TIMES for axis,x in axes(t)]

def measure(lib):
    runs = cases()
    times = np.array([case[0] for case in runs],dtype=np.int32)
    xyz = np.array([case[2] for case in runs])
    ncases = len(runs)
    cut = {t:2*math.ceil(1.65*2**(4*t/11)) for t in TIMES}
    jmax = max(cut.values())
    moments = np.zeros((jmax//2+1,ncases))
    for j,basis in polar_basis(xyz,jmax):
        buf = np.ascontiguousarray(basis.T)
        lib.modes(j,max(times),ncases,times,buf,moments[j//2])
    with (DATA/'remainder_modes.csv').open('w') as f:
        wr=csv.writer(f,lineterminator='\n')
        wr.writerow('tag t axis J x y z degree S_trunc_over_W tail_over_W'.split())
        for i,(t,k,x) in enumerate(runs):
            N = 2**t
            J = N**(4/11)
            deg = cut[t]
            large = 2*math.ceil(12*J)
            b = cap_power(1/J,large)[::2]
            wt = (4*np.arange(len(b))+1)*b
            energy = np.dot(wt[:deg//2+1],moments[:deg//2+1,i]**2)/J**1.25
            tail = (t+1)**2*(sum(wt[deg//2+1:])+(2*J)**16/(7*large**14))/J**1.25
            wr.writerow(('[NUMERICAL]',t,k,J,*x,deg,energy,tail))

if __name__=='__main__':
    with tempfile.TemporaryDirectory(dir=HERE) as tmp:
        so = Path(tmp)/'m.dylib'
        omp = ['-Xpreprocessor','-fopenmp','-I/opt/homebrew/opt/libomp/include',
               '-L/opt/homebrew/opt/libomp/lib','-lomp']
        subprocess.run(['clang','-O3','-fno-modules','-Wno-deprecated-declarations','-dynamiclib',
                        HERE/'remainder_modes.c',*omp,'-framework','Accelerate','-o',so],
                       check=True,env=dict(os.environ,TMPDIR=tmp,CLANG_MODULE_CACHE_PATH=tmp))
        lib=ctypes.CDLL(str(so))
        arr=np.ctypeslib.ndpointer(np.float64, flags='C_CONTIGUOUS')
        ia=np.ctypeslib.ndpointer(np.int32, flags='C_CONTIGUOUS')
        lib.modes.argtypes=[ctypes.c_int]*3+[ia,arr,arr]
        measure(lib)
