# Task for this session (research/rate3, round 23)

## Output rules (binding)

1. Write ONLY (a) mathematics: definitions, statements, derivations, proofs and explicit computations; and
   (b) computational code with its raw numerical output.
2. Write NO prose. That means no summaries, overviews, status reports, narrative, motivation, plans,
   literature discussion, READMEs, letters or commentary. Inside proofs, use only the connective words the
   mathematics needs.
3. Give every statement exactly one tag: [PROVED], [CONDITIONAL: <named hypothesis>], [NUMERICAL], [OPEN] or
   [FALSE: <counterexample>].
4. Add code comments only where a formula or an index convention needs one. Numerical output is raw tables
   (CSV, JSON or plain columns) with no interpretation text.
5. Write ONLY inside `./astra_out/`:
   - math goes in `astra_out/math/*.md` (Markdown with LaTeX);
   - code goes in `astra_out/code/`;
   - outputs go in `astra_out/data/`.
   Do not modify, move or delete any other file. Do not use the network or run git commands.
6. Your final message is the list of files you wrote, one per line, each followed by the tags of the statements
   it contains. Nothing else.

## Context files

Read them in this order. Open anything else only when a step needs it.

1. Your own checked results from rounds 21 and 22:
   - `research/rate3/astra_r21/math/`: `arcs.md`, `minor.md`, `computations.md`;
   - `research/rate3/astra_r22/math/`: `latitude.md`, `diagonal.md`, `bands.md`, `spectral.md`, `sampling.md`,
     `consequences.md`.
2. `research/rate3/PROGRESS.md`: rounds 21 and 22.
3. Code:
   - `research/rate3/astra_r22/code/spectral.c` and `spectral.py`: the quarter-turn recurrence and the pole
     recurrence, validated to j = 65536;
   - `research/rate3/astra_r21/code/`: arithmetic axes, d_h, the sampling families, word enumeration for t ≤ 30;
   - the spectral cache `research/rate3/numerics/data/astra_spectral/spectral_data/` (even j ≤ 1000).
4. Data:
   - `research/rate3/astra_r21/data/`: `pairs.csv`, `axes.csv` and `energy.csv` (unzipped next to the `.gz`);
   - `research/rate3/astra_r22/data/`.

## Established facts (do not re-derive)

- SF(δ) gives every rate < min(3, 5/2+δ) (arcs.md A2.3).
- With one endpoint fixed at ẑ, SF(δ) gives the same for r = 2, i.e. for Conjecture SA.
- SF_minor(h, K/J, δ) ⟺ SF(δ) for fixed h and K (minor.md C2.2).
- Pole: U_t(J) := E_t(J; ẑ, ẑ)/(NJ) ≈ 0.1·(log₂J)² for 2^{12} ≤ J ≤ 2^{16} on five curves J = N^κ, computed by two
  exact methods. The J-power model fails on holdout.
- Round 21, over 5297 sampled pairs with t ≤ 30 and J ≤ 2000: E/(NJ) ≤ 0.51·t.

## Task: power or polylog for the supremum over pairs (one sub-goal)

Decide numerically whether S_t(J) := sup_{x,y} E_t(J;x,y)/(NJ) grows like a power of J or polylogarithmically,
up to J ≈ 2^{14}–2^{16}, on the curves J = N^{1/3} and J = N^{2/5}. Give priority to the r = 2 slice
S²_t(J) := sup_x E_t(J; ẑ, x)/(NJ).

### Part G1: method (mathematics)

G1.1. Generalise the round-22 recurrence to arbitrary endpoints: q_{j,t}(x,y) = ⟨Pe_x, U_t(A_j/√8) Pe_y⟩, using
Clifford-projected evaluation vectors in the cosine basis. For the r = 2 slice, compute v_t = U_t(A_j/√8)Pe_ẑ once
per degree, then evaluate ⟨Pe_x, v_t⟩ for many x. For general pairs, block several sources y together.

G1.2. State and prove what a finite scan certifies. E_t(J; ·, y) is a polynomial of degree ≤ J (minor.md C2 and
Bernstein). Give a rigorous bound for the sup over a region in terms of the maximum over a mesh of a stated
spacing, and use it wherever the mesh is affordable (moderate J). Elsewhere, state exactly what was sampled.

### Part G2: computation

G2.1. Validate against round 21 (`energy.csv`, word enumeration at t ≤ 30) and against the pole values of round 22.

G2.2. r = 2 slice, for x ranging over:
- a fundamental domain of the 24-element Clifford group, at the densest mesh the compute allows;
- every arithmetic point of height ≤ 12 and its neighbourhood, at distances K/J for K ∈ [1/4, 64];
- local maximisation (gradient or Newton on the explicit trigonometric expression) started from the best
  mesh and arithmetic candidates.
Record the arg-max location at each (t, J): its nearest arithmetic point, that point's height, and the distance
times J.

G2.3. General pairs: the round-21 families, the diagonal (a, a) and the near-diagonal (a, a′) at arithmetic points
a of height ≤ 8, random generic pairs, and local maximisation in both endpoints from the best candidates.

G2.4. Use J = 2^{10}, 2^{11}, …, as far as feasible, on both curves. Fit the models a·t^b, a·J^c and a·(log₂J)^b to
S_t(J) and S²_t(J), with holdout on the largest J. Compare S²_t(J) and S_t(J) with the pole value U_t(J).

### Part G3: consequences (mathematics)

State what the outcome implies, via arcs.md A2.3 and minor.md C2.2, for SF(δ), for r = 2 / SA and for rounds ≥ 3.
If the supremum is attained near low-height arithmetic points, state the exact structure that a proof of SF would
have to handle there, in terms of round 22's latitude / norm-form description, generalised to arithmetic axes.

## Compute

- Machine: Apple M5 Max, 18 cores, 36 GB RAM, macOS. Keep every single run under 4 hours and its resident memory
  under 28 GB. `nice` is not permitted in your sandbox; that is fine.
- C with OpenMP (verified):
  `clang -O3 -Xpreprocessor -fopenmp -I/opt/homebrew/opt/libomp/include -L/opt/homebrew/opt/libomp/lib -lomp`.
- Python: use `/Users/yangjinze/miniforge3/bin/python3` (numpy 2.5.5, scipy 1.18.1, mpmath 1.4.1). Install
  nothing.
