"""Per-band variance D(W) and low-pass spectral mass, from sl.c Test-A/Test-B outputs.

For each band (z-row) W_j of the critical grid:
  B_j = sum_ip C[j,ip]                       (band count)
  D_j = sum_ip (C[j,ip] - B_j/nphi)^2        (in-band pair-count deviation)
  R_j = D_j / B_j                            (flatness ratio; Poisson => 1)
  E_j = sum_{0<n<=N} |S_{8n}(W_j)|^2         (low-pass energy, from _A.bin; S_{8n} = bs[j][n]/64)
The identity D(W) = sum_{l != 0} c_l |S_l(W)|^2 says D_j ~ (1/nphi) E_j up to the 8-fold folding
normalisation; we check the *scaling* of both against B_j (Poisson), B_j^2 (spike) and eps^{-1} B_j.

Usage: python3 spectral_flat.py prefix [prefix ...]
"""
import math, sys
import numpy as np

for pre in sys.argv[1:]:
    info = {a: b for a, b in (l.split() for l in open(pre + ".txt"))}
    k, nb, N, nphi = int(info["k"]), int(info["nb"]), int(info["N"]), int(info["nphi"])
    npairs = int(info["npairs"])
    C = np.fromfile(pre + "_B.bin", dtype=np.uint32).reshape(nb, nphi).astype(np.float64)
    A = np.fromfile(pre + "_A.bin", dtype=np.float64)
    # _A.bin is written band-major: bs[jm*(N+1)+n]
    assert A.size == nb * (N + 1), (A.size, nb * (N + 1))
    A = A.reshape(nb, N + 1) / 64.0          # A[j,n] = S_{8n}(W_j)
    # bulk rows: |z| <= 0.8 with z = 2*(j+.5)/nb - 1  (same convention as moments.py)
    z = 2 * (np.arange(nb) + 0.5) / nb - 1
    bulk = np.abs(z) <= 0.8
    Cb = C[bulk, :]
    rowsum = Cb.sum(axis=1)
    lam_row = rowsum / nphi
    D = ((Cb - lam_row[:, None]) ** 2).sum(axis=1)
    R = D / np.maximum(rowsum, 1)
    maxcell = Cb.max(axis=1)
    E = (A[bulk, 1:] ** 2).sum(axis=1)
    lam = npairs * (2 / nb) ** 2 / (2 * math.pi / 4)
    eps = 2.0 / nb
    vol = lam  # mean per cell = volume in cells
    print(f"[{pre}] k={k} nb={nb} nphi={nphi} rows={Cb.shape[0]} npairs={npairs} lam={lam:.3f} eps={eps:.3e}")
    print(f"   band count B_W: mean {rowsum.mean():.1f} (eps*N={eps*npairs:.1f})  min {rowsum.min():.0f} max {rowsum.max():.0f}")
    print(f"   D(W): mean {D.mean():.2f} median {np.median(D):.1f} max {D.max():.0f}  "
          f"(Poisson=B_W~{rowsum.mean():.0f}, vol^4/lam^? target~{lam**4:.1f}, known<=N={npairs})")
    print(f"   R=D/B_W: mean {R.mean():.3f} median {np.median(R):.3f} max {R.max():.2f}   "
          f"(Poisson 1, spike~vol={lam:.0f}, det bound~vol^2={lam**2:.0f})")
    print(f"   sum_W D(W)/npairs = {D.sum() / npairs:.3f}   (band-summed variance = N predicted)")
    print(f"   max cell per row: mean {maxcell.mean():.1f} max {maxcell.max():.0f} "
          f"vs lam {lam:.1f} and eps^-1 {1/eps:.0f}")
    print(f"   low-pass energy E=sum_n S_{{8n}}^2: mean {E.mean():.3e}  E/B_W^2 mean {(E/np.maximum(rowsum,1)**2).mean():.3e}")
    print(f"   D/(E/nphi) mean {np.mean(D/(E/nphi + 1e-30)):.3f}  (identity D ~ E/nphi up to folding)")
    # occupancy distribution over bulk cells
    vals, cnts = np.unique(Cb.ravel().astype(np.int64), return_counts=True)
    tot = Cb.size
    fr = cnts / tot
    print("   occupancy: " + "  ".join(f"{int(v)}:{f:.3f}" for v, f in list(zip(vals, fr))[:8]))
    sys.stdout.flush()
