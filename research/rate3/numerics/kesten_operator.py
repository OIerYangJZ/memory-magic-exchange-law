#!/usr/bin/env python3
"""kesten_operator.py -- exploratory: the raw spin-j Kesten operator for the Clifford+T ball.

The report's point is that this raw operator is NOT the cap Fourier coefficient: the cap
coefficient lambda_j(t,c) = sum_W P_j(c.z_W) is the phase-invariant (Hopf-fibre averaged)
part, while the group matrix element <j,0|rho_j(W)|j,0> carries the unitary-lift phase.

This script (i) exhibits that mismatch at t=0 and (ii) prints the spectral radius of the
two-syllable operator M_j = rho_j(HT)+rho_j(SHT), which is the growth rate of the raw
matrix elements (about sqrt(2), i.e. 2^{t/2}).

Run: python3 kesten_operator.py
"""
import numpy as np, math, cmath, itertools

# ---------- SU(2) generators and the 24-element Clifford group <H,S> ----------
s2 = 1/math.sqrt(2)
H = np.array([[1, 1], [1, -1]], dtype=complex) * s2
S = np.array([[1, 0], [0, 1j]], dtype=complex)
T = np.array([[1, 0], [0, cmath.exp(1j*math.pi/4)]], dtype=complex)

def nd(U):
    return U / cmath.sqrt(np.linalg.det(U))

HT, SHT = nd(H @ T), nd(S @ H @ T)

def canon(U):
    U = U / cmath.sqrt(np.linalg.det(U))
    for x in U.flatten():
        if abs(x) > 1e-9:
            U = U * cmath.exp(-1j*np.angle(x))
            break
    return U

grp = {}
stack = [np.eye(2, dtype=complex)]
while stack:
    U = stack.pop()
    k = tuple(np.round(canon(U).flatten(), 8))
    if k in grp:
        continue
    grp[k] = canon(U)
    for g in (H, S, S.conj().T):
        stack.append(U @ g)
CLIFF = list(grp.values())
assert len(CLIFF) == 24

# ---------- spin-j representation via the symmetric power ----------
def sympow(U, k):
    a, b, c, d = U[0, 0], U[0, 1], U[1, 0], U[1, 1]
    C = [[math.comb(n, r) for r in range(n+1)] for n in range(k+1)]
    M = np.zeros((k+1, k+1), dtype=complex)
    for m in range(k+1):
        p1 = [C[k-m][r] * a**(k-m-r) * c**r for r in range(k-m+1)]
        p2 = [C[m][r] * b**(m-r) * d**r for r in range(m+1)]
        conv = np.convolve(np.array(p1, dtype=complex), np.array(p2, dtype=complex))
        M[:k+1, m] = conv[:k+1]
    return M

def legendre(j, x):
    if j == 0: return 1.0
    pm, pc = 1.0, x
    for n in range(1, j):
        pn = ((2*n+1)*x*pc - n*pm) / (n+1)
        pm, pc = pc, pn
    return pc

def bloch(U):
    z = U @ np.array([1, 0], dtype=complex)
    return np.array([2*(z[0]*z[1].conjugate()).real,
                     2*(z[0]*z[1].conjugate()).imag,
                     abs(z[0])**2 - abs(z[1])**2])

print("# raw m=0 matrix element vs Legendre sum over the 24 Clifford lifts, t=0")
print("# j   sum_C P_j(zhat.C.zhat)   sum_C <j,0|rho_j(C)|j,0>")
for j in (4, 6, 8):
    k = 2*j
    v = np.zeros(k+1, dtype=complex); v[j] = 1.0
    leg = sum(legendre(j, bloch(C)[2]) for C in CLIFF)
    mat = sum(np.vdot(v, sympow(C, k) @ v).real for C in CLIFF)
    print("%2d   %+.6f                 %+.6f" % (j, leg, mat))

print("\n# spectral radius of M_j = rho_j(HT)+rho_j(SHT); sqrt(2)=1.414214, 2=2")
print("# j   rho(M_j)   rho(shell t=1)   rho(t=2)   rho(t=3)")
for j in (1, 2, 3, 4, 5, 6, 8, 10, 12, 16, 20, 24, 30, 40):
    k = 2*j
    M = sympow(HT, k) + sympow(SHT, k)
    Pt = sympow(T, k)
    PC = sum(sympow(C, k) for C in CLIFF)
    rhoM = max(abs(np.linalg.eigvals(M)))
    rr = []
    for t in (1, 2, 3):
        W = np.linalg.matrix_power(M, t) + Pt @ np.linalg.matrix_power(M, t-1)
        W = W @ PC
        rr.append(max(abs(np.linalg.eigvals(W))))
    print("%2d   %.6f     %.6f        %.6f   %.6f" % (j, rhoM, rr[0], rr[1], rr[2]))
