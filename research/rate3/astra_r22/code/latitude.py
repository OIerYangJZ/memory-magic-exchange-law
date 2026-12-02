import csv
import math
import os
from pathlib import Path
import struct
import subprocess
import sys

import numpy as np
from scipy.fft import dct, irfft

curves = [(1, 5), (1, 4), (3, 10), (1, 3), (2, 5)]
header = ('t', 'k_num', 'k_den', 'J', 'U', 'D', 'O', 'states', 'abs_latitudes')


def values(degree, alpha, grid):
    freq = np.arange(degree % 2, degree + 1, 2)
    spec = np.zeros(2 * grid + 1, dtype=complex)
    spec[freq] = alpha[(degree - freq)//2] * alpha[(degree + freq)//2]
    val = irfft(spec, norm='forward')[:grid+1].copy()
    spec[freq] *= 1j * freq
    deriv = irfft(spec, norm='forward')[:grid+1].copy()
    return val, deriv


def diag_kernel(degree, alpha, grid):
    p, dp = values(degree, alpha, grid)
    q, dq = values(degree+1, alpha, grid)
    th = np.arange(1,grid)* (np.pi/(2*grid))
    out = np.empty(grid+1)
    out[1:-1] = (degree+1)/2 * (
        (dp[1:-1]*q[1:-1]-p[1:-1]*dq[1:-1])/np.sin(th)
        + q[1:-1]*p[1:-1]/np.cos(th)) - 1
    out[0] = (degree+1)*(degree+2)/2 - 1
    out[-1] = -(degree+1)*dq[-1]*p[-1] - 1
    return out


def transform(t, grid, raw):
    js = [2.0**(p*t/q) for p,q in curves]
    jmax = int(max(js))
    states, latitudes = struct.unpack_from('QQ',raw)
    first, second = np.frombuffer(raw, dtype=np.float64,offset=16).reshape(2,grid+1)
    c = first.copy()
    c[1:-1] *= 0.5
    cm = dct(c,type=1)
    alpha = np.ones(jmax+2)
    idx = np.arange(1,jmax+2)
    alpha[1:] = np.cumprod(1-0.5/idx)
    energy = np.zeros(jmax+1)
    for j in range(2,jmax+1,2):
        k = j//2
        avg = 2*np.dot(alpha[:k]*alpha[j:k:-1], cm[k:0:-1])+alpha[k]**2*cm[0]
        energy[j] = (2*j+1)*(avg/6)**2
    cumulative = energy.cumsum()
    for (p,q), cutoff in zip(curves,js):
        j = 2*(int(cutoff)//2)
        denom = 2**t * cutoff
        total = cumulative[j]/denom
        diagonal = np.dot(diag_kernel(j,alpha,grid),second)/(36*denom)
        yield (t,p,q,'%.16g'%cutoff,'%.15g'%total,'%.15g'%diagonal,
               '%.15g'%(total-diagonal),states,latitudes)


if __name__ == '__main__':
    dest = csv.writer(sys.stdout, lineterminator='\n')
    dest.writerow(header)
    for arg in sys.argv[1:]:
        times = sorted(map(int,arg.split(',')),reverse=True)
        t = times[0]
        if times not in ([t],[t,t-1]) or (len(times)>1 and t%2):
            raise ValueError(times)
        oversample = int(os.getenv('OVERSAMPLE','12'))
        grid = 1 << math.ceil(math.log2(oversample * max(2,int(2.0**(2*t/5)))))
        exe = os.getenv('LATITUDE_BIN', Path(__file__).resolve().with_name('latitude_bin'))
        args = [exe,str(t),str(grid)] + (['pair'] if len(times)==2 else [])
        raw = subprocess.check_output(args)
        step = 16*(grid+2)
        if len(raw) != step * len(times):
            raise ValueError(len(raw))
        for i in reversed(range(len(times))):
            dest.writerows(transform(times[i],grid,raw[i*step:(i+1)*step]))
        sys.stdout.flush()
