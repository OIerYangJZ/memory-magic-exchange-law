[PROVED] Let \(K=\mathbb Q(\sqrt2)\), \(N=2^t\), \(a=2/5\), \(e=N^{-a}\), \(0<\eta<2/15\). Let \(\mathcal W_x\) be the signed fixed-norm quaternion numerators over a chordal \(e\)-cap, of radii \(R,R'\asymp N^{1/4}\). Let \(\Pi\) be its Hopf core plane and \(\theta=\arg P_\Pi w\). Partition the phase circle into intervals \(J\) of lengths \(\asymp eN^\eta\). For any list \(\mathcal H_J\) of at most \(C\) real affine hyperplanes, uniformly in \(x\) and the lists,
\[
 \sum_J\sum_{H\in\mathcal H_J}\#\{w\in\mathcal W_x:\theta(w)\in J,\ w\in H\}
 \ll_C N^{a-\eta/4+o(1)} .
 \tag{1}
\]

*Proof.* Write \(E\) for each point set counted in (1). Boundedly many pieces per \(J\) of size at most \(N^{3\eta/4}\) cost \(O_C(N^{a-\eta/4})\). Any larger piece spans \(H\) by E5. Its integral differences after doubling determine \(H\) over \(K\), with primitive normal \(n\) in the dual order. Put \(h(n)=|n||n'|=N^y\), \(y\ge-o(1)\) by (H2). In unit coordinates orient \(H\) as \(\nu\cdot(w/R)=c\ge0\), \(|\nu|=1\), and put \(r=R\sqrt{1-c^2}=RN^{-g}\). A zero-radius section costs one point.

Let \(Z\subseteq E\) have size \(N^z>N^{3\eta/4}\) in an interval of length \(O(D)\), \(D=eN^u\), \(0\le u\le\eta\). The first-place differences have length \(O(RD)\) and distance \(O(Re)\) from the core tangent line at the midpoint, since \(D^2\ll e\). Their two-fold wedges have length \(O(R^2De)\), also after orthogonal projection. From a base point of \(Z\), the component of a difference \(v\) along the section radius has magnitude \(|v|^2/(2r)\). Expanding along that radius bounds the determinant of any three differences by \(O(R^3D^3eN^g)\). A triple of maximal absolute determinant contains all differences in a constant dilation of its parallelepiped, by Cramer's rule. Thus the three-volume of the convex hull satisfies the same bound. F2 gives
\[
 N^z\le N^{o(1)}\big(1+O(R'(R^3D^3eN^{g-y})^{1/3})\big),
 \qquad y\le g-\tfrac1{10}+3(u-z)+o(1).
 \tag{2}
\]
With \(u=\eta\), this gives \(g\ge1/10-3\eta/4-o(1)>0\). In particular \(|w/R-\nu|\ll N^{-g}\).

Split the phase interval at the extrema of the cosine relative to \(\theta_n=\arg P_\Pi\nu\). This argument exists since \(P_{\Pi^\perp}(w/R)=O(e)\) and \(N^{-g}=o(1)\). Pieces of phase diameter at most \(C_1e\), with \(C_1\) fixed, meet \(O_{C_1}(1)\) critical phase cells \(F\) per piece. Each \(F\) meets \(O(1)\) packets. Writing \(a_F\) for the fine-cell counts, Hölder and the checked fourth moment give these pieces total mass
\[
 \ll_{C,C_1} (N^{a-\eta})^{3/4}\Big(\sum_F a_F^4\Big)^{1/4}
 \le N^{a-3\eta/4+o(1)} .
\]
Discard small pieces as above. On a remaining piece write \(\ell=eN^u>C_1e\) for the phase diameter, allowing \(u\le\eta+O(1/\log N)\). Since \(|P_\Pi(w/R)|=1+O(e^2)\), the section diameter yields \(\ell\ll N^{-g}\). Hence \(e\ll N^{-g}\) and \(|P_{\Pi^\perp}\nu|\ll N^{-g}\). For \(\alpha=|P_\Pi\nu|=1-o(1)\), the equation of the section implies
\[
 |\alpha\cos(\theta-\theta_n)-c|\ll eN^{-g}.
\]
On the monotone interval between the extreme phases, the endpoint cosine difference is at least \(1-\cos\ell\gg\ell^2\). At some intermediate phase the absolute sine is \(O(eN^{-g}/\ell)\). Therefore
\[
 g\le a-2u+o(1),\qquad
 \operatorname{dist}(\theta-\theta_n,\pi\mathbb Z)\ll
 \ell+eN^{-g}/\ell\ll N^{-g-u}.
 \tag{3}
\]
Group \(z,g,y,u\) into bins of width \((\log N)^{-1/2}\). Equation (2) applies to the piece. Equations (2), (3), \(y\ge-o(1)\) and \(\#\mathcal W_x\ll N\) bound the parameters. There are \(N^{o(1)}\) bins. For a fixed normal direction the number of packets in a bin is \(O(N^{b+o(1)})\), \(b=[a-g-u-\eta]_+\), by (3), including all offsets.

Balance the primitive normals by units. In each bin they lie in a symmetric product body of first-place radii \(O(N^{y/2+o(1)})\) in \(\Pi\), \(O(N^{y/2-g+o(1)})\) in \(\Pi^\perp\), and second-place radius \(O(N^{y/2+o(1)})\), enlarged over the bin. The body and the dual order are invariant under right multiplication by \(\mathbf k\), whose square is \(-1\). Its lattice points thus have even \(K\)-rank \(d\). In positive rank \(d\), \(d\) independent body vectors and their \(\sqrt2\)-multiples generate a sublattice whose fundamental parallelepiped lies in a fixed dilation of the body. Packing translates in each coset bounds the count by a constant times the sectional volume divided by the saturated covolume.

For \(d=4\), the resulting bound is \(N^{4y-2g+o(1)}\). For \(d=2\), let \(N^X\) be the saturated Plücker height of the span \(V\). Its covolume is \(\asymp N^X\) by F5, giving \(N^{2y-X+o(1)}\) possible normals. For a piece in a section with such a normal, G3(b) projects its points onto an affine line in \(V\) with lattice generator height \(\asymp N^{y-X}\). The projected diameters are \(O(RD)\) and \(O(R')\) in the two embeddings. The norm spacing (H3) on the line and the circle count E5 on its fibres give
\[
 N^z\le N^{o(1)}(1+O(RR'DN^{X-y})),\qquad
 2y-X\le y+\tfrac1{10}+u-z+o(1)\le g+4(u-z)+o(1).
 \tag{4}
\]
For \(d=4\), (2) yields \(4y-2g\le 2g-a+12(u-z)+o(1)\).
Since \(u\le\eta+o(1)\) and \(g\le a-2u+o(1)\), we have \(g+b\le a-2u+o(1)\), \(2g-a+b\le a-4u+o(1)\). Multiplication by the packet count and the mass per normal per packet bounds the logarithmic mass exponents by
\[
 \begin{array}{ll}
 d=2:&g+4(u-z)+b+z\le a+2\eta-3z+o(1),\\
 d=4:&2g-a+12(u-z)+b+z\le a+8\eta-11z+o(1).
 \end{array}
\]
Both are at most \(a-\eta/4+o(1)\) for \(z>3\eta/4\). Summing the bins proves (1). \(\square\)
