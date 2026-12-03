[PROVED] Put \(A=4a>4/3,\ 0\le\xi=4\eta<A,\ e\asymp R^{-A},\ \lambda=R^{-A+\xi},\ h=8-5A,\ P=[h+3\xi]_+/4\). Partition the phase circle into \(J\) of lengths \(\asymp\lambda\). Choose \(\#\mathcal H_J\le R^{o(1)}\), and put \(E=E_{J,H}=\{w:2w\in Z_J,\ w^+\in H\}\), \(r=\operatorname{rad}(S_R^3\cap H)\). For arbitrary \(\Pi\),
\[
 \sum_{J,H:\,r\le R/2}|E|^j\le R^{A-\xi+jP+o(1)},\quad 1\le j\le4 .
                                                               \tag{8a}
\]

*Proof.* Empty sections cost zero. Sections in real affine two-planes cost \(R^{o(1)}\) by E5. A spanning set has \(n\cdot w=b_H\), \(n\in\mathcal O^*\) primitive, \(b_H\in O\). Write \(h(n)=|n^+||n^-|=R^y\). H2 and the three-fold wedge of doubled differences give \(R^{-o(1)}\le h(n)\ll R^6\) (twice its Hodge dual lies in \(On\)). Take \(\nu\cdot q=c\ge0,\ |\nu|=1,\ r=R^{1-g}\). If \(r\le R^{-1}\), H3 applied to coordinate differences of \(2w\) gives \(O(1)\) points. Otherwise \(0\le g\le2\).

On any piece of phase diameter \(O(eR^u)\) set \(L=R^{1-A+u},\ S=R^{1-A}\). At \(q_0\) in the piece take \(z_0=P_\Pi q_0/|P_\Pi q_0|\), core tangent \(T_0\) there, and a section tangent unit \(d_3\perp T_0\). Since \(d_3\perp q_0\), \(|P_\Pi d_3|=|d_3\cdot z_0|\ll e\). First-place differences from \(w_0^+\) have length \(O(L)\) and \(d_3\)-component \(O(S)\). Their section-radial component equals \(-|w^+-w_0^+|^2/(2r)\). Thus convex-hull volume is \(O(\min(r^3,L^3S/r))\). For piece size \(R^p\) of positive limiting exponent, F2 gives
\[
 y+3p\le \min(6-4A+g+3u,\ 6-3g)+o(1).                         \tag{9}
\]

For \(r\le R/2\), \(|q-\nu|\ll R^{-g}\), \(\gamma=\min(A,g)\), \(|P_{\Pi^\perp}\nu|\ll R^{-\gamma}\), \(\alpha=|P_\Pi\nu|\ge\sqrt3/2-O(e)>1/2\). With \(\theta_n=\arg P_\Pi\nu\),
\[
 {\rm dist}(\theta,\theta_n)\ll R^{-g},\qquad
 |\alpha\cos(\theta-\theta_n)-c|\ll e(R^{-g}+e).
 \]
The second inequality follows by projecting both vectors and using \(|P_\Pi q|=1+O(e^2)\). Split at cosine extrema. Fourth powers cost only a bounded factor. Pieces of size \(\le R^{P+\epsilon}\) cost \(\le R^{A-\xi+4P+4\epsilon+o(1)}\). For the rest, bin \(g,y,p,u\) in widths \(1/\sqrt{\log R}\). All ranges are bounded, by H3 for \(p\). Use limiting bin exponents below. If \(g\le A\) set \(u=\log_R\max(1,\ell/e)\), \(\ell\) the piece phase diameter. For \(\ell>e\) monotonicity gives endpoint cosine difference \(\gg\ell^2\), hence \(\ell^2\ll eR^{-g}\). At an intermediate point the absolute sine is \(\ll eR^{-g}/\ell\). On the piece it is \(\ll\ell+eR^{-g}/\ell\ll R^{-g-u}\). For \(\ell\le e\) use the distance estimate above. Therefore the packet multiplicity exponent of one normal direction, allowing all offsets in a bin, is at most \(B\), where
\[
 0\le u\le\xi,\quad g\le A-2u,\quad B=[A-g-u-\xi]_+,\qquad
 g+B\le A-2u,\quad 2g-A+B\le A-4u.                               \tag{10}
\]
Indeed the phases lie in \(O(1)\) arcs of length \(O(R^{-g-u})\), and each interval has \(R^{o(1)}\) pieces. For \(g\ge A\) use \(u=B=0\).

By H1 balance the normal representatives. Their body has plus radii \(R^{y/2+o(1)},R^{y/2-\gamma+o(1)}\) on \(\Pi,\Pi^\perp\) respectively and minus radius \(R^{y/2+o(1)}\). Let \(d\) be the \(K\)-rank of all dual-order points in this body, \(V\) their span. In ranks two and three put \(R^X=h(\bigwedge(V\cap O^4))\) for a saturated basis. The exponents for numbers of directions are bounded by
\[
 P_1=0,\quad P_2=2y-X,\quad P_3=3y-\gamma-X,\quad P_4=4y-2\gamma .
 \]
In rank one there is only one direction. A basis and its \(\sqrt2\)-multiples give covolume \((2\sqrt2)^dR^X\), up to the bounded index of the dual order. Take \(X=0\) in rank four. The plus span has at least \(d-2\) orthogonal axes in \(\Pi^\perp\). For \(d\) independent body points, adjoining their \(\sqrt2\)-multiples gives a sublattice with fundamental domain in a constant multiple of the body. Counting in each coset thus bounds the total by a constant times the sectional volume divided by the saturated covolume.

Put \((L_0,S_0)=(L,S)\) for \(g\le A\) and \((r,r)\) otherwise. By (10), \(L^2/R\ll S\) in the first case, so the points are in an \(O(S_0)\)-neighborhood of a length-\(O(L_0)\) tangent segment. In rank two G3(b) projects to a line of generator height \(\asymp R^{y-X}\). H3 on its parameters and E5 on its fibres yield
\[
 p\le1+\log_R L_0+X-y .
 \]
In rank three \(V=m^\perp,\ h(m)=R^X\) by saturation. The projected piece lies in a rectangle \(O(L_0)\times O(S_0)\) in its affine two-plane. For \(M=P_V(\mathcal O)\cap n^\perp\), G3(a) and trace duality give \({\rm covol}(M)\asymp R^{y-X},\ {\rm covol}(M^\vee)=8^2/{\rm covol}(M)\). The dual body with plus half-widths \(Y/L_0,Y/S_0\) and minus radius \(1/R\) has half-dilate of volume \(>{\rm covol}(M^\vee)\) for \(Y=C(L_0S_0R^2/{\rm covol}(M))^{1/2}\). Overlap modulo \(M^\vee\) gives a nonzero form on \(M\) with integral values on differences of widths \(O(Y),O(1)\). H3 and E5 yield
\[
 2p\le 2+\log_R(L_0S_0)+X-y .
 \]
For \(g\le A\), substitution into \(P_d\) using (9) gives
\[
 P_2\le g+h+4(u-p),\quad P_3\le g+2h+7u-8p,\quad
 P_4\le 2g-A+3h+12(u-p).
 \]
By (10) the four bounds for \(P_d+B+4p\) are
\[
 A+h+2u+(g-A)/3,\quad A+h+2u,\quad
 A+2h+5u-4p,\quad A+3h+8u-8p .
 \]
All are \(\le A+h+2\xi\), since \(4p\ge h+3\xi\). For \(g\ge A\), use the \(r^3\) term of (9). The corresponding bounds are \(8-4g,8-4g,16-A-8g-4p,24-2A-12g-8p\), again \(\le A+h+2\xi\). Sum over the bins, use \(A+h+2\xi\le A-\xi+4P\), and let \(\epsilon\downarrow0\). Hölder with \(R^{A-\xi+o(1)}\) pairs gives (8a). \(\square\)

[PROVED] With \(b=\min(\xi,(3A-4)/2),\ V_b=6-4A+3b\),
\[
 \sum_{J,H:\,r>R/2}|E_{J,H}|\le R^{E_L+o(1)},\qquad
 E_L=A-b+[V_b]_+/10\qquad(\Pi\in{\rm Gr}_2(\mathbb R^4)).
                                                               \tag{8b}
\]

*Proof.* Take \(0\le b'\le\xi,\ 2b'<3A-4\). Subdivide each \(J\) into \(O(R^{\xi-b'})\) intervals of comparable length \(O(\lambda')\), \(\lambda'=R^{-A+b'}\). A nonspanning piece costs \(R^{o(1)}\). On a spanning piece use the axes \((d_1,d_2,d_3)\) in \(H\), \(d_1\) section-radial, \(d_3\) as above. For coordinates of \(q-q_0\),
\[
 |x|\ll(\lambda')^2,\quad |v|\ll\lambda',\quad |y_3|\ll e,\quad
 v^2=-2(r/R)x-x^2-y_3^2 .
 \]
Delete the largest normal coordinate from \(z\). The retained \(Z\in O^3\) satisfy a ternary shell \(F=0\) with definite quadratic part at both places. The positive radius at the first place implies nonsingularity of \(F^h\). The deletion matrix \(B_3\) on the orthonormal section frame has singular values \(1,1,|\nu_j|\), where \(|\nu_j|\ge1/2\), by the rank-one formula for the Gram matrix of coordinate deletion. The original monic columns \(Z^\alpha,\ \alpha_2\le1,\ |\alpha|\le D\) are independent modulo \(F\) since its second-variable quadratic coefficient is nonzero. The sums of their exponents are \(L,I,L\), with \(I=\binom{D+1}2,\ L=\binom{D+2}3+\binom{D+1}3=(2D+1)I/3\). The bounded substitution at \(+\), elimination of \(v^2\), and the unrestricted minus columns give
\[
 |{\rm N}\Delta|\ll_D R^{2(2L+I)}(\lambda')^{2L+I}e^L
 =R^{(4-3A+2b')L+(2-A+b')I}O_D(1).
 \]
Since \(4-3A+2b'<0\), fixed large \(D\) gives a proper cut by kernel minors. For the form lattice
\[
 \big(R\,{\rm diag}((\lambda')^2,\lambda',e) B_3^T l^+,R_-l^-\big),\quad l\in O^3,
 \quad {\rm covol}=(2\sqrt2)^3(RR_-)^3|\nu_j|(\lambda')^3e\asymp R^{V_{b'}} .
 \]
Apply the six-minimum version of \(01\),(2), selecting at real indices \(1,3,5\). Spanning gives \(t_1\ge t_2\ge t_3\ge0,\ \sum t_i\le V_{b'}+O(1/\log R)\) for the three integral forms. In the new coordinates the proper cut has bounded total curve degree. Adjoin \(x_4=0\) and add \(x_4^2\) to a positively normalized ternary equation. Its affine two-plane counts follow from E5 by pullback. By \(01\),(3) at \(\kappa=0\) the piece exponent in \(R\) is at most \(\min(t_2/4,t_3/2)\le(2t_2+t_3)/10\). Negative \(V_{b'}\) rules out spanning. Summing over \(R^{A-b'+o(1)}\) pieces gives (8b) by continuity as \(b'\to b\) after \(R\to\infty\). \(b'=0\) works if \(b=0\). \(\square\)

[PROVED] For \(\Pi=g_1\langle1,\mathbf k\rangle_{\mathbb R}\), \(|g_1|=1\),
\[
 \sum_{J,H:\,r>R/2}|E_{J,H}|\le R^{E_H+o(1)},\qquad E_H=A-\xi+P .
                                                               \tag{8c}
\]

*Proof.* Discard pieces with \(p\le P+\epsilon\) in the first moment. Split at cosine extrema of the projected normal as in (8a). Take \(u=\log_R\max(1,\ell/e)\), \(\alpha=|P_\Pi\nu|\), \(m=\min(u,-\log_R\alpha)\) with \(m=u\) at \(\alpha=0\). Bin \(u,m,y,p\). If \(m<u\), the section equation gives \(|\alpha\cos(\theta-\theta_n)-c|\ll e\), hence \(\ell^2\ll e/\alpha\) and \(|\sin(\theta-\theta_n)|\ll\ell+e/(\alpha\ell)\ll R^{-u+m}\). If \(m=u\) allow all phases. Thus
\[
 m\ge(2u-A)_+,\qquad W=[A-\xi-u+m]_+
 \]
is a multiplicity exponent per direction (the bound \(m\ge2u-A\) at \(m=u\) uses \(u\le A\)). The balanced normal body now has plus radii \(R^{y/2-m+o(1)},R^{y/2+o(1)}\) along \(\Pi,\Pi^\perp\), and minus radius \(R^{y/2+o(1)}\). Right multiplication by \(\mathbf k\) preserves both planes, the body and \(\mathcal O^*\). Its square is \(-1\), irreducible minimal polynomial over real \(K\). Only ranks two and four occur. Their normal count exponents are \(2y-X,4y-2m\).

In rank two, \(\nu,\nu\mathbf k\) project to orthogonal vectors of equal length \(\alpha\) in \(\Pi\). Hence projection from \(\Pi\) to \(V^+\) has norm \(\alpha\), and the line in G3(b) has occupied plus diameter \(O(\alpha L+S)\). Thus \(p\le2-A+u-m+X-y\). Since \(r>R/2\) gives \(g=o(1)\), (9) gives the two mass exponents at most
\[
 h-3p+W+4u-m,\qquad 3h-A-11p+W+12u-2m .
 \]
For \(W>0\), \(W+4u-m=A-\xi+3u\le A+2\xi\), and \(W+12u-2m=A-\xi+11u-m\le2A+8\xi\). For \(W=0\) these follow directly from \(m\ge2u-A\). As \(p\ge P,\ h+3\xi\le4P\), the mass exponents are \(\le A-\xi+P\). Sum the bins and let \(\epsilon\downarrow0\). \(\square\)
