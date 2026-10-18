#!/usr/bin/env python3
"""Consolidated run for dsh16: sumset size vs the geometric (sigma_2-blind) maximum."""
import numpy as np, importlib.util, time
spec = importlib.util.spec_from_file_location("r16", "round16_sumset.py")
m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
t0 = time.time()
Sh = m.shells(12)
print("T-count shell sizes (SU(2) words, mod +-):",
      {t: len(Sh[t]) for t in range(13)})
print()
print(" t   M   pairs  |S|   (1/eps)^3  |S|/(1/eps)^3  maxN2  M/2  |t|mean  P(|t|>1.8)")
for t in (8, 9, 10, 11, 12):
    U = np.array(Sh[t]); Z = m.bloch(U); W = m.spinors(U)
    eps = 2.0 ** (-2.0 * t / 5.0); rng = np.random.default_rng(11)
    rows = []
    for trial in range(5):
        c = rng.normal(size=3); c /= np.linalg.norm(c)
        mask = np.sum((Z - c) ** 2, axis=1) <= eps * eps
        M = int(mask.sum())
        if M < 8: continue
        st = m.sumset_stats(W[mask], tol=1e-7, cap_pairs=300000)
        rows.append((M, st))
    if not rows: continue
    M, st = max(rows, key=lambda r: r[1]["distinct"])
    print(f"{t:2d} {M:4d} {st['pairs']:6d} {st['distinct']:5d} {(1/eps)**3:9.0f} "
          f"{st['distinct']/(1/eps)**3:12.2f} {st['maxmult']:6d} {M//2:4d} "
          f"{st['mod_mean']:7.3f} {st['mod_frac_high']:10.2f}")
    # log-log slope of |S| vs (1/eps) and vs M
print()
print("controls (t=12 cap, same M):")
t = 12; U = np.array(Sh[t]); Z = m.bloch(U); W = m.spinors(U)
eps = 2.0 ** (-2.0 * t / 5.0); rng = np.random.default_rng(5)
c = rng.normal(size=3); c /= np.linalg.norm(c)
mask = np.sum((Z - c) ** 2, axis=1) <= eps * eps
M = int(mask.sum()); Wc = W[mask]
st = m.sumset_stats(Wc)
print(f"  real cap     M={M} pairs={st['pairs']} |S|={st['distinct']} "
      f"maxN2={st['maxmult']} meanmult={st['mean']:.2f} |t|={st['mod_mean']:.3f}")
L = int(1/eps)
ph = rng.uniform(0, 2*np.pi, size=L); arc = np.linspace(0, 2*np.pi, L, endpoint=False)
Wsp = np.stack([np.cos(ph/2)*np.cos(arc/2), np.cos(ph/2)*np.sin(arc/2),
                np.sin(ph/2)*np.cos(arc/2), np.sin(ph/2)*np.sin(arc/2)], axis=1)
ssp = m.sumset_stats(Wsp)
print(f"  spike 1/eps   |X|={L} pairs={ssp['pairs']} |S|={ssp['distinct']} "
      f"maxN2={ssp['maxmult']} |t|={ssp['mod_mean']:.3f}")
B = rng.normal(size=(M,4)); B /= np.linalg.norm(B,axis=1,keepdims=True)
B *= rng.uniform(0, eps, size=(M,1))
sb = m.sumset_stats(B)
print(f"  ball cluster  M={M} pairs={sb['pairs']} |S|={sb['distinct']} "
      f"maxN2={sb['maxmult']} |t|={sb['mod_mean']:.4f}")
print("\nelapsed %.1f s" % (time.time()-t0))
