# Task for this session (research/rate3, round 28, track S4ga)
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

## Context

Open further material only when a step needs it.

- `research/rate3/HANDOFF.md`: §1, §2, §5, §5h–§5k.
- `research/rate3/PROGRESS.md`: rounds 24–27.
- New mechanism, claimed in round 27 and pending independent review:
  - `research/rate3/astra_r27/S4a/math/` (coarse.md, curves.md, sections.md, rate.md);
  - `research/rate3/astra_r27/S4c/math/`.
  Use their statements only as [CONDITIONAL: S4a] or [CONDITIONAL: S4c] unless you re-prove the step you use.
- Verified inputs:
  - fourth-moment phase-cell bound `research/rate3/astra_r26/Y/math/phase.md`;
  - Appendices E–G of `main.tex`.
- Earlier checked material: `research/rate3/astra_r24/*/math/`, `astra_r25/*/math/`, `astra_r26/*/math/`; also
  `astra_r27/*/math/` (S4b, S4d, S4e: coefficient-blind / local-only / old-ingredient methods stop at 7/15; S2a–e: failed,
  each with a black-box model).

## Targets

- **C*(τ):** a uniform critical-scale cap bound sup_x #(D_t ∩ B(x, N^{−2/5})) ≤ N^{2/5−τ}, giving r = 2 rate 5/2 + 5τ/2.
  S4a claims τ = 1/40000.
- **S4 / D0.6:** a saving of N^{1/50} over N^{7/15} at badly approximable centres, giving 300/119.
- **S2(d):** a_t ≤ J^{−1/4−d/2} at non-resonant badly approximable x, giving 5/2 + d. Z (7) gives S2(d) from C*(τ) for
  d ≤ 5τ/3.
- **r ≥ 3:** the same cap/tube saving for tubes around ALL great circles (cosets G₁R_zG₂, i.e. the tubes of Theorem
  rate52). This gives the full exchange rate > 5/2.

Every argument must fail for the negative controls Ã = 2I and ρ_t, and must use global integrality where the
round-27 consistency results (S4b, S4d, S4e) show it is needed.

## Task (one sub-goal)

Prove your track's target below. If not proved, end with:
- (i) the strongest [PROVED] or [CONDITIONAL: S4a/S4c] partial result;
- (ii) the exact [OPEN] remainder, with exponents;
- (iii) a [PROVED] or [FALSE] statement on whether your method can give more.

## Your target: C*(τ), with τ larger, via surfaces rather than slices

- Points of a phase interval lie on the surface S³ ∩ {G = 0} (degree 4 in A⁴) over Q(√2).
- Apply bounds for integral points on surfaces over number fields directly: dimension growth, the determinant method
  for surfaces, counts of points on surfaces of degree d in boxes, all with both embeddings.
- Handle the lines and conics on the surface (which give hyperplane-type exceptions) through the global-integrality
  analysis of S4a `sections.md`.
- Compare the exponent you obtain with the slicing route.
