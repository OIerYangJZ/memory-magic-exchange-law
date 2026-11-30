> Copied unchanged from `Astra/mmx_sf_proof/PROOF_STATUS.md` (2026-10-06). Scripts it names are now in `numerics/`, their outputs in `numerics/data/astra_*`; see `numerics/ASTRA_README.md`. Our evaluation: `PROGRESS.md` rounds 14–15.

# Continuation of the square-function proof attempt

Date: 2026-10-05.

**Status: the uniform square-function estimate (SF) below has NOT been proved.**
The results proved in this note are finite-dimensional identities, an averaged
bound, an almost-everywhere version, and a uniform estimate for the literal
diagonal in a positive pair kernel. They do not improve the worst-case exchange
rate. Numerical checks are consistency tests, not substitutes for the missing
estimate. The original repository and manuscript have not been modified.

## 1. The exact requested statement

Use probability area measure on the unit sphere. Let

\[
V_j=\mathcal H_j^C,\qquad A_j=3\Pi_C\pi_j(T)\Pi_C,
\]

where C is the 24-element rotational Clifford group. The baseline Ramanujan
input is

\[
\operatorname{spec}(A_j)\subset[-2\sqrt2,2\sqrt2]\quad(j>0).
\]

Let F_{j,a} be an orthonormal eigenbasis, with eigenvalues lambda_{j,a}. Define

\[
Q_0=1,\quad Q_1=X,\quad Q_t=XQ_{t-1}-2Q_{t-2},
\]
\[
K_{j,t}(x,y)=\sum_a Q_t(\lambda_{j,a})F_{j,a}(x)\overline{F_{j,a}(y)},
\qquad
E_t(J;x,y)=\sum_{\substack{2\le j\le J\\j\ {\rm even}}}
\frac{|K_{j,t}(x,y)|^2}{2j+1}.
\]

The requested estimate is: for some FIXED delta in (0,1/2], there are fixed
constants B,C, independent of t,J,x,y, such that

\[
\sup_{x,y}E_t(J;x,y)
\le C(1+t+\log(2+J))^B\big[J^2+2^tJ^{3/2-\delta}\big].\tag{SF}
\]

The previous note proves the implication from SF to every fixed exchange rate
strictly below min(3,5/2+delta). It does not prove SF. This note uses N=2^t and
keeps all four quantifiers in SF.

## 2. An exact one-endpoint integral and its unconditional bound

### Proposition 1
For every fixed x, every t>=0 and J>=2,

\[
\int_{S^2}E_t(J;x,y)\,d\sigma(y)
=\sum_{\substack{2\le j\le J\\j\ {\rm even}}}
\frac{\sum_a |Q_t(\lambda_{j,a})|^2|F_{j,a}(x)|^2}{2j+1}
\le \lfloor J/2\rfloor\,2^t(t+1)^2.\tag{1}
\]

The analogous statement holds with x and y interchanged.

Proof. Integrate the square of each eigenfunction expansion. Orthonormality
eliminates terms with distinct a. On the Ramanujan interval,

\[
Q_t(2\sqrt2\cos\theta)=2^{t/2}U_t(\cos\theta),\qquad |U_t|\le t+1.
\]

Finally, the Clifford-invariant projector is dominated, as a positive operator,
by the full degree-j projector, so

\[
\sum_a|F_{j,a}(x)|^2\le 2j+1.
\]

Sum over the at most floor(J/2) even degrees. QED.

For comparison, the same pointwise Cauchy--Schwarz argument gives only

\[
\sup_{x,y}E_t(J;x,y)
\le 2^t(t+1)^2(2m^2+3m),\qquad m=\lfloor J/2\rfloor,\tag{2}
\]

which is of order N J^2, not the desired N J^{3/2-delta}.

### Corollary 2: a simultaneous almost-everywhere endpoint estimate
For every fixed x, for almost every y there is a FINITE constant C_x(y) such that
for all t>=0 and J>=2,

\[
E_t(J;x,y)\le C_x(y)\,2^tJ(t+1)^4[1+\log J]^2.\tag{3}
\]

Proof. The nonnegative function

\[
Z_x(y)=\sum_{t=0}^{\infty}\sum_{k=1}^{\infty}
\frac{E_t(2^k;x,y)}{2^t2^k(t+1)^4(k+1)^2}
\]

has finite integral by (1), since the integral is at most

\[
\frac12\sum_{t\ge0}(t+1)^{-2}\sum_{k\ge1}(k+1)^{-2}<\infty.
\]

Thus Z_x(y)<infinity for almost every y. Each summand is at most Z_x(y).
Choose k=ceil(log_2 J) and use monotonicity of E in J. QED.

**Quantifier warning.** This does not bound sup_y C_x(y). In particular (3),
which has no J^2 term, fails at x=y=z_hat and t=0 as J tends to infinity.
The missing J^2 term in that example is precisely why SF includes it. Adding
that term does not establish a uniform constant by the preceding argument.
The corollary is not an improvement of the adversarial-frame theorem.

## 3. A fully positive geometric representation, with the main term retained

Let shell_s denote projective Clifford+T words of minimal T-count s and set

\[
\mathcal G_t=\bigcup_{\substack{0\le s\le t\\s\equiv t\pmod2}}
\mathrm{shell}_s.
\]

The shell recurrence implies

\[
Q_t(A)=\frac1{24}\sum_{g\in\mathcal G_t}\pi(g),\qquad
|\mathcal G_t|=24(2^{t+1}-1).
\]

Write u_g=x dot (g y), and let L_j denote the ordinary Legendre polynomial
normalized by L_j(1)=1. The addition theorem gives

\[
K_{j,t}(x,y)=\frac{2j+1}{24}\sum_{g\in\mathcal G_t}L_j(u_g).\tag{4}
\]

For 0<r<1 define

\[
\mathcal P_r(u,v)=\sum_{j\ge0}(2j+1)r^jL_j(u)L_j(v),
\qquad
\mathcal P_r^+(u,v)=\frac{\mathcal P_r(u,v)+\mathcal P_r(-u,v)}2.
\]

The Legendre product formula and the spherical Poisson kernel give

\[
\mathcal P_r(u,v)=\frac1{2\pi}\int_0^{2\pi}
\frac{1-r^2}{[1-2r(uv+\sqrt{1-u^2}\sqrt{1-v^2}\cos\phi)+r^2]^{3/2}}\,d\phi.
\tag{5}
\]

In particular, both P_r and P_r^+ are nonnegative kernels.

### Proposition 3: exact centered pair identity

\[
\boxed{
\sum_{\substack{j\ge2\\j\ {\rm even}}}r^j
\frac{|K_{j,t}(x,y)|^2}{2j+1}
=\frac1{24^2}\sum_{g,h\in\mathcal G_t}\mathcal P_r^+(u_g,u_h)
-(2^{t+1}-1)^2.}
\tag{6}
\]

Proof. Expand the square in (4), interchange finite sums with the absolutely
convergent Poisson series, and remove the j=0 term. QED.

For r=exp(-1/J), denote the left side by S_t(J;x,y). Then

\[
E_t(J;x,y)\le e\,S_t(J;x,y).\tag{7}
\]

Conversely, a bound for E at every dyadic cutoff implies the corresponding
bound for S, with the same powers of J: split the Poisson series into
j<=J and 2^kJ<j<=2^{k+1}J, whose weights decrease exponentially in 2^k.
This remains true with any fixed polynomial loss in t and log J.

Thus (6) is an equivalent smoothed formulation of the requested estimate.
It is not enough to bound the uncentered double sum by a multiple of N^2;
the explicitly subtracted main term is essential.

## 4. The literal diagonal already has the endpoint size in the critical range

Split the double sum in (6) into

\[
D_t(J;x,y)=\frac1{24^2}\sum_{g\in\mathcal G_t}\mathcal P_r^+(u_g,u_g),
\]
\[
O_t(J;x,y)=\frac1{24^2}\sum_{g\ne h}\mathcal P_r^+(u_g,u_h).
\]

This is a split by WORD INDICES. Distinct words with identical latitudes, or
even identical states, are included in O, not D. No such collisions are dropped.

### Proposition 4
Uniformly in x,y,t,J>=2,

\[
D_t(J;x,y)\ll NJ+(t+1)\sqrt N\,J^2.\tag{8}
\]

Consequently D_t is O(NJ) whenever (t+1)J<=sqrt(N), and in particular
asymptotically on the critical curve J=N^{2/5}, t=log_2 N.

Proof, step 1: the diagonal Poisson kernel. Write h=1-r and
s=sqrt(1-u^2). In (5) with v=u the denominator is

\[
h^2+2rs^2(1-\cos\phi).
\]

For r=exp(-1/J), h is comparable to 1/J. Estimating the integral on
[-pi,pi] using 1-cos(phi) comparable to phi^2 gives

\[
\mathcal P_r(u,u)\ll\frac1{h\sqrt{h^2+s^2}}
\ll J\min(J,s^{-1}).\tag{9}
\]

The convention at s=0 is min(J,infinity)=J. Cauchy--Schwarz in the Legendre
series shows |P_r(-u,u)|<=P_r(u,u), so (9) also bounds P_r^+(u,u).

Step 2: a uniform cap bound that uses only the baseline spectrum. Let
B_t(a;x,y) count words g in G_t whose state gy has distance at most a
from either x or -x. The positive antipodal Poisson majorant of these caps,
combined with

\[
|K_{j,t}(x,y)|\le (t+1)\sqrt N(2j+1),
\]

gives

\[
B_t(a;x,y)\ll Na^2+(t+1)\sqrt N,\qquad 0<a<=1.\tag{10}
\]

Explicitly, multiply the Poisson kernel with radius 1-a by C a^2. The
constant harmonic contributes O(Na^2), and the other even harmonics contribute
at most C a^2(t+1)sqrt(N) sum_j(2j+1)(1-a)^j=O((t+1)sqrt(N)).
No hypothesized improved cap estimate is used here.

Step 3: layer cake. Put theta_g=distance(gy,{x,-x}). Since sin(theta_g)
is comparable to theta_g on [0,pi/2], (9) yields

\[
D_t\ll J\left[N+\int_{1/J}^1 B_t(a;x,y)a^{-2}\,da\right].
\]

Substitute (10). The two integrals are O(N) and O((t+1)sqrt(N)J), respectively.
This proves (8). QED.

## 5. The precise remaining inequality

Equations (6) and (8) show that in the critical range the missing step is

\[
\boxed{
\sup_{x,y}\{O_t(J;x,y)-(2^{t+1}-1)^2\}
\ll\operatorname{poly}(t,\log J)
\big[J^2+N J^{3/2-\delta}\big],\quad\delta>0.}
\tag{11 -- NOT PROVED}
\]

The lower side is already automatic: since S>=0,

\[
O_t-(2^{t+1}-1)^2\ge-D_t
\]

In particular,

\[
O_t-(2^{t+1}-1)^2\ge -C NJ
\]

on the critical curve for sufficiently large N. Only the upper side in (11)
is missing.

On J=N^{2/5}, equivalently N=J^{5/2}, the main term is of order J^5 and
the desired error is J^{4-delta} up to logarithms. Thus the necessary
relative precision is J^{-1-delta}. Dropping the main term, applying
Cauchy--Schwarz before preserving it, or citing unweighted spectral density
would not establish (11).

## 6. A counterexample to one tempting inference, NOT to the actual SF

A one-endpoint averaged estimate, orthonormality, Clifford invariance, and
the Ramanujan interval do not imply SF. To see this rigorously, keep the same
spaces V_j, but replace A_j by the artificial self-adjoint operator

\[
\widetilde A_j=2I.
\]

Its spectrum lies in the required interval and its Q_t polynomials satisfy
the same recurrence. For t divisible by four,

\[
|Q_t(2)|=2^{t/2}.
\]

At z_hat the invariant projector obeys

\[
\Pi_j^C(\hat z,\hat z)
=(2j+1)\left(\frac13+\frac23 L_j(0)\right)\asymp j
\]

for large even j. Therefore

\[
\widetilde E_t(J;\hat z,\hat z)\gg NJ^2.
\]

Choose t=20m and J=2^{8m}; then J=N^{2/5}. This exceeds the right side of
SF by a factor of order J^{1/2+delta}, faster than every allowed polynomial
in t and log J. Yet Proposition 1 continues to hold for this artificial system.

This example is deliberately NOT asserted to have the geometric formula
A_j=3 Pi_C pi_j(T) Pi_C, or the actual eigenvalue distribution. It isolates
why the averaged result cannot be promoted by continuity or a generic
spectral-norm argument. Any uniform proof must use more of the actual operator.

## 7. Verification and literature checks

The script verify_identities.py checks:

* (1) against independent spherical quadrature for (J,t)=(20,0),(20,5),(40,12).
  The quadrature is exact in polynomial degree before floating-point errors.
* (5) on twelve randomly selected pairs using independent angular quadrature.
* (6) against independent Matsumoto--Amano word enumeration at t=2, using
  168 parity-ball words, r=1/2 and a harmonic cutoff of 100.

The largest observed relative/naturally scaled discrepancy was 2.16e-14.
These are floating-point consistency checks, not interval certificates and
not tests of an asymptotic supremum.

root_energy.py recomputes the north-pole energy from the previous cached
spectra for all even j<=1000 and times through 300, using normalized Chebyshev
recurrences. For example, at (t,J)=(25,1000), E/(NJ)=10.568184776707998.
No power-law or logarithmic asymptotic is inferred from this finite range.

A potentially relevant theorem was checked rather than silently imported:
Matthiesen, 'Linear correlations amongst numbers represented by positive
definite binary quadratic forms', arXiv:1106.4690v3, Theorem 1.1. It requires
pairwise affine independence and gives o(N^d), not the needed uniform
power-saving error in a thin domain. The fixed-shift four-factor pattern
m, n-m, m+h, n-m-h has affine dependencies, so that theorem cannot simply
be applied to the remaining correlation here. The article itself explicitly
separates the affine-dependent case.

The weight-aspect fourth-moment reciprocity result of Balkanova and Frolenkov,
arXiv:2408.05306, concerns a different averaged L-function expression. No
identity or uniformity theorem transferring it to (11) was established here;
it is not used as an input to any claimed proof.

## 8. Reproduction

Unpack the previous spectral bundle in a directory named
memory_magic_spectral_research next to this directory. Build its C++ helper
as described in its README. Set MMX_PREVIOUS_DIR if a different directory is
used, then run

```sh
OPENBLAS_NUM_THREADS=1 python verify_identities.py
OPENBLAS_NUM_THREADS=1 python root_energy.py
```

The completed proofs above are not a proof of (11), of SF, or of an
unconditional exchange rate above 5/2.
