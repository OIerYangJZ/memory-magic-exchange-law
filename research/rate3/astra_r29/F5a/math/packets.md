[PROVED] Put \(K=\mathbb Q(\sqrt2)\), \(O=\mathbb Z[\sqrt2]\), \(N=2^t\), \(e=N^{-a}\), \(B=eN^\eta\), and
\[
 \frac38<a<\frac12,\qquad
 \max\{0,(5a-2)/3\}<\eta<\min\{2a-3/4,a/3\},\qquad
 z_0=\frac{2-5a+3\eta}{4}.
 \tag{1}
\]
Over a chordal cap \(B(x,e)\) partition the phase circle of the signed quaternion lifts into equal intervals \(J\) of length \(\asymp B\). Write \(n_J\) for their occupancies. For fixed \(1\le p\le4\), uniformly in \(x\),
\[
 \sum_J n_J^p\le N^{a-\eta+pz_0+o(1)}.
 \tag{2}
\]

*Proof.* Take doubled integral numerators \(w\in O^4\), \(w\cdot w=4n_t\), of radii \(R,R'\asymp N^{1/4}\) at the two real places. In the unit first-place chart of S4al, \((1-U,X,Y,Z)\) at the packet midpoint has \(X=O(B),\ Y,Z=O(e),\ U=O(B^2)\). Modulo the sphere \(X^2=2U-U^2-Y^2-Z^2\). For the monomials \(X^iY^jZ^kU^l\) of total degree at most \(d\), \(i\le1\), put
\[
 I=\sum i=\binom{d+2}{3},\qquad H=\sum j=\sum k=\sum l=\tfrac{d+1}{2}I .
\]
In the unrotated integral reduced basis, extract radius factors columnwise before changing unit bases. The norm of each square full-column evaluation determinant is at most
\[
 O_d(1)(RR')^{3H+I} B^{2H+I} e^{2H}
 \ll_d N^{(3/2-4a+2\eta)H+(1/2-a+\eta)I}.
\]
The first coefficient is negative by (1). Fix \(d\) sufficiently large. Integrality gives a nonzero relation of degree at most \(d\) modulo the sphere in every \(J\).

If the affine rank is at most three, assign one hyperplane. Otherwise translate by one integral point and use the four independent dual forms of S4al, packets (2), with first widths \(RB^2,RB,Re,Re\) and second radius \(R'\). The covolume of the scaled form lattice is
\[
 \asymp (RR')^4 B^3e^2\asymp N^{4z_0}.
\]
In detail, if \(\mu_1\le\cdots\le\mu_8\) are its successive minima, the first \(2i-1\) independent real lattice vectors have \(K\)-rank at least \(i\). Thus four independent forms have scaled norms \(\lambda_i\le\mu_{2i-1}\), with \(\prod_i\lambda_i^2\ll\prod_j\mu_j\ll N^{4z_0}\) by the successive-minima product bound in S4al. Each form pairs nontrivially with some packet difference by full affine rank, so \(\lambda_i\gg1\) by its integral pairing norm. Order their both-place size bounds as \(H_1\ge H_2\ge H_3\ge H_4\ge2\), \(H_i\asymp\max(2,\lambda_{\sigma(i)})\) for a permutation \(\sigma\). The integral difference coordinates have both-place heights \(N^{O(1)}\), as do the cleared transformed equations by minors and coefficient interpolation. Put \(u=2\log_N H_2,\ v=2\log_N H_3,\ s=2\log_N H_4\). Then
\[
 T=2u+v+s\le4z_0+o(1).
\]
Apply the checked S4al divisor decomposition, curve bound (B), quartic estimate (2), and higher-degree estimates (7)–(8) to this transformed ellipsoid and the relation. The affine two-plane intersections cost \(N^{o(1)}\) by E5 under pullback. Beyond at most \(d\) hyperplanes, the curve, quartic and degree \(m\ge6\) exponents respectively are bounded by
\[
 u/4,\qquad (u+s)/2,\qquad
 \min\left(s+u/4,\max\left(\frac{u+v}{\sqrt m},
            \frac{u+v}{2\sqrt m}+\frac u4\right)\right).
\]
Each is at most \(T/4\). Indeed \(s\le v\le u\), \(2(u+v)/\sqrt m+u\le T\), and \(s+u/4>T/4\) implies \(T>(7u+4v)/3\ge4(u+v)/\sqrt6\). Thus the off-hyperplane occupancy of each packet is \(\le N^{z_0+o(1)}\).

For each packet assign its hyperplane points to at most \(d\) subsets in their respective sections. Pieces of size \(\le N^{z_0+o(1)}\) cost \(N^{a-\eta+pz_0+o(1)}\) in total. A larger subset spans a three-flat by E5. Its normal is defined over \(K\) by the augmented coordinate matrix. Choose a primitive dual-order representative \(n\) and put \(h(n)=|n|\,|n'|=N^y\), \(y\ge-o(1)\). The section on the unit first-place sphere has equation \(\nu\cdot q=c\ge0\), \(|\nu|=1\), \(\sqrt{1-c^2}=N^{-g}\). Radius zero costs one point.

For any still large piece of size \(N^z\) whose phase interval has length \(O(D)\), \(D=eN^h\), \(0\le h\le\eta\), differences of its points have first-place size \(O(RD)\). Off a fixed core tangent their components are \(O(Re)\), since \(B^2\ll e\). Their two-fold wedges have size \(O(R^2De)\), also after orthogonal projection onto the section tangent plane at a point of the piece. In the radial direction of the section at that point their components are \(O(RD^2N^g)\) by the sphere equation. Every difference triple based there consequently has volume \(O(R^3D^3 e N^g)\). For a maximal-volume triple, Cramer's rule places every based difference in its symmetric parallelepiped. F2 now gives
\[
 N^z\ll N^{o(1)}
  \big(1+R'(R^3D^3eN^{g-y})^{1/3}\big),
 \qquad y\le g+3/2-4a+3(h-z)+o(1).
 \tag{3}
\]
Before subdivision \(h=\eta\), hence \(g\ge(a-3\eta)/4-o(1)>0\). If \(g\ge a\), the diameter bound \(O(RN^{-g})\) instead gives
\[
 y\le 3/2-3g-3z+o(1).
 \tag{4}
\]

Let \(\Pi\) be the Hopf core plane. For \(g<a\), write \(\alpha=|P_\Pi\nu|\asymp1\), \(d_*=\alpha-c\), \(\theta_\nu=\arg P_\Pi\nu\). Indeed \(|q-\nu|\ll N^{-g}\), hence \(|P_{\Pi^\perp}\nu|\ll N^{-g}+e\). The section equation gives
\[
 |\alpha\cos(\theta-\theta_\nu)-c|\ll eN^{-g},\qquad
 -O(eN^{-g})\le d_*\ll N^{-2g}.
\]
If \(d_*\le C eN^{-g}\), take \(w_*=(a-g)/2\). Otherwise take \(w_*=-g-\tfrac12\log_N d_*\). In the latter case the two solution arcs have cosine derivative \(\gg\sqrt{d_*}\) for sufficiently large fixed \(C\). Up to \(O(1/\log N)\), in both cases
\[
 0\le w_*\le(a-g)/2,\quad
 |\theta-\theta_\nu|_{\mathbb R/2\pi\mathbb Z}\ll N^{-g-w_*},\quad
 |\text{each arc}|\ll eN^{w_*}.
\]
Separate the at most two arcs. Discard small pieces at the preceding total cost, and put \(z=\log_N(\#\text{piece})\ge z_0\) for each remaining piece. Use (3) with \(h=\min(\eta,\max(0,w_*))\). For a fixed normal direction the two signs yield at most two central phases. At fixed exponent layers the number of packets possible for this normal is \(N^{W+o(1)}\), where
\[
 W=[a-g-w_*-\eta]_+,\qquad g+W\le a-w_*-h+o(1).
 \tag{5}
\]
For \(g\ge a\) all points lie within \(O(N^{-g})\) of \(\nu\). Their phases lie within \(O(e)\) of its projected phase, so there are \(O(1)\) packets per normal. Each packet has only \(O_d(1)\) assigned pieces, including all offsets.

Group the exponents at mesh \((\log N)^{-1/2}\). Equations (3), (4), \(g<a\) in (5), and \(y\ge-o(1)\) bound the parameters on the retained layers. Balance the primitive representatives by units. With \(\gamma=\min(a,g)\), these belong by F5 to the body of first-place widths \(O(N^{y/2+o(1)})\) in \(\Pi\), \(O(N^{y/2-\gamma+o(1)})\) in \(\Pi^\perp\), and second radius \(O(N^{y/2+o(1)})\). Here and below use outer layer endpoints for body sizes. Right multiplication by the Hopf axis preserves the dual order and the body, with square \(-1\), so the nonzero \(K\)-span has rank two or four. In rank four the count of normals is \(\le N^{4y-2\gamma+o(1)}\). In rank two it is \(\le N^{2y-X+o(1)}\), where \(N^X\) is the saturated height of the plane of the span. Indeed independent body vectors and their \(\sqrt2\)-multiples generate a sublattice with parallelepiped in a bounded dilation. Counting translates per coset there in a further bounded dilation bounds the total by the sectional volume divided by the saturated covolume. These covolumes are \(\asymp1,\asymp N^X\) respectively by F5.

In rank two, G3(b) projects each piece onto a line of generator height \(\asymp N^{y-X}\), with each fibre bounded by E5. Its projection has diameters \(O(RD),O(R')\) when \(g<a\) and \(O(RN^{-g}),O(R')\) when \(g\ge a\). H3 therefore gives, for \(g<a\),
\[
 2y-X\le y+1/2-a+h-z+o(1)
       \le g+2-5a+4(h-z)+o(1).
\]
In rank four, (3) gives \(4y-2g\le g+6-15a-2w_*+12(h-z)+o(1)\). Add \(W+pz\) and use (5), \(h\le w_*+o(1)\), \(h\le\eta\). The rank-two and rank-four exponents respectively are at most
\[
 2-4a+2\eta-(4-p)z+o(1),\qquad
 6-14a+8\eta-(12-p)z+o(1).
\]
Both are at most \(a-\eta+pz_0+o(1)\) by (1). For \(g\ge a\), rank two gives \(2y-X\le y+1/2-g-z+o(1)\) and rank four gives \(4y-2a\). Adding \(pz\) and using (4), the corresponding exponents are at most
\[
 2-4a-(4-p)z+o(1),\qquad 6-14a-(12-p)z+o(1),
\]
again sufficient. Sum the \(N^{o(1)}\) layers. Raising the sum of \(O_d(1)\) pieces per packet to power \(p\) costs \(O_{p,d}(1)\). \(\square\)

[PROVED] Put \(C_t(e)=\sup_x\#(D_t\cap B(x,e))\). Then
\[
 C_t(N^{-a})\le N^{b(a)+o(1)},\qquad
 b(a)=
 \begin{cases}
 11/16-3a/4,&3/8<a\le9/20,\\
 1/2-a/3,&9/20\le a<1/2 .
 \end{cases}
 \tag{6}
\]
Every \(0<\alpha<28/11\) is a two-round exchange rate.

*Proof.* Divide the signed count by eight. In (2) take \(p=1\), then let \(\eta\uparrow\min(2a-3/4,a/3)\) after the upper log limit in \(t\). This yields (6). Take \(a=11/28\), so \(b(a)=a\). For \(r=c_0 2^{-L}\) with \(c_0>0\) fixed and \(0<\alpha<\alpha'<1/a\), all \(t\le\alpha'L\) have \(r\le 2^{-at}\) for sufficiently large \(L\). Their two-round Gibbs sum is bounded by a constant times
\[
 1+\sum_{t\ge1}2^{-(1/\alpha-a)t+o(t)}<\infty.
\]
For \(t>\alpha'L\) the grid alphabet bound gives \(O(2^L\sum_{t>\alpha'L}2^{-t/\alpha})=o(1)\). Apply the two-round Gibbs reduction and the Gibbs lemma. \(\square\)

[PROVED] At \(8\mid t\) the pole controls \(\widetilde A=2I,\rho_t\) violate (2) for \(p=1\) at \(a=11/28\) and all admissible \(\eta\) sufficiently close to \(1/28\).

*Proof.* Each positive lift has total pole cap mass \(\gg_c\sqrt N/(t+3)\) by D0.4a. The exponent \(a-\eta+z_0\) tends to \(11/28<1/2\). \(\square\)
