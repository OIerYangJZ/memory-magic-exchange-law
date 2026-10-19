"""dsh round 19, part D: multiscale stability of the Wick ratio inside one band.

Coarsens the azimuthal cells of a fixed critical band by factors 2,4,8 and reports
the normalised fourth moment (Wick ratio), the variance ratio D/(vol*#cells) and
max/vol at each scale.  A bounded Wick ratio uniformly in the scale is what the
route needs (see round_dsh19_alpha_gt_5_2.md, Prop. 1 and remark on scale-free).
"""
import math
import numpy as np
import round19_wick as W


def main():
    for k in [9]:
        z = W.states(k)
        Rr = math.sqrt(1 << k)
        eps = Rr ** (-1.6)
        for a in (0.2, 0.5, 0.8):
            sel = (z[:, 2] >= a) & (z[:, 2] <= a + eps)
            zb = z[sel]
            Wn = len(zb)
            phi = math.acos(a + eps / 2)
            sp = max(math.sin(phi), 1e-9)
            d0 = eps / sp
            nb0 = max(1, int(round(2 * math.pi / d0)))
            th = np.arctan2(zb[:, 1], zb[:, 0])
            for f in (1, 2, 4, 8):
                nb = max(2, nb0 // f)
                d = 2 * math.pi / nb
                b = np.floor((th + math.pi) / d).astype(np.int64) % nb
                cnt = np.bincount(b, minlength=nb).astype(float)
                vol = Wn * d / (2 * math.pi)
                X = cnt - vol
                D = float((X * X).sum())
                m4 = float((X ** 4).sum())
                print("k=%d a=%.1f coarsen=%d #cells=%d vol=%.1f D=%.1f D/(vol*M)=%.2f "
                      "Wick=%.2f max/vol=%.2f"
                      % (k, a, f, nb, vol, D, D / (vol * nb), nb * m4 / D ** 2,
                         cnt.max() / vol))


if __name__ == "__main__":
    main()
