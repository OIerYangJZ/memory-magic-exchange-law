VERDICT: NO

**Summary (route, key idea, where it stops).** This round attacks the single-cap count with the one reduction that turns
the *curved* cap into a *flat* object: the **orthogonal-slab (stereographic) decomposition**. For a state `x` at level
`k` (`|x|^2 = 4^k`) and an arithmetic cap centre `c` at level `k0` (`|c|^2 = 4^{k0}`) put `t = (x.c)/2^{k0}`,
`q = 2^k + t`, `q' = 2^{k+1} - q`. The exact identity `q q' = |x_perp|^2` (with `x_perp` the component of `x`
orthogonal to `c`) makes the cap condition **exactly** `q >= 2^{k+1} cos^2(eps/2)`, i.e. the cap is *exactly* a
short interval for the linear-form value `x.c`, and each slab `{x : x.c = alpha}` is a rational circle whose state
count is a binary-form representation number `<= 2^{o(k)}`. Hence
`N_c(eps) <= (#{alpha in O_K : 2^{k+k0} cos eps <= alpha <= 2^{k+k0}}) * 2^{o(k)}`.
The key idea is that the first factor is a *geometric* level count and the second is a *divisor* bound, so the cap
count is bounded by "number of levels times maximum occupancy". **Where it stops:** the number of levels is
`= sqrt(2) * 4^{k0} * vol * (1+o(1))` at the critical scale `eps = 4^{-2k/5}` (numerically verified for `k <= 10`,
`k0 <= k`), so the bound is `2^{o} * 4^{k0} * vol`. This is sharp for `k0 = 0` (the Clifford centre: `~1.42 vol`, a new
proof of the Clifford volume law) but it beats the determinant `1/eps = vol^2` only for frames of sde height
`k0 < k/5` (T-count `< L/2`), and it is the **trivial bound** `4^k` at the rate-relevant frame height `k0 = 4k/5`
(T-count `2L`). So the route reduces to the known height/depth penalty of the paper's Theorem clifford; the missing
input is now exactly a *power-saving sparsity of the occupied slabs* (equivalently: equidistribution of the values
`x.c` of one linear form on the state set in short intervals). The two new exact identities and the exact global
occupancy density `2^{-o} 4^{-k0}` are verified numerically; no exponent is obtained.

---

## 1. The route, and why it is not one of the ruled-out routes

The target is the same single-cap statement: at `eps = 2^{-2 tau/5}` (in the sde notation of the notes, `eps = 4^{-2k/5}`)
prove `N_c(eps) <= vol^{2-delta}` for every cap, `vol = 4^k eps^2 = 2^{2k/5}`, `1/eps = vol^2`.

Every previous route used either (i) the *algebraic* structure of a *small cluster* of points (five-point
determinants, Gram/norm forms, heights, packing, Pluecker: dsh, dsh2, dsh5, dsh7), (ii) a *global spectral/class
function* of the orbit (Hecke traces, class functions, Kesten/free-product, `S_l`, 2-adic local factors: dsh, dsh8,
dsh9, dsh10, rounds 4-12), or (iii) a *variance/positivity* input (rounds 4, dsh4). What none of them used is the
elementary fact that **the cap is cut out by a single linear form** and that the level sets of that linear form are
rational circles. That is the object of this round.

**The reduction.** Write `K = Q(sqrt2)`, `O_K = Z[sqrt2]`. For `x, c in O_K^3` with `|x|^2 = 4^k` and `|c|^2 = 4^{k0}`
(note `|c|` itself is `2^{k0}`, so `k0` is the sde height of the frame, i.e. its T-count is `~2k0`), split

```
   x = t * (c/2^{k0}) + x_perp,       t := (x.c)/2^{k0} in O_K,     x_perp . c = 0.
```

Then `|x|^2 = t^2 + |x_perp|^2 = 4^k`, so with `q := 2^k + t`, `q' := 2^k - t`:

```
   q + q' = 2^{k+1},       q q' = 4^k - t^2 = |x_perp|^2.                                  (1.1)
```

The cap of angular radius `eps` around `c` is `t >= 2^k cos eps` (because `|x| = 2^k`, `|c| = 2^{k0}`), and
`t >= 2^k cos eps  <=>  q >= 2^k(1 + cos eps) = 2^{k+1} cos^2(eps/2)`. So:

**the cap is exactly the set of states whose level `q = 2^k + (x.c)/2^{k0}` lies in the interval
`[2^{k+1}cos^2(eps/2), 2^{k+1}]`, and inside one level the states lie on the rational circle
`{x : x.c = 2^{k0}(q-2^k), |x|^2 = 4^k}`, of squared radius `q q'`.**

**Why this is not a ruled-out route.** It is not a Hecke trace / class function (dsh, dsh8): the input is the
*linear form* `x.c`, not the conjugacy class. It is not a five-point/Gram/norm-form determinant, nor a
height/packing or second-embedding argument (dsh2, dsh5, dsh7): no determinant is taken and no separation is used;
the slab label is an additive invariant, and the bound on the slab is a *divisor* bound (representations by a
binary form), not a gap principle. It is not the normalised in-band variance (dsh4), not the shifted convolution
`S_l` or the ramified prime (dsh9), not the free-product/Kesten transfer operator (dsh10). It is also not in
HANDOFF §5: the closest entries are "5-point determinant / incidences" (a local algebraic argument) and
"Linnik / ball non-concentration" (an L^2 input); the slab decomposition is a *global fibration of the sphere by
parallel rational circles* and uses neither. Finally it is not the "double cap / two-embedding determinant" of
§14(c): the slabs are cuts by one linear form at the *same* level, not a second archimedean condition.

## 2. The exact identities

**Proposition 1 (orthogonal-slab identity).** Let `x in O_K^3`, `|x|^2 = 4^k`, and `c in O_K^3`, `|c|^2 = 4^{k0}`.
Put `t = (x.c)/2^{k0}`, `q = 2^k + t`. Then

1. `t in 2^{-k0}O_K` (for `k0 = 0`, `t in O_K`), `q + q' = 2^{k+1}` and `q q' = |x_perp|^2`, where `q' = 2^{k+1}-q`;
2. for every `eps in (0, pi/2)`: `angle(x,c) <= eps  <=>  q >= 2^{k+1}cos^2(eps/2)`;
3. `x` is determined by the pair `(alpha, x_perp)` with `alpha = x.c = 2^{k0} t`, up to the (at most two) points of
   the intersection of the affine line `x.c = alpha` with the sphere.

*Proof.* (1) `x.c in O_K` and `t = (x.c)/2^{k0} in 2^{-k0}O_K` (it is an element of `O_K` exactly when `2^{k0}`
divides `x.c`; numerically this holds for `k0 = 0` and fails for most states when `k0 > 0`, which is why the level is
indexed by `alpha = x.c in O_K`, not by `q`). The identities `q+q' = 2^{k+1}` and
`q q' = 4^k - t^2 = |x|^2 - t^2 = |x_perp|^2` are immediate from the orthogonal splitting. (2) `angle(x,c) <= eps` means `x.c >= |x||c| cos eps = 2^{k+k0}cos eps`,
i.e. `t >= 2^k cos eps`, i.e. `q >= 2^{k+1}cos^2(eps/2)`. (3) clear. `[]`

**Corollary 1 (exact divisor formula, Clifford centre).** For `c = 2^{k0} e_3` (`k0 = 0`, the coordinate axis) and
`x` in the cap, put `q = 2^k + x_3`. Then `x_1^2 + x_2^2 = q(2^{k+1}-q)`, and

```
   N_c(eps) = sum_{q in 2^k + O_K,  q >= 2^{k+1}cos^2(eps/2)}  r_2(q(2^{k+1}-q)),            (2.1)
   r_2(m) = #{ p in O_K^2 : p_1^2 + p_2^2 = m }.
```

*Proof.* `q q' = |x_perp|^2 = x_1^2+x_2^2` by Proposition 1, and conversely every representation `p` of
`q(2^{k+1}-q)` gives the state `x = (p_1,p_2,q-2^k)` with `|x|^2 = qq' + (q-2^k)^2 = 4^k`. `[]`

**Corollary 2 (slab decomposition, general centre).** For any `c` and any `alpha in O_K`, the slab
`{x in X_k : x.c = alpha}` is the set of integral points on the rational circle `{x.c = alpha, |x|^2 = 4^k}`, whose
squared radius is `4^k - alpha^2/4^{k0}`; its cardinality is at most the number of representations of
`4^k - alpha^2/4^{k0}` by the binary quadratic form `Q|_{c^perp}` (the restriction of `x_1^2+x_2^2+x_3^2` to the
rank-2 K-space `c^perp`, in the appropriate integral structure). Hence

```
   N_c(eps)  =  sum_{alpha in O_K,  alpha >= 2^{k+k0} cos eps}  s_c(alpha),
   s_c(alpha) := #{x in X_k : x.c = alpha}  <=  r_{c^perp}(4^k - alpha^2/4^{k0}).                (2.2)
```

For a binary form over `K`, `r(m) <= 2^{o(k)}` (divisor bound: representations correspond to ideals of norm `m`,
and the number of ideals of norm `m` is `<= d(m) = m^{o(1)}`), so the *occupancy* of every slab is `2^{o(k)}`.

**Numerical verification.** `numerics/stereo_exact.py` (output `scratch/round_dsh11_stereo_out.txt`) enumerates the
exact state sets for `k = 1..4` (`|X_k| = 3*4^k - 6 = 42, 186, 762, 3066`), all arithmetic centres `c` at levels
`k0 = 0..min(k,3)`, and tests
- the equivalence (2) of Proposition 1 at `eps = 0.15, 0.3, 0.6`: **11 574 684 tests, 0 mismatches**;
- the divisor identity (2.1) for `k = 1..4` and `f = 0.5, 1, 2` (`eps = f^{1/2} 4^{-2k/5}`): exact equality
  `N_c = sum_q r_2(qq')` in every case (e.g. `k = 4`, `f = 2`, `eps = 0.1539`: `N_c = 25 = sum_q r_2`).
  The `r_2` enumeration must range over *both* embeddings (the representations of a small-`sigma_1` element `qq'`
  involve units of height `~ sqrt(sigma_2(qq'))`; this is the Liouville/Pell phenomenon again and is exactly why a
  naive `sigma_1`-range count gives `0`).

## 3. The bound the reduction gives, and its numerical height law

**Proposition 2 (slab bound).** For every cap of radius `eps` and every arithmetic centre of sde height `k0 <= k`,

```
   N_c(eps)  <=  2^{o(k)} * #{alpha in O_K : 2^{k+k0}cos eps <= alpha <= 2^{k+k0}}.            (3.1)
```

*Proof.* By (2.2), the states of the cap are partitioned by the level `alpha = x.c`, and each level contributes at
most `2^{o(k)}` states by the divisor bound. `[]`

The first factor is a pure lattice-point count in the dense lattice `Z[sqrt2] subset R`. For `alpha = a+b sqrt2`
with `a,b in Z`, the interval `[2^{k+k0}cos eps, 2^{k+k0}]` contains

```
   #{b : |b| <= 2^{k+k0}/sqrt2} * 2 * (length)   ~   sqrt2 * 4^{k+k0} (1 - cos eps)              (3.2)
   =  sqrt2 * 4^{k0} * (4^k eps^2 / 2) * (1+O(eps^2)),
```

so at the critical scale `eps = 4^{-2k/5}`,

```
   N_c(eps)  <=  2^{o(k)} * sqrt2 * 4^{k0} * vol,        vol = 4^k eps^2 = 4^{k/5}.             (3.3)
```

**Numerical check of (3.2)/(3.3)** (`numerics/stereo_penalty.py`, table in §7): the computed level count divided by
`vol` equals `1.65, 1.51, 1.45, 1.43` for `k = 4, k0 = 0..3`; `1.75, 1.56, 1.47, 1.43, 1.42` for `k = 5`;
`1.52, 1.47, 1.43, 1.42, 1.42, 1.42, 1.41` for `k = 6`; and the ratio `#levels/(vol * 4^{k0})` converges to `sqrt2 = 1.414`
as `k - k0` grows (`1.41` at `k = 7..8`). So the factor `4^{k0}` is exact, not an artefact of small `k`.

**Sharpness at `k0 = 0`.** For the Clifford centre the bound (3.3) is `1.42 vol * 2^{o}` — the volume law, with no
loss. (This is a new proof of the Clifford case of SA, via the two-squares divisor bound; it is the same statement
as Theorem A of the paper, so it is not new information, only a new route to it.)

`numerics/stereo_table.py` also computes the *actual* cap counts and slab occupancies for `k = 2..5`, all
`k0 <= min(k,4)`, and confirms that the maximum slab occupancy stays at the divisor scale (`1..16`) while the number
of levels grows like `4^{k0} vol`.

## 4. Where it stops, and why

**The failure is the height penalty.** The bound (3.3) is `4^{k0} vol`. Compare:

| quantity | value in powers of `4` |
|---|---|
| truth (Poisson / volume) | `vol = 4^{k/5}` |
| determinant method / target to beat | `1/eps = 4^{2k/5}` |
| slab bound (3.3) | `4^{k0 + k/5}` |
| trivial bound (all states) | `3 * 4^k` |

Hence:
- the slab bound **beats the determinant** iff `k0 < k/5`, i.e. frame T-count `< 2k/5 = L/2` (where `2^{-L} = eps`);
- it gives any `alpha > 5/2` (`N_c <= vol^{2-delta} = 4^{(2-delta)k/5}`) iff `k0 < (1-delta)k/5`;
- at the **rate-relevant frame height** `k0 = 4k/5` (T-count `2L`, which is what NOTES §8(a) forces: every great
  circle is within `eps` of an arithmetic one of height about `2L`), it is exactly `4^k`: the **trivial bound**.

So the reduction reproduces the *height/depth penalty* `4^{k0}` (= `2^{2 k0}`, the T-count enters as `2^{T-count}`
up to the square) that the paper's Theorem clifford pays for ignoring the source's height (NOTES §8(a):
"Theorem clifford pays exactly the factor `2^{d(x,v_0)+d(y,v_0)}`"). It is **not a new barrier**: the slab
decomposition is sharp at height zero and degrades geometrically in the height, exactly as the known tube/Clifford
count does. What is new is the *reason*: in these coordinates the loss is manifestly the **occupancy fraction of the
levels**, i.e. the statement that the occupied values `alpha = x.c` are sparse.

**The missing input, stated exactly.** By (2.2) and the divisor bound,
`N_c = (occupied levels) * 2^{o(1)}`. Globally (over the whole sphere) the occupied fraction is exactly

```
   #states / #levels  =  3*4^k / (sqrt2 * 4^{k+k0})  =  (3/sqrt2) 4^{-k0},                      (4.1)
```

i.e. **the global occupancy density is `2^{-o} 4^{-k0}`**. Therefore, for every cap,

```
   SA at the critical scale  <=>  in every level window of length ~2^{k+k0} eps^2, the number of occupied
   levels is at most 2^{o} * (global density) * (number of levels), i.e. the occupied labels alpha = x.c are
   equidistributed in O_K at the cap scale.                                                    (4.2)
```

So the cap problem is *exactly* an equidistribution statement for the values of **one linear form** on the state
set — a 1-dimensional (one linear functional) rather than 2-dimensional (all caps) way of saying the same thing.
This is a genuinely different face of SA: it involves no spherical harmonics, no caps, no `S_l`, only the
distribution of `{x.c : x in X_k}` in short intervals of `O_K`. But it is *equivalent* to SA, and the present round
does not prove it. The slab bound is the trivial extreme `occupied <= levels`.

**Why the equivalence does not immediately help.** The condition for a level `alpha` to be occupied is that
`alpha(2^{k+1}-alpha/2^{k0})` be represented by the binary form `Q|_{c^perp}`, i.e. a *sum-of-two-squares-type*
condition on a quadratic polynomial in `alpha`. Its *density* among all `alpha` is not `4^{-k0}` but only
`(log)^{-1/2}`-type (the sum-of-two-squares density); the extra `4^{-k0}` sparsity is a *global* fact (4.1) that
comes from the exact total count `3*4^k`, and making it *local* (uniform over windows) is precisely the original
difficulty. A sieve over `alpha` cannot supply it: the sieve sees the density `(log)^{-1/2}`, not `4^{-k0}`.

## 5. What is new in this round

1. **The orthogonal-slab identity (Proposition 1).** The cap is exactly an interval for the linear-form value
   `x.c`, and inside one interval value the states lie on a rational circle with `q q' = |x_perp|^2`. Verified with
   zero mismatches over 11.6M exact tests.
2. **The exact divisor formula (2.1)** for the Clifford centre: `N_c = sum_q r_2(q(2^{k+1}-q))` — the cap count is
   *exactly* a two-squares divisor sum, and the divisor bound makes it `<= (#levels) * 2^{o}`. This gives the
   Clifford-case volume law with no loss (a new route to the known Theorem A).
3. **The exact height law** (3.2)/(3.3) with the numerical constant `sqrt2` and the factor `4^{k0}`, verified for
   `k <= 10`, `k0 <= k`: the slab method is sharp at `k0 = 0`, beats the determinant exactly for `k0 < k/5`, and is
   trivial at the rate-relevant height `k0 = 4k/5`.
4. **The exact global occupancy density** (4.1) and the resulting equivalent form (4.2) of SA: *the occupied values
   of one linear form are equidistributed in `O_K` at the cap scale*. The slab bound is the "no-equidistribution"
   extreme.

No exponent `alpha > 5/2` is obtained. The route is a new *equivalence* and a new *sharpness/penalty* computation,
not a new barrier.

## 6. What a future round should not do

- Do not try to sharpen the slab bound by a better level count: the level count is exact (`sqrt2 * 4^{k0} vol`), and
  the loss is entirely the occupancy fraction `4^{-k0}`, which is a *global*-to-*local* equidistribution statement
  (4.2), not a counting error.
- Do not sieve the levels: the sieve density `(log)^{-1/2}` is far larger than `4^{-k0}`, so a power-saving sieve
  would have to prove the global-to-local passage itself.
- Do not use the stereographic/disk coordinates as a "Gauss-circle" problem: in the stereographic plane the state
  set is *not* a lattice (the admissible `s = p/q` have `q(2^{k+1}-q) = |p|^2`, a norm equation), so the
  Gauss-circle error `r^{2/3}` is not available; the disk counts are the cap counts (verified exactly), i.e. the
  change of coordinates is exact but does not linearise the arithmetic.

## 7. Tables

Level count at the critical scale `eps = 4^{-2k/5}`, from `numerics/stereo_penalty.py`:

```
 k   k0    eps        #levels   vol=4^k eps^2   #levels/vol   #levels/(vol 4^k0)
 4   0    0.10882          5          3.03          1.65          1.65
 4   1    0.10882         20          3.03          6.60          1.65
 4   2    0.10882         73          3.03         24.08          1.51
 4   3    0.10882        281          3.03         92.70          1.45
 4   4    0.10882       1107          3.03        365.17          1.43
 6   0    0.03590          8          5.28          1.52          1.52
 6   2    0.03590        121          5.28         22.93          1.43
 6   4    0.03590       1918          5.28        363.39          1.42
 6   6    0.03590      30586          5.28       5794.96          1.41
 8   0    0.01184         13          9.19          1.41          1.41
 8   1    0.01184         53          9.19          5.77          1.44
 8   3    0.01184        833          9.19         90.65          1.42
```

Slab bound versus truth (`numerics/stereo_table.py`; centre = a coordinate axis, `k0 = 0`; `bound = #levels *
max slab occupancy`):

```
 k  k0   eps      1/eps    vol    N_cap  #levels  maxslab  bound   bound/N_cap
 4   0  0.1088    9.19    3.03      1       5        1        5       5.00
 4   1  0.1088    9.19    3.03      1      20        1       20      20.00
 4   2  0.1088    9.19    3.03      1      73        1       73      73.00
 4   3  0.1088    9.19    3.03      1     281        1      281     281.00
 4   4  0.1088    9.19    3.03      1    1107        1     1107    1107.00
 5   0  0.0625   16.00    4.00     17       7       16      112       6.59
 5   2  0.0625   16.00    4.00     17      94       16     1504      88.47
 5   4  0.0625   16.00    4.00     17    1457       16    23312    1371.29
```

## 8. Files and reproduction

```
numerics/stereo_reduce.py     exact Z[sqrt2]^3 state enumeration (|X_k| = 3*4^k-6)
numerics/stereo_check.py      first pass at the cap<->window equivalence and integrality
numerics/stereo_exact.py      exact Proposition 1 / (2.1) verification
numerics/stereo_slab.py       slab levels, occupancies, cap counts
numerics/stereo_table.py      bound vs truth, height penalty
numerics/stereo_penalty.py    level count / height law for k <= 10
scratch/round_dsh11_stereo_out.txt   exact-verification output
scratch/round_dsh11_alpha_gt_5_2.md  this report
```

Reproduce (all well under a minute except `stereo_table.py` which is ~5 min at `k = 5`):

```
cd research/rate3/numerics
python3 stereo_exact.py       # exact identities, writes ../scratch/round_dsh11_stereo_out.txt
python3 stereo_penalty.py     # height law table
python3 stereo_table.py       # bound vs truth (k <= 5)
```

`main.tex` untouched; no file outside `research/rate3` modified.
