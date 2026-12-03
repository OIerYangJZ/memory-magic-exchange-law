[PROVED] Put \(K=\mathbb Q(\sqrt2)\), \(O=\mathbb Z[\sqrt2]\), \(v^\pm=\sigma_{1,2}v\),
\(h(v)=|v^+|\,|v^-|\). Let \(R=\sqrt{n_t^+}\asymp\sqrt{n_t^-}\), \(\mathcal S_t=\{w\in\mathcal O:w\cdot w=n_t\}\), with the order and norms of Appendix E. Fix
\[
 3/2<A<2,\qquad 0<\xi<2A-3,\qquad
 e=R^{-A},\qquad\lambda=eR^\xi,\qquad h=8-5A,\qquad s=h+3\xi\ge0 .
\]
For an orthonormally based real plane \(\Pi\subset\mathbb R^4\), an interval \(|J|\asymp\lambda\) on its phase circle, and a real affine hyperplane \(H\), put
\[
 E_{J,H}=\{w\in\mathcal S_t: |P_{\Pi^\perp}w^+|\le CRe,\quad
       \arg P_\Pi w^+\in J,\quad w^+\in H\}.
\]
If \(H\cap S^3_R\) has radius \(r>R/2\), then, uniformly in \(\Pi,J,H\),
\[
 |E_{J,H}|\le R^{[6-4A+3\xi]_+/4+o(1)}\le R^{s/4+o(1)}.             \tag{1}
\]

*Proof.* Write \(E=E_{J,H},\ q=w^+/R\). By E5 we may assume \(E\) spans \(H\). Its affine equation is defined over \(K\) by three independent differences. Put \(z=2w\in O^4\). Omit from \(z\) the coordinate indexed by the largest absolute entry of the real unit normal \(\nu\), obtaining \(Z\in O^3\). The omitted coordinate on \(2H\) is an affine \(K\)-function of \(Z\). Substitution into \(z\cdot z=4n_t\) gives a ternary quadric \(F(Z)=0\) with positive definite quadratic part at both places, nonsingular at the projective level since \(r>0\). In particular \(F\) has nonzero quadratic coefficient in each individual variable.

Fix \(w_0\in E\), \(q_0=w_0^+/R\), and let \(T\) be the unit core tangent at the midpoint of \(J\). Then
\[
 |q-q_0|\ll\lambda,\qquad |P_{T^\perp}(q-q_0)|\ll e+\lambda^2\ll e ,
\]
since \(2\xi<A\). Use orthonormal axes \((d_1,d_2,d_3)\) in the direction space of \(H\), with \(d_1\) radial in the section at \(q_0\), \(d_2\) parallel to the projection of \(T\) onto the section tangent plane when this projection is nonzero. In both cases take \(d_3\perp T\). Write \(q-q_0=x d_1+v d_2+y d_3\); the section sphere gives
\[
 x=-|q-q_0|^2/(2r/R),\qquad
 |x|\ll\lambda^2,\quad |v|\ll\lambda,\quad |y|\ll e,\qquad
 v^2=-2(r/R)x-x^2-y^2 .
\]
Write \(B\) for the matrix with columns the retained three coordinates of \(d_1,d_2,d_3\). Its singular values are \(1,1,|\nu_j|\) with \(|\nu_j|\ge1/2\), since coordinate deletion on \(\nu^\perp\) has Gram form \(I-(P_{\nu^\perp}e_j)(P_{\nu^\perp}e_j)^T\).

For a fixed integer \(D\), select all degree-\(\le D\) monomials in \(Z\) with second exponent at most one. They are independent modulo \(F\) by division in the second variable. Their respective sums of variable exponents are \(L,I,L\), where
\[
 I=\binom{D+1}{2},\quad L=\binom{D+2}{3}+\binom{D+1}{3}
       =\frac{2D+1}{3}I,\qquad S=2L+I .
\]
At the first embedding each corresponding monomial in \(Z^+/(2R)\) is a bounded combination of the analogous monomials in \((x,v,y)\), by the bounded affine substitution and the monic relation for \(v^2\). At the conjugate embedding \(|Z^-|\ll R\). Thus a full integral evaluation determinant \(\Delta\) has
\[
 |\mathrm N\Delta|\ll_{C,D} R^{2S}\lambda^{2L+I}e^L
   =R^{(4-3A+2\xi)L+(2-A+\xi)I}O_{C,D}(1).
\]
As \(4-3A+2\xi<A-2<0\), choose \(D=D(A,\xi)\) with negative exponent. All full minors vanish for large \(R\). The kernel in the selected monomials gives \(G\in O[Z]_{\le D}\setminus(F)\) vanishing on \(E\); signed minors of a maximal independent row system give coefficients \(R^{O_D(1)}\) at both places.

For \(a\in O^3\) form the six-dimensional real lattice
\[
 \Lambda=\{(D_1 B^T a^+,R a^-):a\in O^3\},\qquad
 D_1=\operatorname{diag}(R\lambda^2,R\lambda,Re),\qquad
 \operatorname{covol}\Lambda\asymp R^6\lambda^3e=R^{v_0},
 \quad v_0=6-4A+3\xi .
\]
For every difference \(Z-Z_0\) the moduli of both embeddings of \(a\cdot(Z-Z_0)\) are \(O_C(\|(D_1 B^Ta^+,Ra^-)\|)\). If \(a\ne0\) at least one difference has nonzero pairing, since \(E\) spans \(H\). Its integral norm gives a lower bound \(\gg_C1\) for that length. Let \(b_1\le\cdots\le b_6\) be the successive Euclidean minima. In orthonormal coordinates adapted to a shortest independent flag, division of coordinate \(j\) by \(b_j\) produces a lattice of minimum at least one: a vector last nonzero in coordinate \(j\) originally had length at least \(b_j\). Disjoint half-unit balls then give \(\prod_j b_j\ll R^{v_0}\). The first \(2j-1\) independent vectors span at least \(j\) dimensions over \(K\). Select three \(K\)-independent rows \(a_j\) of lengths \(m_j\le b_{2j-1}\). Thus \(m_j\gg_C1\) and
\[
 \prod_{j=1}^3m_j^2\le\prod_{i=1}^6 b_i\ll R^{v_0},
 \qquad |(a_j\cdot(Z-Z_0))^\pm|\ll R^{[v_0]_+/2}.
\]
Negative \(v_0\) excludes full affine rank for large \(R\).

In these three new integral coordinates \(F,G\) still cut the ternary quadric properly. The \(O_D(1)\) geometric curve components have bounded total degree (S4ga, \(\mathbf D_2\)). By the checked curve bounds (C), S4ga \(\mathbf C_1\)–\(\mathbf C_3\), the components not defined over \(K\) cost \(O_D(1)\) each. For the others the bounded real affine locus on the ellipsoid forces even degree. Planar components cost \(R^{o(1)}\) by pulling the plane back to \(H\) and applying E5. For degree \(d\ge4\) the two-place integral count is \(\ll_{D,\epsilon}(1+R^{[v_0]_+/2})^{2/d+\epsilon}\). Taking \(\epsilon\downarrow0\) gives (1), since \(v_0=s+A-2<s\). \(\square\)

[PROVED] In the same notation let \(\{J\}\) partition the phase circle into intervals of length \(\asymp\lambda\). For arbitrary families of real affine hyperplanes \(|\mathcal H_J|\le R^{o(1)}\), uniformly in \(\Pi\) and the families (at the specified multiplicity bound),
\[
 \sum_J\sum_{H\in\mathcal H_J}|E_{J,H}|^k
 \le R^{A-\xi+ks/4+o(1)},\qquad 1\le k\le4.                   \tag{2}
\]

*Proof.* Put \(P=s/4\). By Hölder and the \(R^{A-\xi+o(1)}\) pairs it suffices to prove (2) for \(k=4\). Equation (1) handles \(r>R/2\). Fix \(\delta_0>0\). Sets or pieces of size \(\le R^{P+\delta_0}\) cost at most \(R^{A-\xi+4P+4\delta_0+o(1)}\) in total. By E5 each larger piece spans \(H\), with equation \(n\cdot w=b\), \(n\in\mathcal O^*\) primitive, \(b\in O\). Write \(h(n)=R^y,\ r=R^{1-g}\). By (H2) and twice the Hodge dual of three independent doubled differences (in \(Kn\cap\mathcal O^*=On\)), \(0\le y\le6+o(1)\). The case \(r=0\) costs one point. For \(r\le R^{-1}\), (H3) on every coordinate of \(2(w-w_0)\) gives \(O(1)\) points. Hence \(0\le g\le2\).

Orient \(\nu\) by \(\nu\cdot q=c=\sqrt{1-R^{-2g}}\), \(q=w^+/R\). For \(r\le R/2\),
\[
 |q-\nu|\le\sqrt2R^{-g},\quad |P_{\Pi^\perp}\nu|\ll R^{-\gamma},
 \quad \gamma=\min(A,g),\quad \alpha=|P_\Pi\nu|\ge c-O(e)>1/2.
\]
Thus, for \(\theta=\arg P_\Pi q,\ \theta_n=\arg P_\Pi\nu\),
\[
 |\alpha\cos(\theta-\theta_n)-c|\ll e(R^{-g}+e),\qquad
 \operatorname{dist}(\theta,\theta_n)\ll R^{-g}.                         \tag{3}
\]
Here \(|P_\Pi q|=1+O(e^2)\), and both planar projections have length \(>1/2\). Split each \(E_{J,H}\) at extrema of the cosine on \(J\); this costs a constant factor in its fourth power. On a resulting piece write \(R^p\) for its size and \(\ell\) for its phase diameter. If \(g\le A\), set \(u=0\) for \(\ell\le e\) and \(u=\log_R(\ell/e)\) otherwise. If \(g>A\), put \(u=0\). Bin \(y,g,u,p\) with mesh \((\log R)^{-1/2}\), using \(p=O(1)\) by (H3) on four doubled coordinates. In the following exponent inequalities the errors are \(o(1)\), uniformly within each bin (equivalently, take subsequential limiting exponents). The retained exponents satisfy \(p\ge P+\delta_0-o(1)>0\).

If \(g\le A\), \(\ell>e\), the endpoint cosine difference on its monotone arc is \(\ge1-\cos\ell\gg\ell^2\). By (3), \(\ell^2\ll e R^{-g}\); the intermediate derivative bound and the Lipschitz bound for sine give \(|\sin(\theta-\theta_n)|\ll \ell+eR^{-g}/\ell\ll R^{-g-u}\) throughout that arc. For \(\ell\le e\) use (3) directly. Thus one normal direction, allowing all offsets, occupies at most \(R^{B+o(1)}\) packets in a bin, with
\[
 0\le u\le\xi,\qquad g\le A-2u,\qquad B=[A-g-u-\xi]_+,
 \qquad g+B\le A-2u,\quad 2g-A+B\le A-4u .                  \tag{4}
\]
Indeed all phases are within \(O(R^{-g-u})\) of \(\theta_n\bmod\pi\), and the packet lengths are \(\asymp\lambda\). For \(g\ge A\) use \(B=0\) by (3) with phase span \(O(e)\). Either convention applies at \(g=A\).

For \(g\le A\) write \(L=R^{1-A+u},\ S=R^{1-A}\). In the first embedding the piece is in the \(O(S)\)-neighborhood of a tangent segment of length \(O(L)\), since \(L^2/R\ll S\). At \(w_0^+\) in the piece the radial component of each difference \(d=w^+-w_0^+\) in the section is \(-|d|^2/(2r)\). Every two-fold wedge has norm \(O(LS)\), also after orthogonal projection to the section tangent plane. Expansion along the radial coordinate bounds each three-fold determinant by \(O(L^3S/r)\). A maximal independent triple of differences contains the others in its symmetric parallelepiped by Cramer's rule. Hence F2, and for \(g\ge A\) the whole-section volume \(O(r^3)\) in F2, give
\[
 \begin{array}{ll}
 g\le A:& y\le 6-4A+g+3u-3p,\\
 g\ge A:& y\le 6-3g-3p .
 \end{array}                                                           \tag{5}
\]
Indeed the fibration in F2 uses \(w-w_0\in n^\perp\cap\mathcal O\), \(|w^-|\ll R\), and the two-plane bound of E5 on each fibre, all valid on \(\mathcal S_t\). Its bound for volume \(V_0\) is \(R^{o(1)}(1+R(V_0/R^y)^{1/3})\).

Choose balanced normals in the bin by (H1). Enclose them in the symmetric product body with bounds
\[
 |P_\Pi n^+|\ll R^{y/2+o(1)},\quad
 |P_{\Pi^\perp}n^+|\ll R^{y/2-\gamma+o(1)},\quad
 |n^-|\ll R^{y/2+o(1)},
\]
taking the outer bin endpoints. Let \(V\) be the \(K\)-span of its points of \(\mathcal O^*\), \(d=\dim_K V\); ignore empty bins. For \(d=2,3\) put \(R^X=h(\bigwedge (V\cap O^4))\) for the height of a saturated basis wedge. The number of normal directions has exponent at most
\[
 P_1=0,\qquad P_2=2y-X,\qquad P_3=3y-\gamma-X,\qquad P_4=4y-2\gamma.     \tag{6}
\]
Indeed G2 gives one primitive direction in rank one. In rank \(d\ge2\), a basis of \(V\cap O^4\) and its \(\sqrt2\)-multiples give covolume \((2\sqrt2)^d\) times its wedge height. The index change to \(V\cap\mathcal O^*\) is bounded since \(2O^4\subset\mathcal O^*\subset O^4\). At least \(d-2\) orthogonal axes of \(V^+_{\mathbb R}\) lie in \(\Pi^\perp\); the two-place sectional volume is \(\ll R^{dy-(d-2)\gamma+o(1)}\). Choose \(d\) independent points of the body and their \(\sqrt2\)-multiples. The resulting sublattice has a fundamental parallelepiped inside a fixed dilation of the body. Packing translated parallelepipeds for each coset and summing over the index bounds the body count by the sectional volume divided by the saturated covolume, up to a constant.

Let \((L_0,S_0)=(L,S)\) for \(g\le A\) and \((r,r)\) for \(g\ge A\). At equality use either estimate with \(u=0\). In rank two G3(b) projects onto an affine line in \(V\) with lattice generator of height \(\asymp R^{y-X}\); the diameters there are \(O(L_0),O(R)\). Each fibre lies in an affine two-plane. Thus (H3) and E5 give the first inequality below:
\[
 d=2:\quad p\le 1+\log_R L_0+X-y,\qquad
 d=3:\quad 2p\le 2+\log_R(L_0S_0)+X-y .                              \tag{7}
\]
For the second, \(V=m^\perp\) with \(m\in O^4\) primitive of height \(R^X\) (Hodge dual of the saturated wedge). By the projected lattice identity of G3(a),
\[
 M=P_V(\mathcal O)\cap n^\perp,\qquad
 \operatorname{covol}M\asymp R^{y-X},\qquad
 M^*=\{l\in V\cap n^\perp:l\cdot M\subset O\},\qquad
 \operatorname{covol} M^*=8^2/\operatorname{covol}M .
\]
The last formula uses the trace dual \((2\sqrt2)^{-1}M^*\) as in F1 of Appendix F. The projected first-place piece lies in an affine two-plane in \(V^+_{\mathbb R}\), in a rectangle of sides \(O(L_0),O(S_0)\), by projection of its containing segment and neighborhood. In its direction plane take dual half-widths \(Y/L_0,Y/S_0\) along the rectangle axes and second-place radius \(1/R\), with \(Y=C_1(L_0S_0R^2/\operatorname{covol}M)^{1/2}\). For large absolute \(C_1\) the half-dilate has volume greater than \(\operatorname{covol}M^*\); overlap modulo its lattice gives nonzero \(l\in M^*\) in the body. Pairing \(l\) with each \(w-w_0\) gives an element of \(O\) with bounds \(O(Y),O(1)\), since \(P_V(w-w_0)\in M\). Its \(O(1+Y)\) values by (H3) cut the section into affine two-plane fibres since \(0\ne l\perp n\). E5 proves (7).

For \(g\le A\), substitution of (5),(7) in (6) gives
\[
 P_2\le g+h+4(u-p),\qquad P_3\le g+2h+7u-8p,\qquad
 P_4\le 2g-A+3h+12(u-p).
\]
Each packet supplies \(R^{o(1)}\) pieces. Using (4), the bin exponents \(P_d+B+4p\) for \(d=2,3,4\) are respectively bounded by
\[
 A+h+2u,\qquad A+2h+5u-4p,\qquad A+3h+8u-8p.
\]
For \(d=1\), (5) with \(y\ge0\) and (4) give
\[
 B+4p\le A+h+2u+(g-A)/3\le A+h+2u .
\]
All four bounds are at most \(A+h+2\xi\), since \(4p\ge h+3\xi\).

For \(g\ge A\), (5)–(7) and \(B=0\) give the four bounds
\[
 \begin{array}{rl}
 4p&\le 8-4g\le A+h,\\
 P_2+4p&\le 8-4g\le A+h,\\
 P_3+4p&\le 16-A-8g-4p\le A+2h-4p,\\
 P_4+4p&\le 24-2A-12g-8p\le A+3h-8p .
 \end{array}
\]
Again each is \(\le A+h+2\xi\). Sum over the \(R^{o(1)}\) bins, take \(\limsup_{t\to\infty}\log_R\), then let \(\delta_0\downarrow0\). Since \(A+h+2\xi=A-\xi+4P\), this proves (2). \(\square\)
