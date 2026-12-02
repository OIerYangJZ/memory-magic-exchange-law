# Task for this session (research/rate3, round 22)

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

1. `research/rate3/astra_r21/math/arcs.md`, `minor.md` and `computations.md`. These are your own round-21 results,
   all checked. They contain the definitions of E_t(J;x,y), SF(δ), SF_minor, d_h and H(p) that you must use.
2. `research/rate3/PROGRESS.md`: rounds 11, 12, 13, 14, 16, 20 and 21.
3. `research/rate3/NOTES.md` §16(h)–(i): the band count and (M₀).
4. `research/rate3/numerics/RESULTS.md`: Test E (band-count fluctuations) and Test G (the square function).
5. Code you may reuse:
   - `research/rate3/astra_r21/code/`, including the degree recurrence of computations.md B1 (validated up to j = 2000);
   - `research/rate3/numerics/zonal.c`;
   - `research/rate3/numerics/sl.c`, which enumerates the states and band counts;
   - the spectral cache `research/rate3/numerics/data/astra_spectral/spectral_data/` (even j ≤ 1000).
6. Round-21 data: `research/rate3/astra_r21/data/` (`energy.csv` is unzipped next to the `.gz`).

## Established facts (do not re-derive)

- arcs.md A2.3 [PROVED]: SF(δ) gives every rate < min(3, 5/2+δ).
- minor.md C2.2 [PROVED]: SF_minor(h, K/J, δ) ⟺ SF(δ) for fixed h and K.
- The pole value U_t := E_t(J; ẑ, ẑ)/(2^t J) along J = 2^{t/3} is 0.914, 2.368, 2.646, 3.367, 5.874, 8.05, 11.30 at
  t = 12, 15, …, 30. Over all 5297 sampled pairs with t ≤ 30, U ≤ 0.51·t.
- (M₀) is SF at the pole on the curve J = N^{2/5}. If U_t ≍ J^c along a curve, then the pole allows at most
  SF(δ) with δ ≤ 1/2 − c.

## Task: the growth exponent of the pole energy (one sub-goal)

Decide, as far as mathematics and computation allow, whether U_t grows like a power of J or like a power of t
(polylogarithmically), along J = N^{1/3} and along J = N^{2/5}.

### Part D1: exact structure at the pole (mathematics)

D1.1. Write E_t(J; ẑ, ẑ) exactly in terms of the latitude multiset {ẑ·gẑ : g ∈ G_t}. Express the latitude
multiplicities through representation numbers of the norm form from Z[ω] (ω = e^{iπ/4}) to Z[√2], including the
T-count, parity and Clifford/phase constraints that define G_t.

D1.2. Split E_t(J; ẑ, ẑ) = E^{diag} + E^{off}, where E^{diag} collects the pairs with exactly equal |latitude|, and
E^{off} collects the rest, without a Cauchy–Schwarz over j.

D1.3. Prove asymptotics, or two-sided bounds, for E^{diag}/(NJ) in terms of moments of the representation numbers.
Identify the exact power of t (that is, of log N), with constants if possible, using Rankin–Selberg / Dedekind-zeta
arguments over Q(ζ₈) and Q(√2). Tag precisely what is proved.

D1.4. Relate E^{off} to (M₀) and to the band count B_W of Test E. State the exact hypothesis under which E^{off}/(NJ)
is O(t^B) as a named statement.

### Part D2: computation, as deep as feasible

D2.1. Compute U_t at the pole with at least two independent methods. Candidates:
- the local spectral measure ν_j = Σ_b |F_{j,b}(ẑ)|² δ_{λ_{j,b}}, via ⟨e_ẑ, Q_t(A_j) e_ẑ⟩ by the three-term
  recurrence or by Lanczos, with no word enumeration and no full diagonalisation;
- the exact latitude multiset from D1.1, using exact arithmetic for the multiplicities;
- word enumeration, for t ≤ 30 only.
Validate against the values above for t ≤ 30.

D2.2. Targets: t as large as feasible, at least t = 45 on J = N^{1/3} and at least t = 40 on J = N^{2/5}. Also
tabulate J = N^{κ} for κ ∈ {0.2, 0.25, 0.3} wherever that is cheap.

D2.3. Tabulate E^{diag}/(NJ) and E^{off}/(NJ) separately for every computed (t, J).

D2.4. Fit both models, a·t^b and a·J^c, separately for the total, the diagonal and the off-diagonal parts, with
residuals and a held-out check on the largest t. Output raw tables only.

### Part D3: consequences (mathematics)

D3.1. From D1 and D2, state the strongest pole statement that is [PROVED] (a lower bound, an upper bound, or both),
and the strongest that is [NUMERICAL].

D3.2. Via minor.md C2, state exactly what each possible outcome (polylogarithmic, or J^c with 0 < c < 1/2, or
c ≥ 1/2) implies for SF(δ) at all pairs, for SF_minor at radius K/J, and for the window [log J / J, J^{−7/8}] of
arcs.md A2.3.

## Compute

- Machine: Apple M5 Max, 18 cores, 36 GB RAM, macOS. Keep every single run under 4 hours and its resident memory
  under 28 GB. `nice` is not permitted in your sandbox; that is fine.
- C with OpenMP (verified):
  `clang -O3 -Xpreprocessor -fopenmp -I/opt/homebrew/opt/libomp/include -L/opt/homebrew/opt/libomp/lib -lomp`.
- Python: use `/Users/yangjinze/miniforge3/bin/python3` (numpy 2.5.5, scipy 1.18.1, mpmath 1.4.1). Install
  nothing. flint is available under `/opt/homebrew/opt/flint`.
