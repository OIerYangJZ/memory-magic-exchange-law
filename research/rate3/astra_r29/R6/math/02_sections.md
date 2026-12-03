[PROVED] Let \(3/2<A<2,\ 0<\xi<2A-3,\ h=8-5A,\ s=h+3\xi>0,\ P=s/4\). Partition phase into intervals \(|J|\asymp R^{-A+\xi}\), with \(|\mathcal H_J|\le C\). Write \(E_{J,H}=\{w:2w\in Z_J,\ w^+\in H\}\) on the fixed shell, and \(r\) for the radius of \(H\cap S_R^3\). Sets of size \(\le R^P\) contribute \(O_C(R^{A-\xi+P})\) to the sum of incidences. For any remaining set, and any subset of it of size \(R^p\ge R^P\) in a phase interval of length \(O(R^{-A+u})\), \(0\le u\le\xi+o(1)\),
\[
 r=R^{1-g},\quad 0\le g\le2+o(1),\qquad
 h(n)=|n^+||n^-|=R^y,\quad 0\le y\le6+o(1),\qquad
 y\le6-4A+g+3(u-p)+o(1).                                      \tag{1}
\]
Indeed E5 forces affine rank three. Three independent differences give a nonzero normal by their Hodge wedge. Clearing fixed denominators gives a vector in \(\mathcal O^*\) of height \(O(R^6)\). Its primitive generator \(n\) in \(Kn\cap\mathcal O^*\) has height no larger, by integrality of the multiplier norm. H2 gives \(h(n)\ge1\). A point section has at most one point. For \(r\le R^{-1}\), differences in each coordinate, after doubling, have two-place widths \(O(R^{-1}),O(R)\), so H3 gives \(O(1)\) points.

Put \(L_1=R^{1-A+u},\ S_1=R^{1-A}\). The first-place differences have length \(O(L_1)\), with component perpendicular to the core tangent at the interval midpoint \(O(S_1+L_1^2/R)=O(S_1)\) since \(2\xi<4A-6<A\). Every two-fold wedge has size \(O(L_1S_1)\). For \(w_0\) in the subset and section centre \(c_H\), put \(e_r=(w_0^+-c_H)/r\). Then
\[
 \langle e_r,w^+-w_0^+\rangle=-|w^+-w_0^+|^2/(2r).
\]
Expanding a three-fold determinant along \(e_r\), the projected two-fold areas are bounded by \(O(L_1S_1)\). Thus the largest absolute determinant of three differences based at \(w_0\) is \(O(L_1^3 S_1/r)\), also for \(L_1>r\). A maximizing triple contains the convex hull in its translated parallelepiped with coefficients in \([-1,1]\) by Cramer's rule. F2 now gives
\[
 R^p\ll R^{o(1)}\big(1+R(L_1^3S_1/(rR^y))^{1/3}\big).
\]
Since \(p\ge P>0\), this implies (1). For the whole set (1) with \(u=\xi\) gives
\[
 g\ge4A-6-3\xi+3P-o(1)=(A-3\xi)/4-o(1).
\]
In particular \(\xi<A/3\) excludes every large set on \(r>R/2\) eventually. At \((A,\xi,D)=(15/8,2/3,10)\), \(s=5/8,\ \xi_D=65/96,\ A/3=5/8<\xi<\xi_D\).

[PROVED] Let \(\mathcal B\) be the product of origin-centred Euclidean discs in \(\Pi,\Pi^\perp\) and a second-place Euclidean ball. Take radius \(O(R^{y/2})\) in one first-place plane, \(O(R^{y/2-\gamma})\) in the other, and \(O(R^{y/2})\) at the second place, with \(\gamma\ge0\). Put \(V=\operatorname{span}_K(\mathcal B\cap\mathcal O^*)\). In a body containing a normal the bounds, allowing \(R^{o(1)}\) in the radii, are
\[
 \begin{array}{c|c|c}
 d=\dim_K V & \#\{\text{directions}\} & \# E\ \text{on one section, first projected diameter }D_1\\ \hline
 2 & \ll R^{2y-X+o(1)} & \ll R^{o(1)}(1+D_1 R^{1+X-y})\\
 4 & \ll R^{4y-2\gamma+o(1)} & 
 \end{array}                                                     \tag{2}
\]
where \(R^X=H_V\) is the saturated Plücker height of \(V\) in rank two, and normals in the bin have height \(R^{y+o(1)}\). Indeed right multiplication by \(k\) is orthogonal at both places, preserves the two planes and \(\mathcal O^*\) (its adjoint is right multiplication by \(-k\) on \(\mathcal O\)). Thus \(V\) is a \(K[k]\)-space and \(d\in\{2,4\}\). H1 balances each primitive normal. From \(d\) independent body vectors and their \(\sqrt2\)-multiples obtain \(2d\) real-independent vectors in a constant dilation. Their fundamental parallelepiped lies in a fixed multiple of the sectional body. In each coset of their lattice the translates at body points have disjoint interiors and lie in another fixed dilation. Multiplication by the index gives the sectional volume divided by the saturated covolume, up to a constant. The rank-four volume is \(O(R^{4y-2\gamma+o(1)})\). In rank two the two real sections have areas \(O(R^{y+o(1)})\) each. The saturated covolumes are respectively \(\asymp1,\asymp H_V\) by F5.

In rank two let \(\Lambda=P_V\mathcal O\). Its \(O\)-dual in \(V\) is \(V\cap\mathcal O^*\), so \(\operatorname{covol}\Lambda\asymp H_V^{-1}\) by trace duality. Since \(n\) is primitive, \(\langle n,\Lambda\rangle=\langle n,\mathcal O\rangle=O\) (a nonunit ideal generator would divide \(n\) in \(\mathcal O^*\)). Projection onto \(Kn\) has covolume \(2\sqrt2/h(n)\). Thus \(\Lambda\cap n^\perp=O\kappa\) with \(h(\kappa)\asymp R^{y-X+o(1)}\), the line formula G3(b). The projected points lie on a translate of this lattice. H3 with diameters \(D_1,O(R)\) gives \(O(1+D_1R/h(\kappa))\) values. Each fibre before projection is contained in a real affine two-plane, hence costs \(R^{o(1)}\) by E5.

[PROVED] Uniformly in \(x\) and in the selected families,
\[
 \sum_{J,H:\ r\le R/2}|E_{J,H}|\ll_C R^{A-\xi+P+o(1)} .       \tag{3}
\]
Orient \(\nu=n^+/|n^+|\) towards the section, \(\langle\nu,q\rangle=c=(1-R^{-2g})^{1/2}\ge\sqrt3/2\) for \(q=w^+/R\). Then \(|q-\nu|\le\sqrt2 R^{-g}\), \(|P_{\Pi^\perp}\nu|\ll R^{-\min(g,A)}\), and \(\alpha=|P_\Pi\nu|\ge c-O(e)\ge1/2\). With \(\theta_n=\arg P_\Pi\nu\),
\[
 |\alpha\cos(\theta-\theta_n)-c|\ll e(R^{-g}+e),\qquad
 \operatorname{dist}_{2\pi}(\theta,\theta_n)\ll R^{-g}.
\]
These follow by projection, \(|P_\Pi q|=1+O(e^2)\), and the lower bounds for the projected lengths. Split each interval at the extrema of its cosine. This makes \(O(1)\) pieces per pair. Again discard pieces of size \(\le R^P\). For the others write \(|E|=R^p\) and let \(\ell\) be the phase diameter. Bin \(g,y,p,u\) with mesh \((\log R)^{-1/2}\) wherever they occur. H3 on four coordinates gives \(p=O(1)\). There are \(R^{o(1)}\) bins. Use outer body radii, so that all endpoint errors below are \(o(1)\) in exponents.

For \(g\le A,\ \ell\le C_0e\) take \(u=0\). Otherwise for \(g\le A\) take \(\ell=R^{-A+u}\), with \(C_0\) large enough that \(u\ge0\). On a monotone half-period the absolute endpoint cosine difference is at least \(2\sin^2(\ell/2)\gg\ell^2\) and at most \(O(eR^{-g})\). Hence \(g\le A-2u+o(1)\). At an intermediate phase the sine is \(O(eR^{-g}/\ell)\). Variation on the arc adds \(O(\ell)\), absorbed by this same bound. Thus the arc is within \(O(R^{-g-u})\) of \(\theta_n\bmod\pi\). For \(u=0\) use the preceding distance estimate directly. Consequently the packet count per direction over all offsets is \(O(R^{B+o(1)})\), where
\[
 B=[A-g-u-\xi]_+,\qquad g+B\le A-2u+o(1),\qquad 2g-A+B\le A-4u+o(1).
\]
For \(B>0\) use \(u\le\xi+o(1)\). For \(B=0\) use \(g\le A-2u+o(1)\). In both cases add \(g-A\le-2u+o(1)\) for the second inequality. Each packet has at most \(O_C(1)\) selected pieces.

Use (2) with thin plane \(\Pi^\perp,\ \gamma=g\). In rank two, \(D_1\ll L_1\) yields \(p\le2-A+u+X-y+o(1)\) since \(p\ge P\). In rank four use (1) directly. Therefore
\[
 \begin{aligned}
 2y-X &\le g+h+4(u-p)+o(1),&
 p+B+2y-X &\le A+h+2\xi-3p+o(1),\\
 4y-2g &\le 2g-A+3h+12(u-p)+o(1),&
 p+B+4y-2g &\le A+3h+8\xi-11p+o(1).
 \end{aligned}                                                    \tag{4}
\]
For \(g\ge A\), the distance bound by \(R^{-g}\) allows \(O(1)\) packets per direction with \(\gamma=A\). The whole section has volume bound \(O(r^3)\) for the convex hull and \(D_1\ll r\). F2 and (2) give \(y\le6-3g-3p+o(1)\) and, in rank two, \(p\le2-g+X-y+o(1)\). Thus
\[
 \begin{aligned}
 p+2y-X&\le 8-4g-3p+o(1)\le A+h-3p+o(1),\\
 p+4y-2A&\le24-12g-2A-11p+o(1)\le A+3h-11p+o(1).
 \end{aligned}
\]
These satisfy the right sides of (4). At \(p=P\), both right sides in (4) equal \(A-\xi+P+o(1)\), since \(4P=h+3\xi\). They decrease for \(p\ge P\). Sum over bins.

[PROVED] Uniformly under the same hypotheses, including \(\xi\ge A/3\),
\[
 \sum_{J,H:\ r>R/2}|E_{J,H}|\ll_C R^{A-\xi+P+o(1)} .           \tag{5}
\]
Here \(0\le g<\log_R2\), so (1) gives \(y\le6-4A+3(u-p)+o(1)\). For \(\langle\nu,q\rangle=c\) and \(\alpha=|P_\Pi\nu|\), the cosine tolerance is \(O(e)\), with arbitrary \(\theta_n\) if \(\alpha=0\). Split at extrema and discard small pieces as above. Put \(u=0\) for \(\ell\le C_0 e\), \(u=\log_R(\ell R^A)\) otherwise, and
\[
 m=\min(u,-\log_R\alpha)\ (\alpha>0),\qquad m=u\ (\alpha=0).
\]
Bin \(m,u,p,y\) as above. If \(m=u\), there are \(O(R^{A-\xi})\) packets in total. If \(m<u\), monotonicity gives \(\ell^2\ll e/\alpha\) and, on the entire arc, \(|\sin(\theta-\theta_n)|\ll\ell+e/(\alpha\ell)\ll R^{-u+m}\). For all offsets the exponent of packets per normal is therefore at most
\[
 W=A-\xi-u+m+o(1),
\]
since \(u\le\xi+o(1)\) and \(2\xi<A\) absorb the additive one in the interval count. Apply (2) with thin plane \(\Pi\), thickness exponent \(m\), since \(\alpha\le R^{-m}\).

For \(d=2\), \(V^+_\mathbb R=\langle\nu,\nu k\rangle_\mathbb R\). The two projected basis vectors in \(\Pi\) are \(P_\Pi\nu,(P_\Pi\nu)k\), orthogonal of common length \(\alpha\). Thus \(|P_V v|=\alpha|v|\) for \(v\in\Pi\), also for \(\alpha=0\). The diameters in \(\Pi,\Pi^\perp\) are \(O(L_1),O(S_1)\), hence \(D_1\ll\alpha L_1+S_1\ll R^{1-A+u-m}\). It follows that
\[
 \begin{aligned}
 p&\le2-A+u-m+X-y+o(1),\\
 2y-X&\le h+4(u-p)-m+o(1),\\
 p+W+2y-X&\le A+h-\xi+3u-3p+o(1)
          \le A+h+2\xi-3p+o(1).
 \end{aligned}
\]
For \(d=4\),
\[
 \begin{aligned}
 4y-2m&\le -A+3h+12(u-p)-2m+o(1),\\
 p+W+4y-2m&\le3h-\xi+11u-m-11p+o(1)
          \le A+3h+8\xi-11p+o(1),
 \end{aligned}
\]
since \(11u-m\le11\xi+o(1)\le A+9\xi+o(1)\). Use \(p\ge P\) as in (4), and sum. Equations (3) and (5) cover the full radius range.
