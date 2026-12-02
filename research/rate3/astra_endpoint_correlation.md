> Copied unchanged from `Astra/mmx_endpoint_correlation/PROOF_UPDATE.md` (2026-10-07). Scripts: `numerics/`, outputs: `numerics/data/astra_endpoint/`. Our evaluation: `PROGRESS.md` round 16.

# Endpoint correlation: two failed closure mechanisms, with certificates

Date: 2026-10-06.

## Status and scope

**Equation (13) from the preceding response is not proved. No unconditional
exchange-rate improvement, including no improvement beyond 5/2, is claimed.**

This continuation tried to close the complete endpoint correlation through
its angular-momentum representation, rather than remove another small class
of word pairs. It establishes two precise negative results about possible
proof mechanisms:

1. For the **actual Clifford+T operators**, the proposed diagonal Cauchy
   inequality `S(x,y)^2 <= S(x,x) S(y,y)` fails. The counterexample below is
   certified using exact word enumeration, interval transcendental arithmetic,
   and an analytic tail estimate. It does NOT contradict the desired uniform
   upper bound.
2. A family of smooth positive, self-adjoint, Clifford-biinvariant operators
   obeys a nonconstant spectral norm bound stronger than the inherited
   Ramanujan-size bound and obeys optimal cap upper bounds at every radius,
   but has endpoint square function of order `N^(5/3)`, rather than
   `N^(4/3+o(1))`. This family is NOT the actual Hecke family: it does not
   satisfy the fixed-generator Hecke recurrence or arithmetic word support.
   It shows exactly why these weaker inputs cannot prove the requested bound.

These are diagnostics, not a substitute for the missing proof. The finite
actual-operator measurements also included below establish no asymptotic
exponent and no continuous supremum. No remote repository or manuscript was
modified. No priority claim is made.

## 1. The actual endpoint question

Use probability area `sigma` on `S^2`. Let `C` be the rotational Clifford group
of order 24, `V_j=H_j^C`, and `A_j=3 Pi_C pi_j(T) Pi_C`. Put

    N=2^t,  q_t=2^(t+1)-1,
    Q_0=1,  Q_1=X,  Q_t=X Q_(t-1)-2 Q_(t-2).

With an orthonormal real eigenbasis `F_(j,a)` of `A_j`, define

    K_(j,t)(x,y)=sum_a Q_t(lambda_(j,a)) F_(j,a)(x) F_(j,a)(y),
    S_t(J;x,y)=sum_(j>=2, j even) exp(-j/J) |K_(j,t)(x,y)|^2/(2j+1).

The inherited nonconstant spectral interval is `[-2 sqrt(2),2 sqrt(2)]`, so

    |K_(j,t)(x,y)| <= (t+1) sqrt(N) (2j+1).                 (1.1)

For the parity word ball `G_t`, its exact geometric expression is

    K_(j,t)(x,y)=(2j+1)/24 * sum_(g in G_t) P_j(x.gy),
    |G_t|=24q_t.                                          (1.2)

The preceding note proves a conditional implication from

    for every eta>0:
    sup_(x,y) S_t(N^(1/3);x,y) <= C_eta N^(4/3+eta)        (EP)

to every fixed exchange rate below 3, with the inherited Gibbs constant
`A=O_alpha(1)`. Its Section 6 also gives the exact identity

    S_t = Delta(G_far) + V_t + B_mid,long,

where, on `J=N^(1/3)`, `|Delta(G_far)|` and the nonnegative `V_t` already obey
bounds `C_eta N^(4/3+eta)`. The compensating one-variable terms in
`B_mid,long` are those of the full near kernel. Thus the user's equation
(13), namely the same upper bound for `B_mid,long`, is equivalent to EP up
to those controlled terms.

This note does not alter the definition of that remainder, its compensators,
or its exact main term `q_t^2`.

Inherited source: `mmx_endpoint_attempt/PROOF_UPDATE.md`, Sections 1, 2 and 6.
The previous deductions are dependencies, not independently refereed results.

## 2. What the spectral expansion does and does not remove

In one chosen real eigenbasis, expand each squared kernel as

    |K_(j,t)(x,y)|^2
      = sum_a Q_a^2 F_a(x)^2 F_a(y)^2
        + 2 sum_(a<b) Q_a Q_b F_a(x)F_b(x)F_a(y)F_b(y),    (2.1)

where `Q_a=Q_t(lambda_(j,a))` and degree indices have been suppressed.
Denote the resulting sums over even degrees by `D_sp` and `C_sp`:

    S_t=D_sp+C_sp.

`D_sp` is a SPECTRAL diagonal, not the previously bounded diagonal `g=h` of
the geometric word-pair sum. The split can depend on the basis chosen in a
degenerate eigenspace; its total does not. No new uniform estimate for
`D_sp` or `C_sp` at the desired exponent is established here.

Integrating in y eliminates the spectral cross terms and gives

    integral S_t(J;x,y) d sigma(y)
      <= N(t+1)^2 sum_(j>=2, even) exp(-j/J)
      << N(t+1)^2 J.                                     (2.2)

The pointwise problem is different: the cross terms in (2.1) do not vanish.
There is also no valid general inference from nonnegativity of the numbers
`S_t(x,y)` to positive definiteness of `S_t` as a two-endpoint kernel.

The correct degreewise absolute-value Cauchy inequality is

    |K_(j,t)(x,y)|^2 <= A_(j,t)(x) A_(j,t)(y),
    A_(j,t)(x)=sum_a |Q_a| F_a(x)^2.                        (2.3)

Using (1.1)'s underlying operator estimate in (2.3) returns order `N J^2`,
not `NJ`. Replacing `A` by the signed diagonal `K(x,x)` is not justified.
The next section checks a stronger failure directly for the full S kernel.

## 3. Certified failure of diagonal Cauchy for the actual operator

### Proposition 1

For `t=9`, `N=512`, `J=8=N^(1/3)`, take

    x=(383,0,924)/sqrt(383^2+924^2),
    y=(-232,-830,508)/sqrt(232^2+830^2+508^2).

Then

    S_t(J;x,x) S_t(J;y,y) - S_t(J;x,y)^2 < 0.              (3.1)

In particular `S_t(J;.,.)` is not a positive-semidefinite kernel. Equation
(3.1) does NOT disprove EP, a comparison with a larger unspecified constant,
or any claim about where the global maximum is attained. It only rules out
the displayed unit-constant Cauchy shortcut.

### Exact computation and analytic certification

There are exactly 24,552 projective rotations in `G_9`. The helper
`exact_rotations.py` enumerates them in exact `Q(sqrt(2))` arithmetic, with
canonical deduplication. The common matrix denominator is `D=32`.

For any of the integer-vector pairs `(X,X),(X,Y),(Y,Y)`, write

    X^T g Y = (a_g+b_g sqrt(2))/D,
    H=D^2 |X|^2 |Y|^2,
    (x.gy)^2=(a_g^2+2b_g^2+2a_g b_g sqrt(2))/H.

Every power sum of these squared latitudes is an exact pair of integers
with a known denominator. The finite Legendre sums through `j=160` are
computed exactly using

    P_(2n)(u)=2^(-2n) sum_(k=0)^n
      (-1)^(n-k) binom(2n,n-k) binom(2n+2k,2n) u^(2k).    (3.2)

Only evaluation of `sqrt(2)` and `r=exp(-1/8)` uses transcendental arithmetic;
these evaluations and subsequent operations use `mpmath.iv` at 100 decimal
digits, enclosing rather than rounding to a single point.

Let `S_M` denote the sum through even degree `M=160`. The certified intervals
are narrower than the following outward rounded displays:

    0.42913817651550 < S_M(x,x)/N < 0.42913817651551,
    0.24381271221217 < S_M(x,y)/N < 0.24381271221218,
    0.10882997109130 < S_M(y,y)/N < 0.10882997109131.        (3.3)

For any endpoints, the omitted terms are nonnegative. With `a=M+2` and
`R=r^2`, (1.1) gives the exact geometric-series upper bound

    (S-S_M)/N <= (t+1)^2 r^a
                 [(2a+1)/(1-R)+4R/(1-R)^2].               (3.4)

Here its upper endpoint is less than `0.000246070464505`. Use the upper
bounds `S_M+Tail` for the two diagonal factors and the lower bound `S_M`
for the nonnegative off-diagonal factor. Interval arithmetic gives

    [S(x,x)S(y,y)-S(x,y)^2]/N^2
       <= -0.01260910466925609... < 0.                     (3.5)

This proves (3.1), conditional only on the inherited Ramanujan bound used
for the tail. It is not a floating-point guess about an infinite series.

The exact Legendre numerators/denominators, interval output, and code are
included in `checks/exact_legendre_sums.json.gz`,
`checks/diagonal_cauchy_certificate.json`, and
`checks/certify_no_diagonal_cauchy.py`. The script reruns the exact enumeration;
it does not assume the cached spectral data are correct.

### Why this does not conflict with the earlier positive pair kernel

`P_r^+(u,v)` is a positive-definite kernel in the LATITUDE arguments u,v.
In `S_t(x,y)`, both the orbital measure and the projection variable change
when the endpoint changes. Equivalently `Q_t(A_j)` can be indefinite. The
entrywise square of an indefinite symmetric kernel need not be positive
semidefinite. Thus positivity in the original geometric representation
cannot be applied to the new endpoint roles as if they were unchanged.

## 4. A positivity-preserving Funk--Poisson model at exactly the endpoint scale

This theorem is about an explicitly defined family of comparison operators,
NOT the actual Clifford+T Hecke operators. It demonstrates that even optimal
cap upper bounds together with several inherited analytic properties do not
imply the square-function hypothesis EP in that broader class.

### Theorem 2

For `L=2^m>=4`, `N=L^3=2^(3m)`, `q=2N-1`, there is a smooth real symmetric
kernel `H_N(x,y)` on `S^2 x S^2` whose integral operator `T_N` satisfies:

(a) it commutes with the spherical Laplacian and is Clifford-biinvariant;

(b) each row and column has mass q, and uniformly

    3q/4 <= H_N(x,y) <= 5q/4;                              (4.1)

(c) on the nonconstant subspace,

    ||T_N|| <= sqrt(2N)/16 < sqrt(N);                      (4.2)

(d) every spherical cap has the upper bound

    integral_(B(x,epsilon)) H_N(z,y) d sigma(z)
       <= (5q/4) sigma(B(x,epsilon))
       <= (5q/16) epsilon^2,                              (4.3)

in particular order `N^(1/3)` at radius `N^(-1/3)`;

(e) if its degree-j kernel is substituted for `K_(j,t)` in the definition of S,
then, at the Clifford pole z and at `J=L`,

    S_model(L;z,z) asymp N L^2 = N^(5/3),                 (4.4)

and more precisely, with `a=1/16`,

    lim_(L->infinity) S_model(L;z,z)/(a^2 N L^2)
       = 1/(135 pi).                                     (4.5)

Thus this square function violates an EP-type bound for any fixed
`eta<1/3`, despite (a)--(d). No Hecke recurrence or atomic arithmetic word
support is asserted for this model.

### Construction

Write `P_r` for the spherical Poisson operator, with multiplier `r^j` on
`H_j`, and write `R` for the normalized Funk transform: average over the
unit great circle perpendicular to the output point. Its multiplier is
`P_j(0)`. This follows directly from the spherical addition theorem by
averaging a zonal harmonic over that great circle. Here `P_j` with an integer
subscript always denotes the Legendre polynomial.

Let `P_const` be constant projection, `Pi_C` Clifford averaging, `r=exp(-1/L)`,
and define

    B_L = sqrt(L) R (P_r-P_(r^2)),
    T_N = q P_const + a sqrt(N) Pi_C B_L Pi_C,
    a=1/16.                                               (4.6)

The central operators commute with `Pi_C`; all factors are real self-adjoint.
Their degree-j multiplier on `V_j` is

    a sqrt(NL) P_j(0) (r^j-r^(2j)).                        (4.7)

The constant part of `B_L` is zero. The complementary noninvariant subspace
is annihilated.

### Positivity and the cap upper bound

Define the nonnegative zonal kernel

    H_r(u)=P_r(u,0)
          =sum_(j>=0) (2j+1)r^j P_j(0)P_j(u),             (4.8)

where the middle expression is the Legendre product Poisson kernel, not
the one-variable spherical Poisson kernel. Its integral representation is

    H_r(u)=(1/(2pi)) integral_0^(2pi)
      (1-r^2)/[1+r^2-2r sqrt(1-u^2)cos(phi)]^(3/2) dphi.   (4.9)

It is nonnegative. Expanding the denominator in powers of
`2r sqrt(1-u^2)/(1+r^2)` leaves only even powers of cos(phi) after integration,
with positive coefficients. Therefore `H_r(u)<=H_r(0)`.

Put `b_n=binom(2n,n)/4^n=|P_(2n)(0)|`. The elementary recursion
`b_(n+1)/b_n=(2n+1)/(2n+2)` gives, for n>=1,

    1/(4n) <= b_n^2 <= 1/(n+1).                           (4.10)

Both inequalities follow by induction (the lower starts at n=1, the upper
at n=0). In particular `(4n+1)b_n^2<=4`. Thus, for L>=2,

    0<=H_r(u)<=H_r(0)<=4/(1-r^2)<=4L.                     (4.11)

The last inequality uses `1-exp(-2/L)>=1/L`. The same bound holds for
`H_(r^2)`. Since both are nonnegative, their difference has absolute value
at most 4L, rather than needing the sum of the two upper bounds.

The kernel of (4.6) is explicitly

    H_N(x,y)=q+(a sqrt(NL)/24) sum_(c in C)
                   [H_r(x.cy)-H_(r^2)(x.cy)].             (4.12)

Its perturbation of q has size at most

    4a sqrt(N) L^(3/2)=4aN=N/4<=q/4.

This proves (4.1), including genuine pointwise positivity. Each marginal
has integral q because the difference in (4.8) has zero constant term.
A probability-area cap of angular radius epsilon has area
`(1-cos(epsilon))/2<=epsilon^2/4`, proving (4.3).

### Nonconstant spectral norm

Odd degrees have Funk multiplier zero. For even j>=2, (4.10) implies

    |P_j(0)|<=sqrt(2/j).

If j<=L, then `r^j-r^(2j)<=j/L`, giving

    sqrt(L)|P_j(0)|(r^j-r^(2j))<=sqrt(2j/L)<=sqrt(2).

If j>=L, the same conclusion follows by bounding the exponential difference
by one. This proves (4.2) on each degree, hence on the direct sum.

### Endpoint square function

At the Clifford pole z, the invariant projector has diagonal

    Pi_j^C(z,z)=(2j+1) kappa_j,
    kappa_j=(1+2P_j(0))/3               for even j.         (4.13)

Indeed the orbit of z under C has six points; two have dot product +/-1
with z and four have dot product zero, each with multiplicity four.
For all even j>=4, `kappa_j>=1/8`: the most negative relevant value is
`P_6(0)=-5/16`, and the absolute central-binomial values decrease thereafter.
The degree-two invariant space is zero, as (4.13) also gives.

Equations (4.7) and (4.13) give exactly

    S_model(L;z,z)
      =a^2 N L sum_(j>=2, j even)
          exp(-j/L) [exp(-j/L)-exp(-2j/L)]^2
          (2j+1)P_j(0)^2 kappa_j^2.                      (4.14)

For even j between L and 2L, the exponential factors are bounded below by
positive absolute constants; `(2j+1)P_j(0)^2>=1` by (4.10); and
`kappa_j^2>=1/64`. There are at least L/2 such degrees. This proves the lower
bound in (4.4). The upper follows from `(2j+1)P_j(0)^2<=4`, `kappa_j<=1`,
and the convergent geometric sum. This proof already suffices for the power
separation, without any asymptotic formula.

For the more precise (4.5), the central-binomial asymptotic gives, along
even j tending to infinity,

    (2j+1)P_j(0)^2 -> 4/pi,    kappa_j^2 -> 1/9.

Divide (4.14) by `a^2 N L^2`. The even-degree mesh has step `2/L`, and all
summands have an integrable exponential upper envelope. The Riemann sum tends
to

    (2/(9pi)) integral_0^infinity exp(-s)(exp(-s)-exp(-2s))^2 ds
       =(2/(9pi)) (1/3-2/4+1/5)
       =1/(135pi).

This establishes (4.5), rather than inferring it from numerical samples. QED.

### Meaning and limitation of the model

The coherent contribution is concentrated on smoothed equatorial relations;
Funk averaging supplies its signs `P_j(0)`. The square function is sensitive
to these correlations even when every cap has a uniformly correct upper
order of magnitude. Positivity and small cap mass therefore do not turn
(13) into an elementary consequence of the Ramanujan-size operator bound.

The model lacks the MOST IMPORTANT additional restriction of the actual
problem: the multipliers across degrees and times must all come from the
fixed operators `A_j=3 Pi_C pi_j(T) Pi_C` via the same polynomials `Q_t`.
It also lacks finite arithmetic word support and unique factorization on
the tree. The theorem does not show that these extra properties are
insufficient. It does not show EP is false. It shows only that an argument
using (a)--(d) alone cannot prove EP, and that EP is strictly stronger than
cap upper bounds within this wider class.

## 5. Finite measurements for the actual operators

For clarity, these measurements concern the actual cached Hecke operators,
not the model of Section 4. The cache is from the previous spectral research
bundle, which contains all even degrees through 1000.

`probe_axes.py` uses 32 deterministic axes and all 1,024 ordered pairs, with
several symmetric axes, three axes close to the north pole, and 25 unit vectors
from a normal random generator with seed 20261006. At the following tested
times the largest truncated value occurred at the north-pole pair:

| t | J=N^(1/3) | maximum sampled S_(<=1000)/(NJ) | uniform analytic tail/(NJ) |
|---|---:|---:|---:|
| 12 | 16 | 1.7539351037 | 1.16e-22 |
| 15 | 32 | 2.5724727060 | 6.874e-9 |
| 18 | 64 | 3.3105445153 | 0.0620023252 |

The tail is bounded using (3.4) with M=1000. The finite retained sum uses
floating-point linear algebra and is NOT interval-certified. In particular,
adding the analytic tail is not a complete roundoff-certified enclosure.
No continuous mesh error estimate is supplied. These are not bounds on
`sup_(x,y)`, and they do not establish logarithmic rather than small-power
growth with t.

At the north pole the spectral split of Section 2 has, for example,

    t=18,J=64: D_sp/(NJ)=3.7775580755,
               C_sp/(NJ)=-0.4670135602.

At t=12 its cross term is positive. Thus even the sign of that spectral
cross contribution cannot simply be fixed from these samples. No bound on
it follows from the small observed values.

`probe_root.py` also evaluates t=21,24, but its analytic degree-1000 tail is
then too large to make a useful full-series comparison. Those rows are kept
in the output explicitly with their large tail bounds, not presented as
reliable full endpoint measurements.

## 6. What remains unproved

There is still no uniform bound

    sup_(x,y) [D_sp(J;x,y)+C_sp(J;x,y)]
        <= C_eta N^(4/3+eta),    J=N^(1/3),

for the ACTUAL Hecke operators. Even a bound on `D_sp` alone is not
established here, and controlling it would not by itself eliminate `C_sp`.
The word-pair expression for this same failure is exactly the user's
`B_mid,long` from equation (13); it has not been replaced by a different
condition in this continuation.

The unconditional pointwise estimate available from the stated spectrum
remains of order `N(t+1)^2 J^2`, or `N^(5/3) poly(t)` at the endpoint. The
new results above do not reduce its exponent. The counterexample in
Section 3 blocks one particular diagonal reduction. The comparison family
in Section 4 blocks proof from a specified weaker list of analytic inputs.
Neither is an impossibility theorem for the actual arithmetic problem.

## 7. Reproducibility and sources

Self-contained certificate and model checks:

    python checks/certify_no_diagonal_cauchy.py
    python checks/check_funk_model.py

They require Python, mpmath, and NumPy; exact enumeration uses integers.
The first check uses interval arithmetic and an analytic tail. The second
uses exact rational inequalities for n<=1000 and finite floating-point
Riemann sums as consistency checks; the infinite model theorem is the
written proof in Section 4.

Optional actual spectral probes require the prior bundle's cached spectra
and stable spherical-harmonic helper:

    export MMX_PREVIOUS_DIR=/path/to/memory_magic_spectral_research
    OPENBLAS_NUM_THREADS=1 python checks/probe_root.py
    OPENBLAS_NUM_THREADS=1 python checks/probe_axes.py

If needed, compile the previous helper as documented in that bundle. The
previous bundle is intentionally not copied into this archive.

References and inherited sources:

1. `mmx_endpoint_attempt/PROOF_UPDATE.md` (2026-10-06), Sections 1, 2 and 6:
   normalization, conditional endpoint-to-rate implication, and equation (13).
2. NIST Digital Library of Mathematical Functions, 14.30.8--14.30.9:
   orthogonality and spherical addition formula, with our harmonics rescaled
   from ordinary area to probability area. https://dlmf.nist.gov/14.30
3. I. Khayutin, P. D. Nelson and R. S. Steiner, "Theta functions, fourth moments
   of eigenforms, and the sup-norm problem II," arXiv:2207.12351.
   https://arxiv.org/html/2207.12351 . Its fourth-moment results were inspected
   for a possible input to (2.1). No theorem transferring those expressions,
   fields and uniformities to the present two-endpoint Hecke sum was
   established. It is NOT an input to a claimed estimate here.

There is no new proof of equation (13), EP, or limiting exchange rate 3 in
this file.
