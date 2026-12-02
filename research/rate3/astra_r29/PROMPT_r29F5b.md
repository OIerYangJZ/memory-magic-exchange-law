# Task for this session (research/rate3, round 29, track F5b)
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

## Parallel tracks (you cannot see their output; do not duplicate them)

- F5 applies the packet structure (points on V(Q, P_D) or on O(1) hyperplanes) directly inside G5, R6 and SF(δ), and
  separates rich-cap contributions from the generic diagonal.
- F2 lowers the per-packet exponent 3/4. F3 extends the packet window beyond η = 1/20.

## Task (one sub-goal)

Prove your track's target below. If you cannot prove it, end with:
- (i) the strongest [PROVED] partial result, or one [CONDITIONAL] only on the named inputs above;
- (ii) the exact [OPEN] remainder, with exponents;
- (iii) a [PROVED] or [FALSE] statement on whether your method can give more.

## Your target (helping F5): which barriers fall once algebraically structured configurations are removed

- Each proved barrier comes with an extremal model. The list:
  - coefficient-blind methods stop at 5/2 (`astra_r24/A/math/family.md` F3; sensitivity N^{−1/52} needed, G4);
  - coefficient-blind, local-only and old-ingredient methods stop at 7/15 (`astra_r27/S4b`, `S4d`, `S4e`);
  - the black-box models of S2 (`astra_r27/S2*`) and of S2de;
  - the S4al ceiling 1/80, with equally spaced unit masses;
  - the k = 4 interpolation miss (NOTES §14(c));
  - the spectral / Kuznetsov and depth (p-adic) attempts at A1 (`astra_r25/E`, `astra_r25/F`).
- For each extremal model, decide whether it satisfies the constraints the packet structure imposes on actual D_t
  points. The constraints: at most N^{3η/4+o(1)} points off d hyperplanes per packet; the hyperplane parts obey the
  global-integrality bounds of S4al sections.md and S4be; the fourth-moment bound. Give one tagged statement per
  barrier: [PROVED] "the model violates the structure" or [PROVED] "a model obeying the structure attains the
  barrier".
- For every barrier whose model is excluded, prove the bound that the combined method gives: the classical tool
  applied to the configuration left after removing the structured part. The aim is SF(δ), G5 or R6 with δ well
  beyond 5τ/2 = 1/32. State the resulting rate exactly.
- Report the largest δ (or rate) proved, and the strongest model configuration that obeys every structural
  constraint, as [PROVED]. That model's rate is the ceiling of "classical tool + current algebra".
