# Task for this session (research/rate3, round 29f, track R10: referee of the phase-frequency claim I8)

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
- Not yet reviewed. Use only as [CONDITIONAL: H1] if I8 relies on it: `astra_r29/H1/math/`.

## Under review: `research/rate3/astra_r29/I8/math/` (01_phase.md, 02_packets.md, 03_sections.md, 04_models.md, 05_rates.md)

1. `01_phase.md`: the binning count (1). The phase-frequency lemma (2): a width pattern (v, w) occurs on at most
   N^{a−η−δ_d} intervals, δ_d = (min(v, d) − w)_+, d = 1/2 − a. This is the key new step. Check its proof in full:
   the parametrisation of the packet form lattice by the phase, the transport statements (R_k, R_ζ), and the counting
   of phases at which the minima take given sizes.
2. `02_packets.md`: the packet bounds (1)–(2) at general a and arbitrary two-planes.
3. `03_sections.md`: the hyperplane parts.
4. `05_rates.md` (2)–(3): the profile f(a), including the branch (31 − 36a)/44 on [381/1040, 27/64], the values
   f(3/8) = 35/88 and f(31/80) = 31/80, and the inequalities (4)–(6) in its proof. Then the rate 80/31 for r = 2 and
   all rounds, and the optimality statement within the comparison class.
5. `04_models.md`: the claims that actual Hopf lattices realise (21, 21, 13, 1)T/56, and the phase-measure count
   N^{162/536} / N^{−24/536}.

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
