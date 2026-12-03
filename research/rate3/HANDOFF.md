# research/rate3: handoff (2026-10-02; updated 2026-11-30)

The goal is to raise the paper's unconditional exchange rate (arXiv:2609.37368; v2 proves every α < 5/2) to α = 3,
or to anything above 5/2.

**Status: not reached. The unconditional rate is still 5/2.** All reasoning is in `NOTES.md` §1–§15 and the numerics
are in `numerics/RESULTS.md`. This file is a summary and an index. Read it first; then go to NOTES for proofs and
exact statements. Per-round work log (from 2026-10-02 on): `PROGRESS.md`.
**All stuck points in one place: PROGRESS round 20 (2026-11-30).**

## 1. Setting (one paragraph)

K = Q(√2), and O is the maximal order of (−1,−1)_K. Γ is Clifford+T modulo phase, acting on the 3-regular tree at
P = (√2); the T-count is the tree distance.

Single-qubit states Γ|0⟩ ↔ points (X, Y, Z) ∈ O_K³ on X² + Y² + Z² = 4^k (sde k, T-count τ ≈ 2k), counted mod phase.

Rate α needs, at scale ε = 2^{−L}, a bound n(τ) ≤ 2^{τ/α+o} for all τ < αL (NOTES §1). At the 5/2 critical scale
ε = 2^{−2τ/5}:
- the volume is 2^{τ/5};
- the cell count is 2^{2τ/5};
- the determinant method (paper, App. E) gives exactly one point per cell.

## 2. Proven (rigorous) — pointers

| Result | Where |
|---|---|
| For two rounds only Hopf fibres matter: the r = 2 rate is about Clifford+T states in Bloch caps (SA) | §2 |
| Exact two-round characterisation (covering by translates): r = 2 rate = cell-occupancy exponent, so α_{r=2} = 3 ⟺ SA | §7 |
| Hence any proof of α = 3 must prove SA; no modelling loophole | §7, §12(a) |
| Rounds ≥ 2 reduce to Hecke-ball tubes Λ_τ·V\|0⟩. Arithmetic frames suffice, uniformly in height | §2, §8(a) |
| Band decomposition: z-bands obey the volume law (divisor bound) | §10(A) |
| Caps reduce to short shifted convolutions S_ℓ of CM Hilbert theta series; \|S_ℓ\| ≤ L^{1−θ} ⇒ rate 1 + 1/(1−θ) | §10(A) |
| Whole-sphere pair correlation of states is Poissonian with a power saving at all scales above the mean spacing (Ramanujan; it is a sum of squares) | §12(b) |
| Variance route: in a band B·vol = cells², so a power-saving in-band pair-count asymptotic ⇒ α > 5/2 (r = 2) | §12(b) |
| θ > 1/3 in mean square over ℓ already suffices | §12(b) |
| Moment criteria (r = 2): raw 2k-point correlation upper bounds (2^{o}·Poisson) ⇒ rate 3 − 1/k; a centred fourth moment ⇒ 3 | §13(a), §14(a) |
| Averaged over all norms ≍ 2^τ, the tube volume law holds on [2L, 3L] (Marshall Prop. 5.2 transplanted) | §9 (sketch only, not written up) |

Conditional results: Conjecture H ⇒ α = 3 (in the paper), and SA ⇒ α = 3 for r = 2.

## 3. Numerical evidence (`numerics/`; the old server copy `~/mmx_claude/rate3num` is gone, see §7)

| Test | Range | Result |
|---|---|---|
| A: exact S_ℓ, all bands and all ℓ ≤ 1/ε | sde k ≤ 16 | Z = S_ℓ/(8√S₀) is k-independent (99.99% quantile ≈ 4.5); θ = 1/2 up to logarithms |
| B: r = 2 caps at the critical scale | k ≤ 16 | Poisson. k = 16: max 166, Poisson max 168, volume 107, determinant level ≈ 1.1·10⁴ |
| C: Hecke-ball tubes (rounds ≥ 3), all words of T-count ≤ t applied to V\|0⟩ | t ≤ 30 | For source T-count h ≥ 8 the maxima equal the Poisson maxima (t = 30: 478–485 against 482) |
| Special points (`caps.c`) | k ≤ 16 | Divisor-type "rich circles" at \|+⟩ and the H-eigenstates: ≤ 5.5× volume at k = 12, ≤ 1.4× for k ≥ 14 |
| D: factorial moments of cell counts, orders 2–8, both scales (`moments.py`) | k ≤ 16 | Poisson to three decimals for k ≥ 12; centred 4th moment within 1–7% of 3λ²+λ |

There is no numerical sign that α = 3 is false.

## 4. Open targets, in order of apparent tractability

Each line gives the conclusion for r = 2. Rounds ≥ 3 need the same statement for Hecke-ball sources V|0⟩, uniformly
in the height of V.
1. 5-point correlation upper bound for states in ε-caps, at most 2^{o} × Poisson ⇒ **13/5** (§15(b)); 6-point ⇒ **8/3** (§13(a)). The 4-point bound (⇒ 5/2) is itself unproved.
2. Power-saving asymptotic for the in-band pair count ⇒ **> 5/2** (§12(b)).
3. θ > 1/3 in mean square over ℓ for S_ℓ ⇒ **> 5/2** (§10(A), §12(b)).
4. Centred fourth moment of cap counts ⇒ **3** (§14(a)).

All four are beyond-square-root statements for a single Hecke orbit at a single prime. Ramanujan gives the
two-point (L²) level and nothing more. The rational toy model, Zhang–Zhu's tube conjecture on λS³, is open at the
same exponent (§8(d)).

## 5. Routes tried and where each stops (index)

| Route | Stops at | Where |
|---|---|---|
| Dirichlet fibration / hybrid sums S_χ | Burgess / Pólya–Vinogradov endpoint (dual length q^{1/4}): 5/2 | §3(a), §5(iv), agent_burgess |
| Quotients W_jW_i⁻¹, multiplicative energy | rate 2 | §3(b), §9 |
| Hecke-orbit bootstrapping | square-root barrier | §3(c) |
| Degree-D auxiliary forms; one global auxiliary polynomial (Siegel) | worse than E1; infeasible for a₀ < 3.5 | §3(d), §9 |
| 2-adic determinant; complex 3-point determinant | same problem at lower level; weaker than the 5-point K-determinant | §3(e)(f) |
| Fourier in the fibre angle (single a) | needs cancellation over a | §3(g) |
| Short differences; gap principle; Plücker for six points | no counting contradiction (Cayley–Menger) | §5(i)(ii) |
| Bilinear factorisation W = W₁W₂; Duke-type quotients | 8/3 only under an unproved fourth moment; else 2 | §5(iii) |
| Rigid 1-dimensional analogues (Cilleruelo–Córdoba, three-gap) | no non-abelian analogue | §5(v), §7, §10(C) |
| Sup-norm literature (Marshall, Blomer–Michel, Khayutin–Nelson–Steiner) | single-norm bounds are geometry of numbers only; one prime means no averaging | §6 |
| Process-side loopholes; subspace theorem; expander mixing; Hecke-stable profiles | none / a₀ > 4 / worse than Ramanujan / impossible | §7 |
| GRH, Lindelöf, Ramanujan, twisted Linnik, density hypothesis | rate ≤ 2 for tube upper bounds. The RH + Dirichlet-GRH proof announced 2026-11-20 (Alpöge, Lean) changes nothing: PROGRESS 2026-11-23 | §8(b), §9 |
| Decoupling and polynomial methods | window barrier: Archimedean methods see a norm window, one point per cell | §8(f), agent_decoupling |
| Linnik basic lemma, entropy, flattening, Bourgain–Gamburd | L²/ball inputs are blind to one tube (rigorous no-go) | §8(f), agent_linnik, §13(c) |
| Auxiliary-prime amplification; van der Corput (non-amenable); products of tube words; local spectral measures; random axes | as stated in §9 | §9 |
| Arithmetic frames, 2-adic depth (Postnikov) | PV size 2^L = cells reappears; Postnikov does not linearise a_χ | §9 |
| Excess invariance / transport; exact σ₂-sphere; Pancharatnam; double caps; sum-product; approximate APs; meet-in-the-middle; CM tori | as stated in §10(B)–(D) | §10 |
| Variance in a band (spectral) | Ramanujan only, Var_R ≲ N: localisation fails | §12(b) |
| Difference-vector family (averages over ~2^{2.4k} norms) | class-group characters: the diagonal h_M dominates; needs family cancellation | §13(b) |
| Residue classes mod P^τ (midpoints), Hecke-orbit unions, recursive splitting | localisation barrier | §13(c) |
| Norm-averaged volume law made precise; sub-family {P^τl}; positivity; moments over norms | weight 2^{−τ}; orbit averaging is neutral; loses 2^τ | §15(a) |
| 3-point correlation: prefix/slope/tree-distance/operator-norm forms; joint σ₁-cap × ∂tree-ball form | all return to depth-τ caps at depth-τ arithmetic points | §15(c) |
| Uniform square-function targets (EP / SF for all pairs); diagonal Cauchy | probably false at the root (E/(NJ) grows along t ≤ 30); interval certificate against diagonal Cauchy | PROGRESS 16 |
| δ-method with Voronoi + weight averaging (circle method, harmonic version) | no ε-gain for tubes even conditionally: the dual set is two-dimensional and the dual problem is the original one | PROGRESS 18, scratch/round18 |
| Variance over almost all centres (BRS Thm 1.7) → sup | local constancy loses the whole gain | PROGRESS 17.3 |
| Rarity + propagation; determinant + L² interpolation; two-embedding determinant; additive energy; circle method; genus-2 Siegel / Saito–Kurokawa; sieves; incidences; composite-norm lift; additive perturbation; random targets | as stated in §14(c) | §14(c) |

Spectral form of the obstruction (§14(b)):
- The family of forms has size F ≈ ε⁻². At the rate-α scale the twist λ_f(P^{2k}) has length F^{α/2}, so α = 2
  corresponds to F, 5/2 to F^{5/4} and 3 to F^{3/2}.
- Petersson over K has no decay at σ₂, where the weight is 2.

## 5b. Cloud session 2026-10-02 (rounds 4–7; NOTES §16, PROGRESS.md §4–§7)

- Positivity transfers from the §15(d) sum of squares all return the Ramanujan sup bound (§16(a)).
- P-adic Fourier form of the class count; exact Hecke recursion of deviation fields, Poisson growth saturates Ramanujan (§16(b)).
- **Black-box insufficiency model (§16(c)):** every input used so far (Ramanujan Weyl sums, the 5/2 tube bound, divisor bounds,
  Liouville/L1, band law, Hecke recursion, σ₂ shadow) is satisfied by a configuration with a vol² spike. A proof needs a new input.
- SA ⟺ small-scale equidistribution of signed prime-Hecke-angle sums over the shifted pair (m, n−m) (§16(d)).
- Two claims made during the session were withdrawn in round 6 (PROGRESS §6 勘误): the 5/2 tube bound is flat below the critical
  cube, so prefix splitting loses 2^{3p/5} (confirming §3(e)).

## 5c. Cloud session 2026-10-02, rounds 9–12 (NOTES §16(f)–(i), PROGRESS.md §9–§12)

- The K-determinant constrains only frames within one fibre ε-arc; cross-arc 5-tuples (the content of the 5-point criterion) carry no
  algebraic relation at the critical scale (§16(f)).
- Eleven true properties of the orbit are all absorbed by the spike model; a killer must be single-norm, single-cap, sub-√N (§16(g)).
- The band count B_W has no provable asymptotic at the critical scale; numerically B_W = main(1 + O(|W|^{−1/2})) (Test E, §16(h)).
- **Minimal open problem (M₀)** (§16(i)): Σ_{j≤N^{2/5}}|Σ_x Y_{j0}(ẑ·x)|² ≤ N^{8/5−δ} — zonal Weyl sums of one orbit about the Clifford
  axis; implies the band asymptotic; spectrally it is vertical Sato–Tate at scale 1/log N. Use it as a test of technique: (M₀) is a diagnostic. It neither implies nor is implied by SA (SA needs only the band upper bound), and proving it would not move the rate (PROGRESS round 13).

## 5d. Astra review materials and local rounds 14–19 (2026-10-06/07)

- Astra: six external review bundles dated 2026-10-05, built on 75e8f8e. The first one carried out the task of the cloud
  brief for rounds 14–17 (spectral data), so that brief was deleted in round 20. The raw folder `Astra/` stays local
  (38 MB, gitignored); the organised copies are listed below.
  - Notes: `astra_spectral_notes.md`, `astra_sf_proof.md`, `astra_offdiag.md`.
  - Scripts and data: `numerics/` and `numerics/data/astra_*`; see `numerics/ASTRA_README.md`.
- Proven by Astra and checked by us:
  - SF_η ⇒ rate min(3, 2+2η), where SF_η is a uniform mean square over harmonic degrees;
  - exact identities;
  - the midpoint lemma, and short-quotient pairs (length ≤ ≈2t/3);
  - exact equal-latitude fibres ≤ C_ρN^ρ for arbitrary axes (`astra_longpair.md`, Theorem 1);
  - pairs with latitude difference ≥ J^{-9/14} (Theorem 2, double centering);
  - tilted Kesten–McKay at ẑ.
- Remaining: Astra's (8), (11), (19) and (4.3), i.e. long, close but unequal latitude pairs. They contain M₀ (x = y = ẑ).
- Test G (`numerics/zonal.c`) shows the square function is at the random level at generic pairs. Its excess sits at
  low-height arithmetic pairs, which is exactly where cap counts are already fine by the divisor bound.
- An expert reply (2026-10-05, private) uses Deligne-level inputs; on our tubes this gives bound (R). The correspondence
  stays local.
- Status table ("how far from > 5/2"): PROGRESS round 15.
- Rounds 16–19: the endpoint bundles (single-curve EP ⇒ any α < 3; microscopic strips) are correct but leave the same gap;
  uniform EP/SF is probably the wrong target; the harmonic δ-method gives tubes nothing; openai/math 007/015/023 do not apply.

## 5e. Stuck points (2026-11-30)

One core gap: beyond-square-root cancellation for a single Hecke orbit at a single prime (A1). The geometric window barrier,
the point-value weights on the spectral side, Astra's remaining long-pair terms and the absence of any conditional theorem
are its faces on each route (A2–A5). Full table, dead targets, numerical blocks and open decisions: PROGRESS round 20.

## 5f. Round 21 (2026-11-30): Astra on the Studio, major/minor arcs (`astra_r21/`)

- Proved (checked): SF on minor arcs of radius ρ ≤ J^{−b*} (b* = 7/8 at δ = 1/4), plus Theorem thm:clifford on the
  major arcs, gives every rate below min(3, 5/2+δ, 3/(1+κ)) (arcs.md A2.3).
- Proved (checked), negative: excluding major arcs of radius K/J, with K fixed or K = o(log J), is *equivalent* to
  uniform SF. E is a polynomial of degree ≤ J and the arithmetic points are 2^{−h−1}-separated (minor.md C1–C2.2).
  The only window left is radius ∈ [log J / J, J^{−7/8}].
- Numerics (independently spot-checked): E/(NJ) ≤ 0.51·t on all sampled pairs for t ≤ 30, root included. Power growth
  at the root is therefore *not* established; round 16's "uniform SF probably false" is downgraded to "undetermined".
- Open, unchanged: the long-quotient shell discrepancy. Next (recommended): spectral computation of the root energy
  up to t ≈ 36–45 to decide power against polylog.

## 5g. Round 22 (2026-11-30): pole growth, Astra ultra (`astra_r22/`)

- Numerical, by two independent exact methods (spectral recurrence; exact latitude multiplicities), agreeing to 1e-9 and
  independently spot-checked: the pole energy grows **polylogarithmically**, U ≈ 0.1·(log₂J)² up to J = 2^16 (t = 48 on
  J = N^{1/3}, t = 40 on J = N^{2/5}). A J-power fit fails on holdout. Round 16's "uniform SF probably false" is
  withdrawn: at the pole, SF(1/2) holds numerically up to log², and (M₀) holds numerically.
- Proved by Astra (structure checked, not line by line): the exact-equal-latitude part of the pole energy is ≍ t²·NJ
  (Henriot's uniform Nair–Tenenbaum bound for the upper bound, Salehi Golsefidy–Varjú expansion for the lower bound).
  The unequal-latitude part is numerically negative (about −0.83 of the diagonal).
- New exact form of the pole case of A1: polylog pole ⟺ PC(κ), a *one-sided* bound on the shifted correlation
  Σ_{h≠0} Σ_w r_t(w) r_t(w+h) L_J(w/s, (w+h)/s). Next (recommended): the same power-vs-polylog test at generic pairs.

## 5g′. Round 23 (2026-11-30): sup over all pairs (`astra_r23/`)

- Numerically, for all 17 cases J ≥ 1024 up to J = 2^16 on both curves, the sup over x (r = 2 slice) and over all pairs
  sits **at the pole**, ≈ 0.10–0.107·(log₂J)². The runner-up is the diagonal at the HT rotation axis p* = (1,1,√2−1)/|·|
  (≈ 0.7 × pole; it exceeds the pole for t ≤ 24, independently spot-checked). A polylog fit is preferred; J^{0.23} is
  not excluded on log₂J ∈ [10,16] but is still inside SF(δ ≈ 0.27). Uniform SF holds numerically everywhere sampled.

## 5h. Round 24 (2026-11-30): three Astra ultra attempts at the r = 2 slice (`astra_r24/{A,B,C}/`)

- None reached T1/T2; the rate is still 5/2. All three tracks stop at a one-sided pair-correlation upper bound beyond
  square root (A: G5 ⇒ 13/5; B: a power saving in the amplified kernel at generic points ⇒ 5/2+d; C: R6 ⇒ 11/4).
- Proved negative: every coefficient-blind method (large sieve, duality, absolute values over latitudes) stops
  exactly at 5/2 (A, F3). The old auxiliary-prime amplification loses r^{−2} for good (B).
- New major-arc lemmas: B L1 (caps near axes of quaternions of norm M: volume law up to M) and C C1 (cap count
  ≤ N^{o(1)}(1 + N e D_x(e)), with D_x(e) measuring approximation of x by Z[√2]³ directions).
- Untested idea from C1: beating 5/2 for r = 2 only requires improving the determinant method at centres with
  D_x(e) ≥ N^{−1/5}.

## 5i. Round 25 (2026-11-30): four Astra ultra tracks (`astra_r25/{D,E,F,G}/`)

- None beat 5/2. With round 24, seven independent routes now stop at the same precise point. Main terms are fully
  understood: the pole singular series equals q² + O(NJ) (E1), and the off-diagonal sign comes from local densities
  via a Schur product (G). The irreducible core is the short-window deviation of shifted correlations of norm-form
  representation numbers from the singular series, beyond square root and uniform in the centre (large moduli):
  E3 / E11, i.e. the short-window additive divisor problem over Q(√2) beyond Kuznetsov.
- Proved negative: 2-step p-adic van der Corput is insufficient (F); the determinant constraints are blind to the
  Diophantine type of the centre (D, D2.3 FALSE); explicit reason why Postnikov linearisation fails (F).
- Proved reductions: D0.6 ⇒ 300/119 (round 26 Y, phase.md: the provable baseline is N^{7/15} via a fourth-moment phase-cell
  bound, so the gap is N^{1/50}; verified 2026-12-01); E11 ⇒ 13/5. Numerically, rich caps occur only at well-approximable centres.
- Suggested next: a conditional theorem from a named short-window Hardy–Littlewood hypothesis (E3/E11 form).

## 5j. Round 26 (2026-12-01): which of the seven is easiest (`astra_r26/{X,Y,Z}/`)

- All three tracks agree: S2 (amplified coefficient) and S4 (D0.6) are the easiest, with gaps → 0 linearly in ε for the
  5/2+ε targets. But their existential versions are equivalent to C* (a power saving in the critical-scale cap count),
  i.e. to beating 5/2 itself (X (7), Z (7)). There is no shortcut.
- New unconditional results (rate unchanged): fourth-moment phase-cell bound Σ a_F⁴ ≤ N^{2/5}, hence Σ n_i² ≤ N^{7/15}
  (Y phase.md; checked step by step against Appendices E–G on 2026-12-01, valid with two citation fixes: use the
  elementary cap-tetrahedron bound d⁴/r instead of F3(a), and note that G3(b) does not need a = a0); a_t ≤ J^{−1/4+d}; S2 exceptional sets of small Hausdorff dimension; the full
  implication graph among S1–S7 (X).

## 5k. Round 27 (2026-12-02): ten Astra ultra on S4 and S2 (`astra_r27/`) — r = 2 RESULTS VERIFIED BY TWO INDEPENDENT AI CHECKS (round 28 referee R)

- Two independent tracks claim an unconditional **r = 2** rate above 5/2: S4c (20001/8000) and S4a (uniform critical-scale
  cap bound N^{2/5−1/40000} for all centres, hence ≥ 120000/47999). Shared new mechanism: a quadric lemma for phase
  intervals slightly longer than one cell (14-monomial determinant), then a Bombieri–Pila bound over Q(√2) for quartic
  space curves (C), giving "fewer points than cells, or two hyperplanes"; hyperplane parts via global integrality
  (F2, F4, G3(b), H3, E5) and the verified fourth-moment bound.
- The main session checked both step by step and found no error. Round 28 referee R (Astra max, without access to
  PROGRESS/HANDOFF) re-derived the quadric lemma, (C) and the hyperplane analysis: all [PROVED], with one wording
  fix (C and C⁻¹ are bounded after the scaling S = diag(R^{|α|}) is extracted). **Status: verified by two independent AI
  checks; get a human number theorist to read (C) before the paper.** r = 2 only.
- Round 28 referees (Astra max, anti-anchored):
  - R3 checked S4ga: C_t(N^{−2/5}) ≤ N^{2/5−31/4520}, so the r = 2 rate is ≥ 4551/1808 ≈ 2.517 (`astra_r28/R3/`).
  - R4 checked S4be and S2be: **every α < 6000/2399 is an exchange rate in every round**. This is the full theorem,
    not only r = 2 (`astra_r28/R4/`).
  - Both rely only on the quadric lemma and (C). Each result has been checked by its claimant and one referee; the
    main session has not stepped through them yet.
  - R2 checked S4al: C_t(N^{−2/5}) ≤ N^{31/80}, so the **r = 2 rate is ≥ 81/32** (`astra_r28/R2/`). One overbroad statement
    in algebra.md (A) is false for surfaces inside {x₀ = 0}. Those surfaces have no affine points, and R2 proves the
    restricted version (A2), so the conclusion stands.
  - Round 29f R9 checked H1 (`astra_r29/R9/`): 121/47 for r = 2 and all rounds, with no fix. Superseded by 106/41, but it
    is an independent checked route.
  - Round 29f R11 checked J3 (joint phase frequency, `astra_r29/R11/`): **r = 2 and all rounds ≥ 106/41**. J3 is
    independent of H1 and I8. One wording fix is needed, in the obstruction part only (state A_j asymptotically).
  - Round 29f R10 checked I8 (phase frequency, `astra_r29/R10/`): **r = 2 and all rounds ≥ 80/31**. No fix needed, and it
    does not depend on H1.
  - Round 29c R8 checked G1 (`astra_r29/R8/`): **all rounds ≥ 28/11** given S4al, and 1548/613 from checked inputs. The
    8/3 ceiling of the scalar framework holds. R8 corrected G1's abstract model (|X₁| = 2), and the corrected model
    still reaches 8/3.
  - Round 29c R7 checked F3 (long packets η < 28/335, `astra_r29/R7/`): **r = 2 ≥ 171/67** from checked inputs. One wording
    fix: the Gibbs tail must be truncated at s_* rather than summed over all lengths.
  - Round 29 R5 checked F1 (`astra_r29/R5/`): coset depth splitting, packets and sections for arbitrary great circles.
    This gives all rounds ≥ 4551/1808 from checked inputs, and **all rounds ≥ 81/32** given S4al.
  - Round 29 R6 checked F4 (scale profile, `astra_r29/R6/`): r = 2 ≥ 1548/613 from checked inputs, and **r = 2 ≥ 28/11**
    given S4al (R2-checked). Each link has been checked by its claimant and one referee.
  - Round 29 (`astra_r29/`, five ultra tracks F1–F5) is running.
- Consistency: S4b, S4d and S4e prove that coefficient-blind, local-only and old-ingredient methods stop exactly at 7/15
  (random or non-integral models). The S2 tracks all failed, each with a black-box insufficiency model.

## 6. Corrections inside NOTES (read the corrected versions)

- The §6 side remark on multi-prime gate sets is corrected in §9.
- In §8(d), the Bourgain–Rudnick bound is n^{3/5}, not n^{7/10}.
- §8(c) ("numerics cannot reach the regime") was too pessimistic; corrected in §12(c).
- The §11 verdict (pointwise θ > 1/3) is corrected in §12(b): mean square suffices.

## 7. Compute and files

- **Machines (updated 2026-11-30).**
  - `ssh work`: the user's own Mac Studio (M5 Max, 18 cores, 36 GB). OpenMP through Homebrew libomp
    (`clang -Xpreprocessor -fopenmp` plus libomp's include/lib; not yet test-compiled).
  - `ssh school-server`: shared school server (24 cores, 62 GB, Linux; `gcc -O3 -march=native -fopenmp`). Use `nice`.
    Disk is tight (about 8 GB free on /, about 94 GB on the storage disk); do not touch other projects there.
  - The old copy `~/mmx_claude/rate3num` and its intermediate data (e.g. the k = 16 bins) no longer exist; all code
    is in `numerics/`, and the results are in `numerics/RESULTS.md`.
  - k = 16 in `sl.c` needs about 24 GB of RAM. A t = 30 run of `orbit.c` took about 9 min on 20 threads.
  - The laptop has no OpenMP; compile on one of the two machines.
- **Code.**
  - `sl.c`: S_ℓ and cell counts for states (Tests A, B).
  - `caps.c`: caps around fixed centres.
  - `orbit.c`: Hecke-ball orbits (Test C).
  - `brute.py`: brute-force check.
  - `analyze.py`: statistics.
  - `zonal.c`: the zonal square function (Test G).
  - Astra's scripts: see `numerics/ASTRA_README.md`.
- **Earlier related work.**
  - `research/conditional3/`: Theorem 1 (H ⇒ 3), moments, Theorem U.
  - `research/uniform52/`: the 5/2 proof, continuum reduction plus z3.
  - `research/annulus/`: 249/100.
