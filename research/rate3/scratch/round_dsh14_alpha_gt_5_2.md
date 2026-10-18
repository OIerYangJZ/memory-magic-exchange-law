VERDICT: NO

**Summary (route, key idea, where it stops).** This round works out the *symmetry reduction* of the Clifford+T
state measure: the set of Bloch points of the words of a fixed T-count is invariant under the **full octahedral
group `O_h` of order 48**, i.e. not only the 24 Clifford rotations but also the *conjugation reflection*
`z -> conj(z)` (equivalently `(x,y,z) -> (x,-y,z)`) and the *antipodal* map `z -> -z` (realised by right
multiplication by the Clifford `X`). The key consequence is an exact **parity selection rule**: the state measure
`mu = sum_w delta_{z_w}` is `O_h`-invariant, all its Fourier coefficients on non-`O_h`-invariant harmonics vanish,
and the `O_h`-invariant harmonics have **even degree only**, so
`N_c = main + sum_{j even} c_j lambda_j` --- the whole odd-degree part of the spectral expansion is absent. This
halves the degrees in the majorant bound (the odd ones vanish), lets the numerical spectral
programme skip them, and gives a sharp consistency test for the cloud rounds. (The *parity* half already follows from the antipodal Clifford `X` alone;
what is added is the restriction on *all* harmonics, not only the zonal ones, and the identification of the full
group as `O_h`.) **Where it stops:** the symmetry group is finite (48), the critical cap has
area `pi eps^2` while the fundamental domain has area `4 pi / 48`, so invariance gives *no* pointwise bound; the
parity rule improves the spectral majorant by a constant factor 2 (the coefficients stay of size `sqrt N`), not by a
power, and it leaves the exponent at rate 2. A second, independent finding is a new *barrier*: the Galois
(`sigma_2`, norm-form) action is **not** a symmetry of the state set, because the state-to-numerator lift is a
`2^{o}`-torsor under the Hopf fibre and `sigma_2` is lift-dependent (for one lift of the `T` gate
`sigma_2(T) = T^{-3}`, T-count 3; for the canonical quaternion lift all 72 T-count-1 words stay at T-count 1).
So neither the geometric nor the Galois symmetry yields any `alpha > 5/2`.

---

## 1. The route, and why it is not one of the ruled-out ones

The state set is the orbit `X_t|0>` of the word shell. Every round so far has used either *arithmetic* structure
(integrality, heights, norms, traces, class functions, 2-adic, Galois shadows) or *analytic* structure (spectral
coefficients, Weyl sums, shifted convolutions, pair counts). The *geometric* symmetry group of the state measure
itself has never been computed. It is the natural first thing to try, because a symmetry of the measure acts on the
cap-count function `F(z) = #{w : z_w = z}` by `F(gz) = F(z)`, and (i) restricts the Fourier support, (ii) restricts
the extremal caps to a fundamental domain, and (iii) can be checked exactly.

The result is that the symmetry group is *larger than the Clifford group*: it is the full `O_h` (order 48), and it
kills all odd degrees. This is new relative to dsh10 (which used the Clifford-invariant harmonics `V_j^C` and
observed the vanishing of the odd *zonal* coefficients only) and relative to NOTES Sec. 16(i) / the cloud brief
(which use the 24-element Clifford group and all degrees `j`). It is not one of the routes of HANDOFF Sec. 5: it is
neither a determinant/height/norm input, nor a trace/class-function input, nor a spectral-convolution estimate; it
is a (finite) isometry group of the measure, and it is the full octahedral group `O_h`.

Throughout, `w = u + jt`, `n = nrd(w) = |u|^2+|t|^2`, `z_w = (2 Re(u conj(t)), 2 Im(u conj(t)), |u|^2-|t|^2)/n`
is the Bloch vector of `w/|w|`, and `F(z) = #{w in W_t : z_w = z}` where `W_t` is the set of numerators of the
words of T-count exactly `t` (or the ball). The critical scale is `eps = 2^{-2t/5}`, `vol = 2^{t/5}`, `1/eps = vol^2`.

---

## 2. The symmetry group: `O_h`, order 48

**Theorem 1 (Clifford rotations).** For every Clifford `C` (T-count 0) and every word `W`, `CW` is a word of T-count
`<= T-count(W)`, and `z_{Cw} = C z_w`. Hence `F(Cz) = F(z)` for all `C` in the octahedral group `O` (order 24).

*Proof.* Left multiplication by a Clifford is free in the T-count; the Bloch vector transforms by the rotation
`C`. The map `w -> Cw` is a bijection of `W_t` onto `W_t` (its inverse is `C^{-1}`). []

**Theorem 2 (conjugation reflection).** Complex conjugation `w -> conj(w)` (the automorphism `i -> -i` of
`Z[zeta_8]`, fixing `sqrt 2`) maps `W_t` bijectively onto `W_t` and sends
`z = (x,y,z_3) -> (x,-y,z_3)`. Hence `F(x,y,z_3) = F(x,-y,z_3)`.

*Proof.* On the generators, `conj(T) = diag(1,e^{-i pi/4}) = T^{-1}` and `conj(H) = H`. Now
`T^{-1} = X T X` up to a phase, with `X` the Pauli `X` (a Clifford), so `T^{-1}` has T-count 1; hence
`conj(W)` is a word of T-count `<= T-count(W)`, and the involution is onto. For the Bloch vector,
`conj(u conj(t)) = conj(u) t`, so the `y`-component changes sign and `x, z_3` do not. []

**Theorem 3 (antipodal map).** Right multiplication by `X` maps `W_t` bijectively onto `W_t` (T-count unchanged)
and sends `z -> -z`. Hence `F(-z) = F(z)`.

*Proof.* `X` is a Clifford, and appending it on the right costs no T gate: `W X` has T-count `<= T-count(W)`, and
the map is an involution. Since `X|0> = |1> = |0>^perp` and `W` is unitary, `W X|0> = W|1> = (W|0>)^perp`, i.e. the
state is sent to its antipode on the Bloch sphere: `z -> -z`. []

**Corollary (the group).** `F` is invariant under the group generated by `O`, the reflection `(x,y,z)->(x,-y,z)`
and `-I`; this is the full octahedral group `O_h` of the 48 signed permutation matrices. Since
`-I = (-1,-1,-1)` and the pi-rotation about `y` is `(-1,1,-1) in O`, the reflection is the product of a Clifford
rotation and the antipodal map; equivalently `O_h` is generated by `O` and the antipodal map. So the isometry
group of the measure is generated by **left Cliffords and the right Clifford `X`**, and it contains `O_h` (all 48
signed permutations occur as symmetries numerically, and no claim is made that there are no others).

*Numerical check (Sec. 6(a)).* For `t = 2,4,6,8` every one of the `48 * |Z_t|` images of the enumerated Bloch points
is again a Bloch point (100 %; `|Z_t| = 42, 198, 846, 3732`). The 24-element test passes as well, as it must.

**Remark (why the naive Galois analogue fails).** The *Galois* automorphism `sigma_2` of `K = Q(sqrt 2)` (sending
`sqrt 2 -> -sqrt 2`) is *not* an analogue: it acts on the *numerator* `w`, but a state has `2^{o}` numerator lifts
(the Hopf fibre), and `sigma_2` depends on the lift. Concretely (Sec. 6(c)), the `T` gate has the lifts
`1 + zeta_8^{-1}` (u-part only) and the canonical quaternion lift; the first has
`sigma_2(1+zeta_8^{-1}) = 1 - zeta_8^{-1}` with argument `3 pi/8`, i.e. the unitary `R_z(-3 pi/4) = T^{-3}`
(T-count 3), while the canonical lift has T-count 1 (all 72 T-count-1 words). So `sigma_2` is not well defined on
`W_t`; the Galois symmetry exists only on the *tree* (where it preserves the tree distance) and on the *lattice*
`{w : nrd w = n_t}` (where it is trivial because the equation has rational coefficients), not on the state set.

---

## 3. The parity selection rule

**Theorem 4.** Let `mu = sum_{w in W_t} delta_{z_w}` be the state measure on `S^2`. Then `mu` is `O_h`-invariant,
hence its Fourier coefficient `hat mu(Y) = int Y d mu` vanishes for every harmonic `Y` that is not `O_h`-invariant.
The `O_h`-invariant harmonics of `S^2` have **even degree**; consequently

```
    N_c = mu(cap) = sum_{j even} c_j(eps) lambda_j ,      c_j = <Y_j, 1_cap>,   lambda_j = <mu, Y_j>,
```

i.e. only even degrees occur in the spectral expansion of every cap count.

*Proof.* `mu` is `O_h`-invariant by Theorems 1--3, so `hat mu(g.Y) = hat mu(Y)` for all `g in O_h`; averaging over
`O_h` shows `hat mu(Y) = hat mu(proj_{O_h}Y)`, which vanishes if `Y` has no `O_h`-invariant component. The
`O_h`-invariant polynomial ring of `R^3` is generated by `x^2+y^2+z^2`, `x^2y^2+y^2z^2+z^2x^2` and `x^2y^2z^2`, all
of even degree; a harmonic that is `O_h`-invariant is a harmonic component of an `O_h`-invariant polynomial, and the
harmonic projection preserves degree parity, so it has even degree. (For a direct check see Sec. 6(b): the
dimensions of the `O_h`-invariant harmonic subspaces are `1,1,1,1,2,2,2,2,2,2,3` in degrees
`0,4,6,8,10,12,14,16,18,20,22,24` and `0` in every odd degree `<= 24`, while the `O`-invariant dimensions are `1` in
degrees `9, 13, 15, 17, 19, 21, 23`.) []

**Remark (what is and is not new here).** The *parity* half of Theorem 4 already follows from the antipodal map
alone, which is the Clifford `X`: for a harmonic of degree `j`, `Y(-z) = (-1)^j Y(z)`, so
`int Y d mu = (-1)^j int Y d mu` and odd degrees vanish. This is why dsh10 restricted its zonal computations to
even `j`. What Theorem 4 adds is that the restriction holds for *all* harmonics (not only the zonal ones), i.e. the
whole odd-degree sector of the spectral expansion of *every* cap count is absent, and that the underlying group is
the full `O_h` and not just `O`. The conjugation symmetry is a useful *explicit* form of a generator
(`conj(T) = T^{-1}`, `conj(H) = H`), but as a group element it is the product of the antipodal map with the
pi-rotation about `y`, so it adds no new vanishing beyond Theorem 4.

**Corollary (constant-factor improvement).** In the spectral majorant bound for a cap,
`|N_c - main| <= sum_j |c_j| |lambda_j|`, only the even degrees occur; since about half of the degrees
`j <= 1/eps` are even, the bound improves by the absolute factor `2` and by nothing more. Numerically
`dim V_j^{O_h} = dim V_j^{O}` for every even `j <= 24`, so the even-degree sector is *not* reduced.

**Consequence for the spectral programme (rounds 14--17 of the cloud brief).** The state measure lives in the
`O_h`-invariant harmonics, so all odd `j` can be skipped; but the even-degree dimensions are unchanged
(`dim V_j^{O_h} = dim V_j^{O}` for every even `j <= 24`), and the cloud brief already restricts to even `j`
empirically. So the practical value is *not* a reduction of the even-degree space but a hard consistency test: the
odd-degree Clifford-invariant harmonics (`j = 9, 13, 15, 17, 19, 21, 23` in the range checked) are not
`O_h`-invariant, so their coefficients in the state measure must vanish identically; any numerically nonzero value
in the spectral data is a bug or a truncation artefact, independently of the cap weights. The reflection also gives
an independent check on the conjugation symmetry of the enumerated states. (A rough count: the even-degree forms are
about `j/12` in degree `j`, unchanged; the odd-degree forms are absent.)

---

## 4. Why the symmetry cannot give a power

Let `D` be a fundamental domain of `O_h` on `S^2`: area `4 pi / 48 = pi/12`. A critical cap has area
`pi eps^2/4`. At the critical scale `eps = 2^{-2t/5}`, so `eps^2/4 = 2^{-4t/5}/4`; for `t >= 6` this is `< 1/48`,
i.e. **the cap is smaller than the fundamental domain** and meets at most a few translates of `D`. Hence
`F(gz) = F(z)` says nothing about the number of words in a cap: it only says that the caps at `z` and at `gz` have
the same count, which is true for every `g` and gives no inequality.

Equivalently, on the Fourier side: the symmetry constrains *which* harmonics occur, not *how large* their
coefficients are. The coefficients `lambda_j` are of size `sqrt N = vol^{5/2}` in the critical range (dsh10, Test
A), and the cap coefficients `c_j` are `~ eps` for `j <= 1/eps`; removing half of the degrees multiplies the
majorant by `1/2`, while the gap to the truth (`vol`) is the power `vol`. A finite symmetry group can never supply
a power; the rate stays at the spectral value 2 for this class of bounds.

The same conclusion on the geometric side: the *rich* caps found numerically sit at the high-symmetry points
(`|+>`, the `H`-eigenstates, the coordinate axes); these are exactly the points whose stabiliser in `O_h` is
non-trivial, and they are where Theorem clifford of the paper proves the volume law up to `2^{O(t/log t)}`. The
hard caps are the generic ones with trivial stabiliser, on which the symmetry has no hold.

---

## 5. The Galois lift ambiguity: a new barrier for norm-form symmetries

The Galois automorphism `sigma_2` (`sqrt 2 -> -sqrt 2`) is the only non-trivial automorphism of `K`, and it is the
natural candidate for a *second*, arithmetic symmetry of the state set (it preserves `nrd`, the order `O`, the
vertex `v_0` and hence the *tree distance*: `sigma_2` acts on the Bruhat--Tits tree by an isometry fixing `v_0`, so
it preserves the T-count as a function on *vertices*). But the state set is a set of *Bloch points*, and the map
vertex -> Bloch point is not injective: a state has `2^{o}` numerator lifts (the Hopf fibre, Lemma E5 of the
paper). The Galois action on the numerator therefore depends on the lift, and the induced map on states is not
well defined.

Explicitly, the `T` gate (the vertex `T v_0`, T-count 1) has the two lifts

```
   lift A:  w = 1 + zeta_8^{-1}  (u-part only, t = 0),
            sigma_2(w) = 1 - zeta_8^{-1},  arg = 3 pi/8,  unitary R_z(-3 pi/4) = T^{-3},  T-count 3;
   lift B:  the canonical quaternion lift  w = (1 + sqrt2/2) + i (sqrt2/2) j,
            sigma_2(w) has T-count 1.
```

So `sigma_2` can raise the T-count from 1 to 3 or leave it at 1, depending on the lift. The numerical histogram
for the canonical lift (Sec. 6(c)) is: `t=1: {1:72}`; `t=2: {0:24, 2:144}`; `t=3: {1:72, 3:288}`;
`t=4: {0:12, 2:132, 4:256}` --- the image always lands in the ball of radius `t`, but this is a statement about one
choice of lift, not about states.

**Consequence.** Any argument of the form "apply `sigma_2` and use the second embedding / the norm form / the
Galois conjugate cap" must first choose a lift, and the choice changes the answer by a factor `<= 3` in the
T-count. This is the precise reason why the second-embedding (dsh2), height (dsh5) and norm-form (dsh13) routes all
had to work with *pairwise* statements (which are lift-independent) rather than with a Galois symmetry of the
measure. It is a *new* barrier only in the sense that it rules out the Galois symmetry as an input; the underlying
obstruction (the lift torsor) is the same one that dsh8's `Delta`-fibration already identified.

---

## 6. Numerics (`numerics/symmetry_oh.py`, output `scratch/round_dsh14_oh_out.txt`)

**(a) `O_h` invariance.** Bloch points of all words of T-count exactly `t`, deduplicated at `10^{-9}`, and tested
against all 48 signed permutation matrices:

```
 t   #distinct Bloch points   O (24) images found   O_h (48) images found
 2            42                 1008 / 1008            2016 / 2016
 4           198                 4752 / 4752            9504 / 9504
 6           846                20304 / 20304          40608 / 40608
 8          3732                89568 / 89568         179136 / 179136
```

Zero failures at every `t`, i.e. Theorems 1--3 are confirmed exactly (up to the `10^{-9}` deduplication).

**(b) Invariant harmonic dimensions.** Exact linear algebra in the monomial basis of `hecke_spectral.py`, testing
invariance under the generators of `O` and of `O_h` and harmonicity (the Laplacian):

```
 j :   0  1  2  3  4  5  6  7  8  9 10 11 12 13 14 15 16 17 18 19 20 21 22 23 24
 dim O-inv   : 1  0  0  0  1  0  1  0  1  1  1  0  2  1  1  1  2  1  2  1  2  2  2  1  3
 dim O_h-inv : 1  0  0  0  1  0  1  0  1  0  1  0  2  0  1  0  2  0  2  0  2  0  2  0  3
```

The odd-degree `O`-invariants in degrees `9, 13, 15, 17, 19, 21, 23` are all killed by the reflection; the
even-degree dimensions coincide. This is the quantitative content of Theorem 4.

**(c) Galois lift ambiguity.** The canonical lift is `w = sqrt(n_t) q` with `q` the unit quaternion of the
rotation, rounded to `(1/2)Z[sqrt 2]^4` (rounding error `<= 1.1e-9`, zero lookup failures); `sigma_2` is applied
coordinatewise and the resulting rotation is looked up in the word shells of T-count `<= t`. The histograms are
those quoted in Sec. 5. The explicit two-lift computation for `T` is printed in the output file.

---

## 7. Where the round stops, and what it does and does not establish

**Stops at:** Sec. 4. The symmetry group is finite (48) and the critical cap is smaller than a fundamental domain;
the parity rule is a constant-factor improvement of the spectral majorant, not a power. The Galois route stops at
the lift ambiguity of Sec. 5.

**Is it a new barrier?** The lift ambiguity is a precise, new statement about a class of arguments (Galois /
norm-form symmetries), but it is a sharpening of the known "fibre/lift" obstruction (Lemma E5, dsh8), not a new
barrier for the rate. The `O_h` symmetry and the parity rule are new *true* structural facts about the orbit; they
do not move the exchange rate.

**What the round adds.**
1. The isometry group of the Clifford+T state measure contains the full octahedral group `O_h` (order 48), not only the
   24-element Clifford group: the conjugation reflection and the antipodal map are both free symmetries
   (Theorems 1--3, verified numerically to `t = 8`).
2. The parity selection rule (Theorem 4): every cap count has an even-degree-only spectral expansion, because the
   `O_h`-invariant harmonics vanish in odd degree. This halves the spectral family, gives a sharp validation test
   for the Hecke spectral computations of the cloud rounds, and shows that the odd-degree Clifford-invariant
   harmonics (`j = 9, 13, 15, 17, 19, 21, 23` in the range checked) never contribute to a cap count.
3. The Galois lift-ambiguity barrier (Sec. 5), with the explicit `T`-gate two-lift computation
   (`T -> T^{-3}` or `T -> T` depending on the lift).
4. Verification code `numerics/symmetry_oh.py` and output `scratch/round_dsh14_oh_out.txt`.

**What it does not establish.** No `alpha > 5/2`. The unconditional rate is still `5/2`; the missing input
remains a single-norm, single-cap, sub-`sqrt N` arithmetic statement (NOTES Sec. 16(c)/(g)), and the four
sufficient criteria of NOTES Sec. 14/15 are untouched. The `O_h` reduction is useful for the numerical spectral
programme and for the *form* of the majorant, not for its exponent.

**Files.** `numerics/symmetry_oh.py` (new), `scratch/round_dsh14_oh_out.txt` (captured output). `main.tex`
untouched; no file outside `research/rate3` modified.
