#!/usr/bin/env python3
"""dsh17: weight-aspect Petersson route for the single-cap count.

Two computations, no external dependencies beyond numpy (scipy used if present):

(A) Legendre/spectral mass of the sharp Bloch cap.
    c_j = (P_{j-1}(a) - P_{j+1}(a))/2,  a = 1 - eps^2/2,  eps = 2^{-2t/5}.
    With lambda_j = sum_w P_j(z_w) and the proved Hecke/Weyl bound
    |lambda_j| <= (t+1) 2^{t/2} (Theorem tube, App. tube), the per-degree
    ("Ramanujan") bound for a cap is
        N_c <= (t+1) 2^{t/2} * sum_j |c_j| ,
    while the determinant bound is 1/eps.  We tabulate the L1 mass below the
    critical degree 1/eps, the mass retained, ||c||_2, and both bounds.

(B) Bessel factors of the weight-aspect Petersson formula over K = Q(sqrt2).
    A form of weight (2j+2, 2) contributes
        J_{2j+1}(x1) * J_1(x2),   x_i = 4 pi sqrt(m n) / |sigma_i c|,
    for m = n = n_t (so sqrt(m n) = 2^{t/2} at both places), and an ideal
    modulus c with |N c|^{-1/2}.  We locate the saddle x1 = 2j+1 and count
    the moduli near it.
"""
import numpy as np
from numpy.polynomial import legendre as L
try:
    from scipy.special import jv
except Exception:                                    # pragma: no cover
    jv = None


def table_A(ts=(10, 12, 14, 16, 18, 20, 24, 28, 32)):
    print("(A) sharp-cap Legendre coefficients, a = 1 - eps^2/2, eps = 2^{-2t/5}")
    print("  t     eps       1/eps     sum_{j<=J}|c_j|  sum_{j<=J}c_j"
          "   ||c||_2   sqrt(N)(t+1)sum|c|   1/eps        vol")
    for t in ts:
        eps = 2.0 ** (-2.0 * t / 5.0)
        J = int(np.ceil(1.0 / eps))
        a = 1.0 - eps * eps / 2.0
        P = L.legval(a, np.eye(J + 1))
        c = 0.5 * (np.concatenate(([0.0], P[:-1])) - np.concatenate((P[1:], [0.0])))
        if J >= 1:
            c[0] = 0.5 * (1.0 - P[1])
        l1 = np.abs(c).sum()
        s1 = c.sum()
        l2 = np.sqrt((c * c).sum())
        N = 2.0 ** t
        print("%3d  %.3e %8.2e   %14.4f  %14.4f  %9.3e   %11.3e  %9.2e  %9.2e"
              % (t, eps, 1.0 / eps, l1, s1, l2, np.sqrt(N) * (t + 1) * l1,
                 1.0 / eps, N * eps * eps))
    print()
    print("     sum_{j<=J}|c_j| -> 0.6180... (all c_j >= 0 below 1/eps);")
    print("     total mass sum_{j>=0} c_j = 1, so the tail j > 1/eps carries 0.3820...")


def table_B(ts=(20, 24, 28, 32)):
    if jv is None:
        print("(B) skipped: scipy unavailable")
        return
    print()
    print("(B) weight-aspect Petersson over K: Bessel factors J_{2j+1}(x1) J_1(x2)")
    print("    x_i = 4 pi 2^{t/2} / |sigma_i c| ;  order n = 2j+1 with j = 1/eps = 2^{2t/5}")
    print("  t     n=2j+1     |sigma1 c|_saddle   x1=n       J_n(n)      #moduli~|Nc| near saddle")
    for t in ts:
        eps = 2.0 ** (-2.0 * t / 5.0)
        j = 1.0 / eps
        n = 2.0 * j + 1.0
        # saddle x1 = n  =>  |sigma1 c| = 4 pi 2^{t/2}/n
        s1 = 4.0 * np.pi * 2.0 ** (t / 2.0) / n
        # moduli near the saddle with |sigma2 c| ~ 2^{t/2}: the pair (s1, 2^{t/2})
        # contributes ~s1*2^{t/2} ideals in the (sigma1,sigma2) box
        box = s1 * 2.0 ** (t / 2.0)
        print("%3d  %10.3e   %12.3e  %10.3e  %10.3e   %12.3e"
              % (t, n, s1, n, jv(int(round(n)) if n < 1e7 else 10 ** 6, n), box))
    print()
    print("    away from the saddle the sigma1 factor is exponentially small:")
    print("  t     x1/order   J_order(x1)     x2 (|sigma2 c|=2^{t/2})   J_1(x2)")
    for t in (28, 32):
        eps = 2.0 ** (-2.0 * t / 5.0)
        j = int(np.ceil(1.0 / eps))
        n = 2 * j + 1
        for r in (0.5, 0.9, 2.0):
            x1 = r * n
            x2 = 4.0 * np.pi
            print("%3d   %8.3f  %12.3e     %10.3f                %10.3e"
                  % (t, r, jv(n, x1), x2, jv(1, x2)))
    print()
    print("    J_1 at sigma2: no exponential decay (weight 2).")
    print("  t=32   |sigma2 c| = 2^{s t}   x2            J_1(x2)")
    for s in (0.0, 0.25, 0.5, 0.75, 1.0):
        x2 = 4.0 * np.pi * 2.0 ** (16.0 - s * 32.0)
        print("         s=%.2f                  %10.3e   %10.3e" % (s, x2, jv(1, x2)))


def table_C():
    """Crude size of the crude Kloosterman off-diagonal near the saddle."""
    print()
    print("(C) crude saddle accounting: (#moduli near saddle) x J_n(n) x |Nc|^{-1/2}")
    print("  t     #moduli~2^{0.6t}   J_n(n)~n^{-1/3}   |Nc|^{-1/2}   product")
    for t in (20, 28, 36, 44):
        nm = 2.0 ** (0.6 * t)
        jn = 2.0 ** (-0.1333 * t)
        nc = 2.0 ** (-0.3 * t)
        print("%3d    %10.3e          %10.3e      %10.3e   %10.3e"
              % (t, nm, jn, nc, nm * jn * nc))


if __name__ == "__main__":
    table_A()
    table_B()
    table_C()
