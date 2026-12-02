# Task for this session (research/rate3, round 28b, track R2: referee of the τ = 1/80 claim)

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

## Compute (five other sessions share this machine)

- Use at most 2 threads per process, at most 2.5 GB resident memory, at most 1 hour per run, and at most 300 MB of
  files in total. `nice` is not permitted in your sandbox.
- C: `clang -O3` (OpenMP via `-Xpreprocessor -fopenmp -I/opt/homebrew/opt/libomp/include
  -L/opt/homebrew/opt/libomp/lib -lomp`).
- Python: `/Users/yangjinze/miniforge3/bin/python3` (numpy, scipy, mpmath). Install nothing.

## Material

Read only what a step needs.

- Cited inputs, whose statements may be used as given:
  - `main.tex`, Appendices E–G (Lemmas E1–E5, F1–F5, G1–G3, (H1)–(H3)) and Theorem `thm:rate52`, together with its proof and
    the Gibbs lemma;
  - the fourth-moment phase-cell bound `research/rate3/astra_r26/Y/math/phase.md` (checked);
  - D0.2–D0.4 in `research/rate3/astra_r25/D/math/main.md`;
  - C1: `research/rate3/astra_r24/C/math/caps.md`;
  - depth splitting and the S4 reduction: `research/rate3/astra_r26/Y/math/ranking.md`, `astra_r26/Z/math/endpoint.md`.
- The degree-two quadric lemma and the degree-two curve bound (C) (`research/rate3/astra_r27/S4a/math/coarse.md` first
  block, `astra_r27/S4a/math/curves.md`) are under separate review. Use them as [CONDITIONAL: base quadric lemma] and
  [CONDITIONAL: base (C)] wherever the material under review relies on them.

## Under review: `research/rate3/astra_r28/S4al/math/`

1. `packets.md`: the degree-d auxiliary polynomial modulo the sphere vanishing on packets of N^η cells for
   η < (d−1)/(20(d+2)). Check the monomial basis modulo the sphere in degree ≤ d, its count, the exponent sums, the
   determinant bound in both embeddings, and the uniform boundedness of the basis change and of its inverse. Then check
   (2): the packet decomposition and the exponent 3η/4 outside at most d hyperplanes.
2. `global.md`: the quartic estimate (2).
3. `algebra.md`: the fixed-degree curve bound (C) and its exponent 4η/5 for components of degree ≥ 6.
4. `sections.md` (1): the hyperplane parts at packet length N^{−2/5+η}, through F2, F4, F5 (body), G3(b), H3, E5 and the
   fourth-moment input.
5. `main.md` and `reduction.md`: the assembly to sup_x #(D_t ∩ B(x,e)) ≤ N^{31/80}, Σ_I n_I² ≤ N^{53/120}, the rate 81/32
   (depth splitting and the two-round Gibbs reduction), and the ceiling model.

## Output format

- For every step of the material under review, write either:
  - a self-contained re-derivation tagged [PROVED];
  - an explicit counterexample, or parameter values where the step fails, tagged [FALSE: ...]; or
  - the exact missing inequality tagged [OPEN].
- Test numerically where a step makes a finite or checkable claim: exponent arithmetic in exact rationals, monomial
  counts, determinant bounds, curve and surface point counts on small explicit instances.
- End with one tagged statement per target listed below and one per final theorem, each [PROVED], [FALSE] or [OPEN].

You are an independent referee. Your job is to find errors, not to confirm. Use reasoning effort to the full.
Prefer finding a single decisive error over listing minor ones.
