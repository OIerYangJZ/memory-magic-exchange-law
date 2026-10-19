VERDICT: NO

**Summary (route, key idea, where it stops).** Route: the **2-adic (p-adic) determinant method at the ramified prime
`(sqrt2)`**. The paper's five-point determinant uses only the two Archimedean embeddings of `K = Q(sqrt2)`; the
finite place above `2` has never been used. Key idea: if five numerators in one determinant box are congruent
modulo `2^s`, then their five-point determinant is divisible by `2^{4s}`, so its norm is at least `2^{8s-8}` instead of
`2^{-8}`; this raises the Liouville threshold by `2^{8s}` and *enlarges* the admissible box by `2^{8s/5}` in linear size.
**Where it stops:** at the first layer. The p-adic gain is `2^{8s-8}` in the *norm* of the determinant, i.e.
`2^{(8s-8)/5}` in linear box size (Lemma 1). But the hypothesis that triggers it --- five numerators of one
determinant box congruent modulo `2^s` --- is *empty at the critical box size*: the critical caps are 2-adically
spread, with max class occupancy `8` at `s = 2` and `1` at `s >= 4` (while the global class counts are
`54, 3510, 224694` for `s = 1,2,3` at `k >= 9`, exponent `5.75-5.78`, i.e. `6` up to the anisotropic classes). To force five
congruent points one must enlarge the box by `2^{6s/5}` or more, while the p-adic gain in linear size is only
`2^{8s/5}`; the two are comparable, and the decisive issue is *where* the collision occurs: the determinant box is
`5`-dimensional (the paper's `lambda^3 rho^2` scaling, with the second embedding/fibre directions free), but the
quantity to be bounded is the *state* count, a `2`-dimensional cap count. A collision produced in the free
second-embedding directions does not reduce the number of states. The asymptotic bookkeeping of this dichotomy is the
precise open step of the round; it is not closed. No `alpha > 5/2` is obtained. The failure is a new *local* form of
the one-point-per-cell obstruction, not a new global barrier.

---

## 0. The route, and why it is not a ruled-out one

**The route.** The paper's determinant method (Theorem `thm:elem`, Appendix `app:elem`) uses the two real embeddings
`sigma_1, sigma_2` of `K = Q(sqrt2)`. For five numerators `w_0,...,w_4` in a box it forms

```
   D = det(w_1 - w_0, ..., w_4 - w_0)  in  (1/16) Z[sqrt2] ,
   |D|_{sigma_1} <= C lambda^3 rho^2 R'^4 ,     |D|_{sigma_2} <= C R'^4 ,
```

and concludes `D = 0` whenever `lambda^3 rho^2 R'^8 < 2^{-8} C^{-2}`: a nonzero element of `(1/16)Z[sqrt2]` has norm
at least `2^{-8}`. The *only* arithmetic input is this Archimedean norm lower bound.

This round adds the **finite place `2`**. `2` is ramified in `K`: `(2) = (sqrt2)^2`, and the maximal order of the
quaternion algebra is a rank-`8` lattice over `Z`; the numerator lattice `O` reduces modulo `2^s`. If five numerators
are congruent modulo `2^s`, then each of the four differences is divisible by `2^s` in `O`, so

```
   D  in  2^{4s} (1/16) Z[sqrt2] ,      N_{K/Q}(D)  in  2^{8s-8} Z ,
```

and a nonzero `D` has `|N(D)| >= 2^{8s-8}`. This is the **p-adic determinant** (Heath-Brown's method) at the ramified
prime. The hope: the extra `2^{8s-8}` compensates the 2-adic class multiplicity and lets the first-layer box grow by a
power, lowering the determinant exponent (the hope was a value below `8/5`).

**Why it is not one of the ruled-out routes.** It is not dsh2/dsh5/dsh7/dsh12/dsh13: those use the *second
Archimedean* embedding, Gram/Pluecker/height/packing invariants, or the Cayley-Menger hierarchy; none uses a
*finite* place. It is not dsh9: dsh9 studied the 2-adic valuation of the *shifted convolution* `S_l` and the local
Hecke factor of `a_l`, not the 2-adic valuation of the *five-point determinant*. It is not dsh9's "neutrality of the
local factor" either: the object here is the determinant's norm, and the question is whether the *class multiplicity*
of the numerator lattice (not the Hecke character) offsets the gain. It is not dsh16 (additive/sum-set) or dsh17
(Petersson/Kuznetsov), and it uses no positivity or moment input. The new ingredient is exactly the ramified place
`(sqrt2)` in the determinant.

**Dictionary.** As in the problem statement and dsh19: `L = log_2(1/eps)`, critical `tau = (5/2)L`, `N = 2^tau`,
`vol = N eps^2 = 2^{L/2}`, `eps^{-1} = vol^2`, determinant bound `vol^2`. In the paper's `a_0` notation `eps = R'^{-a_0}`
with `a_0 = 8/5` at `alpha = 5/2`; `alpha = 4/a_0`. The five-point box has dimensions `lambda R'` along the core,
`rho R'` transverse, and at the critical scale `lambda = rho = R'^{-8/5}`.

## 1. The p-adic determinant lemma (rigorous)

**Lemma 1 (2-adic divisibility).** Let `w_0,...,w_4 in O`, and suppose `w_i - w_0 in 2^s O` for `i = 1,...,4`.
Then the five-point determinant `D = det(w_i - w_0)` of Appendix `app:elem` lies in `2^{4s} (1/16) Z[sqrt2]`, and if
`D != 0` then

```
   |N_{K/Q}(D)| = |sigma_1(D) sigma_2(D)|  >=  2^{8s-8} .                                  (1.1)
```

*Proof.* The paper's integrality `D in (1/16)Z[sqrt2]` is Lemma E1 of Appendix `app:elem`. If `w_i - w_0 = 2^s v_i`
with `v_i in O`, then `D = 2^{4s} det(v_1,...,v_4)`, and `det(v_i) in (1/16)Z[sqrt2]` by the same lemma; hence
`D in 2^{4s}(1/16)Z[sqrt2]`. Write `D = 2^{4s} xi` with `xi in (1/16)Z[sqrt2]`. Then
`N(D) = N(2)^{4s} N(xi) = 4^{4s} N(xi) = 2^{8s} N(xi)`, and `N(xi) in (1/16)^2 Z = 2^{-8}Z` is a nonzero rational
integer multiple of `2^{-8}`. QED.

**Corollary 1 (enlarged first layer).** With the Archimedean bounds of Lemma E1,

```
   |N(D)| <= C^2 lambda^3 rho^2 R'^8 .
```

Hence five points that are congruent modulo `2^s` lie on a hyperplane whenever

```
   lambda^3 rho^2 R'^8  <  C^{-2} 2^{8s-8} .                                               (1.2)
```

At the critical scale `lambda = rho = R'^{-8/5}`, the left side is `1`; the p-adic condition (1.2) is therefore
satisfied with a gain `2^{8s-8}` in the *norm*, i.e. a linear gain

```
   L_s := 2^{(8s-8)/5}                                                                     (1.3)
```

in each box direction. For `s = 1` the gain is `1` (nothing); for `s = 2` it is `2^{8/5} = 3.03`; for `s = 4` it is
`2^{24/5} = 27.9`.

This is the whole positive content of the p-adic method: it is a rigorous enlargement of the first-layer box,
conditional on finding five numerators in one residue class modulo `2^s`.

## 2. The class count and the first-layer obstruction

**Lemma 2 (local density, standard).** The numerator lattice `O` is a rank-`8` `Z`-lattice. The norm equation
`nrd(w) = n_t` is one equation in `O_K`, i.e. two `Z`-equations. Hence the number of residue classes modulo `2^s`
satisfying the norm congruence is

```
   K_s  =  2^{6s + O(1)} .                                                                 (2.1)
```

For the concrete spinor model `(u,t) in Z[zeta_8]^2`, `|u|^2 + |t|^2 = 2^k`, used in the code, the exact counts for
`s = 1,2,3` are `54, 3510, 224694` for `k >= 9` (at `k = 8` the `s = 3` count is `218550`), with ratios `65.0, 64.01`; the exponent is `log_2 K_s / s = 5.75, 5.89, 5.93`,
consistent with (2.1). The deficit from `2^{6s}` is the anisotropy at the ramified prime (at `s = 1`, `54` of the `64`
residues are represented).

**The first-layer obstruction.** The p-adic first layer needs **five** numerators in one residue class *inside one
Archimedean box*. At the critical box size the determinant method already reduces a box to `O(1)` effective points
(one per cell after the second layer), and the measured *caps* (which are unions of such boxes) show max class
occupancy `8` at `s = 2` and `1` at `s >= 4`; the points of one class are spread over the cap, not concentrated in
one box (the code measures cap-level, not box-level, occupancies; a box-level count is the natural next check).
Hence the hypothesis is empty at the scale where the determinant method is applied, for every `s >= 2`. At `s = 1` the gain is `2^{8-8} = 1` by Lemma 1, so even where five congruent
points do occur (max occupancy `16-32` in a cap) the p-adic threshold is unchanged and there is no gain.

**What an enlargement would need, and the precise open step.** To force five congruent points, enlarge the box by a
factor `L`. Lemma 1 allows `L <= 2^{(8s-8)/5}`. The number of points in the box grows like `L^d`, where `d` is the
effective dimension of the box. The global class count is `2^{6s+O(1)}`, so a collision needs `L^d >= 2^{6s}`, i.e.
`L >= 2^{6s/d}`; the gain `2^{8s/5}` pays for this only when `d <= 5` (at `d = 5`, `6/5 = 1.2 < 8/5`). The paper's
determinant box has the `5`-dimensional `lambda^3 rho^2` scaling, so at the level of **numerators** the p-adic first
layer can indeed be triggered. But the quantity to be bounded is the **state** count: the cap is 2-dimensional, and
the extra three dimensions of the numerator box are the *second embedding and the Hopf fibre*, both of which the cap
does not constrain. A five-point collision produced by moving in those free directions does not reduce the number of
states; it only tells us that five *numerators* (possibly of the same state, or of different states with unrelated
second embeddings) lie on a hyperplane. The state count is governed by the 2-dimensional cap, where `d = 2` and the
required enlargement `2^{3s}` exceeds the gain `2^{8s/5}`.

This is the precise stopping point: the p-adic gain lives in the *5-dimensional numerator box*, while the cap count
lives in the *2-dimensional base*. The round does not close the bookkeeping of the free second-embedding/fibre
directions; to use the p-adic gain one would need a statement that the five congruent numerators project to five
*distinct states in the cap* and that the hyperplane they span is *transverse* to the fibre. No such statement is
available, and the numerics show that at the critical box the cap's classes are spread (occupancy `1` at `s >= 4`),
which is the opposite of what the p-adic method needs.

**Where the route stops.** The p-adic determinant lemma is a *genuine* enlargement of the first layer at the level
of numerators, but the enlargement is not transferred to the state count: the free second-embedding/fibre dimensions
absorb it. This is not a *new* barrier: it is the same one-point-per-cell obstruction, seen at the finite place, and
it is the local-prime analogue of the "second-embedding blindness" of dsh2/dsh5/dsh12/dsh13. The missing input is
still a single-cap, single-norm, sub-`sqrt(N)` arithmetic statement (NOTES §16(c)/(g)).

## 3. Numerics (`numerics/round20_padic.py`, output `scratch/round_dsh20_padic_out.txt`)

Exact enumeration of all states `(u,t) in Z[zeta_8]^2`, `|u|^2 + |t|^2 = 2^k`, both embeddings (`k = 8,9,10`,
`M = 1.05e6, 4.19e6, 1.68e7` states; runs 1.2 s, 7.9 s, 21.2 s). Critical scale `eps = R'^{-8/5}`, `R' = 2^{k/2}`;
caps: 30 random centres, cap count `50-80` at `k = 8,9,10`.

**(A) Global number of 2-adic residue classes of the spinor `(u,t)`.**

| `k` | `s=1` | `s=2` | `s=3` | `s=4` | `s=5` | `s>=6` |
|---|---|---|---|---|---|---|
| 8 | 54 | 3510 | 218550 | 1001253 | 1048644 | 1048648 = M |
| 9 | 54 | 3510 | 224694 | 3511334 | 4178002 | 4194376 = M |
| 10 | 54 | 3510 | 224694 | 9448118 | 16583461 | 16777288 = M |

The counts `54, 3510, 224694` are independent of `k` for `k >= 9` (they are the local density `2^{6s+O(1)}` up to the
anisotropic deficit); the saturation at `s >= 4` is the finite-sample effect `K_s > M`. The global distribution is
*very* non-uniform: at `s = 1` the largest class contains `M/16` states (`65608` at `k=8`, `1048648` at `k=10`), i.e.
the Clifford/unit class; this is the ramified-prime structure. But this concentration is global, not in a cap.

**(B) Classes and occupancies inside critical caps (mean over 28-30 caps).**

| `k` | `s` | classes (mean / max) | max class occupancy (mean / max) | mean occupancy |
|---|---|---|---|---|
| 8 | 1 | 17.3 / 32 | 8.71 / 16 | 2.97 |
| 8 | 2 | 49.8 / 104 | 1.57 / 8 | 1.03 |
| 8 | 4 | 51.4 / 104 | 1.00 / 1 | 1.00 |
| 9 | 1 | 20.4 / 37 | 9.67 / 32 | 3.18 |
| 9 | 2 | 62.1 / 144 | 1.80 / 8 | 1.05 |
| 9 | 4 | 65.1 / 160 | 1.00 / 1 | 1.00 |
| 10 | 1 | 24.4 / 38 | 9.13 / 16 | 3.27 |
| 10 | 2 | 75.9 / 148 | 2.17 / 8 | 1.05 |
| 10 | 4 | 80.0 / 152 | 1.00 / 1 | 1.00 |

Findings.

1. **The cap is 2-adically spread, not concentrated.** At `s = 2` the max class occupancy is `8` (mean `1.6-2.2`);
   at `s >= 4` it is `1`. A box of the critical determinant method contains `O(1)` cap points, so it contains at
   most one point of any class for `s >= 2`; the hypothesis of Lemma 1 (five congruent points) is empty at the
   critical box size.
2. **The p-adic gain at `s = 1` is zero.** Lemma 1 gives `2^{8-8} = 1`; even though five `s = 1`-congruent points do
   occur in a cap (max occupancy `16-32`), the enlarged determinant threshold is unchanged, so there is no
   improvement. At `s = 2` the gain is `3.03` in linear size, but the five congruent points are not in one box.
3. **The global class count has exponent `~6`.** The exact sequence `54, 3510, 224694` obeys the numerical
   recurrence `K_s = 64 K_{s-1} + K_{s-2}` for `s <= 3` (so the exponent is `6 + O(64^{-s})`); the anisotropic
   deficit at `s = 1` is `10` classes. This is the `2^{6s+O(1)}` of (2.1).
4. **No sign of a cap-localized concentration that could rescue the method.** The measured cap class count grows
   essentially like the number of points (max occupancy `8` at `s = 2`, `1` at `s >= 4`); the only strong
   concentration is global (one class holds `M/16` states) and does not localize in any cap. A p-adic determinant
   method would need a cap-localized concentration, which is exactly what the data exclude at the finite scales.

The numerics are at `k <= 10`, far from the asymptotic regime (`vol = 2^{2k/5}` is `36-64`, while `K_s` at `s = 2` is
`3510`); they are a finite-size check of the class counts and of the spread, not a proof of an asymptotic statement.
The numerator/state dichotomy of §2 is the actual no-go.

## 4. What would be needed, and whether this is a new barrier

The p-adic determinant method would transfer to the state count if one had the following statement.

```
   (P)  In a critical determinant box there are five numerators congruent mod 2^s,
        their five states are distinct, and the hyperplane they span is transverse
        to the Hopf fibre (so that the five states are not all lifts of one state).
```

Under (P), Lemma 1 would put the five states on a hyperplane section, and the paper's second layer (Lemmas E2-E5)
would count them; the p-adic gain `2^{(8s-8)/5}` in linear size would then enlarge the first-layer box by a power.

**(P) is not available, and the measurements point the other way.** At the critical box size the cap contains `O(1)`
points and its 2-adic classes are spread (max occupancy `8` at `s = 2`, `1` at `s >= 4`), so five congruent numerators
of five distinct states do not occur in a critical box. The global collisions (one class = `M/16` of all states) are
not localized in any cap; they are a global Clifford/unit phenomenon. And the five congruent numerators that *can* be
produced by enlarging the box may be lifts of one state or may collide only in the free second-embedding direction, in
which case the determinant vanishes along the fibre and the state count is unchanged. This is exactly the Hopf-fibre
freedom of dsh12/dsh16 in a new guise.

**Is this a new barrier?** No. It is the one-point-per-cell obstruction of the paper, now at the finite place: the
2-adic determinant sees the numerator lattice, but the cap is an Archimedean object and the 2-adic classes are spread
over it. This is the local-prime analogue of the "second-embedding blindness" of dsh2/dsh5/dsh12/dsh13: the
Archimedean second embedding and the non-Archimedean places are both *blind* to the Archimedean cap when the
invariant is allowed to move in the free fibre/second-embedding directions. The new content is the exact p-adic
determinant lemma, the exact local class counts `54, 3510, 224694` (with the anisotropic deficit `10` at `s = 1`), and
the clean distinction between the global 2-adic structure (one class = `M/16`) and the local cap structure
(occupancy `1` at `s >= 4`).

**Positive residue.** (i) A rigorous p-adic determinant lemma (Lemma 1) and the enlarged first-layer condition
(1.2), which may be useful for lattices or orbits that *are* 2-adically concentrated in a cap. (ii) The exact local
class counts and the numerical recurrence `K_s = 64K_{s-1} + K_{s-2}` for `s <= 3`; the anisotropic deficit `10`
at `s = 1` is the ramified-prime shadow. (iii) The observation that the global 2-adic class distribution is extremely
non-uniform (one class = `M/16`) while the cap distribution is uniform/injective; this explains why both dsh9's
local-factor neutrality and the p-adic determinant fail, and it isolates the exact missing input: a 2-adic
concentration statement *localized in a cap*, which is false numerically.

## 5. Files and reproduction

```
numerics/round20_padic.py        (A) global 2-adic class counts, (B) cap classes/occupancies
scratch/round_dsh20_padic_out.txt captured output (k = 8,9,10; all runs < 25 s each)
```

`main.tex` untouched; nothing outside `research/rate3` modified.
