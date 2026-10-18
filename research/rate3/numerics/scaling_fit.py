"""Scaling fits for the flatness ratio R(W)=D(W)/B_W and the low-pass energy, from sl.c outputs.

Reports, per k:
  - R distribution over bulk bands (mean, std, max) and the band-sum  sum_W D(W);
  - E/B_W^2  (should scale like c/vol if the short-range spectrum is flat);
  - max cell / lam  and  max cell * eps  (1 => saturating the determinant bound);
  - location (z) of the most anomalous band;
  - occupancy: fraction of cells with 0, with >2*lam, with >lam^2/4 (spike-sized).
Usage: python3 scaling_fit.py prefix [prefix ...]
"""
import math, sys
import numpy as np

rows = []
for pre in sys.argv[1:]:
    info = {a: b for a, b in (l.split() for l in open(pre + ".txt"))}
    k, nb, N, nphi = int(info["k"]), int(info["nb"]), int(info["N"]), int(info["nphi"])
    npairs = int(info["npairs"])
    C = np.fromfile(pre + "_B.bin", dtype=np.uint32).reshape(nb, nphi).astype(np.float64)
    A = np.fromfile(pre + "_A.bin", dtype=np.float64).reshape(nb, N + 1) / 64.0
    z = 2 * (np.arange(nb) + 0.5) / nb - 1
    bulk = np.abs(z) <= 0.8
    Cb, zb = C[bulk, :], z[bulk]
    rs = Cb.sum(axis=1)
    D = ((Cb - (rs / nphi)[:, None]) ** 2).sum(axis=1)
    R = D / np.maximum(rs, 1)
    E = (A[bulk, 1:] ** 2).sum(axis=1)
    lam = npairs * (2 / nb) ** 2 / (2 * math.pi / 4)
    eps = 2.0 / nb
    mx = Cb.max(axis=1)
    imax = int(np.argmax(R))
    occ0 = float((Cb == 0).mean())
    occbig = float((Cb > 2 * lam).mean())
    occspike = float((Cb > lam * lam / 4).mean())
    Eb2 = float((E / rs ** 2).mean())
    mxmax = mx.max()
    ratio_D_E = float(np.mean(D / (E / nphi + 1e-30)))
    rows.append(dict(k=k, nb=nb, nphi=nphi, npairs=npairs, lam=lam, eps=eps,
                     Rmean=R.mean(), Rstd=R.std(), Rmax=R.max(),
                     Dsum=D.sum(), Em=float(E.mean()), Eb2=Eb2,
                     mxm=mx.mean(), mxmax=mx.max(), zm=float(zb[imax]),
                     occ0=occ0, occbig=occbig, occspike=occspike,
                     ratio_D_E=ratio_D_E))
    print(f"k={k:2d} nb={nb:4d} npairs={npairs:9d} vol={lam:7.2f} vol^2={lam**2:9.0f}")
    print(f"    R: mean {R.mean():.3f} std {R.std():.3f} max {R.max():.2f} at z={zb[imax]:+.3f}")
    print(f"    sum_W D(W) = {D.sum():.0f}   N = {npairs}   ratio {D.sum()/npairs:.3f}")
    print(f"    E/B_W^2 = {Eb2:.4e} ; 1/vol = {1/lam:.4e} ; ratio {Eb2*lam:.3f}")
    print(f"    maxcell/lam = {mxmax/lam:.2f} ; maxcell*eps = {mxmax*eps:.3f} (1 = determinant level)")
    print(f"    occupancy: P(0)={occ0:.4f}  P(>2vol)={occbig:.4f}  P(>vol^2/4={lam*lam/4:.0f})={occspike:.5f}")
    print(f"    D/(E/nphi) = {ratio_D_E:.3f}")
print()
print("scaling of E/B_W^2 vs vol (log-log slope over the largest k):")
ks = [r["k"] for r in rows]
lv = np.log([r["lam"] for r in rows]); le = np.log([r["Eb2"] for r in rows])
A_ = np.vstack([lv, np.ones_like(lv)]).T
slope, icept = np.linalg.lstsq(A_, le, rcond=None)[0]
print(f"    slope = {slope:.3f}  (flat-spectrum prediction -1)  intercept {icept:.3f}")
print("scaling of Rmean:")
lr = np.log([r["Rmean"] for r in rows])
s2, _ = np.linalg.lstsq(A_, lr, rcond=None)[0]
print(f"    slope = {s2:.3f}  (Poisson prediction 0)")
