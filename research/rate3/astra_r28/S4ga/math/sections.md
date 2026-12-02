[PROVED] Let \(K=\mathbb Q(\sqrt2)\), \(N=2^t\), \(R=\sqrt{\sigma_1(n_t)}\asymp N^{1/4}\), \(a=8/5\), \(e=N^{-2/5}\asymp R^{-a}\), \(0<\xi\le1/5\). Let \(\mathscr W_x\subset\mathcal O\) be the signed fixed-norm numerators above the \(e\)-cap at \(x\), with conjugate radius \(\asymp R\), and let \(\theta\) denote the argument of the projection onto the Hopf core plane \(\Pi\). Partition the phase circle into intervals \(J\) of lengths \(\asymp R^{-a+\xi}\). Choose at most \(C=O(1)\) real affine hyperplanes per interval. Then, uniformly in \(x\) and the choices,
\[
 \sum_J\sum_{H\ {\rm chosen\ in}\ J}
 \#\{w\in\mathscr W_x:\theta(w)\in J,\ \sigma_1w\in H\}
 \ll_C R^{a-\xi/4+o(1)} .
\]

*Proof.* Write \(E=E_{J,H}\) for a summand's point set. Sets of size \(\le R^{3\xi/4}\) contribute \(O(R^{a-\xi/4})\). By the fixed-norm circle bound E5 of Appendix E, any remaining set spans its hyperplane. Its integral differences give a primitive normal \(n\in\mathcal O^*\), unique up to units. Let \(r=R^{1-g}\) be the section radius, \(R^y=|n||n^\bullet|\) its height. Then \(0\le y\le6+o(1)\) by H2 and the triple wedge of the differences.

For a subset in an arc of length \(\ll R^{-a+u}\), \(0\le u\le\xi+o(1)\), set \(L=R^{1-a+u}\), \(S=R^{1-a}\). Its first-embedding differences have length \(O(L)\) and distance \(O(S)\) from the core tangent line at the midpoint since \(L^2/R\ll S\). Every two-fold wedge has norm \(O(LS)\). Fix one point \(w_0\) and take the radial unit vector of the section there. The radial component of each difference \(d=w-w_0\) is \(-|d|^2/(2r)\). Expanding each three-fold determinant within the hyperplane along the radial coordinate therefore bounds its magnitude by \(O(L^3 S/r)\). The same bound holds for the convex hull volume, by taking a triple of differences of maximal determinant and enclosing all differences in its centred parallelepiped. F2 of Appendix F gives, for a subset of size \(R^p\), \(p\ge3\xi/4\),
\[
 R^p\ll R^{o(1)}\{1+R(L^3S/(rR^y))^{1/3}\},
 \qquad y\le g-2/5+3(u-p)+o(1).                                      \tag{1}
\]
In particular, applied to \(E\) with \(u=\xi+o(1)\), this gives \(g\ge2/5-3\xi/4-o(1)>0\).

Orient \(n\) so that the unit-coordinate hyperplane equation is \(\langle\nu,q\rangle=c\ge0\), where \(q=\sigma_1w/R\), \(\nu=\sigma_1n/|\sigma_1n|\) up to sign, and \(c^2=1-R^{-2g}\). Thus \(|q-\nu|\ll R^{-g}\). Write \(\alpha=|P_\Pi\nu|\) and let \(\theta_n\) denote the phase of \(P_\Pi\nu\). Since \(|P_{\Pi^\perp}q|\ll e\), one has \(|P_{\Pi^\perp}\nu|\ll R^{-g}+e\), \(\alpha=1-o(1)\), and
\[
 |\alpha\cos(\theta-\theta_n)-c|\ll e(R^{-g}+e).                     \tag{2}
\]
Split \(E\) at the extrema of this cosine into \(O(1)\) subsets per \((J,H)\). Those of size \(\le R^{3\xi/4}\) again contribute \(O(R^{a-\xi/4})\). Those with phase diameter \(\ell\le C_1e\), for any fixed \(C_1\), meet \(O(1)\) fine phase cells \(F\) per subset. The cells have lengths \(\asymp e\); each meets \(O(1)\) packets. By the verified fourth moment of 26Y,
\[
 \sum_{\ell\le C_1e}|E_{\rm sub}|
 \ll_C (R^{a-\xi})^{3/4}
       \left(\sum_F a_F^4\right)^{1/4}
 \le R^{a-3\xi/4+o(1)}.                                             \tag{3}
\]

For every remaining subset put \(\ell=R^{-a+u}\), \(|E_{\rm sub}|=R^p\). The phase is Lipschitz in \(q\) on a single packet since \(|P_\Pi q|\ge1/2\); hence \(\ell\ll R^{-g}\) by the section diameter. Choosing \(C_1\) large gives \(e\ll R^{-g}\). On a monotonicity arc of length \(\ell\) the endpoint cosine difference has magnitude at least \(2\sin^2(\ell/2)\gg\ell^2\). Equation (2) at the two extreme phases yields \(\ell^2\ll eR^{-g}\), i.e.
\[
 g\le a-2u+o(1).
\]
At an intermediate phase the absolute sine is \(O(eR^{-g}/\ell)\) by the mean value theorem. Every phase in this subset is within \(O(\ell+eR^{-g}/\ell)=O(R^{-g-u})\) of \(\theta_n\) modulo \(\pi\). Therefore for each normal direction the number of packets of this class, allowing all hyperplane offsets, is at most
\[
 R^{[a-g-u-\xi]_++o(1)},\qquad [z]_+=\max(z,0).                    \tag{4}
\]
Here and below group \(g,y,u,p\) into bins of width \((\log R)^{-1/2}\), absorbing widths into \(o(1)\). All parameters are bounded: \(g\le a+o(1)\), \(p\le a+o(1)\) by the fourth moment, \(u\in[0,\xi]+o(1)\). There are \(R^{o(1)}\) bins.

Balance each normal by a unit so both lengths are \(O(R^{y/2+o(1)})\). Its first component transverse to \(\Pi\) has length \(O(R^{y/2-g+o(1)})\). Let \(\mathcal B\) be the product body with these two orthogonal first-place bounds (parallel bound \(R^{y/2+o(1)}\)) and second-place radius \(R^{y/2+o(1)}\), enlarged over the bin. Right multiplication by the Hopf axis \(k\) preserves \(\mathcal B,\mathcal O^*\) and squares to \(-1\), so \(d=\dim_K\operatorname{span}_K(\mathcal B\cap\mathcal O^*)\) is \(2\) or \(4\) on a nonempty bin. In this span the count is \(O(1)\) times the sectional volume divided by the saturated lattice covolume: \(d\) independent body vectors and their \(\sqrt2\)-multiples generate a sublattice with fundamental parallelepiped in \(O(1)\mathcal B\). Pack the translates in each coset and multiply by the index. In rank four the count is \(\ll R^{2g-a+12(u-p)+o(1)}\), since the volume exponent is \(4y-2g\) and (1) holds.

In rank two let \(R^X\) be the saturated Plücker height of the \(K\)-plane \(V\). Its sectional covolume is \(\asymp R^X\) by the wedge formula of F5, and its sectional volume is \(O(R^{2y+o(1)})\). For any represented subset, projection onto \(V\) puts its points on an affine \(K\)-line. By the lattice identity of G3(b) of Appendix G the line generator has height \(\asymp R^{y-X}\). The projected diameters are \(O(L),O(R)\) in the two places. H3 and E5 bound the number of line parameters and their fibre sizes, respectively, giving
\[
 R^p\le R^{o(1)}(1+LR\,R^{X-y}),\qquad
 2y-X\le y+2-a+u-p+o(1)\le g+4(u-p)+o(1).                          \tag{5}
\]
This uses the projection of the full global order and its saturated lattice in \(V\).

Put \(b=[a-g-u-\xi]_+\). Since \(u\le\xi+o(1)\) and \(g\le a-2u+o(1)\),
\[
 g+b\le a-2u+o(1),\qquad 2g-a+b\le a-4u+o(1).
\]
Equations (4),(5) and the rank-four count bound each bin's mass, up to \(R^{o(1)}\), by
\[
 \begin{cases}
 R^{p+g+4(u-p)+b}\le R^{a+2\xi-3p+o(1)}, &d=2,\\
 R^{p+2g-a+12(u-p)+b}\le R^{a+8\xi-11p+o(1)}, &d=4 .
 \end{cases}
\]
For \(p\ge3\xi/4\) both exponents are at most \(a-\xi/4+o(1)\). Summing and applying (3) proves the bound. \(\square\)
