[PROVED] \(K=\mathbb Q(\sqrt2),\ O=\mathbb Z[\sqrt2],\ N=2^t,\ a=2/5,\ e=N^{-a},\ B=eN^\eta\).
Let \(w\) denote the doubled signed numerator of D0.3, \(S=w\cdot w-4n_t\), \(R_i=2\sqrt{\sigma_i n_t}\asymp N^{1/4}\). For \(d\ge2\) fixed,
\[
 0<\eta<\eta_d=\frac{d-1}{20(d+2)}
 \quad\Longrightarrow\quad
 J\subset V(S,G),\qquad G\in K[w]_{\le d}\setminus(S)
 \tag{P1}
\]
for every cap of chordal radius \(e\), every phase packet \(J\) of length \(O(B)\), and all sufficiently large \(t\).

*Proof.* Write \(\Pi=g\langle1,k\rangle_{\mathbb R}\), \(\pi(g)=x\), \(q=\sigma_1w/R_1\). By D0.2–D0.3,
\[
 |P_{\Pi^\perp}q|=|\pi(q)-x|/2\le e/2.
\]
In the orthonormal frame of the core radius and tangent at the packet midpoint and their orthogonal complement write \(q=(1-U,X,Y,Z)\). Then
\[
 |X|\ll B,\quad |Y|+|Z|\ll e,\quad
 0\le U=1-\sqrt{1-|P_{\Pi^\perp}q|^2}\cos(\theta-\theta_0)\ll B^2 .
\]
In the quotient use \(X^2=2U-U^2-Y^2-Z^2\). Monic division in \(X\) preserves the degree filtration and gives the unique remainder in
\(\mathcal B_d=\{X^iY^jZ^kU^l:i\le1,\ i+j+k+l\le d\}\), with nonnegative indices. In unrotated coordinates use the same exponent set, with one fixed coordinate truncated at exponent one. In unit coordinates, each transition is an affine substitution with coefficients of modulus \(\le1\), followed by monic division. Substituting the inverse rotation and inverse translation and taking the unique remainder gives the inverse transition. At most \(O_d(1)\) coefficient operations on bounded integers and rotation entries occur in either direction. Thus both matrix norms are \(O_d(1)\), independently of \(R_i,x,\theta_0\).
\[
\begin{aligned}
 h&=\binom{d+3}3+\binom{d+2}3=\frac{(d+1)(d+2)(2d+3)}6,\\
 I=\sum i&=\binom{d+2}3,\qquad
 L=\sum j=\sum k=\sum l=\binom{d+3}4+\binom{d+2}4=\tfrac{d+1}{2}I,\\
 s_d&=I+3L.
\end{aligned}
\]
Indeed for three unrestricted variables of total degree \(\le b\) the sum of the first exponent is \(\sum_{r=1}^b\binom{b-r+3}3=\binom{b+3}4\). For any \(h\) rows let \(\Delta\in O\) be the ordinary evaluation determinant. At place \(i\) extract \(R_i^{s_d}\) from the columns. Change the unit basis only at place one. The determinant product bound gives
\[
 |\sigma_1\Delta|\ll_d R_1^{s_d}B^{I+2L}e^{2L},\qquad
 |\sigma_2\Delta|\ll_d R_2^{s_d},\qquad
 |\mathrm N\Delta|\ll_d N^{(I-L)/10+(I+2L)\eta}.
\]
The exponent is \((I+2L)(\eta-\eta_d)\). An integer of modulus \(o(1)\) vanishes. All full minors vanish, also vacuously for \(\#J<h\). A nonzero \(K\)-kernel vector gives \(G\), and monic division by the unscaled sphere relation gives \(G\notin(S)\). \(\square\)

[PROVED] If \(J\) has affine rank four, there are invertible affine \(K\)-coordinates \(z_i\in O\) on \(J\) with
\[
 |\sigma_j z_i|\le H_i=N^{t_i/2},\quad
 H_1\ge H_2\ge H_3\ge H_4\ge2,\qquad
 \sum_i t_i\le3\eta+O(1/\log N).
 \tag{P2}
\]
In these coordinates the sphere has an integral equation of both-place coefficient height \(N^{O(1)}\), positive definite affine quadratic part at both places, and every real affine plane contains \(N^{o(1)}\) packet points.

*Proof.* Fix \(w_0\in J\). On the two-place lattice of linear forms \(l\in O^4\) scale the first orthonormal frame by \((R_1B^2,R_1B,R_1e,R_1e)\) and the second by \(R_2\). Its covolume is \((2\sqrt2)^4(R_1R_2)^4B^3e^2\asymp N^{3\eta}\). For its successive Euclidean minima \(\mu_1\le\cdots\le\mu_8\), choose a flag by successively adjoining a shortest vector outside the previous span. In orthonormal flag coordinates, a vector with last nonzero coordinate \(j\) has length at least \(\mu_j\). Division of coordinate \(i\) by \(\mu_i\) makes every nonzero length at least one. Packing disjoint open half-unit balls modulo the scaled lattice yields \(\prod_i\mu_i\ll N^{3\eta}\).
A \(K\)-space of dimension \(i-1\) contains at most \(2i-2\) rationally independent forms. Thus one can choose \(K\)-independent \(l_i\) of scaled lengths \(\lambda_i\le\mu_{2i-1}\), with \(\prod_i\lambda_i^2\ll N^{3\eta}\).
For \(z_i=l_i(w-w_0)\) each embedding has modulus \(\ll\lambda_i\). Full affine rank gives a nonzero such pairing for each \(i\), so \(1\ll\lambda_i^2\) by the norm. Reorder the forms by \(H_i=\max(2,C\lambda_i)\). This proves (P2). The entries of the form matrix \(L_0\) have both-place size \(N^{O(1)}\) by the widths and (P2). Substitute \(w=w_0+L_0^{-1}z\) into \(S\), multiplying by \((\det L_0)^2\). The adjugate gives the height bound and the square preserves positivity. Undoing the affine map and doubling takes each real plane to a plane in the fixed-norm shell. E5 applies if three noncollinear points occur, and a line cuts the sphere at most twice. \(\square\)

[PROVED] Under (P1) there exist \(k_J\le d\) affine hyperplanes with
\[
 \#\left(J\setminus\bigcup_{\ell=1}^{k_J}H_{J,\ell}\right)
       \le N^{3\eta/4+o(1)} .
 \tag{P3}
\]

*Proof.* Affine rank \(\le3\) takes one hyperplane. Otherwise homogenize in (P2). Each component meeting \(J\) contains an affine point and hence satisfies \(V\not\subset\{x_0=0\}\). By (A1) the component degrees are \(2j\), with \(\sum j\le d\), so the \(j=1\) components require at most \(d\) hyperplanes. If their \(K\)-points span a real hyperplane its equation descends by row reduction. Points of smaller rank fit in a real hyperplane as well. A nonstable component or an extra interpolated relation costs a curve union of bounded degree by (A1). For the other components choose the height-bounded integral representative of degree \(j\) from (A1). Write \(u=t_2,\ v=t_3,\ s=t_4,\ T=2u+v+s\le3\eta+O(1/\log N)\). By (A4) the curve cost is \(N^{u/4+o(1)}\).
For degree four (G2) gives exponent \((u+s)/2\le T/4\). For degree \(m\ge6\), (R1), (G3) and slicing by \(z_4\) give the smaller of
\[
 s+u/4,\qquad
 \max\{(u+v)/\sqrt m,\ (u+v)/(2\sqrt m)+u/4\}.
\]
Indeed there are \(O(N^s)\) slice values by H3, and a hyperplane containing the surface would cut on the quadric a surface of degree at most two. Each slice costs \(N^{u/4+o(1)}\) by (A4). Now \(2(u+v)/\sqrt m+u\le T\). If \(4s+u>T\), then \(3s>u+v\), and
\[
 T>(7u+4v)/3\ge5(u+v)/3\ge4(u+v)/\sqrt6
\]
by \(u\ge v\) and \(25\cdot6\ge144\). This proves (P3) for fixed \(d,\eta\), uniformly over the packet. \(\square\)

[PROVED] For each fixed \(d\) and \(0<\eta<a\), the determinant scale in (P1) is attained up to \(d\)-dependent factors by independent real sphere rows at the two places.

*Proof.* Take \(X=Bx,\ Y=ey,\ Z=ez\) in a fixed small cube and \(U=(X^2+Y^2+Z^2)/(1+\sqrt{1-X^2-Y^2-Z^2})\). Then \(U/B^2\to x^2/2\) uniformly. Dividing each chart column by \(B^{i+2l}e^{j+k}\) gives limits \(2^{-l}x^{i+2l}y^jz^k\) with distinct exponent triples. Their evaluations span \(\mathbb R^h\), since a polynomial zero throughout the cube has zero coefficients. Fix \(h\) independent rows. The inverse transition determinant is bounded above and below away from zero. At place two, subtracting the two values of a vanishing reduced polynomial \(A+XB\) above an open three-ball gives \(B=0\), and then \(A=0\). Choose \(h\) independent rows there. Restoring the radii gives the asserted scale. In particular \(\sup_d\eta_d=1/20\). \(\square\)
