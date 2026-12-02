[PROVED] Let \(R=\sqrt{\sigma_1(n_t)}\asymp 2^{t/4}\), \(A=4a\), \(e\asymp R^{-A}\),
\[
 \tfrac32<A<2,\qquad 0<\xi<2A-3,\qquad
 h=8-5A,\qquad s=h+3\xi>0,\qquad P=s/4.
\]
Let \(\mathcal O\) be the maximal quaternion order of Appendix E and \(\mathcal O^*\) its \(O\)-dual for the coordinate dot product. Let \(\mathscr W_x\subset\mathcal O\) be the signed fixed-norm numerators over \(B(x,e)\), \(\Pi\) the Hopf core plane, and \(\theta(w)=\arg P_\Pi(\sigma_1 w)\). Partition the phase circle into intervals \(J\) of lengths \(\asymp R^{-A+\xi}\). For any families \(\mathcal H_J\) of at most \(C\) real affine hyperplanes in the first embedding, set
\[
 E_{J,H}=\{w\in\mathscr W_x:\theta(w)\in J,\ \sigma_1w\in H\}.
\]
Write \(r_H\) for the radius of the section \(S^3_R\cap H\) when nonempty. Uniformly in \(x\) and the families,
\[
                  \sum_J\sum_{\substack{H\in\mathcal H_J\\r_H\le R/2}}|E_{J,H}|
                  \ll_C R^{A-\xi+s/4+o(1)}.
\]
If \(\xi<A/3\), the same bound holds for the sum over all \(H\in\mathcal H_J\).

*Proof.* There are \(O_C(R^{A-\xi})\) summands. Sets of size \(\le R^P\) cost \(O_C(R^{A-\xi+P})\); each larger set spans its hyperplane by E5, since \(P>0\). Its primitive normal \(n\in\mathcal O^*\), up to units, has height \(R^y=|\sigma_1n|\,|\sigma_2n|\) with \(0\le y\le 6+o(1)\) by H2 and the three-fold wedge of its integral differences after clearing the fixed denominator. Write \(r=R^{1-g}\) for the section radius. Then \(g\ge0\), and \(g\le2+o(1)\) for the larger sets, since for \(r\le R^{-1}\) each coordinate of the differences has \(O(1)\) possible values by H3 and \(|\sigma_2w|\ll R\).

For a subset \(E\) of size \(R^p\ge R^P\) in an interval of length \(O(R^{-A+u})\), \(0\le u\le\xi+o(1)\), set \(L=R^{1-A+u}\), \(S=R^{1-A}\). The differences have length \(O(L)\) and component perpendicular to the midpoint core tangent \(O(S+L^2/R)=O(S)\), since \(\xi<2A-3<A/2\). Each two-fold wedge is \(O(LS)\). For \(w_0\in E\) and \(d=\sigma_1(w-w_0)\), the component in the section's radial direction at \(\sigma_1 w_0\) equals \(-|d|^2/(2r)\). Expansion along this radial direction bounds every three-fold determinant of such differences by \(O(L^3 S/r)\). Choosing a triple of maximal determinant, Cramer's rule puts every difference in the centred parallelepiped on this triple with coordinate moduli \(\le 1\). Thus \(\mathrm{vol}_3(\mathrm{conv}\,\sigma_1 E)\ll L^3 S/r\). By F2,
\[
 R^p\le R^{o(1)}\bigl(1+R(L^3 S/(rR^y))^{1/3}\bigr),\qquad
 y\le 6-4A+g+3(u-p)+o(1).                                      \tag{1}
\]
If \(\xi<A/3\), apply (1) to the whole \(E_{J,H}\) with \(u=\xi\). Then
\[
         g\ge 4A-6-3\xi+3P-o(1)=(A-3\xi)/4-o(1)>0.
\]
Thus all larger sets have \(r\le R/2\) for large \(R\) in this case. Henceforth consider \(r\le R/2\). Orient the real unit normal \(\nu\) so that \(\langle\nu,q\rangle=c\ge0\) for \(q=\sigma_1w/R\) in the section. Since \(c^2=1-R^{-2g}\), \(|q-\nu|\le\sqrt2 R^{-g}\). With \(\gamma=\min(A,g)\), the Hopf bound \(|P_{\Pi^\perp}q|\ll e\) implies \(|P_{\Pi^\perp}\nu|\ll R^{-\gamma}\). Also \(c\ge\sqrt3/2\) and \(c\le |P_\Pi\nu|+O(e)\), so \(\alpha=|P_\Pi\nu|\ge 1/2\) for large \(R\). With \(\theta_n=\arg P_\Pi\nu\),
\[
 |\alpha\cos(\theta-\theta_n)-c|\ll e(R^{-g}+e),\qquad
 \operatorname{dist}(\theta,\theta_n)\ll R^{-g}.                  \tag{2}
\]
The first inequality uses \(|P_\Pi q|=1+O(e^2)\); the second follows by projection from \(|q-\nu|\ll R^{-g}\).

Split \(E_{J,H}\) at the extrema of the cosine in (2). Pieces of size \(\le R^P\) cost \(O_C(R^{A-\xi+P})\) in total. For the others write \(R^p\) for their size and \(\ell\) for their phase diameter. Group \(p,g,y\), and \(u\) when used, in bins of width \((\log R)^{-1/2}\). There are \(R^{o(1)}\) bins since \(p=O(1)\) by H3 on the numerator coordinates. Errors from bin endpoints are \(o(1)\) in the exponents.

Suppose \(g\le A\). For \(\ell>C_0 e\) with \(C_0\) fixed and sufficiently large, put \(u=\log_R(\ell R^A)\), absorbing \(O(1/\log R)\) at the endpoints. On the monotonicity arc the endpoint cosine difference is \(\gg\ell^2\). Thus (2) gives \(\ell^2\ll eR^{-g}\), or \(g\le A-2u+o(1)\). At an intermediate phase the sine has magnitude \(O(eR^{-g}/\ell)\); on the entire piece its magnitude is \(O(\ell+eR^{-g}/\ell)=O(R^{-g-u})\). Modulo \(\pi\), all phases therefore lie within \(O(R^{-g-u})\) of \(\theta_n\). For \(\ell\le C_0 e\) use \(u=0\); (2) gives the same localization and \(g\le A-2u\). Thus one normal direction, for all offsets in the bin, meets at most \(R^{b+o(1)}\) packets containing such a piece, where
\[
 b=[A-g-u-\xi]_+,\qquad
 g+b\le A-2u+o(1),\qquad 2g-A+b\le A-4u+o(1).                    \tag{3}
\]
Indeed the first bound on \(g+b\) follows from \(u\le\xi+o(1)\) when \(b>0\), and from \(g\le A-2u+o(1)\) otherwise. The bound on \(2g-A+b\) follows by addition. For \(g\ge A\), (2) gives \(O(1)\) packets per direction.

By H1 choose a balanced representative of each normal direction. In a bin they lie in the product body \(\mathcal B\) with bounds
\[
 |P_\Pi\sigma_1n|\ll R^{y/2+o(1)},\qquad
 |P_{\Pi^\perp}\sigma_1n|\ll R^{y/2-\gamma+o(1)},\qquad
 |\sigma_2n|\ll R^{y/2+o(1)} .
\]
Take the radii at the outer endpoints of the bin. Right multiplication by the Hopf axis \(k\) preserves \(\mathcal O^*,\Pi,\Pi^\perp,\mathcal B\), and \(k^2=-1\). Thus \(V=\operatorname{span}_K(\mathcal B\cap\mathcal O^*)\), \(K=\mathbb Q(\sqrt2)\), has dimension \(d=2\) or \(4\) in a nonempty bin. Take \(d\) independent vectors in the body and their \(\sqrt2\)-multiples. They form a real basis of its two-place span and generate a sublattice whose fundamental parallelepiped is in \(O(1)\mathcal B\). Packing translates within each coset and multiplying by the index bounds the normal count by a constant times the sectional volume divided by the saturated covolume. In rank four this is \(\ll R^{4y-2\gamma+o(1)}\); in rank two it is \(\ll R^{2y-X+o(1)}\), where \(R^X\) is the saturated Plücker height of \(V\), by F5.

In rank two, projection of the global order onto \(V\) puts the projected points of \(E\) on an affine \(K\)-line with lattice generator of height \(\asymp R^{y-X}\), by G3(b). Each fibre costs \(R^{o(1)}\) by E5. The projected diameters are \(\ll R\) at the second place, and \(\ll L\) at the first if \(g\le A\). H3 and (1) give
\[
 p\le 2-A+u+X-y+o(1),\qquad 2y-X\le g+h+4(u-p)+o(1).
\]
In rank four, (1) gives \(4y-2g\le 2g-A+3h+12(u-p)+o(1)\). Each packet has \(O_C(1)\) selected pieces. Hence for \(g\le A\) the bin mass exponents in ranks two and four are respectively at most
\[
 \begin{aligned}
 p+b+g+h+4(u-p)&\le A+h+2\xi-3p+o(1),\\
 p+b+2g-A+3h+12(u-p)&\le A+3h+8\xi-11p+o(1)
 \end{aligned}                                                     \tag{4}
\]
by (3).

If \(g\ge A\), the first-place diameter is \(\ll r\), and F2 with volume \(O(r^3)\) gives \(y\le 6-3g-3p+o(1)\). The first-place line diameter in rank two is \(\ll r\); hence \(p\le2-g+X-y+o(1)\). With \(O(1)\) packets per normal the mass exponents satisfy
\[
 \begin{aligned}
 p+2y-X&\le 8-4g-3p+o(1)\le A+h-3p+o(1),\\
 p+4y-2A&\le24-12g-2A-11p+o(1)\le A+3h-11p+o(1).
 \end{aligned}
\]
These also satisfy (4). Substitution of \(p\ge P=(h+3\xi)/4\) bounds both exponents in (4) by \(A-\xi+P+o(1)\). Summing the bins and the discarded pieces proves the inequality. \(\square\)
