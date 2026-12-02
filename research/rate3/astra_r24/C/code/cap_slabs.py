import csv
import ctypes
import math
import os
from pathlib import Path
import struct
import subprocess
import sys
import tempfile

for name in ('OPENBLAS_NUM_THREADS', 'OMP_NUM_THREADS', 'MKL_NUM_THREADS',
             'VECLIB_MAXIMUM_THREADS', 'NUMEXPR_NUM_THREADS'):
    os.environ[name] = '1'
import numpy as np
from scipy.fft import dct, idct

HERE = Path(__file__).resolve().parent
RATE = HERE.parent.parent / 'research' / 'rate3'
DOUBLE_POINTER = ctypes.POINTER(ctypes.c_double)


def pointer(arr):
    return arr.ctypes.data_as(DOUBLE_POINTER)


def fft_moments(masses):
    scaled = masses.copy()
    scaled[1:-1] *= 0.5
    return dct(scaled, type=1, workers=1)


def inverse_masses(moments):
    masses = idct(moments, type=1, workers=1)
    masses[1:-1] *= 2
    return masses


def generic_grid(states, axis, grid):
    axis = axis / np.linalg.norm(axis)
    first = np.zeros(grid + 1)
    # theta_i = i*pi/(2*grid), k-6,...,k+7 are the fourteen interpolation nodes.
    denominators = [(-1)**(13-i) * math.factorial(i) * math.factorial(13-i) for i in range(14)]
    for offset in range(0, len(states), 65536):
        u = np.abs(states[offset:offset + 65536] @ axis)
        k = (2*grid/math.pi) * np.arccos(np.minimum(1, u))
        lo = np.floor(k).astype(np.int64) - 6
        v = k - lo
        left = [np.ones(len(k))]
        for i in range(13):
            left.append(left[-1] * (v-i))
        right = np.ones(len(k))
        for i in reversed(range(14)):
            index = np.abs(lo+i)
            index = np.minimum(index, 2*grid-index)
            weight = left[i] * right / denominators[i]
            first += np.bincount(index, weights=weight, minlength=grid+1)
            right *= v-i
    return first, 2*first


def cap_power(radius, degree):
    c = math.cos(radius)
    previous, current = 1, c
    multipliers = np.ones(degree+1)
    multipliers[1] = ((1+c)/2)**16
    for n in range(1, degree):
        multipliers[n+1] = ((1+c)*current/2)**16
        previous, current = current, ((2*n+3)*c*current-n*previous)/(n+3)
    return multipliers


def summarize(t, axis_id, J, degree, grid, first, second, library):
    N = 2**t
    q = 2*N-1
    scale = N*J**1.25
    if abs(first.sum()-6*q) > 1e-10*q:
        raise ArithmeticError((t, axis_id, first.sum()))
    moments = fft_moments(first)[:degree//2+1] / 6
    indices = np.arange(len(moments), dtype=np.float64)
    moments -= q / (1-4*indices**2)
    alpha = np.ones(degree+1)
    alpha[1:] = np.cumprod(1-0.5/np.arange(1,degree+1))
    multiplier = cap_power(1/J, degree)
    energy = np.zeros(degree+1)
    for j in range(2, degree+1, 2):
        k = j//2
        moment = (2*np.dot(alpha[:k]*alpha[j:k:-1], moments[k:0:-1])
                  + alpha[k]**2 * moments[0])
        energy[j] = (2*j+1)*moment**2
    compressed = inverse_masses(fft_moments(second)[:degree+1].copy()) / 36
    diagonal = ctypes.c_double()
    if library.cap_diagonal(degree, degree, pointer(compressed),
                            pointer(multiplier), ctypes.byref(diagonal)):
        raise MemoryError()
    smooth = np.dot(multiplier, energy)
    # |b_j| <= 2*J/(j+1), sum_{j>d} (2j+1)/(j+1)^16 <= d^(-14)/7.
    tail = N*(t+1)**2 * (2*J)**16 / (7*degree**14)
    diag_tail = second.sum()/36 * (2*J)**16 / (7*degree**14)
    return ('[NUMERICAL]', t, axis_id, J, degree, grid, q*q/scale,
            sum(energy[:int(J)+1])/scale, smooth/scale, diagonal.value/scale,
            (smooth-diagonal.value)/scale, tail/scale, diag_tail/scale)


def main():
    writer = csv.writer(sys.stdout, lineterminator='\n')
    writer.writerow(('tag','t','axis','J','degree','grid','q2_over_W','sharp_over_W',
                     'smooth_trunc_over_W','equal_trunc_over_W','unequal_centered_trunc_over_W',
                     'smooth_tail_bound_over_W','equal_tail_bound_over_W'))
    with tempfile.TemporaryDirectory(dir=HERE) as build:
        build = Path(build)
        os.environ['TMPDIR'] = str(build)
        os.environ['CLANG_MODULE_CACHE_PATH'] = str(build)
        lat = build / 'latitude'
        states_lib = build / 'states.dylib'
        diag_lib = build / 'diagonal.dylib'
        omp = ['-Xpreprocessor','-fopenmp','-I/opt/homebrew/opt/libomp/include',
               '-L/opt/homebrew/opt/libomp/lib','-lomp']
        subprocess.run(['clang','-O3',RATE/'astra_r22/code/latitude.c',*omp,'-o',lat],check=True)
        subprocess.run(['clang','-O3','-dynamiclib',RATE/'astra_r21/code/caps.c','-o',states_lib],check=True)
        subprocess.run(['clang','-O3','-dynamiclib',HERE/'cap_moments.c','-o',diag_lib],check=True)
        caps = ctypes.CDLL(str(states_lib))
        caps.cap_states.restype = ctypes.c_int64
        caps.cap_states.argtypes = [ctypes.c_int, ctypes.c_int64, DOUBLE_POINTER,
                                    ctypes.POINTER(ctypes.c_int16)]
        library = ctypes.CDLL(str(diag_lib))
        library.cap_diagonal.argtypes = [ctypes.c_int, ctypes.c_int, DOUBLE_POINTER,
                                         DOUBLE_POINTER, DOUBLE_POINTER]
        for t in map(int, sys.argv[1:] or [8,12,16,20,24,27,30]):
            J = 2**(4*t/11)
            degree = 2*math.ceil(8*J)
            grid = 1 << math.ceil(math.log2(12*degree))
            raw = subprocess.check_output([lat,str(t),str(grid)],timeout=3600)
            count, levels = struct.unpack_from('QQ', raw)
            assert count == 12*2**t-6 and levels > 0
            first, second = np.frombuffer(raw,dtype=np.float64,offset=16).reshape(2,grid+1)
            writer.writerow(summarize(t,0,J,degree,grid,first,second,library))
            if t<=16:
                states = np.empty((count,3))
                heights = np.empty(count,dtype=np.int16)
                reported = caps.cap_states(t,count,pointer(states),
                             heights.ctypes.data_as(ctypes.POINTER(ctypes.c_int16)))
                assert reported == count
                axes = [np.array([1,math.sqrt(3),math.sqrt(5)]),
                        np.array([math.sqrt(3)/2**t,math.sqrt(5)/2**t,1])]
                for axis_id, axis in enumerate(axes,1):
                    first, second = generic_grid(states,axis,grid)
                    writer.writerow(summarize(t,axis_id,J,degree,grid,first,second,library))
            sys.stdout.flush()


if __name__ == '__main__':
    main()
