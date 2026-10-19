VERDICT: NO

**Summary.** Route: the **weight-aspect Petersson / Kuznetsov formula**. The single-cap count at the critical scale is a
spectral sum `N_c = sum_f c_f lambda_f(P^{2k})` over the Hecke family of weight `(2j+2, 2)`, `j <= 1/eps = 2^{2t/5}`,
of size `~~ eps^{-2}` (NOTES §14(b)). In the *weight* aspect the first-place Bessel factor is `J_{2j+1}(x_1)` with
`x_1 = 4 pi 2^{t/2}/|sigma_1 c|` and `2j+1 ~~ 2/eps`, so it is **exponentially small** for all moduli with
`|sigma_1 c| > (2 pi + o(1)) 2^{t/10}` — a genuinely new and very strong suppression that no earlier round used.
Key idea: if the Kloosterman off-diagonal of the weight-aspect Petersson formula were negligible, the diagonal (a
delta `delta_{m n}`) would be isolated and `sum_f omega_f lambda_f(m) lambda_f(n)` would be computable *exactly*,
which is exactly the kind of single-norm input NOTES §16(c) says is missing. Where it stops: over `K = Q(sqrt 2)`
the weight is the *pair* `(2j+2, 2)`, so the second place contributes `J_1(x_2)` with `x_2 = 4 pi 2^{t/2}/|sigma_2 c|`,
which has **no exponential decay** (weight 2). At the saddle of the first-place factor, `x_1 = 2j+1`, i.e.
`|sigma_1 c| ~~ 2 pi 2^{t/10}`, the ideal moduli accumulate (`~~ 2^{3t/5}` of them in the box), and the crude
Kloosterman contribution `~~ 2^{0.17 t}` *grows* and exceeds the diagonal term `1`, so this bound does not isolate
the diagonal (it does not decide the true size of the off-diagonal).
Independently, and independently of the off-diagonal: the cap count is a **linear** functional of the Hecke
eigenvalues while Petersson evaluates **bilinear** ones; a majorant whose theta coefficients were a single Hecke
sequence `lambda_f(m)` would give `sum_w g(z_w) = 1 + o(1)` by Petersson while `g >= 1` on a cap holding `vol = 2^{t/5}`
points — a contradiction, so no "single-Hecke majorant" exists. Finally the sharp cap's spectral `L^1` mass is `1`
(`0.618` in degrees `<= 1/eps`, `0.382` above), so the per-degree bound is `(t+1) 2^{t/2}` against the determinant's
`2^{2t/5}`: the spectral route is *quantitatively dominated* by the determinant at the critical scale. No `alpha > 5/2`.

New and rigorous/checked this round: (i) the explicit weight-aspect Bessel-factor computation, including the
exponential smallness below the saddle (numerically `J_{4707}(4236) = 1.1e-66` at `t = 28`) and the exact location of
the saddle `|sigma_1 c| = 4 pi 2^{t/2}/(2j+1) ~~ 2 pi 2^{t/10}`; (ii) the **saddle obstruction**: the weight aspect
fails not because the off-diagonal is large pointwise but because the first-place suppression is *maximal* exactly
where the moduli are densest, and the second place has weight 2 and no decay, so the crude off-diagonal grows like
`2^{0.17 t}`; (iii) the **no-single-Hecke-majorant** no-go (a rigorous contradiction from the Petersson diagonal);
(iv) the spectral `L^1` mass table, showing the sharp cap is `61.8%` inside the critical degree and `38.2%` outside.

All code is `numerics/round17_petersson.py`; output `scratch/round_dsh17_petersson_out.txt`. `main.tex` untouched;
nothing outside `research/rate3` modified.

---

## 1. The route, and why it is not one of the ruled-out routes

**The route.** Let `t = tau` be the T-count, `eps = 2^{-2t/5}` the critical cap radius, `N = 2^t`, `vol = N eps^2 = 2^{t/5}`,
`1/eps = 2^{2t/5} = vol^2`. By the theta lift of NOTES §14(b), a cap count is a spectral sum

```
   N_c = sum_f c_f lambda_f(P^{2k}),          f in a Hecke basis of weight (2j+2, 2),  j <= 1/eps,   #f ~~ eps^{-2},
```

with `c_f = <1_cap, theta_f>` the cap's theta periods and `lambda_f(P^{2k})` the Hecke eigenvalue at the prime of norm
`4^k = N`. The *weight* of the forms is `(2j+2, 2)`; the first place has weight `~~ 2/eps`, which is the only place in
this problem where a parameter is *large in the weight aspect*.

The new idea is to use the **weight-aspect Petersson formula**. For a pair `m, n in O_K` totally positive it has the
standard shape (product of one Bessel factor per real place; I use only the shape and the Airy asymptotics, not the
exact constants of the Kloosterman normalization over `K`)

```
   sum_f omega_f lambda_f(m) lambda_f(n)  =  delta_{m n}  +  (Kloosterman)      (1.1)
   (Kloosterman) = sum_{c != 0} |N c|^{-1/2} S(m,n;c) J_{2j+1}(x_1) J_1(x_2),   x_i = 4 pi sqrt(m n)/|sigma_i c| .
```

The point is that `J_{2j+1}` is *exponentially* small whenever its argument is below its order, and the order is
`~~ 2/eps = 2^{0.4 t}`. So for "most" moduli `c` the off-diagonal would be invisibly small, the diagonal `delta_{m n}`
would be isolated, and (1.1) would be an *exact* evaluation of a bilinear Hecke sum at a *single* norm — precisely the
kind of single-norm, sub-`sqrt N` arithmetic input that NOTES §16(c)/(g) identify as missing. That is the whole hope.

**Why this is new.** No earlier round used the weight aspect:
- dsh (round 1) and dsh8 used Hecke *traces* and *class functions* — invariant, not weight-aspect, objects.
- dsh10 used the *degree* (Kesten / free-product) aspect, i.e. the `j`-dependence of the spherical coefficients, and
  showed per-degree inputs are stuck at `sqrt N`; it did not use the Hecke/Petersson structure at all.
- NOTES §14(b) records the spectral dictionary and the remark "Petersson over `K` has no decay at `sigma_2`, where the
  weight is 2", but never computes the weight-aspect Bessel factors, never locates the saddle, and never asks whether
  the diagonal can be isolated. The computation below shows *quantitatively* where that remark bites.
- It is not a determinant/Gram/norm-form/height-packing input (dsh2, dsh5, dsh7, dsh13), not a trace/class-function
  input (dsh, dsh8), not a Kesten/spectral-degree input (dsh4, dsh10), not 2-adic (dsh9), not sumset/additive
  (dsh16), not the `eps`-net reduction (dsh15). The object — the *weight-aspect* Kloosterman/Bessel off-diagonal of the
  theta lift — appears in none of them.

---

## 2. The positive half: the first-place factor is exponentially small away from its saddle

Write `n = 2j+1` for the order of the first-place Bessel factor. With `m = n = n_t` one has `sqrt(mn) = 2^{t/2}` at both
places (both real embeddings of `n_t` have the same absolute value, `sqrt(n_t n_t) = n_t = 2^{t/2}`), so

```
   x_1 = 4 pi 2^{t/2} / |sigma_1 c|,        n = 2j+1 ~~ 2/eps = 2^{1+2t/5}.
```

`J_n(x)` is exponentially small in `n` for `x < n - O(n^{1/3})` (the Airy transition), and oscillatory with amplitude
`~~ x^{-1/2}` for `x > n`. Hence the first-place factor is exponentially small whenever

```
   |sigma_1 c|  >  4 pi 2^{t/2} / (2j+1)  =  (2 pi + o(1)) 2^{t/2 - 2t/5}  =  (2 pi + o(1)) 2^{t/10}.        (2.1)
```

Numerically (table B, `numerics/round17_petersson.py`): at `t = 28`, order `n = 4707`, `x_1/n = 0.9` gives
`J_{4707}(4236) = 1.1e-66`; at `t = 32`, `x_1/n = 0.9` gives `1.2e-196` (order `14261`). So all moduli with `|sigma_1 c|` a fixed
multiple of `2^{t/10}` are completely killed by the weight aspect. This is the part of the route that works, and it is
much stronger than anything available in the degree aspect.

## 3. The obstruction: weight `(2j+2, 2)` is large at one place only, and the saddle is where the moduli live

Two independent things go wrong.

**(a) The second place has weight 2.** Over `K = Q(sqrt 2)` the archimedean weight is a *pair* `(k_1, k_2) = (2j+2, 2)`,
and the off-diagonal (1.1) carries the *product* `J_{2j+1}(x_1) J_1(x_2)` (one Bessel factor per real place). The second
factor is

```
   x_2 = 4 pi 2^{t/2} / |sigma_2 c|,       J_1(x_2) = O(1)   for  |sigma_2 c| >~ 2^{t/2},
```

and table B shows `J_1(x_2) = -1.5e-1` at `|sigma_2 c| = 2^{t/2}`: it is a *fixed* constant, never exponentially small.
So the second place supplies no suppression at all. To make `J_1(x_2)` small one needs `|sigma_2 c| >> 2^{t/2}`, which
is a condition on the *norm* of the modulus, not on the weight; it is not available uniformly.

**(b) The saddle of the first-place factor is at `|sigma_1 c| ~~ 2 pi 2^{t/10}`, which is exactly the
`sigma_1 c ~~ 2^{t/10}`-scale at which the ideal lattice has `~~2^{t/10}` moduli per unit `sigma_2`-length.** At `x_1 = n` the first-place factor is maximal,
`J_n(n) ~~ n^{-1/3} = 2^{-(2/15)t}`, not exponentially small. The number of integral ideals `c` in the box
`|sigma_1 c| <= 2 pi 2^{t/10}`, `|sigma_2 c| <= 2^{t/2}` is `~~ (2 pi 2^{t/10})(2^{t/2}) = 2 pi 2^{3t/5}`; those near the
saddle form a positive proportion of it. With the normalization `|N c|^{-1/2} = (|sigma_1 c| |sigma_2 c|)^{-1/2}
~~ 2^{-(1/10 + 1/2)t} = 2^{-0.3t}` one gets the crude accounting of table C,

```
   (Kloosterman)  <~  #moduli * J_n(n) * |N c|^{-1/2}
                  ~~  2^{0.6t} * 2^{-0.133t} * 2^{-0.3t}  =  2^{0.167t}      (crude),
```

which grows; table C gives `1.0e1, 2.5e1, 6.4e1, 1.6e2` at `t = 20, 28, 36, 44`, i.e. `2^{0.17t}`. So even this crude
off-diagonal *exceeds the diagonal term `1`* and grows with `t`.
So the crude off-diagonal bound is `>> 1` and the diagonal is **not isolated by it**. This is a saddle/Airy
phenomenon, not a loss in a constant: the weight aspect suppresses the off-diagonal exactly where the moduli are
sparse, and gives nothing where they are dense. (The crude bound is an upper bound for `sum |Kloosterman terms|`; a
cancellation in the Kloosterman sums could still make the true off-diagonal small, but then one is back to the
standard `S(m,n;c)` cancellation problem, which is the original `sqrt N` input and not a weight-aspect gain.)

**Conclusion of §3.** The weight-aspect Petersson formula over `K` is *not* an effective diagonal-isolation device,
because the large weight lives at one of the two real places only. This is the quantitative form of the remark in
NOTES §14(b) that "Petersson over `K` has no decay at `sigma_2`", and it is new in that it locates the failure at the
Airy saddle `|sigma_1 c| ~~ 2 pi 2^{t/10}` and shows that the crude bound *diverges*.

## 4. The second, independent obstruction: linear versus bilinear functionals

Even if the off-diagonal of (1.1) were negligible, the formula would not apply to the cap count. (1.1) evaluates
`sum_f omega_f lambda_f(m) lambda_f(n)` — a **bilinear** functional of the Hecke eigenvalues. The cap count is a
**linear** functional `sum_f c_f lambda_f(n_t)` with `c_f = <1_cap, theta_f>`. Nothing in (1.1) controls it.

This is not a technicality. Suppose one tried to bridge the gap with a **majorant** `g >= 1_cap` whose theta
coefficients are a single Hecke sequence, `g = sum_f omega_f lambda_f(m) theta_f` (the only shape for which (1.1)
applies). Then by (1.1) with `n = n_t`,

```
   sum_{w in X_t} g(z_w)  =  sum_f omega_f lambda_f(m) lambda_f(n_t)  =  delta_{m, n_t} + o(1)  <=  1 + o(1).   (4.1)
```

But `g >= 1` on the cap, and the cap contains `vol = 2^{t/5}` states, so the left side is `>= vol = 2^{t/5}`. For
`t` large this contradicts (4.1). Hence:

> **No single-Hecke majorant of a critical cap exists.** A majorant of a set carrying `vol` orbit points must itself
> carry `>= vol` in its theta coefficients, i.e. it must be a *long* combination `sum_m b_m theta_m` with
> `b_{n_t} >= vol`; then (1.1) turns `sum_w g(z_w)` into `b_{n_t} +` (off-diagonal) and the cap count is bounded by
> `b_{n_t}`, so all the content is in the *size of `b_{n_t}`*, which is the original question. (Rigorous modulo the
> standard Petersson formula (1.1) and the theta-lift identity `sum_{w in X_t} theta_f(z_w) = lambda_f(n_t)` recorded
> in NOTES §14(b); only `g >= 1_cap` is used on the geometric side.)

Finally, the *linear* route's quantitative ceiling: with `|lambda_f(P^{2k})| <= 2 sqrt(N)·2^{o}` (Ramanujan for the
prime of norm `N`; the paper's proved spectral input, Theorem tube / App. tube, is `C_1 N eps^2 + C_2 (t+1) 2^{t/2}`),
one gets

```
   N_c  <=  (t+1) 2^{t/2} * sum_f |c_f| ,
```

and table A computes the `L^1` mass of the sharp cap: with `a = 1 - eps^2/2` and
`c_j = (P_{j-1}(a) - P_{j+1}(a))/2`,

| `t` | `1/eps` | L1 mass up to `1/eps` | partial sum | L2 norm | per-degree bound | `1/eps` |
|---|---|---|---|---|---|---|
| 12 | 27.9 | 0.6225 | 0.6225 | 0.389 | 5.2e2 | 2.8e1 |
| 20 | 256 | 0.6178 | 0.6178 | 0.383 | 1.3e4 | 2.6e2 |
| 28 | 2353 | 0.6175 | 0.6175 | 0.383 | 2.9e5 | 2.4e3 |
| 32 | 7132 | 0.6174 | 0.6174 | 0.383 | 1.3e6 | 7.1e3 |

All `c_j` are *positive* below the critical degree, the partial mass is `0.618…` and the total mass is `sum_j c_j = 1`
(the value of the cap indicator at the pole). So `38.2%` of the cap's spectral mass sits in degrees strictly above
`1/eps`: the sharp cap is **not** resolved by its critical degree, and no truncation at `1/eps` can be accurate
(Gibbs). Consequently the per-degree spectral bound is `~~ (t+1) 2^{t/2}`, i.e. exponent `1/2`, against the
determinant's `2^{2t/5}` = exponent `0.4`: the spectral route is *worse* by `2^{0.1t}` at the critical scale, in
agreement with NOTES §14(b) and dsh10.

## 5. Numerics (`numerics/round17_petersson.py`, output `scratch/round_dsh17_petersson_out.txt`)

- **Table A** (sharp-cap Legendre mass, `t = 10 … 32`): `sum_{j<=1/eps}|c_j| = 0.6174–0.6243`, all coefficients
  non-negative, `||c||_2 = 0.383`, tail `0.382`. Confirms the `L^1` ceiling `1` and the failure of the critical-degree
  truncation.
- **Table B** (weight-aspect Bessel factors): at `t = 28`, `J_{4707}(0.9·4707) = 1.1e-66`, at `t = 32`
  `J_{14261}(0.9·14261) = 1.2e-196`; and `J_1(x_2)` sits at `-0.154` for `|sigma_2 c| = 2^{t/2}`, `-1.0e-2` at
  `2^{3t/4}`, `9.6e-5` at `2^t`. So the first place is exponentially strong, the second place is at best polynomially
  weak.
- **Table C** (crude saddle accounting): `#moduli * J_n(n) * |Nc|^{-1/2} = 1.0e1, 2.5e1, 6.4e1, 1.6e2` at
  `t = 20, 28, 36, 44`, i.e. growing like `2^{0.17t}`. The crude off-diagonal bound is not small.

The numerics are used only for the two *structural* statements (exponential smallness of `J_n` below the saddle;
growth of the crude saddle count). Both are stable over the whole range and follow from the standard Airy asymptotics;
the exact `t`-values are illustrative.

## 6. Where the round stops, and whether it is a new barrier

**Stopping point.** §3(b): the first-place Airy saddle `|sigma_1 c| = 4 pi 2^{t/2}/(2j+1) ~~ 2 pi 2^{t/10}` is exactly
the scale on which the ideal moduli are dense, and the second place has weight 2 and no decay. Hence the weight-aspect
Kloosterman off-diagonal bound is `~~ 2^{0.17t}` (crude), so the Petersson diagonal is not isolated by it. §4 adds an
independent
obstruction: the cap functional is linear, Petersson is bilinear, and no single-Hecke majorant can exist (4.1).

**Is it a new barrier?** It is a new *form* of the known `sqrt N`/Ramanujan barrier, with two new quantitative
pieces:
1. the weight-aspect computation (1.1)+(2.1): a *new tool* that does work (exponentially strong first-place
   suppression) and a *new precise failure point* (the Airy saddle at `sigma_1`-norm `2^{t/10}`, where the modulus
   count wins);
2. the no-single-Hecke-majorant no-go (4.1): a rigorous structural statement that the missing single-norm input
   cannot be supplied by *any* theta-series majorant whose coefficients are Hecke eigenvalues;
3. the `L^1`-mass table: the sharp cap keeps `38.2%` of its spectral mass above the critical degree, so the
   per-degree bound is `(t+1)2^{t/2}`, exponent `1/2 > 0.4`.

It reduces to the known barrier in the final accounting: the needed object is still a *single-norm, single-cap,
sub-`sqrt N`* statement (NOTES §16(c)/(g)), and the spectral/Hecke direction is closed for a *structural* reason —
the cap count is a linear functional, while every exact Hecke identity (Petersson, Kuznetsov, trace formula) controls
bilinear ones. The live targets therefore remain the four of HANDOFF §4, all of which are arithmetic/geometric rather
than spectral.

**Files.** `numerics/round17_petersson.py` (tables A–C), `scratch/round_dsh17_petersson_out.txt` (captured output).
`main.tex` untouched; no file outside `research/rate3` modified.
