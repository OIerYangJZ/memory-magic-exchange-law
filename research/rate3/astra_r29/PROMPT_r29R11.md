# Task for this session (research/rate3, round 29f, track R11: referee of the joint phase-frequency claim J3)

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
- Not yet reviewed. Use only as [CONDITIONAL: H1] or [CONDITIONAL: I8] if J3 relies on them: `astra_r29/H1/math/`,
  `astra_r29/I8/math/`.

## Under review: `research/rate3/astra_r29/J3/math/` (01_phase.md, 02_divisors.md, 03_counts.md, 04_obstruction.md)

1. `01_phase.md`: the joint frequency of the full width vector. Check:
   - (1) and the bin count of the next statement;
   - the alternative "either …" statement, with δ_joint = max{δ, (t₁ − max(u, d))_+, δ₂};
   - the extra terms v − w and t₁ − u for Hopf planes.
   Check every proof in full; this is the new step.
2. `02_divisors.md`: the seed cut (5), the merging of children's divisor lists (3), and bounded total degree.
3. `03_counts.md`:
   - the comparison of (3) with k_b < 3T_b/28 ⟺ 29b < 67a − 24;
   - the discarded-point bound (5) at each level;
   - the terminal allowances;
   - the profile (4), f(a) = (41 − 48a)/58 on [3/8, 18/43], and the covering step at a = 3/8;
   - f(3/8) = 23/58 and the fixed point 41/106;
   - the rate 106/41 for r = 2 and all rounds;
   - the negative controls.
4. `04_obstruction.md`: the equivalence with the maximal function A_j (< 9/232) and the bound A_j ≤ N^{14/232}.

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
