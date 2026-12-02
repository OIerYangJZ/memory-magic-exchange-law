[PROVED] Put \(K=\mathbb Q(\sqrt2)\), \(\mathfrak o=\mathbb Z[\sqrt2]\), \(N=2^t\),
\[
 a=\frac25,\qquad \eta=\frac3{250},\qquad s=a-\eta=\frac{97}{250},\qquad e=N^{-a},\qquad B=N^{-s}.
\]
Use twice the fixed-norm numerators of D0.3, so \(w\in\mathfrak o^4\), \(w\cdot w=n=4n_t\), \(R=\sqrt n\asymp N^{1/4}\), \(R'=\sqrt{n^\bullet}\asymp N^{1/4}\). A packet consists of the numerators over one cap \(B(x,e)\) with Hopf phase in an interval of length \(O(B)\). For sufficiently large \(t\), every packet lies on
\[
 S(w)=w\cdot w-n=0,\qquad G(w)=0,\qquad G\in K[w_1,w_2,w_3,w_4],\quad \deg G\le2,\quad G\notin K S .
 \tag{1}
\]

*Proof.* Write \(q=w/R\), \(x=gk\bar g\), \(\Pi=g\operatorname{span}(1,k)\). Then \(|P_{\Pi^\perp}q|=|\pi(q)-x|/2\le e/2\). In an orthonormal frame of the core radius at the phase midpoint, the core tangent and the two transverse directions, write \(q=(1-U,X,Y,Z)\). Thus
\[
 |X|\ll B,\quad |Y|+|Z|\ll e,\quad 0\le U\ll B^2+e^2\ll B^2,\qquad
 X^2=2U-U^2-Y^2-Z^2.
\]
Modulo the unit sphere equation a basis through degree two is
\[
 X^iY^j Z^k U^l,\qquad i\le1,\quad i+j+k+l\le2,\quad i,j,k,l\ge0 .
\]
There are \(14\) columns, of total degree \(22\), with total indices \((4,6,6,6)\). In the integral coordinates take the monomials through degree two omitting \(w_1^2\). For any \(14\) rows let \(D\in\mathfrak o\) be their determinant in these columns. Passing first to unit coordinates costs \(R^{22}\). The change between the two unit-sphere bases and its inverse have bounded entries, by orthogonal substitution, translation by a unit vector and monic elimination of the omitted square. Hence
\[
 |D|\ll R^{22} B^{16}e^{12},\quad |D^\bullet|\ll (R')^{22},\qquad
 |D D^\bullet|\ll N^{11-16s-12a}=N^{-1/125}.
\]
Thus \(D=0\) for large \(N\). The integral evaluation matrix has rank \(<14\) over \(K\). Its kernel in the indicated columns gives (1). \(\square\)

[PROVED] Let \(\Lambda\) be a Minkowski lattice in two real spaces of dimension \(d\), arising from an \(\mathfrak o\)-module of rank \(d\). Let \(T\) apply a real linear isomorphism separately in each space. There are \(K\)-independent module vectors \(u_1,\ldots,u_d\) with nondecreasing \(\lambda_j=|T(u_j,u_j^\bullet)|\) and
\[
 \prod_{j=1}^d\lambda_j^2\ll_d\operatorname{covol}(T\Lambda).
 \tag{2}
\]

*Proof.* For the Euclidean lattice \(T\Lambda\) choose successive shortest vectors outside the preceding real spans, of lengths \(\mu_1\le\cdots\le\mu_{2d}\). In orthonormal coordinates adapted to their flag, divide coordinate \(i\) by \(\mu_i\). A lattice vector with last nonzero coordinate \(i\) had length at least \(\mu_i\), so the new lattice has minimum at least one. The ball of radius \(1/2\) injects up to its boundary in its quotient torus. Thus \(\prod\mu_i\ll_d\operatorname{covol}(T\Lambda)\). At least \(j\) vectors among the first \(2j-1\) are \(K\)-independent, since the Minkowski image of a \(K\)-space of dimension \(j-1\) spans at most \(2j-2\) real dimensions. Successive shortest choices outside the preceding \(K\)-spans therefore have \(\lambda_j\le\mu_{2j-1}\). \(\square\)

[PROVED] Every packet \(J\) is the union of a set of at most \(N^{(189/200)\eta+o(1)}\) points and at most two subsets, each in a \(K\)-affine hyperplane. All implied bounds are uniform in the packet and the centre.

*Proof.* Affine dimension \(\le3\) gives one hyperplane. Otherwise fix \(w_0\in J\). In the first frame used in (1) the differences \(w-w_0\) have widths \(O(RB^2),O(RB),O(Re),O(Re)\), and in the second embedding widths \(O(R')\). On the Minkowski lattice of integral linear forms \(u\in\mathfrak o^4\) use (2) with these side scales as the diagonal entries of \(T\) in the two orthonormal frames. Its covolume is \(\asymp R^4(R')^4 B^3e^2\asymp N^{3\eta}\). With
\[
 z_j=u_j\cdot(w-w_0)\in\mathfrak o,\qquad |z_j|+|z_j^\bullet|\ll\lambda_j,
 \qquad \prod_{j=1}^4\lambda_j^2\ll N^{3\eta},
 \tag{3}
\]
one has \(\lambda_1\gg1\), since some difference pairs nontrivially with \(u_1\) and the absolute norm of the pairing is at least one. For \(H\ge1\), \(\#\{z\in\mathfrak o:|z|,|z^\bullet|\le CH\}\ll_C H^2\), by first-embedding spacing \(\ge(2CH)^{-1}\). There are \(O(\max(1,\lambda_1)^2)\) slices \(z_1=c\).

In these invertible affine coordinates write the defining equations as \(S,G\) again. In each slice the quadratic part of \(S_c\) is the same positive definite ternary form. Its real zero set is empty, a point, or a nonsingular ellipsoid. On a nonsingular ellipsoid a polynomial of degree at most two vanishes identically only if it is proportional to the defining quadratic. Indeed on the affine unit-sphere model evaluation at \(\pm e_i\) kills the linear part and equates the diagonal coefficients, and evaluation at \((e_i+e_j)/\sqrt2\) kills each off-diagonal coefficient. If \(G_c=\alpha S_c\) as polynomials, \(\alpha\in K\) is fixed by any diagonal quadratic coefficient of \(S_c\), independently of \(c\). The nonzero polynomial \(G-\alpha S\) of degree \(\le2\) is divisible by \(z_1-c\) for each such \(c\), giving at most two exceptional hyperplanes.

For every other nonsingular slice apply (C) of `curves.md` with \(H\asymp\max(2,\lambda_4)\) and exponent \(1/2+1/50\). Each planar piece pulls back to an affine real plane in the original \(w\)-space. The supplied fixed-norm circle bound E5 gives \(2^{O(t/\log(t+2))}=N^{o(1)}\) shell points in any affine plane spanned by points of \(\mathcal O\) of norm \(n_t\), with both shell radii \(\asymp N^{1/4}\). Here three distinct points on the sphere span the plane, and \(w\mapsto w/2\) recovers precisely those order and norm conditions. Empty and point sections cost at most one each.

Write \(h_j=\max(1,\lambda_j)^2\), \(P=\prod h_j\ll N^{3\eta}\), \(v=13/50<1/3\). Since \(P\ge h_1^3 h_4\) and \(h_1\le h_4\),
\[
 h_1 h_4^v\le P^{(1+v)/4}.
\]
The total outside the exceptional hyperplanes is at most \(N^{o(1)}h_1h_4^v\le N^{(189/200)\eta+o(1)}\). \(\square\)
