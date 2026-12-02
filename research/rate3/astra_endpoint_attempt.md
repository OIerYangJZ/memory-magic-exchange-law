> Copied unchanged from `Astra/mmx_endpoint_attempt/PROOF_UPDATE.md` (2026-10-07). Scripts: `numerics/`, outputs: `numerics/data/astra_endpoint/`. Our evaluation: `PROGRESS.md` round 16.

# Endpoint-curve audit and a microscopic near-fibre bound

Date: 2026-10-06. Continuation of the local memory--magic research notes.

## Status

**The requested estimate (15) has not been proved. No unconditional exchange
rate exceeding 5/2, and no limiting rate 3, is claimed.**

The results established in this note are:

* a conditional implication from a weaker, single-curve, subpower
  square-function hypothesis to every fixed exchange rate below 3;
* a uniform bound on latitude strips of a very small, explicitly bounded
  width, extending the exact-fibre result to some genuinely unequal levels;
* a checked assembly of the inherited far-kernel, short-quotient and new
  microscopic estimates on the single endpoint curve.

The conditional hypothesis and the remaining near-pair estimate are explicitly
unproved. The strip width in the second result is much smaller than the
natural Poisson width. These results must not be reported as an improvement
of the exchange rate. No priority claim is made. The remote repository and
main.tex have not been modified.

## 1. Setting

The measures on S^2 use probability area sigma. Put

    N = 2^t,    q_t = 2^(t+1)-1,
    G_t = union of word shells of costs s<=t, s=t (mod 2),
    mu_y = (1/24) sum_{g in G_t} delta_{g y},
    nu_y = mu_y - q_t sigma.

Here words mean distinct projective Clifford+T group elements, not different
spellings of the same element. Thus |G_t|=24q_t. The full word ball is the
disjoint union G_t union G_{t-1}, with G_{-1} empty.

Let

    Q_0=1, Q_1=X, Q_t=X Q_{t-1}-2 Q_{t-2},
    K_{j,t}(x,y)=sum_a Q_t(lambda_{j,a}) F_{j,a}(x) conj(F_{j,a}(y)),
    S_t(J;x,y)=sum_{j>=2, j even} exp(-j/J) |K_{j,t}(x,y)|^2/(2j+1).

The nonconstant Ramanujan interval implies

    |K_{j,t}(x,y)| <= (t+1) sqrt(N) (2j+1).                 (1.1)

This note uses the inherited exact identities

    K_{j,t}(x,y)=(2j+1) integral P_j(x.z) d mu_y(z),
    S_t(J;x,y)=<nu_y tensor nu_y,F_x>,
    F_x(z,w)=P_r^+(x.z,x.w),   r=exp(-1/J),

where

    P_r^+(u,v)=sum_{j>=0, j even} (2j+1) r^j P_j(u)P_j(v).

Every marginal of F_x has integral one. In particular the original main term
is exactly q_t^2, not an unspecified multiple of N^2.

## 2. A weaker sufficient hypothesis for the limiting rate

### Unproved hypothesis EP

For every eta>0 there is a finite C_eta, independent of t,x,y, such that

    sup_{x,y} S_t(N^(1/3);x,y) <= C_eta N^(4/3+eta)         (EP)

for all t>=3.

The full smoothed series is meant here. A bound for the truncated square
function only at j<=N^(1/3) is not automatically EP, because its uncontrolled
tail cannot be discarded. No claim that EP has been proved is made.

### Proposition 1 (conditional implication)

EP implies the cap bound

    sup_{x,y} #{g in Lambda_t: dist(g y,x)<=N^(-1/3)}
        <= C_eta' N^(1/3+eta/2),                           (2.1)

for every eta>0. Consequently, under the inherited cell-injection and Gibbs
reduction, every fixed exchange rate alpha<3 follows.

#### Proof of the cap estimate

The spherical Poisson kernel is

    p_r(u)=(1-r^2)/(1-2ru+r^2)^(3/2)
          =sum_{j>=0}(2j+1)r^j P_j(u).

For J>=2, r=exp(-1/J), and theta<=1/J,

    p_r(cos(theta)) >= J^2/4.

Indeed 1-r^2>=1/J, while

    (1-r)^2+2r(1-cos(theta)) <= 2/J^2.

This even gives J^2/(2 sqrt(2)), so the stated constant is conservative.
Therefore

    1_{dist(z,x)<=1/J}
      <= (4/J^2)[p_r(x.z)+p_r(-x.z)].

Integrating gives

    mu_y(cap) <= (8/J^2)[q_t+sum_{j>=2, even} r^j K_{j,t}(x,y)].

Cauchy--Schwarz, with the original exponential weights, yields

    |sum_{j>=2, even} r^j K_{j,t}|
      <= S_t(J;x,y)^(1/2)
         [sum_{j>=2, even}(2j+1)r^j]^(1/2)
      <= 2J S_t(J;x,y)^(1/2).

Thus

    mu_y(cap) <= 8q_t/J^2 + 16 S_t(J;x,y)^(1/2)/J.        (2.2)

On J=N^(1/3), EP gives O_eta(N^(1/3+eta/2)). Multiplication by 24
converts to a parity-ball word count. Apply the same statement at t-1 and use
monotonicity of cap radius to obtain (2.1) for Lambda_t. The finitely many
small t are absorbed in the constant. Fixed multiplicative changes in the
angular radius are harmless by a bounded covering of a spherical cap.

#### Proof of the rate implication, including the lower-order constant

Fix alpha<3. Choose eta>0 so that

    beta=1/3+eta/2 < 1/alpha.

For the target accuracy epsilon=2^(-L) and t<=alpha L,

    epsilon <= 2^(-t/alpha) <= 2^(-t/3).

The cap bound and monotonicity give a bound C_alpha 2^(beta t) on the
reachable phase-cell count n_L(t). As usual, each reachable cell is charged
to a representative word. At larger t use the trivial n_L(t)<=C 2^L.

The Gibbs partition sum is bounded by

    sum_{t<=alpha L} C_alpha 2^((beta-1/alpha)t)
      + sum_{t>alpha L} C 2^(L-t/alpha).

Both geometric sums are bounded independently of L, with constants depending
on alpha. This gives the required A=O_alpha(1) in the inherited Gibbs lemma,
not merely an untracked o(L) error. QED.

This proposition does not prove a finite-L coefficient exactly equal to 3.
It establishes the conditional implication to every fixed alpha<3, which is
the limiting-rate statement. It also explains why a fixed polylogarithmic
loss at the endpoint is stronger than necessary: N^{o(1)} is sufficient.

### Tail warning for finite computations

For an integer M>=J, (1.1) gives the unconditional tail bound

    sum_{j>M, j even} r^j |K_{j,t}|^2/(2j+1)
       <= N(t+1)^2 sum_{j>M}(2j+1) exp(-j/J)
       << N(t+1)^2 J(M+J+1) exp(-M/J).                    (2.3)

One can bound the tail using M of order J log N, but neither this estimate
nor a finite spectral table supplies the uniform EP bound for the retained
frequencies.

## 3. Common denominators and a positive-minimum gap

### Lemma 2 (fixed coefficient size)

For every t>=0 and every g in Lambda_t there are integral 3 by 3 matrices
A_g,B_g such that, with D_t=2^ceil(t/2),

    D_t g = A_g + sqrt(2) B_g,
    |(A_g)_{ij}| <= D_t,    sqrt(2)|(B_g)_{ij}| <= D_t.    (3.1)

Proof. The Bloch Clifford matrices are signed permutation matrices. Each T
introduces a denominator sqrt(2), so t occurrences suffice for a common
denominator (sqrt(2))^t, and multiplication by sqrt(2) when t is odd gives
D_t. Both real embeddings of every generator are orthogonal. Thus each
entry a+b sqrt(2) of D_t g satisfies |a+b sqrt(2)|<=D_t and
|a-b sqrt(2)|<=D_t. Adding and subtracting proves (3.1). QED.

### Minimum-gap input

For fixed numbers of variables and degree, an integer polynomial strictly
positive on a fixed rational compact box has a minimum at least

    2^(-C(tau+1)),                                        (3.2)

where tau bounds coefficient bit size and C depends only on those fixed
parameters and the box. This follows by subdividing the box into a fixed
number of rational simplices and applying Basu--Leroy--Roy, Theorem 2.16 [1].
It applies without a nondegeneracy hypothesis.

For clarity, the application below has eight variables, degree at most six,
and coefficient bit size at most 2t+64 after the integral affine map to any
simplex of the standard triangulation of [-2,2]^8. The computation in
checks/check_endpoint_algebra.py inserts k=8,d=6,tau=2t+64 into Theorem 2.16.
Replacing each half-log by its integer bit length only weakens the bound.
It gives the following safe exponent for the reciprocal minimum:

    L(t) = 215236129678111359048 * t
           + 17434126503999278512956.                     (3.3)

Thus a strictly positive polynomial in this application has minimum greater
than 2^(-L(t)). These very large constants are deliberate; no claim of a
useful small exponent is hidden in the argument.

## 4. A microscopic strip theorem

### Theorem 3

There is an absolute A_star>0 such that, for every rho>0,

    sup_{x,y in S^2, c in R}
      #{g in Lambda_t: |x.g y-c|<=2^(-A_star(t+1))}
         <= C_rho N^rho.                                  (4.1)

One may take A_star=10^24 with the conservative constants in this note.
The estimate is uniform in real, including transcendental, axes and centers.
It is not a statement at width N^(-1/3) or N^(-2/5).

#### Proof

Let A be the set in (4.1), suppose it is nonempty, and fix g0 in A. Use the
common denominator D=D_t of Lemma 2 and write

    D(g-g0)=A_g^*+sqrt(2)B_g^*.

The integer entries of A_g^*, B_g^* have magnitude at most 2D. Introduce
X,Y in R^3 and R,Z in R. Define the integer polynomial

    P_A(X,Y,R,Z)
      = (|X|^2-1)^2 + (|Y|^2-1)^2
        + (R^2-2)^2 + (R-1-Z^2)^2
        + sum_{g in A} [X^T(A_g^*+R B_g^*)Y]^2.           (4.2)

It is nonnegative, has eight variables and degree at most six. It is not
necessary to select a poorly conditioned basis of the difference matrices;
using every member of A increases coefficient bit size by only O(t).

More explicitly, the coefficient l1 norm of each unsquared bilinear term
is at most 36D. Since |A|<=72N and D^2<=2N, the coefficient l1 norm of (4.2)
is at most

    50+1296 |A| D^2 <= 50+186624 N^2 < 2^18 N^2.

A simplex in the standard triangulation of [-2,2]^8 has an integral affine
parametrization whose component coefficient l1 norms are at most 34.
Substitution therefore multiplies the polynomial coefficient l1 norm by at
most 34^6<2^31. The coefficient bit size 2t+64 used in (3.3) is safely larger
than the resulting bound, including a sign bit.

At the original axes x,y, take

    R=sqrt(2),   Z=sqrt(sqrt(2)-1).

This point lies in [-2,2]^8. If the strip width is w, then

    |x.(g-g0)y| <= 2w

for each g in A. Consequently

    P_A(x,y,sqrt(2),sqrt(sqrt(2)-1))
       <= 4|A|D^2 w^2 <= 576 N^2 w^2.                    (4.3)

Suppose that P_A had no zero in [-2,2]^8. Its minimum would be positive,
and by (3.3) would be greater than 2^(-L(t)). But with

    w=2^(-10^24(t+1)),

(4.3) is at most 2^(2t+10-2*10^24*(t+1)), which is strictly less than
2^(-L(t)) for all t>=0. The exact linear inequality is checked by the
integer-arithmetic script. This is a contradiction.

There is therefore a real zero (X',Y',R',Z') of P_A in the box. At this zero,
X',Y' are unit vectors. The equations R'^2=2 and R'=1+Z'^2 force R'=+sqrt(2).
Every square in (4.2) vanishes, so

    X'.gY' = X'.g0Y'    for every g in A.                  (4.4)

Apply the preceding note's uniform exact-latitude-fibre theorem to the NEW
axes X',Y' and the NEW common latitude. It gives |A|<=C_rho N^rho, proving
(4.1). QED.

This is a quantitative algebraic alternative, not the invalid assertion
that two nearby values at the original axes must be equal. The new axes need
not be near the original axes.

### What is used from the preceding exact-fibre theorem

The theorem is reproduced in inherited/LONGPAIR_PROOF.md. Its inputs are
bounded algebraic sampling and a norm-equation count. A finite exact fibre
can be placed in the zero set of at most nine bilinear K=Q(sqrt(2)) equations;
bounded sampling gives axes in a field of bounded degree and height O(t).
After an invertible quaternion change of coordinates, the fibre injects into
pairs of integral solutions

    beta_i * conjugate(beta_i) = A_i

in a bounded-degree field, all of height O(t). Ideal-divisor counting bounds
the possible principal ideals by exp(o(t)). Generators of one such ideal
differ by units of height O(t); fixed degree gives only polynomially many
of those. This yields C_rho N^rho uniformly in the original real axes.
The present theorem extends that argument using the strictly positive
minimum gap, not by assuming the original axes have bounded height.

## 5. Contribution of all ultra-close pairs

Write u_g=x.gy, and let Y_t(J;x,y) be the normalized positive-kernel sum over
pairs with

    ||u_g|-|u_h|| <= w_t,    w_t=2^(-A_star(t+1)).

This includes exact coincidences and genuinely unequal latitudes.

### Proposition 4

Whenever w_t<=c(1-r)^2, for an absolute sufficiently small c,

    Y_t(J;x,y) <<_rho N^rho [NJ+(t+1)sqrt(N)J^2].          (5.1)

#### Proof

The strip theorem gives at most 2C_rho N^rho possible h for every g. To
compare the kernel entry with the diagonal, use its positive-definite
Legendre expansion:

    |P_r^+(u,v)| <= sqrt(P_r^+(u,u) P_r^+(v,v)).

Its diagonal has the two-sided estimate, with h=1-r,

    P_r^+(u,u) asymp 1/[h sqrt(h^2+1-u^2)].                (5.2)

For the ordinary kernel this follows directly from its positive integral
with denominator h^2+2r(1-u^2)(1-cos(phi)); the even kernel lies between
one half and one times the ordinary diagonal. If ||u|-|v||<=c h^2, then
h^2+1-u^2 and h^2+1-v^2 are comparable. Thus each eligible kernel entry is
at most an absolute multiple of that row's diagonal entry. Summing rows
and using the inherited diagonal estimate proves (5.1). QED.

On J=N^(1/3), the ratio of the second diagonal term to NJ is
(t+1)N^(-1/6), which is bounded. Therefore

    sup_{x,y}Y_t(N^(1/3);x,y) <<_rho N^(4/3+rho).          (5.3)

On the old curve J=N^(2/5), it is O_rho(N^(7/5+rho)); choosing, for example,
rho=1/20 fits below the old N^(3/2) target. The notation N^{o(1)} must not
be replaced by a fixed polylogarithm. The new one-curve implication needs
only this subpower version, but the microscopic width is still the obstacle.

## 6. Reassembly on the endpoint curve

Set J=N^(1/3), a=J^(-1/2), and S=floor(2t/9). Keep the same fixed smooth
cutoff and the same definitions G_far,G_near as in the preceding note:

    G_far(z,w)=F_x(z,w) chi((u-v)/a) chi((u+v)/a),
    G_near=F_x-G_far.

The inherited bound gives

    |Delta(G_far)| << (t+1)^2 N J^(13/16)
                    = (t+1)^2 N^(61/48).                 (6.1)

The preceding short-quotient theorem, with S=floor(2t/9), gives

    U_{t,S}(J;x,y) << poly(t) N^(4/3).                    (6.2)

Here the power budgets are, term by term,

    N 2^S:                                      11/9,
    NJ:                                         4/3,
    sqrt(N) J^(3/2) 2^(3S/2):                   4/3,
    sqrt(N) J^2 2^(S/2):                        23/18.

The logarithmic factors are fixed polynomials in t and can be absorbed
into N^eta for any fixed eta>0. Notice that the endpoint-curve cutoff here
is 2S approximately 4t/9, not the old 8t/15 cutoff.

Remove from the raw near sum every pair satisfying either

    ell(hg^(-1))<=2S,   or   ||u_g|-|u_h||<=w_t.

Let W_mid,long be the remaining raw normalized near-kernel sum, and define

    B_mid,long = W_mid,long
                 -2q_t <mu_y,m_near> + q_t^2 c_near.      (6.3)

The one-variable compensators are exactly those of the FULL near kernel;
they are not recomputed after deleting a set of word indices. There is an
exact identity

    S_t = Delta(G_far) + V_t + B_mid,long,                 (6.4)

where V_t is the nonnegative raw sum removed from the near kernel. Positivity,
(5.3), and (6.2) give, for every eta>0,

    0<=V_t<=C_eta N^(4/3+eta).                            (6.5)

Thus the still unproved endpoint assertion is

    for every eta>0,
    sup_{x,y} B_mid,long <= C_eta N^(4/3+eta),
    J=N^(1/3).                                           (R -- UNPROVED)

The raw sum in B_mid,long is supported on

    ell(hg^(-1))>2 floor(2t/9),
    w_t < ||u_g|-|u_h|| < 2J^(-1/2).

The natural Poisson scale 1/J remains well inside that interval. An enormous
range of unresolved scales separates w_t from 1/J. In particular (5.3) does
not bound the contribution at width N^(-1/3).

Equations (6.1), (6.4), and (6.5) show that (R) is sufficient for EP.
Conversely, EP gives the same upper bound for B_mid,long, because V_t>=0.
These are equivalences up to already-controlled errors, not a proof of
(R). The lower side B_mid,long>=-|Delta(G_far)|-V_t follows from S_t>=0;
it is the upper side that remains unproved.

The user's old estimate (15), at J=N^(2/5), can likewise be restricted to
gaps greater than w_t at a controlled cost. That does not prove the old
estimate either. The change of curve is a simplification of a sufficient
hypothesis, not a numerical improvement of an established exponent.

## 7. A tempting endpoint completion shortcut does not close the proof

The repository's congruence reformulation has a useful parameter audit. Write
N=R^4 and set epsilon=R^(-4/3), the endpoint curve. In the optimized
Dirichlet fibration, the quantities satisfy

    Norm_K(H) asymp R^(4/3),
    q=Norm_K(H)^2 asymp R^(8/3)=N^(2/3),
    T0=number of transverse-box points asymp R^(8/3)=q.

The expected count T0/Norm_K(H) is sqrt(q)=N^(1/3). A *pure* completed
character sum of length q suggests exactly that error scale. However the
actual summand includes the nonperiodic norm-form coefficient

    a_chi(Hn-Norm(g)),

so it is a shifted convolution, not a pure character sum. Dropping that
weight is not a bound for the actual count. A generic weighted completion
estimate sqrt(q * sum |weight|^2) gives size q when there are q unit-size
weights; that is N^(2/3), not N^(1/3). This calculation is a check against a
false completion argument, not a claim that every method for that sum fails.

This audit uses research/rate3/agent_burgess.md at repository commit
75e8f8ec7abff7536cb852a3243f7053ff278e6d, sections 1--3. Its stated warning
that the per-character square-root estimate is not established remains
important even after changing to the endpoint curve.

A second external route inspected was the coefficient-sensitive determinant
method for affine surfaces with a congruence side condition [2]. Its explicit
hypotheses concern a surface in three integer variables and a congruence in
two of them. No reduction with the required coefficient, box, and error
uniformities for (R) was obtained. It is not used as an input here.

## 8. Checks actually run

1. check_endpoint_algebra.py uses exact integers and rational numbers. It
   checks the explicit Basu--Leroy--Roy minimum-gap exponent, the microscopic
   width inequality for all t via its affine coefficients, the endpoint
   power budget, and positive Gibbs-series margins for four example values
   of alpha<3. It does not assert EP.
2. check_finite_identities.py checks all 36,816 distinct projective rotations
   through cost 9 with exact Q(sqrt(2)) integer-pair arithmetic. It verifies
   orthogonality, the common denominator, and both coefficient bounds (3.1).
3. The same script independently compares the positive pair kernel with a
   Legendre expansion in nine cases at t=2,3,4. It checks the linear Poisson
   expression and the Cauchy--Schwarz cap majorant. Largest scaled
   discrepancies: pair expression 1.19e-13; linear expression 4.94e-15.
   These kernel tests use floating point, not interval arithmetic.

Neither bounded algebraic sampling nor minimization of P_A was implemented.
No finite test establishes the limiting strip theorem or the missing
asymptotic supremum. Their roles are respectively the written deduction
from [1] and the explicitly unproved hypothesis (R).

## References and dependencies

[1] S. Basu, R. Leroy, M.-F. Roy, "A bound on the minimum of a real positive
polynomial over the standard simplex," arXiv:0902.3304. Theorem 2.16,
printed pages 15--16, was checked in the PDF, including the formula for
D,rho,rho',tau'. Algorithm 2.8 is the bounded sampling input to the inherited
exact-fibre proof. https://arxiv.org/pdf/0902.3304

[2] T. Browning and M. Verzobio, "Counting integer points on affine surfaces
with a side condition," arXiv:2408.11453. Theorems 1.1--1.2 and Corollary 1.3
were inspected; none is invoked in a claimed proof here.
https://arxiv.org/html/2408.11453v1

The inherited far, short-quotient, diagonal, and exact-fibre statements are
identified at the points of use. The copied LONGPAIR_PROOF.md is provided
for auditing; copying it does not constitute independent referee validation.

## Reproduction

With Python, NumPy and SciPy installed, run from this directory:

    OPENBLAS_NUM_THREADS=1 python checks/check_endpoint_algebra.py
    OPENBLAS_NUM_THREADS=1 python checks/check_finite_identities.py

The scripts write their results next to the scripts. There are no network
requests in them. No manuscript or remote repository writes are performed.

**Final status: (15), (R), and EP remain unproved. The unconditional exchange
rate has not been increased in this continuation.**
