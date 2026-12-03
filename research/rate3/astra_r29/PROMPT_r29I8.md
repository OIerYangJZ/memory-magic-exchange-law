# Task for this session (research/rate3, round 29d, track I8)
## Output rules (binding)

1. Write ONLY (a) mathematics: definitions, statements, derivations, proofs and explicit computations; and
   (b) computational code with its raw numerical output.
2. Write NO prose. That means no summaries, overviews, status reports, narrative, motivation, plans,
   literature discussion, READMEs, letters or commentary. Inside proofs, use only the connective words the
   mathematics needs.
3. Give every statement exactly one tag: [PROVED], [CONDITIONAL: <named hypothesis>], [NUMERICAL], [OPEN] or
   [FALSE: <counterexample>]. A cited published theorem is [CONDITIONAL: <author, title, theorem number>] unless
   you prove it.
4. Add code comments only where a formula or an index convention needs one. Numerical output is raw tables
   (CSV, JSON or plain columns) with no interpretation text.
5. Write ONLY inside `./astra_out/`:
   - math goes in `astra_out/math/*.md` (Markdown with LaTeX);
   - code goes in `astra_out/code/`;
   - outputs go in `astra_out/data/`.
   Do not modify, move or delete any other file. Do not use the network or run git commands.
6. Your final message is the list of files you wrote, one per line, each followed by the tags of the statements
   it contains. Nothing else.

## Compute (seven other sessions share this machine)

- Use at most 2 threads per process, at most 2.5 GB resident memory, at most 1 hour per run, and at most 300 MB of
  files in total. `nice` is not permitted in your sandbox.
- C: `clang -O3` (OpenMP via `-Xpreprocessor -fopenmp -I/opt/homebrew/opt/libomp/include
  -L/opt/homebrew/opt/libomp/lib -lomp`).
- Python: `/Users/yangjinze/miniforge3/bin/python3` (numpy, scipy, mpmath). Install nothing.

## Context

Open further material only when a step needs it.

- `research/rate3/HANDOFF.md`: §1, §2, §5, §5h–§5k.
- `research/rate3/PROGRESS.md`: rounds 24–28.
- Inputs checked by two independent reviews. Their statements may be used as given:
  - `main.tex`: Appendices E–G (E1–E5, F1–F5, G1–G3, (H1)–(H3)) and Theorem `thm:rate52` with its proof and the Gibbs lemma;
  - the fourth-moment phase-cell bound `research/rate3/astra_r26/Y/math/phase.md`;
  - round 27 S4a and S4c (`research/rate3/astra_r27/S4a/math/`, `research/rate3/astra_r27/S4c/math/`), including the
    quadric lemma and the curve estimate (C) over Q(√2). Review: `research/rate3/astra_r28/R/math/`. One correction:
    the phrase "CS uniformly bounded" in the quadric lemma is false as written; the proof uses "C and C^{−1} bounded
    after S is extracted";
  - round 28, each checked by its claimant and by one independent referee (all statements [PROVED] by the referee):
    - S4ga (`research/rate3/astra_r28/S4ga/math/`, referee `astra_r28/R3/math/`): windows ξ < (D−1)/(5(D+2)) in
      R-units, C_t(N^{−2/5}) ≤ N^{2/5−31/4520+o(1)};
    - S4al (`research/rate3/astra_r28/S4al/math/`, referee `astra_r28/R2/math/`): degree-d auxiliary polynomials for
      packets of η < (d−1)/(20(d+2)) (N-units), at most N^{3η/4+o(1)} points off d hyperplanes per packet,
      C_t(N^{−2/5}) ≤ N^{31/80+o(1)}, r = 2 rate ≥ 81/32. Correction: in algebra.md (A), assume V ⊄ {x₀ = 0}
      (version (A2) of the referee). The last statement of main.md: packet occupancy plus fourth-moment inputs at
      η ≤ 1/20 cannot give more than τ = 1/80;
    - S4be and S2be (`research/rate3/astra_r28/S4be/math/`, `astra_r28/S2be/math/`, referee `astra_r28/R4/math/`):
      fourth moment and packet dichotomy for tubes around all great circles, every α < 6000/2399 is an exchange rate
      in every round; S2(d) for d < 1/768.
- Claimed and not yet reviewed. Use only as [CONDITIONAL: <name>] unless you re-prove the step you use:
  - S4de (`research/rate3/astra_r28/S4de/math/`): τ = 13/1280;
  - S2al, S2de (`research/rate3/astra_r28/S2*/math/`): S2(d) follows from C*(τ) only for d ≤ min(1/10, 5τ/3).
- Proved barriers. Do not rerun these routes:
  - coefficient-blind methods stop at 5/2 (`astra_r24/A/math/`, F3);
  - coefficient-blind, local-only and old-ingredient methods stop at 7/15 for S4 (`astra_r27/S4b`, `S4d`, `S4e`);
  - two-step p-adic van der Corput is insufficient (round 25 F).

## Targets (status)

- **C*(τ):** sup_x #(D_t ∩ B(x, N^{−2/5})) ≤ N^{2/5−τ} gives r = 2 rate 5/2 + 5τ/2. Best checked: τ = 1/80 (S4al),
  r = 2 rate ≥ 81/32. τ = 1/5 is the volume law and gives r = 2 rate 3.
- **r ≥ 3:** the same saving for tubes around ALL great circles. Best checked: S4be, full exchange rate ≥ 6000/2399.
- **Moment criterion (r = 2; `research/rate3/NOTES.md` §13(a), §15(b); three-point forms §15(c)):** a k-point
  bound Σ_c N_c^k ≤ 2^{o(t)}·#caps·(vol + vol^k) for ε-caps at all scales gives r = 2 rate 3 − 2/k. So k = 5 gives
  13/5 and k = 6 gives 8/3. NOTES §13(a) explains why it was open: the S² quadratic-monomial determinant does not
  vanish at the critical scale. Interpolating the sup bound with L² misses k = 4 by ε^{−1/2} (NOTES §14(c)).
- **SF(δ)** gives rate min(3, 5/2 + δ). The one-sided pair-correlation bounds G5 (`astra_r24/A/math/reduction.md`)
  and R6 (`astra_r24/C/math/remainder.md`) give 13/5 and 11/4. All of these reduce to A1, which needs cancellation
  beyond square root.

Every argument must fail for the negative controls Ã = 2I and ρ_t, and must use global integrality wherever the
round-27 results (S4b, S4d, S4e) show that it is needed.

## Round 29 results and their status

- Checked, each by its claimant and one independent referee. May be used as given:
  - F1 (`astra_r29/F1/math/`, referee `astra_r29/R5/`): coset depth splitting; packets and sections for arbitrary Π.
  - F4 (`astra_r29/F4/math/`, referee `astra_r29/R6/`): the scale profile and the Gibbs criterion "C_j(2^{−cj}) ≤ 2^{cj}
    ⟹ every α < 1/c".
  - F3 (`astra_r29/F3/math/`, referee `astra_r29/R7/`): long packets η < 28/335 (p-adic rich-surface theorem and
    multi-scale nesting), r = 2 ≥ 171/67. Correction: the Gibbs tail must be truncated at s_*.
  - G1 (`astra_r29/G1/math/`, referee `astra_r29/R8/`): all rounds ≥ 28/11 given S4al. The 8/3 ceiling of the scalar
    framework holds (05_rates (1)–(2)); R8 corrected the abstract model, which still reaches 8/3.
- Not yet reviewed. Use only as [CONDITIONAL: H1]:
  - H1 (`astra_r29/H1/math/`): the F3 mechanism at all scales and on all great circles, with profile
    g(c) = (47 − 54c)/67, fixed point 47/121, rate 121/47 for r = 2 and all rounds;
  - H2 (`astra_r29/H2/math/`) reaches the same 107/268 at c = 3/8 and the same 121/47 by transverse gluing.
- Round 29c attempts to pass 8/3 (H1–H6, `astra_r29/H*/math/`). All failed, and each left an exact stuck point:
  - H1 (05_obstruction): F3-type comparisons give at best 107/268 = 3/8 + 13/536 at c = 3/8. They need 13/536 + ε
    more. H1's extremal width model is (21, 21, 13, 1)T/56.
  - H2:
    - obstruction.md: local constraints (shell equation, height, packets, fourth moment) do not force a global
      bounded-degree cut. The counterexamples are Q-rational shell points that are not integral.
    - global.md, sufficient condition: if every critical subcap of a radius-N^{−3/8} cap carries N^{o(1)} components
      with at most N^{8/25} points off them, then the cap holds ≤ N^{37/100} points and the rate is ≥ 67/25.
      More generally: at most N^{7/160−δ} hyperplanes and N^{1/16−δ} nonlinear components, with N^{3/8−δ} points off
      them.
  - H3: replacing N^{3/8} words while keeping heights, exact counts and Ramanujan-order norms does not change the
    obstruction. Smoothing plus Hölder needs p > 16. OPEN: ‖D_{n,N^{−1/3}}‖_p ≤ N^{1/24−2/(3p)−η} for some p > 16.
  - H4 (05_remainder): moments. The sufficient inequalities are:
    - T°_{7,j} ≤ N^{21/8−δ} (7-tuples across critical subcaps; equivalent to M₇(3/8) ≤ N^{21/8−δ′});
    - P°₅(F₌, N^{1/192}) ≤ N^{5/2−δ};
    - P°₇(F₁, N^{1/104}) ≤ N^{4−δ}.
    One rich bin defeats every purely numerical layer argument.
  - H5: multiplicities cannot open windows at A ≤ 3/2 (proved). OPEN at c = 3/8: high-order vanishing sections
    F_J ∈ V_D with ord ≥ M > D/2 in every full-rank packet, plus a saving N^{−δ} on the hyperplane parts.
  - H6:
    - 04_height: the 8/3 model survives heights, exact counts, exact-circle and fine-tube bounds, and Ramanujan-order
      operator norms, with only N^{3/8} words replaced. The replaced points are not integral.
    - OPEN (06_rates (7)): the Hecke-tree sector count
      sup_{|p|=t, v} #{b ∈ 𝒲_{2t} : [o, bo] ∋ p, |bv − v| ≤ 2^{−ct}} ≤ 2^{(3/8−ε)t};
      at c = 3/8 the remaining range is (243/256 − δ)t < s ≤ t.
  - Common diagnosis. Well-approximable centres and frames are controlled: L1, C1, H3 04 and H5 rational_tubes give
    restricted rates ≥ 8/3, even 3. The obstruction sits at badly approximable centres. What is missing is a global
    use of integrality: every model attaining 8/3 uses non-integral points.
- Earlier proved obstructions remain in force. Pair correlations (F5, F5b) cannot be improved by incidence structure.

## Parallel tracks (round 29d; you cannot see their output; do not duplicate them)

- I1: H2's sufficient condition via global integrality.
- I2: H4's 7-tuple count T°_{7,j}.
- I3: H4's additive-relation counts P°₅ / P°₇.
- I4: H6's Hecke-tree sector count.
- I5: H3's L^p flattening.
- I6: H5's high-order vanishing system.
- I7: Diophantine constraints on rich components at badly approximable centres.
- I8: symmetry constraints on width vectors, to break the H1/F3 equality models and close 13/536.

## Goal of round 29d: a rate strictly above 8/3 (r = 2 first; then all rounds)

By G1 05_rates.md (2), it suffices to prove, for some fixed c with 5/16 < c ≤ 3/8 and some ε > 0, uniformly in the
centre (in every coset tube for all rounds),
  C_j(2^{−cj}) ≤ 2^{(3/8−ε)j}  for all large j,
or more generally some f(c) < F_{3/8}(c). Any ε > 0 is enough. State exactly which rate your bound gives.

## Task (one sub-goal)

Prove your track's target below. If you cannot prove it, end with:
- (i) the strongest [PROVED] partial result, or one [CONDITIONAL] only on the named inputs above;
- (ii) the exact [OPEN] remainder, with exponents;
- (iii) a [PROVED] or [FALSE] statement on whether your method can give more.

## Your target (I8): symmetry constraints on width vectors, to close the 13/536 gap

- H1 and F3 bound packet counts through width vectors (t₁, t₂, t₃, t₄) of the packet difference lattice. Their
  extremal configurations are (21, 21, 13, 1)T/56 in H1 05_obstruction.md, (9/8, 9/8, 3/8, 3/8)η in F3, and the
  models in H2 transverse/gluing. The real lattices carry extra structure:
  - for Hopf caps, right multiplication by k preserves the order and the core plane, as used in G1 and F4 02 (ranks 2
    and 4 only);
  - the o[ζ₈] = Z[ζ₈]-module structure;
  - quaternion conjugation;
  - the two-embedding symmetry.
  Prove the constraints these impose on successive minima: pairings, equalities t₃ = t₄, divisibility.
- Redo the H1 comparison under these constraints, at c = 3/8 first. Prove whether the extremal models are excluded,
  and compute the new exponent at c = 3/8 and the new profile and rate. Target: an exponent < 3/8 at some
  c ∈ (5/16, 3/8], or at least a strict improvement of 121/47.
- Report the constrained optimum, or a [PROVED] model that respects all the symmetries and still attains 107/268.
