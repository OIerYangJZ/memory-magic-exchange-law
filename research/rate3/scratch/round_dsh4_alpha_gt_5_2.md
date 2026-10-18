VERDICT: NO

**Summary (route, key idea, where it stops).** This round tests the *normalised per-band variance* route: a bound
`D(W) = sum_{cells c in W} (N_c - vol)^2 <= vol^{4-2delta}` for every band `W` of the critical grid implies
`alpha >= 2 + 1/(2-delta) > 5/2`. The new ingredients are two exact identities and one exact benchmark:
(i) `D(W) = P_eps(W) - B_W^2/nphi`, where `P_eps(W)` is the number of pairs of words of the band whose azimuthal
separation is at most one cell and `B_W` is the band count, so the target is a *relative* statement about one band's
pair count; (ii) the mean of the flatness ratio `R(W) := D(W)/B_W` over the `vol^2` bands is exactly `1`; (iii) the
best rigorous bound is `R <= vol(1+o)`, it follows from the *exact long-range Parseval*
`sum_{|l|<=B_W}|S_l|^2 = B_W^2 2^o`, and it is *attained up to `2^o`* by the spike of NOTES §16(c). So the known
inequalities have no power of `vol` of slack: the spike is the equality case up to `2^o`, the truth is `R = 1`
(Poisson, verified numerically for k = 10..14), and the threshold is
`R <= vol^{1-2delta}`. The whole remaining gap is a single factor `vol`, but closing it requires a bound on the
`eps`-close azimuthal pair count of a single band that is a relative power saving over the exact random value — a
single-band, single-scale, two-point statement that no known input supplies. It is not a new barrier: it is the
in-band pair / M_0 barrier in the sharpest normalised form. No value of `alpha > 5/2` is obtained.

New code: `numerics/spectral_flat.py`, `numerics/scaling_fit.py`; captured output
`scratch/round_dsh4_spectral_out.txt`. `main.tex` untouched.

---

## 0. The route, and why it is not a ruled-out one

**The route.** It is known that a power saving in the in-band pair count implies `alpha > 5/2` (NOTES §12(b), §15(d),
§16(a)). This round takes that condition in its weakest, exactly normalised form and asks whether the normalisation
itself can be exploited. For a band `W` of the critical grid put

```
    D(W) := sum_{c in W} (N_c - vol)^2 ,   B_W := sum_{c in W} N_c ,   R(W) := D(W)/B_W .        (0.1)
```

The target of the round is

```
    R(W) <= vol^{1-2delta}   for every band W   and some delta > 0 .                             (Target R)
```

The route is new in the following precise sense. It uses no Hecke trace, no integrality, no Eichler–Selberg input
(round dsh 1); it does not strengthen the five-point determinant, the Gram determinant, the norm form or the second
embedding (round dsh 2); it is none of the routes of HANDOFF §5 (no Dirichlet/Burgess hybrid sum, no quotient or
multiplicative energy, no Hecke bootstrapping, no auxiliary polynomial, no single-`a` fibre Fourier bound, no gap
principle or Plücker relation, no bilinear factorisation, no sup-norm literature, no GRH/Lindelöf/Ramanujan-for-tubes, no decoupling, no sieve, no auxiliary prime); and it is not the round-4 positivity transfer of §16(a),
because the input here is the *exact per-band identity* (Proposition 2) — the target is a relative bound on one
band's pair count against its *own* exact main term `B_W^2/nphi`, not an absolute bound obtained by summing over
bands. The objects `R(W)` and its exact mean `1` are new, and so is the identification of the exact equality case
(Proposition 5 and §3).

---

## 1. Dictionary

Use the (u,t) picture of `numerics/` (the sde picture of NOTES §10); all statements are up to the `2^{o(tau)}` of
the rate theorem and up to absolute constants of the grid.

* `k` = sde, `N = 8(2^{2k-1}-1)` = number of states (pairs `(u,t) in Z[zeta_8]^2` modulo units), T-count `tau ~ 2k`.
* Critical scale `eps = 2^{-beta k}`, `beta = 4/5`, so `L := log_2(1/eps) = 0.8k` and `tau = (5/2)L` exactly.
  This is the binding scale for `alpha = 5/2`; all numerics below are at it.
* `vol := N eps^2`, so `vol = 2^{tau - 2L} = 2^{L/2}`; `N = vol^5` and `eps^{-1} = vol^2` hold exactly when
  `eps = N^{-2/5}` and up to absolute grid constants otherwise (in the code the effective scale is within a factor
  `2` of the critical one; this shifts no exponent).
* `#bands = eps^{-1} = vol^2`, `#cells per band = nphi = eps^{-1} = vol^2`, `#caps = eps^{-2} = vol^4`.
* `B_W = eps N = vol^3` (band count, main term; divisor bound).
* Determinant bound (main.tex Thm rate52 at the critical scale): `N_c <= eps^{-1} = vol^2` per cap.
* `D(W) = sum_{0<|l|<=eps^{-1}} c_l |S_l(W)|^2` with `c_l = eps(1+O(l eps))` (NOTES §15(d)).

---

## 2. The reduction (rigorous)

**Proposition 1 (per-band variance suffices).** Suppose that for every `0 < eps < 1/2` and every band `W` of the
`eps`-grid, `D(W) <= vol^{4-2delta}`. Then every cap count satisfies `N_c <= vol + vol^{2-delta}`, and consequently
the exchange rate satisfies `alpha >= 2 + 1/(2-delta)`. In particular any `delta > 0` gives `alpha > 5/2`.

*Proof.* Each cap lies in some band and `D(W) >= (N_c - vol)^2`, so `N_c <= vol + vol^{2-delta}` at the process
radius `eps = 2^{-L}`. Put `alpha = 2 + 1/(2-delta)`. For `tau <= alpha L` one has `vol = 2^{tau-2L}` and
`vol^{2-delta} = 2^{(tau-2L)(2-delta)} <= 2^{tau/alpha}`, because `(tau-2L)(2-delta) <= tau/alpha` is equivalent to
`tau <= 2L(2-delta)/[(2-delta) - 1/alpha] = L[2 + 1/(2-delta)] = alpha L`; and
`vol = 2^{tau-2L} <= 2^{tau/alpha}` likewise. Hence `N_c <= 2^{tau/alpha+1}` for every `tau <= alpha L` and every
cap at the process radius `eps`; monotonicity in `tau` and the Gibbs step (Lemma gibbs, as used in the proof of
Thm rate52) give the rate. ∎

So (Target R) is a sufficient condition; it is *strictly weaker* than the exact in-band pair asymptotic of §12(b)
(no main term is required, only a relative upper bound).

**Proposition 2 (exact pair form; rigorous).** For a band with `nphi` cells and counts `N_c`,

```
    D(W) = P_eps(W) - B_W^2/nphi ,   P_eps(W) := sum_{c in W} N_c^2 ,                            (2.1)
    R(W) = P_eps(W)/B_W - B_W/nphi = P_eps(W)/B_W - vol(1+o(1)) .                               (2.2)
```

`P_eps(W)` is exactly the number of ordered pairs of words of `W` whose azimuthal separation is at most one cell
width. Hence (Target R) is *equivalent* to

```
    P_eps(W) <= (1 + vol^{-2delta}) (B_W/nphi) B_W ,        B_W/nphi = vol .                     (2.3)
```

*Proof.* Expand `sum_c (N_c - B_W/nphi)^2`. ∎

Thus the target is: *the `eps`-close azimuthal pair count of every band exceeds its exact random value by at most a
relative factor `1 + vol^{-2delta}`.* No absolute main term and no uniformity over the cap centre is involved: the
band mean is exact.

**Proposition 3 (the mean of `R` is 1 up to `2^o`; rigorous).** Summing (2.1) over bands,

```
    sum_W D(W) = sum_caps N_c^2 - sum_W B_W^2/nphi .
```

Now `sum_W B_W^2/nphi = eps^{-1}(eps N)^2/(eps^{-1}) = (eps N)^2 = vol^6`, and the isotropic pair count of
NOTES §12(b)/§16(a) gives `sum_caps N_c^2 <= 2^{o}(vol^6 + vol^5) = 2^o vol^6`. Hence

```
    sum_W D(W) <= 2^{o(tau)} N = 2^{o(tau)} vol^5 ,      E_W R(W) = 1 + o(1) .                     (2.4)
```

So (Target R) asks that *every* band be at most `vol^{1-2delta}` times the average over bands. This is a relative
uniformity statement, and it is the sharpest form of the in-band condition: the average is known exactly and no
absolute main term is needed.

---

## 3. The exact benchmark: the best rigorous bound is attained, up to `2^o`, by the spike

**Proposition 4 (best rigorous bound on the short-range mass).** The exact long-range Parseval of NOTES §16(a)(D)
gives `sum_{|l|<=Lambda} |S_l(W)|^2 = Lambda B_W 2^{o}` for `Lambda >= B_W`; at `Lambda = B_W` this is `B_W^2 2^o`.
Since the short range `|l| <= eps^{-1} = vol^2` is a sub-range of `|l| <= B_W = vol^3`, one has

```
    sum_{0<|l|<=eps^{-1}} |S_l(W)|^2  <=  B_W^2 2^{o} ,      hence      D(W) <= eps B_W^2 2^o = vol^4 2^o ,   R(W) <= vol 2^o .   (3.1)
```

This is the best bound available; the determinant per-cell bound gives only `D <= eps^{-1}B_W = vol^5` (`R <= vol^2`),
and the per-`l` Ramanujan bound gives `D <= eps·eps^{-1}·N = N = vol^5` (`R <= vol^2`).

*Proof.* `|S_l|^2` summed over the long range is `B_W^2` by the diagonal (each of the `B_W` words contributes once);
the short range is a subset. ∎

So the chain of scales is now clean and exact:

| scale | `D(W)` | `R = D/B_W` | short-range fraction `sum_short |S_l|^2 / B_W^2` | status |
|---|---|---|---|---|
| Poisson truth (numerics §5) | `B_W = vol^3` | `1` | `≈ 0.3/vol` | true, unproved |
| `alpha > 5/2` threshold (Target R) | `vol^{4-2delta}` | `vol^{1-2delta}` | `vol^{-2delta}` | sufficient |
| best rigorous bound (Prop. 4) | `vol^4` | `vol` | `1` | proved, **sharp up to `2^o`** |
| spike of NOTES §16(c) | `(1/eps)(1-vol)^2 = vol^4` | `vol` | `1/2+o(1)` | attains the bound up to `2^o` |

**Proposition 5 (the spike attains (3.1)).** For the configuration `M_vol` of NOTES §16(c) — one critical cap, one
word in each of its `eps^{-1}` tube cells, Poisson background elsewhere — the cap's band has one cell containing
`M = eps^{-1} = vol^2` words and all other cells at the mean `vol`. Hence

```
    D(W_spike) = (vol^2-vol)^2 + O(vol^3) = vol^4(1+o),      R(W_spike) = vol(1+o),
    sum_{0<|l|<=eps^{-1}}|S_l(W_spike)|^2 = eps^{-1} M^2 = B_W^2 (1+o) .                        (3.2)
```

The short range here is the sub-range `|l| <= eps^{-1}`, and `M = eps^{-1}`, so `sum_short = eps^{-1}M^2 = B_W^2(1+o)`
(equivalently, all `M` words lie in one cell of width `eps`, so the pairs at separation `<= eps` are `M^2`). The
long-range diagonal value `sum_{|l|<=B_W}` is `2B_W^2(1+o)` for the spike: the spike's `M` words fall into
`B_W eps = vol` sub-cells of width `1/B_W`, giving `vol·vol^2 = B_W` pairs, and the Poisson background gives
another `B_W`. So the spike's short-range fraction is `1/2+o(1)`, i.e. it attains (3.1) up to the absolute constant
`2` (absorbed in the `2^o`). The spike also satisfies: every tube cell contains exactly one word (so the determinant
cell bound is not violated); the band count is `B_W <= eps N` (not violated); `sum_W D(W) >= vol^4 <= 2^o N` (the
exact band sum is not violated); and `|S_l| ~ M = vol^2 <= N^{1/2} = vol^{5/2}` (Ramanujan is not violated).

So *all* the known inequalities are simultaneously saturated, up to the unavoidable `2^o`, by the spike, and none of
them has a power of `vol` of slack. This is the sharpest quantitative form of the §16(c) statement: the equality
case of the best known bound is exactly the `alpha = 5/2` extremal configuration.

---

## 4. What each input gives, and why none reaches the threshold

| input | bound on `R(W)` | reason |
|---|---|---|
| trivial (`N_c <= B_W`) | `vol^3` | `D <= B_W^2` |
| determinant (`N_c <= eps^{-1}`) | `vol^2` | `D <= eps^{-1}B_W = vol^5` |
| per-`l` Ramanujan (`|S_l| <= N^{1/2}2^o`) | `vol^2` | `D <= eps·eps^{-1}N = N` |
| exact band sum (Prop. 3) | average `1` | a single band may carry all of it |
| exact long-range Parseval (Prop. 4) | `vol` (sharp up to `2^o`, Prop. 5) | `sum_{|l|<=B_W}|S_l|^2 = B_W^2 2^o` and `eps^{-1} < B_W` |
| Liouville gap principle | none | minimum non-zero azimuthal separation `>= 1/N^4 = eps^{10}`, far below the cell width `eps` |
| positivity / integrality of `N_c` | none | the spike has `N_c in {0,1}` |
| Hecke recursion of deviation fields (§16(b)) | none | Poisson growth saturates Ramanujan (`|r| = 2`) |

Two comments.

**(a) The Liouville gap is useless at the critical scale.** If two words of the same band have different azimuths,
`z = tu'/(t'u) in Q(zeta_8)` has non-zero imaginary part, whose `sigma_1`-value is `>= 1/|sigma_2 Im z| >= 1/N^2`,
while `|z| = O(N)`; hence the separation is `>= 1/N^4`. Since `eps = N^{-2/5}`, this is `eps^{10}` — ten powers of
`eps` below the cell width. So `P_eps` is a count of genuinely tiny separations, not of exact coincidences, and the
gap principle cannot help.

**(b) The short range is exactly one factor `vol` below the diagonal range.** The diagonal (exact Parseval) is
available at `Lambda >= B_W = eps N = vol^3`; the required range is `Lambda <= eps^{-1} = vol^2`. The ratio is
`1/vol`, and it is exactly the factor by which the spike exceeds the truth. This is the same statement as "the gap
is the whole range `0 < |l| <= 1/eps`" of §16(a), now with the exact ratio and with the equality case identified.

---

## 5. Numerical test (k = 10..14, critical scale `beta = 4/5`)

Code `numerics/spectral_flat.py`, `numerics/scaling_fit.py`; enumeration by the existing `numerics/sl.c`
(`c10 ... c14` at `beta = 0.80`; run times 0.02 s, 0.06 s, 0.2 s, 1.3 s, 6.5 s; 8 threads). Bulk `|z| <= 0.8` as in
`moments.py`. Output `scratch/round_dsh4_spectral_out.txt`.

| k | nb | N | `vol` (=`lambda`) | `vol^2` | `R` mean | `R` std | `R` max | `sum_W D/N` | `E_short/B_W^2` | `(E_short/B_W^2)·vol` | max cell / `vol` | max cell · `eps` |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 10 | 256 | 524287 | 20.4 | 415 | 0.909 | 0.157 | 1.42 | 0.724 | 1.36e-2 | 0.278 | 1.87 | 0.297 |
| 11 | 446 | 2097151 | 26.8 | 721 | 1.039 | 0.137 | 1.43 | 0.829 | 1.03e-2 | 0.277 | 1.90 | 0.229 |
| 12 | 776 | 8388607 | 35.5 | 1258 | 0.997 | 0.108 | 1.37 | 0.797 | 8.90e-3 | 0.316 | 1.83 | 0.168 |
| 13 | 1351 | 33554431 | 46.8 | 2192 | 1.019 | 0.086 | 2.41 | 0.815 | 6.86e-3 | 0.321 | 2.39 | 0.166 |
| 14 | 2353 | 134217727 | 61.7 | 3811 | 1.058 | 0.070 | 2.05 | 0.847 | 5.14e-3 | 0.317 | 1.68 | 0.088 |

Readings.

1. **`R = 1` to a few per cent** for `k >= 11` (mean 0.997–1.058; the `k = 10` deficit 0.909 is the same finite-size
   effect as in Test D). The per-band variance is Poisson. The max over `≈2000` bands is 1.37–2.41, i.e. Gaussian
   tails, not a structural excess.
2. **`sum_W D(W)/N = 0.72-0.85`**, the deficit being the non-bulk bands and the one degree of freedom removed by the
   row mean. This confirms Prop. 3 up to the excluded bands: the band-summed variance is at the level of `N`.
3. **The short-range spectrum is flat.** `E_short(W) := sum_{0<n<=N}|S_{8n}(W)|^2` satisfies
   `E_short/B_W^2 ≈ 0.31/vol` with log–log slope `-0.85` over `k = 10..14` (flat-spectrum prediction `-1`; the range
   is short and the constant contains the folding factor). Equivalently the short range carries a fraction
   `≈ 0.3/vol` of the diagonal value `B_W^2` — exactly the truth row of the table of §3, a factor `vol` below the
   bound and below the spike. The Fourier identity `D(W) = sum_{l != 0} c_l |S_l(W)|^2` of §15(d) is confirmed:
   `D/(E/nphi) = 3.19-3.85`, constant in `k` (the constant is the folding/normalisation factor).
4. **The maximum cell is at the volume level, not the determinant level**: `max cell / vol = 1.7-2.4`, while
   `max cell · eps = 0.09-0.30`, a factor 3–11 below the determinant bound; `P(N_c > vol^2/4) = 0` in every run.
   No cell is anywhere near the spike.
5. **The richest cells and the most anomalous bands sit at low-height arithmetic centres, with `O(1)` excess.**
   At `k = 13` the top cells are at `z = +-0.7076 = +-1/sqrt2` and `z = 0` (the equator), all with `phi ≈ 0`
   (mod `pi/8`); at `k = 12` the top cells are at `|z| = 0.9343` and `0.4162`, again with `phi ≈ pi/8` or `0`.
   The counts are `2.0-2.4` times the mean. The most anomalous *band* (`R = 2.41` at `k = 13`, `2.05` at `k = 14`)
   is at `z = 0`, the equatorial Clifford point `|+>`. This is consistent with the paper's special-point excesses
   (`numerics/RESULTS.md`, `caps.c`) and with Remark what52 ("near rational points of small height"), and it
   supports the diagnostic that the extremal configuration of the *true* orbit is arithmetic. But the excess is
   `O(1)`: at `k = 13` the richest cell holds `2.4` times the mean (a factor `6` below the determinant level
   `eps^{-1} = 676` and a factor `20` below the spike value `vol^2 = 2192`), and `R_max = 2.41` is a factor `2.8`
   below even the `delta = 1/4` threshold `vol^{1/2} ≈ 6.8` and three orders of magnitude below `vol^2 ≈ 2.2e3`.

Since `vol ≈ 62` at `k = 14` and the threshold at `delta = 1/4` is `vol^{1/2} ≈ 8`, the measured `R` (max 2.05) is
still below even a rate `alpha = 2 + 1/(2-1/4) = 2.571`. The numerics cannot see the threshold — the truth is far
on the safe side. What they do show is that the three scales `1`, `vol`, `vol^2` are cleanly separated, and that the
truth sits at the bottom of the range with the expected Poisson scatter.

---

## 6. Where the route stops, and whether it is a new barrier

**Where it stops.** At (2.3): the route needs a bound on the `eps`-close azimuthal pair count of a single band that
is a relative `vol^{-2delta}` improvement over the exact random value `(B_W/nphi)B_W`. Equivalently, it needs the
short range `|l| <= eps^{-1}` to carry a fraction `<= vol^{-2delta}` of the diagonal mass `B_W^2`. Everything in §4
is compatible with the fraction being `1` (the spike, which attains the best known bound), while the truth is
`≈ 0.3/vol`. So the required statement is: *the short-range fraction is strictly less than 1 by a power*, i.e. the
spike does not occur. This is exactly the `alpha > 5/2` problem, and every input listed in §4 fails to exclude the
spike.

The precise failure points are:

* the determinant method bounds each tube cell by one word and gives only `R <= vol^2`, one factor `vol` above the
  sharp bound (3.1) and two factors above the threshold;
* per-`l` Ramanujan gives the same `vol^2`;
* the exact long-range Parseval gives the sharp `vol` but is *attained up to `2^o`* by the spike, so it has no
  power of `vol` of slack;
* the exact band sum gives the average `1` but a single band may carry all the variance (the spike carries `1/vol`
  of it, so the band sum is not even close to violated);
* positivity and integrality are satisfied by the spike (`N_c in {0,1}`);
* the Liouville gap `>= 1/N^4 = eps^{10}` is far below the cell width, so it cannot convert `P_eps` into a count of
  exact coincidences;
* the Hecke recursion of deviation fields has Poisson growth exactly saturating Ramanujan (§16(b)), so it cannot
  propagate a bound from the average to a single band.

**Is it a new barrier?** No. It is the in-band pair / `M_0` barrier of NOTES §12(b), §16(a), §16(i), in a form where
the main term is exactly subtracted (Prop. 2), the mean over bands is exactly `1` (Prop. 3), and the best rigorous
bound is attained, up to `2^o`, by the extremal configuration (Props. 4–5). The new quantitative content is the exact
scale chain of §3: truth `1`, threshold `vol^{1-2delta}`, sharp bound `vol`, and the spike *is* the equality case.
So the required improvement is precisely one factor `vol` (or `vol^{2delta}` if one only wants a rate
`2 + 1/(2-delta)`), and it is not an improvement of any inequality currently available: it is the exclusion of the
equality case.

**What a new input would have to be, in this language.** A bound on `P_eps(W)` — the number of pairs of words of a
single band at azimuthal separation at most one cell — that is a relative power saving over `(B_W/nphi)B_W`.
Equivalently, a bound on `sum_{0<|l|<=eps^{-1}}|S_l(W)|^2` that is a factor `vol^{2delta}` below the flat value
`eps^{-1}B_W`, uniformly in the band. Neither a per-`l` bound (Ramanujan is sharp at the flat total) nor the exact
long-range Parseval (which is the diagonal) can supply it: it is a genuinely two-point, single-band, single-scale
statement about the `eps`-neighbourhood of the diagonal in the azimuthal correlation.

---

## 7. Files and reproduction

```
numerics/sl.c                 unchanged; the enumeration used here
numerics/spectral_flat.py     new: per-band D(W), R(W), short-range energy E_short(W), occupancy
numerics/scaling_fit.py       new: scaling fits (R vs vol, E_short/B_W^2 vs vol), anomaly location
scratch/round_dsh4_spectral_out.txt   captured output of both scripts
scratch/build/                build directory with the c10..c14 data (not committed)
```

Reproduce (8 threads, under 10 s in total for `k <= 14`):

```
cd research/rate3/numerics
gcc -O3 -march=native -fopenmp -o build/sl sl.c -lm
for k in 10 11 12 13 14; do (cd build && OMP_NUM_THREADS=8 ./sl $k 0.80 c$k); done
python3 spectral_flat.py build/c10 build/c11 build/c12 build/c13 build/c14
python3 scaling_fit.py  build/c10 build/c11 build/c12 build/c13 build/c14
```

`k = 15` (npairs `5.4e8`, `nrep ≈ 3.3e8`) is feasible in about 40 s / 3 GB but was not needed; `k = 16` would need
about 10 GB for the angle array.
