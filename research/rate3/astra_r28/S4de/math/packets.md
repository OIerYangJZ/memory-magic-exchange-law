[PROVED] Let \(K=\mathbb Q(\sqrt2)\), \(O=\mathbb Z[\sqrt2]\), \(N=2^t\), \(a=2/5\), \(0<\eta<1/20\), \(s=a-\eta\), \(e=N^{-a}\), \(B=N^{-s}\). Let \(w\in O^4\) range over the doubled common-norm numerators of signed lifts, \(w\cdot w=n=4n_t\), \(R=\sqrt n\asymp N^{1/4}\), \(R'=\sqrt{n'}\asymp N^{1/4}\), \(q=w/R\). In a chordal \(e\)-cap about \(x=gk\bar g\), let \(J\) have phase length \(O(B)\) in the plane \(\Pi=g\operatorname{span}_{\mathbb R}(1,k)\). For every integer \(d\ge2\) with
\[
 \eta<\frac{d-1}{20(d+2)}
 \tag{1}
\]
there exists \(G\in K[w]_{\le d}\), not divisible by \(S=w\cdot w-n\), vanishing on the packet.

*Proof.* Rotate the first place to orthonormal axes of the core radius at the midpoint, its tangent, and the two perpendicular directions. Write \(q=(1-U,X,Y,Z)\). From \(|P_{\Pi^\perp}q|=|qk\bar q-x|/2\) and the sphere equation,
\[
 |X|\ll B,\quad |Y|+|Z|\ll e,\quad |U|\ll B^2,\qquad
 X^2=2U-U^2-Y^2-Z^2.
\]
A filtered basis on the unit sphere is \(X^iY^jZ^kU^l\) for \(i\le1,\ i+j+k+l\le d\). Set
\[
 I=\sum i=\binom{d+2}{3},\quad
 L=\sum l=\sum j=\sum k=\binom{d+3}{4}+\binom{d+2}{4}=\tfrac{d+1}{2}I,
 \qquad A=3L+I .
\]
The sums follow by grouping by \(i=0,1\) and summing the counts with \(l\ge m\) over \(m\ge1\). At both places take integral columns in the original coordinates through degree \(d\) with exponent of \(w_1\) at most one. For a square evaluation minor \(D\) using all columns, normalization costs \(R^A\) in the first place. Orthogonal substitution, translation and reduction by the omitted square in each frame give uniformly bounded changes of basis and inverses for fixed \(d\). Thus
\[
 |DD'|\ll_d (RR')^A B^{2L+I}e^{2L}
 \ll_d N^{-(L-I)/10+(2L+I)\eta}=o(1).
\]
Since \(D\in O\), all such minors vanish. The column kernel over \(K\) is nonzero and its nonzero polynomials have degree less than two in \(w_1\), whereas \(S\) is monic quadratic in \(w_1\). \(\square\)

[PROVED] For any fixed \(\eta\) as above, a packet of full affine rank has injective affine \(K\)-coordinates \(z_i\in O\), and bounds \(|z_i|,|z_i'|\le H_i\), such that
\[
 1\le H_1\le H_2\le H_3\le H_4,\qquad
 \prod_{i=1}^4 H_i^2\ll N^{3\eta}.
 \tag{2}
\]
The transformed norm equation has a representative \(Q\in O[z]\) of coefficient size \(N^{O(1)}\) at both places, defining a nonsingular ellipsoid. The polynomial \(G\) in (1) transforms to a polynomial outside \((Q)\).

*Proof.* Fix a point \(w_0\) of the packet. Differences at the first place have coordinate bounds \(O(RB^2),O(RB),O(Re),O(Re)\) in the preceding frame. At the second place they have norm \(O(R')\). Scale the frame coordinates of the lattice of linear forms \(u\in O^4\) by these four first-place scales and by \(R'\) at the second place. Its covolume is
\[
 (\sqrt8)^4 (RR')^4 B^3 e^2\asymp N^{3\eta}.
\]
For its real successive Euclidean minima \(\mu_1\le\cdots\le\mu_8\), the product is at most a constant times the covolume. Indeed choose shortest vectors successively outside the preceding real spans. In an orthonormal basis adapted to this flag divide coordinate \(i\) by \(\mu_i\). Every lattice vector with last nonzero coordinate \(i\) has original length at least \(\mu_i\), hence transformed length at least one. A ball of radius \(1/2\) injects up to null sets into the transformed lattice torus. For the successive minima outside preceding \(K\)-spans, \(\lambda_i\le\mu_{2i-1}\), since a \(K\)-space of dimension \(i-1\) spans at most \(2i-2\) real Minkowski dimensions. Choose independent integral forms \(u_i\) at these lengths and set \(z_i=u_i\cdot(w-w_0)\). Then \(|z_i|,|z_i'|\le C\lambda_i\), \(\prod\lambda_i^2\ll N^{3\eta}\). Full affine rank gives a nonzero pairing for \(u_1\), so \(C\lambda_1\ge1\) by its nonzero integral norm. This gives (2).

The matrix of the \(u_i\) has entries of size \(N^{O(1)}\) at both places by the scaling and (2). Its determinant is nonzero, and multiplying the transformed equation by its square clears denominators by the adjugate formula. The centre \(w_0\), radii, and adjugate entries have polynomial height. Invertibility preserves the ellipsoid and nondivisibility. \(\square\)
