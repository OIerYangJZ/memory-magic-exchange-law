# dsh round 2: the 5/2 edge as norm-form saturation of the five-point determinant (2026-10-03)

**Sub-goal (chosen).** Round 1 killed the Hecke-trace / integrality route and left, as the natural successor,
a genuinely local input: a single-cap moment statement, or an improvement of the determinant method itself
at the critical scale by the extra algebraic structure of the second embedding / quaternion norm form.
This round tests the second option in its sharpest form:

> At the critical scale `ε = 2^{-2t/5}`, the five-point determinant `D` of Lemma E1 is an element of
> `(1/16)Z[√2]`, so a nonzero `D` has `|N(D)| ≥ 2^{-8}` while the two-embedding product bound is `≤ 1`.
> Can the Gram determinant `D²` and the norm form `nrd(w) = n_t` give a stronger integrality threshold
> that forces `D = 0` at the critical ε-cube — and hence `N_c ≤ ε^{-1-δ}`, i.e. `α > 5/2`?

**Verdict: no.** The Gram determinant does give a stronger threshold: `|N(D)| ≥ 1/16` instead of `2^{-8}`
(Proposition 1, rigorous). But at the critical scale the product bound is exactly `1`, so the improvement is a
constant factor `16`, not a power. In the exponent it changes the box condition from `3b+2a > 8 + 8/log₂R'` to
`3b+2a > 8 + 4/log₂R'`; the resulting rate is still `5/2 − O(1/log R')`, not `5/2 + δ`. The second embedding
cannot improve the `σ₂` bound `R'^4`. Numerically, five words in the same fibre ε-arc have `D = 0` to machine
precision (the hyperplane lemma is sharp), while five words spread over a generic critical cap have `|D|` at the
volume scale, `10³`–`10⁶` times the integrality threshold. The 5-point correlation (⇒ 13/5) is governed by
these cross-arc tuples, on which the determinant method is silent. **No value of α > 5/2 is obtained.**

All code is in `numerics/det_saturation.py` (new) plus the round-1 scripts. `main.tex` untouched.

---

## 1. Setup and the exact five-point determinant at the critical scale

Notation as in `main.tex` App. E: `O` is the maximal order of `(-1,-1)_{Q(√2)}`, `w ∈ O` a numerator with
`nrd(w) = n_t`, `#X_t = 2^t` the number of words, `R' := √σ₁(n_t) = 2^{t/4}` (t even), `σ₁, σ₂` the two real embeddings, and
`⟨x,y⟩ = ½ trd(x ȳ) ∈ ½ O_K` the trace pairing. A Clifford+T state of T-count t is `σ₁w/|σ₁w| ∈ S³`; a
cap of radius `ε` on `S²` is a tube of radius `ε` around a great circle `C ⊂ S³`. At the critical scale

```
   ε = 2^{-2t/5} = R'^{-8/5},      vol := #X_t · ε² = 2^{t/5},      ε^{-1} = vol² = 2^{2t/5},
```

Five points `w₀,…,w₄` in a box of core length `λ R'` and transverse size `ρ R'` give the four differences
`v_i = w_i − w₀` and the determinant

```
   D := det(v₁,v₂,v₃,v₄) ∈ (1/16) Z[√2].
```

Lemma E1 bounds `|σ₁D| ≤ C λ³ρ²R'^4` and `|σ₂D| ≤ C R'^4`. At the critical *isotropic* box
`λ = ρ = ε` (i.e. `a = b = 8/5` in the App. E exponents; the physical core length `λR'` and transverse size `ρR'` are both `εR'`) one has

```
   λ³ρ²R'^4 = ε³ · ε² · R'^4 = ε⁵R'^4 = R'^{-8+4} = R'^{-4} = 2^{-t},
   σ₂-bound = R'^4 = 2^t,
   product  = 1.
```

The naive integrality threshold is `2^{-8}`, so the product bound `1` is 256 times larger: a nonzero `D` is
algebraically allowed, and the five points need not be coplanar. This is the exact sense in which `5/2` is the
limit of the determinant method: the boxes have shrunk to ε-cubes and the determinant is marginal.

---

## 2. Proposition 1 (Gram determinant threshold): `|N(D)| ≥ 1/16`

**Proposition.** Let `w₀,…,w₄ ∈ O` and `D = det(w₁−w₀,…,w₄−w₀)`. If `D ≠ 0`, then

```
   |N_{K/Q}(D)| = |σ₁(D) σ₂(D)| ≥ 1/16.
```

*Proof.* Let `v_i = w_i − w₀` and `G_{ij} := ⟨v_i,v_j⟩ = ½ trd(v_i \bar v_j)`. Since `v_i ∈ O`, the paper's
Lemma F1 gives `G_{ij} ∈ ½ O_K`. By Cauchy–Binet, `D² = det(G)`. A 4×4 determinant with entries in `½ O_K`
lies in `(½)^4 O_K = (1/16)O_K`. Hence `D² = (a + b√2)/16` with `a,b ∈ Z`, and if `D² ≠ 0` then
`|N(D²)| = |a² − 2b²|/256 ≥ 1/256`. Since `N(D²) = N(D)²`, `|N(D)| ≥ 1/16`. ∎

**Remark (sharpness).** The algebraic bound is sharp: the element `D = 1/4` of `(1/16)O_K` has `D² = 1/16` and
`|N(D)| = 1/16`, so no larger threshold follows from the Gram determinant alone.

**What it does and does not give.** In Lemma E1 the condition for forcing `D = 0` becomes
`λ³ρ²R'^8 < 1/16` instead of `< 2^{-8}`, i.e.

```
   3b + 2a > 8 + 4/log₂R'      (new)      instead of      3b + 2a > 8 + 8/log₂R'   (paper).
```

This is a strict improvement of the *additive* `O(1/log)` term, but the leading exponent is still `8/5`.
At the critical isotropic box `3b+2a = 8` exactly, and the product is `1 > 1/16`: the proposition does not
force vanishing there. The method's exponent is `E = 8/5 + O(1/log R')`, and the rate is
`α = 4/E = 5/2 − O(1/log R') < 5/2`. **The factor 16 is not a power saving and does not yield α > 5/2.**

This is the first place the route stops. It is not a new barrier: it is the same `5/2` edge with the
integrality constant improved by `16`.

---

## 3. The second embedding cannot improve the `σ₂` bound

The only way the factor 16 could become a power is if `|σ₂D|` were smaller than `R'^4` by a power. It is not.
The `σ₂` coordinates of the five points are on the sphere of radius `R'' ≈ R'`, and the `σ₁` cap imposes no
condition on them; the map `w ↦ σ₂w` is a lattice isometry onto a 4-dimensional ball of radius `R'`. Five
generic `σ₂` points span a 4-simplex of volume `≍ R'^4`, so the bound `|σ₂D| ≤ C R'^4` is sharp. There is no
relation between `σ₁D` and `σ₂D` beyond the product formula `N(D) = σ₁D · σ₂D`; the norm form
`nrd(w) = n_t` is exactly the statement that both spheres have the fixed radii `R'` and `R''`, which is already
used. A second embedding does not give a second tube.

The same conclusion holds for the six-point / `R⁸` determinant: in `σ₁` the five difference vectors lie in a
3-dimensional tube (rank ≤ 3), in `σ₂` in `R⁴` (rank ≤ 4); the sum Gram matrix has five eigenvalues `≍ R'^2`
and no small determinant. The `R⁸` 5-volume is `≍ R'^5`, far above any integrality threshold. (This is the
`Plücker for six points` / Cayley–Menger dead end already recorded in HANDOFF §5, reached here from the
norm-form side.)

---

## 4. Numerical test: where the determinant is zero and where it is not

`numerics/det_saturation.py` lifts each word's rotation `R(W)` to a unit quaternion `q` (`w = √n_t q`, so
`D_w = n_t² det(q_i−q₀) = 2^t det_q`), and computes the determinant of five words in two regimes:

* **(A) same fibre ε-arc:** all five core parameters `s = atan2(q₃,q₀)` in an interval of length `ε`;
* **(B) whole generic critical cap:** the five states within `ε` of a random centre `x ∈ S²`.

Output (t = 10, 12; `thr = 2^{-t}/16` is the Proposition 1 threshold in `w`-coordinates, `vol = 2^{t/5}`):

```
t   N       eps      vol    1/eps   regime        cap  d_q median   d_q max    D_w median   D_w max    thr=2^-t/16   vol=2^(t/5)
10   84552  0.06250    330.3    16.0  same-arc        73  0.000e+00  0.000e+00  0.000e+00  0.000e+00  6.104e-05  4.000e+00
   generic         124  4.201e-05  1.699e-03  4.302e-02  1.740e+00  6.104e-05  4.000e+00
   generic          68  2.102e-04  3.587e-03  2.153e-01  3.673e+00  6.104e-05  4.000e+00
   generic          64  1.861e-04  3.351e-03  1.906e-01  3.431e+00  6.104e-05  4.000e+00
12   396456  0.03590    510.9    27.9  same-arc       181  1.472e-44  2.208e-43  6.029e-41  9.044e-40  1.526e-05  5.278e+00
   generic         164  6.736e-05  1.069e-03  2.759e-01  4.377e+00  1.526e-05  5.278e+00
   generic         104  5.297e-05  9.166e-04  2.170e-01  3.754e+00  1.526e-05  5.278e+00
   generic          64  1.044e-04  7.440e-04  4.275e-01  3.047e+00  1.526e-05  5.278e+00
```

(The `cap` column is the largest same-arc bin in the same-arc rows and the cap count in the generic rows.)
Two readings.

1. **Same-arc: `D = 0` to machine precision.** This is Lemma E1 doing its job: inside one ε-cube the points
   are forced onto a hyperplane. (The residual `10^{-40}` at t = 12 is double-precision noise; the true value
   is zero by the determinant bound `2^{-t} < 2^{-8}`.)
2. **Cross-arc: `|D_w|` is at the volume scale, not at the threshold.** The medians are `10^{-2}`–`10^{-1}` and
   the maxima `1`–`4`, against a threshold `10^{-5}`; the ratio is `10³`–`10⁵`. The determinant is not small
   enough for integrality to force it to vanish, and the five points are genuinely affinely independent in `R⁴`.

Thus the determinant method is sharp *inside* a fibre arc and silent *across* arcs. The 5-point correlation
`Σ_c N_c⁵` (which would give 13/5) is a sum over five-tuples in a cap, i.e. overwhelmingly over cross-arc
tuples; the same-arc part is already bounded by `2^{6t/5+o}` (NOTES §16(f)), while the target is `2^{9t/5+o}`.
The cross-arc part is exactly where the numerical determinant sits at the volume scale, `vol` times the
integrality threshold. This is the precise form of the `5/2` barrier in the determinant language.

---

## 5. Where the route stops, and whether it is a new barrier

The route stops at the **cross-arc saturation**: at the critical ε-cube the archimedean 4-volume is
`2^{-t}`, the integrality threshold is `2^{-t}/16`, and the cross-arc 4-volume is `2^{t/5} = vol`; the
determinant method cannot distinguish a cross-arc 5-tuple from a generic one. The Gram determinant improves the
constant `16` but not the exponent. To get `α > 5/2` one needs a power-saving bound on the number of
cross-arc 5-tuples, i.e. precisely the 5-point correlation upper bound (or another genuinely global
single-cap statement). The failure is a **sharpening of the known barrier of NOTES §16(f)**, not a new open
problem: the same-arc determinant is zero, the cross-arc one is at the volume scale, and no local norm-form
constraint sees the difference.

This is consistent with the black-box model of NOTES §16(c): the determinant data (including the improved
Gram threshold) is one of the inputs satisfied by the `vol²` spike configuration, so it cannot kill the spike.
The new information of this round is negative and precise: the last purely algebraic strengthening of the
determinant method (the Gram determinant of the four differences) is exhausted at a factor `16`, four orders
of magnitude below the actual cross-arc determinants in the tested range.

---

## 6. Re-check of round 1: the shell identity `f₁*f₁`

Independently re-run (`numerics/test_conv.py`, exact enumeration of all 72² = 5184 products of T-count-1
words, zero unknown products):

```
f_1 * f_1 : total pairs 5184 ; classes {0: {72: 24}, 2: {24: 144}} ; unknown 0
f_1 * f_2 : total pairs 10368 ; classes {3: {24: 288}, 1: {48: 72}} ; unknown 0
f_1 * f_3 : total pairs 20736 ; classes {2: {48: 144}, 4: {24: 576}} ; unknown 0
```

So, exactly:

```
   f₁ * f₁ = 72 f₀ + 24 f₂,        f₁ * f_t = 48 f_{t−1} + 24 f_{t+1}   (t ≥ 2).
```

The `t = 1` shell identity in `research/conditional3/NOTES_moments.md` (Theorem S, line
`1_{Γ1} * 1_{Γj} = 24·1_{Γj+1} + 48·1_{Γj−1}`) would give `48 f₀ + 24 f₂`, whose total mass is
`48·24 + 24·144 = 4608 ≠ 5184 = 72²`; it is therefore wrong at `j = 1` and must read `72 f₀ + 24 f₂`.
**Confirmed: round 1's correction is right.**

What is *not* affected: the operator-level identity. With `S_t = Σ_{s≤t} f_s` and `S_0 = 24Π_C`,

```
   S₁² = 24 S₁ + 24 S₂ + 48 S₀      (both sides = 96 f₀ + 48 f₁ + 24 f₂),
   S₁S_t = 24 S_t + 48 S_{t−1} + 24 S_{t+1}   (t ≥ 2),
```

so the notes' operator recursion `S₁² = 24S₂ + 48S₀` is correct; only the shell-level `t = 1` line is wrong,
and the difference is absorbed by the lower-order `24S₁` term. The commutation / polynomial-in-`S₁` conclusion
of Theorem S is unaffected.

**Two further corrections found while re-checking the spectral data (they do not revive the Hecke route, but
they correct the record).**

1. *The "non-tempered" claim is an artefact.* `hecke_spectral2.py` diagonalises `Qᵀ M Q` after replacing it by
   its symmetric part `(A+Aᵀ)/2`. `M = ρ_j(T)` is unitary but does not preserve `V_j^C`, so the compression
   `Π_C M Π_C` is not self-adjoint in the coefficient basis and the symmetrisation changes the spectrum. The
   *unsymmetrised* `Qᵀ M Q` has real eigenvalues (verified against the generalised eigenproblem
   `QᵀGMQ v = λ QᵀGQ v`, `G` the L² Gram matrix, for `j ≤ 36`; at `j = 48` the monomial Gram matrix is too
   ill-conditioned). Those eigenvalues are `≤ 0.912` (the generalised eigenproblem gives `≤ 0.922` for
   `j ≤ 36`), below `2√2/3 = 0.9428`, i.e. they satisfy
   the Ramanujan bound. The values `0.955, 0.981, 0.994` in round 1 are the symmetrised ones and are not the
   compression's spectrum. So `S_t` is not shown to be non-tempered; the correct reading is consistent with
   `S_1^{sh}` being the level-`P` Hecke operator up to the normalization `|U| = 24` (which it is, since `Γ₁ = U T U` is one Hecke double coset).
2. *The local weights `|F(ẑ)|²` of round 1 are not reliable.* The monomial basis `x^a y^b z^c` is not
   L²-orthonormal (mixed monomials have nonzero inner products), and the evaluation vector used is the one for
   an orthonormal basis. The weight sum computed in round 1 exceeds the exact reproducing kernel
   `K_j(ẑ,ẑ) = (2j+1)/(96π)[4+4(−1)^j+16P_j(0)]` by a degree-dependent factor (4 to 13 for j <= 24); the individual weights and
   their correlation with the eigenvalues should be recomputed in an L²-orthonormal basis before being used.
   The *trace* values and the `2^{Θ(j)}` denominator are correct: they agree with
   `Tr_{V_j^C} S_1^{sh} = 3 Σ_{C∈O} χ_j(CT)` (e.g. `j = 10: 45/2`, `j = 12: 147/4`, `j = 16: −21/16`), so
   Proposition 3's integrality conclusion (trace not integral, denominator `2^{Θ(j)}`) stands.

Net: round 1's main negative conclusion — the Hecke-trace / integrality input does not reach a single cap, and
the trace functionals are blind to the local weights — is unchanged. Only the spectral evidence for
"non-temperedness" and the weight distribution is withdrawn.

---

## 7. Files, reproduction, and what would be needed instead

```
numerics/det_saturation.py       new: quaternion lift, same-arc and generic-cap 5-point determinants
numerics/det_saturation_out.txt  output table reproduced in §4
numerics/test_conv.py            exact shell identity, re-run in §6 (< 1 s)
```

Run time: `det_saturation.py` for `t = 10, 12` is under 2 minutes on one core; `test_conv.py` < 1 s.

What a proof of `α > 5/2` still needs, in the language of this round: a power-saving bound on the number of
cross-arc 5-tuples in a critical cap, i.e. a 5-point correlation upper bound `Σ_c N_c⁵ ≤ 2^{o} ε^{-2} vol⁵`
(⇒ 13/5), or one of the equivalent single-cap statements of NOTES §14/§16. The determinant method's local
algebra is exhausted at the factor `16`; the missing input is global, not a norm-form congruence.
