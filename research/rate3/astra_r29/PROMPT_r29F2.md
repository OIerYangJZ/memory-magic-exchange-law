# Task for this session (research/rate3, round 29, track F2)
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

## Compute (six other sessions share this machine)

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
  - round 28 S4ga (`research/rate3/astra_r28/S4ga/math/`): higher-degree auxiliary polynomials, window
    ξ < (D−1)/(5(D+2)) in R-units, and C_t(N^{−2/5}) ≤ N^{2/5−31/4520+o(1)}. Review: `research/rate3/astra_r28/R3/math/`
    (08_verdicts.md lists the checked statements).
- Claimed and not yet reviewed. Use only as [CONDITIONAL: <name>] unless you re-prove the step you use:
  - S4al (`research/rate3/astra_r28/S4al/math/`): τ = 1/80, r = 2 rate ≥ 81/32. The last statement of main.md proves
    that packet occupancy plus the fourth-moment inputs, at packet lengths η ≤ 1/20 (N-units), cannot give more
    than 1/80;
  - S4be (`research/rate3/astra_r28/S4be/math/`): tubes around all great circles, #X_t ≤ R^{8/5−1/500}, full exchange
    rate ≥ 6000/2399;
  - S4de (`research/rate3/astra_r28/S4de/math/`): τ = 13/1280;
  - S2al, S2be, S2de (`research/rate3/astra_r28/S2*/math/`): S2(d) follows from C*(τ) only for d ≤ min(1/10, 5τ/3).
- Proved barriers. Do not rerun these routes:
  - coefficient-blind methods stop at 5/2 (`astra_r24/A/math/`, F3);
  - coefficient-blind, local-only and old-ingredient methods stop at 7/15 for S4 (`astra_r27/S4b`, `S4d`, `S4e`);
  - two-step p-adic van der Corput is insufficient (round 25 F).

## Targets (status)

- **C*(τ):** sup_x #(D_t ∩ B(x, N^{−2/5})) ≤ N^{2/5−τ} gives r = 2 rate 5/2 + 5τ/2. Checked: τ = 31/4520 (S4ga).
  Claimed: τ = 1/80 (S4al).
- **r ≥ 3:** the same cap or tube saving for tubes around ALL great circles (cosets G₁R_zG₂, the tubes of Theorem
  rate52) gives a full exchange rate > 5/2. Claimed: S4be.
- **SF(δ)** gives rate min(3, 5/2 + δ). The one-sided pair-correlation bounds G5 (`astra_r24/A/math/reduction.md`)
  and R6 (`astra_r24/C/math/remainder.md`) give 13/5 and 11/4. All of these reduce to A1, which needs cancellation
  beyond square root.

Every argument must fail for the negative controls Ã = 2I and ρ_t, and must use global integrality wherever the
round-27 results (S4b, S4d, S4e) show that it is needed.

## Task (one sub-goal)

Prove your track's target below. If you cannot prove it, end with:
- (i) the strongest [PROVED] partial result, or one [CONDITIONAL] only on the named inputs above;
- (ii) the exact [OPEN] remainder, with exponents;
- (iii) a [PROVED] or [FALSE] statement on whether your method can give more.

## Your target: beat the 1/80 ceiling for r = 2 by a better count inside one packet

- In S4al, a packet of N^η critical cells (η < 1/20) contains at most N^{3η/4+o(1)} points off O(1) hyperplanes.
  This gives τ = η_max(1 − 3/4) = 1/80. Lowering the exponent 3/4 to c < 3/4 at the same η raises τ to (1 − c)/20.
- The extremal model at the end of S4al/math/main.md has equally spaced unit masses: at most one per cell and no
  hyperplane concentration. Name an arithmetic property that real D_t points have and that this model lacks. Use it
  to lower c. Candidates:
  - all points have the same reduced norm n_t, in both embeddings;
  - for q, q′ in one packet, the products q̄q′ ∈ O have norm n_t² and lie within O(eR²) of span_R(1, k), so
    pair structure gives a second equation;
  - curve counts specific to the curve V(Q, P_D) ∩ shell: degree, genus, and Bombieri–Pila, Heath-Brown, Walsh or
    Salberger type bounds with both embeddings;
  - a single auxiliary surface through several consecutive packets.
- Report the best c and the resulting τ. If c = 3/4 is optimal for any method that only uses the listed
  inputs together with your new property, state that as [PROVED].
