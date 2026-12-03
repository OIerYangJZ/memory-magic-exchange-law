[PROVED] Let \(K=\mathbb Q(\sqrt2),\ O=\mathbb Z[\sqrt2],\ n^\pm=\sigma_\pm n,\ N=2^j,\ R_\pm\asymp N^{1/4}\). Let \(0\le b<a,\ e=N^{-a},\ B=N^{-a+b},\ d=1/2-a,\ T_b=2-5a+3b\). For an orthonormal basis \(p,r\) of a real two-plane \(\Pi\), put
\[
 q_\theta=p\cos\theta+r\sin\theta,\quad s_\theta=q'_\theta,\quad
 A_\theta=B^2 P_{q_\theta}+B P_{s_\theta}+eP_{\Pi^\perp},\quad S=R_+R_- .
\]
Define \(H_\theta(n)=S|A_\theta n^+||n^-|\), \(H_\theta^*(n)=S^{-1}|A_\theta^{-1}n^+||n^-|\).
For either height, \(\mu_i\), respectively \(\mu_i^*\), is the least threshold at which the integral forms in \(O^4\) span dimension \(i\) or more over \(K\). Write
\[
 (t_1,u,v,w)=\log_N(\mu_4,\mu_3,\mu_2,\mu_1).
\]
Then
\[
 t_1+u+v+w=T_b+O(1/\log N),\qquad \mu_i^*\mu_{5-i}\asymp1. \tag{1}
\]
For any \(K\)-two-plane \(V\subset K^4\), take an \(O\)-basis \(n,m\) of \(V\cap O^4\), \(\zeta=n\wedge m\). The two successive heights on \(V\) satisfy
\[
 \mu_1(V)\mu_2(V)\asymp G_\theta(V),\qquad
 G_\theta(V)=S^2 |(\bigwedge^2 A_\theta)\zeta^+|\,|\zeta^-|. \tag{2}
\]
The constants are absolute. All heights in (1) and (2) change by bounded factors for \(|\Delta\theta|\le CB\) with fixed \(C\).

*Proof.* Rounding both coefficients in the basis \(1,\sqrt2\) leaves an error of absolute norm at most \(1/2\). Hence \(O\) is Euclidean, and elimination by the Euclidean algorithm gives a free basis of the intersection module. A nonzero integral vector can be multiplied by a power of \(1+\sqrt2\) so that \(R_+|A_\theta n^+|/(R_-|n^-|)\in[1,(1+\sqrt2)^2)\). Consequently the squared Euclidean \(K\)-minima of the embedded lattice \((R_+A_\theta n^+,R_- n^-)\) are comparable to its product minima. Balancing and discreteness give attainment. In \(K\)-rank \(m\) let \(\lambda_i\) be these Euclidean \(K\)-minima and \(b_j'\) the \(2m\) real successive minima. Then
\[
 \lambda_i\le b'_{2i-1}\le b'_{2i}\le\sqrt2\,\lambda_i .
\]
Indeed \(2i-1\) real independent pairs have \(K\)-rank at least \(i\), and \(i\) integral independent vectors together with their \(\sqrt2\)-multiples give \(2i\) real independent pairs by the opposite signs of the two embeddings of \(\sqrt2\). In an orthonormal basis adapted to a shortest independent flag, dividing coordinate \(j\) by \(b'_j\) gives minimum at least one by the last nonzero coordinate. Packing a ball of radius \(1/2\) modulo the scaled lattice shows \(\prod b_j'\ll_m {\rm covol}\); the reverse inequality follows from the determinant of independent minimizing vectors. The full covolume is \((\sqrt8)^4 S^4B^3e^2\asymp N^{T_b}\). The restricted covolume is \((\sqrt8)^2G_\theta(V)\) by the two embedded basis areas. The reciprocal transformation for \(H^*\) gives full covolume \((\sqrt8)^4 S^{-4} B^{-3}e^{-2}\). The minimizing subspaces of dimensions \(i,5-i\) for the reciprocal heights contain two minimizing rows with nonzero dot product. The absolute integral norm of that product lies between one and the product of their heights by Cauchy–Schwarz. Thus every \(\mu_i^*\mu_{5-i}\ge1\), and their product is bounded. Finally the scaled off-diagonal rotation entries on \(\Pi\) have magnitude at most \(B^{-1}|\sin\Delta\theta|\); on \(\Pi^\perp\) the rotation is the identity. This bounds the changes of norm in both directions, also on exterior powers. \(\square\)

[PROVED] Let \(I\) be the set of centres of disjoint phase intervals of lengths \(\asymp B\) at which the four exponents of (1) lie within \(h\) of numbers \((t_1,u,v,w)\). Put
\[
 \delta_-=(\min(v,d)-w)_+,\qquad
 \delta_+=(t_1-\max(u,d))_+\quad (B^2\le e).
\]
One has \(\#I\ll B^{-1}N^{-\delta_-+O(h)}\). If \(B^2\le e\), one may replace \(\delta_-\) by \(\max(\delta_-,\delta_+)\). For \(\Pi k=\Pi\), where \(k\) is the quaternion basis unit, the two discounts may always be taken as \(v-w,t_1-u\). The corresponding phase measures are bounded by the same expressions multiplied by \(B\).

*Proof.* The height of a primitive generator of each \(K\)-line is its least integral height by the nonzero integral norm of every nonzero multiplier. Such generators exist by Euclidean elimination. For the original heights
\[
 H_\theta(n)^2=D_n^2+F_n^2\sin^2(\theta-\theta_n),\quad
 D_n^2=S^2|n^-|^2(B^4|P_\Pi n^+|^2+e^2|P_{\Pi^\perp}n^+|^2),\quad
 F_n^2=S^2|n^-|^2(B^2-B^4)|P_\Pi n^+|^2 .
\]
The reciprocal height has the same sinusoidal form after a phase shift. For every nonzero integral row, \(|n^+||n^-|\ge1\) by any nonzero coordinate. Hence \(\max_\theta H_\theta(n)\ge Se\); also \(\max_\theta H_\theta^*(n)\ge (Se)^{-1}\) if \(B^2\le e\). In the invariant plane case, the generator attaining the first height at an event phase gives an independent integral row \(nk\). Its length there equals that of \(n\) at phase shifted by \(\pi/2\), for both heights.

For thresholds \(L<H\) consider the event that the first height is \(\le L\) and the second is \(\ge H\). Suppose each line minimizing somewhere on the event has maximum at least \(H\). For \(L/H<1/100\) its function satisfies \(D_n\le L,\ F_n\ge\sqrt{H^2-L^2}\). About each minimum phase take an arc of radius \(H/(8F_n)\). Their union contains the sublevel at \(L\); on their triple dilates the height is strictly below \(H\). Any event phase there must therefore have this same minimizing line, and its sublevel at \(L\) has length \(O(L/F_n)\). Retaining disjoint arcs greedily in order of decreasing length, their triple dilates cover all the arcs. The minimizing lines are finite by balancing and discreteness uniformly in the phase at fixed \(N\). Thus the event has measure \(O(L/H)\), also trivially if \(L/H\ge1/100\). Apply this with \(L\asymp N^{w+h}\), \(H\asymp N^{\min(v,d)-h}\), or in the reciprocal lattice with \(L\asymp N^{-t_1+h}\), \(H\asymp N^{-\max(u,d)-h}\), using (1) and sufficiently small constants in \(H\). Right multiplication by \(k\) permits the unrestricted choices \(H\asymp N^{v-h}\), respectively \(N^{-u-h}\), in the invariant case. Thickening interval centres by disjoint arcs of radii \(\asymp B\) changes each height by bounded factors by (1). \(\square\)

[PROVED] For the same bin, either
\[
 \#I\ll B^{-1}N^{-(u-v)+O(h)},                                      \tag{3}
\]
or there is an integral basis wedge of a \(K\)-two-plane \(V\) with
\[
 \sup_\theta G_\theta(V)\ll N^{w+u+O(h)}.                           \tag{4}
\]
If \(3b<a\) and \(h\) is sufficiently small in terms of \(a-3b\), put \(H_V=|\zeta^+||\zeta^-|\), and let \(\alpha\) be the larger principal angle between \(V^+_{\mathbb R}\) and \(\Pi\). For a nonempty bin (4) gives
\[
 H_V\ll N^{(a-3b)/2+O(h)},\qquad
 H_V\sin\alpha\ll N^{-(a-b)/2+O(h)} .                              \tag{5}
\]

*Proof.* The squared function \(G_\theta(V)^2\) has the form \(D_V^2+F_V^2\sin^2(\theta-\theta_V)\). Indeed the summands from \(\bigwedge^2\Pi\) and \(\bigwedge^2\Pi^\perp\) are constant. The mixed summands are a quadratic form in \(\cos\theta,\sin\theta\), diagonalizable by a phase shift. On the event the first two independent minimizing rows span some \(V\) with \(G_\theta(V)\le L=C N^{w+v+2h}\) by (2). If \(G_\phi(V)<H=cN^{w+u-2h}\) at another event phase then
\[
 \mu_2(V;\phi)\ll G_\phi(V)/\mu_1(\phi)<\mu_3(\phi)
\]
for small fixed \(c\). Thus the same plane contains the two shortest independent rows there when \(L/H<1/100\) and \(c,C\) are chosen with fixed slack. The possible minimizing planes are finite as their generating balanced rows are bounded. If every such plane has maximum at least \(H\), the disjoint arc proof for lines now applies verbatim with the uniqueness of this plane on every event in the triple dilate. It gives (3), also for thickened centres with adjusted constants. Otherwise (4) holds.

By (1), \(w+u\le T_b/2+O(h+1/\log N)\). For the unit bivector \(\zeta^+/|\zeta^+|\), let \(P,M,E\) denote the lengths of its components in \(\bigwedge^2\Pi,\ \Pi\wedge\Pi^\perp,\ \bigwedge^2\Pi^\perp\). Averaging the square in (4) yields
\[
 H_V S^2\max(B^3P,BeM,e^2 E)\ll N^{T_b/2+O(h)} .
\]
Indeed the mean mixed squared multiplier is \((B^2+B^4)e^2/2\). Thus
\[
 H_V P\ll N^{(a-3b)/2+O(h)},\quad
 H_VM\ll N^{-(a-b)/2+O(h)},\quad H_VE\ll N^{-(a-3b)/2+O(h)}.
\]
A nonzero integral coordinate of \(\zeta\) gives \(H_V\ge1\). For sufficiently small \(h\), \(P^2=1-M^2-E^2\ge1/2\) for large \(N\). If the smaller principal angle is \(\alpha_1\), then \(P=\cos\alpha_1\cos\alpha\), and \(M\ge\cos\alpha_1\sin\alpha\) by expanding in principal directions. This proves (5). \(\square\)
