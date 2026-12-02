# Task for this session (research/rate3, round 21)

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

1. `research/rate3/HANDOFF.md`: §1 (setting), §2, §4, §5d, §5e.
2. `research/rate3/PROGRESS.md`: rounds 14, 15, 16 and 20.
3. `research/rate3/astra_sf_proof.md`: the definition of E_t(J;x,y), the estimate (SF), Propositions 1–4, and §6
   (negative controls). Then `research/rate3/astra_spectral_notes.md` for the implication
   (SF) ⇒ every rate < min(3, 5/2+δ).
4. The remaining Astra notes:
   - `research/rate3/astra_longpair.md`: Theorem 1 (exact latitude fibres) and Theorem 2 (double centering);
   - `research/rate3/astra_offdiag.md`: the midpoint lemma and short quotients;
   - `research/rate3/astra_endpoint_attempt.md` and `research/rate3/astra_endpoint_correlation.md`.
5. `main.tex`: Theorem `thm:clifford` (near line 379) with Appendix `app:clifford`; Theorem `thm:rate52` with
   Appendix E (the determinant method).
6. `research/rate3/NOTES.md`: §2, §7 (Conjecture SA), §10(A), §16.
7. Code and data, all under `research/rate3/numerics/`:
   - `zonal.c`: the square function, computed by enumeration (Test G);
   - `caps.c`: caps around fixed centres;
   - `sl.c` and `orbit.c`;
   - `RESULTS.md`, Test G;
   - `ASTRA_README.md`, plus the spectral scripts `hecke_spectral.py`, `probe_root.py` and `probe_axes.py`. The
     spectral cache is `data/astra_spectral/spectral_data/`.

## Established facts (do not re-derive)

- (SF), uniform over all (x,y), implies every rate < min(3, 5/2+δ). This is proved in the Astra notes and has
  been checked.
- Numerical values of E_t(J;x,y)/(NJ), with N = 2^t:
  - about 0.035 at generic pairs, and about 0.3–0.4 at (ẑ, generic);
  - at (ẑ,ẑ), along J = N^{1/3}: 0.91, 2.37, 2.65, 3.37, 5.87, 8.05, 11.30 for t = 12, 14, …, 30, i.e. growing;
  - at x_h = (HT)^h ẑ the excess roughly halves with each unit of h;
  - 0.01 rad away from ẑ, the root-like excess survives only for J ≲ 100.
- Uniform (SF) is therefore probably false at low-height arithmetic pairs. Cap counts there are already
  controlled by Theorem `thm:clifford`, at a loss of 2^h.
- Reducing to sup_x S(x,x) by diagonal Cauchy is false: there is an interval-arithmetic certificate.
- (M₀), the case x = y = ẑ, is a diagnostic and not a goal.

## Task: the major/minor-arc form of the square-function criterion

### Part A: rigorous reduction

A1. Define A_h, the set of arithmetic pairs of height ≤ h. These are the pairs (x,y) ∈ S²×S² that arise from
frames G₁C₁ and C₂G₂ with C_i Clifford, G_i ∈ Γ and t_min(G₁) + t_min(G₂) ≤ h. Make precise how a pair (x,y) in
E_t(J;x,y) corresponds to a coset tube T_ε(G₁C₁R_zC₂G₂) of Theorem `thm:clifford`, both for r = 2 and for general
rounds. Define the major arcs M(h,ρ) := {(x,y) : dist((x,y), A_h) ≤ ρ} and the minor-arc estimate

  SF_minor(h,ρ,δ):  E_t(J;x,y) ≤ C(1+t+log(2+J))^B [J² + 2^t J^{3/2−δ}]  for all t, all J and all (x,y) ∉ M(h,ρ).

A2. State and prove the following: SF_minor(h,ρ,δ), with h = h(t) ≤ κt and ρ = ρ(J), together with Theorem
`thm:clifford`, implies every rate < min(3, 5/2+δ) − O(κ). Give the exact dependence on κ, and take ρ as large as
the argument allows. The expected size is ρ ≍ 1/J or ρ ≍ J^{o(1)}/J, since a harmonic of degree ≤ J does not
resolve distances below 1/J. The proof must handle caps whose centre lies in M(h,ρ) but not in A_h, and the
transition between dyadic J-blocks.

### Part B: computation (this decides the parameters)

B0. Validate before using any number: reproduce the (ẑ,ẑ) values above for t ≤ 24, and the generic value 0.035.

B1. Copy `zonal.c` into `astra_out/code/` and extend it to evaluate E_t(J;x,y) on these families:
- (i) x = ẑ and y on geodesic rays leaving ẑ, at distances d ∈ [10⁻⁴, 1];
- (ii) the arithmetic points x_h = g ẑ, with g of T-count h ≤ 8, and their neighbourhoods;
- (iii) random generic pairs.
Use t ≤ 30 where feasible, J on both curves J = N^{2/5} and J = N^{1/3}, and J ≤ 2000.

B2. For each (h, K), with ρ = K/J, compute
  M_minor(t,J;h,K) := max of E/(NJ) over the sampled (x,y) ∉ M(h,K/J),
together with its growth in t. Output raw tables. Find numerically the smallest (h(t), K) for which M_minor is
bounded in t, or grows at most like a power of t.

B3. Copy `caps.c` into `astra_out/code/`. At the 5/2 critical scale ε = 2^{−2τ/5}, tabulate the maximum of
(cap count)/(volume) as a function of two variables: the height h of the nearest arithmetic point, and the
distance to it divided by ε. Output raw tables.

### Part C: proof attempt (after Part B)

Attempt one of the following:
- SF_minor(h(t), K/J, δ) for some fixed δ > 0, with the parameters found in Part B; or
- an inverse theorem: E_t(J;x,y) ≥ 2^t J^{3/2−δ}(1+t)^B ⇒ (x,y) ∈ M(h,ρ).

Available tools:
- exact latitude fibres (`astra_longpair` Theorem 1) and double centering (Theorem 2);
- the midpoint lemma;
- the Hecke recursion;
- divisor bounds;
- the determinant method (Appendix E).

Requirements:
- Check every step against the two negative controls of `astra_sf_proof.md` §6, namely the artificial operator
  Ã = 2I and the measure ρ_t. Name the step at which the true Hecke structure at P^t enters. An argument that
  also applies to a negative control is invalid.
- Do not average over x or y: take the sup over (x,y) ∉ M(h,ρ).
- The main term (2^{t+1}−1)² must cancel to relative precision J^{−1−δ}.
- If a step reduces to a known open problem, state that problem exactly as a named hypothesis and tag the result
  [CONDITIONAL]. An example is a short-window additive divisor problem over Q(√2) beyond Kuznetsov. Do not claim
  such a step.

## Compute

- Machine: Apple M5 Max, 18 cores, 36 GB RAM, macOS. Run under `nice -n 10`. Keep every single run under 3 hours
  and its resident memory under 28 GB.
- C with OpenMP:
  `clang -O3 -Xpreprocessor -fopenmp -I/opt/homebrew/opt/libomp/include -L/opt/homebrew/opt/libomp/lib -lomp`.
  If that fails, compile without OpenMP.
- Python: use `/Users/yangjinze/miniforge3/bin/python3` (numpy 2.5.5, scipy 1.18.1, mpmath 1.4.1). Install
  nothing.
