[PROVED] Let \(a=2/5,\ 0<\eta<1/15,\ e=N^{-a}\). Use undoubled fixed-norm numerators, radii \(R,R'\asymp N^{1/4}\), and the cells \(F\) of the checked fourth-moment bound. Group consecutive \(F\)'s within each common interval into packets of \(\asymp N^\eta\) cells. For at most \(C\) subsets \(E\) per packet, each in an affine hyperplane, uniformly
\[
 \sum_J\sum_{E\subset J}|E|^p\ll_C N^{a-\eta+3p\eta/4+o(1)},\qquad p=1,2 .
 \tag{S1}
\]

*Proof.* Let \(n_F\) be the lift count in \(F\), \(f=p\eta/(4(4-p))\), \(H_J=\sum_{F\subset J,\ n_F\ge N^f}n_F\). By the given fourth moment and the power mean inequality,
\[
 \sum_J H_J^p\ll N^{(p-1)\eta}\sum_{n_F\ge N^f}n_F^p
 \le N^{(p-1)\eta-(4-p)f}\sum_F n_F^4
 \le N^{a-\eta+3p\eta/4+o(1)} .
\]
Removing these cells costs the same exponent since \((a_1+a_2)^p\le2^{p-1}(a_1^p+a_2^p)\). With \(O_C(1)\) pieces per packet, all pieces of size \(\le N^{3\eta/4}\) together cost \(O_C(N^{a-\eta+3p\eta/4})\). Every larger piece meets \(\gg N^{3\eta/4-f}\) cells. By E5 and the line-sphere intersection bound it spans a hyperplane. Its augmented coordinate rank over \(K\) equals the real rank, so take its primitive dual-order normal \(n\), \(h(n)=N^y\), \(y\ge0\) by H2. At the first place write its equation \(\nu\cdot(w/R)=c\) with \(|\nu|=1,\ c\ge0\), and put \(r/R=\sqrt{1-c^2}=N^{-g}\). A section with \(r=0\) costs one point.

For points in this section of phase diameter \(O(D)\), \(D=eN^h,\ 0\le h\le\eta\), first-place differences have diameter \(O(RD)\) and distance \(O(R(e+D^2))=O(Re)\) from the core tangent direction. Thus every two-fold wedge of differences is \(O(R^2De)\), also after projection to the section tangent plane at one point \(w_0\). With \(n_r=(w_0-cR\nu)/r\), the sphere equation gives
\[
 \langle n_r,w-w_0\rangle=-|w-w_0|^2/(2r).
\]
Expanding the three-fold wedge in the section direction space along \(n_r\) gives \(O(R^3D^3eN^g)\). A maximizing independent triple of differences based at \(w_0\) contains every difference in its signed parallelepiped by Cramer's rule, giving the same upper bound for the convex hull volume. Thus for a surviving piece of size \(N^z>N^{3\eta/4}\), F2 implies
\[
 N^z\ll N^{o(1)}\{1+R'(R^3D^3eN^{g-y})^{1/3}\},
 \qquad y\le g-\tfrac1{10}+3(h-z)+o(1).
 \tag{S2}
\]
Here \((RR')^3D^3e\asymp N^{-1/10+3h}\). At \(h=\eta\), \(g\ge1/10-3\eta/4-o(1)>0\), hence \(r<R/2\). If \(g\ge a\), the diameter \(2r\ll Re\) puts all phases in \(O(1)\) cells since the core projection has length \(\asymp R\), whereas \(3\eta/4-f\ge\eta/2>0\).

For \(0<g<a\) set \(\alpha=|P_\Pi\nu|,\ d=\alpha-c,\ \theta_\nu=\arg P_\Pi\nu\). F4 with \(\delta'/R\ll e^2+eN^{-g}\ll eN^{-g}\) gives
\[
 \alpha\asymp1,\quad -O(eN^{-g})\le d\le N^{-2g},\qquad
 |\alpha\cos(\theta-\theta_\nu)-c|\ll eN^{-g}.
\]
For \(d\le C_0 eN^{-g}\) take \(w_*=(a-g)/2\). Then \(1-\cos(\theta-\theta_\nu)\ll eN^{-g}\). Otherwise, for \(C_0\) large, \(1-\cos(\theta-\theta_\nu)\asymp d\), so on both solution arcs the absolute derivative is \(\gg\sqrt d\). Take \(w_*=-g-\frac12\log_N d\). In both cases
\[
 w_*\le(a-g)/2+o(1),\quad
 |\theta-\theta_\nu|_{\mathbb R/2\pi\mathbb Z}\ll N^{-g-w_*},\quad
 \text{at most two arcs of lengths }O(eN^{w_*}).
\]
Split at the arcs. Discard pieces of size \(\le N^{3\eta/4}\) as above. Each remaining piece of size \(N^z\) meets \(\gg N^{z-f}\) cells, hence \(w_*\ge z-f-o(1)>0\). Apply (S2) with \(h=\min(w_*,\eta)\). Partition \(y,g,z,w_*\) into intervals of width \(1/\sqrt{\log N}\). They are bounded by (S2), \(0<g<a\), the arc bound and the fourth moment. In each layer take endpoint slack \(o(1)\) in all exponents. For a fixed normal direction there are at most two signed central phases, independent of offset. The packets have lengths \(\asymp eN^\eta\) and disjoint interiors, so each direction contributes at most \(O_C(N^{W+o(1)})\) pieces, where
\[
 W=[a-g-w_*-\eta]_+,\qquad
 g+W=\max(g,a-w_*-\eta)\le a-w_*-h+o(1).
 \tag{S3}
\]
The count concerns packets, with the prescribed \(O_C(1)\) choices in each.

By H1 and the body estimate of F5, the balanced normals are in a centrally symmetric convex body \(K_0\) with first radii \(O(N^{y/2+o(1)})\) along \(\Pi\), \(O(N^{y/2-g+o(1)})\) along \(\Pi^\perp\), and second radius \(O(N^{y/2+o(1)})\). Take round subspace balls and the upper endpoint radii. Indeed \(w/R=c\nu+\xi,\ |\xi|=N^{-g}\), so \(|P_{\Pi^\perp}\nu|\ll e+N^{-g}\). Right multiplication by \(k\) preserves both subspaces, the body and the dual order. Since \(k^2=-1\) and \(K\) is real, the \(K\)-span has even rank by D0.2. In a nonempty normal layer the rank is two or four.

For rank \(b\) take \(b\) independent body vectors and their \(\sqrt2\)-multiples. The \(b\) vectors are independent separately at each place, so for the \(2b\) embedded vectors a dependence would give \(a_j+\sqrt2 b_j=a_j-\sqrt2 b_j=0\) for each pair. The fundamental parallelepiped of the generated sublattice is in a constant dilation of \(K_0\). In each coset its disjoint translates at body points fit into another fixed dilation. Summation over the index divides sectional volume by the saturated covolume. In rank four these are \(O(N^{4y-2g+o(1)})\) and \(\asymp1\). In rank two, with \(N^X\) the saturated height of the plane \(V\), they are \(O(N^{2y+o(1)})\) and \(\asymp N^X\), by the two-place wedge covolume in F5. Thus the normal counts are bounded respectively by \(N^{4y-2g+o(1)}\) and \(N^{2y-X+o(1)}\), including the boundary between ranks.

In rank two project the numerators onto \(V\). For each offset the projected points lie on the affine line of G3(b) with difference lattice \(O\kappa,\ h(\kappa)\asymp N^{y-X}\). Orthogonal projection at each place restricts the two diameters to \(O(RD),O(R')\). By H3 the number of images is \(O(1+RR'D/h(\kappa))\), and E5 bounds each plane fibre. Consequently
\[
 N^z\le N^{o(1)}(1+N^{1/10+h+X-y}),\qquad
 2y-X\le y+1/10+h-z+o(1)\le g+4(h-z)+o(1).
\]
In rank four,
\[
 4y-2g\le 2g-a+12(h-z)+o(1)
        \le g-2w_*+12(h-z)+o(1).
\]
Add \(W+pz\) using (S3). Since \(w_*\ge h,\ h\le\eta,\ z>3\eta/4\), the two exponents are bounded by
\[
 \begin{array}{ll}
 a-w_*+3h-(4-p)z&\le a+2\eta-(4-p)3\eta/4,\\
 a-3w_*+11h-(12-p)z&\le a+8\eta-(12-p)3\eta/4.
 \end{array}
\]
Each right side equals \(a-\eta+3p\eta/4\). The \(N^{o(1)}\) layers preserve the bound. \(\square\)
