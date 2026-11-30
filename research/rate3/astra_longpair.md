> Copied unchanged from `outreach/mmx_longpair_investigation/PROOF_UPDATE.md` (identical to `outreach/PROOF_UPDATE.md`; 2026-10-06). Its `inherited_proofs/` are identical to `astra_sf_proof.md` and `astra_offdiag.md`. Scripts: `numerics/`, outputs: `numerics/data/astra_longpair/`. Our evaluation: `PROGRESS.md` round 15.

# Long-pair continuation: exact latitude fibres and double centering

Date: 2026-10-05.

## Status

**The requested long-pair upper bound (H) and the limiting exchange rate 3
are not proved in this note.** Two additional uniform estimates are proved:

1. For every fixed rho>0, every exact latitude fibre of the actual
   Clifford+T word ball has at most C_rho 2^{rho t} distinct projective words,
   uniformly in the two real axes and the latitude. The axes need not be
   algebraic or have bounded height.
2. After double centering, the part of the positive pair kernel away from
   equal absolute latitudes is bounded by
   C (t+1)^2 N J^{13/16}, uniformly in both axes, when the cutoff width is
   J^{-1/2}. This is below NJ. This estimate includes long quotients.

Neither assertion estimates the remaining close but unequal latitudes at
the scale at which the Poisson kernel concentrates. The word "proved" here
means the deductions written out below using the stated standard algebraic
sampling theorem and the inherited Ramanujan input; no formal proof assistant
or independent referee has verified the argument. No priority is claimed.
The repository and main.tex have not been changed.

## 1. Notation and exact centering

Use probability area measure sigma on S^2. Put N=2^t, q=2^{t+1}-1 and

    G_t = union of shells of costs s<=t with s=t (mod 2).

There are 24q projective words in G_t. For a source y define the measure

    mu = (1/24) sum_{g in G_t} delta_{g y},    nu = mu - q sigma.

Thus mu(S^2)=q and nu(S^2)=0. For a target x put u=x.z, v=x.w and

    F_x(z,w) = P_r^+(u,v),     r=exp(-1/J),     J>=2,

where

    P_r^+(u,v) = sum_{j>=0, j even} (2j+1) r^j P_j(u) P_j(v).

The normalization P_j(1)=1 is used. Each marginal of F_x is exactly one:

    integral F_x(z,w) d sigma(w) = 1.

Consequently the centered square function is exactly

    S_t(J;x,y) = <nu tensor nu,F_x>
               = <mu tensor mu,F_x> - q^2.                (1.1)

This is the same S_t as in the preceding notes. In particular, this note does
not replace q^2 by O(N^2).

For a symmetric integrable kernel G define

    m_G(z) = integral G(z,w) d sigma(w),
    c_G    = integral m_G(z) d sigma(z),
    C G(z,w) = G(z,w)-m_G(z)-m_G(w)+c_G.

Then

    Delta(G) := <nu tensor nu,G>
       = <mu tensor mu,G> - 2q <mu,m_G> + q^2 c_G
       = <mu tensor mu,C G>.                              (1.2)

All one-variable compensating terms in this formula are retained.

## 2. A uniform bound for exact latitude fibres

### Theorem 1

For every rho>0 there is C_rho such that, for all t>=0,

    sup_{x,y in S^2, c in R}
      #{g in Lambda_t : x.gy=c} <= C_rho N^rho.            (2.1)

Lambda_t denotes distinct projective Clifford+T rotations of T-count at most
t. Repeated spellings of the same group element are not counted. The estimate
is uniform even when x,y,c depend on t, or are transcendental.

The proof has three parts: a bounded-height algebraic replacement of the
axes for this finite fibre, a reduction to two quadratic relative norm
equations, and a uniform elementary count of solutions of those equations.

### 2.1 Fixed-field height bounds for words

There is a fixed totally real field

    F0=Q(cos(pi/8))

of degree four containing unit-quaternion lifts of H, S and T. For example

    q_H=(0,1/sqrt(2),0,1/sqrt(2)),
    q_S=(1/sqrt(2),0,0,1/sqrt(2)),
    q_T=(cos(pi/8),0,0,sin(pi/8)).

Twice each displayed coordinate is integral over Z. All conjugates are real,
and every conjugate quaternion has norm one. A normal-form word of T-count
at most t has a representative with O(t+1) generators. Hence one may choose
one of the two unit-quaternion lifts q_g for each g in Lambda_t so that

    2^{C0(t+1)} q_g has integral coordinates in O_{F0},
    h(q_g) <= C0(t+1).                                    (2.2)

Here and below h denotes absolute logarithmic height, applied coordinatewise
or to a fixed-size tuple. The common-denominator assertion is simultaneous
for all g in the ball. The associated 3 by 3 rotation matrices are over
K=Q(sqrt(2)), and their coefficients, after clearing a common power of two,
have integer-pair bit lengths O(t+1).

### 2.2 Algebraic replacement with bounded degree and height

Let A be a nonempty fibre in (2.1) and choose g0 in A. The matrices g-g0,
g in A, span a K-vector space of dimension at most nine. Choose a basis
D1,...,Dd from the actual differences, with d<=9. All entries retain the
O(t+1) bit-length bound. Every member of A therefore satisfies the finite
system

    X^T D_i Y=0  (1<=i<=d),     |X|^2=|Y|^2=1.            (2.3)

The given real x,y provide a solution.

Here is the precise standard sampling input used: a nonempty bounded real
zero set of a nonnegative integer polynomial of fixed degree in a fixed
number of variables has a sample point whose coordinates lie in one number
field of bounded degree and have logarithmic heights bounded by a constant
times the input coefficient bit size. This follows from bounded algebraic
sampling in [1, Algorithm 2.8 and its degree/bit-size analysis, printed
pp. 8-9]. The rational univariate representations in that theorem are the
reason all coordinates can be put in ONE bounded-degree field.

To apply the integer-coefficient version directly, write each D_i=A_i+
sqrt(2) B_i after clearing denominators, and introduce variables R,Z with

    R^2-2=0,    R-1-Z^2=0.

These force R=+sqrt(2), rather than its other real conjugate. Take the sum
of squares of these two equations, the two unit-sphere equations, and

    X^T(A_i+R B_i)Y=0.

It is a nonnegative integer polynomial in eight variables of degree at
most six, with coefficient bit size O(t+1). Its real zero set is compact:
X,Y have norm one, R=+sqrt(2), and Z^2=sqrt(2)-1.

The sampling input produces a real algebraic solution x',y' to (2.3) with

    [Q(x',y'):Q] <= D0,       h(x'),h(y') <= C1(t+1),      (2.4)

where D0,C1 are absolute constants for the fixed gate set. For instance, the
quoted degree bound at degree six in eight variables is 8*7^7; this bound
is very large, but it does not depend on t or on the original axes.

All g in A have the same new value

    x'.g y'=x'.g0 y'=:c'.

The new value need NOT equal the original c. This is sufficient: the
original fibre is contained in an algebraically parameterized fibre with
uniform degree and height bounds. No approximation or continuity argument
is being used here.

### 2.3 Two relative norm equations

Let F be a real number field containing F0 and the sampled coordinates.
It has bounded degree, independent of t. Select nonzero quaternion lifts
q_x,q_y with rotations sending e3 to x',y'. They need not have norm one.
For x' != -e3 one can take

    q_x=(1+x'_3,-x'_2,x'_1,0).

At x'=-e3 take a fixed pi-rotation. Define q_y the same way. All coefficients
have height O(t+1), and their norms are nonzero. Form

    w_g=bar(q_x) q_g q_y.

Then nrd(w_g)=nrd(q_x)nrd(q_y) is independent of g. There is a positive
integer B, with log B=O(t+1), such that all coordinates of B w_g are
integral in O_F for every g in A. Indeed, use (2.2) and multiply by the
leading coefficients of minimal polynomials for the finitely many
coefficients of q_x and q_y. Multiplication by such a leading coefficient
makes an algebraic number integral. All conjugates of B w_g have size at
most exp(C2(t+1)).

Write

    B w_g=(a0,a1,a2,a3),     M=nrd(B w_g).

The third diagonal rotation entry is c', so

    a0^2+a3^2 = (1+c') M/2 =: A0,
    a1^2+a2^2 = (1-c') M/2 =: A1.                          (2.5)

Both A0,A1 are integral in O_F, since they equal the displayed sums of
squares for an actual member of A. They are fixed across the fibre, have
height O(t+1), and are not both zero.

In E=F(i), with the involution bar fixing F and taking i to -i, put

    beta0=a0+i a3,       beta1=a1+i a2.

Thus

    beta0 bar(beta0)=A0,     beta1 bar(beta1)=A1,           (2.6)

with beta0,beta1 integral and of height O(t+1), in a number field of
absolutely bounded degree. The transformation from the chosen quaternion
lifts to (beta0,beta1) is injective: q_x and q_y have nonzero norm, and
F is a real field so F(i)/F has degree two.

If A_i=0, the corresponding beta_i must be zero, because E is a field.
Thus the endpoint cases c'=+/-1 cause no exceptional positive-dimensional
family in the count that follows.

### 2.4 Uniform counting lemma for the norm equations

Suppose [E:Q]<=D, M is a nonzero integral element with all conjugates of
size at most exp(C H), and beta ranges over integral solutions of

    beta bar(beta)=M,     h(beta)<=C H,

where H=t+1 and D,C are fixed. Then for every epsilon>0 the number of
such solutions is at most C_epsilon exp(epsilon H), uniformly in E and M.

Proof. The ideal (beta) divides (M). The positive integer

    m=|Norm_{E/Q} M|

is at most exp(C' H). There are at most tau(m)^D ideal divisors of (M):
above each rational prime there are at most D prime ideals, and each
valuation is bounded by that prime's valuation in m. For every kappa>0,

    tau(m) <= C_kappa m^kappa.

For completeness, primes p>=2^{1/kappa} satisfy e+1<=2^e<=p^{kappa e}.
The finitely many smaller primes have a finite product of constants
sup_{e>=0}(e+1)p^{-kappa e}. This proves the bound without a uniformity
assumption on the number field.

For one fixed principal ideal, choose one admissible beta_*. Other solutions
are beta=u beta_*, where u is a unit with h(u)<=2C H. Uniformly over fields of
degree at most D, the number of such units is O_D((H+1)^D). One direct
justification is as follows. There is c_D>0 such that every non-torsion
algebraic unit of degree at most D has height at least c_D. Indeed, bounded
degree and height at most one allow only finitely many minimal polynomials
(their integer coefficients are bounded), and height zero units are roots
of unity: all their powers have bounded degree and height zero, hence lie
in a finite set by the same coefficient argument. In the logarithmic embedding, the units modulo roots of unity
therefore have a separation bounded below in terms of D. A unit of height
O(H) has all logarithmic coordinates O_D(H), by the product formula. A
packing bound in the fixed-dimensional logarithmic space gives the stated
polynomial count. The number of roots of unity is also bounded in terms
of D. Restricting to relative norm one only decreases this count.

Choose kappa small enough, absorb the polynomial factor in exp(epsilon H),
and multiply by the number of ideal divisors. QED.

Applying the lemma to both equations in (2.6), choosing its epsilon in terms
of rho, proves (2.1). This completes the proof of Theorem 1.

### Corollary 1: exact equal-latitude pairs at the critical improvement scale

Let

    Z_t=(1/24^2) sum_{g,h in G_t, u_g^2=u_h^2} P_r^+(u_g,u_h).

This includes the literal diagonal, stabilizer collisions, and collisions
between DIFFERENT states that merely have the same absolute latitude. By
evenness the entry in an equal-latitude row equals P_r^+(u_g,u_g).
Theorem 1 gives at most 2 C_rho N^rho indices h in each row. Hence

    Z_t <= 2 C_rho N^rho D_t
        <<_rho N^rho [NJ+(t+1)sqrt(N)J^2].                (2.7)

The last step is the diagonal bound from mmx_sf_proof/PROOF_STATUS.md,
Proposition 4. On J=N^{2/5}, the second term is at most a constant multiple
of the first, uniformly in t (since (t+1)2^{-t/10} is bounded). Thus

    Z_t <<_rho N^{1+rho} J.                              (2.8)

For every fixed delta<1/2 choose

    0<rho<(1-2 delta)/5.

Then (2.8) is smaller by a power than N J^{3/2-delta}. In particular for
delta=1/4 and rho=1/20 it is O(N^{29/20}), compared with the target
N J^{5/4}=N^{3/2}.

This does not prove the strict polylogarithmic endpoint at delta=1/2:
N^{o(1)} has NOT been replaced by a fixed power of log N.

## 3. Uniform control away from equal latitudes

The argument here does not sum absolute errors over quotient elements.
It uses double centering first and a tensor Sobolev estimate for the actual
Hecke measure.

Fix one even smooth cutoff chi with 0<=chi<=1, chi(v)=0 for |v|<=1 and
chi(v)=1 for |v|>=2. Let h=1-r and take h<=a<=1. Put

    G_far(z,w)=F_x(z,w) chi((u-v)/a) chi((u+v)/a),
    G_near=F_x-G_far.                                    (3.1)

The near kernel is supported where

    min(|u-v|,|u+v|)<2a,

or equivalently ||u|-|v||<2a. Both kernels are nonnegative. Their centered
contributions need not be nonnegative.

### Lemma 2: norm of the Hecke deviation measure

For every fixed s>1,

    ||nu||_{H^{-s}(S^2)} <= C_s (t+1)sqrt(N).             (3.2)

Proof. On degree l>0 the Fourier coefficients of mu are obtained from
Q_t(A_l) applied to evaluation at y. Ramanujan gives operator norm at most
(t+1)sqrt(N), and the invariant evaluation vector has squared norm at
most 2l+1. Therefore

    ||nu||_{H^{-s}}^2
       <= N(t+1)^2 sum_{l>=1}(2l+1)(1+l(l+1))^{-s}.

The series converges for s>1. The kernel in (3.1) is even in each variable;
one may equally restrict the series to the even harmonics, if only that
part of the inherited spectrum is used. QED.

### Lemma 3: off-resonant anisotropic Sobolev norm

For 0<=s<=2,

    ||G_far||_{H^{s,s}(S^2 x S^2)}
       <= C_s J^{-1} a^{-3/2-2s}.                        (3.3)

Here the squared H^{s,s} norm uses weight
(1+l(l+1))^s(1+m(m+1))^s in the two harmonic degrees. All constants are
uniform in x.

Proof, the L2 estimate. The Legendre product kernel can be written as an
average of spherical Poisson kernels over rotations around x. The elementary
positive-kernel estimate from the preceding note is, for u=cos(theta),
v=cos(psi), A=sin((theta+psi)/2), B=sin((theta-psi)/2),

    P_r(u,v) <= C h / [(h^2+B^2)sqrt(h^2+A^2)].

Since |u-v|=2A|B|, for u!=v this implies

    P_r(u,v) <= C h A/(u-v)^2 <= C h/(u-v)^2.             (3.4)

Use the analogous bound for P_r(-u,v). On the support of G_far both
|u-v| and |u+v| are at least a. The projection of probability sphere area
onto u or v is the uniform probability measure on [-1,1]. Consequently

    ||G_far||_2^2
       <= C h^2 integral integral
             [1_{|u-v|>=a}|u-v|^{-4}
              +1_{|u+v|>=a}|u+v|^{-4}] du dv
       <= C h^2 a^{-3}.                                 (3.5)

Proof, derivatives. Write a branch of the kernel as

    (1/(2 pi)) integral p_r(z.R_x(phi)w) d phi.

On the support in question, the distance |z-R_x(phi)w| is at least
|u-v|>=a, uniformly in phi. For the antipodal branch the analogous bound
is |u+v|>=a. A covariant derivative of total order k<=4 of this Poisson
integrand is bounded in absolute value by C_k a^{-k} times the positive
integrand. This follows by differentiating

    p_r(z.w)=(1-r^2)[h^2+r|z-w|^2]^{-3/2};

a first derivative of |z-w|^2 is O(|z-w|), and its higher derivatives
are bounded. The same estimates hold for mixed derivatives in z,w.
Derivatives of the cutoffs contribute at most the same a^{-k} factor,
on a support where both projection gaps are at least a. Thus the L2 norm
of each total order k<=4 derivative is at most C_k h a^{-3/2-k}, using
(3.5) without the cutoff where necessary. In particular,

    ||G_far||_{H^{2,2}}
      =||(1-Delta_z)(1-Delta_w)G_far||_2
      <= C h a^{-11/2}.

Interpolate this bound with (3.5), by Holder on the two harmonic indices:

    ||G_far||_{H^{s,s}}
      <= ||G_far||_2^{1-s/2} ||G_far||_{H^{2,2}}^{s/2}
      <= C_s h a^{-3/2-2s}.

Use h comparable to 1/J. This proves (3.3).

### Theorem 2: centered far contribution

For 1<s<=2,

    |Delta(G_far)|
       <= C_s (t+1)^2 N J^{-1} a^{-3/2-2s}.              (3.6)

Proof. The tensor-product Sobolev norm satisfies

    ||nu tensor nu||_{H^{-s,-s}}=||nu||_{H^{-s}}^2.

Pair (3.2) with (3.3). This gives (3.6) directly, with no quotient-wise
absolute value sum and no replacement of mu by its mean.

Take s=17/16 and a=J^{-1/2}. Then

    |Delta(G_far)| <= C (t+1)^2 N J^{13/16}.              (3.7)

This is strictly below NJ up to the displayed polynomial, for all t,J.
It is not restricted to the critical curve, or to short quotients.

More generally s=1+eta gives

    |Delta(G_far)| <= C_eta (t+1)^2 N J^{-1}
                           a^{-7/2-2eta}.

For the NJ endpoint scale, this argument controls every fixed cutoff
exponent a=J^{-beta} with beta<4/7, by choosing eta sufficiently small.
It does NOT control the natural width a approximately 1/J. At a=1/J,
the last estimate is of order N J^{5/2+2eta}, not NJ.

### Why the compensating terms cannot be omitted

From (3.4),

    0<=m_far(z), c_far <= C/(J a).

At a=J^{-1/2} their contribution in the centering formula (1.2) can be
of order q^2 J^{-1/2}. This is much larger than NJ on the critical curve.
The estimate (3.7) concerns

    raw_far - 2q <mu,m_far> + q^2 c_far,

NOT raw_far alone and NOT raw_far minus just q^2 c_far.

## 4. The exact remaining expression

Because G_far=0 whenever u^2=v^2, the exact equal-latitude contribution to
the near kernel is precisely Z_t in (2.7). Let

    W_near,neq = (1/24^2)
       sum_{g,h in G_t, u_g^2 != u_h^2} G_near(g y,h y).

Define the centered, unequal-latitude remainder

    B_near,neq = W_near,neq - 2q <mu,m_near> + q^2 c_near. (4.1)

Then the following identity is exact:

    S_t = Delta(G_far) + Z_t + B_near,neq.                (4.2)

For delta=1/4, J=N^{2/5}, the first two terms are already within the
required N J^{5/4} scale. Hence on this curve the missing upper bound is

    sup_{x,y} B_near,neq <= poly(t) N J^{5/4}.            (4.3)

Only pairs with

    0 < ||u_g|-|u_h|| < 2 J^{-1/2}

appear in the raw pair sum in (4.1). The previous short-quotient theorem
can additionally remove those with ell(hg^{-1})<=2 floor(4t/15), at the
same already-controlled cost. Thus (4.3) can be restricted to long, close,
but unequal latitude pairs, while retaining the same one-variable
compensators in (4.1). The discarded near-kernel sum is bounded by the
previous uncentered short-quotient bound since 0<=G_near<=F_x.

**No proof of (4.3) is given.** It contains almost all of the Poisson kernel's
mass even though it is a shrinking subset of the unweighted pair space.
This is why removal of the far part does not establish the desired
centered pair asymptotic.

The exact-level theorem does not bound the number of DIFFERENT levels
within the above interval. The tensor-Sobolev estimate loses its useful
power as the cutoff is decreased to the kernel scale 1/J. These are the
two specific unclosed transitions in this attempt.

For the limiting rate 3 one would need the endpoint-scale control of the
relevant centered remainder, with all required source/target and radius
uniformities. A bound at delta=1/4 alone, even if it were established in
all the required scales, would not be the limiting rate-3 conclusion.
Nor is an estimate only on J=N^{2/5} by itself a proof of the full
all-scale square-function hypothesis.

## 5. Checks actually run

`check_latitude_fibres.py` uses exact integer-pair Q(sqrt(2)) rotation
matrices and exact equality of latitudes. It enumerates all projective
words through t=10 and checks four pairs of axes at every t=0,...,10,
for 44 cases. The largest parity ball has 49,128 words. At t=10 the
largest absolute-latitude fibres in the four cases have sizes
1024, 432, 96 and 14. The exact equal-pair row inequality is checked.
These finite multiplicities are not a fitted or certified asymptotic.
The algebraic sampling algorithm used in the proof of Theorem 1 was not
implemented or numerically approximated.

`check_double_centering.py` checks the complete centered identity against
an independent Legendre expansion at t=2,J=4. The scaled discrepancy is
4.67e-15 and the independent Legendre discrepancy is 1.66e-15. It also
checks off-resonant kernel norms at J=4,8,16,32,64 by Gaussian quadrature
with 400 and 700 nodes per latitude variable. The largest relative change
between those two quadratures is 5.31e-9. These are floating-point
consistency checks, not interval certificates or tests of a supremum.

`check_norm_identities.py` checks, in exact symbolic arithmetic, the three
gate quaternion norms over Q(a), a^4-4a^2+2=0, quaternion norm
multiplicativity, the explicit rotation carrying e3 to an arbitrary unit
vector, and both complementary norm equations. All checks pass. This is
not an implementation of bounded algebraic sampling or a proof of the
remaining pair bound.

## 6. External input

[1] S. Basu, R. Leroy, M.-F. Roy, "A bound on the minimum of a real positive
polynomial over the standard simplex," arXiv:0902.3304. Algorithm 2.8,
"Bounded Algebraic Sampling," and the immediately following degree and
coefficient-bit-size estimates (printed pp. 8-9) reproduce the relevant
sampling input from Algorithms in Real Algebraic Geometry.

Primary-source text inspected at https://arxiv.org/pdf/0902.3304 .
The web PDF screenshot requests failed with a cache error; the algorithm
statement and bounds used here were available in the parsed source text.

The rest of the argument uses the inherited actual Hecke operator,
its Ramanujan interval, the previous diagonal estimate, and the elementary
height, ideal-divisor and unit-packing arguments spelled out above.

## 7. Reproduction

The Python files require numpy, scipy, and sympy. No network is used by the scripts.
From this directory run

    OPENBLAS_NUM_THREADS=1 python check_latitude_fibres.py
    OPENBLAS_NUM_THREADS=1 python check_double_centering.py
    python check_norm_identities.py

`exact_rotations.py` and `kernel_reference.py` are copies of the respective
finite-arithmetic and kernel helpers from the previous local research bundle.
They are included to make these checks self-contained.

The unresolved expression is (4.3), not a missing computation in the
finite tests. No unconditional exchange-rate improvement is claimed.
