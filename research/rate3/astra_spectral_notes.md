> Copied unchanged from `Astra/memory_magic_spectral_research/RESEARCH_NOTES.md` (2026-10-06). Scripts it names are now in `numerics/`, their outputs in `numerics/data/astra_*`; see `numerics/ASTRA_README.md`. Our evaluation: `PROGRESS.md` rounds 14–15.

# Independent spectral investigation of the memory-magic exchange problem

Date: 2026-10-05. Baseline repository: OIerYangJZ/memory-magic-exchange-law,
commit 75e8f8ec7abff7536cb852a3243f7053ff278e6d.

## Status -- read this first

**No unconditional exchange rate greater than 5/2 is proved here.** The baseline
result remains every fixed rate below 5/2. This investigation gives exact
operator constructions and normalization checks, a proved fixed-depth weighted
spectral limit, and a sufficient *unproved* square-function estimate for improving
the rate. Numerical observations are not asymptotic bounds. No claim of
priority in the mathematical literature is made for the auxiliary results.

The files in this directory were created independently. The remote repository,
main.tex, and its progress log were not modified. The scripts use even harmonic
degrees. Even degrees suffice for upper bounds after replacing a cap by the
union of that cap and its antipodal cap; this does not remove the need for
uniformity in both source and target for the general-round theorem.

## 1. Notation and the actual exponent needed

C is the 24-element rotational Clifford group, Gamma is projective Clifford+T,
and Lambda_t consists of all unitaries of minimal T-count at most t. Put
N=2^t, epsilon=2^{-L}. Source and target points x,y are on the unit Bloch sphere.
All spherical harmonics are orthonormal for probability area dOmega/(4 pi).

The repository's covering-by-translates proposition in research/rate3/NOTES.md,
section 7, identifies the rate requirement with a uniform bound on the number
of reachable phase cells:

    n_t(epsilon) <= 2^{t/alpha+o(L)},  for t <= alpha L.

This is not the same formula as the full state-approximation conjecture SA,
which asks for 2^{o(t)}(1+N epsilon^2). For example, at epsilon=N^{-2/5},
the full conjecture asks for N^{1/5+o(1)}, whereas the rate-3 cell requirement
permits N^{1/3+o(1)}. The covering proposition proves the cell characterization;
it does not by itself prove a converse implication to the stronger volume-law
SA at all smaller scales. This observation is a distinction between sufficient
estimates, not a constructed counterexample to SA for the actual orbit.

The distinction motivates the sufficient criteria in section 5 below.

## 2. An exact rational model for the Hecke operator

Let H_j be the degree-j spherical harmonics and V_j=H_j^C. Let Pi_C be the
orthogonal Clifford projector and T be the pi/4 rotation about the z axis.
The tree adjacency operator on V_j is

    A_j = 3 Pi_C pi_j(T) Pi_C.

### 2.1 Invariant polynomial quotient

For even j, invariance under the sign changes in C forces every exponent to be
even. Put X=x^2, Y=y^2, Z=z^2. Permutation invariance then makes the polynomial
symmetric in X,Y,Z. Fischer decomposition identifies harmonic invariants with
the quotient by r^2=X+Y+Z. In this quotient set

    E=XY+YZ+ZX,  F=XYZ.

A basis for V_j is represented by E^a F^b, 4a+6b=j. Consequently

    dim V_j = #{(a,b)>=0 : 4a+6b=j}.

This derives the even-degree Molien dimension directly; it is not a numerical
assumption.

Under a pi/4 rotation about z, modulo X+Y+Z,

    E -> -E - (7/4) Z^2,
    F -> -F + (1/4) Z^3.

Clifford averaging replaces the chosen axis by the three coordinate axes.
Thus the exact quotient operator is

    A_j(E^a F^b)
      = sum_{z in {X,Y,Z}} (-E-7z^2/4)^a (-F+z^3/4)^b.

The power sums p_n=X^n+Y^n+Z^n satisfy

    p_0=3, p_1=0, p_2=-2E,
    p_n=-E p_{n-2}+F p_{n-3}.

This produces a rational matrix with no angular quadrature and no floating
matrix exponentials. See exact_hecke.py. The quotient basis is not orthonormal;
the rational matrix is similar to the self-adjoint harmonic operator.

Examples:

    j=4:   [1/2]
    j=6:   [-9/4]
    j=8:   [17/8]
    j=10:  [15/16]
    j=12, basis (E^3,F^2):
            [ -5/32     -1/8 ]
            [-1029/64   27/16]

In particular the *normalized* adjacency trace is not generally an integer.
Any proposed use of integrality must specify the arithmetic weight-dependent
rescaling first. Multiplication by 2^{j/2} clears denominators in this model;
this is a sufficient denominator bound, not a claim that it is minimal.

### 2.2 Stable orthonormal construction

In the real D4-invariant cosine basis m=0,4,...,j, let R be the compression of
the pi/2 y-axis rotation. The Clifford projector is

    Q=(I+2R)/3.

The code constructs R using the tridiagonal angular-momentum J_x matrix, whose
eigenvalues are the integers -j,...,j. If V contains an orthonormal basis for
range(Q), then

    A_j=3 V^T diag((-1)^{m/4}) V.

Writing F=V times the eigenvector matrix of A_j, the north-pole spectral weights
are

    w_{j,a}=(2j+1) F_{0a}^2,
    sum_a w_{j,a}=(2j+1)[1/3+(2/3)P_j(0)].

The eigenvalues are in [-2 sqrt(2),2 sqrt(2)] for nonconstant degrees, as checked
against the baseline's Ramanujan normalization. Constant degree has eigenvalue 3.

## 3. Shell, word-ball and distinct-state polynomials

Confusing these three objects changes the measured spectral law. Define

    Q_0=1, Q_1=lambda,
    Q_t=lambda Q_{t-1}-2 Q_{t-2}
       =2^{t/2} U_t(lambda/(2 sqrt(2))).

For tree shells,

    P_0=1, P_1=lambda, P_2=lambda^2-3,
    P_t=lambda P_{t-1}-2P_{t-2}  (t>=3),
    P_t=Q_t-Q_{t-2}.

For word balls,

    B_t=sum_{s=0}^t P_s=Q_t+Q_{t-1}, with Q_{-1}=0.

The operator for the sum over all projective unitaries in Lambda_t is 24 B_t.
Indeed 24 B_t(3)=72*2^t-48.

For the *distinct states* Lambda_t |0>, the corresponding root-source operator
is 6 Q_t, and the number of oriented Bloch states is

    |D_t|=6 Q_t(3)=12*2^t-6.

One proof uses the eight-element oriented-axis stabilizer. In each state
coset, four unitary representatives have the minimal state cost s and four
have cost s+1. This also follows from the three-regular tree with its edge
midpoints: the stabilizer of an unoriented axis has order 16, intersects C in
order 8, and supplies the midpoint edge stabilizer. Thus, in the word ball,
an outer state has multiplicity four and an inner state has multiplicity eight:

    word_ball_t = 4 D_t + 4 D_{t-1}.

Substitution of 24(Q_t+Q_{t-1}) proves the formula. It explains why U_t alone
is appropriate for the distinct-state ball; it must NOT automatically be
replaced by the tree-shell polynomial in the repository's state formulas.

validate_states_exact.py verifies this with exact integer pairs
(a+b sqrt(2))/2^k through t=10, including exact norm equations and multiplicities.

## 4. The north-pole spectral measure is tilted Kesten-McKay

Let mu_j be the unweighted empirical eigenvalue measure of A_j, for even j,
and let

    nu_j = (sum_a w_{j,a})^{-1} sum_a w_{j,a} delta_{lambda_{j,a}}.

Then, as even j tends to infinity,

    mu_j -> mu_KM,
    nu_j -> (1+lambda/3) mu_KM,

where

    d mu_KM(lambda)
       = 3 sqrt(8-lambda^2)/(2 pi (9-lambda^2)) d lambda,
       |lambda| <= 2 sqrt(2).

These are weak limits, or equivalently convergence against every FIXED
polynomial. No moving-depth rate is asserted.

### Proof

For a fixed shell depth s,

    Tr P_s(A_j) = (1/24) sum_{W in shell_s} chi_j(W).

For s>0 no W is the identity. Its SO(3) character is
sin((j+1/2)theta_W)/sin(theta_W/2), bounded independently of j for this fixed W.
The finite sum divided by dim V_j therefore tends to zero. The normalized
s=0 trace is one. These are the shell-polynomial moments of mu_KM, and compact
support gives weak convergence.

For the weighted measure, the addition formula gives

    sum_a w_{j,a} P_s(lambda_{j,a})
       = (2j+1)/24 sum_{W in shell_s} P_j(z_hat dot W z_hat).

For even j, P_j(1)=P_j(-1)=1, while P_j(u) tends to zero for fixed -1<u<1.
There are eight axis-preserving elements in shell zero and eight in shell one,
and none in shells s>=2. Hence the limiting normalized moments are

    integral P_0 d nu = 1,
    integral P_1 d nu = 1,
    integral P_s d nu = 0  (s>=2).

To justify the stabilizer count: a projective diagonal Clifford+T unitary has
its phase ratio in Q(zeta_8), with possible finite denominators only above 2.
The relative norm-one condition forces zero valuation at the unique prime above
2. Its archimedean conjugates all have modulus one, so it is a root of unity,
hence a power of zeta_8. Adjoining an axis flip gives the 16-element unoriented
normalizer. The eight even rotations/flips lie in C; the other eight have
T-count one.

Orthogonality of the three-regular-tree shell polynomials gives
integral P_s P_1 d mu_KM=3 if s=1 and zero otherwise. Thus the unique measure
with the displayed moments is (1+lambda/3)mu_KM. This multiplier is positive
throughout the support.

A useful exact first-moment check is

    (sum w lambda)/(sum w)
       = [1+4 P_j(0)+4 P_j(1/sqrt(2))]/[1+2 P_j(0)].

Also integral Q_t d nu=1 for every fixed t. The stabilizer and the distinction
between state balls and word balls explain this apparently nonzero mean.

## 5. A weaker sufficient target for the exchange rate

Let an orthonormal Hecke eigenbasis of V_j be F_{j,a}. Set

    K_{j,t}(x,y) = sum_a Q_t(lambda_{j,a})
                         F_{j,a}(x) conjugate(F_{j,a}(y)).

For the two-round problem one may fix y=z_hat. For the full streaming model the
following estimates must hold uniformly in BOTH x and y. Restricting to even j
is legitimate because an antipodal pair of cap majorants is even.

### Sufficient square-function estimate -- UNPROVED hypothesis

Suppose, for some eta in (0,1/2], uniformly in x,y,t and J>=2,

    E_t(J;x,y) := sum_{2<=j<=J, j even} |K_{j,t}(x,y)|^2/(2j+1)
       <= poly(t,log(2+J)) [J^2 + 2^t J^{2-2 eta}].                 (SF_eta)

Then every fixed exchange rate strictly below

    min(3, 2+2 eta)

follows, with the usual asymptotic/slack conventions of the paper. In
particular eta>1/4 would exceed 5/2; eta=1/2 would give the limiting rate 3.
The endpoint itself requires the same treatment of lower-order terms as the
original Gibbs lemma, and is not asserted as a finite-L exact inequality.

A stronger, easier-to-state sufficient hypothesis is

    |K_{j,t}(x,y)| <= poly(t,log(2+j))
                  [(j+1)+2^{t/2}(j+1)^{1-eta}].                (PT_eta)

Summing its square divided by 2j+1 gives SF_eta (with adjusted polynomial
losses). SF_eta tolerates exceptional individual degrees and is the better
research target.

### Proof of the implication

The spherical Poisson kernel is

    P_r(u)=(1-r^2)/(1-2ru+r^2)^{3/2}
          =sum_{j>=0}(2j+1)r^j P_j(u).

Take r=1-epsilon, with 0<epsilon<=1/2. For theta<=epsilon,
P_r(cos theta)>=(2 sqrt(2))^{-1}epsilon^{-2}. Thus a constant times

    epsilon^2 [P_r(x dot z)+P_r(-x dot z)]

is a positive majorant of the cap at x. Its odd harmonic coefficients vanish.
Applying the word-ball operator gives, up to absolute constants,

    cap_count <= epsilon^2 [N + sum_{j>=2, even} r^j
                         (|K_{j,t}(x,y)|+|K_{j,t-1}(x,y)|)].

On a dyadic block J<=j<2J, Cauchy-Schwarz and SF_eta yield

    sum r^j |K_{j,t}|
       <= exp(-c epsilon J) J E_t(2J)^{1/2}
       <= poly * exp(-c epsilon J)
                    [J^2+sqrt(N)J^{2-eta}].

Summing blocks proves

    cap_count <= poly(t,L) [1+N epsilon^2+sqrt(N)epsilon^eta].     (C_eta)

This also bounds reachable phase cells, since one representative word can be
chosen for each reachable cell. For t<=alpha L,

    t-2L <= t/alpha              if alpha<=3,
    t/2-eta L <= t/alpha         if alpha<=2+2eta.

The polynomial factors are 2^{o(L)}. This proves the stated implication.

At the 5/2 critical scale J=N^{2/5}, a uniform SF_eta with eta>1/4 asks for

    E_t(J;x,y) <= N J^{3/2-delta}

up to the displayed lower-order term and subpower losses. For x=y=z_hat,
this has the same exponent as the repository's M0 after converting the
normalization of the zonal harmonic. But M0 only at that fixed axis is NOT
the required uniform-in-x assertion; it is still only a diagnostic.

### What has and has not changed

This reduces the rate target to a mean square over degrees. It does not prove
SF_eta for any eta>1/4. Full SA would require a stronger count at many scales.
A proof of the rate does not have to prove that stronger count first, but the
remaining uniform square-function inequality is a genuinely substantive step.

## 6. A rigorous negative control for fixed-moment evidence

Correct spectral density, bounded support, and every fixed-degree moment do
not imply the moving-time cancellation in SF_eta or PT_eta.

Let nu=(1+lambda/3)mu_KM. For t>=2 let

    M_t = max_{|lambda|<=2 sqrt(2)} |P_t(lambda)|
        = 2^{t/2}(t+3)/2.

The last equality follows by writing P_t/(2^{t/2}) as a trigonometric
polynomial: the two extreme Fourier coefficients are one and each interior
coefficient is 1/2, so the maximum is at theta=0.

Fix 0<a<1 and set

    d rho_t = [1+a P_t(lambda)/M_t] d nu.

This is a positive probability measure, uniformly comparable to nu. For any
fixed polynomial f of degree less than t-1,

    integral f d rho_t = integral f d nu,

by shell-polynomial orthogonality, since f(1+lambda/3) has degree less than t.
Nevertheless

    2^{-t/2} integral P_t d rho_t = 3a/(t+3),
    integral Q_t d rho_t = 1+3a 2^{t/2}/(t+3).

Indeed integral P_t^2 d nu=integral P_t^2 d mu_KM=3*2^{t-1}; the odd
lambda term vanishes. If t is proportional to log j, this is only logarithmic
cancellation, not j^{-delta}. These measures are not claimed to come from
Clifford+T representations. They rigorously isolate why fixed-moment or
histogram agreement alone cannot establish the needed moving-time estimate.

## 7. Scope of the old spike-model obstruction

The file research/rate3/scratch/round6_model.md checks inequalities and forward/
backward size budgets for a hypothetical spike. It does not construct a family
with the original fixed initial data satisfying the exact Hecke recurrence.
For a recurrence F_{k+1}=A F_k-F_k-4F_{k-1}, prescribing F_0 and F_1 determines
every F_k uniquely. A nonzero perturbation at a later level cannot simultaneously
have zero perturbations at both initial levels.

This is not a rate improvement. It means the budget checks should not be used
as a universal impossibility theorem about *all* arguments exploiting exact
recursion and initial data. They remain useful diagnostics about the particular
norm and counting estimates that were actually checked. The counterexample in
section 6 has a deliberately narrower and precise scope.

A further consistency note: the displayed bound in
research/uniform52/appH_draft.tex has epsilon <= C R'^{-(8/5+mu)}, not >=.
It also has a small improvement in the exponent as mu increases. The round-6
scratch paraphrase reverses that inequality and calls the bound flat. The
resulting correction does not improve the critical exponent at mu=0; the
prefix-splitting strategy still loses. In fact, at L=2t/5, split off a prefix
of length p<=t/17 and use mu=8p/[5(t-p)] for the suffix. The corrected
bound after summing prefixes is 2^{2t/5+5p/11+o(t)}, still a loss, rather
than the coarser flat-bound loss 2^{2t/5+3p/5+o(t)}. This comparison is to the named draft
and outreach/single_norm_tubes.tex, not a claim that a theorem in main.tex was
found false.

## 8. Computational checks and observations

All numerical computations use floating-point linear algebra unless explicitly
identified as integer/fraction arithmetic. They are reproducible diagnostics,
not interval-arithmetic certificates.

1. Even j=0,2,...,1000: all 501 projector dimensions match the exact basis count;
   every nonconstant eigenvalue lies in the Ramanujan interval at the tested
   tolerance. Largest projector/idempotence diagnostic: 1.70e-13.
2. Even j<=120: exact rational matrices and the independent orthonormal model
   agree on trace powers 1,2,3,4, with largest scaled discrepancy below 2.7e-13.
3. Independent MA-word enumeration, two sources, five target directions,
   degrees 0,4,6,8,12,20,40,100 and depths 0,...,10: 880 scalar comparisons;
   largest naturally scaled discrepancy below 9e-14.
4. Exact integer-pair distinct-state enumeration through t=10 verifies state
   totals, norm equations, and the four/eight multiplicities. Independent
   harmonic checks of 6Q_t have scaled discrepancy below 2.2e-14.
5. A high-degree spherical-harmonic evaluator returned nonfinite values at
   j=800 and j=1000. It was replaced by a scaled associated-Legendre recurrence.
   All affected supnorm outputs were discarded and recomputed. New evaluation
   agrees with the former routine where that routine is finite (low degrees),
   and all new outputs are checked for finiteness. No NaN-to-zero result is used.

### Weighted spectrum, pooled even degrees 700,...,1000

Number of eigenvalues: 10,759.

    unweighted KS distance to KM:              0.00355
    weighted KS distance to ordinary KM:       0.25688
    weighted KS distance to tilted KM:         0.01072
    weighted mean eigenvalue:                 1.00010

This strongly distinguishes the two distributions at the tested sizes and is
consistent with the proof in section 4. It is not evidence for a quantitative
moving-time theorem.

The second and third moments of the untilted normalized weights in the last
block are about 3.72 and 22.06. They do not justify simply asserting a
Porter-Thomas law or independence of all higher moments.

### One-degree supnorm probes

At j=800,t=24 the north-source Q_t kernel has grid maximum about 3.564e6,
roughly 30.53 times [(j+1)+sqrt(2^t(j+1))]. At j=1000,t=25 the corresponding
ratio is about 17.90. The observed maxima are at a Clifford axis. A spherical
Bernstein inequality supplies an explicit *discretization* factor (about
1.31 or 1.25); floating-point roundoff is not certified. These are not hard-cap
counts, and they are not uniform two-source theorems.

### Mixed square-function probes

For 24 sampled targets and north source, the maximum at each tested (t,J)
occurred at a Clifford axis. Values of E_t(J)/(N J):

    t       J       sampled maximum
    16       84       5.310
    18      146       3.468
    20      256       5.615
    22      444       6.864
    24      776       9.552
    25     1000      10.568

The ratios are growing. These sizes do not distinguish a small positive power
from logarithmic/arithmetic multiplicity effects. Consequently these data are
NOT reported as confirmation of SF_{1/2}, or of any fixed eta>1/4.

Additional high-degree checks compare the evaluator to the independent
24-rotation Legendre addition formula, Gauss-Legendre norm quadrature, and
the exact first-moment identity at j=100,400,600,800,1000; see
high_degree_validation.json. These tests are floating-point checks, not
interval certificates.

A uniform sharp-cap computation/interval certificate was not completed. In
particular, the full list of proposed validation gates in CLOUD_BRIEF.md is not
being declared passed merely because the single-harmonic checks passed.

## 9. Reproduction and the remaining step

From this directory, with Python, NumPy, SciPy, and a C++17 compiler:

    c++ -O3 -std=c++17 -shared -fPIC stable_harmonics.cpp -o libstable_harmonics.so
    export OPENBLAS_NUM_THREADS=1
    python exact_hecke.py > exact_validation.json
    python validate_orbit.py > orbit_validation.json
    python validate_states_exact.py > distinct_states_validation.json
    python hecke_spectral.py --max-j 1000 --out spectral_data
    python analyze_spectrum.py > spectrum_analysis.json
    python vertical_energy.py > vertical_energy_results.json
    python probe_supnorm.py --j 800

The scan reuses existing .npz files. A cached scan's elapsed time is NOT a fresh
build benchmark. Large-degree matrix building and small-degree exact checking
are separate workloads. The supplied shared-library binary is not needed in
the bundle; compile the C++ source for the local platform.

The concrete missing theorem is a uniform, moving-depth mixed zonal square-
function estimate SF_eta with some eta>1/4, or a different arithmetic estimate
that actually saves a fixed power at the 5/2 critical scale. This investigation
has not established that estimate. Its fixed-depth spectral theorem, exact
normalization work, and finite computations must not be substituted for it.
