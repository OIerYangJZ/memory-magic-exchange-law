[PROVED] \(\mathbf H.\) For \(0<\xi\le1/5\), partition the phase circle into intervals \(|J|\asymp R^{-a+\xi}\). For arbitrary sets \(\mathcal H_J\) of at most \(C\) real affine hyperplanes, write \(E_{J,H}=\{w:\ 2w\in Z_J,\ w^+\in H\}\). Then uniformly in the centre and in the hyperplanes,
\[
 \sum_J\sum_{H\in\mathcal H_J}|E_{J,H}|\ll_C R^{a-\xi/4+o(1)} .
\]

*Proof.* Sets of size \(\le R^{3\xi/4}\) cost \(O_C(R^{a-\xi/4})\) in total. Each larger set spans \(H\), by E5. Hence \(H\) has a primitive normal \(n\) in the order dual \(\mathcal O^*\). Put \(R^y=h(n)=|n^+||n^-|\) and \(r=R^{1-g}\) for its height and section radius, respectively. H2 gives \(y\ge0\). The Hodge dual of a wedge of three independent doubled integral differences, multiplied by \(2\), lies in \(\mathcal O^*\cap Kn=On\). Its height is \(O(R^6)\), so \(y\le6+O(1/\log R)\). The radius is positive on a large set.

For a subset in a phase arc of length \(O(R^{-a+u})\), \(0\le u\le\xi+O(1/\log R)\), set \(L_1=R^{1-a+u}\), \(S=R^{1-a}\). Differences have norm \(O(L_1)\) and component perpendicular to the midpoint tangent of norm \(O(S)\), because \(L_1^2/R\ll S\) and the transverse offsets are \(O(S)\). Every two-fold wedge is \(O(L_1S)\) by expansion along the common tangent. In the three-space of \(H\), the radial component of \(d=w^+-w_0^+\) at a fixed section point \(w_0^+\) is \(-|d|^2/(2r)\). Expansion of a triple determinant along that row gives \(O(L_1^3 S/r)\), using the two-fold wedge bound on each cofactor. Three differences with maximal absolute determinant enclose all differences in their centered parallelepiped of coefficient size one, by Cramer's rule. In smaller rank the 3-volume is zero. F2 gives for a subset of size \(R^p,\ p\ge3\xi/4\),
\[
 R^p\ll R^{o(1)}(1+R(L_1^3S/(rR^y))^{1/3}),
 \qquad y\le g-\tfrac25+3(u-p)+o(1).                       \tag{1}
\]
Here \(3+3(1-a+u)+(1-a)-(1-g)=g-2/5+3u\). Applying (1) to the full large set yields \(g\ge2/5-3\xi/4-o(1)>0\).

Orient the unit normal \(\nu\) so that \(\langle\nu,q\rangle=c\ge0,\ q=w^+/R\). Then \(c^2=1-R^{-2g}\), \(|q-\nu|^2=2(1-c)\le2R^{-2g}\). Write \(\alpha=|P_\Pi\nu|,\ \theta_n=\arg P_\Pi\nu\). Thus \(|P_{\Pi^\perp}\nu|\ll R^{-g}+e,\ \alpha=1-o(1)\), and
\[
 |\alpha\cos(\theta-\theta_n)-c|\ll e(R^{-g}+e).              \tag{2}
\]
Indeed \(|P_\Pi q|=1+O(e^2)\) and \(|P_{\Pi^\perp}q|\le e/2\). Split at cosine extrema into \(O(1)\) monotone pieces per \((J,H)\). Small pieces again cost \(O_C(R^{a-\xi/4})\). For pieces of diameter \(\ell\le C_1e\), each meets \(O(1)\) fine cells \(F\) from the given fourth moment and each such cell meets \(O(1)\) packets. With bounded multiplicity per packet, Hölder gives the total
\[
 \ll_C (R^{a-\xi})^{3/4}\Big(\sum_F a_F^4\Big)^{1/4}
 \le R^{a-3\xi/4+o(1)} .                                     \tag{3}
\]

Otherwise take \(\ell=R^{-a+u}>C_1e\), \(|E_{\rm piece}|=R^p\). The phase is Lipschitz on the projected patch, since \(|P_\Pi q|\ge1/2\), so the section diameter gives \(\ell\ll R^{-g}\), hence \(e\ll R^{-g}\). Endpoint cosines on a monotonicity interval of length \(\ell\) differ by at least \(2\sin^2(\ell/2)\). From (2) one gets \(\ell^2\ll eR^{-g}\) and \(g\le a-2u+o(1)\). At some intermediate phase the absolute sine is \(O(eR^{-g}/\ell)\) by the mean-value theorem. Since the distance to \(\pi\mathbb Z\) is \(O(|\sin|)\), each phase is within \(O(\ell+eR^{-g}/\ell)=O(R^{-g-u})\) of \(\theta_n\bmod\pi\). Thus for a fixed normal, allowing all offsets, the number of packets represented is
\[
 \ll R^{b+o(1)},\qquad b=[a-g-u-\xi]_+ .                      \tag{4}
\]
The additive one counts a packet longer than the phase window. Bin \(g,y,u,p\) at mesh \((\log R)^{-1/2}\). The parameter errors in these powers are \(o(1)\). On these pieces \(g\in[0,a+o(1)],\ 0\le u\le\xi+o(1)\) up to endpoint constants, and \(p=O(1)\) by (3)'s fourth-moment input and Hölder over all fine cells.

Balance each normal using H1. In one bin all such vectors lie in the product body with bounds \(R^{y/2+o(1)}\) on the parallel and second-place lengths and \(R^{y/2-g+o(1)}\) on the first perpendicular length. By D0.2 this body and \(\mathcal O^*\) are stable under right multiplication by \(k\). Since \(k^2=-1\), the \(K\)-rank \(d\) of its lattice-point span \(V\) is 2 or 4 if nonempty. To count in this span, select \(d\) independent vectors in the body. Together with their \(\sqrt2\)-multiples they give \(2d\) real independent vectors in a fixed dilate. Indeed the two embedding matrices have rank \(d\), and the scalar pairs \((1,1),(\sqrt2,-\sqrt2)\) are independent. Translates of their sublattice parallelepiped about the body points in a fixed coset have disjoint interiors inside a fixed dilate of the sectional body. Summing over cosets gives \(O(1)\) times sectional volume divided by saturated covolume. In rank four this yields
\[
 \#\{n\}\ll R^{4y-2g+o(1)}\le R^{2g-a+12(u-p)+o(1)}
\]
by (1). In rank two let \(R^X\) be the saturated Plücker height. The covolume is \(\asymp R^X\) by the saturated wedge formula of F5 (the two orders are commensurable with bounded index), and the sectional volume is \(O(R^{2y+o(1)})\). Project the original order onto \(V\). On \(H\) its images lie on one affine \(K\)-line whose lattice generator has height \(\asymp R^{y-X}\) by G3(b), with \(n\) primitive in the global dual. The image diameters are \(O(L_1)\), \(O(R)\) at the two places. By H3 and E5 on each plane fibre,
\[
 R^p\ll R^{o(1)}(1+L_1 R\,R^{X-y}),
 \qquad 2y-X\le y+2-a+u-p+o(1)\le g+4(u-p)+o(1).
\]
These covolume bounds apply in the rank actually attained by the body points.

Using \(g\le a-2u+o(1)\) for \(b=0\) and also \(u\le\xi+o(1)\) for \(b>0\) gives
\[
 g+b\le a-2u+o(1),\qquad 2g-a+b\le a-4u+o(1).
\]
For each represented packet there are at most \(O_C(1)\) pieces with the fixed normal. Adding the exponents for normals, packets per normal and points per piece bounds the mass exponent in each bin by
\[
 \begin{array}{ll}
 d=2:&p+g+4(u-p)+b\le a+2\xi-3p+o(1)\le a-\xi/4+o(1),\\
 d=4:&p+2g-a+12(u-p)+b\le a+8\xi-11p+o(1)\le a-\xi/4+o(1).
 \end{array}
\]
Here \(p\ge3\xi/4\). Summing the \(R^{o(1)}\) bins, (3), and the small pieces proves the bound. \(\square\)
