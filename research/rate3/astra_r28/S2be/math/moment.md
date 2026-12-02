[PROVED] Let \(S=\mathbb Z[\sqrt2]\), \(F=\mathbb Q(\sqrt2)\), \(a=2/5\), \(n\in S\) totally positive, \(V=|\mathrm N n|\), \(R_j=2\sqrt{\sigma_j n}\asymp V^{1/4}\), \(e=V^{-a}\), and \(C\ge1\) fixed. Put
\[
 Z\in\{Z\in S^4:Z\cdot Z=4n\},\qquad q=\sigma_1Z/R_1,\qquad q'=\sigma_2Z/R_2,\qquad
 \pi(q)=qk\bar q,\quad k=ij .
\]
For \(x=gk\bar g,\ |g|=1\), let \(\Pi=g\operatorname{span}_{\mathbb R}(1,k)\), and let \(\theta(q)\) be the phase of \(P_\Pi q\) in the frame \((g,gk)\). Partition the phase circle into intervals \(I\) of lengths \(\asymp e\), with fixed comparison constants. For each \(I\) let
\[
 a_I=\#\{Z:|\pi(q)-x|\le Ce,\ \theta(q)\in I\}.
\]
Then, uniformly in \(x,n\) and the partition,
\[
                         \sum_I a_I^4\le V^{a+o(1)} .                  \tag{1}
\]

*Proof.* Put \(v=(\log V)^{-1/2}\). Since \(|P_{\Pi^\perp}q|=|\pi(q)-x|/2\), write
\[
 q=(1-|p|^2)^{1/2}g\exp(k\theta)+p,\qquad p\in\Pi^\perp,\quad |p|\le Ce/2 .
\]
Subdivide each \(I\) into intervals of width \(\asymp eV^{-v}\), and subdivide the transverse disc by squares of side \(eV^{-2v}\). Let \(b_D\) be the occupancies of the resulting boxes \(D\). Then
\[
 \#D\ll V^{a+5v},\qquad
 \#\{D:D\subset I\times\Pi^\perp\}\ll V^{5v},\qquad
 \sum_I a_I^4\ll V^{15v}\sum_D b_D^4 .
\]
In the first frame with core radius and tangent at the subinterval midpoint, the coordinate differences within a box have widths
\[
 O(e^2V^{-2v}),\quad O(eV^{-v}),\quad O(eV^{-2v}),\quad O(eV^{-2v}).
\]
Indeed the cosine varies by \(O(e^2 V^{-2v})\) and \((1-|p|^2)^{1/2}\) by \(O(e\cdot eV^{-2v})\). For five points of a box the affine determinant in \(1,Z_1,\ldots,Z_4\) is in \(S\). Subtract one row from the others. The absolute norm of this determinant is
\[
 \ll R_1^4 R_2^4 e^5 V^{-7v}\ll V^{-7v}=o(1).
\]
Hence the box has affine dimension at most three over \(F\). In dimension at most two the plane-fibre estimate of \(\mathrm{lattice.md}\) gives \(b_D\le V^{o(1)}\).

In dimension three let \(\nu\in S^4\) be a primitive normal of the affine span, \(H=|\sigma_1\nu|\,|\sigma_2\nu|=V^y\). Choose its sign so that in unit coordinates the section is \(\langle\widehat\nu,q\rangle=c\ge0\), where \(\widehat\nu=\sigma_1\nu/|\sigma_1\nu|\). Let \(s=(1-c^2)^{1/2}=V^{-g_0}\), and put \(b_D=V^\tau\). One has \(0\le y\le3/2+o(1)\), by a nonzero coordinate norm and the triple wedge of shell differences in both embeddings. If \(g_0\ge1/2\), all four coordinates of \(Z\) are in rectangles of side lengths \(O(R_1V^{-1/2}),O(R_2)\), each containing \(O(1)\) elements of \(S\) by norm spacing. Consider \(0\le g_0\le1/2\). Group \((g_0,y,\tau)\) in intervals of width \(v\), with either side of \(g_0=a\) separate. All exponents below admit \(O(v)+o(1)\) errors. The number of layers is \(V^{o(1)}\), since the whole balanced shell contains \(O(V^2)\) lattice points by the coordinate rectangles. Equivalently take a subsequence with convergent exponents in a maximal layer. For limiting \(\tau=0\) the boxes contribute \(V^{a+o(1)}\). Assume \(\tau>0\).

The box has physical diameter \(O(R_1V^{-a})\). For \(g_0\le a\), the displacement along the radius from one section point to another equals minus their squared distance divided by \(2R_1s\). Bounding the area of each tangential projection by the squared diameter gives section convex-hull volume \(O(R_1^3V^{-4a+g_0})\). For \(g_0\ge a\) its volume is \(O(R_1^3 V^{-3g_0})\). The hyperplane fibration in \(\mathrm{lattice.md}\) gives \(\tau\le u\) in the limit, where
\[
 u=\begin{cases}
   (g_0-1/10-y)/3,&g_0\le a,\\
   1/2-g_0-y/3,&g_0\ge a .
 \end{cases}                                                        \tag{2}
\]
In particular \(g_0\ge1/10-o(1)\).

For a fixed normal in the layer, let \(V^{W+o(1)}\) be an upper bound on the number of its occupied boxes. Write \(\gamma=\min(g_0,a)\), \(\alpha=|P_\Pi\widehat\nu|\), and let \(\phi\) be the phase of \(P_\Pi\widehat\nu\). On the section \(|q-\widehat\nu|^2=2(1-c)\le2s^2\). Thus \(|P_{\Pi^\perp}\widehat\nu|\ll s+e,\ \alpha=1-o(1)\), and its tube phases satisfy
\[
 |\alpha\cos(\theta-\phi)-c|\ll e(s+e),\qquad \Delta:=\alpha-c .
\]
For \(g_0\le a\) put \(\delta=V^{-a-g_0}\). One has \(-O(\delta)\le\Delta\le1-c\ll V^{-2g_0}\). With \(\Delta=O(\delta)\) the phase set has length \(O(\sqrt\delta)\) in \(O(1)\) intervals. With \(\Delta>C\delta\) the length is \(O(\delta/\sqrt\Delta)\), by the sine lower bound at both crossings. Write \(w_*=(a-g_0)/2\) in the first case; in the second, take dyadic layers \(\Delta\asymp V^{-2g_0-2w_*}\). Up to \(o(1)\),
\[
 0\le w_*\le(a-g_0)/2,\qquad
 \#\{\text{boxes met per section}\}\ll V^{w_*+o(1)}.
\]
Indeed length \(O(eV^{w_*})\) costs \(O(V^{w_*+v}+1)\) phase subintervals and \(O(V^{4v})\) transverse squares. Fix one sign and balanced representative of the normal. Its offsets \(\lambda=\nu\cdot Z\in S\) satisfy \(|\sigma_2\lambda|\le R_2|\sigma_2\nu|\); its first offsets equal \(cR_1|\sigma_1\nu|\). The corresponding interval of \(c\)'s has width \(O(V^{-2g_0-2w_*+o(1)})\), also at tangency. Distinct offsets have nonzero integral norm difference, hence their number is \(\ll V^{[1/2+y-2g_0-2w_*]_++o(1)}\), with \([q]_+=\max(q,0)\). Both signs cost a factor two. Therefore one can take
\[
 W=a-g_0 \quad(g_0\le a),
 \qquad
 w_*+[1/2+y-2g_0-2w_*]_+
 \le\max((a-g_0)/2,\,1/2+y-2g_0)\le W                            \tag{3}
\]
by (2). For \(g_0\ge a\) each section has diameter \(O(e)\) in unit coordinates, so meets \(V^{o(1)}\) boxes. Here \(|\Delta|\ll e^2\) by the bound \(|P_{\Pi^\perp}\widehat\nu|\ll e\) and \(1-c\ll e^2\). By (2), \(y\le3/2-3g_0\le 2a-1/2\), so the offset count is \(V^{o(1)}\) and \(W=0\).

The balanced normals lie in the body
\[
 |P_\Pi \sigma_1\nu|\ll\sqrt H,\quad
 |P_{\Pi^\perp}\sigma_1\nu|\ll\sqrt H\, V^{-\gamma+o(1)},\quad
 |\sigma_2\nu|\ll\sqrt H ,
\]
using upper widths in each layer. Right multiplication by \(k\) preserves the body and \(S^4\), so its nonempty \(F\)-span of integral points has dimension \(2\) or \(4\), since \(k^2=-1\) and \(F\) is real. The normal counts of \(\mathrm{lattice.md}\) give exponents \([4y-2\gamma]_+\) in rank four and \([2y-X]_+\) in rank two, where \(V^X\) is the saturated plane height. In rank two the projected line and plane fibres of \(\mathrm{lattice.md}\), with physical diameter \(O(R_1V^{-\max(a,g_0)})\), give \(\tau\le [1/2-\max(a,g_0)+X-y]_+\). Since \(\tau>0\), (2) now gives
\[
 2y-X\le
 \begin{cases}
 g_0-3u-\tau,&g_0\le a,\\
 2-4g_0-3u-\tau\le a-3u-\tau,&g_0\ge a .
 \end{cases}
\]
For \(g_0\le a\), \(W+4u\le a-g_0+4(g_0-1/10)/3\le a\). For \(g_0\ge a\), \(W+4u\le4(1/2-g_0)\le a\). Thus the exponents of the layer sums of \(b_D^4\) satisfy
\[
 \begin{array}{c|cc}
 &\text{rank two}&\text{rank four}\\ \hline
 g_0\le a&
 [2y-X]_++W+4\tau\le\max(a,g_0+W-3u+3\tau)\le a&
 [4y-2g_0]_++W+4\tau\le\max(a,g_0-8u)\le a\\
 g_0\ge a&
 [2y-X]_++4\tau\le\max(a,a-3u+3\tau)\le a&
 [4y-2a]_++4\tau\le\max(a,a-8u)\le a .
 \end{array}
\]
Summing gives (1). \(\square\)
