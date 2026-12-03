[PROVED] Let \(K=\mathbb Q(\sqrt2),\ O=\mathbb Z[\sqrt2],\ N=2^j,\ c=3/8,\ e=N^{-c},\ W=4n_j,\ R_\pm=\sqrt{W^\pm}\asymp N^{1/4}\). For a real two-plane \(\Pi\) put
\[
 X=\{z=2w:\ w\in\mathcal O,\ z\cdot z=W,\ |P_{\Pi^\perp}z^+|\le C R_+e\}.
\]
Uniformly for real affine hyperplanes \(H\),
\[
                 \#\{z\in X:z^+\in H\}\le N^{53/160+o(1)}.                 \tag{1}
\]

*Proof.* Write \(q=z^+/R_+\). Affine rank at most two costs \(N^{o(1)}\) by E5. Otherwise the hyperplane is defined over \(K\) by minors of three independent integral differences. Write \(r\in[0,1]\) for the section radius in unit coordinates. If \(r=0\) there is at most one point.

Suppose \(0<r\le1/2\). For \(r<e\) the physical three-volume of its convex hull is \(O(R_+^3e^3)\). For \(r\ge e\) orient the unit normal \(n\) by \(q\cdot n=\sqrt{1-r^2}\). Then \(|q-n|\ll r,\ |P_{\Pi^\perp}n|\ll r+e,\ |P_\Pi n|\gg1\). For the projected angle \(\theta\) and \(\theta_n=\arg P_\Pi n\),
\[
     \big||P_\Pi n|\cos(\theta-\theta_n)-\sqrt{1-r^2}\big|\ll er .
\]
Each cosine monotonicity interval gives one arc of length \(O(B_0),\ B_0=\sqrt{er}\), since \(1-\cos t\gg t^2\) on \([0,\pi]\). In an arc the displacement \(q-q_0\) from an occupied point has length \(O(B_0)\), component orthogonal to the core tangent at the midpoint \(O(e+B_0^2)=O(e)\), and section-radial component \(-|q-q_0|^2/(2r)=O(e)\). Choose the other axes tangent to the section, one perpendicular to that core tangent. The three-volume per arc is \(O(R_+^3 B_0 e^2)\). F2 and (H2), rescaling the doubling, give in both cases
\[
 N^{o(1)}(1+R_-(R_+^3e^{5/2})^{1/3})\ll N^{3/16+o(1)} .
\]

Suppose \(r>1/2\). Fix \(5/16<p<3/8\), \(B=N^{-p}\), and partition the phase circle into \(O(B^{-1})\) arcs of length \(O(B)\). In each occupied arc choose \(q_0\) and section axes as above, in the order radial, tangent, and tangent perpendicular to the core tangent. The normalized coordinates of \(q-q_0\) satisfy
\[
 |x|\ll B^2,\quad |y|\ll B,\quad |v|\ll e,\qquad
 y^2=-2rx-x^2-v^2 .
\]
Indeed \(B^2\le e\), and the section normal component of the displacement in the radial direction is \(-|q-q_0|^2/(2r)\).
Remove the original coordinate of largest absolute first-place normal coefficient, leaving \(Z\in O^3\). Projection on the direction space has norm \(\le1\) and inverse norm \(\le2\). The substituted ternary shell equation has positive definite quadratic part at both places. For degree \(D\) evaluate all monomials of total degree \(\le D\) in \(Z\) with second exponent at most one. They are independent modulo the ternary equation by division in the second variable. Their three exponent sums are \((L,I,L)\), \(I=\binom{D+1}2,\ L=(2D+1)I/3\), by summing separately over second exponents zero and one. Substitute the bounded affine functions of \((x,y,v)\) for \(Z^+/R_+\) and reduce each \(y^2\) by the displayed relation. Each column is a bounded linear combination of that chart's monomial basis, with second exponent at most one. Extraction of column degrees at both places, the conjugate bound \(|Z^-|\ll R_-\) and multilinearity give each full integral minor
\[
 |\mathrm N\Delta|\ll_D (R_+R_-)^{2L+I}B^{2L+I}e^L
       \ll_D N^{(1-2p-c)L+(1/2-p)I}.
\]
Choose \(D=D(p)\) with negative exponent. Integral norms force zero, hence the arc lies on a proper polynomial cut of the ternary shell, on curves of bounded total degree. Cofactors give polynomial-height coefficients.

For an arc of affine rank three, scale the lattice of integral row forms on \(Z\) by the transpose of the invertible difference chart at the first place (mapping the three physical chart coordinates to retained coordinates), followed by widths \(R_+(B^2,B,e)\), and by \(R_-\) at the second. The six-dimensional covolume is \(\ll N^{3/2-3p-c}\). For successive real minima \(b_i\), division by \(b_i\) along an orthonormal flag of shortest independent vectors leaves minimum at least one, since the last nonzero coordinate at position \(i\) implies original length at least \(b_i\). Packing therefore gives \(\prod b_i\ll N^{3/2-3p-c}\). The first \(2i-1\) such vectors have \(K\)-rank at least \(i\); take successive independent \(K\)-rows of lengths \(L_i\le b_{2i-1}\). Each has nonzero integral pairing with some difference, bounded at both places by \(O(L_i)\), hence \(L_i\gg1\). In the resulting integral coordinates \(x_1,x_2,x_3\) translated by a point and ordered by decreasing row length,
\[
 |x_i^\pm|\le N^{t_i/2},\quad t_1\ge t_2\ge t_3\ge0,\qquad
 \sum t_i\le3/2-3p-c+O(1/\log N).
\]
The changes of coordinates have polynomial height by the width bounds and inversion by minors. The new ternary quadric is projectively nonsingular with positive definite quadratic part. Adjoining a fourth coordinate equal to zero and adding its square to the equation after choosing a positive definite leading form at both places gives the checked F3, 02_packets (2), curve bound \(N^{t_2/4+o(1)}\).

Planar components satisfy E5, and a component with distinct field conjugate contains only boundedly many \(K\)-points by proper intersection. On a remaining nonplanar geometric \(K\)-curve \(C_1\), \(L_0=x_3\) is nonconstant. Some coordinate \(Y\notin K(L_0)\), since otherwise evaluation at unbounded real \(L_0\) outside the finitely many poles would give points on the bounded real ellipsoid. Thus \(L_0^iY^k,\ i=0,\ldots,d,\ k=0,1\) are independent. Write \(h=2(d+1),\ M=h(h-1)/2,\ T=N^{t_3/2},\ T'=N^{t_1/2}\), increasing the bounds to at least two. Apply the graph subdivision in checked F3, 02_packets, proof of (2), to the projected curve in first-place coordinates \((L_0/T,Y/T')\). Its degree and the number of points of \(C_1\) over each \(L_0\) are bounded by \(\deg C_1\). The subdivision cuts at vertical critical points, boundaries and zeros of implicit derivatives through order \(h\). Its endpoint intervals of length \(T^{-3}\) cost \(O_d(1)\) values by integral norm spacing. The remaining \(O_d(1+\log N)\) intervals have all derivatives through order \(h-1\) bounded after rescaling their lengths to one, by the finite-difference bound there. On a relative subinterval of length \(\lambda\) the divided-difference determinant and the second-place column bounds give
\[
 |\mathrm N\Delta|\ll_d T^{2d(d+1)}(T')^{2(d+1)}\lambda^M .
\]
Taking \(\lambda\) a sufficiently small constant times \((T^{2d(d+1)}(T')^{2(d+1)})^{-1/M}\) forces a proper cut of \(C_1\) in each interval, with boundedly many points. Since \(d(d+1)/M\to1/2\) and \((d+1)/M\to0\), the curve count is also \(N^{t_3/2+o(1)}\). Consequently its exponent is at most
\[
 \min(t_2/4,t_3/2)\le(2t_2+t_3)/10
 \le(3/2-3p-c)/10+o(1).
\]
Lower affine ranks cost \(N^{o(1)}\). Summing and taking \(p\downarrow5/16\) gives \(5/16+(3/16)/10=53/160\). \(\square\)

[PROVED] Let \(0\le s<3/32\), \(P\subset X\). For each fixed \(\eta<(3c-5s)/7\) sufficiently close to \((3c-5s)/7\) suppose that over each plus phase arc \(J\) of a partition of mesh \(B=N^{-c+\eta}\), all normalized conjugates of \(P\) lie within \(d=C_1 N^s B\) of one real affine two-plane \(T_J\), uniformly in \(J,N\). Then
\[
                       |P|\le N^{9/28+4s/7+o(1)}.                       \tag{2}
\]
In particular let \(P\) be contained in a rational affine six-flat in the eight rational coordinates of \(K^4\), with direction space \(V\) spanning \(K^4\) over \(K\). Set \(U=V\cap\sqrt2 V\). Let \(A\) be the normalized real linear map from \((U^+)^\perp\) to \((U^-)^\perp\) induced on differences in \(V\) by projecting at the two places and dividing by \(R_+,R_-\) respectively. Then \(\|A\|\le N^s\) implies (2).

*Proof.* In one plus arc the widths of normalized differences along its core tangent, core radius and two transverse axes are \(O(B,B^2,e,e)\), using \(B\ge e\) and the factor \(\sqrt{1-|P_{\Pi^\perp}q|^2}\) in the core projection. Since \(\eta<c/2\), the three-fold exterior products have norm \(O(Be^2)\).

Write \(T_J=a+L,\ a\perp L\), and \(r^2=(1-|a|^2)_+\). For any normalized conjugate \(v\) in the tube, \(|P_{L^\perp}v-a|\le d\); if occupied then \(|a|\le1+d\), \(\big||P_Lv|^2-r^2\big|\ll d\). Divide the angle of \(P_Lv\) into \(M\) equal sectors, assigning projection zero arbitrarily. If \(r\ge\sqrt d\), the sector widths along its two planar midpoint axes (tangent, radial) are \(O(r/M,r/M^2+d/r)\), by the preceding squared-radius bound and \(1-\cos t\ll t^2\). If \(r<\sqrt d\) they are \(O(\sqrt d/M,\sqrt d)\). Both complementary widths are \(O(d)\). Summation of the products of three distinct widths in either case bounds each three-fold wedge by
\[
                      O\big(d M^{-3}+d^2 M^{-1}+d^{5/2}\big).
\]
For instance, in the first case the product of both planar widths is \(O(r^2/M^3+d/M)\), and a single planar width is \(O(r/M+d/r)\), with \(d/r\le\sqrt d\).

For three integral differences based at an occupied point, the absolute norm of any coordinate minor of order three is at most
\[
 C_2(R_+R_-)^3 Be^2\big(d M^{-3}+d^2M^{-1}+d^{5/2}\big).
\]
With \(M=\lceil N^\theta\rceil\), its three exponent upper bounds are
\[
 2\eta+s-3\theta,\qquad 3\eta+2s-c-\theta,\qquad
 (7\eta+5s-3c)/2.
\]
Choose \(s<\eta<(3c-5s)/7\), then \((2\eta+s)/3<\theta<\eta\). The second exponent is negative since \(3\eta+2s-c<(2\eta+s)/3\); all minors vanish. Each pair of sectors has affine rank at most two over \(K\) and costs \(N^{o(1)}\) by E5. Thus the exponent is at most \(c-\eta+\theta\). Taking \(\theta\downarrow(2\eta+s)/3\), then \(\eta\uparrow(3c-5s)/7\), gives \(6c/7+4s/7\).

For the six-flat, \(V+\sqrt2V=K^4\), so \(\dim_{\mathbb Q}U=4\); multiplication by \(\sqrt2\) preserves \(U\). Thus \(U\) is a \(K\)-plane. A rational basis of \(V/U\) projects at each place to two real independent vectors because its lifts span \(K^4\) together with \(U\). These normalized projected bases determine \(A\). Differences in a plus arc have size \(O(B)\) after dividing by \(R_+\). Their normalized conjugates project to differences of size \(O(\|A\|B)\) modulo \(U^-\), giving the hypothesized affine plane. \(\square\)

[PROVED] In the six-flat of (2) let \(u_1,u_2\) be an \(O\)-basis of \(U\cap O^4\), and put \(N^y=|(u_1\wedge u_2)^+|\,|(u_1\wedge u_2)^-|\). For \(s\ge0,\ \|A\|\le N^s,\ y+s<1/4\),
\[
                          |P|\le N^{1/4+(y+s)/2+o(1)}.                  \tag{3}
\]

*Proof.* The basis exists since \(O\) is principal. Distinct quotient values of \(P\) differ by some \(v=z-z'\notin U\). A nonzero coefficient of \(u_1\wedge u_2\wedge v\) has integral norm of absolute value at least one. The two normalized projection distances \(d_\pm=|P_{(U^\pm)^\perp}v^\pm|/R_\pm\) satisfy
\[
  d_+d_-\ge (N^y R_+R_-)^{-1},\qquad d_-\le N^s d_+.
\]
Thus the plus quotient values have pairwise separation \(\gg \ell=N^{-1/4-(y+s)/2}\). They lie within \(O(e)\) of the orthogonal projection of the unit core circle, of parametric length at most \(2\pi\). Since \(e\le\ell\), cover the circle at intervals of length \(\ell\). Each projected interval and its \(O(e)\)-neighborhood fit in a radius-\(O(\ell)\) disc, containing \(O(1)\) quotients by separation. This gives \(O(1+\ell^{-1})\) distinct quotients. Each fibre lies in a real affine plane, and E5 gives (3). \(\square\)
