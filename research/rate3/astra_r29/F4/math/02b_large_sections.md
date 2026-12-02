[PROVED] In the notation of `02_sections.md`, let
\[
 3/2<A<2,\qquad 0<\xi<2A-3,\qquad h=8-5A,\qquad s=h+3\xi>0,
 \qquad P=s/4.
\]
The hyperplanes with section radius \(r>R/2\) satisfy
\[
 \sum_J\sum_{\substack{H\in\mathcal H_J\\r(H)>R/2}}|E_{J,H}|
 \ll_C R^{A-\xi+P+o(1)} .
\]

*Proof.* Put \(q=\sigma_1w/R\), \(e\asymp R^{-A}\). There are \(O_C(R^{A-\xi})\) selected pairs. Discard sets of size at most \(R^P\), at total cost \(O_C(R^{A-\xi+P})\). Each other set spans its hyperplane by E5 and has primitive normal of height \(R^y\), \(0\le y\le6+o(1)\). At the first embedding write its equation on the unit sphere as \(\langle\nu,q\rangle=c\), \(|\nu|=1\). Let \(\alpha=|P_\Pi\nu|\in[0,1]\). If \(\alpha>0\), let \(\theta_n=\arg(P_\Pi\nu)\), otherwise choose \(\theta_n\) arbitrarily. By the Hopf identity \(|P_{\Pi^\perp}q|\ll e\), hence
\[
  |\alpha\cos(\theta-\theta_n)-c|\ll e .
\]
Split each phase packet at the extrema of this cosine, making \(O(1)\) pieces. Discard pieces of size at most \(R^P\) at the same total cost. For a remaining piece write \(R^p\) for its size and \(\ell\) for its phase diameter. If \(\ell\le C_0e\) put \(u=0\), and otherwise put \(u=\log_R(\ell R^A)\), with \(C_0\) fixed sufficiently large. Thus \(0\le u\le\xi+o(1)\). Define
\[
 m=\min\{u,-\log_R\alpha\}\quad(\alpha>0),\qquad m=u\quad(\alpha=0).
\]
Bin \((u,m,p,y)\) with mesh \((\log R)^{-1/2}\). H3 bounds \(p=O(1)\), so there are \(R^{o(1)}\) bins.

For \(m=u\) use the total packet count \(O(R^{A-\xi})\) per normal direction, including all short pieces and \(\alpha=0\). For \(m<u\) one has \(\ell=R^{-A+u}\), \(\alpha=R^{-m}\). The endpoint difference of the monotone cosine has magnitude at least \(2\sin^2(\ell/2)\gg\ell^2\), and at most \(O(e/\alpha)\). At an intermediate phase the mean value theorem gives \(|\sin(\theta-\theta_n)|\ll e/(\alpha\ell)\). On the full arc,
\[
 |\sin(\theta-\theta_n)|\ll \ell+e/(\alpha\ell)\ll e/(\alpha\ell)
 \ll R^{-u+m}.
\]
Modulo \(\pi\), all such phases are within \(O(R^{-u+m})\) of \(\theta_n\). In both cases, allowing all offsets and the bin widths, the number of packets per normal direction is at most \(R^{W+o(1)}\), where
\[
 W=A-\xi-u+m\ge-o(1)
\]
since \(2\xi< A\) by \(A<2\) and \(\xi<2A-3\). In each packet at most \(O_C(1)\) pieces occur in total.

Take balanced representatives of the primitive normals as in H1. In the bin they belong to the two-place body with first-place radii \(O(R^{y/2+o(1)})\) parallel to \(\Pi^\perp\), \(O(R^{y/2-m+o(1)})\) parallel to \(\Pi\), and conjugate radius \(O(R^{y/2+o(1)})\). Use outer endpoint radii throughout the bin. Right multiplication by \(k\) preserves this body and \(\mathcal O^*\). The \(K\)-span \(V\) of its lattice points has dimension two or four in an occupied bin since \(k^2=-1\). In dimension four the number is \(\ll R^{4y-2m+o(1)}\), and in dimension two it is \(\ll R^{2y-X+o(1)}\), for \(R^X\) the saturated height of \(V\). Indeed, in dimension \(d\) take \(d\) independent body vectors and their \(\sqrt2\)-multiples. Their sublattice has a fundamental parallelepiped in a fixed dilation of the body. Packing its translates per coset and multiplying by its index gives the sectional volume divided by the covolume of the saturated lattice, up to a constant. The rank-four volume has exponent \(4y-2m\), and the rank-two sectional volume is at most \(O(R^{2y+o(1)})\). The respective covolumes are \(\asymp1\) and \(\asymp R^X\) by F5.

Put \(L=R^{1-A+u}\), \(S=R^{1-A}\). First-place differences have size \(O(L)\) and component in \(\Pi^\perp\) of size \(O(S)\). Their components perpendicular to the midpoint core tangent are \(O(S+L^2/R)=O(S)\). Formula (1) of `02_sections.md` with \(g=\log_R(R/r)=O(1/\log R)\) gives
\[
 y\le 6-4A+3(u-p)+o(1).
\]
Its proof uses only \(2\xi<A\), the section sagitta, and F2.

In dimension two, \(\sigma_1 V\) spans the real plane of the orthonormal pair \((\nu,\nu k)\). Orthogonality of right multiplication by \(k\) and invariance of \(\Pi,\Pi^\perp\) give \(P_\Pi(\nu k)=(P_\Pi\nu)k\). The projected pair in \(\Pi\) is orthogonal with both lengths \(\alpha\). Thus the orthogonal projection to this real plane sends each \(v\in\Pi\) to a vector of length \(\alpha|v|\), also when \(\alpha=0\). The first-place projected diameter of the piece is \(O(\alpha L+S)=O(R^{1-A+u-m})\), and its conjugate diameter is \(O(R)\). G3(b) on the global projected order, H3 on the line of generator height \(\asymp R^{y-X}\), and E5 on its circle fibres give
\[
 p\le 2-A+u-m+X-y+o(1),\qquad
 2y-X\le h+4(u-p)-m+o(1).
\]
The mass exponent of the bin in dimension two is therefore at most
\[
 p+W+2y-X\le A+h-\xi+3u-3p+o(1)
              \le A+h+2\xi-3p+o(1).
\]
In dimension four \(4y-2m\le -A+3h+12(u-p)-2m+o(1)\). Thus its mass exponent is at most
\[
 p+W+4y-2m
 \le 3h-\xi+11u-m-11p+o(1)
 \le A+3h+8\xi-11p+o(1)
\]
by \(2\xi<A\). At \(p\ge P=(h+3\xi)/4\) both bounds are at most \(A-\xi+P+o(1)\). Summing the bins and discarded pieces proves the inequality. \(\square\)
