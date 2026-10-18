# dsh round: can the Hecke-trace / integrality input give α > 5/2? (2026-10-03)

**Sub-goal (chosen).** Of the inputs used in `research/rate3`, exactly one was left unabsorbed by the
black-box insufficiency model of NOTES §16(c): the *exact arithmetic* of the Hecke traces, i.e. the
integrality of `Tr T_{P^t}` on the Clifford(=octahedral)-invariant harmonics `V_j^C`. The session brief
(rounds 14–17) proposed exactly this as the last place where arithmetic could beat the square root:
"the *t*-dependence … is the only thing that distinguishes depth *t* from a random unitary evolution; look
for any statement about `Σ_F w_F U_t(cos θ_F)` that is false for random θ_F … (integrality of traces
`Tr T_{P^t}` on `V_j^C`, Eichler–Selberg class-number form of the trace)".

This round tests that route. **Verdict: it fails, and it fails at a step that can be pinned down exactly
(Proposition 3 and §6 below). No value of α > 5/2 is obtained.** What *is* new and rigorous is the exact
operator algebra of the route (§2–§4): two identities that correct/sharpen the framework, exact rational
trace values showing the integrality claim is vacuous at the critical scale, and the numbers for the local
spectral weights that decide the last step (§5).

All code is in `numerics/hecke_spectral.py`, `hecke_spectral2.py`, `hecke_weights.py`,
`hecke_stats.py`, `hecke_tree.py`, `hecke_blind.py`, `test_conv.py`, `test_coset.py`. No file outside
`research/rate3` was touched; `main.tex` untouched.

---

## 1. Setup and notation (consistent with NOTES_moments Theorem S)

* `V_j^C ⊂ H_j(S²)` = harmonic homogeneous polynomials of degree `j` on `S²` invariant under the
  octahedral rotation group `O` = Bloch image of the Clifford group (order 24). `ρ_j(g)f(x)=f(g^{-1}x)`.
* `Γ_t` = words in `Clifford+T` mod phase of T-count **exactly** `t`; `Λ_t = ⊔_{s≤t}Γ_s` (T-count ≤ t).
  These are identified with their Bloch rotations; the map word ↦ rotation is injective mod phase.
* `S_t := Σ_{W∈Λ_t} ρ_j(W)` — the operator of Theorem S (the one that appears in the exact spectral
  formula for cap counts). `f_t := 1_{Γ_t}` as a function on the group.
* `Π_C := (1/24) Σ_{C∈O} ρ_j(C)` = orthogonal projector onto `V_j^C` (on the harmonic space).
* `M_j := ρ_j(R_z(π/4))` = the rotation by `π/4` about `z` (the Bloch rotation of `T`).

Reproduced group counts (exact enumeration, `test_conv.py`): `|Γ_0|=24`, `|Γ_t|=36·2^t` for `t≥1`,
`|Λ_t| = 72·2^t − 48` — these agree with the paper's Matsumoto–Amano counts.

## 2. Proposition 1 (exact factorization of the T-count-1 operator)

For every even `j`:

```
        Σ_{W∈Γ_1} ρ_j(W)  =  72 · Π_C · M_j · Π_C .                              (2.1)
```

*Proof.* Every T-count-1 word is `C_1 T C_2` with `C_i` Clifford, and the map `(C_1,C_2) ↦ C_1TC_2` is
8-to-1 (the stabilizer of `T` in `O×O` has order 8; equivalently `|Γ_1| = 24·24/8 = 72`). Hence
`Σ_{Γ_1}ρ = (1/8)(Σ_C ρ(C)) M (Σ_C ρ(C)) = (1/8)(24Π_C)M(24Π_C) = 72 Π_C M Π_C`. ∎

*Numerical check:* `|Σ_{Γ_1}ρ_j(W) − 72 Q^T M_j Q| ≤ 5.4·10^{-13}` for `j = 8,12,16`
(`test_coset.py`).

**Consequence 1.** Write `S_1^{sh} := Σ_{Γ_1}ρ_j = 72·A_j` with `A_j := Q^T M_j Q` a *compression of a
unitary*; the cumulative operator of Theorem S is `S_1 = 24Π_C + S_1^{sh}`. Therefore

* `‖A_j‖ ≤ 1`, so all eigenvalues `μ` of `A_j` lie in `[−1,1]` (trivial spectral bound, no arithmetic);
  the cumulative eigenvalues are `Λ_1 = 24 + 72μ` on `V_j^C`;
* numerically `max|μ|` is large and increases with `j`: `0.848 (j=12), 0.955 (24), 0.981 (36),
  0.994 (48), 0.891 (56)`. The subspace `V_j^C` contains vectors nearly fixed by `R_z(π/4)`.
  (Indeed `M_j² = ρ_j(S)` with `S = T²` Clifford, so `M_j² = 1` on `V_j^C`; this does **not** make
  `Π_C M Π_C` an involution because `Π_C` sits in the middle.)

## 3. Proposition 2 (exact convolution identities) — and a correction to NOTES

Exact enumeration over the group sets (`test_conv.py` and a second script, all products of the relevant
shell pairs checked, zero exceptions; precision key 1e-8) gives, as functions on the group,

```
   f_0 * f_s = 24 f_s                                   (all s)
   f_1 * f_0 = 24 f_1
   f_1 * f_1 = 72 f_0 + 24 f_2                          (t = 1)
   f_1 * f_t = 48 f_{t-1} + 24 f_{t+1}                  (t ≥ 2).                   (3.1)
```

The `t ≥ 2` line is the recursion quoted in NOTES_moments Theorem S / NOTES §15(d)
(`24·1_{Γ_{t+1}} + 48·1_{Γ_{t-1}}`). **The `t = 1` line differs from that formula at the shell level**:
the exact coefficient of `f_0` is `72`, not `48` (total check: `72² = 72·24 + 24·144 = 5184`; elementwise
check: for each `g ∈ Γ_0` there are 72 decompositions `g = ab` with `a,b ∈ Γ_1`). For the *cumulative*
operators `S_t = Σ_{s≤t} f_s`, which are the operators of Theorem S, the difference is exactly absorbed by
the lower-order terms, and one gets, exactly,

```
   S_1²    = 24 S_1 + 24 S_2 + 48 S_0 ,      S_0 = 24 Π_C  (= 1152 on V_j^C)
   S_1 S_t = 24 S_t + 48 S_{t-1} + 24 S_{t+1}            (t ≥ 2).                   (3.2)
```

(Both lines verified elementwise on the group for `t = 1,2,3`, zero exceptions.) So the notes' *operator*
recursion `S_1² = 24 S_2 + 48 S_0` is correct; only the *shell* identity at `t = 1` in the notes
(`48 f_0`) should read `72 f_0`. The difference matters for the eigenvalue recursion at `t = 1,2`.

**Consequence 2 (eigenvalue recursion).** On `V_j^C`, let `Λ_t = Λ_t(F)` be the eigenvalue of `S_t`, and
put `k := 3μ = (Λ_1 − 24)/24` (so `Λ_1 = 24(1+k)`). Then

```
   Λ_0 = 24,  Λ_1 = 24(1+k),  Λ_2 = 24(k² + k − 2),
   Λ_{t+1} = k Λ_t − 2 Λ_{t−1}      (t ≥ 2).                                        (3.3)
```

(Check at `j = 6`, where `V_6^C` is 1-dimensional and `μ = −3/4`: `k = −9/4`, `Λ_1 = −30`,
`Λ_2 = 24(81/16 − 9/4 − 2) = 39/2 = 19.5`, and directly `S_2 = S_1 + (24k² − 72) = −30 + 49.5 = 19.5`;
`S_1² = 900 = 24(−30) + 24(19.5) + 1152`.)

So for `t ≥ 1` the sequence is a combination of the two characteristic roots of `x² − kx + 2 = 0`:
`|root| = √2` for both when `|k| ≤ 2√2`, while for `|k| > 2√2` the larger root
`(k + √(k²−8))/2 ∈ (√2, 2]` is real. The sequence is **not** the Chebyshev sequence
`24·2^{t/2}U_t(k/(2√2))`: the transient in `Λ_2` (`24(k²+k−2)` instead of `24k²−48`) shifts it.
So the brief's "λ_F(t) = 2^{t/2}U_t(cos θ_F)" does not hold for the word operator `S_t` of Theorem S; it
holds (with the appropriate normalisation) for the vertex Hecke operator obtained from the coset
decomposition. The distinction matters below: temperedness (`|k| ≤ 2√2`) is a property to check, not a
theorem, for `S_t`, and it fails for some degrees (§5).

## 4. Proposition 3 (computed exactly for `j ≤ 48`: the trace of the operator in Theorem S is not
an integer, and its 2-adic denominator grows like `2^{j/2}`)

For even `j` the trace of the *shell* operator `S_1^{sh} = Σ_{Γ_1}ρ_j` is given exactly by the character
formula `χ_j(φ) = sin((j+1/2)φ)/sin(φ/2)` summed over the 72 rotations of `Γ_1` (the cumulative trace
differs from it by the integer `24·dim V_j^C`, so the non-integrality statement is unchanged). The angle multiset of `Γ_1`
(exact enumeration) is

| angle φ | 45° | 98.421058° | 135° | 148.600285° | 180° |
|---|---|---|---|---|---|
| multiplicity | 6 | 24 | 6 | 24 | 12 |

(`cos φ = √2/2, −(2−√2)/4, −√2/2, −(2+√2)/4, −1`). Both the matrix computation and the character
formula give the same values, which are **rationals with 2-power denominators**:

| j | 4 | 6 | 8 | 10 | 12 | 16 | 20 | 24 | 28 | 32 | 36 | 40 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `Tr S_1^{sh}` | 12 | −54 | 51 | 45/2 | 147/4 | −21/16 | −861/64 | 2619/256 | −56781/1024 | 64395/4096 | 96579/16384 | 885339/65536 |

The 2-adic denominator is `2^{(j−8)/2}` for `10 ≤ j ≤ 48` (continuation:
`Tr S_1^{sh}(44) = 11979219/2^{18}`, `Tr S_1^{sh}(48) = 61583015/2^{20}`).
Consequently:

* `Tr S_1^{sh} ∉ Z` for `j ≥ 10`, and the denominator is `2^{Θ(j)} = ε^{-Θ(1)}` at the critical degree
  `j ≍ 1/ε`. **Clearing denominators costs a factor `2^{Θ(j)}`, i.e. the integrality gives no constraint
  at the scale of a cap.**
* The same holds for every `S_t`: by (3.3), `Λ_t = 24 P_t(3μ)` with `P_t ∈ Z[x]`, so the trace inherits
  the 2-power denominators of the traces of powers of `μ` (observed to be `2^{Θ(j)}`).
* The reason is structural: the Hecke eigenvalue of a weight-`(j+2,2)` form carries the archimedean
  normalisation `2^{t(j+1)/2}` at depth `t`, a power of 2 growing with `j`; integrality of the
  automorphic trace is therefore integrality *after* multiplying by `2^{Θ(j)}`, i.e. vacuous in the
  harmonic normalisation used by Theorem S. Proposition 1 exhibits the competing factor `72 = 8·9` and
  the projector `Π_C`; neither is integral in the harmonic normalisation.

**Where the route stops (first leg).** Any argument of the form "the trace is an integer, therefore the
cap count is pinned near its mean" fails at the values in the table: the trace is not an integer, and the
denominator is as large as the target count `ε^{-1}`.

## 5. The local spectral weights at a point (numerics)

Theorem S expands the cap count at a point `x` with weights `w_F(x) = |F(x)|²` over an `L²(S²)`-orthonormal
eigenbasis of `S_1|_{V_j^C}`. We computed `w_F(ẑ)` (`ẑ` = the Clifford axis / north pole) for all even
`j ≤ 56` (`hecke_stats.py`). In each degree `F` runs over `d = dim V_j^C ≍ j/12` forms.

* Pooled over `j ≤ 56` (`n = 79` values of `w/⟨w⟩`): `⟨w²⟩/⟨w⟩² = 1.85` (exponential/Porter–Thomas
  would give 2), `max/⟨w⟩ = 3.85`, `min/⟨w⟩ = 0.0000`, 20% of the weights are `< 0.1⟨w⟩`.
  Per degree, `⟨w²⟩/⟨w⟩²` reaches `3.15 (j = 52)`, `2.88 (28)`, `2.80 (46)`.
* The weights are **not** constant (that would give `⟨w²⟩/⟨w⟩² = 1`); and they are systematically
  *correlated with the eigenvalue* `μ`: `corr(w, μ) = +0.98 (j=40), +0.94 (32), +0.90 (28), +0.80 (38)`,
  positive in 15 of the 16 degrees with `d ≥ 3` (the exception is `j=34`, `corr = −0.07`).
* The Clifford point is therefore **not** a "democratic" point: the local spectral measure
  `Σ_F |F(ẑ)|² δ_{μ_F}` is tilted towards the top of the spectrum of `Π_C M Π_C`.
* **Temperedness fails for the word operator.** `k = 3μ` reaches `2.865 (j=24)`, `2.944 (36)`,
  `2.982 (48)`, `2.999 (60)`, all `> 2√2 = 2.828`. For these eigenfunctions the recursion (3.3) has real
  roots `> √2`, so `Λ_t` grows like `((k+√(k²−8))/2)^t`, up to `2^t` (the trivial bound), not `2^{t/2}`.
  The Ramanujan saving is a property of the *vertex* Hecke operator only.

**Where the route stops (second leg).** The trace functionals are linear functionals of the eigenvalue
multiset `{Λ_t(F)}` alone, independent of `x`. The cap count is the *weighted* sum with the `x`-dependent
weights `w_F(x)`. Since the weights are broadly distributed and correlated with the eigenvalues, the
trace data does not determine the cap count; an exact trace formula would still leave the local weights
free. At the critical frequency `t_j = (5/2)log₂ j` we also recorded, using (3.3),
`max_F |Λ_{t_j}(F)| / j ∈ [10, 3·10^4]` (`hecke_blind.py`, `test_cumulative.py`), i.e. a single
eigenform can carry, in the trivial bound, orders of magnitude more than the determinant level
`j = ε^{-1}`; only the smallness of the weights `w_F` (and cancellations across `j`) keeps the actual
count at the volume level.

## 6. The precise statement of the barrier

Let `ε = 2^{-2t/5}`, `j ≍ 1/ε`. What α > 5/2 needs is
`N_t(C) = #{W ∈ Λ_t : W ∈ T_ε(C)} ≤ ε^{-1-δ}` uniformly in the coset `C` (NOTES §1; main.tex Remark
`what52`). In the exact spectral formula this is

```
   N_t(C) − main  =  Σ_j ĉ_j(ε) Σ_{F∈B_j^C} w_F(x_C) Λ_t(F) ,                     (6.1)
```

where `x_C` is the cap centre and `w_F(x) = |F(x)|²`. The trace/integrality input constrains only
`Σ_F Λ_t(F)` (a functional of the eigenvalue multiset). The route would need *all three* of:

1. that the operator in (6.1) be the automorphic Hecke operator, so that its traces have arithmetic
   content — **false**: the operator is `S_t = Σ_{W∈Λ_t}ρ(W)`, whose shell part is
   `72Π_C M Π_C` (Prop. 1) and whose cumulative form adds `24Π_C` (both are multiples of `Π_C`);
2. that the trace be an integer at the relevant scale — **false**: the exact trace has 2-adic denominator
   `2^{Θ(j)} = ε^{-Θ(1)}` (Prop. 3);
3. that the local weights `w_F(x)` be determined by the trace data (e.g. constant in `F`) — **false**:
   they are broadly distributed with `⟨w²⟩/⟨w⟩² ≈ 1.85` and correlated with `Λ_t(F)` (§5).

Each failure is independent; (1)–(2) are exact/rational computations, (3) is numerical.

**Is this a new barrier?** It is not a new open problem; it is a *negative structural theorem* that
removes the last input listed as unabsorbed in NOTES §16(c). In the language of §16(c): the "exact
arithmetic of `Z[ζ_8]` / Hecke trace integrality" was the only true property of the orbit not satisfied by
the `vol²`-spike model; Propositions 1–3 show that this property is not attached to the operator that
governs a single cap. So the spike model of §16(c) is not killed by it, and the search for a new
single-norm, single-cap, sub-`√N` input must go elsewhere.

## 7. What would be needed instead

From (6.1), a new input has to be a statement about the **local spectral measure**
`ν_x = Σ_F w_F(x) δ_{μ_F}` at a *single* point `x`, uniform in `x` (or at least uniform over the
arithmetic centres `x = W·ẑ` that the adversary can choose), and strong enough to give cancellation at
frequency `t ≍ (5/2)log₂(1/ε)`.

* The natural automorphic candidate is the **local trace formula at a CM point**: for `x = ẑ` (and the
  other Clifford points) the weights `|F(ẑ)|²` are special values of weight-`(j+2,2)` forms at a CM
  point, hence (Waldspurger/Ichino–Ikeda) proportional to central `L`-values of the corresponding forms
  twisted by a quadratic character. A relative trace formula would give the *local* spectral measure at
  `ẑ` exactly. That is a genuine arithmetic input (not a trace over the whole spectrum), but
  (a) it is deep, (b) it only covers caps centred at the finitely many Clifford points, whereas SA needs
  all centres.
* What is definitely excluded by this round: any argument that uses only `Tr T_{P^t}` (integrality,
  Eichler–Selberg, congruences between degrees, class numbers). Those are global objects; the cap count
  is a matrix element.

## 8. Files and reproduction

```
numerics/hecke_spectral.py    monomial/L² machinery, octahedral group, Gamma_t word sets
numerics/hecke_spectral2.py   V_j^C (SVD of Laplacian + invariance), rotation substitution matrices
numerics/test_conv.py         exact convolution identities (3.1); group counts
numerics/test_coset.py        Prop. 1 numerical check; coset decomposition of the word sums
numerics/test_cumulative.py   cumulative recursion (3.2) and the non-tempered eigenvalues
numerics/test_rec2.py         (superseded: used a non-minimal Gamma_2; kept for the record)
numerics/hecke_weights.py     first weight/eigenvalue table
numerics/hecke_stats.py       weights at zhat, correlations, traces for j <= 56
numerics/hecke_blind.py       max_F |Lambda_t| at t = 2.5 log2 j
```

Run times: `test_conv.py` < 1 s; `test_coset.py` ≈ 100 s; `hecke_stats.py` ≈ 25 s.
