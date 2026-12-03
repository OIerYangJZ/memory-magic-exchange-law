[PROVED] Put \(N=2^t,\ K=\mathbb Q(\sqrt2),\ O=\mathbb Z[\sqrt2]\), \(R=\sqrt{n_t^+}\asymp\sqrt{n_t^-}\asymp N^{1/4}\), with the order \(\mathcal O\) and norms \(n_t\) of Appendix E. Fix
\[
 3/8\le a\le 2/5,\quad 0\le\eta<a/3,\quad
 b=a-\eta,\quad h=2-5a,\quad P=(h+3\eta)/4>0 .
\]
For a real two-plane \(\Pi\), let \(X\) consist of \(v\in\mathcal O\), \(v\cdot v=n_t\), with \(|P_{\Pi^\perp}v^+|\le C R N^{-a}\). Partition the projected arguments into intervals \(J\) of length \(\asymp N^{-b}\), write \(X_J\) for the corresponding points, and take lists \(\mathcal H_J\) of \(O(1)\) real affine hyperplanes. Then
\[
 \sum_{J,H\in\mathcal H_J}\#(X_J\cap H)^4\le N^{b+4P+o(1)},\qquad
 \sum_{J,H\in\mathcal H_J}\#(X_J\cap H)\le N^{b+P+o(1)}.                 \tag{1}
\]
Here \(v\in H\) means \(v^+\in H\). The bounds are uniform for fixed width and multiplicity constants.

*Proof.* Write \(e=N^{-a}\). Terms of size \(\le N^{P+\epsilon}\) cost \(O(N^{b+4P+4\epsilon})\). A larger term spans \(H\) by E5, hence defines a primitive \(n\in\mathcal O^*\) by three independent integral doubled differences. Let \(N^y=|n^+||n^-|\ge1\) and write the section radius as \(r=RN^{-g}\). The height is polynomial by the triple wedge of these differences, primitiveness, and (H2). Radius zero gives at most one point, and \(g\ge 1/2+O(1/\log N)\) gives \(O(1)\) points by (H3) on doubled coordinates when \(r\ll N^{-1/4}\).

For a subset of size \(N^p\) in a phase interval of length \(O(eN^u)\), \(0\le u\le\eta\), put \(L=ReN^u,\ D=Re\). Its first-place differences lie in an \(O(D)\)-neighbourhood of a tangent segment of length \(O(L)\), since \(L^2/R\ll D\). Their two-fold wedges have norm \(O(LD)\), also after orthogonal projection. In the direction space of \(H\), the radial component at a fixed section point of a difference \(d\) equals \(-|d|^2/(2r)\). Hence triple determinants are \(O(L^3D/r)\). A maximal triple spans a symmetric parallelepiped containing all differences from the fixed point, up to a constant dilation, by Cramer's rule. By F2, for \(p\ge P+\epsilon\),
\[
 y\le 3/2-4a+g+3u-3p+o(1).                                      \tag{2}
\]
Taking \(u=\eta\) on the original term gives \(g\ge(a-3\eta)/4+o(1)>0\). Thus \(r\le R/2\). Orient the unit normal \(\nu\) so \(\nu\cdot(v^+/R)=c=\sqrt{1-N^{-2g}}\). Set \(\alpha=|P_\Pi\nu|\) and \(\theta_n=\arg P_\Pi\nu\). Since \(|v^+/R-\nu|\ll N^{-g}\),
\[
 |P_{\Pi^\perp}\nu|\ll N^{-\gamma},\quad \gamma=\min(a,g),\quad
 \alpha>1/2,\quad
 |\alpha\cos(\theta-\theta_n)-c|\ll e(N^{-g}+e),\quad
 \operatorname{dist}(\theta,\theta_n)\ll N^{-g}.
\]
Split at the cosine extrema within \(J\), costing a bounded factor. Keep pieces of size \(N^p>N^{P+\epsilon}\). If \(g\le a\), use \(u=\max(0,\log_N(\ell/e))\) for phase diameter \(\ell\) (zero diameter gives \(u=0\)). For \(\ell>e\), monotonicity of the cosine and \(1-\cos\ell\gg\ell^2\) imply \(\ell^2\ll eN^{-g}\). Its derivative somewhere between the endpoints has magnitude \(O(eN^{-g}/\ell)\), hence throughout that interval \(|\sin(\theta-\theta_n)|\ll N^{-g-u}\). For \(\ell\le e\) use the distance bound above. With errors \(o(1)\) in exponents,
\[
 0\le u\le\eta,\qquad g\le a-2u,\qquad
 W=[a-g-u-\eta]_+,\qquad g+W\le a-2u,\quad 2g-a+W\le a-4u.     \tag{3}
\]
One normal direction occurs in \(O(N^{W+o(1)})\) packets, since its pieces in this layer are within \(O(N^{-g-u+o(1)})\) of \(\theta_n\bmod\pi\). For \(g\ge a\) use \(W=0\) and the whole-section volume \(O(r^3)\) in F2, giving \(y\le 3/2-3g-3p+o(1)\).

Group \(y,g,u,p\) in bins of width \((\log N)^{-1/2}\). All ranges are bounded by (H2), (H3) and the preceding inequalities. Balance normals by (H1) and take the symmetric body with first-place widths \(O(N^{y/2+o(1)})\) along \(\Pi\), \(O(N^{y/2-\gamma+o(1)})\) perpendicular to \(\Pi\), and conjugate width \(O(N^{y/2+o(1)})\), at the outer bin endpoints. Let \(k\) be the \(K\)-rank of its normal lattice points and \(V\) their span. In ranks two and three let \(N^x\) be the saturated wedge height of \(V\cap O^4\). The number of primitive directions has exponents bounded, respectively for \(k=1,2,3,4\), by
\[
 T_1=0,\qquad T_2=2y-x,\qquad T_3=3y-\gamma-x,\qquad T_4=4y-2\gamma. \tag{4}
\]
Rank one uses G2. In higher rank take \(k\) independent body vectors and their \(\sqrt2\)-multiples. They span a sublattice with fundamental cell inside a fixed dilation of the sectional body. Pack translates in each coset and sum the index to bound the count by sectional volume divided by the saturated covolume up to a constant. At least \(k-2\) directions in \(V^+_{\mathbb R}\) are perpendicular to \(\Pi\), giving two-place volume \(O(N^{ky-(k-2)\gamma+o(1)})\). The saturated covolume for \(V\cap O^4\) is \((2\sqrt2)^k\) times its wedge height by the basis and its \(\sqrt2\)-multiples. The order dual lies between \(2O^4\) and \(O^4\).

Write \((L_0,D_0)=(L,D)\) if \(g\le a\), and \((r,r)\) otherwise. In rank two, projection by G3(b) has spacing controlled by its line generator of height \(\asymp N^{y-x}\). The two diameters are \(O(L_0),O(R)\), and the fibres are plane sections, giving
\[
 p\le 1/4+\log_N L_0+x-y+o(1).                                   \tag{5}
\]
In rank three write \(V=m^\perp\) with primitive \(m\in O^4\) of height \(N^x\), by the saturated wedge identity in F5. The lattice \(M=P_V(\mathcal O)\cap n^\perp\) has covolume \(\asymp N^{y-x}\) by G3(a). Its \(O\)-pairing dual has covolume \(8^2/\operatorname{covol}(M)\) by the trace-dual calculation of F1 in rank two. Projected differences lie in a rectangle of sides \(O(L_0),O(D_0)\) in its first real plane, and a disk of radius \(O(R)\) at the other embedding. In the dual take sides \(Y/L_0,Y/D_0\) and conjugate radius \(1/R\), where \(Y=C_1(L_0D_0 R^2/N^{y-x})^{1/2}\). For large constant \(C_1\) the half-body has volume exceeding the dual covolume, so overlap modulo the lattice gives a nonzero dual vector. Its pairings with the projected differences are integral with sizes \(O(Y),O(1)\). Their fibres are plane sections since this vector is nonzero and perpendicular to \(n\). (H3) and E5 give
\[
 2p\le 1/2+\log_N(L_0D_0)+x-y+o(1).                              \tag{6}
\]
For \(g\le a\), substitution of (2), (5), (6) in (4) gives, up to \(o(1)\),
\[
 T_2\le g+h+4(u-p),\quad T_3\le g+2h+7u-8p,\quad
 T_4\le 2g-a+3h+12(u-p).
\]
The bin contributions to the fourth moment have exponents at most \(T_k+W+4p\), since each packet has boundedly many assigned hyperplanes. By (2), (3) these four exponents are at most, in order,
\[
 a+h+2u+(g-a)/3,\quad a+h+2u,\quad a+2h+5u-4p,\quad a+3h+8u-8p.
\]
For \(g\ge a\), the analogous bounds from \(W=0\), (4)–(6) and \(y\le 3/2-3g-3p\) are
\[
 2-4g,\qquad 2-4g,\qquad 4-a-8g-4p,\qquad 6-2a-12g-8p.
\]
In both cases \(4p\ge h+3\eta\) bounds every exponent by \(a+h+2\eta=b+4P\). Sum the \(N^{o(1)}\) bins and let \(\epsilon\downarrow0\). Hölder gives the second inequality in (1). \(\square\)
