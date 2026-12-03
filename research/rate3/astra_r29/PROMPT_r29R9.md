# Task for this session (research/rate3, round 29f, track R9: referee of the all-scales long-packet claim H1)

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


## Compute (two other sessions share this machine)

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
  - the quadric lemma and the curve bound (C): `research/rate3/astra_r27/S4a/math/coarse.md` (first block) and
    `curves.md`, as re-derived in `research/rate3/astra_r28/R/math/`;
  - S4ga as listed in `research/rate3/astra_r28/R3/math/08_verdicts.md`;
  - S4al as listed in `research/rate3/astra_r28/R2/math/08_targets.md`. In S4al algebra.md (A), assume V ⊄ {x₀ = 0};
  - S4be as listed in `research/rate3/astra_r28/R4/math/08_targets.md`;
  - F1 (`research/rate3/astra_r29/F1/math/`, verdicts in `astra_r29/R5/math/06_verdicts.md`): coset depth splitting,
    packets and sections for arbitrary two-planes;
  - F4 (`astra_r29/F4/math/`, verdicts in `astra_r29/R6/math/08_verdicts.md`): the scale profile, the Gibbs criterion
    (05_gibbs (1)–(2)), and the hyperplane parts at general A for Hopf planes;
  - F3 (`astra_r29/F3/math/`, verdicts in `astra_r29/R7/math/11_verdicts.md`): the p-adic rich-surface theorem and
    the long packets η < 28/335. Correction: truncate the Gibbs tail at s_*;
  - G1 (`astra_r29/G1/math/`, verdicts in `astra_r29/R8/math/09_verdicts.md`): sections in K-ranks 1–4 at general A,
    coset-tube covers, the tube Gibbs criterion, and the scalar-framework statements.

## Under review: `research/rate3/astra_r29/H1/math/` (01_determinants.md, 01b_curve.md, 02_nesting.md, 03_sections.md, 04_rates.md, 05_obstruction.md)

1. `01_determinants.md` and `01b_curve.md`: the column bounds and curve counts at general scale a (A = 4a) and for
   arbitrary two-planes. Check the window η*(a) of (4).
2. `02_nesting.md`: the F3 nesting at general a and for arbitrary Π. Check:
   - the seeds, including the refined base for 51/140 < a ≤ 3/8;
   - the levels and thresholds;
   - the uniform degree;
   - the discarded-point exponents;
   - the outer comparison (14), k < 5T/56.
3. `03_sections.md`: the hyperplane parts (E_H, E_L) at general a and arbitrary Π.
4. `04_rates.md` (12): the profiles f_H, f_G with g(c) = (47 − 54c)/67, the depth-splitting branches below c₀, and the
   claim f(3/8) = 107/268. Then (13): the rate 121/47 for r = 2 and for all rounds, via the coset-tube criterion.
5. `05_obstruction.md`: the claims that F3-type comparisons cannot pass 121/47 or reach 8/3.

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
