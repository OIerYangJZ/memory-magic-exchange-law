# Task for this session (research/rate3, round 25, track D)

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

Open further sections only when a step needs them.

- `research/rate3/HANDOFF.md`: §1, §2, §4, **§5 (routes already tried, and where each stops)**, and §5d–§5h.
- `research/rate3/PROGRESS.md`: rounds 14, 15, 16, 20, 21, 22 and 24.
- Checked results from rounds 21, 22 and 24:
  - `research/rate3/astra_r21/math/`;
  - `research/rate3/astra_r22/math/`;
  - `research/rate3/astra_r24/A/math/`, `astra_r24/B/math/` and `astra_r24/C/math/`.
- The earlier Astra notes: `research/rate3/astra_sf_proof.md`, `astra_longpair.md`, `astra_offdiag.md` and
  `astra_endpoint_attempt.md`.
- `research/rate3/NOTES.md`: §2, §3, §7, §8, §9, §10, §12, §13, §14 and §16.
- `main.tex`: Theorem `thm:clifford` with Appendix `app:clifford`; Theorem `thm:rate52` with Appendix E (the
  determinant method).

## Setting and what counts as success

Notation is as in `astra_r21/math/arcs.md`, `astra_r22/math/latitude.md` and the round-24 files: N = 2^t, D_t is the
state set, E_t(J;x,y) is the square function, and the cap count is #(D_t ∩ B(x,e)).

**Success** is a [PROVED] statement implying an unconditional r = 2 exchange rate > 5/2, with the rate stated. Any
one of the following suffices:
- (T1) or (T2) of round 24;
- G5 in `astra_r24/A/math/reduction.md`, which gives 13/5;
- R6 in `astra_r24/C/math/remainder.md`, which gives 11/4;
- the OPEN statement at the end of `astra_r24/B/math/endpoint.md`, which gives 5/2+d;
- any weaker variant of these that still implies some rate > 5/2.

The pole case PC(κ) (`astra_r22/math/bands.md`, D1.4d) may be used as a calibration and stepping stone. By itself
it does not move the rate.

Core obstruction (A1): a one-sided upper bound for a pair-correlation sum of one Hecke orbit at one prime, at scale
1/J, beyond square root.

Established facts:
- Coefficient-blind methods (large sieve, duality, absolute values over latitudes) stop exactly at 5/2
  (`astra_r24/A/math/family.md`, F3).
- Any proof must be sensitive to weights at relative precision N^{−1/52} (G4).
- Any proof must fail for the negative controls Ã = 2I and ρ_t (`astra_sf_proof.md` §6).

## Requirements

- Take the sup over the centre x, with no averaging in x. The main term must cancel to the required precision.
- State the key new input as a formal lemma at the start of your main file.
- If the argument reduces to a route listed in HANDOFF §5, or to a known open problem, write the reduction as a
  [PROVED] implication, tag the open input, and move on to the next idea within your track.
- If success is not reached, end with: (i) the strongest [PROVED] statements obtained; and (ii) the exact [OPEN]
  statement at which the track stops, with all exponents explicit.

## Compute (another job is running on this machine)

- Use at most 2 threads per process, at most 2 GB resident memory, at most 1 hour per run, and at most 300 MB of
  files in total. `nice` is not permitted in your sandbox.
- C: `clang -O3` (OpenMP via `-Xpreprocessor -fopenmp -I/opt/homebrew/opt/libomp/include
  -L/opt/homebrew/opt/libomp/lib -lomp`).
- Python: `/Users/yangjinze/miniforge3/bin/python3` (numpy, scipy, mpmath). Install nothing.
- Reusable code lives in `research/rate3/astra_r21/code/`, `astra_r22/code/`, `astra_r24/*/code/` and
  `research/rate3/numerics/`.

## Track D: the new major-arc tools against the determinant method

Tools:
- `astra_r24/C/math/caps.md`, C1: #(D_t ∩ B(x,e)) ≤ N^{o(1)}(1 + N·e·D_x(e)), where
  D_x(e) = inf_{0≠a∈R³} H(a)(e + d_x(a));
- `astra_r24/B/math/localization.md`, L1: caps near axes of quaternions of norm M.

At the critical scale e = N^{−2/5}, C1 already beats the determinant bound N^{2/5} by a power at every centre with
D_x(e) ≤ N^{−1/5−κ}.

D1. Make the dichotomy exact. For β = 5/2 + d, determine the set of centres where C1, L1 and Theorem `thm:clifford`
give #(D_t ∩ B(x, N^{−1/β})) ≤ N^{1/β−κ}. Describe its complement through the Diophantine type of x.

D2. Read the proof of Theorem `thm:rate52` and Appendix E closely. Identify the configurations at which the
determinant bound is sharp, i.e. one point per cell. Decide, as a [PROVED] or [FALSE] statement, whether those
configurations force small D_x(e), or proximity to the axis of a quaternion of small norm. If they do, combine the
two regimes into an unconditional rate > 5/2.

D3. Numerics, for τ ≤ 30 at the critical scale: compute D_x(e) by lattice reduction for the richest caps found by the
existing code (`numerics/caps.c`, `astra_r21/code/`). Tabulate cap count/volume against D_x(e)/N^{−1/5}.
