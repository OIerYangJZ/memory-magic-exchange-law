# Task for this session (research/rate3, round 28, track R: referee)

You are an independent referee. Check three arguments step by step. Your job is to find errors, not to confirm.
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

## Compute (eight other sessions share this machine)

- Use at most 2 threads per process, at most 2.5 GB resident memory, at most 1 hour per run, and at most 300 MB of
  files in total. `nice` is not permitted in your sandbox.
- C: `clang -O3` (OpenMP via `-Xpreprocessor -fopenmp -I/opt/homebrew/opt/libomp/include
  -L/opt/homebrew/opt/libomp/lib -lomp`).
- Python: `/Users/yangjinze/miniforge3/bin/python3` (numpy, scipy, mpmath). Install nothing.

## Material

Read only what a step needs from the following.

- Under review:
  - `research/rate3/astra_r27/S4a/math/`: `coarse.md`, `curves.md`, `sections.md`, `rate.md` (and `layers.md`, `moment.md`
    where `rate.md` uses them);
  - `research/rate3/astra_r27/S4c/math/`: `packets.md`, `curves.md`, `sections.md`, `main.md`.
- Cited inputs (statements may be used as given):
  - `main.tex`, Appendices E–G (Lemmas E1–E5, F1–F5, G1–G3, (H1)–(H3)) and Theorem `thm:rate52`;
  - the fourth-moment phase-cell bound `research/rate3/astra_r26/Y/math/phase.md`;
  - D0.2–D0.4 in `research/rate3/astra_r25/D/math/main.md`;
  - the S4 reduction and depth splitting: `research/rate3/astra_r26/Y/math/ranking.md`, `astra_r26/Z/math/endpoint.md` (7);
  - C1: `research/rate3/astra_r24/C/math/caps.md`.

## Targets

**R1. Quadric lemma.** S4a `coarse.md`, first [PROVED] block; S4c `packets.md` (1).
- Re-derive the 14-monomial basis modulo the sphere equation.
- Re-derive the exponent sums ((6,4,6,6) and (4,6,6,6)) and the determinant bound.
- Prove that the change-of-basis matrix between the integral monomial columns and the local monomial columns, and
  its inverse, are uniformly bounded.
- Check the exponent arithmetic and the integrality of D.

**R2. The curve bound (C).** S4a `curves.md` and S4c `curves.md`.
- Check the bidegree factorisation on P¹×P¹ and the treatment of every factor type.
- Check that deg_Y P = 4 and that P is irreducible.
- Check the graph decomposition and the derivative bounds near endpoints.
- Check the determinant estimate in both embeddings, the exponent 2A/C(h,2) → 1/2, the lifts per projected point,
  and uniformity in both quadrics.
- Then test (C) numerically on explicit small instances: random pairs of quadrics over Q(√2), counting points of
  Z[√2]³ with both embeddings ≤ H for increasing H, and comparing the counts with H^{1/2}.

**R3. Hyperplane parts and assembly.**
- S4a: `sections.md` (1); `coarse.md`, third [PROVED] block; `rate.md`.
- S4c: `sections.md` (4)–(10); `packets.md` (2)–(3); `main.md`.
- Check every application of F2, F3, F4, F5 (body only), G3(b), H3 and E5 within its hypotheses, at a₀ = 8/5 and the
  stated box and interval sizes.
- Check every exponent inequality and every table entry.
- Check the final conversion to a rate: cap bound ⇒ rate, covering, and depth splitting.

## Output format

- For every step, write either:
  - a self-contained re-derivation tagged [PROVED];
  - an explicit counterexample, or parameter values where the step fails, tagged [FALSE: ...]; or
  - the exact missing inequality tagged [OPEN].
- End with one tagged statement per target R1, R2 and R3, and one per final theorem (the S4a rate and the S4c rate),
  each [PROVED], [FALSE] or [OPEN].

Use reasoning effort to the full. Prefer finding a single decisive error over listing minor ones.
