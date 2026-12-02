# Task for this session (research/rate3, round 29b, track R6: referee of the scale-profile claim F4)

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

## Under review: `research/rate3/astra_r29/F4/math/` (01_packets.md, 02_sections.md, 02b_large_sections.md, 03_conditional.md, 04_profile.md, 05_gibbs.md, 06_rates.md)

1. `01_packets.md`: for 3/2 < A < 2, the window ξ < 2A − 3 − (A−1)/(D+2) (redo the determinant exponent), the packet
   lattice covolume R^s with s = 8 − 5A + 3ξ, and the widths (3). For (4) with b = 65/226: do the S4ga slicing and
   weighted-surface estimates hold under the constraint Σ t_i ≤ s, when s is not of the form 3ξ? Check the
   maximisation max min(E_sl, E_w) = bs.
2. `02_sections.md` and `02b_large_sections.md`: the hyperplane parts at A ≠ 8/5. Check every exponent, the side
   conditions (ξ < A/3, ξ < 2A − 3 < A/2, the sagitta bound), ranks two and four, and the large-section case r > R/2.
3. `03_conditional.md`: the S4al per-packet bound R^{s/4} under Σ t_i ≤ s.
4. `04_profile.md`: g_b(a) = (3−b)/4 − (1−b)a on 3/8 ≤ a < 1/2, the depth split for a ≤ 3/8, and uniformity in the
   cap centre at fixed a.
5. `05_gibbs.md`: identity (1), sup_a min{a, inf_c H_c(a)} = inf_c ℓ_c; the cap splitting inequality (3) (outer
   rotations map caps to caps, the parity extension by backtracks, covers); and the Gibbs and round argument that
   gives every α < 1/Λ. Compare line by line with the proof of Theorem rate52 and the Gibbs lemma. Check that the
   endpoint claim A_α = o(L) is not used for the open-interval statements.
6. `06_rates.md`: (0, 1548/613) ⊂ 𝔯₂; (0, 28/11) ⊂ 𝔯₂ conditional on S4al; the optimality statement within the
   scalar relaxation (the array M(n, L)).
7. Negative controls Ã = 2I and ρ_t: does the profile fail for them, as it must?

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
