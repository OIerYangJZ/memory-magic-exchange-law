[PROVED] Let \(Z,R,e,\Pi,a\) be as in (M). Let \(0<\xi<1/20\), \(b=a-\xi\), and assign at most \(C_1\) real affine hyperplanes to each phase interval \(B\) of a partition with \(|B|\asymp R^{-b}\). For \(\delta=\xi/20\) or \(\delta=\xi/16\),
\[
 \sum_B\#\{z\in Z:|P_{\Pi^\perp}(z_1/R)|\le e,\ s(z_1/R)\in B,\ 
 z_1\in\bigcup_{H\in\mathcal H_B}H\}\ll R^{a-\delta+o(1)} .       \tag{S}
\]

*Proof.* Let \(F\) have lengths \(\asymp R^{-a}\). The discarded points from \(A_F\ge R^\delta\) number at most \(R^{-3\delta}\sum A_F^4\le R^{a-3\delta+o(1)}\) by (M). For the remaining points let \(E\) be one \((B,H)\)-group. Groups of size \(<R^{\xi-\delta}\) cost \(O(R^{a-\delta})\). Each other group meets at least \(R^s\) fine intervals, \(s=\xi-2\delta>0\), and by (L5) spans its real hyperplane. A nonzero triple wedge of doubled differences makes the hyperplane \(K\)-rational, with \(n\in M^*\) primitive, \(n\cdot z=c_H\in S\), \(0\le y=\log_R h(n)\le6+o(1)\).

Write \(L=R^{1-a+\xi},\ S_0=R^{1-a},\ r=R^{1-g}\). Relative to the central tangent, the transverse width is \(O(S_0+L^2/R)=O(S_0)\) since \(2\xi<a\). The group lies within \(O(S_0)\) of a segment of length \(O(L)\). Projection onto the tangent plane of the section at a group point has area \(O(LS_0)\) by the segment estimate in (L4). The exact radial displacement identity in (M1)'s proof gives thickness \(O(L^2/r)\) for every \(r>0\). Thus the convex three-volume is \(O(L^3 S_0/r)\), with no prior restriction on \(L/r\). By (L5),
\[
 3(\xi-\delta)\le 3+3(1-a+\xi)+(1-a)-(1-g)-y+o(1),\qquad
 y\le g-2/5+3\delta+o(1).                                        \tag{S1}
\]
In particular \(r>R/2\) is impossible for large \(R\). If \(g\ge a\) then the diameter is \(O(S_0)\). On the tube, the map to the projected phase is \(O(1/R)\)-Lipschitz in angular distance, since \(|P_\Pi z_1|\asymp R\). This diameter meets only \(O(1)\) fine intervals. Hence \(g<a\).

Use \(w\) as in the tangent and crossing cases of (M). The phase lies in at most two arcs of total length \(O(R^{-a+w+o(1)})\), so
\[
 s\le w\le(a-g)/2,\qquad g\le a-2s,\qquad L/r\le R^{-\xi+4\delta+o(1)}
\]
in limiting exponents. Group \((g,y,w)\) at mesh \((\log R)^{-1/2}\) and separate the tangencies. The number of distinct fine intervals met, per normal over all its offsets in the layer, has exponent at most
\[
 W=\max(w,y+2-2g-w)\le a-g-\xi+5\delta .
 \tag{S2}
\]
For the first branch use \(w\le(a-g)/2\le a-g-s\). For the second use (S1) and \(w\ge s\). The depth width is \(R^{1-2g-2w+o(1)}\), also at tangency, giving exactly the offset multiplier of (M).

Take the normal body of (M) with \(\gamma=g\), the space \(V\) it spans over \(K\), and \(H_V=R^X\). The rank bounds, including the projected-set restrictions for a large group, are
\[
 \begin{array}{c|c|l}
 d&P_d&\text{upper bound}\\\hline
 1&0&0\\
 2&2y-X&y+2-a+\delta\le g+4\delta\\
 3&3y-g-X&2y-g+4-2a+\delta\le g+7\delta\\
 4&4y-2g&2g-a+12\delta\le g+12\delta .
 \end{array}                                                       \tag{S3}
\]
Indeed the count of normals is bounded by \(R^{[P_d]_++o(1)}\) by (L1),(L2). In rank two (L4) gives \(\xi-\delta\le 2-a+\xi+X-y\). In rank three the projected affine plane in \(V\) contains the projected packet within distance \(O(S_0)\) of a projected segment of length \(O(L)\), hence with rectangular area \(O(LS_0)\). The other place has diameter \(O(R)\). Its difference lattice has determinant \(\asymp R^{y-X}\), while a projected line lifts into an affine plane. Thus (L4) gives \(\xi-\delta\le 4-2a+\xi+X-y\). Both positive exponents follow from largeness, regardless of real orientations. Substitution of (S1) proves the table.

For \(\delta=\xi/20\), (S2),(S3) give at most \(R^{a-\xi+17\delta+o(1)}\) fine intervals over all nonempty classes. Each retained interval contributes fewer than \(R^\delta\) points. Since the \(B\)'s partition the phase, the union of fine intervals counts every retained point at most once. Group multiplicity is at most \(C_1\). Thus \(a-\xi+18\delta\le a-\delta\).

For \(\delta=\xi/16\), the zero branch and ranks one through three cost at most \(R^{a-\xi+13\delta+o(1)}\) including occupancy. In the positive rank-four branch retain \(2g-a\) in (S3), giving exponent
\[
 g-\xi+18\delta\le a-3\xi+22\delta\le a-\delta .
\]
Here \(14\delta\le\xi\), \(23\delta\le3\xi\). The discarded and small groups satisfy the same bound in both cases. \(\square\)
