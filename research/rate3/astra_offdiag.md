> Copied unchanged from `Astra/mmx_offdiag_continuation/PROOF_UPDATE.md` (2026-10-06). Scripts it names are now in `numerics/`, their outputs in `numerics/data/astra_*`; see `numerics/ASTRA_README.md`. Our evaluation: `PROGRESS.md` rounds 14–15.

# Off-diagonal continuation: midpoint decomposition and short quotients

Date: 2026-10-05. Continuation of `mmx_sf_proof/PROOF_STATUS.md`.

**Status: the uniform upper bound for the entire off-diagonal sum is not
proved.** This note proves an upper bound for a specified subset of the actual
word pairs, with quotient lengths growing linearly with t. It also bounds
exact source/target stabilizer collisions. No exchange-rate improvement follows
without the remaining long-pair estimate. No priority claim is made. The remote
repository and manuscript were not modified.

All implicit constants in proved inequalities are absolute. Logarithmic
factors are displayed or absorbed in a fixed polynomial in t and log(2+J).

## 1. Setting and inherited inputs

Use probability area on S^2. Write ell(g) for minimal T-count and C for the
24-element rotational Clifford group. Put

\[
G_t=\bigcup_{0\le s\le t,\ s\equiv t\pmod2}\{g:\ell(g)=s\},
\quad N=2^t,\quad q_t=2^{t+1}-1,\quad |G_t|=24q_t.
\]

The inherited structural inputs are the following.

* The action on the three-regular tree is vertex transitive, has stabilizer C
  at a base vertex v, and ell(g)=d(v,g v). Subdividing the edges removes edge
  inversions. The subdivided vertex stabilizers have orders 24 and 16.
* On every nonconstant harmonic degree the parity-ball sum is 24 Q_t(A), with
  Q_t(2 sqrt(2) cos(theta))=2^{t/2} U_t(cos(theta)), and the nonconstant
  Clifford-invariant spectrum of A is in [-2 sqrt(2),2 sqrt(2)]. The group
  sum is zero on the orthogonal complement of the invariant subspace.
* The usual addition and Legendre product formulas, with L_j(1)=1.

The preceding proof file establishes these normalizations and the positive
pair identity below. No hypothesized improved cap or square-function estimate
is used in this note.

Set r=exp(-1/J), J>=2, and define the even Legendre kernel

\[
P_r^+(u,w)=\sum_{\substack{j\ge0\\j\ \mathrm{even}}}
                    (2j+1)r^jL_j(u)L_j(w).
\]

Write u_g=x dot g y, and

\[
D=24^{-2}\sum_{g\in G_t}P_r^+(u_g,u_g),\qquad
O=24^{-2}\sum_{g\ne h\in G_t}P_r^+(u_g,u_h).
\]

The exact identity from the preceding note is S_t(J;x,y)=D+O-q_t^2>=0.
The target is, for some fixed delta>0,

\[
\sup_{x,y}(O-q_t^2)
\ll\operatorname{poly}(t,\log(2+J))[J^2+NJ^{3/2-\delta}]. \tag{TARGET}
\]

The critical curve is J=N^{2/5}. The main term q_t^2 must not be discarded.

## 2. Exact midpoint lemma

**Lemma 1.** If ell(k)=2s<=2t, choose a such that a v is the midpoint of
[v,k^{-1}v]. Then ell(a)=ell(k a)=s and

\[
\{g\in G_t:k g\in G_t\}=aG_{t-s}.                        \tag{1}
\]

For odd ell(k), the intersection is empty.

**Proof.** If v,v' have distance 2s and midpoint m, then every vertex u satisfies

\[
\max(d(v,u),d(v',u))=s+d(m,u).
\]

Project u onto [v,v'] to verify this, also when its projection is an endpoint.
The intersection of the radius-t balls is therefore exactly the radius-(t-s)
ball at m. The two required parities agree only for even distance between
centers; relative to m the parity is t-s. Pull back by a. This accounts for
all 24 representatives of each right C-coset. QED.

Thus each k of length 2s occurs as h g^{-1} in exactly
24(2^{t-s+1}-1) ordered pairs in G_t^2. No independence assumption is involved.

## 3. A two-axis kernel estimate

For a,b in S^2 define

\[
F_{a,b}(z)=P_r^+(a\cdot z,b\cdot z),\qquad
 d_*(a,b)=\tfrac12\min(|a-b|,|a+b|).
\]

Let F_l be the degree-l harmonic component, and put

\[
\mathcal A(F)=\sum_{l\ge0}\sqrt{2l+1}\,\|F_l\|_2.
\]

**Lemma 2.** Uniformly in a,b and J>=2,

\[
\|F_{a,b}\|_2^2\ll\frac{J\log(2J)}{d_*(a,b)+J^{-1}},       \tag{2}
\]

and

\[
\mathcal A(F_{a,b})\ll
 \frac{J^{3/2}\sqrt{\log(2J)}}{\sqrt{d_*(a,b)+J^{-1}}}.     \tag{3}
\]

Its exact integral is

\[
\int F_{a,b}\,d\sigma=R_r^+(a\cdot b)
 :=\tfrac12[(1-2r a\cdot b+r^2)^{-1/2}
            +(1+2r a\cdot b+r^2)^{-1/2}].                 \tag{4}
\]

### Proof of the L2 bound

First omit the + and put h=1-r, comparable to J^{-1}. The positive product
formula is

\[
P_r(u,w)=\frac1{2\pi}\int_0^{2\pi}
\frac{1-r^2}{[1-2r(uw+\sqrt{1-u^2}\sqrt{1-w^2}\cos\phi)+r^2]^{3/2}}d\phi.
\]

For u=cos(theta), w=cos(psi), put
A=sin((theta+psi)/2) and B=sin((theta-psi)/2). The elementary integral bound

\[
\int_0^{2\pi}(a^2+b^2\sin^2(\phi/2))^{-3/2}d\phi
 \ll[a^2\sqrt{a^2+b^2}]^{-1}
\]

gives

\[
P_r(u,w)\ll\frac{h}{(h^2+B^2)\sqrt{h^2+A^2}}.             \tag{5}
\]

Choose coordinates a=c e_1+d e_2, b=c e_1-d e_2, where
c=cos(beta/2), d=sin(beta/2), and beta is their angle. For z=(p,q,*),
u=c p+d q and w=c p-d q. Set W^2=1-c^2p^2. Then

\[
AB=-dq,\quad A^2+B^2=W^2+d^2q^2,\quad A^2\ge B^2,
\]

so W^2/2<=A^2<=2W^2. Also A>=d by the spherical triangle inequality.
For d>=h, equation (5) implies

\[
P_r(a\cdot z,b\cdot z)\ll\frac{hW}{h^2W^2+d^2q^2}.        \tag{6}
\]

Use d sigma=dp d phi/(4 pi) and q=sqrt(1-p^2) cos(phi). The angular integral
of the square of (6) is at most

\[
\frac{C}{hW\sqrt{h^2W^2+d^2(1-p^2)}}
 \le\frac{C}{hdW\sqrt{1-p^2}}.
\]

Substitution p=cos(theta) bounds its remaining integral by

\[
\frac{C}{hd}\int_0^\pi[d^2+c^2\sin^2\theta]^{-1/2}d\theta
 \ll\frac{\log(2/d)}{hd}\le\frac{\log(2/h)}{hd}.           \tag{7}
\]

For d<h, positive definiteness gives
P_r(u,w)^2<=P_r(u,u)P_r(w,w). The diagonal bound

\[
P_r(u,u)\ll[h\sqrt{h^2+1-u^2}]^{-1}
\]

and Cauchy--Schwarz over z give an L2 square at most C h^{-2} log(2/h).
Together with (7) this is C log(2/h)/(h(d+h)). Apply it to (a,b) and (-a,b),
then average, to obtain (2). This includes coincident and opposite axes.

### Proof of the harmonic norm bound

A globally smooth alternative representation is

\[
P_r(a\cdot z,b\cdot z)=\frac1{2\pi}
 \int_0^{2\pi}p_r(a\cdot R_z(\phi)b)d\phi,                \tag{8}
\]

where R_z(phi) rotates around z and p_r is the spherical Poisson kernel.
The phase shift relative to the product formula does not affect the integral.
Rodrigues' formula gives uniform first and second derivative bounds for
z -> R_z(phi)b. The corresponding spherical derivatives of p_r are bounded
pointwise by C h^{-1}p_r and C h^{-2}p_r. Differentiating (8) gives

\[
|\Delta_zF_{a,b}(z)|\le C J^2F_{a,b}(z).                  \tag{9}
\]

There are no pole-coordinate singularities in this argument. Now apply
spectral Cauchy--Schwarz with weights 1+J^{-4}l^2(l+1)^2:

\[
\mathcal A(F)\le
\left[\sum_{l\ge0}\frac{2l+1}{1+J^{-4}l^2(l+1)^2}\right]^{1/2}
\left[\|F\|_2^2+J^{-4}\|\Delta F\|_2^2\right]^{1/2}
\ll J\|F\|_2.
\]

Combine with (2). Formula (4) follows by integrating the addition formula.
QED.

## 4. Applying Ramanujan with the exact midpoint

For smooth f and any y, the baseline spectrum implies

\[
\left|\sum_{w\in G_m}f(wy)-24q_m\int f\,d\sigma\right|
 \le24(m+1)2^{m/2}\mathcal A(f).                          \tag{10}
\]

Indeed, evaluation on degree l has norm sqrt(2l+1), while the operator norm
of Q_m is at most (m+1)2^{m/2}. Rotation of f does not change A(f).

The same spectrum and positive Poisson cap majorants give

\[
\#\{k\in\mathrm{shell}_{2s}:d_*(x,k^{-1}x)\le a\}
 \ll4^s a^2+(s+1)2^s,\qquad0<a\le1.                     \tag{11}
\]

Layer cake with exponent 1/2 therefore yields

\[
\sum_{k\in\mathrm{shell}_{2s}}
 (d_*(x,k^{-1}x)+J^{-1})^{-1/2}
 \ll4^s+(s+1)2^s\sqrt J.                                \tag{12}
\]

The main term must also be estimated rather than replaced by its typical
size. The zonal function R_r^+(x dot z) has mean one and harmonic norm O(J):
its degree-l norm is r^l/sqrt(2l+1) for even l. The shell-polynomial bound gives

\[
\sum_{k\in\mathrm{shell}_{2s}}R_r^+(x\cdot k^{-1}x)
 \ll4^s+(s+1)2^sJ.                                      \tag{13}
\]

These inequalities are uniform in x. There is no restriction to generic,
nonarithmetic, or bounded-height axes.

## 5. Proved upper bound for short quotients

For integers 0<=S<=t define the nonnegative, uncentered partial sum

\[
U_{t,S}(J;x,y)=\frac1{24^2}
 \sum_{\substack{g,h\in G_t\\\ell(hg^{-1})\le2S}}
 P_r^+(x\cdot gy,x\cdot hy).
\]

It includes the literal diagonal and the cost-zero Clifford quotients.

**Theorem 3.** Uniformly in x,y,t,J,S,

\[
\begin{aligned}
U_{t,S}\ll{}&N2^S+(S+1)^2NJ\\
 &+(t+1)\sqrt N\,J^{3/2}\sqrt{\log(2J)}
       [2^{3S/2}+(S+1)2^{S/2}\sqrt J].                   \tag{14}
\end{aligned}
\]

**Proof.** For fixed k=h g^{-1} of length 2s, Lemma 1 rewrites its contribution
as

\[
\sum_{w\in G_{t-s}}F_{x,k^{-1}x}(a_k w y).
\]

Apply (10) and Lemma 2 to the rotated test function. Sum the main terms with
(13) and the errors with (12). The bound for this shell, apart from absolute
normalization factors, is

\[
N2^s+(s+1)NJ
 +(t+1)\sqrt N J^{3/2}\sqrt{\log(2J)}
       [2^{3s/2}+(s+1)2^{s/2}\sqrt J].
\]

Sum s=0,...,S. Exponential terms are geometric and the other main terms sum
to O((S+1)^2 NJ), proving (14). QED.

### Consequence on the critical curve

Let J=N^{2/5} and fix 0<delta<=1/2. If

\[
2^S\le J^{5/6-2\delta/3},                                \tag{15}
\]

then each term in (14) is bounded by a fixed polynomial in t and log J times
N J^{3/2-delta}. Using N=J^{5/2}, the two error exponents are at most

\[
4-\delta,\qquad11/3-\delta/3\le4-\delta,
\]

and NJ=J^{7/2}<=J^{4-delta}. Therefore

\[
\boxed{U_{t,S}\ll\operatorname{poly}(t,\log J)
                     N J^{3/2-\delta}.}                 \tag{16}
\]

One can take S=floor((1/3-4 delta/15)t). In particular delta=1/4 allows
S=floor(4t/15): every pair with ell(hg^{-1})<=2 floor(4t/15), approximately
8t/15, is included in a total bounded by the desired J^{15/4} error scale.
This is even before any main-term subtraction.

**This does not prove TARGET.** These pairs form only a subset of G_t^2.
Their unweighted cardinality is of order N2^S rather than N^2.

## 6. Exact source and target collisions, including long quotients

**Lemma 4.** Uniformly in z in S^2 and R>=0,

\[
\#\{a\in\Gamma:az=\pm z,\ \ell(a)\le R\}\ll R+1.         \tag{17}
\]

**Proof.** The oriented stabilizer is abelian, since it embeds in SO(2).
For a proper tree action with uniformly bounded finite vertex stabilizers,
an abelian subgroup is either finite of bounded order or preserves a
hyperbolic axis and acts on it by translations. Here is a direct justification.
If every element is elliptic, every finitely generated subgroup fixes a vertex
of the subdivided tree: commuting elliptics have intersecting fixed subtrees,
and the finite Helly property applies. The uniform vertex-stabilizer bound
then bounds the whole subgroup. Otherwise, fix a hyperbolic element. Every
commuting element preserves its axis and cannot reflect it. The translation
kernel fixes a vertex and is uniformly finite. Translation lengths lie in the
integer edge lengths, so displacement <=R allows O(R+1) translations.
The unoriented stabilizer has index at most two. If its other coset contains
an element a_0 of displacement <=R, multiplying its elements by a_0^{-1}
injects them into the oriented subgroup with displacement <=2R. QED.

The part of O indexed by gy=+/-hy or g^{-1}x=+/-h^{-1}x is at most C(t+1)D.
For each g, the relevant h differ by a stabilizer element of cost <=2t, and
their even-kernel entry equals that row's diagonal entry. Thus the previous
proved diagonal bound gives

\[
O_{\mathrm{coll}}\ll(t+1)[NJ+(t+1)\sqrt N J^2].            \tag{18}
\]

On J=N^{2/5}, this is bounded by a fixed polynomial in t times NJ and hence
lies within the target error. This does not classify all equal-latitude pairs:
gy and hy may be different states with the same x-projection. Such pairs
have not been discarded.

## 7. Remaining upper bound and the original main term

Fix delta, J=N^{2/5}, and S as in (15). Let R_{t,S}(x,y) be the normalized
positive-kernel sum over pairs satisfying all of

\[
\ell(hg^{-1})>2S,\qquad gy\ne\pm hy,\qquad
 g^{-1}x\ne\pm h^{-1}x.
\]

Theorem 3, (18), and positivity imply

\[
O-q_t^2=(R_{t,S}-q_t^2)+V,\quad
0\le V\ll\operatorname{poly}(t,\log J)N J^{3/2-\delta}.
\]

Thus, on this curve, TARGET is equivalent up to already controlled terms to

\[
\boxed{\sup_{x,y}[R_{t,S}(x,y)-q_t^2]
 \ll\operatorname{poly}(t,\log J)N J^{3/2-\delta}.}         \tag{19 -- UNPROVED}
\]

The subtraction remains q_t^2. It was not replaced by O(N^2). Nor can (14)
be extrapolated to S=t: it then contains a term of order N^2 J^{3/2}, apart
from logarithms, far above the required centered error. Summing absolute
values of long-quotient errors loses the needed cancellation. This identifies
the unclosed step of this argument; it is not an impossibility theorem about
other uses of the midpoint identity.

## 8. Verification and scope

`check_midpoints.py` uses exact Q(sqrt(2)) arithmetic for projective rotation
matrices. It checks 4560 matrices through cost 6, complete ordered-pair
quotient histograms for t=1,2, and 72 intersection-set identities for t=1,2,3.
All equalities and deduplication in this script are exact.

`check_kernel.py` compares an elliptic-integral kernel formula with its
Legendre series on 24 pairs, and checks (4) by spherical quadrature for 15
choices of J and axis angle. Maximum scaled series discrepancy: 6.67e-16;
maximum relative integral discrepancy: 3.65e-13. These are floating-point
consistency checks, not interval certificates or asymptotic tests.

External literature was checked for a stronger input. The
Nordentoft--Petridis--Risager small-scale result concerns shrinking cusp
observables averaged over modular Hecke forms. No theorem transferring it to
the uniform-in-both-axes, single-norm long-pair remainder (19) was established.
It is not an input to any proof above. Primary source inspected:
https://arxiv.org/html/2011.05810v3 .

No full proof of (19), TARGET, SF, or an unconditional exchange rate above 5/2
is claimed.

## Addendum: exact assembly of all quotient main terms

There is no unaccounted large constant error in the main terms of the
midpoint decomposition. Define their full sum

\[
M_t(x)=24^{-2}\sum_{s=0}^t24q_{t-s}
          \sum_{k\in\mathrm{shell}_{2s}}R_r^+(x\cdot k^{-1}x).
\]

Integrating the full pair identity over y shows exactly that

\[
M_t(x)-q_t^2=\int S_t(J;x,y)\,d\sigma(y)
 \ll N(t+1)^2J.                                         \tag{20}
\]

One can also verify the assembly directly from the polynomial identity

\[
Q_t(X)^2=\sum_{s=0}^t q_{t-s}P_{2s}(X),                  \tag{21}
\]

where P_s is the tree-shell polynomial. For a direct proof, the identity
U_t(z)^2=sum_{s=0}^t U_{2s}(z) gives
Q_t(X)^2=sum_{s=0}^t 2^{t-s}Q_{2s}(X). Substitute
Q_{2s}=sum_{a=0}^s P_{2a} and sum the geometric coefficients to obtain (21).
For each nonconstant harmonic, the right-hand side then equals Q_t(A_j)^2.
Its value at x is bounded by N(t+1)^2 times the invariant evaluation norm
squared; summing r^j/(2j+1) gives (20).

`check_fusion.py` verifies (21) in exact symbolic arithmetic for t=0,...,12.
Equation (20) reinforces the distinction: all these averaged main terms are
controlled; the unproved part is the pointwise sum of the long-quotient
errors relative to them, not an error in the size or normalization of q_t^2.
