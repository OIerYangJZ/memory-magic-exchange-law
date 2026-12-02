import csv
import ctypes
import math
import os
from pathlib import Path
import subprocess
import sys
import tempfile

sys.dont_write_bytecode = True
from cap_slabs import HERE, RATE, DOUBLE_POINTER, pointer
import mpmath
import numpy as np


class Coordinates:
    def __init__(self, t):
        self.s = 2**(t//2)
        numerator = []
        for b in range(-self.s, self.s+1):
            for a in range(-self.s, self.s+1):
                if (self.s-abs(a))**2 >= 2*b*b:
                    numerator.append((a,b))
        self.numerator = sorted(numerator, key=lambda r: r[0]+math.sqrt(2)*r[1])
        self.values = np.array([(a+b*math.sqrt(2))/self.s for a,b in self.numerator])

    def verify_states(self, states):
        nvalues = len(self.values)
        integer_labels = np.asarray(self.numerator, dtype=np.int64)
        packed = np.zeros(len(states), dtype=np.int64)
        rational_norm = np.zeros_like(packed)
        irrational_norm = np.zeros_like(packed)
        for x in states.T:
            right = np.clip(self.values.searchsorted(x), 0, nvalues-1)
            left = np.maximum(0, right-1)
            closest = np.where(np.abs(x-self.values[left]) < np.abs(x-self.values[right]),
                               left, right)
            assert np.max(np.abs(self.values[closest]-x)) < 2**-45
            a, b = integer_labels[closest].T
            rational_norm += a*a+2*b*b
            irrational_norm += a*b
            packed = packed*nvalues+closest
        assert nvalues**3 < 2**63
        assert np.all(rational_norm == self.s**2) and np.all(irrational_norm == 0)
        assert len(np.unique(packed)) == len(states)

    def recover(self, x):
        right = int(self.values.searchsorted(x))
        choices = range(max(0,right-1), min(len(self.values),right+1))
        idx = min(choices, key=lambda i: abs(x-self.values[i]))
        assert abs(self.values[idx]-x)<2**-40
        a,b = self.numerator[idx]
        return (a+b*mpmath.iv.sqrt(2))/self.s


def refined_pair(coordinates, states, left, right, axis_id, t, scale_id):
    iv = mpmath.iv
    N = 2**t
    for digits in (35,70,140):
        iv.dps = digits
        if axis_id == 0:
            axis = (0,0,1)
        elif axis_id == 1:
            axis = (1,iv.sqrt(3),iv.sqrt(5))
        else:
            axis = (iv.sqrt(3)/N,iv.sqrt(5)/N,1)
        norm = iv.sqrt(sum(a*a for a in axis))
        latitudes = [abs(sum(a*coordinates.recover(x) for a,x in zip(axis,states[k])))/norm
                     for k in (left,right)]
        gap = abs(latitudes[1]-latitudes[0])
        h = (iv.mpf(N)**(-iv.mpf(21)/11), iv.mpf(N)**(-iv.mpf(4)/11),
             2*iv.mpf(N)**(-iv.mpf(2)/11))[scale_id]
        if gap <= h:
            return 1
        if gap > h:
            return 0
    raise ArithmeticError((t,axis_id,scale_id,left,right))


def slab_rows(states, coordinates, t, axis_id, axis):
    N = 2**t
    q = 2*N-1
    J = N**(4/11)
    n = len(states)
    oriented = np.abs(states @ (axis/np.linalg.norm(axis)))
    order = np.argsort(oriented)
    u = oriented[order]
    index = np.arange(n)
    if axis_id == 0:
        ends = np.r_[0,np.flatnonzero(np.diff(u)>1/(4*N))+1,n]
        equal = int(np.sum(np.diff(ends)**2))
    else:
        equal = 2*n
    guard = 2**-38
    for scale_id, h in enumerate((N**(-21/11),1/J,2/math.sqrt(J))):
        lower = np.maximum(index+1,np.searchsorted(u,u+h-guard,side='left'))
        upper = np.maximum(index+1,np.searchsorted(u,u+h+guard,side='right'))
        corrections = 0
        for left in np.flatnonzero(upper>lower):
            for right in range(lower[left],upper[left]):
                corrections += refined_pair(coordinates,states,order[left],order[right],
                                            axis_id,t,scale_id)
        total = n+2*(int(np.sum(lower-index-1))+corrections)
        distinct = total-equal
        marginal_sum = np.sum(np.minimum(1,u+h)-np.maximum(0,u-h))/6
        haar = 2*h-h*h
        compensated = distinct/36-2*q*marginal_sum+q*q*haar
        yield ('[NUMERICAL]', t, axis_id, scale_id, h, n, equal, distinct,
               int(np.sum(upper-lower)), n*n*haar, marginal_sum, compensated,
               compensated/(N*J**1.25))


def main():
    writer = csv.writer(sys.stdout,lineterminator='\n')
    writer.writerow(('tag','t','axis','scale','eta','states','ordered_equal',
                     'ordered_unequal_in_slab','unordered_interval_checks',
                     'haar_ordered','marginal_sum','unequal_centered','unequal_centered_over_W'))
    with tempfile.TemporaryDirectory(dir=HERE) as build:
        build = Path(build)
        os.environ['TMPDIR'] = str(build)
        os.environ['CLANG_MODULE_CACHE_PATH'] = str(build)
        lib = build/'states.dylib'
        subprocess.run(['clang','-O3','-dynamiclib',RATE/'astra_r21/code/caps.c','-o',lib],check=True)
        caps = ctypes.CDLL(str(lib))
        caps.cap_states.argtypes = [ctypes.c_int, ctypes.c_int64, DOUBLE_POINTER,
                                    ctypes.POINTER(ctypes.c_int16)]
        caps.cap_states.restype = ctypes.c_int64
        for t in (8,12,16):
            n = 12*2**t-6
            states = np.empty((n,3))
            heights = np.empty(n,dtype=np.int16)
            count = caps.cap_states(t,n,pointer(states),heights.ctypes.data_as(ctypes.POINTER(ctypes.c_int16)))
            assert count == n
            coordinates = Coordinates(t)
            coordinates.verify_states(states)
            for axis_id, axis in enumerate(([0,0,1],[1,math.sqrt(3),math.sqrt(5)],
                                             [math.sqrt(3)/2**t,math.sqrt(5)/2**t,1])):
                writer.writerows(slab_rows(states,coordinates,t,axis_id,np.array(axis)))
                sys.stdout.flush()


if __name__ == '__main__':
    main()
