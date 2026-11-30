# Copied from research/rate3/Astra/ on 2026-10-06; unchanged (see ASTRA_README.md).
"""Scaled recurrence; no high-degree factorials.  Build the accompanying C++ file.

    c++ -O3 -std=c++17 -shared -fPIC stable_harmonics.cpp -o libstable_harmonics.so
"""
from pathlib import Path
import ctypes
import numpy as np
_LIB=None

def d4_polar(j:int,theta:np.ndarray)->np.ndarray:
    global _LIB
    if j<0:raise ValueError('negative degree')
    if _LIB is None:
        _LIB=ctypes.CDLL(str(Path(__file__).with_name('libstable_harmonics.so')))
        _LIB.d4_harmonics.argtypes=[ctypes.c_int,ctypes.c_size_t,
          np.ctypeslib.ndpointer(dtype=np.float64,flags='C_CONTIGUOUS'),
          np.ctypeslib.ndpointer(dtype=np.float64,flags='C_CONTIGUOUS')]
        _LIB.d4_harmonics.restype=ctypes.c_int
    theta=np.ascontiguousarray(theta,dtype=np.float64).reshape(-1)
    if not np.all(np.isfinite(theta)):
        raise ValueError('angles must be finite')
    result=np.empty((j//4+1,len(theta)),dtype=float)
    ret=_LIB.d4_harmonics(j,len(theta),theta,result)
    if ret or not np.all(np.isfinite(result)):
        raise ArithmeticError(f'harmonic recurrence failed: {ret}')
    return result
