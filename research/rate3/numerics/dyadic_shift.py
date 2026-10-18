"""dsh round 9 numerics: the 2-adic diagonal of the shifted convolution S_l at the
power-of-two shift.

Part A (exact, rigorous): for n = 2^k and 0 < m < n,
    v2(m) = v2(n-m) =: a,   m = 2^a u, n-m = 2^a u',  u,u' odd, coprime, u+u' = 2^(k-a).
Part B (exact): the ramified prime P = (1+zeta_8) above 2 in Z[zeta_8]: N(P) = 2,
    |1+zeta_8|^2 = 2+sqrt2, |sigma2(1+zeta_8)|^2 = 2-sqrt2, and (1+zeta_8)^2 =
    zeta_8 (1+sqrt2) sqrt2, so P^2 = (sqrt2) up to a *real positive* unit and a root
    of unity.  Hence for the Grossencharacter lambda_l of infinity type l (8 | l),
        lambda_l(P)^2 = lambda_l((sqrt2)) = (sqrt2/|sqrt2|)^l = 1,
    so |lambda_l(P)| = 1: the local factor at the ramified prime is *unitary* and
        a_l(2^a u) = lambda_l(P)^a a_l(u) = (+-1)^a a_l(u)   (u odd),
    hence a_l(m) conj(a_l(n-m)) = a_l(u) conj(a_l(u')): the 2-adic phases cancel.
Part C (model, elementary): with the ordinary divisor function (positive coefficients,
    the l = 0 analogue) the sum S(K) = sum_{m<2^K} d(m)d(2^K-m) is at its trivial size
    (no cancellation), and the *odd-part* variant (which mimics the unitary 2-adic
    factor) differs only by the 2-adic divisor factor (a+1)(a'+1) -- i.e. the 2-adic
    structure is worth a power of log, not a power of the length.

Usage: python3 dyadic_shift.py [Kmax]     (Kmax <= 22; < 30 s, < 200 MB)
"""
import math
import sys
import numpy as np

S2 = math.sqrt(2.0)


def part_A(kmax=20):
    print("== A. dyadic diagonal for the shift 2^k ==")
    for k in range(2, kmax + 1):
        n = 1 << k
        m = np.arange(1, n, dtype=np.int64)
        a = np.rint(np.log2(m & (-m))).astype(np.int64)
        a2 = np.rint(np.log2((n - m) & (-(n - m)))).astype(np.int64)
        assert (a == a2).all()
        u, up = m >> a, (n - m) >> a
        assert ((u & 1) == 1).all() and ((up & 1) == 1).all()
        assert (u + up == (n >> a)).all()
        assert (np.gcd(u, up) == 1).all()
    print(f"   verified for every k <= {kmax} and every 0<m<2^k:")
    print("   v2(m)=v2(2^k-m); odd parts odd, coprime, and u+u'=2^(k-a).")
    print("   Field version: (n_t) = (sqrt2)^(2t) is supported at (sqrt2) only, so for")
    print("   m+m'=n_t and any prime q != (sqrt2): q|m, q|m' => q|n_t, impossible.")


def part_B():
    print("== B. the ramified prime is unitary ==")
    # zeta_8 = (1+i)/sqrt2 ; 1+zeta_8 = 1+1/sqrt2 + i/sqrt2
    P = 1 + 1 / S2
    Q = 1 / S2
    print(f"   1+zeta_8 = {P:.15f} + {Q:.15f} i ;  |.|^2 = {P*P+Q*Q:.15f}  (2+sqrt2 = {2+S2:.15f})")
    print(f"   arg(1+zeta_8) = {math.atan2(Q,P):.15f}   (pi/8 = {math.pi/8:.15f})")
    # sigma2: zeta -> -zeta, so 1+zeta -> 1-zeta = 1-1/sqrt2 - i/sqrt2
    Q2 = 1 - 1 / S2
    print(f"   |1-zeta_8|^2 = {Q2*Q2+Q*Q:.15f}  (2-sqrt2 = {2-S2:.15f});  product = "
          f"{(P*P+Q*Q)*(Q2*Q2+Q*Q):.15f}  = N((1+zeta_8)) = 2")
    # (1+zeta)^2 = zeta (1+sqrt2) sqrt2 : check numerically
    z = complex(math.cos(math.pi / 4), math.sin(math.pi / 4))
    lhs = (1 + z) ** 2
    rhs = z * (1 + S2) * S2
    print(f"   (1+zeta_8)^2 = {lhs.real:.12f}{lhs.imag:+.12f}i ;  zeta(1+sqrt2)sqrt2 = "
          f"{rhs.real:.12f}{rhs.imag:+.12f}i ;  |diff| = {abs(lhs-rhs):.1e}")
    print("   => P^2 = (sqrt2) * (real positive unit) * (root of unity);  for 8 | l,")
    print("      lambda_l(P)^2 = (sqrt2/|sqrt2|)^l = 1, so |lambda_l(P)| = 1.  The local")
    print("      factor at the ramified prime is a root of unity: no divisor growth.")


def part_C(K=22):
    print("== C. model: positive (l=0-type) coefficients, ordinary divisor function ==")
    N = (1 << K) - 1
    d = np.zeros(N + 1, dtype=np.uint16)
    for i in range(1, N + 1):
        d[i::i] += 1
    print(f"   K={K}: sieve up to {N} done")
    for k in range(12, K + 1):
        n = 1 << k
        m = np.arange(1, n, dtype=np.int64)
        a = np.rint(np.log2(m & (-m))).astype(np.int64)
        odd = m >> a
        dm = d[m].astype(np.float64)
        dn = d[n - m].astype(np.float64)
        S = float(np.sum(dm * dn))
        Sodd = float(np.sum(d[odd].astype(np.float64) * d[(n - m) >> a].astype(np.float64)))
        triv = float(np.sum(dm))            # positive terms: no cancellation possible
        print(f"   k={k:2d}: S=sum d(m)d(n-m)={S:11.3e}   S/n={S/n:8.3f}   "
              f"trivial=sum d(m)={triv:11.3e}   S/trivial={S/triv:7.3f}   "
              f"odd-part sum={Sodd:.3e}  ratio S_odd/S={Sodd/S:.3f}")
    print("   the sum is a sum of positive terms: |S| = sum|.| , so no cancellation and")
    print("   no power saving is available from the (positive) l = 0 term.")
    # dyadic class sizes
    k = K
    n = 1 << k
    m = np.arange(1, n, dtype=np.int64)
    a = np.rint(np.log2(m & (-m))).astype(np.int64)
    dm = d[m].astype(np.float64)
    dn = d[n - m].astype(np.float64)
    tot = dm * dn
    print(f"   dyadic classes at k={k}:")
    for aa in range(0, min(k, 12)):
        sel = a == aa
        if sel.any():
            print(f"      a={aa:2d}: #m={int(sel.sum()):8d}  sum={tot[sel].sum():.4e}"
                  f"  mean per m={tot[sel].mean():7.3f}   (2-adic factor of d(m)d(n-m):"
                  f" {((aa+1)**2)})")


if __name__ == "__main__":
    K = int(sys.argv[1]) if len(sys.argv) > 1 else 22
    part_A(20)
    part_B()
    part_C(K)
