VERDICT: NO

**Summary (route, key idea, where it stops).** This round works out the *second-embedding height-packing* route,
the one use of the norm form that dsh2 (which exhausted per-5-tuple determinants) left open. Key idea: for a
difference `v = w - w'` of two numerators the *height* `h(v) = |s1(v)|^2 |s2(v)|^2 = |N_{K/Q}(nrd v)|` is a positive
rational (the norm form is anisotropic at both real places), so a set of words of `s1`-diameter `D` is a spherical
code in the `s2` embedding with separation `>= c/D`, hence has at most `C(1+R'D/sqrt(H))^3` elements if all pairwise
heights are `>= H`. Covering the critical tube by `D`-balls and optimizing gives `C R'^4 delta^2 H^{-3/2}`; since any
usable height obeys `H <= 4 D^2 R'^2`, the bound is always `>= c/eps`, i.e. this whole class of arguments can at best
reproduce the five-halves bound and provably never exceed it (sharp ceiling, Theorem 4). Where it stops: the ceiling
is the cube count itself; the hypothesis that would be needed ("all pairwise heights in every `D`-ball are
`>> vol`", i.e. `O(1)` words per `delta`-cell) *is* the five-halves conclusion. No `alpha > 5/2` is obtained. Numerics
(`numerics/height_packing.c`, `k = 8,9,10`) verify the height integrality and measure the height range.

---

## 0. The route, and why it is not one of the ruled-out ones

**The route.** The two real embeddings of `K = Q(sqrt2)` are the only arithmetic structure of the numerators that
the determinant method does not already use up. Round dsh2 tested the second embedding *locally*: it computed the
five-point determinant in the second embedding, its Gram determinant, and the quaternion norm form of a single
5-tuple, and found that the `s2`-bound `R'^4` is sharp (a constant factor 16 from the Gram determinant, no power).
The present round asks the *global* question instead:

> The second embedding gives, for **every pair** of numerators, the exact constraint `|s1(v)| |s2(v)| >= c`.
> Used as a *spherical-code (packing) constraint on all pairs* — not as a determinant of 5-tuples — can it bound
> the number of words in a critical tube below `1/eps`?

That is a different object: dsh2's input is a per-5-tuple algebraic vanishing/non-vanishing statement; here it is a
pairwise metric separation valid for all pairs simultaneously, optimized over coverings of the tube. The answer is a
sharp ceiling (Theorem 4), which is new and which dsh2 did not and could not see.

**Why the answer is not obvious.** `|s2(v)| >= c/|s1(v)|` looks powerful: inside a cell of side `delta = eps R'` it
gives `|s2(v)| >= c/delta`, i.e. the `s2`-images of the words of one cell are *much more separated* than random
(random spacing on `S^3_{R'}` with `N` points is `R'/N^{1/3}`). The catch, quantified below, is that this separation
is `>= c/delta` where `delta = R'^{1-a0}`, and the packing bound is `(R' delta)^3 = R'^{6-3a0}`, while the cell
count is `R'/delta = R'^{a0}`; the product is `R'^{6-2a0}`, and the *ceiling* argument shows no height information
can remove the factor `R'^{6-3a0}`.

---

## 1. Dictionary and notation

Consistent with `main.tex` App. E ("Numerators"):

* `O` = maximal order of the definite quaternion algebra `(-1,-1)_{Q(sqrt2)}`; `w in O` a numerator with
  `nrd(w) = n_t`, `|s1 w| = |s2 w| = R' asymp 2^{t/4}` (both real places; the algebra is definite at both).
* Word count: `#X_t = Theta(R'^4)`; `N := #X_t`.
* Tube: `T = {w : dist_{s1}(w, C) <= delta}` around a great circle `C` of `S^3_{R'}`; `delta = eps R'`,
  `eps = R'^{-a0}` with `a0 = 4/alpha` (rate `alpha`). At the critical scale `a0 = 8/5`.
* Volume law: `R'^3`-volume of `S^3_{R'}` is `Theta(R'^3)`, the tube has volume `Theta(R' delta^2)`, so
  `vol := N * (R' delta^2)/(R'^3) = Theta(R'^2 delta^2) = Theta(R'^{4-2a0})`.
* Number of cells: `R'/delta = R'^{a0} = 1/eps` (this is the target count; Remark `what52` of `main.tex`).
* Throughout `q(v) := nrd(v) = |v|_{s1}^2 in O_K`; `h(v) := |N_{K/Q}(q(v))| = |s1(v)|^2 |s2(v)|^2`.

Two normalisations occur: `main.tex` uses `w in O` with coordinates in `(1/2)Z[sqrt2]`, for which
`nrd(O) subset (1/2)O_K` and hence `h in (1/4)Z`; the numerics use the equivalent `(u,t) in Z[zeta_8]^2`
parametrisation, for which `|v|^2 in Z[sqrt2]` and `h in Z`. All statements below are insensitive to this: every
constant is absolute and the conclusions are exponent statements. In the proofs I write `h >= c_0 > 0` with `c_0`
absolute (`c_0 = 1/4` in the `main.tex` normalisation, `c_0 = 1` in `Z[zeta_8]^2`).

---

## 2. Theorem 1 (exact height integrality, sharp)

**Theorem 1.** Let `v = w - w'` with `w, w' in O`, `w != w'`. Then `nrd(v)` is a nonzero element of `(1/2)O_K`
(and of `O_K` when the order is normalised so that the norm form is integral, as in `Z[zeta_8]^2`), and

```
    h(v) = |s1(v)|^2 |s2(v)|^2 = |N_{K/Q}(nrd v)| >= c_0 > 0.
```

*Proof.* `nrd(v) = v_1^2+v_2^2+v_3^2` in the quaternion coordinates; it is a nonzero element of `(1/2)O_K` because the
norm form is positive definite at both real places (`x^2+y^2+z^2 = 0` with `x,y,z in K` forces `x=y=z=0`: both
embeddings are definite), so `v != 0` implies `nrd v != 0`. A nonzero algebraic integer has norm of absolute value
`>= 1`; with `nrd(v) in (1/2)O_K` this gives `|N(nrd v)| >= 1/4`, i.e. `c_0 = 1/4`. And
`N(nrd v) = s1(nrd v) s2(nrd v) = |s1 v|^2 |s2 v|^2` because `s_i(nrd v) = |s_i v|^2` for `i = 1,2`. (The last
identity is the definiteness at the place `s_i`; both embeddings of a sum of squares of `s_i`-images are `>= 0`.) ∎

**Sharpness.** The inequality is sharp up to the normalisation constant: the numerics find `h = 4` for actual pairs
at `k = 8` (§7) and the minimum over `2*10^6` random pairs at `k = 8` is `4`. So no "typical" improvement of
Theorem 1 is available for free: the guaranteed bound is a constant.

**What Theorem 1 does *not* say.** It says nothing about the *typical* size of `h`. The structural upper bound for a
pair at `s1`-distance `<= D` is `h <= D^2 (2R')^2 = 4 D^2 R'^2`, and the truth lies anywhere in
`[c_0, 4D^2R'^2]`; §7 measures the whole range. The gap between `c_0` and the typical value is exactly the gap that
Theorem 4 shows cannot be closed usefully.

---

## 3. Theorem 2 (height-packing bound)

**Theorem 2.** Let `S subset X_t` be a set of numerators and suppose that

1. `|s1(x-y)| <= D` for all `x,y in S` (so `S` lies in an `s1`-ball of diameter `D`);
2. `h(x-y) >= H` for all `x != y` in `S`.

Then

```
    |S| <= C ( 1 + R' D / sqrt(H) )^3 ,
```

with `C` an absolute constant (a sphere-packing constant for `S^3`).

*Proof.* By Theorem 1, `|s2(x-y)|^2 = h(x-y)/|s1(x-y)|^2 >= H/D^2`, so `|s2(x-y)| >= sqrt(H)/D`. The points `s2(x)`,
`x in S`, lie on the three-sphere of radius `R'` in `R^4` (because `|s2 x|^2 = s2(nrd x) = s2(n_t) = n_t = R'^2`,
using `nrd(x) = n_t in Q`). A set of `M` points on `S^3_{R'}` with pairwise chord distance `>= s` has
`M <= C(1+R'/s)^3` (cover the sphere by `O((R'/s)^3)` balls of radius `s/2`; each contains at most one point). ∎

**Remarks.** (i) The exponent is 3, not 2, because the numerators live in `R^4` and the `s2`-sphere is
three-dimensional. The three-square (Bloch) model would give exponent 2 but with sphere radius `R'^2` instead of `R'`
and is strictly weaker; the quaternion model is the one used by `main.tex` App. E and by dsh2, and it is the
stronger of the two. (ii) Both hypotheses are *necessary*: `D` enters through the `s1`-diameter, `H` through the
height. (iii) The bound is `>= 1` and `<= |X_t|` for admissible `(D,H)`, so it is never vacuous.

---

## 4. Theorem 3 (covering bound)

**Theorem 3.** Let `T` be the critical tube, `delta = eps R'`, `a0 = log_{R'}(1/eps)`. Suppose that for some
`H >= c_0` and some `D in (0, 2R']` there is a covering of `T` by balls of `s1`-diameter `<= D` such that every ball
has all pairwise heights `>= H`. Then

```
    #(X_t cap T)  <=  C  R'^4 delta^2 H^{-3/2}                                          (3.1)
                  <=  C  R'^4 delta^2            (unconditionally, H = c_0)             (3.2)
                  =   C  vol * R'^2  =  C R'^{6-2a0} .                                 (3.3)
```

In particular, if one proves `min_{pairs in a D-ball} h >= H` for *some* `D`, then (3.1) holds with that `H`.

*Proof.* The tube is the `delta`-neighbourhood of a great circle `C` of `s1`-length `2 pi R'` in `R^4`; it is a solid
torus with core length `2 pi R'` and cross-sectional radius `delta`. A `D`-ball meeting `T` covers an arc of `C` of
length `<= D` and a cross-sectional disc of radius `<= D/2`, so a covering needs at most
`m(D) <= C (1 + R'/D)(1 + delta/D)^2` balls. By Theorem 2 each ball contributes at most `C(1+R'D/sqrt H)^3`. Hence

```
   #(X_t cap T) <= C (1+R'/D)(1+delta/D)^2 (1+R'D/sqrt H)^3 .                          (3.4)
```

Put `x := R'D/sqrt H`. For `D <= delta`, `(1+R'/D)(1+delta/D)^2 <= C R' delta^2/D^3`, and
`R' delta^2/D^3 = R'^4 delta^2 H^{-3/2} x^{-3}`, so (3.4) gives
`# <= C R'^4 delta^2 H^{-3/2} (1+x)^3/x^3 = C R'^4 delta^2 H^{-3/2}(1+1/x)^3`.
If `x >= 1` this is `<= 8C R'^4 delta^2 H^{-3/2}`. If `x <= 1`, then `H >= R'^2D^2` and (3.4) gives
`# <= C R' delta^2/D^3 <= C R' delta^2 (R'^2/H)^{3/2} = C R'^4 delta^2 H^{-3/2}`. So (3.1) holds in both cases.
The case `D >= delta` is never better (there `m(D) >= R'/D` and `(1+R'D/sqrt H)^3 >= (R'D/sqrt H)^3`, so the product
is `>= R'^4 D^2/H^{3/2} >= R'^4 delta^2/H^{3/2}`), so it suffices to allow the optimal choice `D <= delta`.
Setting `H = c_0` gives (3.2), and `vol = R'^2 delta^2` gives (3.3). ∎

**Check of the exponent.** `R'^4 delta^2 = R'^4 R'^{2-2a0} = R'^{6-2a0}`; at `a0 = 8/5` this is `R'^{2.8}`, i.e.
`2^{0.7 t}`, against the target `1/eps = R'^{1.6} = 2^{0.4 t}` and the trivial `|X_t| = 2^t`. So the unconditional
height-packing bound is a genuine bound at the critical scale (where the determinant method gives nothing) but it is
*above* both the band bound `eps N = R'^{4-a0} = R'^{2.4}` and the target. In the rate range `a0 < 2` it is worse than
the determinant bound `R'^{(8-2a0)/3}` precisely when `6-2a0 > (8-2a0)/3`, i.e. `a0 < 5/2`, which holds throughout
`a0 = 4/alpha < 2`. So (3.2) never improves any known bound in the range that matters.

---

## 5. Theorem 4 (the sharp ceiling: this class of arguments cannot exceed 5/2)

**Theorem 4.** Keep the notation of Theorem 3. Any height hypothesis usable in Theorem 3 satisfies

```
    H <= 4 D^2 R'^2 ,                                                                (5.1)
```

because a pair inside a `D`-ball has `|s1(x-y)| <= D` and `|s2(x-y)| <= |s2 x|+|s2 y| = 2R'`. Consequently the
right side of (3.1) can never be smaller than a constant times the number of `delta`-cells:

```
    C R'^4 delta^2 H^{-3/2}  >=  C R'^4 delta^2 (4 D^2 R'^2)^{-3/2}
        =  (C/8) R' delta^2 / D^3  >=  (C/8) R'/delta  =  (C/8)/eps ,                (5.2)
```

the last step because `D <= delta`. Hence

```
    (height-packing bound)  >=  c / eps = c * (number of delta-cells) = c * vol^2 ,     (5.3)
```

and equality (up to constants) can occur only if every `D`-ball with `D = delta` contains `O(1)` words, i.e.
exactly the conclusion "`O(1)` words per `delta`-cell" which *is* the five-halves bound. It can never be `o(1/eps)`,
which is what any rate `alpha > 5/2` requires.

*Proof.* (5.1) is immediate from the definitions. For (5.2): substituting (5.1) into the right side of (3.1) gives
`C R'^4 delta^2 H^{-3/2} >= C R'^4 delta^2 (4D^2R'^2)^{-3/2} = C 4^{-3/2} R'^4 delta^2/(D^3R'^3) = (C/8) R' delta^2/D^3`,
and `R' delta^2/D^3 >= R'/delta` for `D <= delta`. (5.3) is the same statement with `R'/delta = 1/eps`. ∎

**Remark 5.1 (the required height *is* the conclusion, and it is unattainable).** Theorem 4 says the height-packing
route is not merely "currently unable" to exceed 5/2: *whatever* one proves about the minimal height, in the form
`min_{pairs in a D-ball} h >= H`, the resulting bound is `>= c/eps`. To get a rate `> 5/2` this route would need
`H >> delta^2 R'^2 = R'^{4-2a0} = vol` uniformly in the ball, i.e. `|s2(x-y)| >> R' M^{-1/3}` for *all* pairs; but
`M` words on `S^3_{R'}` always contain a pair at `s2`-distance `<= C R' M^{-1/3}` (packing again), so the hypothesis
`|s2(x-y)| >= R'` for all pairs in a `delta`-ball forces `M = O(1)`. In other words the hypothesis needed is
*equivalent* to "at most one word per `delta`-cell", which is the five-halves conclusion itself. So the route is
self-defeating, not merely hard.

**Remark 5.2 (the p-adic place is the same statement).** Replacing `s2` by the non-archimedean place `P = (sqrt2)`
gives, by the product formula over all places, `|s1(v)|^2 |s2(v)|^2 = prod_p |nrd v|_p^{-1}`; if `v` is divisible by
`P^h` (the two words share a prefix of depth `h`) then `h(v) >= 2^{2h}`. This is exactly statement L1 of NOTES §16
(`|s1 v| >= 2^{2h}/|s2 v| >= 2^{2h}/(2R')`), and it is *the same* packing inequality: for pairs sharing a prefix of
depth `h`, Theorem 2 applies with `H = 2^{2h}`. The bound of Theorem 3 then has exactly the same form with
`H = 2^{2h}`, so Theorem 4 applies verbatim: the p-adic height input is subject to the same ceiling `>= c/eps`
(and is in fact weaker than the archimedean one, because `2^{2h} <= 4R'^2` for every depth `h` that can occur in the
tube). No product-formula input (archimedean or not) escapes Theorem 4.

---

## 6. Where exactly the route stops, and what the failure is *not*

**The single inequality that fails.** Everything reduces to

```
   min_{x != y in S} h(x-y)  >=  H ,        needed with H >> delta^2 R'^2 = vol ,
```

while the only *provable* bound is `h >= c_0` (Theorem 1) and the *structural* bound for a `D`-ball is
`h <= 4D^2R'^2` (5.1). The gap between `c_0` and `4D^2R'^2 = 4 delta^2 R'^2` is `4 R'^{4-2a0} = 4 vol`, and
Theorem 4 shows that even closing it completely (using the *maximum* possible height, not the true typical one) only
returns the five-halves bound.

**Why the product formula cannot do better — the geometric reason.** `|s1 v||s2 v| >= c` is a *reciprocal*
constraint. It gives information about `s2` only when `|s1 v|` is *small*, i.e. only for sets whose `s1`-diameter is
`<= 1/R'` — the Liouville scale. The critical tube is `R'`-long in the `s1` direction (its fibre is a great circle of
length `2 pi R'`), so covering it necessarily costs `R'/delta = 1/eps` balls; at that point the reciprocal gain
`(R' delta)^3` and the covering loss `R'/delta` cancel *exactly*, leaving `R'^4 delta^2 = vol * R'^2`. This is the
precise form of the old statement that "the fibre direction is the hard direction".

**What the failure is *not*.** (i) It is not a failure of the constant: no improvement of the `4` in (5.1) or of
`c_0` in Theorem 1 changes any exponent; Theorem 4 is an identity in the exponents. (ii) It is not a retry of dsh2:
dsh2 computed determinants of 5-tuples (and their Gram/norm-form strengthenings) and found the `s2` bound `R'^4`
sharp; the object here is the pairwise metric structure and its optimal covering, and the ceiling (5.2) is new.
(iii) It is not a claim that `alpha <= 5/2`: Theorem 4 constrains one *class* of arguments (all those whose only
metric input is the product formula / height), not the problem.

**Is it a new barrier?** It is a *sharpening and a closure*: dsh2 closed "the five-point determinant with the second
embedding"; this round closes "every packing/covering use of the second (and p-adic) embedding via the product
formula", with an exact ceiling `c/eps`. It is not a new open problem — it identifies the ceiling as the
five-halves cube count itself, i.e. the obstruction is again "one word per `delta`-cube is the best a *separation*
argument can say", which is the same wall as NOTES §16(f)/(g) in a new language. What would be needed instead is a
*counting* input that is not a separation statement: a bound on the number of *occupied* `delta`-cells, i.e. a
second-moment or correlation statement about the word set (the 5-point correlation, the in-band pair count, or the
centred fourth moment of NOTES §14/§16), which no height/packing argument can supply.

---

## 7. Numerical check (`numerics/height_packing.c`)

The program enumerates the states `(u,t) in Z[zeta_8]^2` with `|u|^2+|t|^2 = 2^k` in both embeddings
(`sigma1(u) = a + (b-d)/sqrt2 + i(c + (b+d)/sqrt2)`, `sigma2(u) = a - (b-d)/sqrt2 + i(c + (b+d)/sqrt2)`), builds the
eight coordinates `(Re s1u, Im s1u, Re s1t, Im s1t)` and `(Re s2u, Im s2u, Re s2t, Im s2t)`, the Bloch vector, and
for random caps (centre = an actual state, angular radius `eps = 2^{-4k/5}`) computes all pairwise heights
`h = |s1(v)|^2 |s2(v)|^2`. Run times: `k = 8` 0.3 s, `k = 9` 0.8 s, `k = 10` 2.7 s (single core);
`k = 10` uses `16*4^10 = 1.68*10^7` state records; `k = 12` would need about 12 GB and was not run.

**Integrality (Theorem 1).** Over `2*10^6` random pairs at each of `k = 8,9,10`: **zero** non-integers. The
observed minima are `h = 4, 8, 4` and the maxima `1.049*10^6, 4.17*10^6, 1.666*10^7`, the last being exactly the
structural maximum `(2R')^4` (for `R' = 16, 22.6, 32`: `1.05*10^6, 4.19*10^6, 1.68*10^7`). So `h in Z_{>=1}` indeed,
`h >= 1` is not attained in these samples (the sharp constant in this normalisation is `>= 1`, observed minimum 4),
and the structural maximum is attained.

**Caps.** `vol = R'^{4-2a0}`; `1/eps = R'^{a0}`; `delta = eps R'`; `R'^4 delta^2 = vol*R'^2`.

| `k` | `R'` | `eps` | `delta` | `vol` | `1/eps` | observed cap counts | `R'^4 delta^2` | `h_min` per cap | `h_med` | `h_max` | `D_{s1}` |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 8 | 16 | 1.184e-2 | 0.189 | 9.2 | 84.4 | 4–16 | 2.35e3 | 2 – 6.6e3 | ~1e5 | 1.0e6 | 31.0–32.0 |
| 9 | 22.6 | 6.80e-3 | 0.154 | 12.1 | 147 | 2–9 | 6.21e3 | 1.2e3 – 4.8e5 | ~5e5 | 3.6e6 | 20–45 |
| 10 | 32 | 3.906e-3 | 0.125 | 16.0 | 256 | 7–18 | 1.64e4 | 8 – 1.0e5 | ~2e6 | 1.7e7 | 63.9–64.0 |

Readings.

1. **`h` is an integer, `h >= 1`, and the whole admissible range occurs.** The observed `h_min` per cap already
   reaches `2` at `k = 8` and `8` at `k = 10`, i.e. within a factor `2`–`8` of the sharp constant `1` of Theorem 1,
   while `h_max ≈ (2R')^4` (structural). The factor between the provable and the maximal height is `~R'^4`, and
   Theorem 4 says even the maximal one is not enough.
2. **The `s1`-diameter of a cap is the full fibre**, `D_{s1} ≈ 2R'` (the last column). This is the geometric fact
   behind the ceiling: a cap spans the whole great circle in `s1`, so a *single* ball never covers it, and the
   covering into `delta`-balls costs `1/eps` balls. (The caps' `s1`-diameter being `2R'` while their transverse size
   is `delta` is exactly the "fibre is the hard direction" statement.)
3. **The observed cap counts follow the volume law** (`4–16` at `k = 8` against `vol = 9.2`; `7–18` at `k = 10`
   against `16.0`), and are `5`–`40` times *below* the target `1/eps`. The three scales of the report are cleanly
   separated: truth `≈ vol`, target `1/eps = vol^2` (times `R'^{o(1)}`), unconditional height-packing
   `R'^4 delta^2 = vol*R'^2`, ceiling-with-best-height `≈ 1/eps`.
4. **The whole-cap packing bound with the *minimum* height is useless**, as Theorem 4 predicts: the tabulated
   `R' D/sqrt(h_min)` is `6` at best (and `20`–`700` for most caps), so `(1+R'D/sqrt h_min)^3` is `3*10^2`–`3*10^8`,
   i.e. hundreds to millions of times the actual count. The bound only becomes competitive if one uses the height *within each ball*, which is
   what Theorem 3 does and Theorem 4 caps.

Reproduce:

```
cd research/rate3/numerics
gcc -O3 -march=native -o build/height_packing height_packing.c -lm
./build/height_packing 8 6 7 ; ./build/height_packing 9 6 7 ; ./build/height_packing 10 6 7
```

(`k = 11` would need `1.7*10^7` states and is feasible; `k = 12` does not fit in 4 GB.)

---

## 8. Where this leaves the programme

* The unconditional exchange rate is still `5/2`. This round obtains no `alpha > 5/2`.
* **New rigorous content.** Theorems 1–4: the exact height integrality; the height-packing bound
  `C(1+R'D/sqrt H)^3`; the covering bound `C R'^4 delta^2 H^{-3/2} = C vol R'^2` at `H = c_0`; and the sharp ceiling
  `>= c/eps` for the whole class, with the exact requirement `H >> vol` identified and shown to be self-defeating
  (it forces one word per `delta`-cell).
* **What the round adds to the map.** The "second embedding / height" input is now closed with exponents, not
  constants, in both the *local* form (dsh2: five-point and Gram determinants) and the *global packing* form (this
  round). The one form of height information not literally covered by Theorem 4 is a statement about the *typical*
  height that is not of the form `min_{pairs} h >= H` (e.g. a bound on the *number* of pairs with `h <= H`); but such
  a statement can only enter through the count of exceptional pairs, i.e. through a pair-count/correlation
  functional, and using it needs the pairing with the σ₁-diameter of the pairs — which is the mechanism Theorem 4
  caps. So any surviving version would already be a correlation statement of the known 5/2 type.
* **Next sub-goal.** Do not retry embeddings or determinants. The only live directions remain the global counting
  ones: the 5-point correlation (=> 13/5), the in-band pair count (=> > 5/2), the centred fourth moment (=> 3), all
  uniform in the cap. A cheap and useful next step would be a *numerical* determination of the centred fourth moment
  of cap counts at `k <= 16` and of the 5-point correlation in caps (both are currently only known through cell
  moments, Test D of `numerics/RESULTS.md`), to see how far the truth is from the `3 lambda^2` and `lambda^5`
  Poisson values — this calibrates which of the three is numerically most promising, although it proves nothing.

---

## 9. Files

```
numerics/height_packing.c            new: enumerates states, verifies h in Z_{>=1}, cap height statistics
scratch/round_dsh5_height_out.txt    captured output for k = 8,9,10 (seed 7, 6 caps each)
scratch/round_dsh5_alpha_gt_5_2.md   this report
numerics/build/height_packing        local build, not committed
```

`main.tex` untouched; no file outside `research/rate3` modified.
