# Task for this session (research/rate3, round 24, track B)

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

- `research/rate3/HANDOFF.md`: §1, §2, §4, **§5 (routes already tried, and where each stops)**, and §5d–§5g.
- `research/rate3/PROGRESS.md`: rounds 14, 15, 16, 18, 20, 21 and 22.
- Your own checked results:
  - `research/rate3/astra_r21/math/`: `arcs.md`, `minor.md`;
  - `research/rate3/astra_r22/math/`: all files.
- The earlier Astra notes: `research/rate3/astra_sf_proof.md`, `astra_spectral_notes.md`, `astra_longpair.md`,
  `astra_offdiag.md` and `astra_endpoint_attempt.md`.
- `research/rate3/NOTES.md`: §2, §7, §9, §10(A), §12(b), §13, §14 and §16.
- `main.tex`: Theorem `thm:clifford` with Appendix `app:clifford`; Theorem `thm:rate52` with Appendix E (the
  determinant method).

## The target (r = 2, i.e. Conjecture SA beyond 5/2)

Notation as in `astra_r21/math/arcs.md` and `astra_r22/math/latitude.md`: N = 2^t, D_t is the state set, and
E_t(J; x, y) is the square function.

**Target T.** Prove any statement that implies an unconditional r = 2 exchange rate > 5/2. Two sufficient forms:

- **(T1), single scale.** There are fixed β > 5/2 and δ > 0 such that, with J = N^{1/β},
  sup_{x∈S²} E_t(J; ẑ, x) ≤ N^{o(1)}·(J² + N·J^{3/2−δ}). By arcs.md A2.2–A2.3 with λ = 1, this gives every r = 2
  rate < min(β, 5/2+δ).
- **(T2), direct cap form.** There is a fixed β > 5/2 such that #{p ∈ D_t : d(p, x) ≤ ε} ≤ N^{o(1)}(1 + Nε²)
  uniformly in x, for ε ≥ N^{−1/β}.

Known facts:
- Ramanujan gives only E ≤ (t+1)²NJ², i.e. rate 2.
- (T1) with δ = 0 (rate 5/2) is NOT known in square-function form. The 5/2 is proved only in cap form, by the
  determinant method.
- So (T1) needs a saving of J^{1/2+δ} over Ramanujan at J ≈ N^{2/5}.
- Numerically E_t(J; ẑ, x)/(NJ) ≤ 0.51·t at every sampled x for t ≤ 30, and the pole value is ≈ 0.1·(log₂J)² up
  to J = 2^{16}.
- The average over x is provable: ∫E_t(J; ẑ, x) dσ(x) ≪ (1+t)²NJ.

## Requirements

- Every step must fail for the two negative controls of `astra_sf_proof.md` §6 (Ã = 2I and ρ_t). Name the step at
  which the true Hecke structure at P^t enters.
- Take the sup over x, with no averaging in x. The main term must cancel to the required relative precision.
- If the argument reduces to a route listed in HANDOFF §5, or to a statement known to be open (for example the
  short-window additive divisor problem over Q(√2) beyond Kuznetsov), write that reduction as a [PROVED]
  implication, tag the open input [OPEN] or [CONDITIONAL], and move on to the next idea within your track.
- If T is not reached, end with: (i) the strongest [PROVED] statements obtained; and (ii) the exact [OPEN]
  statement at which the track stops, with all exponents explicit.

## Compute (another job is running on this machine)

- Use at most 2 threads per process, at most 4 GB resident memory, at most 1 hour per run, and at most 500 MB of
  files in total. `nice` is not permitted in your sandbox.
- C: `clang -O3` (OpenMP via `-Xpreprocessor -fopenmp -I/opt/homebrew/opt/libomp/include
  -L/opt/homebrew/opt/libomp/lib -lomp`).
- Python: `/Users/yangjinze/miniforge3/bin/python3` (numpy, scipy, mpmath). Install nothing.
- Reusable code lives in `research/rate3/astra_r21/code/`, `research/rate3/astra_r22/code/` and
  `research/rate3/numerics/`.

## Track B: sup over x against average over x (amplification)

- **The quantity.** E_t(J; ẑ, x) = Σ_j |Π_j μ_t(x)|²/(2j+1), with μ_t = (1/6)Σ_{p∈D_t} δ_p. Its average over x is
  ≪ (1+t)²NJ, which is provable. So (T1) is a sup-norm problem for the Hecke-ball average μ_t, smoothed at scale 1/J.
- **Your lever: odd primes.** Use the Hecke operators at odd primes ℓ. These come from elements of the maximal order
  O of (−1,−1)_{Q(√2)} of norm 2^a·ℓ^b, and they commute with the 2-adic Hecke operators. Build an amplifier
  localised at x, in the style of Iwaniec–Sarnak, applied to Σ_j |Π_j μ_t(x)|²/(2j+1) or to the cap count directly.
  Combine it with the counting of elements of O of norm 2^a ℓ^b that nearly fix x (geometry of numbers in O;
  Marshall-type and KNS-type lemmas).
- **Earlier attempt.** An auxiliary-prime amplification was tried before and stopped (NOTES §9; PROGRESS round 19,
  "007 的机制"). First identify, as a [PROVED] statement, exactly where that attempt lost a power. Then state whether
  the pointwise square-function formulation, with μ_t a fixed vector rather than a tube count, avoids that loss.
- **Calibration.** Calibrate the counting lemma numerically for small t, using the existing code.
