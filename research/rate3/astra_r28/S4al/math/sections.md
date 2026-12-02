[PROVED] Let \(K=\mathbb Q(\sqrt2)\), \(N=2^t\), \(a=2/5\), \(e=N^{-a}\), \(0<\eta<1/15\), \(B=eN^\eta\). Use the signed fixed-norm quaternion numerators \(w\) of D0.3 over \(B(x,e)\), with radii \(R,R'\asymp N^{1/4}\) at the two real places, Hopf core plane \(\Pi\), and phase \(\theta=\arg P_\Pi w\). Partition each phase interval \(I\) of D0.3 into the critical intervals \(F\) of 26Y and group consecutive \(F\)'s within \(I\) into packets \(J\) of \(\asymp N^\eta\) cells, of lengths \(\asymp B\). For each \(J\) choose at most \(C\) subsets \(E\) of its numerators, each contained in a real affine hyperplane. Uniformly in \(x\) and these choices, for \(p\in\{1,2\}\),
\[
 \sum_J\sum_{E\ {\rm chosen\ in}\ J}|E|^p
 \ll_C N^{\,a+(p-1)\eta-p\eta/4+o(1)} .
 \tag{1}
\]

*Proof.* Put \(f=p\eta/(4(4-p))\), \(a_F=\#\{w:\theta(w)\in F\}\). For \(H_J=\sum_{F\subset J}a_F{\bf1}_{a_F\ge N^f}\), the fourth moment of 26Y gives
\[
 \sum_J H_J^p
 \ll N^{(p-1)\eta-(4-p)f}\sum_F a_F^4
 \le N^{a+(p-1)\eta-p\eta/4+o(1)} .
\]
Delete these cells from every \(E\), using \((u+v)^p\le 2^{p-1}(u^p+v^p)\). Subsets of size \(\le N^{3\eta/4}\), including any bounded number per \(J\) produced by later subdivisions, cost
\[
 O_C(N^{a-\eta+3p\eta/4}).
\]
Every larger subset meets \(\gg N^{3\eta/4-f}\) cells. Its real affine span has dimension three by the fixed-norm circle bound E5. Its span is a \(K\)-hyperplane, since the augmented coordinate matrix of its algebraic points has the same rank over \(K\) and \(\mathbb R\). Write the normalized first-place section as \(\nu\cdot(w/R)=c\), \(|\nu|=1\), \(c\ge0\), \(\sqrt{1-c^2}=N^{-g}\). A zero-radius section has at most one point. Write \(N^y=|n|\,|n^\bullet|\) for the height of a primitive dual-order normal \(n\). Then \(y\ge-o(1)\) by a nonzero coordinate norm.

Suppose a subset \(Z\) of this section of size \(N^z>N^{3\eta/4}\) lies on a phase interval of length \(O(D)\), \(D=eN^h\), \(0\le h\le\eta\). Its first-place differences have length \(O(RD)\) and distance \(O(Re)\) from one tangent line direction of the core, since \(D^2\ll e\). The component of \(w-w_0\) along the section radius at \(w_0\in Z\) has absolute value \(|w-w_0|^2/(2RN^{-g})\). Projecting differences onto the section tangent plane preserves the bound \(O(R^2De)\) on their two-fold wedges. Expansion along the section radius bounds every difference triple determinant by \(O(R^3D^3 eN^g)\). A maximal such parallelepiped covers all differences after a constant dilation by Cramer's rule. Thus F2 gives
\[
 N^z\ll N^{o(1)}
 \left(1+R'\big(R^3D^3eN^{g-y}\big)^{1/3}\right),\qquad
 y\le g-\tfrac1{10}+3(h-z)+o(1).
 \tag{2}
\]
Taking \(h=\eta\) first, \(g\ge1/10-3\eta/4-o(1)>0\), so the section radius is \(<R/2\) for large \(N\). If \(g\ge a\) its phase diameter is \(O(e)\), contradicting \(3\eta/4-f\ge\eta/2>0\).

Set \(\alpha=|P_\Pi\nu|\), \(d=\alpha-c\), \(\theta_\nu=\arg P_\Pi\nu\). The estimates of F4 give \(\alpha\asymp1\), \(-O(eN^{-g})\le d\ll N^{-2g}\) and
\[
 |\alpha\cos(\theta-\theta_\nu)-c|\ll eN^{-g}.
\]
For \(d\le C_0eN^{-g}\), with \(C_0\) a sufficiently large absolute constant, put \(w_*=(a-g)/2\). Otherwise put \(w_*=-g-\tfrac12\log_N d\). In the first case the phases lie within \(O((eN^{-g})^{1/2})\) of \(\theta_\nu\). In the second they lie within \(O(\sqrt d)\) of \(\theta_\nu\) and the absolute cosine derivative there on the two solution arcs is \(\gg\sqrt d\). In both cases
\[
 w_*\le(a-g)/2+o(1),\qquad
 |\theta-\theta_\nu|_{\mathbb R/2\pi\mathbb Z}\ll N^{-g-w_*},
 \qquad
 \#\{\text{arcs}\}\le2,\quad |\text{arc}|\ll eN^{w_*}.
 \tag{3}
\]
Split at the two arcs, discard small subsets as above, and denote the size of a remaining piece by \(N^z\). Its cells have occupancy \(<N^f\), so \(w_*\ge z-f-o(1)>0\). Apply (2) with \(h=\min(\eta,w_*)\). Group \(z,g,w_*,y\) in layers of width \((\log N)^{-1/2}\). Their boundedness follows from the fourth moment, (2), (3) and \(0<g<a\). All exponent inequalities below allow \(o(1)\) from these layers. For one normal direction the sign of \(\nu\) gives at most two central phases. By (3) the number of packets in its layer is at most \(N^{W+o(1)}\), where
\[
 W=[a-g-w_*-\eta]_+,\qquad
 g+W=\max(g,a-w_*-\eta)\le a-w_*-h+o(1).
 \tag{4}
\]

Balance the normal representatives by units of \(\mathbb Z[\sqrt2]\). By F5 these belong to the body with first radii \(O(N^{y/2+o(1)})\) in \(\Pi\), \(O(N^{y/2-g+o(1)})\) in \(\Pi^\perp\), and second radius \(O(N^{y/2+o(1)})\). Take upper endpoint bounds for the radii. Right quaternion multiplication by the Hopf axis preserves this body and the dual order and squares to \(-1\), so the \(K\)-span of its lattice points has rank two or four when nonempty. In rank four the count is \(\le N^{4y-2g+o(1)}\). In rank two the plane of the span has saturated height \(N^X\) and the count is \(\le N^{2y-X+o(1)}\). Indeed, in rank \(b\) take \(b\) independent body vectors and their \(\sqrt2\)-multiples. The resulting sublattice has its fundamental parallelepiped in a fixed dilation of the body. Counting disjoint translates per coset inside a further fixed dilation bounds the count by the sectional volume divided by the covolume of the saturated lattice. The volumes are \(\ll N^{4y-2g+o(1)},N^{2y+o(1)}\), and the covolumes are \(\asymp1,\asymp N^X\), respectively, by F5.

In rank two G3(b) projects each piece onto a line of lattice generator height \(\asymp N^{y-X}\), with first diameter \(O(RD)\) and second diameter \(O(R')\). Norm spacing H3 and E5 on each circle fibre give
\[
 N^z\le N^{o(1)}(1+RR'D N^{X-y}),\qquad
 2y-X\le y+\tfrac1{10}+h-z\le g+4(h-z)+o(1).
\]
In rank four (2) and \(g\le a-2w_*+o(1)\) give
\[
 4y-2g\le2g-a+12(h-z)\le g-2w_*+12(h-z)+o(1).
\]
Multiply each normal count by \(O_C(N^{W+pz+o(1)})\) using (4). In ranks two and four the resulting exponents are bounded respectively by
\[
 \begin{aligned}
 a-w_*+3h-(4-p)z&\le a+2\eta-(4-p)\,3\eta/4,\\
 a-3w_*+11h-(12-p)z&\le a+8\eta-(12-p)\,3\eta/4 .
 \end{aligned}
\]
Both right sides equal \(a-\eta+3p\eta/4\). The number of layers is \(N^{o(1)}\). \(\square\)
