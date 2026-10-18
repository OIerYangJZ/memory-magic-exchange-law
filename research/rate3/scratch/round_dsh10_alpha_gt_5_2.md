VERDICT: NO

**Summary (route, key idea, where it stops).** This round attacks the cap count with a genuinely new input: the
*word-length / free-product (Kesten) transfer operator* of the Clifford+T ball, i.e. the self-similar measure on
the Bloch sphere obtained by pushing forward the uniform measure on the T-count ball of the Matsumoto–Amano
normal form. The cap count is expanded in zonal spherical harmonics,
`N_c(eps,t) = sum_j c_j(eps) lambda_j(t,c)`, `lambda_j(t,c) = sum_{W in Lambda_t} P_j(c.z_W)`, with `c_j` the
Legendre coefficients of the cap indicator; the key idea is that the coefficients `lambda_j` are exactly
computable from the word recursion, and that a spectral gap of the transfer operator *uniform in the degree
`j <= 1/eps`* would give a power saving over the determinant bound `1/eps`. **Where it stops:** the exact
coefficients are *square-root sized* (max 18.7 times the square root, RMS 5.6 times it, median `O(1)`, at
`t = 20`), uniformly over `j <= 1/eps`, so the majorant/term-by-term spectral bound is `max_j |lambda_j|`, which is `>= 2^{t/2}` (numerically about `19*2^{t/2}`), and at
`t = 5L/2` is `2^{5L/4}` — *strictly worse* than the determinant `2^L` by `2^{L/4}`. The smallness of the true cap
count (`Theta(2^{t/5+o(t)})`) is a cancellation in the *sum over the sharp cap's frequencies*, not a decay of the word
measure's Fourier coefficients; that cancellation is the known window/Ramanujan barrier. A second, new
obstruction is exact: the cap coefficient is the *phase-invariant part* of the group matrix element (the
unitary lift / Hopf-fibre phase is physically irrelevant), so the raw spin-`j` Kesten operator is *not* the cap
coefficient. The route is
new (dynamical/free-product, not a Hecke trace, determinant/Gram/norm form, height/packing, class function,
variance/`S_l`, or ramified-prime statement), but it reduces to the known square-root barrier and is strictly
weaker than the determinant method.

---

## 1. The route, and why it is not one of the ruled-out ones

**The object.** Let `Gamma = <H,T>` modulo phase, and let `Lambda_t = {W : t_min(W) <= t}` be the T-count ball,
`|Lambda_t| = 72*2^t - 48` (Matsumoto–Amano). A word acts on the Bloch sphere by `z -> W.z`; write
`z_W = W.z_hat`, `z_hat = |0>`. For a cap `C = {z : c.z >= 1 - eps^2/2}` the cap count is

```
   N_c(eps,t) = #{W in Lambda_t : c.z_W >= 1 - eps^2/2}.
```

The determinant method (paper, App. E) gives `N_c <= 1/eps` at the critical scale `eps = 2^{-2t/5}`, and the
rate-relevant question is whether `N_c <= eps^{-1+delta}` for some `delta>0` (equivalently `vol^{2-delta}` in the
notation of the task, where `vol = 2^{t/5}` and `1/eps = vol^2`).

**The new input.** The uniform measure on `Lambda_t` is modelled by a self-similar measure `mu_t` on `S^2`: the T-count ball is
the level set of a free-product / weighted-tree recursion, and the limiting `mu_t` is the push-forward of the
Parry measure of that recursion. Its Fourier coefficients in the zonal (cap-axisymmetric) sector are

```
   lambda_j(t,c) = sum_{W in Lambda_t} P_j(c.z_W) = <Y_{j,c}, (sum_{W in Lambda_t} W_*) Y_{j,c}>,
```

where `P_j` is the Legendre polynomial and `Y_{j,c}` the zonal harmonic at `c`. The *transfer operator* is the
matrix geometric series of the two Matsumoto–Amano syllables `HT` and `SHT` (Section 2). The hope is that its
spectral gap is *uniform in the degree j up to 1/eps*; then `lambda_j` would decay below `2^{t/2}` and the cap
count would beat the determinant.

**Why this is not a ruled-out route.** It uses neither the Hecke trace / class-function relaxation (dsh, dsh8),
nor a five-point/Gram/norm-form determinant (dsh2), nor a height/packing or second-embedding argument (dsh5,
dsh7), nor the normalised in-band variance / `S_l` (dsh4, dsh9), nor the ramified prime (dsh9), nor any of the
routes of HANDOFF §5. The input is the *dynamics of the word-length measure* (free product / Kesten / RPF),
which appears in none of the earlier reports. It is a genuine "new single-cap input" candidate in the sense of
NOTES §16(c): a statement about the local spectral measure of the word set at one cap centre.

## 2. The exact zonal decomposition

Write `a := 1 - eps^2/2`. The indicator of `[a,1]` in `x = c.z` has the Legendre expansion

```
   1_{x>=a} = sum_{j>=0} c_j(a) P_j(x),      c_0 = 1-a,      c_j = (P_{j-1}(a) - P_{j+1}(a))/2  (j>=1).
```

Therefore, formally,

```
   N_c(eps,t) = sum_{j>=0} c_j(a) lambda_j(t,c).                                      (2.1)
```

Two cautions, both exact.

**(i) Gibbs / sharp cutoff.** The expansion converges in `L^2(S^2)` but not at the boundary points; the partial
sums `sum_{j<=J}` overshoot near `x=a`. Since the word set is discrete, the overshoot is *not* negligible: the
numerical section shows partial sums above the determinant while the true count is below it. Thus (2.1) is an
*identity for the full sum* (the count), not a bound for a truncation. Any *upper* bound from the coefficients
must use a *band-limited majorant* `g >= 1_C`, and then

```
   N_c <= sum_{j<=J} |g_j| |lambda_j| <= (sum_{j<=J}|g_j|) * max_{j<=J}|lambda_j|.       (2.2)
```

For any majorant `g` and any `x` in the cap, `1 <= g(x) = sum g_j P_j(x)`, so `sum|g_j| >= 1`; hence (2.2)
gives no better than `max_j |lambda_j|`, *independently of the band limit*.

**(ii) The phase fibre.** The cap is a function of the Bloch point `z = W.z_hat`, not of the unitary `W`: the
Hopf-fibre phase is physically irrelevant. Consequently `lambda_j(t,c)` is the *U(1)-average* of the group
matrix element, not the matrix element itself. Concretely, for the spin-`j` representation `rho_j` and the
`m = 0` vector `|j,0>`, one has `P_j(c.z_W) = <j,0|rho_j(W)|j,0>` **only after averaging the phase**; the raw
matrix element is `e^{ij phi_W} P_j(c.z_W)`, where `phi_W` is the fibre phase. A direct check with the 24 Clifford lifts (`numerics/kesten_operator.py`): the raw `m = 0` matrix elements at
`t = 0` sum to `0` at `j = 6`, while the Legendre sum is `3.0`; the difference is entirely the phase factor. This is a new and exact reason why the group-theoretic Kesten/spin-`j` operator
*overcounts* phases and is not the cap Fourier coefficient.

**The Kesten equation (for the group measure, not the cap coefficient).** The Matsumoto–Amano ball is
`(T|id)(HT|SHT)^m C`, `C` in the 24-element Clifford group; the shell operator in the spin-`j` representation is

```
   S_j(t) = [ M_j^t + rho_j(T) M_j^{t-1} ] * P_C,     M_j = rho_j(HT) + rho_j(SHT),    P_C = sum_{C in Clifford} rho_j(C).
   G_j(z) = sum_{t>=0} z^t S_j(t) = (I - z M_j)^{-1} (I + z rho_j(T)) P_C.              (2.3)
```

This is an exact matrix geometric series; its spectral radius is the growth rate of the group matrix elements.
The numerics of Section 4 show that the *cap-relevant* (phase-averaged) coefficients grow like `sqrt(2)^t =
2^{t/2}`, i.e. at the Ramanujan / square-root rate, not at the trivial rate `2^t` and not at the determinant rate
`2^{2t/5}`.

## 3. The quantitative spectral bound

Assume the per-frequency Ramanujan bound

```
   (R_per)      |lambda_j(t,c)| <= 2^{t/2+o(t)}   for all j <= 1/eps and all cap centres c.
```

This is *not* proved in the notes (the paper's spectral bound is for the cap sum, not per frequency), and the
numerics below show it is *sharp* (saturated up to a bounded factor). Under (R_per), (2.2) and `sum|g_j|>=1`
give

```
   N_c <= 2^{t/2+o(t)}.                                                               (3.1)
```

At the critical scale `t = (5/2)L`, `eps = 2^{-L}`, so `2^{t/2} = 2^{5L/4}` while the determinant is
`1/eps = 2^L`. The spectral-majorant route is therefore *worse than the determinant by a factor*
`2^{L/4}` (in the exponent: `5/4` against `1`). To reach any `alpha > 5/2` one needs `N_c <= 2^{L(1-delta)}`;
(R_per) misses by `2^{L/4+delta L}`. Even a *per-frequency* input can therefore not close the gap: the missing
factor is a power of `eps`, and the only way to obtain it from (2.1) is cancellation in the *sum* over
`j <= 1/eps`, i.e. a statement about the *sharp cap* itself.

**Comparison with the determinant.** The determinant method is a *geometric* argument: five points in a
`delta`-cube force coplanarity, a second determinant puts them on a circle, and the divisor bound leaves
`2^{o(t)}` per circle. It gives `1/eps` at the critical scale, better than (3.1) by `2^{L/4}`. Thus the
free-product/spectral input is *strictly weaker* than the determinant method, not an improvement of it.

## 4. Exact enumeration and the zonal coefficients

`numerics/kesten_ball.c` enumerates the Matsumoto–Amano ball exactly (the cumulative count at `t` is checked
against `72*2^t - 48`; at `t = 20` it is `75 497 424 = 72*2^20 - 48`, and at `t = 22` it is `301 989 840`),
and accumulates for each shell `t`:

- the cap counts at the critical radius `eps_t = 2^{-2t/5}` for 16 fixed centres (the north pole and 15 random);
- the exact zonal coefficients `lambda_j(t,c)` for `j <= J`, by the stable Legendre recurrence, for the north
  pole and one random centre;
- the cap coefficients `c_j` and the term-by-term bound `B_tt = sum_j |c_j| |lambda_j|`.

Output: `scratch/round_dsh10_kesten_out.txt` (t = 20) and `scratch/round_dsh10_kesten_out_t22.txt` (t = 22).

### 4.1 The t = 20 table

`eps = 2^{-8} = 3.90625e-3`, `1/eps = 256`, `vol = 2^{4} = 16`, `2^{t/2} = 1024`.

| quantity | north pole `c=z_hat` | random `c` |
|---|---|---|
| cap count at critical radius | **192** | **156** |
| max over 16 centres | **192** (north pole) | — |
| term-by-term `B_tt` (sum `\|c_j\| \|lambda_j\|`) | **765.5** | **385.8** |
| partial sum `J = 16` | 285.5 | 287.8 |
| partial sum `J = 32` | 286.7 | 288.2 |
| partial sum `J = 64` | 294.4 | 287.2 |
| partial sum `J = 128` | 330.9 | 293.5 |
| partial sum `J = 1/eps = 256` | 401.5 | 288.2 |
| determinant `1/eps` | 256 | 256 |
| volume `2^{t/5}` | 16 | 16 |
| Ramanujan `2^{t/2}` | 1024 | 1024 |

The true cap counts are *below* the determinant (192, 156 < 256); the term-by-term bound is 1.5–3 times the
determinant; and even the *best* truncated Legendre sum is above the determinant (~286 at `J = 32`). The Gibbs
overshoot is the difference between the partial sums and the true count. This is exactly the failure of the
spectral route: the coefficients are not small, and the sharp cutoff needs the *full* sum.

### 4.2 The size of the zonal coefficients

For `t = 20`, over even `j >= 2` up to `J = 1/eps = 256` (128 frequencies):

| statistic of `\|lambda_j\| / 2^{t/2}` | north pole | random centre |
|---|---|---|
| maximum | **18.73** (at `j = 4`) | **11.29** (at `j = 4`) |
| RMS | 5.63 | 1.91 |
| median | 3.73 | 0.71 |
| fraction `> 1` | 0.875 | 0.406 |

The coefficients are *at or above* the square-root scale; they do not decay below it. The largest values are at
the lowest frequencies (`j = 4, 8, 16, 20, 24, 40, 64, 128, 200`), which is the *band* structure (the north
pole is a Clifford/arithmetic centre); the random centre has smaller but still `O(1)` coefficients. At the top
of the range (`j = 252, 256`) the values are `-3.54, +1.57` for the north pole and `+1.04, -0.49` for the
random centre, still `Theta(2^{t/2})`; the t = 18, 20, 22 trend in §4.3 shows no decay.

This is the central numerical fact of the round: **the word measure is at least as rough as a random set in the
zonal sector, so the transfer operator does not supply the missing decay.** The truth is `N_c = Theta(2^{t/5+o(t)})` at generic centres, produced by a cancellation in the sum (2.1), not by
a smallness of the individual `lambda_j`.

### 4.3 The t = 22 run and the trend

`scratch/round_dsh10_kesten_out_t22.txt` (`J = 512`, 8 centres, 102 s): the shell count
`72*2^22 - 48 = 301 989 840` is reproduced exactly. The critical values are `eps = 2^{-8.8} = 2.2436e-3`,
`1/eps = 445.7`, `vol = 2^{22/5} = 21.11`, `2^{t/2} = 2048`.

| quantity | north pole | random |
|---|---|---|
| cap count at critical radius | 640 | 188 |
| max over 8 centres | 640 (north pole) | — |
| term-by-term `B_tt`, `J = 512` | 1304.9 | 558.3 |
| partial sum `J = 16` | 380.5 | 380.1 |
| partial sum `J = 512` | 418.0 | 395.0 |
| determinant `1/eps` | 445.7 | 445.7 |
| volume | 21.11 | 21.11 |
| Ramanujan `2^{t/2}` | 2048 | 2048 |

At `t = 22` the *north pole* (a Clifford/arithmetic centre) has 640 > 445.7, i.e. it is above the *asymptotic*
determinant; this is the known special-point excess, bounded by the paper's `2^{o(t)}` factor
(`2^{eta(22)}` is about `2^{4.9} = 30`, so the finite-`t` theorem allows it). The *generic* centres are below the
determinant (188). The zonal coefficients are the diagnostic, and they are stable:

| `t` | max `\|lambda_j\|/2^{t/2}` (north) | max (random) | RMS (north) | median (north) | fraction `>1` (north) |
|---|---|---|---|---|---|
| 18 | 20.89 (`j=4`) | 12.59 | 5.45 | 2.86 | 0.83 |
| 20 | 18.73 (`j=4`) | 11.29 | 5.63 | 3.73 | 0.88 |
| 22 | 19.40 (`j=8`) | 8.57 | 4.83 | 2.97 | 0.82 |

The maximum and the RMS are *constant* in `t` (about 20 and 5 times the square root), and the median stays
`O(1)`; the maximum and RMS do not decay as `t` grows (the random-centre median drifts slowly, 0.75 -> 0.55, but stays
`O(1)`); there is no power decay. The partial sums stay near
`380-420`, i.e. they do not improve with `t` either; the actual counts are `Theta(vol)` for generic centres and
`vol * 2^{o(t)}` for the special ones.

## 5. Where the round stops; new barrier or known?

**Stops at (2.2)/(3.1).** The transfer operator gives the exact zonal coefficients, but they are square-root
sized. The best bound the coefficient route can give is `max_j |lambda_j|` (via the majorant (2.2)); under the
per-frequency Ramanujan input (R_per) this is `2^{5L/4}` at the critical scale, strictly above the determinant
`2^L`. Unconditionally even (R_per) is not known, so the route is worse still. To beat the determinant one needs cancellation in the *sum* over
`j <= 1/eps` with the sharp cap coefficients, i.e. the cap count itself. That is the known **window/Ramanujan
barrier** of HANDOFF §5 and NOTES §16(e): per-frequency Ramanujan is the two-point level, and the sharp cap
needs more than the two-point level. The route therefore *reduces to a known barrier*; it is not a new
obstruction to `alpha > 5/2`.

**What is new.**
1. The *exact* free-product/Kesten form (2.3) of the word measure, and the exact zonal decomposition (2.1).
2. The *phase-fibre obstruction*: the cap coefficient is the U(1)-average of the group matrix element, so the
   group-theoretic spin-`j` transfer operator is not the cap coefficient. This is an exact reason why the
   obvious Kesten/spin-`j` approach cannot be applied directly to a Bloch cap.
3. The *quantitative* comparison: the spectral-majorant bound is `2^{5L/4}` against the determinant `2^L` and the
   target `2^{L(1-delta)}`; the gap is a full power `2^{L/4+delta L}`.
4. The *numerical* fact that the zonal coefficients saturate the square root for *all* `j <= 1/eps` (max 18.7
   times the square root at `t = 20`), so no per-frequency improvement over Ramanujan is available. This
   extends the black-box model of NOTES §16(c) in a new direction: the *dynamical/free-product* structure of the
   word set is consistent with the spike at the zonal level, so the missing input cannot be a spectral property
   of the word measure; it must be arithmetic (the exact norm/circle structure), as §16(c) already predicted.

**Why this is not a breakthrough.** No new bound on the cap count is proved. The route is a new *negative*
structural result: the word-length/free-product dynamics is invisible at the critical scale, because its Fourier
coefficients are as large as a random set's.

**What a future round should not do.** Do not use the group spin-`j` Kesten operator for the cap coefficient
(the phase fibre is wrong); do not expect per-frequency Ramanujan to beat the determinant (it is sharp and
insufficient); do not look for a decay of the word measure's zonal coefficients (the numerics show none).

**What remains.** The same single-norm, single-cap, sub-`sqrt(N)` arithmetic input as in NOTES §16(c): an exact
identity for the norm/circle structure at the single norm `2^t`, strong enough to give a power saving in the
sharp-cap sum. The free-product dynamics does not provide it.

## 6. Files and reproduction

```
numerics/kesten_ball.c                 exact Matsumoto–Amano ball, cap counts and zonal coefficients
numerics/kesten_operator.py            (exploratory) raw spin-j Kesten operator; shows the phase-fibre mismatch
scratch/round_dsh10_kesten_out.txt     t = 20 output (J = 256, 16 centres)
scratch/round_dsh10_kesten_out_t18.txt t = 18 output (J = 256, 8 centres)
scratch/round_dsh10_kesten_out_t22.txt t = 22 output (J = 512, 8 centres)
scratch/round_dsh10_alpha_gt_5_2.md    this report
```

Reproduce (about 15-50 s at t = 20 depending on threads, 1.7 min at t = 22 with 8 threads):

```
cd research/rate3/numerics
gcc -O3 -march=native -fopenmp -o kesten_ball kesten_ball.c -lm
OMP_NUM_THREADS=8 ./kesten_ball 20 256 16 12345 > ../scratch/round_dsh10_kesten_out.txt
OMP_NUM_THREADS=8 ./kesten_ball 18 256 8 12345 > ../scratch/round_dsh10_kesten_out_t18.txt
OMP_NUM_THREADS=8 ./kesten_ball 22 512 8 12345 > ../scratch/round_dsh10_kesten_out_t22.txt
```

`main.tex` untouched; no file outside `research/rate3` modified.
