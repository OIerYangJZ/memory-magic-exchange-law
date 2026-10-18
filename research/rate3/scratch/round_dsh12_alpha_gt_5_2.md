VERDICT: NO

**Summary (route, key idea, where it stops).** This round tries a route that does not form any 4-volume or Gram matrix: the
**symplectic-area (Hopf-invariant) fibration** of the single-cap count.  For a state `x` at level `k` (`|x|^2 = 4^k`) write
its spinor `w_x = (i x_1, x_2 + i x_3) in C^2`, and for two states put `Z(x,y) = det_C(w_x,w_y)`.  The modulus `|Z|` is
exactly the Hopf-invariant distance, so a Bloch `eps`-cap is exactly the set `|Z(x,y)| <= 4^k eps(1+O(eps^2))`, and for a fixed
`x` and fixed area `z` the fibre `{y : Z(x,y)=z}` is the set of states on a **rational circle**, hence has at most
`2^{O(k/log k)}` points (the paper's Lemma E5 / divisor bound).  Therefore
`N_c <= 2^{O(k/log k)} * #{distinct areas z of the cap}`.
The key idea is to compare this with the **quantisation** of `z`: it lies in `(1/4)Z[zeta_8]`, with
`|z|_{sigma1} <= 2 eps 4^k` and `|z|_{sigma2} <= 2*4^k`.  **Where it stops:** the area is a 2-dimensional invariant whose
`sigma2`-conjugate is free up to `4^k`, so the number of possible area values in the cap box is
`~ eps^2 4^{4k} = 2^{O(k)}`, which is *larger* than the total number `N = 4^k` of states: the quantisation is trivial
(worse than the trivial bound), not `vol`.  Concretely, the 4-volume of five points is a 1-dimensional algebraic integer
whose two embeddings are tied to the *same* four difference vectors, which is why it has `O(1)` possible values at the
critical scale; a 2x2 Pluecker area has no such tie.  Numerically the area map is injective (fibres <= 2) for generic caps
and collapses (fibres 16, 32, 64) exactly at the rich (divisor-rich circle) centres, i.e. the fibration isolates the known rich-circle
case and gives no exponent.  The route is new as a *decomposition of the cap count* (no determinant, no Gram matrix, no
norm form, no second-embedding height), but it reduces to the known rich-circle/divisor barrier and gives no alpha > 5/2.

---

## 1. The route, and why it is not a ruled-out one

We attack the single-cap count directly, without forming a 4-volume and without a Gram matrix.  The new object is the
**2x2 Pluecker (symplectic) area**

```
   Z(x,y) := det_C(w_x, w_y) = w_x1 w_y2 - w_x2 w_y1 ,        w_x = (i x_1, x_2 + i x_3) in C^2 ,
```

for states `x, y in O_K^3`, `|x|^2 = |y|^2 = 4^k`.  The modulus `|Z(x,y)|` is the Hopf-invariant area
`|w_x| |w_y| sin theta`, where `theta` is the projective (Fubini--Study) angle between the two states, i.e. the
Bloch-sphere distance.  Hence the cap statement is *exactly* a level-set statement for a single complex linear form.

**Why it is not one of the ruled-out routes.**  No determinant, no Gram matrix, no norm form and no second-embedding
height is used: the bound is a **fibration of the cap count itself** by the 2x2 Pluecker area, and the arithmetic input
is the divisor bound on each fibre circle (the paper's Lemma E5), not the integrality of a 4-volume.  It is not the
Hecke-trace / class-function route (dsh, dsh8), not the 5-point determinant / Gram / norm-form route (dsh2, dsh7), not
the variance / `S_l` / 2-adic / Kesten / stereographic-slab routes (dsh4, dsh9, dsh10, dsh11), and not any entry of
HANDOFF §5.  Its failure mode is also new: the obstruction is the *height of the area in the second embedding*, a
different quantity from the norm-form saturation of dsh2.  Concretely, the difference from dsh11's real-linear-form slab
is that here the form is the *complex* 2x2 determinant, so the fibre is a rational circle and the question is the
*quantisation of the complex area in both embeddings*: the new content is the exact decomposition (2.3) and the
codimension argument of §5, and the new outcome is the *no-go* for all lower-dimensional Pluecker invariants (Prop. 3).

The three linear/Pluecker-type fibrations are worth separating explicitly:

| route | linear object | fibre | where the loss is |
|---|---|---|---|
| dsh11 (real slab) | `x . c`, `c` arithmetic of height `k0` | rational circle, `r_2` divisor bound | number of occupied levels `~4^{k0} vol` (height penalty) |
| dsh7 (5-point Pluecker) | pairwise Bloch distances / Gram | — | Liouville strength for cross-arc tuples |
| this round (complex area) | `det_C(w_x, .)` | rational circle, Lemma E5 divisor bound | **quantisation box of the area in the two embeddings**, `~eps^2 4^{4k} > N` |

The dsh11 loss is the *number of levels*; the loss here is the *number of possible complex values* (a 2D lattice with a
free second embedding), which is a different quantity and is what Prop. 3 computes.  The dsh7 loss is the *size* of the
determinant for cross-arc tuples; here there is no determinant at all.  The new outcome, the no-go for 2D invariants, is
not in dsh11 or dsh7.

**One sentence.**  It is not a ruled-out route because the argument never forms a determinant or a Gram matrix: it
decomposes `N_c` over the 2x2 Pluecker area and uses only the divisor bound on the fibre circle, and it fails on the
`sigma2`-height of that area rather than on the integrality of a 4-volume.

---

## 2. The exact symplectic-area fibration

Let `K = Q(sqrt2)`, `O_K = Z[sqrt2]`.  A state is `x in O_K^3` with `|x|^2 = x_1^2+x_2^2+x_3^2 = 4^k`; the associated
spinor is `w_x = (i x_1, x_2 + i x_3) in C^2`, with `|w_x|^2 = 4^k`.  (This is the usual identification
`H = C + j C`, `x_1 i + x_2 j + x_3 k |-> (i x_1, x_2 + i x_3)`; the choice of complex structure is the one adapted to
the cap axis and is fixed throughout.)

**Proposition 1 (area = distance; exact).**  For states `x,y`,

```
   |Z(x,y)|^2 + |<w_x,w_y>|^2 = |w_x|^2 |w_y|^2 = 4^{2k},                    (2.1)
```

and for every `eps in (0, pi/2)`

```
   Bloch distance(x,y) <= eps   <=>   |Z(x,y)| <= 4^k eps sqrt(1-eps^2/4) = 4^k eps (1+O(eps^2)).   (2.2)
```

*Proof.*  (2.1) is the Lagrange identity for two vectors of `C^2`:
`|det(u,v)|^2 + |<u,v>|^2 = |u|^2|v|^2`.  For (2.2), write `u = w_x/|w_x|`, `v = w_y/|w_y|`; then
`|det(u,v)| = sin theta` where `theta` is the angle between the complex lines, i.e. the projective distance
`d(W_x,W_y) = min_pm |u - v| = sqrt(2 - 2|<u,v>|)`, and `theta = 2 arcsin(d/2)`.  The Bloch angle is `d`, so
`|Z| = |w_x||w_y| sin(theta) = 4^k sin(theta)` and `d = 2 sin(theta/2) <= eps` gives
`|Z| = 4^k * 2 sin(theta/2) cos(theta/2) <= 4^k eps sqrt(1-eps^2/4)`.  []

(We verified (2.1) exactly in floating point on 122 202 random pairs at `k = 2,3,4`: 122 202 ok, 0 bad; see
`scratch/round_dsh12_plucker_out.txt`.)

**Proposition 2 (fibre = rational circle; divisor bound).**  Fix a state `x` and a value `z in (1/4)Z[zeta_8]`.  The
set

```
   F(x,z) := { y in X_k : Z(x,y) = z }
```

is the set of states on the rational circle `L_z cap S^3`, where `L_z` is the affine complex line
`{ y in C^2 : w_x1 y_2 - w_x2 y_1 = z }`.  Its cardinality is at most `2^{O(k/log k)}`.

*Proof.*  `L_z` is a complex line, hence a real 2-plane; its intersection with the 3-sphere `|y| = 2^k` is a circle
(or empty, or a point).  The circle is defined over `Q(zeta_8)` because `w_x` has coordinates in `(1/2)Z[sqrt2,i]`
and `z in (1/4)Z[zeta_8]`.  Three distinct points of the circle span its plane, so the paper's Lemma E5 applies:
a circle `S^3_{R'} cap P` with `P` spanned by points of `X_t` contains `<= 2^{O(t/log t)}` points of `X_t`.  []
(For `F` with `<= 2` points the bound is trivial.)

**Corollary 1 (area-fibre decomposition).**  For every cap centre and radius,

```
   N_c  <=  2^{O(k/log k)} * A_c ,        A_c := #{ z : F(x,z) nonempty for some x in the cap } ,   (2.3)
```

i.e. the cap count is bounded by the number of **distinct areas** of the cap times the divisor bound.

*Proof.*  `N_c = sum_z |{ y in cap : Z(x_c,y) = z }|`, where `x_c` is any fixed state in the cap (if the cap contains no
state the count is 0).  Each summand is a fibre `F(x_c,z)`, bounded by Proposition 2.  []

This is the exact decomposition the round is built on.  Note the two factors: `A_c` is arithmetic (a set of values of a
linear form on the lattice), the fibre bound is the divisor bound.  Everything now depends on how small `A_c` can be.

**Corollary 1b (exact equivalent form of SA).**  Let `A_c` be the number of distinct areas of the cap, as in (2.3).
Then

```
   SA (for all caps, at all scales)   <=>   A_c <= vol^{1+o} for every cap,  vol = N eps^2 .       (2.4)
```

*Proof.*  `=>`: `A_c <= N_c`, and SA gives `N_c <= 2^{o} vol`.  `<=`: `N_c <= 2^{O(k/log k)} A_c` by (2.3), so
`A_c <= vol^{1+o}` gives `N_c <= 2^{o} vol`.  []`

So SA is exactly the statement that the **projection of the cap to the complex area line has at most `vol^{1+o}`
distinct values**.  This is a genuinely different-looking form of SA (it counts *distinct values of a linear form*,
not states), and it is the natural target for the area route.  Its interest is that for rich caps `A_c` is much smaller
than `N_c` (numerically `5, 7, 11` against `72, 104, 296`), so the equivalent form is *weaker* than SA precisely where
SA is hardest; the only missing input is the uniform bound on the number of distinct area values.  The rest of the round
is the attempt to prove `A_c <= vol^{1+o}` from the quantisation (3.1); §3 shows that the quantisation alone is too
coarse, and §4 shows that for generic caps `A_c = N_c` up to a factor 2, so no projection gain is available there.

---

## 3. The area quantisation, and why it is trivial

The values `z = Z(x,y)` are not arbitrary complex numbers: the spinor coordinates lie in
`(1/2)Z[sqrt2,i] = (1/2)Z[zeta_8]`, so

```
   z in (1/4) Z[zeta_8] ,       |z|_{sigma1} <= 2 eps 4^k ,       |z|_{sigma2} <= 2 * 4^k .        (3.1)
```

(The `sigma1` bound is the cap condition; the `sigma2` bound is `|sigma2 Z| <= |sigma2 w_x| |sigma2 w_y| = 4^k`,
since both `sigma2` spinors have length `2^k`.)  The ring `Z[zeta_8]` is a lattice in `C^2` (the two complex
embeddings) of covolume `sqrt|disc Q(zeta_8)| = 16`.

**Proposition 3 (quantisation counts).**

```
   # { z in (1/4)Z[zeta_8] : |z|_{sigma1} <= 2 eps 4^k, |z|_{sigma2} <= 2*4^k }
        <=  C * eps^2 4^{4k} .
```

At the critical scale `eps = 2^{-4k/5}` (`vol = N eps^2`, `N = Theta(4^k)`) this is

```
   eps^2 4^{4k} = 2^{-8k/5} 2^{8k} = 2^{32k/5} = N^{16/5} = vol^{16} ,
```

which is **larger than the total number `N` of states** for every `k >= 1`.

*Proof.*  The value `z` has two complex embeddings, so the pair `(z, sigma2 z)` is a point of `C^2 = R^4`; the box
`|z|_{sigma1} <= 2 eps 4^k`, `|sigma2 z| <= 2*4^k` has 4-volume `(2 eps 4^k)^2 (2*4^k)^2 = 16 eps^2 4^{4k}`, and
`(1/4)Z[zeta_8]` is a lattice in `C^2` of covolume `16`, so the number of possible values is
`O(eps^2 4^{4k})`.  []

**Corollary 2 (the area route is trivial).**  Combining (2.3) with Proposition 3,

```
   N_c  <=  2^{O(k/log k)} * min( N , C eps^2 4^{4k} )  =  2^{O(k/log k)} * N ,                  (3.2)
```

i.e. the area fibration gives at best the **trivial bound** `N_c <= N`, and at the critical scale it is worse than the
trivial bound.  It cannot improve the determinant bound `1/eps = vol^2 = N^{2/5}`.

This is the first and decisive failure point.  The reason is structural: `Z` is a **2-dimensional** invariant, and its
`sigma2`-conjugate is not tied to the `sigma1` data: two different pairs `(x,y)` with the same small `sigma1` area can
have completely different `sigma2` areas, so the box in the `(sigma1, sigma2)` plane is huge.  In contrast the 4-volume
`D = det(w_1-w_0,...,w_4-w_0)` of five points is a **1-dimensional** algebraic integer, and both of its embeddings are
determined by the *same* four difference vectors: `|D|_{sigma1}` is the small `sigma1` 4-volume and `|D|_{sigma2}` is
bounded by the `sigma2` 4-volume of the same vectors, giving `O(1)` possible values at the critical scale (dsh2).  This
is a clean "codimension" explanation of why the five-point determinant is the right invariant and why the area is not.

**Remark (a second, weaker count).**  If one does not include the `sigma2` height and just counts the complex values
`z` in the `sigma1` disk (the dense projection), the count is infinite; the `sigma2` height is what makes it finite, and
it contributes the fatal factor `4^k`.  This is exactly the second-embedding height penalty that dsh5 and dsh11 located
from other directions.

---

## 4. Numerics: generic injectivity, rich-circle collapse

We enumerated `X_k` exactly for `k = 2,3,4` (`|x|^2 = 4^k`, hence `N = 186, 762, 3066` points) and computed the exact
areas `Z(x,y)` for fixed centres, with `eps = 4^{-2k/5}` (`scratch/round_dsh12_plucker_out.txt`, code
`numerics/plucker_check.py`, `numerics/plucker_areas.py`, `numerics/plucker_areas2.py`).  The table gives, for three
centres per level: the cap count, the number of distinct areas in the cap, the maximum fibre, and the global maximum
fibre over the whole state set.

```
   k=2  N=186   eps=0.32988   1/eps=3.031
       centre 0     (generic)      : cap=18   distinct areas=9    max fibre=2
       centre 62    (generic)      : cap=50   distinct areas=49   max fibre=2
       centre 93    (rich/Clifford) : cap=72   distinct areas=5    max fibre=16
   k=3  N=762   eps=0.18946   1/eps=5.278
       centre 0     (generic)      : cap=2    distinct areas=1    max fibre=2
       centre 254   (generic)      : cap=64   distinct areas=61   max fibre=2
       centre 381   (rich/Clifford) : cap=104  distinct areas=7    max fibre=16
   k=4  N=3066  eps=0.10882   1/eps=9.190
       centre 0     (generic)      : cap=2    distinct areas=1    max fibre=2
       centre 1022  (generic)      : cap=86   distinct areas=83   max fibre=2
       centre 1533  (rich/Clifford) : cap=296  distinct areas=11   max fibre=64
```

Three facts:

1. **The Lagrange identity (2.1) is exact.**  122 202 checks, 0 failures.
2. **For generic centres the area map is injective up to a factor 2.**  For the three larger generic caps (centres 62, 254, 1022) the number of distinct areas is `0.95--0.98` of
   the cap count, and the maximum fibre is 2 (the tiny caps at centre 0 have ratio 0.5 for trivial size reasons).  So for generic caps the decomposition (2.3) is an identity
   `N_c = (1+o(1)) A_c`, not a bound: bounding `N_c` by the area is tautological.
3. **The map collapses exactly at the rich centres.**  There the fibres are `16, 32, 64` (powers of two, the
   divisor-rich rational circles), the number of distinct areas is small (`5, 7, 11`), and the cap count is the
   *largest* (`72, 104, 296` against the actual cap volumes `N eps^2 = 20.2, 27.4, 36.3` at these
   small levels, i.e. excess factors `3.6, 3.8, 8.2`).  So the area fibration does not
   separate a small set of "bad" areas: it separates a small set of centres where the fibres are large, and those are
   precisely the centres where the cap count is largest.  Bounding the fibres by the divisor bound is then lossy at
   exactly the wrong place, and the special centres are the ones the paper's Theorem clifford already controls.

The numerics therefore confirm the theoretical conclusion of §3: the area route is a beautiful exact identity, but it
contains no exponent.  They also show that the only regime where `A_c` is much smaller than `N_c` is the rich-circle
regime, i.e. the known barrier.

---

## 5. Where it stops, and whether it is a new barrier

**The stopping point.**  Proposition 3 / Corollary 2: the area is a 2-dimensional Pluecker invariant with a free
`sigma2`-conjugate, so its quantisation box has `~eps^2 4^{4k}` values, which exceeds `N` at the critical scale.  The
fibre bound (divisor bound, `2^{O(k/log k)}`) is *not* the obstruction; the obstruction is the number of distinct areas.
For generic caps the number of distinct areas equals the cap count (numerics), so the only way the area fibration could
gain is if `A_c` were *provably* smaller than `N_c` generically, which is exactly the statement that the area map is not
injective, i.e. that rich rational circles are common.  That is false numerically (fibres <= 2 generically), and proving
it would be a *lower* bound on collisions, not an upper bound on `N_c`.

**Is it a new barrier?**  No.  It reduces to the known rich-circle / divisor barrier (dsh7, dsh8, dsh11): the fibres are
the rational circles of the paper's Lemma E5, and the only caps where the area map collapses are the arithmetic
(rich) centres.  The *new* content is a **no-go for a natural class of proposed improvements**: a bound built from a
*lower-dimensional* Pluecker/norm invariant of the states (areas, pair distances, pair norms) has a free second
embedding and, at the critical scale, a quantisation box of at least `N^{1+}` values; only a 1-dimensional invariant
whose two embeddings are tied to the *same* vectors, i.e. the 4-volume of five points (dsh2), can have `O(1)` values.
This explains structurally why the five-point determinant is the unique invariant of this type, and why dsh2's
constant-factor improvement (16) was the only thing available.

**What a proof of alpha > 5/2 would still need.**  A single-norm, single-cap, sub-`sqrt N` statement (NOTES §16(c)).
Equivalently, by Corollary 1b, a bound on `A_c` of the form `A_c <= vol^{1+o}`: for generic caps `A_c = N_c`, so this
is exactly SA; for rich caps it is weaker than SA but the fibre bound `2^{O(k/log k)}` is then what must be paid, and
that is the divisor bound already used.  The area fibration gives no independent handle on `A_c`: the quantisation is
too coarse (Prop. 3) and the generic injectivity (§4) says there is no projection gain to exploit.  The only
non-tautological input would be a *second* algebraic relation between the area `Z` and the inner product
`<w_x,w_y>` (they satisfy the single quadric (2.1)); the only relation of this type that is not automatic is the
five-point Pluecker relation, which is the determinant route (dsh7).  So the area route closes on the known barrier,
not on a new one.

---

## 6. What was checked, and files

* `numerics/plucker_areas.py`: exact enumeration of `X_k` (`k = 2,3,4`), spinor map, exact/floating areas, cap counts,
  distinct areas and fibres for fixed centres.
* `numerics/plucker_areas2.py`: the same with the "possible area values in the cap disk" count and the
  `possible/vol`, `possible/cap` ratios.
* `numerics/plucker_check.py`: the Lagrange identity (2.1) on 122 202 pairs (0 failures), the fibre/area table.
* `scratch/round_dsh12_plucker_out.txt`: captured output.

No file outside `research/rate3/` is touched; `main.tex` is untouched.  No alpha > 5/2 is obtained; the unconditional
rate remains 5/2.
