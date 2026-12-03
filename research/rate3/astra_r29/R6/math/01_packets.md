[PROVED] \(K=\mathbb Q(\sqrt2),\ O=\mathbb Z[\sqrt2],\ \sigma_\pm(\sqrt2)=\pm\sqrt2,\ N=2^t,\ R_\pm=\sqrt{n_t^\pm},\ R=R_+\asymp R_-\asymp N^{1/4}\).
Let \(\mathcal G_t\) be the projective Clifford parity ball, \(D_t=\mathcal G_t k\) under conjugation, \(\pi(q)=qk\bar q\) for \(|q|=1\), \(C_t(e)=\sup_x|D_t\cap B(x,e)|\) for chordal caps. In the fixed-norm representation of Appendix E,
\[
 n_{2j}=2^j,\qquad n_{2j+1}=(2+\sqrt2)2^j,\qquad
 w\bar w=n_t,\qquad z=2w\in O^4,\qquad Q(z)=z\cdot z-4n_t .
\]
Indeed a numerator of depth \(l\le t,\ l\equiv t\bmod2\), is multiplied by \((\sqrt2)^{(t-l)/2}\). The positive first radius recovers its signed lift \(q=z^+/(2R)\). For \(x=\pi(g)\), put \(\Pi=g\langle1,k\rangle_\mathbb R\), \(\theta=\arg P_\Pi q\) in the frame \(g,gk\). Then
\[
 |\pi(q)-x|=|(\bar gq)k-k(\bar gq)|=2|P_{\Pi^\perp}q|.
\]

[PROVED] Let \(A=4a\in(3/2,2),\ e=N^{-a}\asymp R^{-A},\ D\ge2\) integral,
\[
 \lambda=R^{-A+\xi},\qquad 0<\xi<\xi_D=2A-3-\frac{A-1}{D+2}.
\]
For the doubled numerators \(Z_J\) with \(|\pi(q)-x|\le e\) and \(\theta\) in a phase interval \(|J|\ll\lambda\),
\[
 \exists P\in O[z]_{\le D}\setminus(Q):\quad P(Z_J)=0,\qquad
 \max_{\pm,\nu}|[z^\nu]P^\pm|\ll_D R^{D(h_D-1)},\qquad
 h_D=\binom{D+3}{3}+\binom{D+2}{3}.
\]
In an orthogonal frame at the midpoint write \(q=(1+h,v,y_1,y_2)\). Then
\[
 |h|\ll\lambda^2+e^2\ll\lambda^2,\quad |v|\ll\lambda,\quad |y_i|\ll e,\quad
 v^2=-2h-h^2-y_1^2-y_2^2.
\]
Modulo the unit-sphere relation take the monomials \(\mathcal M_D=\{X^\nu:|\nu|\le D,\ \nu_2<2\}\). In the translated frame use the same indices. Substitution followed by division by the monic square relation preserves degree. The reverse substitution and division invert it by uniqueness of remainders. Both matrices have bounded entries in terms of \(D\), uniformly in the orthogonal frame. The two layers of the index set are three-dimensional simplices of radii \(D,D-1\). Thus the exponent sums, in order, are \((L_D,I_D,L_D,L_D)\), where
\[
 I_D=\binom{D+2}{3},\qquad
 L_D=\sum_{m=D-1}^D\sum_{j=1}^{m}\binom{m-j+3}{3}
 =\binom{D+3}{4}+\binom{D+2}{4}=\tfrac{D+1}{2} I_D,\qquad S_D=3L_D+I_D.
\]
For any \(h_D\) rows, \(\Delta=\det(z^\nu)\in O\). Extract \((2R_\pm)^{|\nu|}\) in each column, change basis at \(+\), and expand both determinants. Then
\[
 |N_{K/\mathbb Q}\Delta|\ll_D R^{2S_D}\lambda^{2L_D+I_D}e^{2L_D},
 \qquad
 \frac{\log_R(R^{2S_D}\lambda^{2L_D+I_D}R^{-2AL_D})}{I_D}
 =3D+5-(2D+3)A+(D+2)\xi=(D+2)(\xi-\xi_D)<0.
\]
A nonzero norm has absolute value at least one. The evaluation rank \(d\) is therefore \(<h_D\) for large \(R\), including \(|Z_J|<h_D\). Border a nonzero \(d\)-minor with a free column and take its signed \(d\)-minors. The resulting nonzero relation on a row basis holds on every row and has both-place height \(O_D(R^{Dd})\). Its normal form is nonzero modulo \(Q\). For \(Z_J=\varnothing\) use \(P=1\).

[PROVED] Put \(s=8-5A+3\xi\). If \(\operatorname{aff}_K Z_J=K^4\), there are \(z_0\in Z_J,\ M\in\operatorname{Mat}_4(O)\cap\mathrm{GL}_4(K)\) such that \(X=M(z-z_0)\) satisfies
\[
 |X_i^\pm|\le T_i=R^{t_i/2},\qquad t_1\ge t_2\ge t_3\ge t_4\ge0,\qquad
 \sum_i t_i\le s+O(1/\log R).
\]
Let \(U\) be the first orthogonal frame change and \(W=(R\lambda^2,R\lambda,Re,Re)\). The lattice
\(\mathcal L=\{(\operatorname{diag}(W)Un^+,Rn^-):n\in O^4\}\) has
\[
 \det\mathcal L=(2\sqrt2)^4 R^4\prod_i W_i
 =(2\sqrt2)^4 R^8\lambda^3e^2\asymp R^s.
\]
Choose shortest vectors successively outside the preceding real span, of lengths \(b_1\le\cdots\le b_8\). In orthogonal flag coordinates a vector with last nonzero coordinate \(j\) has length at least \(b_j\). After division of coordinate \(i\) by \(b_i\) its length is at least one. The open half-unit ball injects modulo this lattice, giving \(\prod b_i\ll\det\mathcal L\). A \(K\)-span of dimension \(j-1\) lies in a real two-place space of dimension \(2j-2\). Hence the successive choices outside the preceding \(K\)-span have lengths \(m_j\le b_{2j-1}\) and \(\prod m_j^2\le\prod b_i\). The difference widths give \(|(n_j\cdot(z-z_0))^\pm|\le C m_j\) by Cauchy–Schwarz. Full affine rank makes some pairing nonzero for each \(j\), so its integer norm gives \(C m_j\ge1\). Take these rows in decreasing order of length and \(T_i=\max(2,Cm_j)\).

For \(d=\det M\), every matrix entry is \(R^{O(1)}\) at both places by \(W_i^{-1},m_j\le R^{O(1)}\). Also \(|1/d^\pm|\le|d^\mp|\). The polynomials
\[
 F=d^2 Q(z_0+M^{-1}X),\qquad G=d^{\deg P}P(z_0+M^{-1}X)
\]
are integral of both-place height \(R^{O_D(1)}\), \(G\notin(F)\). The form \(F^h\) has rank five and the affine quadratic part is positive definite at both places. Any real affine two-plane pulls back to one. Three of its distinct original sphere points span it since a line has at most two. Input E5 gives plane occupancy \(R^{o(1)}\), also for subsets of the fixed shell by its fixed-norm proof.

[PROVED] For fixed \(s>0\) as above there are \(O_D(1)\) real affine hyperplanes \(\mathcal H_J\) with
\[
 |Z_J\setminus\bigcup\mathcal H_J|\le R^{bs+o(1)},\qquad b=65/226 .
\]
At affine rank at most three one hyperplane suffices (rank by minors). Otherwise use \(F,G,X,T_i\) above. In the checked S4ga divisor and curve estimates \(\mathbf C_1\)–\(\mathbf C_3,\mathbf D_1\)–\(\mathbf D_5\), linear factors give hyperplanes. Proper cuts of a remaining surface give bounded total curve degree. A nonstable curve meets a distinct conjugate in boundedly many points. For a stable curve meeting the affine chart, the infinity hyperplane cuts a divisor of degree equal to the curve degree. It has no real point by definiteness, so conjugate pairs with multiplicities give even degree. Conics are planar. The curve estimate on nonplanar degree \(d'\ge4\) gives \(R^{o(1)}(1+T_1)^{2/d'}\), hence a proper cut costs \(R^{t_1/4+o(1)}\) including plane occupancy. The affine-linear slices in \(\mathbf D_4\) outside boundedly many exceptional hyperplanes cost \(R^{t_4+o(1)}\).

Divide \(G\) by \(F\) in \(X_1\). The nonzero remainder has \(X_1\)-degree at most one. A nonzero coefficient as a polynomial in \(X_1,X_2,X_3\) excludes at most \(D\) values of \(X_4\) where the remainder vanishes identically. A slice with two distinct sphere points has, after completing squares, a positive ternary level and a rank-four homogenization. The remainder therefore cuts this irreducible quadric properly or gives an empty slice. Its curves have total degree at most \(2D\). By H3 there are \(O(1+T_4^2)\) slice values. This gives \(E_{\rm sl}=t_4+t_1/4\) after removal of the exceptional hyperplanes.

On a smooth part of projection degree at least four use \(\mathbf L_1\)–\(\mathbf L_3\). Put \(v=t_4+\epsilon,\ w=t_2+\epsilon\). Multiply four independent coordinate monomials of degree at most three by the projection monomials \(l^im^j,\ vi+wj\le B\), with \(|l^\pm|\ll T_4,\ |m^\pm|\ll_D T_2\). Summing over the triangle with four copies gives
\[
 H=\frac{2B^2}{vw}+O_\epsilon(B),\quad
 \sum i=\frac{2B^3}{3v^2w}+O_\epsilon(B^2),\quad
 \sum j=\frac{2B^3}{3vw^2}+O_\epsilon(B^2).
\]
The two-place determinant exponent is at most \(4B^3/(3vw)+O_\epsilon(B^2)+o_{B,\epsilon}(1)\). In one smooth class the first \(H\) two-variable monomials in order of degree give divisibility by \(p^{E_2(H)}\), where \(E_2(H)=8B^3/(3(vw)^{3/2})+O_\epsilon(B^2)\). Taking norms doubles this valuation. For \(p\asymp R^{z_\epsilon/2}\), \(z_\epsilon=\sqrt{vw}/2+\epsilon\), the cubic coefficient in \(z_\epsilon E_2(H)\) strictly exceeds the archimedean one. Fix \(B\) sufficiently large and then let \(R\to\infty\). There are \(O(p^4)\) classes per prime on the bounded list of \(\mathbf L_1\), each cut into bounded-degree curves. Translating and dividing by \(p\) costs \([t_1-z_\epsilon]_+/4+O(\epsilon)+o(1)\) per class in exponent. As \(\epsilon\downarrow0\), \(z_\epsilon\to z=\sqrt{t_2t_4}/2\) uniformly on bounded widths, including \(t_4=0\). Thus
\[
 E_{\rm w}=2z+[t_1-z]_+/4=t_1/4+(7/8)\sqrt{t_2t_4}.
\]
Equivalently, in the algebraic width hypotheses take \(\xi_0=1/40,\ R_0=R^{40s/3},\ t'_i=3t_i/(40s)\). Then \(\sum t'_i\le3\xi_0+O(1/\log R_0)\), \(T_i=R_0^{t'_i/2}\), heights \(R^{O_D(1)}=R_0^{O_{D,s}(1)}\), and plane counts \(R^{o(1)}=R_0^{o(1)}\). Take the union of both exceptional families.

For \(t_2>0,\ v=t_4/t_2\), define
\[
 B(v)=\frac{1/4+\min(v,7\sqrt v/8)}{2(1+v)} .
\]
It increases on \([0,49/64]\). On the second branch \(49/64\le v\le1\) its derivative from within the branch has the sign of \(7(1-v)-4\sqrt v\le-119/64\). Hence \(B(v)\le B(49/64)=65/226>1/4\), and
\[
 \min(E_{\rm sl},E_{\rm w})\le (t_1-t_2)/4+2b(t_2+t_4)
 \le b\sum_i t_i .
\]
For \(t_2=0\) the minimum is \(t_1/4\). The other costs have exponents \(t_4,t_1/4\le\sum_i t_i/4\). On \(\sum t_i\le s\), equality in the minimum is attained at \(s(64,64,49,49)/226\), where both exponents equal \(65s/226\). The separate slice maximum is \(5s/16\), since \(4t_4+t_1\le\sum t_i+t_4\), with equality at equal widths. All upper bounds are uniform in \(x,J\) at fixed parameters.
