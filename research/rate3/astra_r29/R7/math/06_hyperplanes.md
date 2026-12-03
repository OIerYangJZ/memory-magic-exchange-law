[PROVED] For \(0<\eta<2/15,\ |J|\asymp eN^\eta\) in a phase partition and lists of \(\le C\) real affine hyperplanes per interval,
\[
 \sum_J\sum_{H\in\mathcal H_J}\#\{w\in\mathcal W_x:\arg P_\Pi w\in J,\ w\in H\}
 \ll_C N^{2/5-\eta/4+o(1)}.                                         \tag{13}
\]
Here \(\mathcal W_x\) is the signed shell before doubling, \(R,R'\asymp N^{1/4}\) its radii and \(\Pi\) its Hopf core plane.

*Proof.* Put \(a=2/5\). A bounded number of subsets per interval of size \(\le N^{3\eta/4}\) costs \(O_C(N^{a-\eta/4})\). Every larger hyperplane piece spans its hyperplane by E5. Take its primitive dual-order normal \(n\), oriented with \(\nu\cdot(w/R)=c\ge0,\ \nu=n/|n|\). Write \(h(n)=|n|\,|n'|=N^y,\ y\ge-o(1)\) by (H2), \(r=R\sqrt{1-c^2}=RN^{-g}\). If \(r=0\) there is at most one point.

For a subset of \(N^z>N^{3\eta/4}\) points in a phase interval of length \(O(D)\), \(D=eN^\xi,\ 0\le\xi\le\eta+O(1/\log N)\), its differences from a base point have length \(O(RD)\) and projection perpendicular to the midpoint tangent of size \(O(Re)\), since \(D^2\ll e\). Every two-wedge, also after orthogonal projection, is \(O(R^2De)\). In the section the component in the base radius direction is \(-|w-w_0|^2/(2r)\). Expansion in this direction bounds the volume of a difference triple by \(O(R^4D^3e/r)\). A maximal such triple bounds the convex hull volume by the same order by Cramer's rule. Hence F2 gives
\[
 N^z\le N^{o(1)}(1+O(R'R D e^{1/3}N^{(g-y)/3})),\qquad
 y\le g-\tfrac1{10}+3(\xi-z)+o(1).                                 \tag{14}
\]
First take \(\xi=\eta\), so \(g\ge1/10-3\eta/4-o(1)>0\) and \(|w/R-\nu|=\sqrt{2(1-c)}\ll N^{-g}\). In particular \(P_\Pi\nu\ne0\).

Split \(J\) at the extrema of the cosine relative to \(\theta_n=\arg P_\Pi\nu\). Pieces of phase diameter \(O(e)\) meet \(O(1)\) of the fourth-moment cells \(F\) of sizes \(\asymp e\), and each cell meets \(O(1)\) packets. With the bounded multiplicity from the lists, Hölder and the given fourth moment give their total
\[
 \ll_C N^{3(a-\eta)/4}\Big(\sum_F a_F^4\Big)^{1/4}
 \le N^{a-3\eta/4+o(1)} .
\]
Remove the small-mass pieces as above. For a remaining piece let its extreme phases be at distance \(\ell=eN^\xi>C_1e\) with \(C_1\) fixed and positive. The core projection length is \(1+O(e^2)\). The two points have distance \(O(N^{-g})\) in unit coordinates, so \(\ell\ll N^{-g}\) and \(|P_{\Pi^\perp}\nu|\ll e+N^{-g}\ll N^{-g}\). With \(\alpha=|P_\Pi\nu|=1-o(1)\), every sampled phase satisfies
\[
 |\alpha\cos(\theta-\theta_n)-c|\ll e^2+eN^{-g}\ll eN^{-g}.
\]
On the monotone interval the two endpoint cosines differ by at least \(1-\cos\ell\gg\ell^2\). The mean value theorem gives an intermediate sine of size \(O(eN^{-g}/\ell)\). Therefore
\[
 g\le a-2\xi+O(1/\log N),\qquad
 {\rm dist}(\theta-\theta_n,\pi\mathbb Z)\ll\ell+eN^{-g}/\ell\ll N^{-g-\xi}.
\]
Bin \(y,g,\xi,z\) with width \(1/\sqrt{\log N}\). By (14), the phase bounds and polynomial shell size, there are \(N^{o(1)}\) bins. For a fixed normal the number of intervals met in one bin, over all offsets, is
\[
 O(N^{b'+o(1)}),\qquad b'=(a-g-\xi-\eta)_+ .
\]
At most \(O(C)\) pieces in each can count that normal.

By (H1) balance the normals by units. They lie in a symmetric product body of first-place radii \(O(N^{y/2+o(1)})\) on \(\Pi\), \(O(N^{y/2-g+o(1)})\) on \(\Pi^\perp\), and second-place radius \(O(N^{y/2+o(1)})\). Right multiplication by \(\mathbf k\) preserves the core and its orthogonal complement, the body, and the dual order (by adjoint multiplication in the order). Its square is \(-1\), so the \(K\)-span has even dimension \(d'=0,2,4\). For positive rank choose \(d'\) independent body vectors and their \(\sqrt2\)-multiples. Their lattice parallelepiped fits in a fixed dilation of the body. Counting translates per coset of this sublattice in the saturated lattice bounds the number of vectors by a constant times the sectional volume divided by the saturated covolume.

For \(d'=4\) this is \(N^{4y-2g+o(1)}\). For \(d'=2\), let \(N^X\) be the saturated Plücker height. The covolume is \(\asymp N^X\) by F5 and the sectional volume is \(O(N^{2y+o(1)})\). The projected values on the normal span lie on an affine line whose lattice generator has height \(\asymp N^{y-X}\) by G3(b). The two-place diameters are \(O(RD),O(R')\). By (H3) and E5 on its plane fibres,
\[
 N^z\le N^{o(1)}(1+O(RR'DN^{X-y})),\qquad
 2y-X\le y+1/10+\xi-z+o(1)\le g+4(\xi-z)+o(1).
\]
For \(d'=4\), (14) gives \(4y-2g\le2g-a+12(\xi-z)+o(1)\). From \(g\le a-2\xi+o(1)\), \(\xi\le\eta+o(1)\), one has \(g+b'\le a-2\xi+o(1)\) in both branches of \(b'\). Hence \(2g-a+b'\le a-4\xi+o(1)\). Multiplying by the packets per normal and the points per piece gives the bin exponents
\[
 \begin{array}{c|c|c}
 d'&\log_N({\rm mass})\ \text{at most, up to }o(1)&z\ge3\eta/4\\ \hline
 2 &a+2\eta-3z &\le a-\eta/4\\
 4 &a+8\eta-11z&\le a-\eta/4 .
 \end{array}
\]
Rank zero contributes zero. Summation proves (13). \(\square\)
