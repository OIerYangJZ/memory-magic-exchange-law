VERDICT: NO

**Summary (route, key idea, where it stops).** This round exhausts the *k-point Cayley--Menger hierarchy* in the numerator
space: instead of the paper's single 5-point hyperplane determinant, use the k-point volume determinants for
k = 3, 4, 5 (the only k for which the (k-1)-volume in `R^4` does not vanish identically), alone and in combination,
at every box shape. The key new ingredient is the **k = 3 member**: the *squared area* of a triple of numerators is
`A in (1/16) O_K` and is **never zero** (three distinct points of a sphere are never collinear), so `|N(A)| >= 1/256`
and hence *any box of core extent h and transverse extent w containing three points must satisfy
`w(h+w) >= 1/(128 R''^2)`* -- a box-shape obstruction of a type not previously recorded. **Where it stops:** the
hierarchy is finite and has a unique optimum, and at the critical scale that optimum is *exactly marginal*. The three
exponents are `4 - a0` (k=3), `6 - 2a0` (k=4) and `(8 - 2a0)/3` (k=5, Lemma E1); the third is smallest for every
`a0 < 5/2` (which covers the whole rate range `a0 = 4/alpha in (4/3, 8/5]`), and at `a0 = 8/5` it equals the
target `a0` with zero slack. The k=3 constraint is consistent with the
`vol^2`-spike model with room `R'^{4/5}` (so the black-box insufficiency model absorbs it), and it becomes
*exactly marginal only at `a0 = 2`* (rate 2), far weaker than 5/2. No alpha > 5/2 is obtained. The k=4 exponent
reproduces the "degree-D leading order" bound of NOTES 3(d) as the 4-point member of the hierarchy. A new
*no-averaging dichotomy* (the determinant test is all-or-nothing, `D = 0` or `|N(D)| >= 1/16`) rules out every
fractional / averaged / multi-scale use of the determinant, and the degree-d Veronese lift is computed in closed form
and is strictly worse already for d = 2 (exponent `5.2 - 1.2 a0 = 3.28` at `a0 = 8/5`, against `8/5`).

---

## 1. The route, and why it is not one of the ruled-out ones

The paper's determinant method uses *one* auxiliary object per box: the affine hyperplane through five points
(Lemma E1). Its own discussion leaves two extensions open: auxiliary surfaces of higher degree ("we do not prove
this") and the general question of whether a *different* integrality input, attached to a different number of points,
can do better. The ruled-out list contains (HANDOFF Sec. 5) "degree-D auxiliary forms ... worse than E1" as a
*leading-order* count in the `(c, t_1, t_2, r)` monomial coordinates of NOTES 3(d), the 5-point and Gram
determinants (dsh2), height packing (dsh5), metric Pluecker (dsh7), class functions (dsh, dsh8), 2-adic (dsh9),
Kesten (dsh10), real slabs (dsh11) and 2x2 Pluecker areas (dsh12).

This round is different from all of those in three specific ways.

1. It uses the **k = 3 member**, which no earlier round used as a counting tool. dsh2 and dsh12 worked with the
   4-volume (k=5) and the 2x2 complex area `Z = det_C(w_x,w_y)`; the latter is a *complex* area in `C^2` whose
   modulus is the Hopf distance. The object here is the **real squared area of a triangle in `R^4`**,
   `A = |v_1|^2|v_2|^2 - <v_1,v_2>^2 = sum_{i<j}(v_{1i}v_{2j} - v_{1j}v_{2i})^2`, which is a sum of squares of
   elements of `(1/4)O_K` and therefore lies in `(1/16)O_K`. Its integrality is what produces the box obstruction.
2. It treats the hierarchy **as a hierarchy**: the exact exponent of each member is computed with its own integrality
   threshold and its own curvature factors, and the optimum is identified and proved unique. The k=4 member is
   identified with NOTES 3(d)'s bound, and the hierarchy is proved to *terminate* at k=5 because the 4-volume in
   `R^4` is identically zero for six points.
3. It proves the **no-averaging dichotomy**, which closes the only remaining way the determinant family could gain a
   power (a fractional or averaged use of "how many 5-tuples have small determinant"), and it computes the
   **degree-d Veronese** exponent in closed form.

**One sentence.** It is not a ruled-out route because it uses a *new integrality input* (the squared area of a triple,
a codimension-3 object) and a *complete finite hierarchy* with exact thresholds, rather than the 4-volume / Gram
determinant / height-packing / 2x2-area inputs that the earlier rounds closed.

Notation is that of `main.tex` Appendix E: `O` is the maximal order of the definite quaternion algebra
`(-1,-1)_{Q(sqrt2)}`, embedded in `R^4 x R^4` by the two real embeddings; a numerator is `w in O` with
`nrd(w) = n_t` and `|w|_{s1} = R'`, `|w|_{s2} = R''`, both `asymp 2^{t/4}`; the tube of radius `eps` is the
`delta = eps R'` neighbourhood of a great circle `C` of `S^3_{R'}`. The rate dictionary is `a0 = 4/alpha`,
`eps = R'^{-a0}`, `delta = R'^{1-a0}`, `N = #X_t = Theta(R'^4)`, the number of critical cubes along the core is
`R'^{a0}`, and the volume is `vol = R'^{4-2a0}`. The 5/2 critical scale is `a0 = 8/5`, where `R'^{a0} = 1/eps` is both
the target and the number of critical cubes.

---

## 2. The three integrality lemmas

Throughout, `v_i = w_i - w_0` for distinct numerators `w_i in X_t`; the coordinates of `w` lie in `(1/2)Z[sqrt2]`
(paper, Appendix E, "Numerators"), so those of `v_i` do too, and `|s2 v_i| <= 2R''`.

**Lemma 1 (k=3, squared area).** Put
```
   A := |v_1|^2|v_2|^2 - <v_1,v_2>^2 = sum_{1<=i<j<=4} (v_{1i}v_{2j} - v_{1j}v_{2i})^2 .
```
Then `A in (1/16) O_K`; and for three **distinct** points of the sphere `|w| = R'` (in the `s1` embedding), `A != 0`.
Hence
```
   |N_{K/Q}(A)| = |s1 A| |s2 A| >= 1/256 ,      and therefore      |s1 A| >= 1/(4096 R''^4) .        (2.1)
```
*Proof.* Each `2 x 2` minor lies in `(1/4)O_K`; hence `A = (1/16) sum (4 m_{ij})^2` with `4 m_{ij} in O_K`, and a sum
of squares of elements of `O_K` lies in `O_K`, so `A in (1/16)O_K` and `|N(A)| >= 16^{-2}` unless `A = 0`.
`A = |v_1 ^ v_2|^2 = 0` iff `v_1, v_2` are linearly dependent, i.e. iff `w_0, w_1, w_2` are collinear; a line meets
the sphere in at most two points, so three distinct points of the sphere are never collinear. Finally
`|s2 A| <= |s2 v_1|^2 |s2 v_2|^2 <= (2R'')^4`. []

**Lemma 2 (k=3 box obstruction, new).** Let `B` be a box with core extent `h` and transverse extents `w, w`
(`h >= w`) in the `s1` embedding. If `B` contains three points of `X_t`, then
```
   w (h + w)  >=  1/(128 R''^2) ,       in particular      h w >= 1/(256 R''^2) .                    (2.2)
```
*Proof.* The three points lie in `B`, so the area of the triangle they span is at most `(1/2)(h+w)(2w)`, i.e.
`A <= 4 w^2 (h+w)^2`. Combine with (2.1). []

*Numerical check (Section 6).* On all `6 x 10^4` sampled triples at `t = 8, 10, 12` the quantity
`w(h+w)R''^2` has minimum `15.2, 115, 129`, against the floor `1/128 = 7.8 x 10^{-3}`. The constraint is true and
very far from sharp on generic data.

**Lemma 3 (k=4, squared 3-volume).** `V := |v_1 ^ v_2 ^ v_3|`; then `V^2 = det(<v_i,v_j>)` is a sum of squares of
`3 x 3` minors, each in `(1/8)O_K`, so `V^2 in (1/64)O_K` and `|N(V^2)| >= 1/4096` unless `V = 0`. And `V = 0` iff the
four points are coplanar, i.e. (on a sphere) concyclic. With `|s1 V^2| <= (h w^2)^2` and `|s2 V^2| <= (2R'')^6`, four
points whose box satisfies
```
   h w^2  <  2^{-9} R''^{-3}         i.e. (in exponents)    b + 2a > 6                        (2.3)
```
are concyclic and hence, by Lemma E5 of the paper (divisor bound in the CM extension), at most `2^{O(t/log t)}` of
them can be counted per box.

**Lemma 4 (k=5, 4-volume; Lemma E1).** `D = det(v_1,...,v_4) in (1/16)O_K`, `|N(D)| >= 1/256` (and `>= 1/16` with
the Gram refinement of dsh2); with the four box extents `(lambda R', lambda^2 R', rho R', rho R')` the curvature
computation of Lemma E1 gives `|s1 D| <= C lambda^3 rho^2 R'^4`, `|s2 D| <= C R''^4`, so all five points of a box with
```
   2a + 3b > 8                                                                                     (2.4)
```
lie in a hyperplane (hence on a 2-sphere section).

**Lemma 5 (termination).** In `R^4` any five vectors are linearly dependent, so the 4-volume of six points is
identically zero. The hierarchy of Cayley--Menger volumes therefore consists of exactly three members, `k = 3, 4, 5`.
(A *mixed* 5-volume using both embeddings at once is the object of dsh2's remark; it needs `k = 6` and is farther from
the integrality threshold, since its `s2` factor is `(2R'')^5` while its `s1` factor gains nothing.)

---

## 3. The three exponents, and why k = 5 is the unique optimum

Covering the tube by boxes and using `<= 2` points per box (k=3) or `2^{o(t)}` points per box (k=4, k=5) gives, with
`a >= a0` and `b >= 0`,

| member | box condition | resulting exponent `E(a0)` | at `a0 = 8/5` |
|---|---|---|---|
| k = 3 | `b + a > 4`      | `4 - a0`            | `2.40` |
| k = 4 | `b + 2a > 6`     | `6 - 2a0`           | `2.80` |
| k = 5 | `2a + 3b > 8`    | `(8 - 2a0)/3`       | `1.60` |
| target | -- | `a0` | `1.60` |

Derivation of the k = 3 row: by Lemma 2 take transverse extent `w = delta = R'^{1-a0}` (the largest that fits) and
`h = 1/(128 R''^2 delta) = R'^{a0-3}`; the number of boxes is `(2 pi R'/h) = 2 pi R'^3 delta = O(R'^{4-a0})`.
Rows k = 4 and k = 5 are the same computation with (2.3) and (2.4).

**Proposition 1 (optimality).** For every `a0 < 5/2` (which contains the whole rate range `4/3 < a0 <= 8/5`),
`(8-2a0)/3 < min(4-a0, 6-2a0)`; for `5/2 <= a0 < 4` it is still below `4-a0` (and equal to `6-2a0` at `a0 = 5/2`). The
three exponents coincide only in the degenerate limits. At `a0 = 8/5` the k=5 exponent equals `a0` exactly. Hence the *only* member of the
hierarchy that reaches the five-halves target is k = 5, and it reaches it with **zero slack**.

*Proof.* `(8-2a0)/3 < 4-a0` iff `8-2a0 < 12-3a0` iff `a0 < 4`; `(8-2a0)/3 < 6-2a0` iff `8-2a0 < 18-6a0` iff `a0 < 2.5`;
`(8-2a0)/3 = a0` iff `a0 = 8/5`. []

**Proposition 2 (box-shape LP and zero slack).** Write `a = a0 + s`, `b = (8-2a0)/3 + t`. The k=5 hypothesis is
`2s + 3t > 0` and the covering exponent is `E = (8-2a0)/3 + 2s + t`. `E` is increasing along the constraint surface:
increasing the box size in the transverse direction (`s < 0` is forbidden by `a >= a0`, so `s >= 0`) costs `2s` while
gaining `3s` of hypothesis, and increasing the core size costs `t` while gaining `3t`. The optimum is the corner
`s = t = 0`, i.e. `a = a0`, `b = (8-2a0)/3`, with **zero surplus** `2a+3b-8 = 0`. Since the integrality hypothesis of
Lemma 4 is strict (`|N(D)| >= 1/256`), a surplus `2a+3b-8 = eps_0 > 0` is *necessary* to force vanishing, and its
price is `dE/d eps_0 = 1/3 > 0` in the cheaper of the two directions (a unit of core shrinkage `t` buys three units of
surplus and costs one unit of exponent; the transverse direction is worse, two units of cost for two of surplus), so it
is never repaid by the gain. This is the precise sense in which `8/5` is the *exact*
optimum of the method and not merely a convenient exponent: **the constraint is linear and the covering cost is
linear, so there is no boundary optimum.**

*Consistency check with the paper's sharp constant.* The paper's Appendix `app:rate52` takes `a = a0 = 8/5 + mu` and
`b = E_1 + varpi` with `E_1 = (8-2a0)/3`, and its continuum/SMT analysis needs the *surplus*
`eps_0 = 2a + 3b - 8 = (10/11) mu`; its exponent is `T = E_1 + (10/33) mu`. My exchange rate gives exactly
`E_1 + eps_0/3 = E_1 + (10/33)mu = 8/5 - 4mu/11`, i.e. **the paper's `10/33` is precisely one third of its `10/11`**.
The SMT certificate shows that no smaller surplus is admissible in that case analysis, so the method has no room left;
the deficit to the target is `T - a0 = -15mu/11`, i.e. the method misses every `alpha > 5/2` by the power
`R'^{15|mu|/11}`.

---

## 4. Why no averaging, no multi-scale and no higher degree can help

**Proposition 3 (no-averaging dichotomy).** For a 5-tuple of distinct numerators,
```
   either  D = 0  (the five points are coplanar),   or   |N(D)| >= 1/16 .
```
There is no intermediate regime. Consequently no weighting, no averaging over 5-tuples, no higher moment of `|D|`, and
no randomized or multi-scale covering can extract a "partial" coplanarity: the determinant family's output is *exactly*
the covering count of Proposition 2. In particular the premise "a positive fraction of the critical cubes have
vanishing determinant" is false: vanishing is an algebraic codimension-one event, and where it holds it holds for
*every* 5-tuple of the box.

*Proof.* Immediate from Lemma 4 and the integrality: a nonzero element of `(1/16)O_K` has norm at least `16^{-2}`, and
dsh2's Gram argument upgrades this to `1/16`. []

**Proposition 4 (degree-d Veronese is worse).** Lift the numerators to their affine Veronese image of degree `<= d`,
with `M_d = binom(d+4,4)` monomials and `M_d - 1` independent differences. Writing `S_d` for the sum of the `R'`-degrees
of the `M_d - 1` non-constant monomials, `Lambda_d, P_d` for the sums of their `lambda`- and `rho`-exponents (computed
from `m = (R',0,0,0)` and the box increments `(R' lambda^2, R' lambda, R' rho, R' rho)`), the extent product is
`R'^{S_d} lambda^{Lambda_d} rho^{P_d}`, the `s2` size of the determinant is at most `(2R'')^{d(M_d - 1)}`, and the box
condition reads
```
   Lambda_d b + P_d a > S_d + d (M_d - 1) ,
```
with covering exponent `E_d(a0) = [S_d + d(M_d-1)]/Lambda_d - (P_d/Lambda_d) a0`.
**d = 1** (five points, the 4-volume of Lemma 4): `S_1 = 4`, `Lambda_1 = 3`, `P_1 = 2`, so
`2a + 3b > 8` and `E_1(a0) = 8/3 - (2/3)a0 = (8-2a0)/3`, which equals `a0` exactly at `a0 = 8/5`.
**d = 2** (`M_2 = 15`, fourteen differences): the extents are
`{lambda^2, lambda, rho, rho}` (degree 1) and
`{lambda^2, lambda, rho, rho, lambda^2, lambda rho, lambda rho, rho^2, rho^2, rho^2}` times `R'^2` (degree 2), so
`S_2 = 4 + 20 = 24`, `Lambda_2 = 10`, `P_2 = 12`, the condition is `10 b + 12 a > 52`, and
```
   E_2(a0) = 5.2 - 1.2 a0 ,        E_2(8/5) = 3.28  >  8/5 .
```
`E_2(a0) > E_1(a0)` iff `5.2 - 1.2a0 > 8/3 - 2a0/3` iff `a0 < 19/4`, i.e. for every rate-relevant `a0`. For larger `d`
both `S_d` and `d(M_d - 1)` grow like powers of `d` while `Lambda_d, P_d` grow like `d^4`, so the required box shrinks in
every direction and the covering exponent increases; the higher-degree auxiliaries are therefore strictly worse in this
family. This is the rigorous form of the paper's unproved heuristic ("auxiliary surfaces of higher degree do not help")
for the Veronese sub-family.

**Lemma 6 (1-dimensional invariants sit at the Liouville scale; rigorous).** For two numerator differences
`v_i, v_j in (1/2)O`, the trace pairing `g_ij := <v_i,v_j> = (1/2)trd(v_i \bar v_j)` lies in `(1/8)O_K`; if it is
nonzero then `|N(g_ij)| >= 1/64`, while `|s2 g_ij| <= |s2 v_i||s2 v_j| <= 4 R''^2`, so
```
   |s1 g_ij| >= 1/(256 R''^2)   (Liouville scale R'^{-2}),
```
and `|s1 g_ij| <= D^2` for a box of diameter `D`. Hence **a box of diameter `< 1/(16 R'')` contains at most five
points** (all the `w_i - w_0` are then pairwise orthogonal nonzero vectors of `R^4`). In exponent terms this needs
`min(a,b) > 2`, and the resulting exponent is `6 - 2 a0` -- the same as the k=4 member, and worse than k=5 for every
`a0 < 2.5`. The reason: a *single* algebraic number built from two points has `s2`-height `O(R''^2)`, i.e. a threshold
at the Liouville scale `R'^{-2}`, whereas the 4-fold product `D` of Lemma 4 has threshold `R'^{-4}` but is magnified by
the product of *four* extents, which is what makes the box condition `2a+3b > 8` (e.g. `a = b = 8/5`) attainable.

*Remark.* The reason for Propositions 3 and 4 is structural and is the same one that dsh2, dsh5 and dsh12 found from
other directions: **only an invariant whose two embeddings are tied to the same vectors, and whose `s2`-height is
*sub-multiplicative* in the number of points, can have `O(1)` quantisation at the critical scale**, and the only such
invariant in the Cayley--Menger family is the 4-volume of five points. Everything else -- area, 3-volume, individual
inner products / Pluecker minors, Veronese monomials, 2x2 Pluecker areas -- has an `s2`-height that grows too fast
relative to what its box condition buys, and therefore loses a power. This is the quantitative content of the
"codimension"/"invariant-dimension" no-go of dsh12.

---

## 5. What this says about the 5/2 barrier, and the new k = 3 statement

**A new true property of the orbit, and why it is absorbed.** Lemma 2 is a true statement about `X_t` that is not in
NOTES Sec. 16(g)'s list of eleven absorbed properties: *three points in a box of core extent `h` and transverse
extent `w` force `w(h+w) >= 1/(128 R''^2)`.* It is absorbed by the `vol^2`-spike model of NOTES 16(c): the spike has
`1/eps = R'^{8/5}` points at spacing `delta = R'^{-3/5}` in a critical tube, so three spike points need a box with
`w(h+w) ~ delta^2 = R'^{-6/5}`, which exceeds the floor `R'^{-2}/128` by `R'^{4/5}`. Hence the k=3 input cannot kill
the spike, exactly as the black-box model predicts, and Lemma 2 sharpens the model's list rather than breaking it.

**Where Lemma 2 becomes marginal.** Requiring a *cube* of side `delta' = R'^{1-a0}` (the tube radius) to be allowed to
contain three points gives `delta'^2 >= 1/(128 R''^2)`, i.e. `a0 <= 2`, i.e. `alpha >= 2`. So the k=3 constraint is
exactly marginal at rate `2` and gives nothing at `5/2`. In contrast, the k=5 constraint on a cube of side `delta'` is
`5 a0 >= 8`, i.e. `a0 >= 8/5`: **the 5-point determinant is exactly marginal at the tube-radius cube precisely at
`a0 = 8/5`, which is the five-halves barrier.** This is a clean re-derivation of the barrier in terms of "points per
cube of side equal to the tube radius", i.e. the target statement "`O(1)` points per `delta'`-cube" is exactly the
statement that the k=5 constraint is marginal and the k=3 constraint has room.

**What a proof of alpha > 5/2 would need.** By Proposition 2 the covering exponent has a corner optimum with zero
slack, and by Proposition 3 no averaging can help. Hence any improvement must come from a *different integrality*, not
from a different use of a Cayley--Menger volume: one needs a quantity that is (i) integral, (ii) vanishes on a
positive-codimension locus that is *attainable* by points of `X_t`, and (iii) has `s2`-height smaller than
`R'^{k-1}` for its number `k` of points. Within the Cayley--Menger family no such quantity exists (Lemma 5), and the
Veronese family loses by Proposition 4. This locates the required input precisely: a *single-norm, single-cap,
sub-`sqrt(N)`* statement with a power of slack, i.e. a new arithmetic inequality, exactly as NOTES 16(c)/(g) assert.

---

## 6. Numerics

All code in `numerics/cm_hierarchy.py` and `numerics/cm_table.py`; output in
`scratch/round_dsh13_cm_out.txt`. Runtime: 7 min for `cm_hierarchy.py` (dominated by the word enumeration to `t = 12`,
`|Gamma_12| = 396 456`), a few seconds for `cm_table.py`. `main.tex` untouched.

**(a) Exponent table (exact arithmetic, `cm_table.py`).**

```
 a0     alpha     vol      k=3      k=4      k=5     target(a0)
 1.40   2.857    1.200    2.600    3.200    1.733    1.400
 1.50   2.667    1.000    2.500    3.000    1.667    1.500
 1.55   2.581    0.900    2.450    2.900    1.633    1.550
 1.60   2.500    0.800    2.400    2.800    1.600    1.600
 1.65   2.424    0.700    2.350    2.700    1.567    1.650
 1.70   2.353    0.600    2.300    2.600    1.533    1.700
 1.80   2.222    0.400    2.200    2.400    1.467    1.800
```
The k=5 column is the unique one that meets the target, and it does so only at `a0 = 8/5`.

**(b) Cap counts at the critical scale (`cm_table.py`).** `eps = 2^{-2t/5}`, cap measure fraction
`(1-cos eps)/2 ~ eps^2/4`, so the volume is `N eps^2/4`.

```
t=6  N=3768   R'=2.828  eps=0.1895  vol=33.8  1/eps=5.28
   zhat   28      rand   36, 28, 32, 36
t=8  N=17880  R'=4.000  eps=0.1088  vol=52.9  1/eps=9.19
   zhat  124      rand   48, 52, 44, 36
```
Generic caps track `N eps^2/4` (the volume law), the Clifford centre `zhat` is over-dense by `~2.3x` (the known
special-point phenomenon), and the hierarchy bounds are not yet in force at these small `t` because of the `2^{eta(t)}`
factors -- as expected for asymptotic statements. This reproduces Test B's picture and adds nothing, which is the
point: the *truth* is the volume law, far below every member of the hierarchy.

**(c) Exact-floor checks (`cm_hierarchy.py`).** Sampling `2 x 10^4` random triples and 5-tuples at `t = 8, 10, 12`:
the fractions with `|s1 A| 4096 R'^4 < 1` are `10, 6, 2` per `2 x 10^4` (k=3) and `34, 9, 0` per `2 x 10^4` (k=5), and
the minima are `0` and `2 x 10^{-4}..2`. These are **floating-point failures, not violations**: the rotations are
reconstructed from matrices deduplicated at `10^{-9}`, so for clustered tuples the 4-volume (or the squared area of a
nearly collinear triple) is far below the `10^{-9}` resolution of the input. The exact floors of Lemmas 1, 3, 4 are
mathematical statements about exact numerators and cannot be probed in the clustered regime by float rotations.
*A caveat on earlier numerics:* this also means dsh2's float check of `|N(D)| >= 1/16` was necessarily a check on the
*unclustered* regime only; the sharp constant `2^{-8}` vs `1/16` is a statement about exact arithmetic.

**(d) Box lemma check (`cm_hierarchy.py`).** `min w(h+w) R''^2` over `2 x 10^4` random triples is `15.2, 115, 129` at
`t = 8, 10, 12`, against the floor `1/128`; zero violations. Lemma 2 is satisfied with a large margin on generic data
(the margin is `R'^{4/5}` in the spike model, Section 5).

---

## 7. Where it stops, and whether it is a new barrier

**The stopping point.** Proposition 1 + Proposition 2: the Cayley--Menger hierarchy has a finite optimum at k = 5,
and at the critical scale `a0 = 8/5` that optimum has *zero slack* in the linear constraint `2a + 3b > 8`; at
`a0 < 8/5` the exponent is `(8-2a0)/3 > a0`, i.e. the method misses the target by the power `R'^{(8-5a0)/3}`.

**Is it a new barrier?** No. It is the *second-embedding height / invariant-dimension* barrier of dsh2, dsh5 and dsh12,
now in its complete form for the Cayley--Menger family: the `s2`-height of a `k`-point volume grows like `R'^{k-1}`
while its `s1` size shrinks like the `(k-1)`-power of the box, and `k = 5` is the unique balance in `R^4`; by Lemma 5
the family cannot be extended. The new content is (i) the k = 3 squared-area lemma and its box obstruction, a true
property of the orbit that was not in the absorbed list and that is absorbed with room `R'^{4/5}`; (ii) the exact
hierarchy and the optimality theorem; (iii) the no-averaging dichotomy, which rules out every fractional or averaged
use of the determinant; (iv) the closed-form Veronese exponents showing the higher-degree auxiliaries are strictly
worse (confirming the paper's unproved heuristic for that family); (v) the re-derivation of `8/5` as the exact
marginality of the tube-radius cube, and the fact that the k=3 constraint is marginal only at rate 2.

**Next sub-goal (not attempted here).** The only remaining escape is a *different* integrality with an `s2`-height
below `R'^{k-1}` for its number of points. The natural candidate is not a volume but a *norm-form* value of a single
element built from the configuration (e.g. a resultant of two short vectors of the box, whose `s2`-height is
`O(R'^2)` rather than `O(R'^{k-1})`); whether such a quantity can vanish on an attainable locus at the critical scale
is the precise question left open by this round. A round on that question should be attempted before any further
moment/correlation estimates, whose inputs are all absorbed by the spike model (NOTES 16(c), dsh6, dsh10).
