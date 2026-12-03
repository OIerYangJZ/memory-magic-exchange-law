[PROVED] With the notation of 01 let \(E_{J,H}=\{w:2w\in Z_J,\ w^+\in H\}\), \(H\) a real affine hyperplane, \(r={\rm rad}(S_R^3\cap H)\). Uniformly in \(\Pi,J,H\),
\[
 r>R/2\quad\Longrightarrow\quad
 \#E_{J,H}\le R^{[v_0]_+/4+o(1)},\qquad v_0=6-4A+3\xi=s+A-2 . \tag{1}
\]

\(\mathit{Proof.}\) Below affine dimension three use E5. Otherwise three \(K\)-independent differences define \(H\) over \(K\). Delete a coordinate \(j\) maximizing \(|\nu_j|\) of its real unit normal. The remaining three coordinates \(Z\in O^3\) of \(2w\) parametrize \(2H\) by an affine \(K\)-map. The sphere restricts to a ternary polynomial \(F\) with definite quadratic part at both places. Its projective quadric is nonsingular since the first-place radius is positive. Three doubled differences have both-place height \(O(R)\). Their minors and the offset give a denominator whose square clears the equation, with coefficients of height \(R^{O(1)}\).

Put \(q=w^+/R,\ q_0=w_0^+/R\), and let \(T_0\) be the core tangent at the midpoint of \(J\). Then \(|q-q_0|\ll\lambda,\ |P_{T_0^\perp}(q-q_0)|\ll e+\lambda^2\ll e\), since \(2\xi<A\). In the section use the outward radius at \(q_0\) and two tangent axes, the last perpendicular to \(T_0\). Write the difference coordinates as \(x,v,y\). Then
\[
 x=-|q-q_0|^2/(2r/R),\quad |x|\ll\lambda^2,\quad |v|\ll\lambda,\quad
 |y|\ll e,\quad v^2=-2(r/R)x-x^2-y^2 .
\]
Deleting coordinate \(j\) on these three axes gives a matrix \(B\) with singular values \(1,1,|\nu_j|\), since the Gram operator on \(\nu^\perp\) is \(1-(P_{\nu^\perp}e_j)(P_{\nu^\perp}e_j)^T\). Thus \(1/2\le|\det B|\le1\). In \(Z\) truncate the second exponent at one. Monic division over \(K\) gives independence modulo \(F\). At the plus place the translation and \(B\) express the normalized monomials in the corresponding basis in \(x,v,y\) with bounded coefficients. The minus-place normalized entries are bounded. For the three column sums \((L,I,L)\),
\[
 I=\binom{D+1}{2},\quad L=\binom{D+2}{3}+\binom{D+1}{3}=\tfrac{2D+1}{3}I,\quad
 \log_R|\mathrm N\Delta|\le (4-3A+2\xi)L+(2-A+\xi)I+O_D(1/\log R)
\]
for a nonzero full minor. Since \(4-3A+2\xi<A-2<0\), fixed sufficiently large \(D\) excludes every such minor. The maximal-minor kernel gives \(G\notin(F)K[Z]\), of bounded degree. The dual-form lattice
\[
 \{({\rm diag}(R\lambda^2,R\lambda,Re)B^Ta^+,Ra^-):a\in O^3\}
\]
has covolume \((\sqrt8)^3|\det B|R^6\lambda^3e\asymp R^{v_0}\). Each nonzero row pairs nontrivially with some difference. The successive-minima argument of 01(2) gives three independent integral rows with lengths \(\gg1\) and squared product \(\ll R^{v_0}\). Thus either full rank is excluded or the transformed heights are \(\ll R^{[v_0]_+/2}\). The invertible affine transformation preserves the proper cut. By S4ga \(\mathbf D_2,\mathbf C_1\)–\(\mathbf C_3\), there are \(O_D(1)\) components, non-\(K\) components cost \(O_D(1)\), and real bounded \(K\)-curves have even degree. The planar ones cost \(R^{o(1)}\) by E5. For degree \(d\ge4\) the checked curve bound is \(O_{D,\epsilon}((1+R^{[v_0]_+/2})^{2/d+\epsilon})\). Let \(\epsilon\downarrow0\). For \(s\ge0\), \([v_0]_+\le s\). \(\square\)

[PROVED] Let \(V\subset K^4\) have rank \(d=2,3\), \(n\in V\cap\mathcal O^*\) primitive in \(\mathcal O^*\), \(P_V\) the orthogonal projection, \(M=P_V\mathcal O\cap n^\perp\), \(h(z)=|z^+||z^-|\). Let \(H_V\) be the height of a basis wedge of \(O^4\cap V\). In the two-place Euclidean metric,
\[
 {\rm covol}\,M
 =\frac{{\rm covol}\,\mathcal O}{{\rm covol}(\mathcal O\cap V^\perp)}
      \frac{h(n)}{\sqrt8}\asymp\frac{h(n)}{H_V},\qquad
 {\rm covol}\,M^\vee=\frac{8^{d-1}}{{\rm covol}\,M},\quad
 M^\vee=\{l\in V\cap n^\perp:l\cdot M\subset O\}.                     \tag{2}
\]
For \(d=3,\ V=m^\perp,\ m\in O^4\) primitive,
\[
 H_V=h(m),\qquad {\rm covol}\,M=[I_m:O]\,h(n)/(2h(m)),\qquad
 I_m=\{a\in K:am\in\mathcal O\}.
\]

\(\mathit{Proof.}\) For a rational subspace \(U\) the two-place projection lattice and the kernel lattice have covolume product \({\rm covol}\,\mathcal O\) by the block triangular determinant of a kernel basis extended by lifts of a quotient basis. Since \(n\in V\), \(P_V(\mathcal O\cap n^\perp)=P_V(\mathcal O)\cap n^\perp\). Here \(P_V\) is defined over \(K\) by its Gram matrix. For the second projection \(n\cdot P_V\mathcal O=n\cdot\mathcal O=O\) by primitivity (Appendix F1). Projection to \(Kn\) has covolume \(\sqrt8/h(n)\), by the two-place lengths \(1/|n^\pm|\) per scalar. For a saturated \(O\)-basis in \(U\), its columns and their \(\sqrt2\)-multiples have covolume \((\sqrt8)^{\dim_K U}h(\bigwedge U)\), where the wedge is taken on that basis. The saturated wedge has coprime Plücker coordinates by extension to an \(O\)-basis of \(O^4\) over the PID \(O\). Its Hodge dual is the saturated wedge of \(U^\perp\) up to a unit, by orthogonality and primitivity. The lattices for \(O^4\) and \(\mathcal O\) have bounded index difference. In rank three, \(O\subset I_m\subset\tfrac12O\) and \({\rm covol}\,\mathcal O=4\) by Appendix F1, giving the exact expression. Finally the trace dual of \(O\) is \((2\sqrt2)^{-1}O\), by the basis \(1,\sqrt2\). The Euclidean dual in the two-place span is therefore \((2\sqrt2)^{-1}M^\vee\) (test also against all \(O\)-multiples of each basis vector). Its covolume is \(1/{\rm covol}\,M\). \(\square\)

[CONDITIONAL: F1] F1.01(1) gives, in rank three, for a projected rectangle of sides \(L_0,S_0\) and conjugate diameter \(O(R)\),
\[
 \#E\ll R^{o(1)}\left(1+\sqrt{L_0S_0R^2 H_V/h(n)}\right).
\]

[PROVED] For such section subsets, writing \(h(n)=R^y,\ H_V=R^X,\ |E|=R^p\) with positive limiting \(p\), one has, in limiting exponents,
\[
 d=2:\ p\le1+\log_R L_0+X-y,\qquad
 d=3:\ 2p\le2+\log_R(L_0S_0)+X-y .                              \tag{3}
\]

\(\mathit{Proof.}\) The projected differences lie in \(M\). In rank two \(M=O\kappa\), with \(h(\kappa)={\rm covol}(M)/\sqrt8\) by (2). The scalar parameters of projected differences have product of widths \(O(L_0R/h(\kappa))\). Apply (H3) and E5 on the affine plane fibres. In rank three take the body in the two-place span of \(M^\vee\) with half-widths \(Y/L_0,Y/S_0\) in the rectangle axes, conjugate radius \(1/R\), \(Y=C_1(L_0S_0R^2/{\rm covol}\,M)^{1/2}\). Its half-dilate has volume \(cC_1^2/{\rm covol}\,M>{\rm covol}\,M^\vee\) by (2) for \(C_1\) sufficiently large. Two points coincide modulo \(M^\vee\). Their difference is \(0\ne l\in M^\vee\) in the body. The integral values \(l\cdot P_V(w-w_0)=l\cdot(w-w_0)\) have moduli \(O(Y),O(1)\). By (H3) there are \(O(1+Y)\) values, each specifying, with the \(n\)-equation, an affine plane since \(l\perp n\). E5 and \(p>0\) give (3). \(\square\)

[PROVED] For \(s\ge0,\ |\mathcal H_J|\le R^{o(1)}\) and a partition by \(|J|\asymp\lambda\),
\[
 \sum_J\sum_{H\in\mathcal H_J}|E_{J,H}|^k
       \le R^{A-\xi+ks/4+o(1)},\qquad 1\le k\le4.                    \tag{4}
\]

\(\mathit{Proof.}\) Put \(P=s/4\). By (1) large-radius sections contribute at most \(R^{A-\xi+4P+o(1)}\) to the fourth moment. A fixed multiplicity \(O(1)\) of pieces per pair of size \(\le R^{P+\delta}\) costs at most \(R^{A-\xi+4P+4\delta+o(1)}\). For a remaining piece, E5 gives a spanned hyperplane \(n\cdot w=b\), \(n\in\mathcal O^*\) primitive, \(b\in O\). With \(h(n)=R^y,\ r=R^{1-g}\), (H2) gives \(y\ge0\). Twice the Hodge dual of three independent doubled differences belongs to \(On\), so \(y\le6+o(1)\). For \(r\le R^{-1}\), (H3) on each doubled difference, of widths \(O(R^{-1}),O(R)\), gives \(O(1)\) points, also at \(r=0\).

For \(R^{-1}<r\le R/2\), orient \(\nu\cdot q=c=\sqrt{1-R^{-2g}}\). Write \(\theta_n=\arg P_\Pi\nu,\ \alpha=|P_\Pi\nu|,\ \gamma=\min(g,A)\). Then
\[
 |q-\nu|\le\sqrt2R^{-g},\quad |P_{\Pi^\perp}\nu|\ll R^{-\gamma},
 \quad\alpha\ge c-O(e)>1/2,\quad {\rm dist}(\theta,\theta_n)\ll R^{-g},
 \quad |\alpha\cos(\theta-\theta_n)-c|\ll e(R^{-g}+e).
\]
The last inequality follows from \(|P_\Pi q|=1+O(e^2)\). Split at the cosine extrema and write \(\ell\) for the phase diameter on the monotone arc. For \(g\le A\) put \(u=[\log_R(\ell/e)]_+\) (zero at \(\ell=0\)). For \(\ell>e\), the endpoint difference of the cosine is \(\ge1-\cos\ell\gg\ell^2\). Hence \(\ell^2\ll eR^{-g}\), and the mean value theorem and the Lipschitz bound on the sine give \(|\sin(\theta-\theta_n)|\ll\ell+eR^{-g}/\ell\ll R^{-g-u}\) throughout the arc. At \(\ell\le e\) use the distance bound directly. In bins of mesh \((\log R)^{-1/2}\) in \((p,y,g,u)\), write the limiting inequalities without \(o(1)\). The variables are bounded by (H3) and the preceding bounds. For a fixed unoriented normal, all offsets together meet at most \(R^{B+o(1)}\) packets by localization at the two signed phases, where
\[
 g\le A:\quad 0\le u\le\xi,\quad g\le A-2u,\quad B=[A-g-u-\xi]_+,\quad
 g+B\le A-2u,\quad 2g-A+B\le A-4u.                                \tag{5}
\]
For \(g\ge A\), take \(u=B=0\) by the phase distance \(O(e)\).

For \(g\le A\) let \(L_0=R^{1-A+u},\ S_0=R^{1-A}\). The arc is within \(O(S_0)\) of a segment of length \(O(L_0)\), since \(L_0^2/R\ll S_0\). Pair wedges of differences have size \(O(L_0S_0)\), also after orthogonal projection onto the section tangent plane. Their radial coordinates at \(w_0^+\) equal \(-|w^+-w_0^+|^2/(2r)\). Thus every triple determinant is \(O(L_0^3 S_0/r)\). A maximizing triple bounds the volume of the convex hull by a constant times this bound, by Cramer's rule. For \(g\ge A\) take \(L_0=S_0=r\) and volume \(O(r^3)\). Projection onto the affine plane of the projected piece preserves the indicated segment and neighborhood bounds. Appendix F2 and E5 give \(|E|\ll R^{o(1)}(1+R({\rm vol}_3/R^y)^{1/3})\), hence
\[
 g\le A:\ y\le6-4A+g+3u-3p,\qquad
 g\ge A:\ y\le6-3g-3p .                                             \tag{6}
\]

By (H1) balance the normals, enclose them in a symmetric product body of radii \(R^{y/2}\) on \(\Pi,\ R^{y/2-\gamma}\) on \(\Pi^\perp,\ R^{y/2}\) at the other place, with \(R^{o(1)}\) bin factors. Let \(V\) be the \(K\)-span of all its dual-order points. In \(V^+_{\mathbb R}\), \(\dim(V^+_{\mathbb R}\cap\Pi^\perp)\ge d-2\). Take that many orthonormal axes there and complete in \(V^+_{\mathbb R}\). Each other axis has width \(O(R^{y/2+o(1)})\). The product sectional volume is \(\ll R^{dy-(d-2)\gamma+o(1)}\) for \(d\ge2\). Its lattice covolume is \(\asymp H_V\), by (2)'s wedge formula and \(2O^4\subset\mathcal O^*\subset O^4\). From \(d\) independent body points and their \(\sqrt2\)-multiples form a sublattice whose fundamental parallelepiped lies in a constant dilation. Pack within each coset and multiply by the index. For \(d=1\) primitivity leaves one direction. Thus the exponents of the numbers of directions are bounded by
\[
 P_1=0,\qquad P_2=2y-X,\qquad P_3=3y-\gamma-X,\qquad P_4=4y-2\gamma.
\]
In an occupied bin the packing bound implies \(P_d\ge0\) in the limit. There are \(R^{o(1)}\) pieces per packet. For \(g\le A\), substituting (3), (5), (6) gives
\[
\begin{array}{c|c|c}
 d&P_d\ \le&P_d+B+4p\ \le\\ \hline
 1&0&A+h+2u+(g-A)/3\\
 2&g+h+4u-4p&A+h+2u\\
 3&g+2h+7u-8p&A+2h+5u-4p\\
 4&2g-A+3h+12u-12p&A+3h+8u-8p
\end{array}
\]
For the first row use \(3p\le6-4A+g+3u\). For rows two and three substitute the lower bounds on \(X\) from (3). For \(g\ge A\) the corresponding bounds are
\[
\begin{array}{c|c|c}
 d&P_d+4p\ \le& P_d+4p\ \le\\ \hline
 1&8-4g&A+h\\
 2&8-4g&A+h\\
 3&16-A-8g-4p&A+2h-4p\\
 4&24-2A-12g-8p&A+3h-8p .
\end{array}
\]
Both tables are bounded by \(A+h+2\xi=A-\xi+4P\), since \(u\le\xi,\ 4p\ge h+3\xi\). This uses no sign restriction on \(h\). Sum the \(R^{o(1)}\) bins and let \(\delta\downarrow0\). Hölder with \(R^{A-\xi+o(1)}\) pairs gives (4). \(\square\)
