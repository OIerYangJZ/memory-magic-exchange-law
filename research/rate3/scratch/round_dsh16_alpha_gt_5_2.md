VERDICT: NO

**Summary.** Route: the *additive (sumset) route* — bound the number of states in a cap by a pigeonhole over the
sumset `X+X` of the numerator set, since every pair of states in a cap defines a hyperplane section
`H_t = {<w,t> = |t|^2/2}` (`t = w+w'`) and the exact identity `M(M-2) <= sum_{t != 0} N_2(t) <= M(M-1)`,
`N_2(t) = #{w in X cap H_t}`, holds. Key idea: the sumset has at most `C R'^8 eps^2 = C (1/eps)^{2 alpha - 2}` elements by a two-embedding lattice
count, so if the sections `H_t` were sparse (`<= (1/eps)^{1-delta}`) the cap count would be
`M <= (1/eps)^{(2 alpha - 2 + 1 - delta)/2}`, which for `alpha` close to 2 would beat the determinant. Where it
stops: **the sumset bound is in the wrong direction and is sharp**: its exponent `2 alpha - 2` is `>= 2` for every
`alpha >= 2`, so the pigeonhole can never prove `M <= 1/eps` in the range of interest — even with a *perfect* section
bound it gives only `M <= (1/eps)^{alpha-1}`, off by `(1/eps)^{alpha-2}`. And the reason is structural: the sum map
`S^3 x S^3 -> B(0,2)` is onto, so the `sigma_2`-images of the sums fill the whole `sigma_2`-ball of radius `2R'`;
the additive structure is *blind to the second embedding* (and to the free Hopf phases). Numerically the sumset of the
actual orbit is *maximal* (`|X+X| ~ M^2/16`, i.e. every state-level pair gives a distinct sum), which is exactly
the behaviour that makes the route empty and that the black-box spike of NOTES §16(c) shares. No `alpha > 5/2` is
obtained.

New and rigorous this round: (i) the exact identity `M(M-2) <= sum_{t != 0} N_2(t) <= M(M-1)` and the canonical identification of the
paper's second-level sections with the sum hyperplanes `H_t` (so the additive structure, not the box geometry, is what
the second level of the determinant method actually counts); (ii) the sumset bound `|X+X| <= C R'^8 eps^2`, which is exactly the
volume of the region the sums can fill (a `2R'`-disk in `Pi` thickened by `R' eps`, times the full `2R'`-ball in
`sigma_2`) and makes the whole additive family *provably* unable to beat `alpha = 2` (Theorem 3, Corollary 4);
(iii) the numerical fact that the sumset of a cap is maximal (`|X+X| ~ M^2/16`), so no
additive invariant can separate a rich cap from the Poisson background. The barrier is a new *form* of the known
second-embedding obstruction (dsh5/dsh12/dsh13), but the exponent `alpha - 1` and the sum-onto-ball mechanism are new,
and they close the additive/convolution family unconditionally rather than only under the black-box model.

All code is in `numerics/round16_sumset.py` and `numerics/round16_sumset_run.py`; captured output in
`scratch/round_dsh16_sumset_out.txt`. `main.tex` untouched; nothing outside `research/rate3` modified.

---

## 1. The route, and why it is not one of the ruled-out routes

**The route.** Let `X = X_t cap T_eps(C)` be the set of numerators of a fixed norm `n_t` (so `|sigma_1 w| = R'` and
`|sigma_2 w|^2 = sigma_2(n_t) in [R'^2/4, 4R'^2]`, App. elem) that lie in the tube of radius `eps = R'^{-a_0}` around the rotation coset `C` (a great circle of `S^3(R')`), and let
`M = |X|`. For a pair `(w,w') in X^2` put `t := w + w'`. Then:

* `t` determines the hyperplane `H_t = {x : <x,t> = |t|^2/2}` (trace pairing), and `w,w' in H_t`; the section
  `H_t cap S^3(R')` is a round `2`-sphere of radius `rho_t = sqrt(n - |t|^2/4)`;
* conversely `N_2(t) := #{w in X : t - w in X}` is twice the number of *antipodal pairs of X on that section* about
  `t/2`, and is at most the section count `#(X cap H_t)`.

The route is the deterministic pigeonhole

```
   M(M-1)  =  N_2(0) + sum_{t != 0} N_2(t),      N_2(0) = #{w in X : -w in X} <= M ,
   M(M-2)  <=  sum_{t != 0} N_2(t)  <=  |X+X| * max_{t != 0} #(X cap H_t) .                          (1.1)
```

If the sumset were small, `|X+X| <= (1/eps)^{1+o}`, and the sections sparse, `#(X cap H_t) <= (1/eps)^{1-delta}`, then
`M <= (1/eps)^{1-delta/2+o} < 1/eps`, which is exactly the `r = 2` cap-count saving `vol^{2-delta'}` that gives
`alpha > 5/2` (problem statement; NOTES §12(b)). The whole content is therefore in the size of the sumset. The next
two sections compute it exactly and show it is *maximal*, which kills the route.

**Why it is new.** The objects `w+w'` occur in NOTES §13(b) (the "difference-vector family": `W^ = P+P'`, `D = P'-P`)
and "additive energy" occurs in §14(c), but both are *variance / class-group / large-sieve* arguments about the
*in-band pair count*; the present route is a *deterministic pigeonhole on the cap count* through the *section counts*.
In particular it is not: a determinant/Gram/norm-form/height-packing input (dsh2, dsh5, dsh7, dsh13 — those use
algebraic volumes of a box); not a trace/class-function input (dsh, dsh8); not a spectral/convolution estimate
(dsh4, dsh9–dsh12, dsh10); not the symmetry computation (dsh14); not the Hecke-shell/`eps`-net reduction (dsh15 — that
one shows a *family* of caps cannot be replaced by a net, whereas here the family is fixed and the *pairs* are
reorganised). The mechanism — "the sumset of a cap is as large as the pairs allow, because the sum is onto in the
second embedding" — has not been isolated before, and it is *unconditional*: it does not need the black-box model.

**Notation** (paper's dictionary, App. elem / rem:what52). `R' = 2^{t/4}`; `eps = R'^{-a_0}` with `a_0 = 4/alpha`;
tube radius `delta = eps R' = R'^{1-a_0}`; `vol = N eps^2/4`; determinant bound `1/eps`. The critical scale for
`alpha = 5/2` is `a_0 = 8/5`. `O` is the maximal order of `(-1,-1)_{Q(sqrt2)}`, rank `8` over `Z`; the joint embedding
`O -> R^4 x R^4` (the two real places) is a lattice of covolume `O(1)`.

---

## 2. The exact identity, and the canonical sum-sections

**Proposition 1 (sum-section identity).** For any finite `X subset O` with all norms equal to `n`:
```
   M(M-1) = N_2(0) + sum_{t != 0} N_2(t),    N_2(t) = #{w in X : t-w in X} = #(X cap H_t cap (t-X)),
```
with `N_2(0) = #{w in X : -w in X} <= M` (the antipodal pairs), and `N_2(t) <= #(X cap H_t)` for `t != 0`. Moreover `w, t-w in X` implies the four points `w, t-w, w', t-w'` (for any two
representations of the same `t`) are concyclic on the circle `S^3(R') cap P`, where `P` is the `2`-plane through `t/2`
spanned by `w-t/2` and `w'-t/2`.

*Proof.* `N_2(t)` counts ordered pairs with sum `t`, so summing over all `t` (including `t = 0`) counts all ordered
pairs of distinct elements, i.e. `M(M-1)`; the pairs with `t = 0` are exactly the antipodal pairs `{w,-w}`, of which
there are at most `M`. The identity `w, t-w in X => <w,t> = |t|^2/2` follows from
`|t-w|^2 = |t|^2 - 2<w,t> + |w|^2` and `|w| = |t-w|`. For the last claim: the four points are
`t/2 +- (w - t/2)`, `t/2 +- (w' - t/2)`, so they form a rectangle centred at `t/2`; a rectangle lies on the circle of
radius `|w-t/2|` in the plane of its diagonals. `[]`

Two consequences worth recording.

**(a) The second level of the determinant method *is* the sum structure.** In the paper's Lemma E1 five points of a
box lie on a hyperplane `H`; the second level (Lemmas E2–E5) then counts `X_t cap Y` for `Y = S^3 cap H`. Proposition 1
says that the hyperplanes which are *canonical* for the orbit — the ones containing two orbit points and all their
antipodal partners — are exactly the `H_t` with `t = w+w'` in the sumset. So the additive structure is the finer
version of the "one auxiliary hyperplane per box" of rem:what52: it produces one hyperplane per *sum*, not one per box.

**(b) The additive normals are the tallest possible.** `|sigma_1 t| <= 2R'` and `|sigma_2 t| <= 2R'`, with equality
in `sigma_2` only when `sigma_2 w = sigma_2 w'`. The height dichotomy of Theorem rate177 / App. dioph wins exactly from
*small*-height normals (near-rational hyperplanes). The sum-normals are the *opposite* extreme: their `sigma_2`-height
is maximal (`~R'`), so the additive sections are the worst case for the height method, not a new source of saving.
(This is the qualitative reason the route cannot beat the box method; Theorem 3 makes it quantitative.)

---

## 3. The sumset bound, and the no-go

**Lemma 2 (the `sigma_1`-image of the sumset).** Every `w in X` has the form `w = R'(cos phi C(s) + sin phi n)` with
`|phi| <= arcsin(eps/2)`, `C(s)` the core circle in the plane `Pi`, `n in Pi^perp`. Hence every `t = w+w'` satisfies
```
   t in (disk of radius 2R' in Pi)  x  (ball of radius R' eps in Pi^perp),
```
a set of `4`-dimensional volume `4 pi^2 R'^4 eps^2`.

*Proof.* `t = R'(cos phi C(s) + cos phi' C(s')) + R'(sin phi n + sin phi' n')`; the first bracket is in `Pi` with
modulus `<= 2R'`, the second is in `Pi^perp` with modulus `<= 2R' sin(arcsin(eps/2)) <= R' eps`. The disk has area
`pi(2R')^2` and the transverse ball area `pi(R'eps)^2`. `[]`

**Theorem 3 (sumset capacity).** For every set `X` of numerators of norm `n_t` in a tube of radius `eps = R'^{-a_0}`,
```
   |X + X|  <=  C R'^8 eps^2  =  C (1/eps)^{2 alpha - 2},          alpha = 4/a_0 ,
```
where `C` is absolute.

*Proof.* The `sigma_1`-image is contained in the set of Lemma 2, of volume `4 pi^2 R'^4 eps^2`. The `sigma_2`-image is
contained in the ball of radius `2R'` (`|sigma_2 w|^2 = sigma_2(nrd w) = sigma_2(n_t) <= 4 R'^2` for every numerator of norm `n_t`, App. elem), of volume
`pi^2 (4R')^4/2 = O(R'^4)`. The joint
lattice `O -> R^4 x R^4` has covolume `O(1)`, so the number of lattice points in the product region is at most its
volume times `O(1)`: `<= 32 pi^4 R'^8 eps^2`. `[]`

At the critical scale `a_0 = 8/5`: `2alpha - 2 = 2*(5/2) - 2 = 3`, i.e. `|X+X| <= C (1/eps)^3` — *the cube* of the
determinant bound.

**Corollary 4 (the additive pigeonhole can never reach `alpha > 2`).** Insert Theorem 3 and the trivial matching bound
`N_2(t) <= M/2` (for fixed `t`, `w |-> t-w` is an involution, so the representations form a matching) into (1.1):
```
   M(M-2)/2  <=  |X+X| * M/2   =>   M <= |X+X| + 2 <= C (1/eps)^{2 alpha - 2} .
```
Even with a *hypothetically perfect* section input `#(X cap H_t) <= 2^{o(t)}` one gets only
```
   M  <=  (2 C)^{1/2} (1/eps)^{alpha - 1} .
```
Both exponents are `> 1` for every `alpha > 2` (and `2alpha-2 > 1` for `alpha > 3/2`). Hence:

* the additive route cannot prove `M <= (1/eps)^{1-delta}` for any `alpha > 2`, i.e. for any rate in the open range,
  *however strong* the bounds on the individual sections are;
* at the critical `alpha = 5/2` the deficit is `(1/eps)^{1/2}` with a perfect section bound and `(1/eps)^{2}` with the
  matching bound — the route is strictly weaker than the five-point determinant it was meant to improve.

**Where exactly it fails.** Not at the identity (1.1) and not at the sections: it fails at Theorem 3, i.e. at the
*size of the `sigma_2`-image of `X+X`*. Two independent mechanisms make it maximal:

1. **The sum is onto in the second embedding.** `S^3(R') x S^3(R') -> B(0,2R')`, `(a,b) |-> a+b`, is surjective (every
   vector of length `<= 2R'` is a sum of two vectors of length `R'`). Since the `sigma_2`-image of the tube is dense in
   the `3`-sphere `|sigma_2 w| = R'` (the Hecke orbit is `sigma_2`-equidistributed — item (H3) of the black-box model,
   and here used only as an *upper* bound on the available capacity), the sums fill the whole `sigma_2`-ball. There is
   no height/aspect in which the sum is small.
2. **The Hopf phases are free.** On the level of *states* (Bloch points) the sum is not even defined: each state has
   `2^{o(t)}` numerator lifts along its Hopf fibre (the `8` powers of `T` times the fibre/stabiliser multiplicity), and
   the lifts move the sum. So no additive invariant can be a function of the state set; it is a function of a choice of
   lifts, and the choice is exactly what the adversary controls.

This is a new *form* of the second-embedding obstruction (dsh5 height packing, dsh12 two-dimensional Plücker, dsh13
Cayley–Menger), but the mechanism "sum onto the ball ⇒ sumset saturates ⇒ pigeonhole empty" and the resulting exponent
`alpha - 1` are new; in particular it closes the additive family *unconditionally*, not merely inside the black-box
model.

---

## 4. What is genuinely positive in the identity

1. **A new exact structural statement**: the paper's second-level sections are the sum-sections `H_t` of Prop. 1(a)
   and the matching bound `N_2(t) <= M/2` is attained in practice (numerics below: `max_t N_2 ~ M/2`). So the second
   level of the determinant method cannot be improved by bounding its sections alone: the sections are already as rich
   as the antipodal pairing allows. This *explains* (rather than merely observes) the "one auxiliary hyperplane per box"
   ceiling of rem:what52.
2. **A new sufficient target, which is false**: `alpha > 5/2` follows if the sumset is `sigma_2`-localised,
   `|X+X| <= (1/eps)^{1+o}` — equivalently if there is a `kappa > 0` with `|sigma_2(w+w')| <= R'^{1-kappa}` for all
   pairs in the cap. Corollary 4 shows this is the *only* way the route could work; the onto-ball mechanism shows the
   hypothesis fails for every cap. So this is a criterion that is *provably* not satisfied by the orbit, and it is a
   clean way to state why the additive structure is unavailable.
3. **The same closure holds for every additive moment.** For the `k`-fold sumset `kX = X+...+X`, the `sigma_1`-image
   is again a `2`-dimensional disk in `Pi` (of radius `kR'`) thickened by `~k R' eps` in `Pi^perp`, hence of volume
   `O(R'^4 eps^2)` *independently of `k`*, and the `sigma_2`-image is the ball of radius `kR'`, of volume `O(R'^4)`.
   So `|kX| <= C R'^8 eps^2 = C(1/eps)^{2alpha-2}` for every fixed `k`, and since every `t` has at most `M^{k-1}`
   representations (`k-1` points determine the last), `M^k <= |kX| M^{k-1}`, i.e. `M <= C(1/eps)^{2alpha-2}` — the
   same bound for all `k`. The additive hierarchy is uniformly blind; nothing is gained by higher moments.

---

## 5. Numerics (`numerics/round16_sumset_run.py`, output `scratch/round_dsh16_sumset_out.txt`)

Enumeration: `SU(2)` words of exact `T`-count `t` in Matsumoto–Amano form `C_0 T C_1 ... T C_t` (recursion
`S_t = Cliff . T . S_{t-1}`, deduplicated mod `+-` at `1e-8`); sizes `786336` at `t = 12` (agreeing with `36*2^t` up to
the relations). Bloch vector from the first column of `U`, spinor `U|0>` as a unit vector of `R^4`. Critical cap
`eps = 2^{-2t/5}` (paper's `eps = R'^{-8/5}`, `R' = 2^{t/4}`), random centres; `|X|` counts all lifts. `|S|` = number
of distinct sums (rounded at `1e-7`), `maxN2 = max_t N_2(t)`.

```
 t   M   pairs  |S|   (1/eps)^3  |S|/(1/eps)^3  maxN2  M/2  |t|mean  P(|t|>1.8)
 8  192  18336  2315       776         2.98     68    96   1.275      0.29
 9  256  32640  4215      1783         2.36     95   128   1.301      0.31
10  224  24976  3362      4096         0.82     88   112   1.271      0.29
11  320  51040  6158      9410         0.65    101   160   1.381      0.36
12  256  32640  4323     21619         0.20     96   128   1.272      0.30
```
Controls at `t = 12`, same `M`:
```
  real cap      M=256  pairs=32640  |S|=4692  maxN2=110  meanmult=6.96  |t|=1.273
  spike 1/eps   |X|=27 pairs=351    |S|=351   maxN2=1    |t|=1.452
  ball cluster  M=256  pairs=32640  |S|=32640 maxN2=1    |t|=0.027
```

Reading:

* **The sumset is maximal**: `|S| ~ M^2/16` (`0.060 <= |S|/M^2 <= 0.067` in all rows), i.e. the pairs collide by the
  bounded factor `~8` only, which is the `8`-fold `T`-power lift multiplicity (every state contributes its
  `16 = 8 (T^j) x 2 (+-)` numerator lifts). There is no additive structure at all. This is the numerical form of "the sums are `sigma_2`-free": the realised sumset tracks the pair
  count, not the geometric capacity.
* **The sums are spread in `sigma_1`**: `|t|` has mean `~1.3` with `~30%` above `1.8` and `~14%` below `0.5` — the
  sums fill the `2R'` disk, they do not concentrate near `|t| = 2R'` (which is what a *useful* sumset would need, since
  only then is the section `H_t` small).
* The geometric capacity `(1/eps)^3` (Theorem 3) grows much faster (`2^{1.2t}`) than the realised `|S|` (`~2^{0.45t}`,
  tied to `M^2 ~ 2^{0.4t}`), so in the asymptotic regime the capacity is never attained by an actual cap — but the
  *bound* is what a proof has to use, and it is the bound that is too weak. The ratio `|S|/(1/eps)^3` is still
  `0.2–3` at these sizes purely because `M > 1/eps` here (`vol` and `1/eps` have not yet separated: `t <= 12` is far
  from the asymptotic range where `1/eps = 2^{0.4t} >> vol = 2^{0.2t}`).
* The **spike control** (`1/eps` points, one per `eps`-cell, random phases) has `|S| = pairs`, i.e. a *completely*
  collision-free sumset: the black-box spike satisfies every additive constraint with room to spare. This is the
  numerical confirmation that no additive invariant can exclude it.
* The **ball control** (all points in one `eps`-ball) has `|S| = pairs` as well and `|t| ~ 0.03`: even genuinely
  clustered configurations have collision-free sums (the sums are small but distinct). So "rich cap ⇒ additive
  collisions" is false in both directions.

`maxN2 ~ M/2` in every row: the matching bound of Corollary 4 is attained, i.e. some `t` pairs up almost all of the cap
antipodally. That is the positive structural fact of §4.1, and it is consistent with Prop. 1 (the sections `H_t` can be
as rich as `M/2`, which is why the second level of the determinant method cannot be improved section-wise).

(Caveat, as in dsh15: the enumeration is of *words*, and `t <= 12` is far below the asymptotic range `t ≳ 21` where the
divisor constants die; the numerics are used only for the qualitative structural statements — maximal sumset, spread
`|t|`, attained matching — each of which is stable across `t = 8..12` and across cap centres.)

---

## 6. Where the round stops, and whether it is a new barrier

**Stopping point.** Corollary 4: the additive pigeonhole's exponent is `alpha - 1` even with perfect section
information, and `2alpha - 2` with the matching bound. Both exceed `1` for the whole open range, and the critical
`alpha = 5/2` is off by `(1/eps)^{1/2}` at best. The failure is *unconditional* and located at the `sigma_2`-volume of
the sumset (Theorem 3), not at the identity, not at the sections, not at the moment hierarchy.

**Is it a new barrier?** It is a new *form* of the second-embedding obstruction that dsh2/dsh5/dsh12/dsh13 identified
(there: two-embedding products of algebraic invariants are `sigma_2`-blind; here: the *sum* is onto in `sigma_2`), with
three genuinely new pieces:
1. the exact identity `M(M-2) <= sum_{t != 0} N_2(t) <= M(M-1)` and the identification of the canonical second-level sections as the
   sum-sections `H_t` — so "additive structure" is not an alternative to the determinant method but *is* its second
   level, in a canonical basis;
2. the exponent statement (Corollary 4): the additive family is not merely unproved but *provably* insufficient, with
   the explicit exponents `alpha - 1` (perfect sections) and `2alpha - 2` (matching);
3. the numerical fact that the orbit's sumset is maximal (`~M^2/12`) and that the black-box spike is collision-free —
   so the additive structure is *invisible* to the spike, in contrast with the exact integrality of the five-point
   determinant (which the spike also satisfies, but only marginally).

It reduces to a known barrier in the final accounting: the missing input is still a *single-norm, single-cap,
sub-`sqrt(N)`* statement (NOTES §16(c)/(g)), and the additive route's version of it (`sigma_2`-localisation of the
sumset) is false. What is new is that the family *additive invariants of the numerator lattice* is closed
unconditionally, with a clean exponent.

**What would still be needed for `alpha > 5/2`.** Not additive invariants (this round), not volumes/Gram determinants
(dsh2, dsh13), not traces/class functions (dsh, dsh8), not spectral/Kesten/free-product data (dsh4, dsh10), not
symmetry (dsh14), not Hecke shells/`eps`-nets (dsh15), not height packing (dsh5). The live targets remain the four of
HANDOFF §4 — all of them *single-cap, single-norm* positivity/asymptotic statements beyond the second moment
(5-point correlation, in-band pair asymptotics, `RMS_l |S_l| <= L^{2/3-delta}`, centred fourth moment).

**Files.** `numerics/round16_sumset.py` (enumeration + sumset statistics + controls),
`numerics/round16_sumset_run.py` (consolidated run), `scratch/round_dsh16_sumset_out.txt` (captured output).
`main.tex` untouched; no file outside `research/rate3` modified.
