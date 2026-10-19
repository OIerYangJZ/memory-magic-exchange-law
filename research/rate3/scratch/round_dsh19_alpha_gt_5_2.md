VERDICT: NO

**Summary (route, key idea, where it stops).** Route: replace the *absolute* centred fourth moment of the cap counts
(the known sufficient target giving `alpha = 3`) by a *scale-free, normalised* fourth-moment bound, the **Wick
(non-concentration) condition**

```
   (W)   sum_{c in W} (N_c - vol_W)^4  <=  C * ( sum_{c in W} (N_c - vol_W)^2 )^2 / n_W      for every critical band W,
```

where `n_W = #cells = eps^{-1}` and `vol_W = B_W/n_W`. The point is that `(W)` needs **no** improvement of any
second-moment input: it is a pure statement about the *shape* of the cell-count distribution ("no single cell
dominates the band variance"). Combining `(W)` with the *unconditional* long-range Parseval bound
`D(W) = sum_c X_c^2 <= eps B_W^2 = vol^4` of round dsh4 (Prop. 4 there) gives `max_c |N_c - vol| <= C^{1/4}
eps^{7/4} N = C^{1/4} vol^{3/2}`, hence `alpha = 11/4`; combined with the (unproved) Poisson in-band variance
`D(W) <= C eps N = C vol^3` it gives `alpha = 3`. Everything is checked; the route stops at `(W)` itself: `(W)` is
not derivable from any available input, and the vol^2 spike of NOTES §16(c) violates it by exactly the number of
cells `n_W`. `(W)` is weaker than the centred fourth moment — it permits `vol^2` times more fourth moment in total,
because it only asks for the Gaussian *ratio*, and accordingly pays with a weaker conclusion, `11/4` instead of `3`.
Numerically `(W)` holds with ratio `2.0-6.4` for `k = 8,9,10`, while the spike benchmark is `314-1575`.

---

## 0. The route, and why it is not a ruled-out one

**Route.** The paper's 5/2 bound is the determinant bound "one word per critical `eps`-cell". Every known sufficient
condition for `alpha > 5/2` is a *power saving over the extremal (spike) configuration* in some second- or
higher-moment statistic (NOTES §12(b), §13(a), §14(a), §15(b), §16(a),(c); PROGRESS dsh4). This round takes the
*centred fourth moment* criterion and rewrites it in *normalised* form: instead of asking for an upper bound on
`sum_c X_c^4` (an absolute quantity that scales with the whole configuration), ask that the fourth moment be
comparable to the Gaussian value computed from the band's *own* second moment. The resulting condition `(W)` is
insensitive to the absolute size of the variance, so it does **not** ask for any improvement of the in-band pair
count — the one input that rounds dsh4/§12(b)/§16(a) showed to be the universal bottleneck. That is the new
ingredient.

**Why it is not one of the ruled-out routes.** It uses no Hecke trace or integrality (dsh round 1), no
five-point/Gram determinant, norm form or second embedding (dsh2, dsh5, dsh13), no class function or class number
input (dsh8), no `2`-adic local factor (dsh9), no Kesten/free-product spectral input (dsh10), no linear-form slab or
stereographic disc (dsh11), no `2x2` Plücker area (dsh12), no `O_h` symmetry (dsh14), no Hecke shell or arithmetic
frame (dsh15), no additive/sum-set pigeonhole (dsh16), no weight-aspect Petersson/Kuznetsov formula (dsh17), no
determinant-method strengthening (dsh2), and no non-abelian/Petersson identity. It is also not the round-dsh4 route:
dsh4 needed `D(W) <= vol^{4-2 delta}` (a power improvement of the second moment over Parseval); here the
second-moment input is the *already proved* Parseval bound `D(W) <= vol^4`, and the missing input is moved to a
scale-free fourth-moment ratio. It is not the centred fourth moment of NOTES §14(a) either: that asks for an
absolute `sum_caps (N_c-vol)^4 <= #caps * vol^2` (per band `vol^4`), which is *stronger* than what is used here.

**Dictionary** (as in dsh4, and `main.tex` App. E/H; all statements up to `2^{o(tau)}` and absolute grid constants).
`L = log_2(1/eps)`, critical scale `tau = (5/2)L`, `N = |X_tau| = 2^tau` words of `T`-count `<= tau`, `vol := N eps^2
= 2^{L/2}`, so `N = vol^5` and `eps^{-1} = vol^2`. The critical grid has `eps^{-1} = vol^2` bands and `eps^{-1} =
vol^2` cells per band (`#caps = eps^{-2} = vol^4`). In a band `W`: `B_W =` number of words `= eps N = vol^3`,
`n_W = #cells = eps^{-1} = vol^2`, cell mean `vol_W = B_W/n_W = vol`. Write `X_c := N_c - vol_W`, `D(W) :=
sum_{c in W} X_c^2`. The determinant bound is `N_c <= eps^{-1} = vol^2`; the number of words is `N = vol^5`.

**The one unconditional second-moment input used (dsh4, Prop. 4).** For every band, the exact long-range Parseval
`sum_{|l| <= B_W} |S_l(W)|^2 = B_W^2 2^{o}` together with `eps^{-1} <= B_W` gives

```
   D(W)  =  sum_{0 < |l| <= eps^{-1}} chat_l |S_l(W)|^2  <=  eps B_W^2 2^{o}  =  vol^4 2^{o},        (0.1)
```

and (0.1) is attained up to `2^o` by the spike (dsh4 Prop. 5). No other second-moment information is used below.

## 1. Proposition 1: the Wick condition gives `alpha = 11/4`

**Proposition 1.** Assume that for every `0 < eps < 1/2` and every critical band `W` with `vol_W >= 2` the centred
cell counts `X_c = N_c - vol_W` satisfy

```
   (W)      sum_{c in W} X_c^4   <=   C * D(W)^2 / n_W .
```

Then for every `alpha < 11/4` one has `n(tau) <= 2^{tau/alpha + o(tau)}`; that is, the unconditional exchange rate
is `alpha = 11/4 - o(1)`. (The restriction `vol_W >= 2` is harmless: `vol_W = 2^{tau-2L} < 2` means `tau <= 2L+1`,
where each cell contains `O(1)` words and `N_c = O(1) <= 2^{tau/alpha + o(L)}` is immediate.)

*Proof.* Two harmless reductions. (i) The band cells have `n_W = 2 pi sin(phi)/eps`, so `n_W <= 2 pi eps^{-1}`;
constants `2 pi` are absorbed everywhere. (ii) A cap of radius `eps` centred anywhere is contained in the union of
`O(1)` grid cells of the critical grid (the cap has diameter `2 eps`), so `N_c <= sum` of `O(1)` cell counts and
`max_c N_c <= O(1)(vol_W + K_W)`; the absolute factor is absorbed. Now by (W) and `max_c X_c^4 <= sum_c X_c^4`,

```
   K_W := max_{c in W} |X_c|  <=  C^{1/4} D(W)^{1/2} n_W^{-1/4}
                              <=  C^{1/4} (eps B_W^2)^{1/2} eps^{1/4}
                              =   C^{1/4} eps^{3/4} B_W  =  C^{1/4} eps^{7/4} N ,                    (1.1)
```

using (0.1), `n_W = eps^{-1}` and `B_W = eps N`. Hence every cap with `T`-count `<= tau` at accuracy
`eps = 2^{-L}` has

```
   N_c  <=  vol + K_W  <=  eps^2 N + C^{1/4} eps^{7/4} N .                                          (1.2)
```

Let `tau <= alpha L`. Since `N = 2^tau`, `eps = 2^{-L}`, the first term is `2^{tau - 2L}` and the second is
`C^{1/4} 2^{tau - 7L/4}`. We need both `<= 2^{tau/alpha}`, i.e. `tau(1 - 1/alpha) <= 2L` and `<= 7L/4`. Both
left sides are increasing in `tau`, so the worst case is `tau = alpha L`, where they become `L(alpha-1) <= 2L`
(`alpha <= 3`) and `L(alpha-1) <= 7L/4` (`alpha <= 11/4`). Hence `alpha = 11/4 - o(1)`. QED.

Two remarks.

(i) *Nothing about the size of `D(W)` beyond (0.1) is used.* In particular no power saving in the in-band pair
count is required; the round-dsh4 target `D(W) <= vol^{4-2 delta}` is not assumed.

(ii) *If the variance is Poisson, the same argument gives `alpha = 3`.* For the true in-band variance one has
`D(W) = n_W vol_W (1+o) = eps N (1+o) = vol^3 (1+o)` (Poisson; numerically verified in dsh4 and below). Using
`D(W) <= C eps N` in (1.1) gives `K_W <= C^{1/4} eps^{3/4} N^{1/2} = C^{1/4} 2^{tau/2 - 3L/4}`, and
`tau(1/2 - 1/alpha) <= 3L/4` at `tau = alpha L` gives `alpha <= 7/2`; the main term (1.2) caps this at `alpha <= 3`
exactly as in NOTES §14(a). So

```
   (W) + (0.1)              =>  alpha = 11/4          (unconditional given (W)),
   (W) + Poisson variance   =>  alpha = 3             (given (W) and the hard in-band pair count).
```

Thus `(W)` and the variance enter the rate independently: the variance controls the *scale* of the fluctuation and
`(W)` controls its *shape*.

## 2. Proposition 2: what `(W)` is, and how weak it is

**Proposition 2 (reformulations, all elementary).** Let `W` be a band, `n = n_W`, `D = D(W)`, `K = max_c |X_c|`,
and `rho(W) := n * sum_c X_c^4 / D^2` (the *Wick ratio*).

(a) `(W)` is exactly `rho(W) <= C`.

(b) `(W)` is equivalent, up to a logarithmic factor (absorbed by `2^{o(L)}`), to a *non-concentration* statement: for
every threshold `Theta`,

```
   #{ c in W : |X_c| > Theta }  <=  C D^2 / ( n Theta^4 ) ,
```

i.e. the number of cells whose deviation exceeds `Theta` is controlled; `(W)` says precisely that the fourth moment
is not carried by one cell. (The equivalence is `sum X^4 = int 4 Theta^3 #{|X|>Theta} dTheta`.)

(c) `(W)` is implied by a per-band *absolute* fourth-moment bound `sum_c X_c^4 <= C vol^6` (use `D <= vol^4` from
(0.1)). The centred-fourth-moment criterion of NOTES §14(a) is the *total* bound `sum_{all caps} X^4 <= vol^6`, i.e.
`vol^4` per band on average; `(W)` permits `vol^2` times more fourth moment and correspondingly delivers `11/4`
rather than `3`.

(d) The trivial bound is `rho(W) = n sum X^4 / D^2 <= n K^2 / D <= n` (use `sum X^4 <= K^2 D` and `D >= K^2`),
and it is attained by the spike. So `(W)` is a factor `n_W = vol^2` below the trivial interpolation at the critical
scale (`sum_c X_c^4 <= vol^8` versus `vol^6`); `(W)` is precisely a *power saving below the one-cell extremal
configuration*.

(e) *ℓ-space form (exact).* Put `S_l = sum_c X_c e^{-2 pi i l c / n}`. Then `sum_l |S_l|^2 = n D` (Parseval, verified
numerically to `10^{-16}`) and

```
   sum_{l_1+l_2+l_3+l_4 = 0} S_{l_1} S_{l_2} S_{l_3} S_{l_4}  =  n^2 * sum_c X_c^4 .
```

Hence `(W)` is the statement that the zero-sum fourth moment of the azimuthal Fourier coefficients is at most a
constant times its *pairing* (Gaussian) part `(sum_l |S_l|^2)^2`: `(W)` says the `S_l` are Gaussian at fourth order,
i.e. the additive energy of the `S_l` is dominated by the diagonal. This is the precise sense in which `(W)` is a
"pseudorandomness" input rather than a size input.

(f) *Invariance.* `rho(W)` is invariant under multiplying all counts by a constant (a state-lift multiplicity, a
slightly different cell width, a different band normalisation): `X -> mX`, `D -> m^2 D`, `sum X^4 -> m^4 sum X^4`,
so `rho` is unchanged. This is the sense in which `(W)` is *scale-free*, and it is why it is insensitive to the
`2^{o(tau)}` factors and to the lift multiplicity that plague absolute fourth-moment statements.

*Proof.* (a),(b) are immediate from `n Theta^4 #{|X|>Theta} <= sum X^4` and `sum X^4 <= K^2 D`. (c) uses (0.1).
(d) is `sum X^4 <= K^2 D`. (e) is the cyclic Parseval identity and the inverse Fourier expansion of `X_c^4`
(`sum_c e^{2 pi i c (l_1+...+l_4)/n} = n` iff the sum is `0 mod n`). QED.

**Where the spike sits.** The `vol^2`-spike of NOTES §16(c) (a Poisson background plus `M = eps^{-1} = vol^2`
words placed in one critical cap, one per fibre `eps`-arc; dsh4 Prop. 5) has `X ~ vol^2` in one cell and `X = O(vol)`
(Poisson level) in the other `n-1` cells, so `D = vol^4(1+o)` — it *saturates* (0.1) — and
`sum_c X_c^4 = vol^8(1+o)`, hence

```
   rho(spike)  =  n * vol^8 / vol^8 (1+o)  =  n_W (1+o)  =  eps^{-1} (1+o)  =  vol^2 (1+o).
```

So the spike is the exact extremal configuration of `(W)` as well: `(W)` is violated by the factor `n_W`. This is the
same "one power below the extremal configuration" structure as every other sufficient condition in this project
(dsh4's `R <= vol^{1-2delta}`, the `5`-point bound, §14(a)), but with the extremal object being *one cell* rather
than *one point per cell*.

## 3. Numerics (`numerics/round19_wick.py`, `numerics/round19_multiscale.py`; output `scratch/round_dsh19_wick_out.txt`)

Exact enumeration of all states `(u,t) in Z[zeta_8]^2`, `|u|^2+|t|^2 = 2^k` in both embeddings (`round18_quartic.py`
machinery), Bloch vectors, critical scale `eps = R'^{-8/5}`, `R' = 2^{k/2}`; `k = 8,9,10` (`M = 1.05e6, 4.19e6,
1.68e7` states; run times 2 s, 6 s, 24 s). Bands: a `z`-band `z_3 in [a, a+eps]`, `a = 0.2, 0.5, 0.8`; cells:
azimuthal bins of width `eps/sin phi` (`#cells = n_W in [314, 1575]`).

| quantity | k=8 | k=9 | k=10 | reference value |
|---|---|---|---|---|
| `rho(W)` per band (range over `a`) | 2.28-2.85 | 4.15-4.59 | 2.93-3.90 | `(W)`: `O(1)`; spike: `n_W` = 314-1575 |
| `rho` under azimuthal coarsening x2,x4,x8 (k=9) | — | 2.0-6.4 | — | spike: `n_W/4, n_W/8, ...` |
| random caps: `m4/(3 var^2)` | 1.108 | 0.742 | 0.707 | `1` (Gaussian) |
| random caps: `var/vol` | 21.8 | 25.8 | 28.6 | `m_k` (Poisson x lift multiplicity) |
| band `D/(vol_W n_W) = R(W)` | 6.4-6.8 | 8.4-9.8 | 5.9-9.6 | `m_k` (Poisson x lift multiplicity) |
| `max_c N_c / vol_W` | 3.3-4.3 | 3.7-5.4 | 2.8-5.0 | `vol` (determinant level) |
| Parseval error `|sum_l|S_l|^2 - nD|/(nD)` | `1e-16` | `1e-16` | `1e-16` | 0 |
| `ell_wick = n sum_l|S_l|^4/(sum|S_l|^2)^2` | 10.9-18.7 | 17.6-26.5 | 11.9-25.1 | `2` (complex Gauss), `n` (single mode) |

Findings.

1. **`(W)` holds with a large margin.** `rho(W) = 2.0-6.4` against the spike value `n_W = 314-1575` and against the
   requirement `rho <= C` with `C = O(1)`: a margin of two to three orders of magnitude. `rho` is stable under
   azimuthal coarsening (2.0-6.4 at all four scales), confirming the scale-free character of `(W)` proved in
   Prop. 2(f).
2. **A constant factor in the other rows is the state-lift multiplicity.** The enumeration counts molecules
   `(u,t) in Z[zeta_8]^2`, not Bloch states modulo phase: `M_k / (3*4^k - 6) = 16/3 = 5.334` for `k = 8,9,10`
   (`M_8 = 1048648`, `M_9 = 4194376`, `M_10 = 16777288`). If every physical state is copied `m_k = 16/3` times,
   then `N_c -> m_k N_c`, `D -> m_k^2 D`, `B -> m_k B`, so `R = D/B -> m_k R_phys` while `rho` and `m4/(3var^2)`
   are *invariant*. Dividing out `m_k`: the physical band ratio is `R_phys = 1.1-1.8`, in agreement with dsh4's
   measured `R` (mean `1.00-1.06` for `k >= 11`, max `1.37-2.41`), and the physical random-cap `var/vol` is
   `4.1-5.4`, the known arithmetic excess at these small `k` (HANDOFF §3, dsh4 §5). So the apparent
   over-dispersion in the table is mostly the lift multiplicity, not a physical effect; and `(W)` is exactly the
   kind of statement that is immune to it.
3. **The spike is far away.** For every band the spike value `rho = n_W` exceeds the measured `rho` by a factor
   `1.4*10^2 - 5.3*10^2`. The numerical data are therefore consistent with `(W)` holding with a small constant,
   with room to spare.
4. `max_c N_c / vol_W = 2.8-5.4`, far below the determinant level `eps^{-1}/vol_W = vol = 36-64` and the spike
   level `vol^2`. This is the usual finite-size picture (the determinant bound is asymptotic); the *relative*
   maximum decreases with `k` (`1.80` at `k=8`, `1.03` at `k=9`, `0.72` at `k=10` when measured against `eps^{-1}`),
   as it must.
5. The Parseval identity `sum_l |S_l|^2 = n D` is exact to machine precision, which validates the `l`-space
   reformulation of `(W)` in Prop. 2(e); the `l`-space concentration `ell_wick = 10.9-26.5` is far from both the
   Gaussian value `2` and the single-mode value `n_W`, i.e. the `S_l` carry mass at many frequencies (as expected
   for a sharp cell indicator) and the fourth-moment ratio is not dominated by one mode.

## 4. Where it stops, and whether this is a new barrier

`(W)` is not proved, and I did not find a proof. The precise failure points are the following.

1. **The only available fourth-moment inputs are the two trivial ones.** On the one hand `|X_c| <= eps^{-1}`
   (determinant), on the other `D(W) <= eps B_W^2` (Parseval, (0.1)). Their interpolation is
   `sum_c X_c^4 <= K^2 D <= eps^{-2} vol^4 = vol^8`, i.e. `rho <= n` — exactly the spike value. Every spectral input
   available in this problem bounds `L^2` (Ramanujan: `|S_l| <= sqrt(N) 2^o`, the large sieve
   `sum_{|l|<=Lambda}|S_l|^2 <= (Lambda+B_W)B_W 2^o`, the exact long-range Parseval) and therefore controls `D(W)`
   but not the *ratio* `sum X^4 / D^2`. The fourth moment of the `S_l` process (`Prop. 2(e)`) is not accessible:
   the pointwise bounds on `S_l` are all `L^2`-level, and an `L^4` bound on `S_l` would itself be a fourth-moment
   statement of the same difficulty.
2. **A multiscale/tail argument does not close the gap.** The natural attempt is to bound `#{|X_c| > Theta}` at a
   coarser azimuthal scale `eta = lambda eps`, where the variance bound `D_eta <= eta B_W^2` is still available, and
   integrate `4 Theta^3 #{|X| > Theta}` over `Theta`. This fails for a structural reason: the coarse cell deviation
   is a *sum* of the fine deviations, so a single large fine cell can be cancelled by its siblings and does not
   force a large coarse deviation. Using positivity (`X >= -vol_W`) to prevent the cancellation gives, after
   optimising the threshold, only `sum_c X_c^4 <= 2 lambda^2 eps N^2 = 2 lambda^2 vol^8` — the trivial bound again
   (`lambda = 1` is item 1; the `lambda^2` is the covering loss). So the multiscale route reproduces the `vol^8` of
   item 1.
3. **`(W)` is exactly as hard as excluding the spike.** The spike saturates both unconditional inputs (the
   determinant *and* the Parseval variance) and violates `(W)` by `n_W`; conversely `(W)` is a non-concentration
   statement about one cell. So the input that `(W)` needs is *precisely* "not all of the band's variance may be
   carried by one cell". This is not a new mechanism and not a new barrier: it is the spike of NOTES §16(c) /
   dsh4 Prop. 5 in yet another equivalent form, and the black-box model of §16(c) satisfies `(W)`'s negation for
   the extremal band.

The honest accounting is therefore:

* **New and rigorous:** `(W)` is a *new sufficient condition* for an unconditional `alpha = 11/4 > 5/2`; it is
  *strictly weaker* than the centred fourth moment in the sense that it needs no improvement of the in-band
  variance (it uses only dsh4's unconditional Parseval bound), and it is a *scale-free* statement, unlike all
  previously listed targets. `(W)` plus the Poisson variance gives `alpha = 3`, so the two ingredients — the
  *scale* of the fluctuation (the localised pair count) and its *shape* (the Wick ratio) — are separated cleanly.
* **Not achieved:** a proof of `(W)`. Its truth is supported numerically with a large margin, and it is violated by
  the extremal configuration by exactly `n_W`, but no input in the black-box model excludes that configuration.
* **Verdict.** No unconditional `alpha > 5/2` is obtained. The failure is located exactly at the Wick ratio: the
  missing input is a bound `rho(W) <= vol^{2-delta}` (the spike has `rho = vol^2`), i.e. a power saving in the
  *normalised* fourth moment of the cell counts, equivalently a non-trivial bound on the zero-sum fourth moment of
  the azimuthal coefficients `S_l`. Whether this is easier than the in-band pair count is not settled by this
  round; what is settled is that it is a *strictly different* input, since it needs no improvement of any
  second-moment bound.

## 5. Files and reproduction

```
numerics/round19_wick.py         (A) random-cap moments, (B) band variance / Wick ratio, (C) Parseval & l-space ratio
numerics/round19_multiscale.py   azimuthal coarsening x2,x4,x8 of the Wick ratio
scratch/round_dsh19_wick_out.txt captured output (all runs < 40 s; k <= 10: 1.7e7 states)
```

`main.tex` untouched; nothing outside `research/rate3` modified.
