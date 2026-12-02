# Task for this session (research/rate3, round 29b, track G1)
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

## Round 29 claims under review (use only as [CONDITIONAL: F1] or [CONDITIONAL: F4] unless you re-prove the step)

- F1 (`research/rate3/astra_r29/F1/math/`):
  - depth splitting for tubes around all great circles, U_{u+n}(e) ≤ 36·2^u U_n(e), by left invariance of the coset family
    (03_exchange.md (1));
  - the conversion to all rounds (03_exchange.md (2));
  - the packet dichotomy for an arbitrary two-plane Π at the critical scale A = 8/5 (02_tubes.md);
  - the hyperplane parts in K-ranks 1–4 (01_sections.md (1), (2));
  - conclusions: all rounds ≥ 4551/1808, and 81/32 conditional on S4al.
- F4 (`research/rate3/astra_r29/F4/math/`), for Hopf planes only (K-ranks 2 and 4):
  - packets at every scale 3/2 < A < 2 with window ξ < 2A − 3 and covolume R^s, s = 8 − 5A + 3ξ (01_packets.md);
  - hyperplane parts R^{A−ξ+s/4} (02_sections.md, 02b_large_sections.md);
  - the profile C_t(N^{−a}) ≤ N^{g_b(a)}, g_b(a) = (3−b)/4 − (1−b)a, with b = 65/226 checked and b = 1/4 from S4al
    (04_profile.md);
  - the Gibbs criterion: rate = 1/inf_c ℓ_c, where C_j(2^{−cj}) ≤ 2^{cj} gives rate ≥ 1/c (05_gibbs.md (1));
  - conclusions: r = 2 ≥ 1548/613, and 28/11 conditional on S4al. In this framework the fixed point is
    s_b = (3−b)/(4(2−b)), which gives at most 8/3 even as b → 0.

## Task (one sub-goal)

Prove your track's target below. If you cannot prove it, end with:
- (i) the strongest [PROVED] partial result, or one [CONDITIONAL] only on the named inputs above;
- (ii) the exact [OPEN] remainder, with exponents;
- (iii) a [PROVED] or [FALSE] statement on whether your method can give more.

## Your target: merge F1 and F4, so that the scale-profile rate holds in every round

- Prove the F4 profile for tubes around ALL great circles. For every real two-plane Π and 3/8 < a < 1/2 (A = 4a),
  uniformly in Π:
  sup_Π #{w ∈ 𝒮_t : |P_{Π⊥} σ₁w| ≤ C R^{1−A}} ≤ R^{4 g_b(a) + o(1)}.
  - The packet step of F1 (02_tubes.md) is Π-independent; extend it from A = 8/5 to 3/2 < A < 2 (window ξ < 2A − 3,
    Σ t_i ≤ s).
  - The hyperplane parts need the analogue of F4 02_sections.md / 02b for arbitrary Π, in all K-ranks 1–4. This is
    F1 01_sections.md (2) with h = 8 − 5A ≠ 0. Rank one (G2) and rank three (F1 (1)) do not occur for Hopf planes,
    so they are new at A ≠ 8/5. Check every exponent at general A.
- Prove the tube version of the F4 Gibbs criterion (05_gibbs.md (1)–(2)) for every round 1 ≤ i < r. Use the coset
  depth splitting of F1 (03_exchange.md (1)) and covers of a radius-r coset tube by O((r/s)²) radius-s coset tubes.
  Prove that cover count, or give the correct exponent.
- Conclusions to aim for:
  - (0, 1548/613) ⊂ 𝔯_all from checked inputs plus whatever you re-prove;
  - (0, 28/11) ⊂ 𝔯_all conditional on S4al.
  If a step fails for general circles, give the exact all-rounds rate that survives, and the obstruction, as [FALSE]
  with a configuration or as [OPEN] with exponents.
- If time remains, prove whether anything beyond scalar inequalities can lift the 8/3 limit of this framework.
  Candidates: joint use of caps and tubes; scale-dependent windows; profiles at a ≤ 3/8. The fixed point is
  s_b = (3−b)/(4(2−b)).
