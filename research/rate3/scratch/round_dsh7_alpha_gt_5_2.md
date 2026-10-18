VERDICT: NO

**Summary (route, key idea, where it stops).** This round attacks the *five-point correlation* (the sufficient
target that would give `13/5`) through its **metric formulation**, and tests the one arithmetic input that the
determinant method does not use: the *integrality of the Gram matrix entries*. Key idea: five states
`psi_i = (u_i,t_i)` of the orbit in a common `eps`-cap are exactly a `5 x 5` Hermitian matrix
`G_ij = <psi_i,psi_j> = u_i \bar u_j + t_i \bar t_j` with **entries in `Z[zeta_8]`**, diagonal `= n`, rank `2`, and
all ten off-diagonal *moduli* `>= n(1-O(eps^2))`; and the Pluecker coordinates are exactly the pairwise Bloch
distances, `|s1 Delta_ij|^2 = n^2 |z_i-z_j|^2/4`. So the whole five-point problem is a **modulus-only** condition on
a low-rank algebraic-integer Gram matrix, and the phases of `G` are the free fibre coordinates. The attempt was to
convert the integrality of the `G_ij` (a resource strictly larger than the monomial determinant) into a count.
**Where it stops:** with `|sigma2 Delta| <= 2n` the integrality of `Delta_ij` is *Liouville strength*: it gives only
`|z_i-z_j| >= 1/n^2`, hence a cap packing bound `n^{12/5} = vol^6`, four powers of `vol` above the determinant bound
`vol^2 = n^{4/5}`; and every other arithmetic constraint on `G` is *automatic* (it is a ring identity). The only
non-automatic arithmetic input in the metric data is the **vanishing order** of the monomial determinant as a
function of the arc parameter, which is precisely the determinant method, and the paper's Proposition `dense` shows
that this is saturated at `5/2`. Numerics verify the identity to machine precision, the exact Clifford-slab formula,
the volume law (`mean N_c = 131.2` against `vol/4 = 128` at `k = 10`) and the Liouville gap. No `alpha > 5/2` is
obtained. The failure is *not* a new open problem: it is a sharpening of NOTES §16(f)/(g) — the five-point
criterion is a metric statement, and the arithmetic of the metric data is either Liouville or the saturated
vanishing order; the missing input is exactly the non-metric fibre-phase statistic, i.e. `S_l` beyond the square
root.

---

## 0. The route, and why it is not a ruled-out one

**The route.** NOTES §15(b)/§16(f) reduce `alpha > 5/2` to a 5-point correlation upper bound for states in
`eps`-caps. dsh2 attacked the *five-point determinant* (a `5 x 5` determinant of quadratic monomials) and its
Gram/norm-form strengthenings; dsh5 attacked the *second-embedding heights* as a packing input. Both are
"separation/vanishing" arguments. This round asks a different question:

> Five states in a cap *are* a rank-2 Gram matrix with algebraic-integer entries and diagonal exactly `n`.
> The **integrality of the entries** `G_ij in Z[zeta_8]` (not just the determinant of monomials) is an arithmetic
> input that no previous round used. Can it bound the number of 5-tuples in a cap?

Why this is not one of the ruled-out routes: it uses neither the Hecke trace (dsh round 1), nor a determinant of
5-tuples or its Gram/norm-form version (dsh2), nor the second-embedding height as a packing hypothesis (dsh5), nor
any separation/Liouville statement *alone*. The objects are the individual Gram entries together with the exact
rank-2 relations among them. The answer is a clean dichotomy (Propositions 3–4): the entrywise arithmetic is either
automatic or Liouville, and the only surviving resource is the vanishing order, i.e. the method already exhausted.

**Setting (consistent with dsh2/dsh5).** `K = Q(sqrt2)`, `z = zeta_8`, `O = Z[z] + Z[z] j` the maximal order of
`(-1,-1)_K`; states are `psi = (u,t) in Z[z]^2` with `nrd psi = |u|^2+|t|^2 = n_t` in both embeddings, where
`|x|^2 = x \bar x in Z[sqrt2]` and `sigma_1, sigma_2` are the two embeddings of `Z[sqrt2]`. Write `n := n_t`,
`R' := n^{1/2}`, `N := #X_n`. Numerically `N = 32 n^2 - 48` for `k = 8,9,10,11` (see §7), so
`N = Theta(R'^4)` and `sqrt(N) = Theta(R'^2)`. At the critical scale `eps = R'^{-a_0}`, `a_0 = 4/alpha`; at
`alpha = 5/2`, `a_0 = 8/5`, so `eps = n^{-4/5}`, the cell count is `1/eps = n^{4/5} = Theta(vol^2)` (with the notes'
convention `vol := N eps^2 = 32 n^{2/5}`), and the determinant/one-word-per-cell bound is `1/eps`. The geometric
mean number of states in a cap of angular radius `eps` is `N eps^2/4 = vol/4`.

---

## 1. Proposition 1 (the Pluecker coordinates *are* the pairwise Bloch distances)

For two states `psi = (u,t)`, `psi' = (u',t')` put `Delta := u t' - u' t in Z[z]` and let
`z = (2 u \bar t, |u|^2-|t|^2)/n` be the Bloch vector (a unit vector in `R^3`, after applying either embedding).

```
   |sigma_1 Delta|^2  =  n^2 |z - z'|^2 / 4 ,          |Delta|^2 = n^2 - |<psi,psi'>|^2 .          (1.1)
```

*Proof.* Lagrange's identity gives
`|u t' - u' t|^2 = (|u|^2+|t|^2)(|u'|^2+|t'|^2) - |u \bar u' + t \bar t'|^2 = n^2 - |<psi,psi'>|^2`, and
`2|<psi,psi'>|^2/n^2 = 1 + z·z'`, i.e. `n^2 - |<psi,psi'>|^2 = n^2(1-z·z')/2 = n^2|z-z'|^2/4`. ∎

**Consequence 1.1.** The entire five-point determinant family — the K-determinant of Lemma E1 of `main.tex`, the
Gram determinant of dsh2, the quaternion norm form, the heights of dsh5 — is a function of the ten pairwise Bloch
distances of the five points (the 5-point configuration up to a unitary *is* its Gram matrix). Hence the five-point
criterion is a **metric** statement about the orbit; "cross-arc tuples are invisible to the determinant" (NOTES
§16(f)) has the exact form: two configurations with the same ten distances are indistinguishable, and the fibre
phases are not among the ten distances.

**Consequence 1.2.** The cap condition is *modulus-only*: `psi_1,...,psi_M` in a common `eps`-cap means
`|z_i-z_j| <= 2 eps` for all pairs, i.e.

```
   |G_ij|  >=  n (1 - eps^2)        for all i != j ,        G_ij := <psi_i,psi_j> in Z[z] , G_ii = n .   (1.2)
```

Nothing is required of the arguments `arg G_ij`; those are the fibre-phase differences `theta_i - theta_j`.

---

## 2. Proposition 2 (exact rank-2 structure; the triple products are determined by the moduli)

Let `G` be the `M x M` Gram matrix of `M` states. Then

```
   G = Psi Psi^* ,   Psi in Z[z]^{2 x M},   rank G <= 2 ,   G_ii = n ,
   G_ij G_kl = G_ik G_jl - G_il G_jk                    (Pluecker relations, exact) ,              (2.1)
   det G_{ijl} = n^3 + 2 Re(G_ij G_jl G_li) - n(|G_ij|^2+|G_jl|^2+|G_li|^2) = 0   (3 x 3 minors) ,  (2.2)
   sum_{i<j} |Delta_ij|^2 = det G = (sum_i |u_i|^2)(sum_j |t_j|^2) - |sum_i u_i \bar t_i|^2 .     (2.3)
```

All three are identities in `Z[sqrt2]` (resp. `Z[z]`); they hold automatically for any set of states.

**Consequence 2.1 (the cap fixes the moduli, the fibre is free).** By (2.2), the *triple product*
`P_ijl := G_ij G_jl G_li` has real part `Re P_ijl = (n(|G_ij|^2+|G_jl|^2+|G_li|^2) - n^3)/2` and modulus
`|P_ijl| = |G_ij||G_jl||G_li|`, both functions of the moduli alone; hence `P_ijl` is determined by the three moduli
up to complex conjugation, i.e. the **Pancharatnam phase / solid angle of every triple is a function of the
moduli** (this is the exact content of the `3 x 3` minor). What the cap does *not* fix are the individual
`arg G_ij`: the map from the `M` fibre phases to the phases of `G` has the one-dimensional kernel of a common
rotation, so `M-1` phase parameters are free. Those `M-1` parameters are exactly the fibre-cell coordinates of the
`M` states.

**Consequence 2.2 (why this is the right formulation of the 5-point criterion).** `sum_c N_c^5` counts 5-tuples with
all ten distances `<= 2 eps`. By Prop. 1 this is a modulus condition on a rank-2 `5 x 5` Gram matrix with entries in
`Z[z]`; by Prop. 2 the arithmetic of that matrix is (i) the ring structure of `Z[z]` (automatic), (ii) the
*vanishing orders* of the monomial determinants as the configuration degenerates, and (iii) the *norms* of the
entries `Delta_ij` (Liouville). Propositions 3–4 below show that (i) gives nothing, (iii) gives `vol^6`, and
(ii) is the determinant method.

---

## 3. Proposition 3 (the entrywise arithmetic is Liouville strength)

Let `psi != psi'` be two distinct states (distinct modulo phase). Then `Delta = u t' - u' t != 0`, and

```
   |N_{Q(z)/Q}(Delta)| = |sigma_1 Delta|^2 |sigma_2 Delta|^2  >=  1 ,
   |sigma_2 Delta| <= |sigma_2 u||sigma_2 t'| + |sigma_2 u'||sigma_2 t| <= 2 n ,
   =>   |sigma_1 Delta| >= 1/(2n)   and, by (1.1),   |z - z'| >= 1/n^2 .                            (3.1)
```

*Proof.* `Delta` is a nonzero algebraic integer of `Z[z]`, so its norm is a nonzero rational integer; the
`sigma_2`-bound is Cauchy–Schwarz on the two summands with `|sigma_2 u|^2+|sigma_2 t|^2 = n`. ∎

**Consequence 3.1 (the packing ceiling of the metric arithmetic).** In a cap of angular radius `eps` all pairwise
distances are `<= 2 eps`, and (3.1) says they are `>= 1/n^2`. A `2`-dimensional packing on `S^2` gives

```
   N_c  <=  C (2 eps / (1/n^2))^2  =  C eps^2 n^4  =  C n^{12/5}  =  C vol^6 .                     (3.2)
```

At the critical scale `vol = n^{2/5}` and the determinant bound is `vol^2 = n^{4/5}`; (3.2) is `vol^4` times
*worse*. The arithmetic separation of the Pluecker coordinates is a factor

```
   eps / (1/n^2)  =  n^{2-4/5}  =  n^{6/5}  =  vol^3
```

below the cap scale. So **no argument that extracts only the norms of the `Delta_ij` can see the cap at all**; the
Liouville gap is the quantitative form of "each circle `C_W` carries `<= 2^{o}` states" (NOTES §14(c)).

*On sharpness.* (3.1) is what the norm alone gives and cannot be improved without using more than the norm; the
numerics in §7 find random pairs at `|sigma_1 Delta| ~ 6-12` for `k = 8-10`, i.e. far above `1/(2n)`, but the
relevant regime (pairs inside a cap) allows all the way down to `n eps/2` and the floor is `1/(2n)`.

---

## 4. Proposition 4 (what is *not* automatic: only the vanishing order)

For a set of states all the constraints (2.1)–(2.3) are *identities*, and the entries `G_ij`, the moduli
`|G_ij|^2` (which satisfy `n^2 - |G_ij|^2 = |Delta_ij|^2 in Z[sqrt2]`) and the triple products `P_ijl` are
automatically algebraic integers of `Z[z]`. Hence the metric data carries **no arithmetic constraint beyond**
(a) the Liouville bounds (3.1) on the moduli of the `Delta_ij`, and (b) the *order of vanishing* of a determinant of
monomials in the five states as a function of the arc parameter.

(b) is exactly the input of the determinant method: Lemma E1 of `main.tex` (and its five-point form) says that the
`5 x 5` determinant of the quadratic monomials of five frames in one `eps`-cap and in a common fibre `eps`-arc is
`O(2^{-t})` in `sigma_1` against `O(2^t)` in `sigma_2`, and integrality forces either `0` or a lower bound. The
paper's Proposition `dense` (see `main.tex`, l.282) shows this resource is **saturated at `alpha = 5/2`**: a tube
with words of `T`-count `(5/2+o(1))L` at gaps of at most `2^{o(L)}` grid steps would make `5/2` sharp, and the
five-point determinant forces the points of a `delta`-cube onto a hyperplane exactly when `a_0 > 8/5`.
So (b) cannot be pushed further with one auxiliary hyperplane per box, and the higher-degree auxiliary forms are
worse than the determinant for `a_0 < 5/2` (NOTES §3(d), §9).

**The single inequality that fails.** A bound on `sum_c N_c^5` needs, for each 5-tuple in a cap, either a
*separation* statement (Prop. 3: gives `vol^6`) or a *vanishing-order* statement (b: gives `vol^2`, saturated).
There is no third arithmetic resource in the metric data, and the modulus condition (1.2) leaves `M-1` fibre phases
free (Consequence 2.1), which is exactly the information that the cap cannot constrain.

---

## 5. Proposition 5 (the multi-scale slab refinement of the height bound gives exactly dsh5's exponent)

The second, independent check of the round is what the *height / product-formula* input can do when the covering is
allowed to be anisotropic (slabs along the fibre instead of balls). dsh5 covered the tube by balls and optimized; the
natural refinement is to use slabs, which exploit the one-dimensional core. It gives **nothing new**, and the reason
is instructive.

**Proposition 5.** Let `T` be the `delta`-neighbourhood of a great circle of `S^3_{R'}` (the preimage of a Bloch cap
of angular radius `eps = delta/R'`), and let `X` be a set of numerators on `S^3_{R'}` with the product-formula
property `h(x-y) = |sigma_1(x-y)|^2 |sigma_2(x-y)|^2 >= c_0 > 0` for all `x != y` (dsh5, Theorem 1). Then

```
   #(X cap T)  <=  C min_{0<L<=2 pi R'} (R'/L + 1)(1 + R'(L+2 delta))^3
               =  C R'^4 delta^2     (attained at L = Theta(delta))
               =  C R'^{6-2a_0}  =  C vol * R'^2 ,                                                (5.1)
```

which is *exactly* dsh5's covering bound (3.1)/(3.3).

*Proof.* Cover the core circle (length `2 pi R'`) by `<= 2 pi R'/L + 1` arcs of length `L`; let `S` be the part of
`T` over one arc. Then `diam_{sigma_1} S <= L + 2 delta`, so by the product formula every pair in `S` has
`|sigma_2(x-y)| >= sqrt(c_0)/(L+2delta)`; packing on the three-dimensional `sigma_2`-sphere of radius `R'` gives
`#(X cap S) <= C(1+R'(L+2delta))^3`. Summing over the slabs gives the first line of (5.1). For `L <= delta` the
factor `(1+R'(L+2delta))^3` is `(1+2R'delta)^3` and the bound is decreasing in `L`; for `L >= delta` it is
`(R'L)^3`-dominated and the bound is increasing. So the minimum is at `L = Theta(delta)` and equals
`C (R'/delta)(1+2R'delta)^3 = C R'^4 delta^2` up to the constant `(1+2R'delta)^3/(2R'delta)^3 <= C`. ∎

**Why this is not `sqrt(N)`.** A slab shorter than the tube thickness `delta` has `sigma_1`-diameter `delta`, not
`L`, so its packing bound is `(R'delta)^3` and there are `R'/L` of them: shrinking `L` below `delta` *increases* the
number of slabs without shrinking the balls. The optimum `L = Theta(delta)` is therefore the same as dsh5's
ball covering. The fibre direction is *not* usable by height/packing information. Consequently the product formula
alone yields `R'^{6-2a_0}`: at the critical scale `R'^{2.8} = vol^{7/2}`, against `vol^2 = R'^{1.6}` for the
determinant and `vol = R'^{0.8}` for the truth. In rate units (`2^{tau/alpha} = R'^{4/alpha} = R'^{a_0}`), a cap
bound `R'^e` gives `alpha = 4/e`; the height route gives `alpha = 4/(6-2a_0)`, which at the
critical `a_0 = 8/5` is `1.43` and which is `< 2` for every `a_0 < 2`, so it never reaches even the spectral rate
`2`. Thus the height route is strictly dominated by the determinant, confirming
dsh5 from the slab side: with the optimal (unattainable) height information dsh5's ceiling is `vol^2`, and the
unconditional slab/ball optimum is `vol^{7/2}`.

## 6. Where the route stops, and whether this is a new barrier

**Stops at:** §4, the statement that the metric data has only two arithmetic resources. The five-point criterion is
a modulus-only condition on a rank-2 algebraic-integer Gram matrix (Prop. 1–2); the entrywise modulus arithmetic is
Liouville (Prop. 3, giving `vol^6`); everything else is an identity (Prop. 4) except the vanishing order, which is
the determinant method and is saturated at `5/2` by `main.tex` Prop. `dense`. The free parameters are the `M-1`
fibre phases, and *those* are the object of the `S_l` / shifted-convolution formulation of NOTES §10(A). So the
five-point criterion is not reachable by metric input; it needs the fibre-phase input at a strength beyond the
square root, which is the known barrier.

**Is it a new barrier?** No — it is a *sharpening* of NOTES §16(f)/(g): it identifies the *whole class* of metric
arguments (determinants, Gram matrices, Pluecker coordinates, heights, Liouville) with the two resources above and
shows that one of them is exhausted and the other is `vol^4` too weak. It is new in that (i) the Pluecker identity
(1.1) and the rank-2/phase decomposition (2.1)–(2.3) are not recorded in the earlier notes, (ii) the Liouville
ceiling (3.2) `vol^6` is computed, and (iii) the anisotropic (slab) refinement of the height covering is shown to
give exactly dsh5's exponent `6-2a_0` (Prop. 5), so the fibre direction is provably unusable by height information.
It is *not* a claim that `alpha <= 5/2`.

**One structural remark for the next round.** The four listed sufficient criteria all require the *exact Poisson
value* of a moment at the critical scale: a `k`-point bound `sum_c N_c^k <= 2^o #caps (vol + vol^k)` with only a
`2^o` slack. But the rate itself needs much less: at the binding `T`-count `tau = 5L/2` it needs
`n(tau) <= 2^{L(1-2 delta/5)}`, i.e. only a **power fraction of empty cells**, whereas the truth has `2^{L/2}`
occupied cells out of `2^L`. The natural intermediate target, weaker than every moment criterion and stronger than
the determinant, is therefore

```
   (T-empty)   for every critical tube, the number of occupied cells is <= 2^{L(1-delta)} ;
```

equivalently, the states in a cap must cluster: `>= 2^{delta L}` states per occupied cell on average when there are
`~2^L` of them. Any cap-count bound implies (T-empty), but (T-empty) is *strictly weaker* than a cap-count bound
(the spike is a configuration with one state per cell), and it is what Proposition `dense` of `main.tex` makes
necessary. The listed moment criteria are much stronger than (T-empty): they demand the exact Poisson value of a
high moment with only a `2^{o}` slack. So (T-empty) is the natural target if a direct route is sought.

---

## 7. Numerics (`numerics/metric_plucker.py`, `numerics/plucker_min.py`; k <= 11)

States are enumerated exactly as pairs `(u,t)` of quadruples with `A_u+A_t = P`, `B_u+B_t = 0`, where
`A = a^2+b^2+c^2+d^2`, `B = ab+bc+cd-da` and `|sigma_1 x|^2 = A+B sqrt2`. All counts below are exact (the cap is
enumerated through the slab `|sigma_1 t|^2 = n - |sigma_1 u|^2`, and every matching `u` is tested against the exact
Bloch condition).

**(a) Size of the orbit.** `N = 32 n^2 - 48` for `k = 8,9,10,11` (`2.097e6, 8.389e6, 3.355e7, 1.342e8`); so
`N = Theta(R'^4)` with the constant 32 and `sqrt(N) = 5.66 R'^2`.

**(b) Pluecker identity (1.1).** Over 500 random pairs: `max | |sigma_1 Delta|^2 - n^2|z_i-z_j|^2/4 | / n^2 =
4.4e-16, 4.4e-16, 4.4e-16, 3.3e-16` for `k = 8,9,10,11`. The identity is exact to machine precision.

**(c) Clifford cap (the one case where the cap *is* a slab).** For `z_0 = |0>` the cap is exactly
`{|sigma_1 t| <= delta}`, and the exact count is `N_c = sum_{t in slab} r(n - nrd t)`:

| `k` | `n` | `#t` in slab | exact `N_c` | `N eps^2` | ratio | `1/eps` |
|---|---|---|---|---|---|---|
| 8 | 256 | 41 | 264 | 294 | 0.90 | 84 |
| 9 | 512 | 57 | 136 | 388 | 0.35 | 147 |
| 10 | 1024 | 89 | 264 | 512 | 0.52 | 256 |
| 11 | 2048 | 105 | 520 | 676 | 0.77 | 446 |

The Clifford slab is a *single* sum over `t` (no phase selection); its size is the volume law up to the
divisor/unit fluctuations of a sum of only 41-105 terms (the ratios 0.35-0.90 are those fluctuations; a factor 2-3
is expected for a sum of `~10^2` divisor-type terms), and it is *not* a spike. This is the exact reason why the
Clifford-framed case is provable (Theorem `rate3seg` of
`main.tex`) and the general frame is not: at a Clifford frame the phase window is the whole circle, so the cap is a
slab; at a general frame the cap is a slab *times a phase window of width `eps`*.

**(d) Generic caps** (`numerics/cap_moments.py`). Exact enumeration through the slab at `k = 10`, 20 i.i.d. Haar
centres:
`mean N_c = 131.2`, `max = 192`, against the geometric mean `N eps^2/4 = 128`. So the volume law holds at generic
frames. (`var/mean ~ 9` on 20 samples is not a reliable Poisson test at `k = 10`; RESULTS.md's Poisson statement
starts at `k >= 12`.)

**(e) Liouville gap.** Over 4000 random distinct pairs: `min |sigma_1 Delta| = 6.09, 8.04, 12.36` for
`k = 8,9,10`, against the floor `1/(2n) = 1.95e-3, 9.77e-4, 4.88e-4` and the cap scale `n eps/2 = 1.52, 1.74, 2.00`.
Random pairs are far above the cap scale, but pairs *inside* a cap have `|sigma_1 Delta| <= n eps/2`, i.e. a factor
`n^{6/5}` above the Liouville floor — the gap (3.1)–(3.2) in numbers.

Reproduce:

```
cd research/rate3/numerics
python3 quadstruct.py            # (a)  N = 32 n^2-48, (c) exact Clifford counts (k=8..11, about 2 min)
python3 metric_plucker.py        # (b) Pluecker identity, #t in slab (k=8..11, about 2 min)
python3 cap_moments.py 10 20 1.6 # (d) generic caps (about 2 min; 6 s/cap)
python3 plucker_min.py           # (e) Liouville scale (about 10 s)
```

---

## 8. Files

```
scratch/round_dsh7_alpha_gt_5_2.md   this report
numerics/metric_plucker.py           new: exact state enumeration, Pluecker identity, Clifford slab, generic caps
numerics/plucker_min.py              new: Liouville-scale measurement for Pluecker coordinates
numerics/quadstruct.py               new: histogram of the representation numbers r(A,B) and of N (side product)
numerics/cap_moments.py              new: generic-cap enumeration for the moment calibration (fixed; slow ~6 s/cap)
```

`main.tex` untouched; no file outside `research/rate3` modified.
