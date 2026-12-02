import os

for name in ("OPENBLAS_NUM_THREADS", "OMP_NUM_THREADS", "MKL_NUM_THREADS",
             "VECLIB_MAXIMUM_THREADS", "NUMEXPR_NUM_THREADS"):
    os.environ[name] = "1"

import csv
import itertools
import math
import sys
from functools import lru_cache
from pathlib import Path

import numpy as np
from numpy.polynomial import chebyshev, legendre
from scipy.fft import dct
from scipy.special import eval_jacobi


LEVELS = (3, 6, 9, 12)
PRIME_LIMIT = 10_000_000


def prime_table(limit):
    sieve = np.ones(limit + 1, dtype=bool)
    sieve[:2] = False
    for p in range(2, math.isqrt(limit) + 1):
        if sieve[p]:
            sieve[p*p::p] = False
    return np.flatnonzero(sieve)


def alpha_product(primes):
    p = primes[primes > 2]
    split = (p % 8 == 1) | (p % 8 == 7)
    q = np.where(split, p, p*p)
    chi = np.where(q % 4 == 1, 1, -1)
    term = np.log1p(-4.0 / (q.astype(float) + chi)**2)
    return math.exp(float(np.sum(np.where(split, 2*term, term))))


def trial_factor(n, primes):
    for p in primes:
        if p*p > n:
            break
        if n % p == 0:
            exponent = 0
            while n % p == 0:
                n //= p
                exponent += 1
            yield p, exponent
    if n > 1:
        yield n, 1


def correction_function(primes):
    @lru_cache(None)
    def correction(a, b, multiplicity):
        n = abs(a*a - 2*b*b)
        n //= n & -n
        common = math.gcd(a, b)
        factors = []
        for p, e in trial_factor(n, primes):
            if p % 8 in (1, 7):
                v = 0
                while common % p == 0:
                    common //= p
                    v += 1
                factors.extend(((p, v), (p, e-v)))
            else:
                factors.append((p*p, e//2))
        result = 1.0
        for q, e in factors:
            chi = 1 if q % 4 == 1 else -1
            # beta / alpha = (q^2-1) / ((q+chi)^2-4).
            ratio = (q*q-1) / ((q+chi)**2-4)
            result *= 1 + multiplicity * ratio * (1.0-q**(-e))/(q-1)
        return result
    return correction


def dyadic_covariance(a, b, t):
    classes = [(t, 0, 0, 4/3)]
    for v in range(t):
        bit = (t + v + (v == t-1)) % 2
        scale = 1 << (v//2)
        ca, cb = (2*scale*bit, scale) if v % 2 else (scale, scale*bit)
        classes.append((v+2, ca, cb, 4/3*(1+(v > 0))))
    result = np.zeros(len(a))
    for left, right in itertools.product(classes, repeat=2):
        i, ax, bx, gx = left
        j, ay, by, gy = right
        k = min(i, j)
        compatible = (((a+ax-ay) % (1 << ((k+1)//2)) == 0) &
                      ((b+bx-by) % (1 << (k//2)) == 0))
        result += math.ldexp(gx*gy, -max(i, j)) * compatible
    return result


def radial_density(j, degree, v):
    l = np.arange(1, degree+1)
    c = math.cos(1/j)
    b = (1+c)/(2*l)*eval_jacobi(l-1, 1, 1, c)
    coeff = np.r_[1, (2*l+1)*b**16]
    n = 2*degree+1
    x = np.cos(np.pi*(np.arange(n)+0.5)/n)
    y = legendre.legval(1-0.5*(1+x)**2, coeff)
    cheb = dct(y, type=2)/n
    cheb[0] *= 0.5
    anti = chebyshev.chebint(cheb)
    return (chebyshev.chebval(1, anti)-chebyshev.chebval(v-1, anti))/4


def evaluate(t, primes, alpha, pair_data):
    n = 1 << t
    s = math.sqrt(n)
    j = 2**(4*t/11)
    degree = math.ceil(24*j)
    rmax = 2*math.sin(min(math.pi, 16/j)/2)
    shifts = []
    for b in range(-math.ceil(2*s), math.ceil(2*s)+1):
        rb = math.sqrt(2)*b
        lo = math.ceil(max(-rb,rb-2*s))
        hi = math.floor(min(rmax*s-rb,rb+2*s))
        for a in range(lo, hi+1):
            if a == b == 0 or abs(a+rb) >= 2*s or abs(a-rb) >= 2*s:
                continue
            shifts.append((a,b))
    sa, sb = ((1 << (t//2), 0) if t % 2 == 0 else (0, 1 << (t//2)))
    correction = correction_function(primes)
    odd = np.array([correction(a,b,2)*correction(a+2*sa,b+2*sb,1)*
                    correction(a-2*sa,b-2*sb,1) for a, b in shifts])
    a, b = np.array(shifts).T
    v, w = (a+np.sqrt(2)*b)/s, (a-np.sqrt(2)*b)/s
    local = alpha * odd * dyadic_covariance(a,b,t)
    weights = 2*math.sqrt(8)/n * local * (2-np.abs(w))/4
    mass = float(weights @ radial_density(j,degree,v))
    # (1/2) sum_{l>L} (2l+1)(2J/(l+1))^16 <= (2J)^16/(14 L^14).
    radial_error = float(weights.sum())*(2*j)**16/(14*degree**14)
    prime_error = (abs(mass)+radial_error)*9/PRIME_LIMIT
    q = 2*n-1
    scale = n**(16/11)
    shift_excess = (mass-1)*q*q/scale
    residual = float(pair_data[t]["unequal_centered_trunc_over_W"])-shift_excess
    return ["[NUMERICAL]", t, j, degree, PRIME_LIMIT, len(a)*2, mass, radial_error,
            prime_error, shift_excess, residual]


def main():
    primes = prime_table(PRIME_LIMIT)
    alpha = alpha_product(primes)
    trial_primes = [int(p) for p in primes if 2 < p <= 512]
    data = Path(__file__).resolve().parents[1] / "data" / "pole_r3_direct.csv"
    with data.open() as stream:
        pair_data = {int(row["t"]): row for row in csv.DictReader(stream)}
    writer = csv.writer(sys.stdout, lineterminator="\n")
    writer.writerow(["tag","t","J","degree","prime_limit","shifts","model_over_q2",
                     "spectral_cutoff_bound","euler_cutoff_bound","model_excess_over_W",
                     "observed_minus_model_over_W"])
    for t in LEVELS:
        writer.writerow(evaluate(t, trial_primes, alpha, pair_data))


if __name__ == "__main__":
    main()
