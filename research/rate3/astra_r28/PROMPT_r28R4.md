# Task for this session (research/rate3, round 28b, track R4: referee of the all-great-circles claim (full exchange rate))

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

## Under review: `research/rate3/astra_r28/S4be/math/` (main), then `research/rate3/astra_r28/S2be/math/amplifier.md` and `mixed.md` (secondary)

1. `moment.md`: the fourth-moment bound Σ_F A_F⁴ ≤ R^{8/5+o(1)} for tubes around ARBITRARY great circles. Check every
   K-rank d = 1, 2, 3, 4: the use of G2 (rank one), the claim that at least d−2 directions of V₁ lie in Π⊥, the volume
   bounds, the use of G3(a) in rank three (projected area and the covolume R^{y−X}), and the full exponent table.
2. `coarse.md` and `curves.md`: that the quadric lemma and (C) apply to an arbitrary great circle with ξ = 1/25.
3. `sections.md`: the hyperplane parts for arbitrary great circles, ranks 1–4, especially rank three.
4. `rate.md`: the bound (1); the width enlargement through the family of great circles 𝒞_β (the covering by
   R^{2(a−s)} tubes); the passage to T-counts (4); and the Gibbs/entropy argument (5) and (2) against the paper's proof of
   Theorem rate52. The final claim is that every α < 6000/2399 is an exchange rate in every round.
5. Secondary, if time remains: S2be `amplifier.md` (the dyadic factorisation X(n_t m) ⊂ X(n_h)X(n_{t−h}m) via
   O/πO ≅ M₂(F₂), and the transfer to the amplified kernel) and `mixed.md` (1)–(3).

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
