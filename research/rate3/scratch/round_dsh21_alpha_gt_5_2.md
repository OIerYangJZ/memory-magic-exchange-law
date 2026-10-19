VERDICT: NO

**Summary (route, key idea, where it stops).** Route: the **maximal-inequality / chaining (concentration) route**. Treat the cap
count `N(c)`, `c in S^2`, as a stochastic process and bound its maximum over the sphere by a chaining
(Borell--TIS / Dudley / majorising-measure) argument, instead of bounding a single cap by a determinant. Key idea: the
`L^2` increment law `Var(N(c)-N(c')) ~ vol*delta/eps` for centres at angular distance `delta <= eps` is *provable* from
the (unconditional) whole-sphere pair correlation, since `eps` is far above the mean spacing `N^{-1/2}`.
**Where it stops:** chaining needs an *exponential tail* of the lune increments at the coarsest scale `delta ~ eps`.
The only other provable uniform input is the determinant bound `|Delta_delta| <= 2/eps = 2 vol^2`, which already
dominates the `L^2` scale at every `delta >= eps^2`; consequently the deterministic chaining bound is `O(L vol^2)`
and the Chebyshev--union bound is `vol^{7/2}`, so no chaining argument using only these inputs can even reach the
determinant bound `vol^2`, let alone `vol^{2-delta}`. The lune formulation is in fact
*equivalent* to SA (not weaker), because a uniform bound on all cap differences at distance `<= eps` plus one reference
cap gives the cap bound. The route is a new *equivalent form* and a *method barrier* for the whole
concentration/chaining family, not a new arithmetic barrier; it reduces to the known spike obstruction. Numerics
(k = 8,9,10): the increment `L^2` law holds with a constant over two decades of `delta`; the excess kurtosis at
`delta ~ eps` is `0.9-1.4` (mildly heavier than Gaussian); the measured `max/vol` is `4.35, 4.29, 3.75`,
non-increasing, with no sign of a power spike. No `alpha > 5/2` is obtained.

---

## 0. The route, and why it is not one of the ruled-out routes

**The route.** Every previous round uses either a single-cap value bound (determinant, norm form, height packing,
Hecke traces, Kesten, Pluecker, Cayley--Menger, 2-adic, Petersson, ...) or *moments/positivity over caps*
(§13(a), §14(a), §15(d), dsh4, dsh19). This round bounds the
*maximum over the sphere* of the whole field `c |-> N(c)` by an *entropy/chaining* argument, using only the *increments*
`N(c)-N(c')`. The ingredients are:

1. the *whole-sphere pair correlation* (proved: Ramanujan/Deligne, a sum of squares, Poissonian with a power saving at
   every scale above the mean spacing `N^{-1/2}`; NOTES §12(b), HANDOFF §2). At the critical scale
   `eps = 2^{-2 tau/5}` we have `eps = N^{-2/5} >> N^{-1/2}`, so the proved range covers it;
2. the *determinant bound* `N(c) <= 1/eps` for every cap (App. `app:elem`), which gives the only provable uniform
   lune bound, `|Delta_delta| <= 2/eps`;
3. a *chaining* (Dudley/Borell--TIS type) assembly over dyadic scales `delta_j = eps^2 2^j`.

**Why it is not a ruled-out route.** It is not a moment bound on `N_c` (dsh19, §13(a), §14(a)): it never forms
`sum_c N_c^k`. It is not a variance/localisation argument (dsh4, §12(b)): it does not try to localise the global
variance to one band; it uses the *increments* of the field as a metric and bounds the diameter of the field's range.
It is not a positivity or amplification argument (HANDOFF §5, §16(a)). The new object is the **increment field**
`Delta_delta(c) = N(c)-N(c+delta)`, i.e. the *lune count*, and the new question is its *tail*, not its mean square.
No round has used entropy, chaining, or a maximal inequality.

**Dictionary.** `L = log_2(1/eps)`, critical `tau = (5/2)L`, `N = 2^tau` states, `vol = N eps^2 = 2^{L/2}`,
`cells = eps^{-1} = vol^2`. SA at the critical scale is `max_c N(c) <= vol^{1+o(1)}`; the determinant bound is `vol^2`.

## 1. What is provable: the L^2 increment law

Write `C(c)` for the cap of angular radius `eps` about `c`, and, for `c,c'` at distance `delta`,
`Delta_delta = N(c)-N(c')`. Let `E` be the average over Haar-random rotations of the pair `(c,c')`.

**Lemma 1 (L^2 increment law; follows from the proved pair correlation).** For `delta in (0, 2 eps]`, averaging over
Haar-random rotations of the pair `(c,c')` at fixed distance `delta`,
```
   E |Delta_delta|^2  =  (c_1 + o(1)) vol delta/eps ,      delta <= eps ,                       (1.1)
```
with an absolute constant `c_1 > 0` (the numerical value in the numerator convention is `c_1 ~ 9-10`, §3).
*Why.* `Var(Delta) = 2 Var(N) - 2 Cov(N(c),N(c'))`. The diagonal `x=y` term of the covariance contributes
`vol*(1 - |C cap C'|/|C|) = vol*(c_0 delta/eps + O(delta^2/eps^2))`, because the two caps overlap in all but a lune of
area `(2/pi) eps delta`; the off-diagonal terms are governed by the pair correlation at distances `<= 2 eps`, which is
Poisson with a power saving because `2 eps = N^{-2/5} >> N^{-1/2}` (NOTES §12(b)); and `Var(N) = vol(1+o)`. The
`o(1)` is uniform in `delta/eps in [0,1]`. What is *not* claimed (and is false without an extra input) is any
bound on `max_c |Delta_delta(c)|`: (1.1) is an average over the centre only.

**Lemma 2 (the only uniform bound available; rigorous).** `|Delta_delta(c)| <= 2/eps = 2 vol^2` for every `delta`
and every `c`, by applying the determinant bound `N(c) <= 1/eps` to each of the two caps. No uniform bound below
`2 vol^2` is known at any scale, and in particular the `L^2` law of Lemma 1 is an average over the centre only.

These two are the complete provable input. Note what is *not* proved: any bound on `max_c |Delta_delta(c)|` that is
smaller than `2 vol^2`, i.e. any statement uniform in the centre. In particular the fine-scale lune is *not* known to
carry `O(1)` points: a lune of width `delta` is contained in a single determinant box only in the first layer of
App. `app:elem`, where the conclusion is coplanarity, not a point count; the point count comes from the second layer
and is global (`<= 1/eps`), not per box.

## 2. The chaining barrier: why these inputs cannot beat vol^2

Fix a maximal `eta`-separated net on `S^2` and chain a centre `c` to a reference `c_0` through it. Then
```
   N(c)  <=  N(c_0) + sum_{j=0}^{J} sup_{|c-c'| = delta_j} |Delta_{delta_j}(c)| ,
   delta_j = eps^2 2^j ,   delta_J ~ eps .                                                      (2.1)
```

**Proposition 4 (chaining with these inputs is weaker than the determinant bound).** Since `|Delta_delta| <= 2/eps`
for every scale and every centre, (2.1) gives the deterministic bound `N(c) <= 1/eps + (J+1) 2/eps = O(L/eps)`, i.e.
`O(L vol^2)`, for any net with `J = O(log(1/eps))` scales. This is *worse* than the direct determinant bound `vol^2`
by the factor `L`, and it is the best the inputs allow: at every scale `delta in [eps^2, eps]` the `L^2` scale
`(vol delta/eps)^{1/2}` is `<= (vol)^{1/2} << 2/eps = 2vol^2`, so Chebyshev cannot turn Lemma 1 into a bound below
the deterministic one. The Chebyshev--union version over the nets is even worse:

**Proposition 5 (the L^2 + union-bound version).** At scale `delta_j` the net has `asymp delta_j^{-2}` points;
Chebyshev with (1.1) and a union bound give
```
   sup_{net_j} |Delta_{delta_j}|  <=  (vol delta_j / (eps * delta_j^2))^{1/2}
                                    =  (vol/(eps delta_j))^{1/2} ,
```
and summing over `delta_j = eps^2 2^j` up to `eps` gives `(vol/eps)^{1/2} eps^{-1} sum_j 2^{-j/2} = vol^{1/2} eps^{-3/2}
= vol^{7/2}` at `eps = vol^{-2}`, i.e. five powers worse than the determinant bound.

**Consequence (the exact missing input).** A chaining proof of SA must supply, at the single coarsest scale
`delta ~ eps`, a tail bound of the form
```
   (T)   P( |N(c) - N(c')| >= vol^{1-eta} )  <=  exp( - vol^{eta'} )     uniformly in c,c' with |c-c'| <= eps ,
```
for some `eta, eta' > 0`. The whole content is at `delta ~ eps`: the fine scales carry no extra information, since
the determinant input is the *global* bound `2/eps` at every scale. And (T) is *not weaker* than SA:

**Lemma 6 ((T) restricted to one side is equivalent to SA).** If `|N(c)-N(c')| <= vol^{1-eta}` for all `c,c'` at
distance `<= eps`, then choosing `c'` with `N(c') <= vol` (such a `c'` exists because the mean is `vol`) gives
`N(c) <= vol + vol^{1-eta}` for every `c`. Conversely SA gives (T) trivially. Hence the lune formulation is an
*equivalent* form of SA, not a weaker target.

**Where the route stops.** At (T), i.e. at the tail of the lune counts at scale `eps`. This is *the same* obstruction
as the black-box spike of NOTES §16(c): the spike configuration (Poisson background plus `vol^2` states in one cap)
satisfies Lemmas 1--2 and violates (T) at `delta ~ eps` (its lune increments are `~vol^2`). Propositions 4--5 show in
addition that the whole chaining family is *strictly weaker* than the determinant method unless a genuinely
exponential tail is available. So the round's failure is a **method barrier** for concentration/chaining, not a new
arithmetic barrier: it reduces to the known spike obstruction and to the known centred-moment / 4-point-correlation
target (§14(a)).

**One positive residue.** The round isolates a *minimal* tail statement: a large-deviation bound for the *difference* of
two nearby cap counts, at the single scale `delta ~ eps`, uniformly in the centre. Every previous sufficient condition
(5-point correlation ⇒ 13/5, centred fourth moment ⇒ 3, in-band pair count) is a statement about *cap counts*; (T) is a
statement about *lune counts* and is the natural input for any maximal inequality. It is still unproved and equivalent
to SA, but it is a cleaner target for analytic attacks: the lune is a *difference* of two caps, so its count is a
*signed* sum of two Weyl sums, and its second moment is provable (1.1).

## 3. Numerics (`numerics/round21_chaining.py`, output `scratch/round_dsh21_chaining_out.txt`)

Exact enumeration of the level-`k` numerator set (`k = 8, 9, 10`; `M = 1.05e6, 4.19e6, 1.68e7`, runs 1.6 s, 6.4 s,
31.6 s), critical scale `eps = R'^{-8/5}`, `R' = 2^{k/2}`, volume `vol = M(1-cos eps)/2`; cap counts by a KD-tree.

**(A) Cap counts.** Mean equals `vol` to 0.3% at every `k` (uniform on average). Over `40000` random caps:

| `k` | `vol` | `var/vol` | `max` | `max/vol` | `vol^2/max` |
|---|---|---|---|---|---|
| 8 | 36.76 | 20.1 | 160 | 4.35 | 8.4 |
| 9 | 48.50 | 23.8 | 208 | 4.29 | 11.3 |
| 10 | 64.00 | 28.9 | 240 | 3.75 | 17.1 |

The `max/vol` ratio is *non-increasing* in `k` (4.35, 4.29, 3.75) while `vol^2/max` grows; there is no numerical
sign of a power spike, and the measured maxima are a factor `8-17` below the determinant bound. (`var/vol > 1` is the
known numerator-lift overdispersion: each Bloch state carries `16/3` numerator lifts; the ratios `max/vol` are
convention-independent up to that lift multiplicity.) The maximum over `20000` *state-centred* caps is the same
(160, 200, 248), confirming that random caps already find the extremal configurations.

**(B) Increment law.** `4000` base centres, each moved along a random tangent direction by `delta`. The measured
`rms(Delta_delta)/sqrt(vol delta/eps)` is constant over two decades:

| `k` | `delta = eps` | `eps/2` | `eps/4` | `eps/16` | `eps^2` |
|---|---|---|---|---|---|
| 8 | 3.10 | 3.16 | 3.16 | 3.15 | 3.22 |
| 9 | 3.16 | 3.21 | 3.28 | 3.26 | 3.35 |
| 10 | 3.02 | 3.19 | 3.19 | 3.17 | 3.07 |

This confirms (1.1) with an absolute constant (`c_1 ~ 9-10` in the numerator convention). The excess kurtosis at
`delta ~ eps` is `0.9-1.4` (mildly heavier than Gaussian, consistent with the lift multiplicity), and at
`delta << eps` the distribution becomes discrete (`P(Delta = 0) = 0.62-0.97`, `|Delta| <= 16`), exactly because the
mean lune count `vol delta/eps` is `<< 1` there (Lemma 1); this discreteness does *not* give a uniform `O(1)` bound,
since the observed `|Delta|` reaches `16` while the mean is `<1`. No Gaussian/sub-Gaussian structure appears at the coarse scale; the tail is at
most mildly heavier than Gaussian, but the *uniform* bound (T) is what the chaining needs, and it is not accessible
numerically (the maximum over the whole continuum of caps is not sampled).

The numerics are at `k <= 10` (`vol = 37-64`), far from the asymptotic regime (`vol = 2^{L/2}` and the argument is
asymptotic in `L`); they are a finite-size check of the `L^2` law and of the absence of a visible spike, not a proof.

## 4. What would be needed, and whether this is a new barrier

The chaining route needs (T): a uniform exponential tail for the lune counts at `delta ~ eps`. Equivalently (Lemma 6),
SA itself. The route is therefore *not* a way around SA; it is a new *equivalent form* plus a proof that the two
provable inputs (the `L^2` law and the determinant bound `2/eps`) are *insufficient by construction*: the deterministic
chaining bound is `O(L vol^2)` and the Chebyshev--union bound is `vol^{7/2}`, both above the determinant bound.

**Is this a new barrier?** No arithmetic barrier: the obstruction is the black-box spike of NOTES §16(c), which
satisfies (1.1) and Lemma 2 and violates (T) at `delta ~ eps`. What is new is (i) the *increment/lune* formulation of
the missing input as a single-scale *uniform large-deviation* statement (a natural target for analytic number theory:
it is a statement about *differences* of two Weyl sums, with a provable second moment), (ii) the *method barrier*
showing that no maximal inequality using only the provable `L^2` input can improve on the determinant method, and
(iii) the numerical confirmation of the `L^2` increment law and of the absence of a growing `max/vol` ratio up to
`k = 10`.

The missing input remains: a single-norm, single-cap, sub-`sqrt(N)` arithmetic statement (NOTES §16(c)/(g)). For the
lune version it reads: *for every pair of `eps`-separated caps, the difference of their counts is `vol^{1-eta}` for some
`eta > 0`, uniformly in the centre.*

## 5. Files and reproduction

```
numerics/round21_chaining.py        (A) cap counts, (B) increment law and tail statistics, (C) state-centred caps
scratch/round_dsh21_chaining_out.txt captured output (k = 8,9,10; total < 45 s)
```

`main.tex` untouched; nothing outside `research/rate3` modified.
