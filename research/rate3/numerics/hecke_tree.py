import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np, math
from hecke_spectral2 import (DegreeSpace, linform_matrix, perm_matrix_signed,
                             invariant_harmonics, OCT, RZ)
from hecke_spectral import rot_z

def key(g, nd=7):
    return tuple(np.round(np.asarray(g).flatten(), nd))

# Gamma_1 = {A Rz B} distinct rotations, |Gamma_1| = 72
G1 = {}
for A in OCT:
    for B in OCT:
        M = A @ RZ @ B
        G1[key(M)] = M
G1 = list(G1.values())
print("|Gamma_1| =", len(G1))

# left U-cosets: g1 ~ g2 iff g1^{-1} g2 in OCT
reps = []
used = set()
for g in G1:
    if key(g) in used:
        continue
    # coset g*OCT
    coset = {}
    for B in OCT:
        coset[key(g @ B)] = g @ B
    for k in coset:
        used.add(k)
    reps.append(g)
print("number of left U-cosets in Gamma_1 =", len(reps))
for i, g in enumerate(reps):
    print("rep", i, "angle(deg)=%.4f" % (math.degrees(math.acos(max(-1,min(1,(np.trace(g)-1)/2))))))

# T_1 = sum over the 3 representatives
print("\n j  dim  max|lambda_1|  2sqrt2   Tr(T_1)  Tr(T_2)  Tr(T_3)")
for j in range(4, 49, 2):
    S, Q, sv, rank, tinv = invariant_harmonics(j, verbose=True)
    d = Q.shape[1]
    T1 = np.zeros((d, d))
    for g in reps:
        T1 += Q.T @ linform_matrix(j, g) @ Q
    T1 = (T1 + T1.T) / 2
    ev, V = np.linalg.eigh(T1)
    # Tr(T_t) = sum_F lambda_F(t)
    def lam(t, x):
        # lambda_t = 2^{t/2} U_t(x/(2 sqrt2)) ; use recursion with lambda_0=1, lambda_1=x
        l0, l1 = 1.0, x
        if t == 0:
            return l0
        for _ in range(t - 1):
            l0, l1 = l1, x * l1 - 2 * l0
        return l1
    tr = [sum(lam(t, e) for e in ev) for t in (1, 2, 3)]
    print("%2d  %3d   %.6f     %.6f   %8.4f %8.4f %8.4f" %
          (j, d, np.abs(ev).max(), 2 * math.sqrt(2), tr[0], tr[1], tr[2]))
