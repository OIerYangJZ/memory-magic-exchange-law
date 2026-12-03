# Task for this session (research/rate3, round 29c, track R7: referee of the long-packet claim F3)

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

## Material

Read only what a step needs.

- Cited inputs, whose statements may be used as given (each has been checked separately):
  - `main.tex`: Appendices E–G (E1–E5, F1–F5, G1–G3, (H1)–(H3)) and Theorem `thm:rate52` with its proof and the Gibbs
    lemma;
  - the fourth-moment phase-cell bound `research/rate3/astra_r26/Y/math/phase.md`;
  - the degree-two quadric lemma and the curve bound (C): `research/rate3/astra_r27/S4a/math/coarse.md` (first block)
    and `curves.md`, as re-derived in `research/rate3/astra_r28/R/math/`;
  - the S4ga estimates as listed in `research/rate3/astra_r28/R3/math/08_verdicts.md` (proofs in
    `astra_r28/S4ga/math/` and `astra_r28/R3/math/`);
  - the S4al estimates as listed in `research/rate3/astra_r28/R2/math/08_targets.md` (proofs in `astra_r28/S4al/math/`
    and `astra_r28/R2/math/`). In S4al algebra.md (A), the hypothesis V ⊄ {x₀ = 0} is required (version (A2));
  - the S4be estimates as listed in `research/rate3/astra_r28/R4/math/08_targets.md` (tubes around all great circles).

## Under review: `research/rate3/astra_r29/F3/math/` (01_global_determinant.md … 10_obstruction.md)

1. `02_packets.md`: the coordinates (1) and the curve, plane and two-coordinate bounds (2), including the class
   assertion used later.
2. `01_global_determinant.md`: the two-place column bound for packets of length O(eN^b), 0 < b < 2/5, in particular
   the upper bound log_N|NΔ| ≤ (b − b₀)d⁴/6 + O(d³) used in 08 (b₀ = 1/20).
3. `08_long_packets.md` (1): the rich-surface theorem. Check:
   - the quadric divisor decomposition and the interpolation of a rich surface's generator over K with polynomial
     height;
   - the existence of the auxiliary odd prime p ≤ (log N)⁴ with all exclusions (smooth residue points, the
     hyperplane quadric non-degeneracy, the basis determinant);
   - the residue-class count N^{2κ+o(1)} modulo p^kO and the pigeonhole;
   - the block-triangular basis of A_d built from products of earlier generators, and the non-vanishing of the
     determinant on the selected points;
   - the valuation lower bound k·E(n_i) through power series parametrisation in a smooth residue class (j_i ≥ 2),
     and k·r(r+1)² through the split form AD = BC (j_i = 1);
   - the final comparison κ d⁴/4 against (b − b₀)d⁴/6.
4. `08_long_packets.md` (3): the multi-scale nesting. Check the levels a_l, the thresholds κ_l and z_l, the uniform
   degree d, the discarded-point count N^{η−a_{l−1}+z_l}, the exponent bound
   max{4(η−b₀)/3, 7(η−b₀)/6 + 9η/32}, and the endpoint η* = 28/335.
5. `05_sections.md` (hyperplane parts for η < 2/15), `06_surfaces.md`, `07_reduction.md`, `03_lattice.md`,
   `04_prefix.md`.
6. `09_rate.md`: C_t(N^{−2/5}) ≤ N^{127/335+o(1)} and (0, 171/67) ⊂ 𝔯₂.
7. `10_obstruction.md`: the sharpness claims and the negative controls.

## Output format

- For every step of the material under review, write either:
  - a self-contained re-derivation tagged [PROVED];
  - an explicit counterexample, or parameter values where the step fails, tagged [FALSE: ...]; or
  - the exact missing inequality tagged [OPEN].
- Test numerically where a step makes a finite or checkable claim: exponent arithmetic in exact rationals, monomial
  counts, determinant exponents, lattice covolumes and successive minima on small explicit instances, point counts.
- End with one tagged statement per item listed above and one per final theorem, each [PROVED], [FALSE] or [OPEN].

You are an independent referee. Your job is to find errors, not to confirm. Use reasoning effort to the full.
Prefer finding a single decisive error over listing minor ones.
