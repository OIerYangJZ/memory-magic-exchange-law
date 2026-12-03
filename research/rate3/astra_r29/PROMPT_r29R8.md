# Task for this session (research/rate3, round 29c, track R8: referee of the merge and 8/3-ceiling claims G1)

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
- Separately under review elsewhere: F1 (`research/rate3/astra_r29/F1/math/`) and F4 (`astra_r29/F4/math/`). Use their
  statements as [CONDITIONAL: F1] and [CONDITIONAL: F4] wherever G1 relies on them, and check only what G1 adds.

## Under review: `research/rate3/astra_r29/G1/math/` (01_packets.md … 07_windows.md)

1. `01_packets.md`: packets at general 3/2 < A < 2 for an arbitrary two-plane Π.
2. `02_sections.md`: the hyperplane parts for arbitrary Π at general A, in all K-ranks 1–4. Check:
   - lemma (1) and the projected-lattice identity;
   - the sectional volumes, with d − 2 axes in Π⊥;
   - the exponent table with h = 8 − 5A;
   - the case g ≥ A;
   - the claimed bound A + h + 2ξ in every rank.
3. `03_profile.md`: the profile on all great circles.
4. `04_exchange.md`: the cover lemma cov(r, s) ≍ (r/s)² via T_e(C_{v,x}) = p_v^{−1}B(x, β(e)); the depth splitting;
   the tube Gibbs criterion; and its use in every round 1 ≤ i < r of Theorem rate52.
5. `05_rates.md`: (0, 1548/613) ⊂ 𝔯_all; (0, 28/11) ⊂ 𝔯_all conditional on S4al. Then the two ceiling statements:
   - (1): the scalar-framework supremum 4(2−b)/(3−b) ≤ 8/3, with the extremal array M(n, L);
   - (2): the criterion f(c) < F_s(c), and the volume bound f(c) ≥ 1 − 2c via #𝒲_n ≥ 3·2^{n−1} and the Haar mass of
     tubes.
6. `06_joint.md`: the abstract sets X_n, their count inequalities (1)–(5), the decodable grid alphabet, and the
   claim that they attain 8/3. Check that the model really satisfies every inequality the framework uses.
7. `07_windows.md`: the product-box obstruction k(a) = max{9/8 − 2a, 3/4 − a}.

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
