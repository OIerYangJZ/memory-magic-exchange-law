# Task for this session (research/rate3, round 27, track S4e)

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

## The two targets (both checked reductions)

**S4** (`research/rate3/astra_r25/D/math/main.md`, D0.3–D0.6): uniformly over centres x with
D_x(N^{−2/5}) > N^{−21/100},
  P_t(x) − (2M_tA_x − M_t²)/⌈N^{1/3}⌉ ≤ N^{67/150+o(1)}   ⇒ every r = 2 rate < 300/119.
- Proved baseline (checked step by step): ≤ N^{7/15+o(1)}, from the fourth-moment phase-cell bound
  Σ_F a_F⁴ ≤ N^{2/5+o(1)} (`research/rate3/astra_r26/Y/math/phase.md`).
- ε-form (`astra_r26/Y/math/ranking.md`): exponent 7/15 − 4ε/5 suffices for every rate < 5/2 + ε. Any power saving
  N^{−κ} over N^{7/15} on these centres therefore beats 5/2.
- Pairs with close conjugates are already handled (D0.3: planar, N^{o(1)}).

**S2** (`research/rate3/astra_r24/B/math/localization.md` L1–L6, `endpoint.md` P3–P4): for some fixed 0 < d ≤ 1/10,
with β = 5/2 + d, J = N^{1/β}, an amplifier of odd primes of norm in [L, 2L], L = J^{d/4}, and non-resonant,
badly approximable x,
  a_t(x) ≤ J^{−1/4−d/2+o(1)}   ⇒ every r = 2 rate < 5/2 + d.
- Proved baseline: a_t ≤ J^{−1/4+d+o(1)} (`astra_r26/Y/math/endpoint.md` (1); `astra_r26/Z/math/endpoint.md` (1)).
  The required saving is J^{3d/2}.
- Equivalent forms: Z (6) (high-frequency part on the exceptional set Ω_t, whose Hausdorff dimension is
  ≤ 1/2 + d); Y (5) and (7).
- Amplified C1: K_t(x) ≪ N^{o(1)}(1 + N L² r D_x(r)) (Z (2)).
- (∃d > 0: S2(d)) ⟺ a power saving in the critical-scale cap count (Z (7)).

## Context

Open further material only when a step needs it.

- `research/rate3/HANDOFF.md`: §1, §2, §5, §5d–§5j.
- `research/rate3/PROGRESS.md`: rounds 24–26, including the review of Y's phase.md at the end of round 26.
- `research/rate3/astra_r24/*/math/`, `astra_r25/*/math/`, `astra_r26/*/math/`; also `astra_r21/math/` and
  `astra_r22/math/`.
- `main.tex`: Theorem `thm:clifford`, Theorem `thm:rate52`, and Appendices E–G (Lemmas E1–E5, F1–F5, G1–G3,
  (H1)–(H3)).

Established barriers (avoid them or prove how you escape them):
- Coefficient-blind methods stop exactly at 5/2 for G5 (24A F3).
- Sensitivity to weights at precision N^{−1/52} (24A G4, 25F Prop 5a).
- Two-step p-adic van der Corput is insufficient (25F).
- The determinant constraints are blind to the Diophantine type of the centre (25D D2.3).
- Weil / Kuznetsov: √Q per Kloosterman sum (25E).
- Old auxiliary-prime amplification loses r^{−2} (24B).
- Diagonal Cauchy fails (round 16).
- Every argument must fail for the negative controls Ã = 2I and ρ_t.

## Task (one sub-goal)

Prove a [PROVED] statement implying an unconditional r = 2 rate > 5/2 through YOUR target and YOUR method (below).
Any positive power saving over the baseline suffices.

If not proved, end with:
- (i) the strongest [PROVED] partial result;
- (ii) the exact [OPEN] remainder, with exponents;
- (iii) a [PROVED] or [FALSE] statement on whether your method can in principle give a power saving (for example a
  black-box model satisfying every input you used, together with the baseline exponent).

## Compute (nine other sessions share this machine)

- Use at most 2 threads per process, at most 2.5 GB resident memory, at most 1 hour per run, and at most 300 MB of
  files in total. `nice` is not permitted in your sandbox.
- C: `clang -O3` (OpenMP via `-Xpreprocessor -fopenmp -I/opt/homebrew/opt/libomp/include
  -L/opt/homebrew/opt/libomp/lib -lomp`).
- Python: `/Users/yangjinze/miniforge3/bin/python3` (numpy, scipy, mpmath). Install nothing.
- Reusable code lives under `research/rate3/astra_r2*/` and `research/rate3/numerics/`.

## Your target: S4. Your method: optimise the existing unconditional ingredients, or prove that they are insufficient

The ingredients:
- Y's L⁴ cell bound;
- Z's max-occupancy bound N^{11/45} (`astra_r26/Z/math/ranking.md` (8));
- D0.1 (four numerators);
- D0.3 (planar close-conjugate clusters);
- C1 and L1;
- Theorem rate52 and its tube form;
- depth splitting (`astra_r26/Y/math/ranking.md`).

Either combine them (interpolation, depth splitting at several depths, dyadic decompositions in conjugate distance
and in phase) to beat N^{7/15} by a power on badly approximable centres, or construct an explicit configuration on
the fixed-norm shell (or a black-box model) that satisfies all of these ingredients and has centred count ≥ N^{7/15−o(1)}.
