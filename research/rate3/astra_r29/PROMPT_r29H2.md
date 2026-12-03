# Task for this session (research/rate3, round 29c, track H2)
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

## Compute (nine other sessions share this machine)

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

## Round 29 claims under review (use only as [CONDITIONAL: <name>] unless you re-prove the step)

- F1 (`research/rate3/astra_r29/F1/math/`):
  - depth splitting for coset tubes, U_{u+n}(e) ≤ 36·2^u U_n(e), by left invariance;
  - the packet dichotomy for arbitrary two-planes Π at A = 8/5, with hyperplane parts in K-ranks 1–4;
  - conclusion: all rounds ≥ 4551/1808.
- F4 (`astra_r29/F4/math/`), for Hopf planes:
  - the scale profile C_t(N^{−a}) ≤ N^{g_b(a)}, g_b(a) = (3−b)/4 − (1−b)a on 3/8 < a < 1/2, from the window ξ < 2A − 3
    (A = 4a) and covolume R^s, s = 8 − 5A + 3ξ; b = 65/226 (checked inputs), b = 1/4 (S4al);
  - the Gibbs criterion (05_gibbs.md (1)): if C_j(2^{−cj}) ≤ 2^{cj+o(j)} then every α < 1/c is a rate; in general the
    rate is 1/inf_c ℓ_c.
- G1 (`astra_r29/G1/math/`):
  - F4 for all great circles (02_sections.md: K-ranks 1–4 at general A);
  - coset-tube covers cov(r, s) ≍ (r/s)² (04_exchange.md (1));
  - conclusions: all rounds ≥ 1548/613, and 28/11 conditional on S4al.
- **The 8/3 ceiling (G1):**
  - 05_rates.md (1): with the window ξ < 2A − 3 and scalar inequalities only, the rate is 4(2−b)/(3−b) ≤ 8/3, even
    for b = 0;
  - 05_rates.md (2): a rate above 1/s needs some c with f(c) < F_s(c). To pass 8/3 one needs a tube or cap bound with
    exponent < 3/8 at some scale c ≤ 3/8. The volume lower bound f(c) ≥ 1 − 2c allows this only for c > 5/16;
  - 06_joint.md: abstract sets X_n satisfy every count inequality and attain 8/3. They have neither the factorisation
    X_{u+n} ⊆ X_uX_n nor the quaternion norm equations;
  - 07_windows.md: product-box determinant summation cannot pass 8/3.
- F3 (`astra_r29/F3/math/`):
  - long packets η < 28/335 at the critical scale, by multi-scale nesting of rich surface divisors and a p-adic
    determinant at an auxiliary odd prime p ≤ (log N)⁴ (08_long_packets.md);
  - the per-packet bound N^{3η/4}, τ = 7/335, r = 2 rate ≥ 171/67;
  - the ceiling of that comparison at 28/335 (10_obstruction.md);
  - prefix (tree) removal alone does not help (04_prefix.md).
- Proved obstructions from round 29. Do not attack along these routes:
  - F5 (`astra_r29/F5/math/obstructions.md`, `remainder.md`) and F5b (`astra_r29/F5b/math/joint.md`): weights
    1 + O(J^{−1/2}), or deleting o(N) points, keep every packet incidence and the Ramanujan bounds but break SF(δ) for
    all δ > 0, and break G5 and R6. Algebraic incidence control therefore cannot improve SF, G5 or R6;
  - F5a (`astra_r29/F5a/math/`): lossy moments also tend to 28/11. Open: M₅(5/13) ≤ N^{25/13} and M₆(3/8) ≤ N^{9/4}.
    Numerical packet inequalities alone allow excess in the cross-packet tuple counts T₅ and T₆.
  - F2 (`astra_r29/F2/math/`): the per-packet exponent 3/4 can be lowered, but only by about 10^{−12}.

## Parallel tracks (round 29c; you cannot see their output; do not duplicate them)

- H1: extend the F3 long packets to all scales and all great circles, and feed the new profile into the criterion.
- H2: transverse gluing. A coarse cap or tube is a union of critical ones; show that rich surfaces persist across them.
- H3: product theorems and non-concentration near tori (Bourgain–Gamburd, de Saxcé type) with the arithmetic of
  Z[√2, 1/√2].
- H4: k-point moments with k ≥ 7, or k = 6 with any extra saving, at scales near 3/8.
- H5: auxiliary polynomials with multiplicities (Siegel lemma plus zero estimates) to open windows at coarse scales.
- H6: identify an inequality that real D_t satisfies (factorisation, norm equations) and that the 8/3 model of G1
  06_joint.md violates, then prove it.

## Goal of round 29c: a rate strictly above 8/3 (r = 2 first; then all rounds)

By G1 05_rates.md (2), it suffices to prove, for some fixed c with 5/16 < c ≤ 3/8 and some ε > 0, uniformly in the
centre (in every coset tube for all rounds),
  C_j(2^{−cj}) ≤ 2^{(3/8−ε)j}  for all large j,
or more generally some f(c) < F_{3/8}(c). Any ε > 0 is enough. State exactly which rate your bound gives.

## Task (one sub-goal)

Prove your track's target below. If you cannot prove it, end with:
- (i) the strongest [PROVED] partial result, or one [CONDITIONAL] only on the named inputs above;
- (ii) the exact [OPEN] remainder, with exponents;
- (iii) a [PROVED] or [FALSE] statement on whether your method can give more.

## Your target (H2): transverse gluing, rich surfaces shared by many critical caps inside one coarse cap

- A cap or coset tube at scale N^{−c}, 5/16 < c ≤ 3/8, is a union of about N^{2(2/5−c)} critical ones. In each
  critical cap, the packets lie on O(1) surface divisors of bounded degree and height N^{O(1)} on the shell
  (S4ga / F3). Prove that only few distinct surfaces occur across all critical subcaps, or that the points of the
  coarse cap off O(1) global surfaces are few. Then count the points of D_t on one global surface of bounded degree
  inside the coarse cap: Bombieri–Pila, Salberger or Walsh with both embeddings, and the norm equation.
- The F3 persistence argument (rich surfaces survive from children to parents, through a p-adic determinant at an
  auxiliary prime) runs along the phase direction. Run an analogue across the transverse directions, or across
  neighbouring critical caps.
- Target: C_j(2^{−cj}) ≤ 2^{(3/8−ε)j} for some c ∈ (5/16, 3/8]. If you cannot reach it, give the best exponent at
  c = 3/8, and the exact obstruction as [PROVED] or [FALSE] with a configuration.
