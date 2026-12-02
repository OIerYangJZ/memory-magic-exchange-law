[PROVED] With \(Z(n),\Pi,\theta,V,a,e,B,\eta\) as in \(\mathrm{packets.md}\), partition the phase circle into consecutive intervals \(I\) of lengths \(\asymp B\), each partitioned into consecutive \(F\) of lengths \(\asymp e\). In each \(I\) choose at most two subsets \(E\subseteq S_I\), each in an affine hyperplane. Put \(\delta=\eta/16\). Uniformly for all choices and all \(x\),
\[
 \sum_I\sum_{E\text{ in }I}|E|\le V^{a-\delta+o(1)}.                 \tag{1}
\]

*Proof.* A power of \(1+\sqrt2\) balances \(R_1,R_2\) by \(\mathrm{lattice.md}\); its positive first embedding preserves \(q,\theta\) and scalar multiplication takes hyperplanes to hyperplanes. Write \(a_F=\#S_F\), \(p=4\delta/3,\ v_0=a-2\eta\). By the mixed-shell fourth moment in \(\mathrm{moment.md}\), for any collection \(\mathcal F\) of fine intervals,
\[
 \sum_{F\in\mathcal F} a_F\le(\#\mathcal F)^{3/4} V^{a/4+o(1)}.      \tag{2}
\]
The subsets with \(|E|\le V^{\eta-\delta}\) contribute \(O(V^{a-\delta})\). A remaining \(E\) spans a hyperplane by the affine plane bound in \(\mathrm{lattice.md}\). Write its equation as \(\langle b,z\rangle=l\) for primitive \(b\in\mathfrak o^4,\ l\in\mathfrak o\), put \(h=|\sigma_1 b|\,|\sigma_2 b|=V^y\), and choose its orientation in the first embedding to give \(\langle \nu,q\rangle=c\ge0\), \(|\nu|=1\). Set
\[
 \varrho=\sqrt{1-c^2}=V^{-g}>0,\qquad \gamma=\min(g,a),\qquad m_0=\min(\gamma,v_0).
\]
Then
\[
 0\le y\le m_0-\tfrac1{10}+3\delta+o(1).                              \tag{3}
\]
Indeed fix \(q_0\) in the normalized subset. Differences \(q-q_0\) have length \(O(B)\) and distance \(O(e)\) from the line of the core tangent, since \(B^2\ll e\). Their two-fold wedges have length \(O(Be)\), and their three-fold wedges length \(O(Be^2)\). Within the section hyperplane,
\[
 \big\langle q-q_0,(q_0-c\nu)/\varrho\big\rangle=-|q-q_0|^2/(2\varrho).
\]
Expanding a triple determinant along this radial direction bounds it also by \(O(B^3e/\varrho)\). A maximal determinant triple of differences from \(q_0\) spans a parallelepiped containing all differences after dilation by an absolute constant, by Cramer's rule. The first physical convex volume is therefore \(\ll R_1^3\min(Be^2,B^3e/\varrho)\). Fibration in \(\mathrm{lattice.md}\) gives
\[
 V^{\eta-\delta}<|E|\le V^{o(1)}
 \left(1+\left[h^{-1}V^{3/2}\min(Be^2,B^3e/\varrho)\right]^{1/3}\right).
\]
This gives \(y\le \min(3/10-2\eta,g-1/10)+3\delta+o(1)\). Since \(v_0<a\) this is (3). In particular \(\gamma\ge1/10-3\delta-o(1)\).

Let \(\theta_b=\arg P_\Pi\nu\) and \(\alpha=|P_\Pi\nu|\). The identity \(|q-\nu|^2=2(1-c)\le2\varrho^2\) yields \(|P_{\Pi^\perp}\nu|\ll \varrho+e=o(1)\), \(\alpha=1-o(1)\). Writing \(q=\sqrt{1-|u|^2}\,g_x\exp(k\theta)+u\), \(g_x k\bar g_x=x,\ |g_x|=1,\ u\in\Pi^\perp,\ |u|\ll e\), gives
\[
 \theta(E)\subseteq I\cap\{\theta:|\alpha\cos(\theta-\theta_b)-c|\le C_1 e(\varrho+e)\} .             \tag{4}
\]
Here \(C_1\) is fixed. Split (4) at the extrema of the cosine, giving \(O(1)\) intervals. If they all have length \(<B V^{-p}\), they meet \(O(1+V^{\eta-p})\) fine intervals in \(I\). All such subsets together use \(O(V^{a-p})\) fine intervals. By (2), allowing multiplicity two within \(I\), their total is \(\ll V^{a-3p/4+o(1)}\).

Otherwise the mean value theorem on an interval of length \(\ge B V^{-p}\) gives \(|\sin(\theta-\theta_b)|\ll e(\varrho+e)V^p/B\) at some point of \(I\). There \(\cos(\theta-\theta_b)>1/2\) by (4). Group \(h\) and \(\max(\varrho,e)\) into dyadic ranges; (3) gives \(O((1+\log V)^2)\) pairs of ranges. Write \(y,\gamma\) for the layer exponents, with errors \(O(1/\log V)\). For one unoriented normal in a layer, the possible \(I\) meet arcs about the two signed phases of total length \(O(eV^{-\gamma+p}/B)\) on the circle. Hence their number, over all offsets \(l\), is at most
\[
 V^{[v_0-\gamma]_++p+o(1)},\qquad [s]_+=\max(s,0).                 \tag{5}
\]

Balanced representatives of the normals belong to the body of \(\mathrm{lattice.md}\) with height \(V^y\) and transverse width factor \(V^{-\gamma}\), up to fixed constants. Its nonzero \(K\)-rank is four or two. In rank four the count is \(\ll V^{[4y-2\gamma]_++o(1)}\), with
\[
 4y-2\gamma\le2m_0-2/5+12\delta+o(1)\le m_0+o(1)
\]
by \(m_0\le2/5-2\eta\) and \(12\delta\le2\eta\). In rank two let \(P\) be its \(K\)-plane, of saturated height \(V^X\). For any normal actually counted, the projected-line estimate of \(\mathrm{lattice.md}\) with diameter \(O(R_1B)\) gives
\[
 V^{\eta-\delta}<|E|\le V^{o(1)}(1+V^{1/2-a+\eta+X-y}),\qquad
 2y-X\le y+\tfrac1{10}+\delta+o(1)\le m_0+4\delta+o(1).
\]
Thus the rank-two count is \(\ll V^{[2y-X]_++o(1)}\le V^{m_0+4\delta+o(1)}\). By (5) and \(m_0+[v_0-\gamma]_+=v_0\), the remaining packets number at most \(V^{v_0+4\delta+p+o(1)}\). They contain at most
\[
 V^{v_0+4\delta+p+\eta+o(1)}\le V^{a-p+o(1)}
\]
fine intervals, since \(4\delta+2p\le\eta\). Equation (2) again gives exponent \(a-3p/4=a-\delta\). Summing proves (1). \(\square\)
