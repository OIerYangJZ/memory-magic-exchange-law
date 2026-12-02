# Task for this session (research/rate3, round 26, track Z)

## Output rules (binding)

1. Write ONLY (a) mathematics: definitions, statements, derivations, proofs and explicit computations; and
   (b) computational code with its raw numerical output.
2. Write NO prose. That means no summaries, overviews, status reports, narrative, motivation, plans,
   literature discussion, READMEs, letters or commentary. Inside proofs, use only the connective words the
   mathematics needs.
3. Give every statement exactly one tag: [PROVED], [CONDITIONAL: <named hypothesis>], [NUMERICAL], [OPEN] or
   [FALSE: <counterexample>]. A cited published theorem is used as [CONDITIONAL: <author, title, theorem number>]
   unless you prove it.
4. Add code comments only where a formula or an index convention needs one. Numerical output is raw tables
   (CSV, JSON or plain columns) with no interpretation text.
5. Write ONLY inside `./astra_out/`:
   - math goes in `astra_out/math/*.md` (Markdown with LaTeX);
   - code goes in `astra_out/code/`;
   - outputs go in `astra_out/data/`.
   Do not modify, move or delete any other file. Do not use the network or run git commands.
6. Your final message is the list of files you wrote, one per line, each followed by the tags of the statements
   it contains. Nothing else.

## The seven open statements (all checked reductions; each implies an unconditional r = 2 rate > 5/2)

| id | statement | file | implies |
|---|---|---|---|
| S1 | G5 | `research/rate3/astra_r24/A/math/reduction.md` (G3, G5) | 13/5 |
| S2 | amplified centred coefficient: a power saving J^{1.7d} at non-resonant x | `research/rate3/astra_r24/B/math/endpoint.md`, final [OPEN]; `localization.md` L2–L6, P3, P4 | 5/2 + d |
| S3 | R6 | `research/rate3/astra_r24/C/math/remainder.md` (R1–R6) | 11/4 |
| S4 | D0.6 | `research/rate3/astra_r25/D/math/main.md` (D0.3–D0.6) | 300/119 |
| S5 | E3 (pole) and E11 (uniform) | `research/rate3/astra_r25/E/math/main.md` (E1–E11) | E11 ⇒ 13/5 |
| S6 | signed first differences at depth ⌊2t/13⌋ | `research/rate3/astra_r25/F/math/main.md`, final [OPEN] | 13/5 |
| S7 | congruence-restricted excess ≤ N^{31/22}, or OPEN 7 | `research/rate3/astra_r25/G/math/main.md` | 11/4 or 13/5 |

Relations already proved:
- E10: max_j T_j ≤ N^{10/13} ⟺ max_j V_j ≤ N^{10/13}, i.e. S5 (E11) ⟺ the V_j form of S1.
- F Cor 6: the premise of S6 implies G5.
- G §6: G5 implies OPEN 7.
- S5 (E3) is the pole case of S3; at the pole it does not move the rate.

## Context

Open further material only when a step needs it.

- `research/rate3/HANDOFF.md`: §1, §2, §4, §5, §5d–§5i.
- `research/rate3/PROGRESS.md`: rounds 21–25.
- `research/rate3/astra_r21/math/`, `astra_r22/math/`, `astra_r23/math/`, `astra_r24/*/math/`, `astra_r25/*/math/`.
- `main.tex`: Theorem `thm:clifford`, Theorem `thm:rate52` and Appendix E.

Established barriers (any attempt must avoid these or explain how it escapes them):
- Coefficient-blind methods (large sieve, duality, absolute values over latitudes) stop exactly at 5/2 (24A F3).
- Sensitivity to weights at relative precision N^{−1/52} (24A G4; 25F Prop 5a).
- Two-step p-adic van der Corput is insufficient (25F Lemma 1).
- The determinant-method constraints are blind to the Diophantine type of the centre (25D D2.3).
- Weil / Kuznetsov: at most √Q per Kloosterman sum after short-shift completion (25E spectral.md S5–S6).
- Old auxiliary-prime amplification loses r^{−2} (24B).
- Every argument must fail for the negative controls Ã = 2I and ρ_t.

## Task (one sub-goal)

1. **Rank** the seven statements, and their ε-weakenings (the same statement with target rate 5/2 + ε, i.e. the
   minimal saving), from easiest to hardest, using the criterion of your track below. Write the ranking as a table
   in which every entry is justified by a [PROVED] implication, an explicit exponent computation, or a
   [CONDITIONAL] citation.
2. **Attack** the easiest one, in its ε-weakened form if that is easier, aiming at a [PROVED] statement implying a
   rate > 5/2. Use the full power of your reasoning.
3. If it is not proved, give: (i) the strongest [PROVED] partial result; (ii) the exact [OPEN] remainder with all
   exponents; (iii) whether the remainder is strictly weaker than the original statement, as a [PROVED] implication.

## Compute

- Use at most 6 threads per process, at most 8 GB resident memory, at most 2 hours per run, and at most 1 GB of
  files in total. `nice` is not permitted in your sandbox.
- C: `clang -O3` (OpenMP via `-Xpreprocessor -fopenmp -I/opt/homebrew/opt/libomp/include
  -L/opt/homebrew/opt/libomp/lib -lomp`).
- Python: `/Users/yangjinze/miniforge3/bin/python3` (numpy, scipy, mpmath). Install nothing.
- Reusable code lives under `research/rate3/astra_r2*/` and `research/rate3/numerics/`.

## Track Z: ranking criterion = distance from existing technology

- For each statement, identify the closest published theorems: shifted convolution sums and the additive divisor
  problem in short windows; sums of Kloosterman sums over moduli (Deshouillers–Iwaniec, Kuznetsov over number
  fields); Hardy–Littlewood for binary forms; lattice points on spheres in small caps (Bourgain–Rudnick–Sarnak);
  the depth aspect (Milićević); bounds beyond one point per cell (Bombieri–Pila, Heath-Brown, Walsh); and others.
  State each as a precise [CONDITIONAL] input, with its exponents.
- Write the missing piece as an exact mathematical statement.
- "Easiest" means the smallest missing piece relative to existing theorems. Prefer a statement where a known
  theorem, applied in a new arrangement, could suffice.
