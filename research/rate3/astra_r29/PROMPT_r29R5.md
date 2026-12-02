# Task for this session (research/rate3, round 29b, track R5: referee of the all-rounds claim F1)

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

## Under review: `research/rate3/astra_r29/F1/math/` (01_sections.md, 02_tubes.md, 03_exchange.md)

1. `03_exchange.md` (1): depth splitting for coset tubes, U_{u+n}(e) ≤ 36·2^u U_n(e). Check the count of 𝒲_u, the
   factorisation of minimal words, the left invariance of the coset family 𝒢, and that U_t is the quantity that the
   proof of Theorem rate52 needs in every round 1 ≤ i < r (projective distance, radius ε, the conditional tube
   C_j(M, Z) ∈ 𝒢).
2. `03_exchange.md` (2)–(3) and the Gibbs/round argument: the conversion U_k(2^{−ak}) ≤ 2^{bk} ⟹ (0, 5(1+τ)/2) ⊂ 𝔯_all,
   compared line by line with the proof of Theorem rate52.
3. `02_tubes.md` (1): the auxiliary-polynomial determinant for an arbitrary real two-plane Π (frame, column-degree
   sums A_D, B_D, the window), the successive-minima widths (3), and whether every hypothesis of the S4ga divisor,
   curve, projection and slicing estimates holds for arbitrary Π. In particular, check whether any of them uses a
   property specific to Hopf planes (for example right multiplication by k). Also check the identification of coset
   tubes with tubes around Π ∩ S³, and the passage from U_k to A_t through the Appendix E numerator representation.
4. `01_sections.md`: lemma (1) (projected lattice, dual covolume, the Minkowski body, the use of (H3) and E5); bound (2)
   in every K-rank d = 1, 2, 3, 4 (G2 in rank one, (1) in rank three, the sectional volumes, the exponent table, the
   small-set and Hölder steps), for all 0 ≤ ξ ≤ 1/5; and (8), the box-determinant argument at mesh v = (log R)^{−1/2}.
5. `02_tubes.md` (4): whether the S4al packet bound applies to arbitrary Π.
6. Final theorems: (0, 4551/1808) ⊂ 𝔯_all; (0, 81/32) ⊂ 𝔯_all conditional on S4al.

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
