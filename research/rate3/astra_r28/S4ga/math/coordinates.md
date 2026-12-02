[PROVED] Put \(K=\mathbb Q(\sqrt2)\), \(O_K=\mathbb Z[\sqrt2]\), \(N=2^t\), \(R=\sqrt{\sigma_1(n_t)}\asymp N^{1/4}\), \(a=8/5\), \(e=N^{-2/5}\), \(\lambda=R^{-a+\xi}\), \(0<\xi\le1/5\). Use the Clifford order \(\mathcal O\) and the doubled signed fixed-norm numerators \(z=2w\in O_K^4\) of D0.3. For a chordal \(e\)-cap and a phase interval \(J\) of length \(O(\lambda)\), write \(Z_J\) for its doubled numerators, \(Q(z)=z\cdot z-4n_t\). If \(Z_J\) spans affine \(K^4\), there are invertible affine \(K\)-coordinates \(x_i\) on \(Z_J\) such that
\[
 x_i\in O_K,\qquad |\sigma_jx_i|\ll R^{t_i/2}\quad(j=1,2),\qquad
 t_1\ge t_2\ge t_3\ge t_4\ge0,\qquad \sum_i t_i\le 3\xi+O(1/\log R).
\]
The equation \(Q=0\) becomes an integral quadratic equation \(F=0\) with nonsingular projective closure and positive definite leading quadratic form at both places. For any degree bound \(D\), a polynomial \(P\notin(Q)\) of degree \(\le D\) and integral coefficients bounded by \(R^{O_D(1)}\) at both places becomes one of the same degree bound and height bound outside \((F)\), after clearing denominators. In either set of affine coordinates each real plane in the first embedding contains at most \(R^{o(1)}\) points of the packet.

*Proof.* The normalized Hopf fibre over the cap centre is the unit circle in a real plane \(\Pi\), and \(|P_{\Pi^\perp}(w/R)|\le e/2\). Relative to the core radius and tangent at the phase midpoint and two perpendicular unit axes, the first-place widths of \(Z_J\) are bounded by constant multiples of
\[
 R\lambda^2,\ R\lambda,\ Re,\ Re .
\]
Indeed the projected radius is \(1+O(e^2)\) in unit coordinates and the change in its radial component is \(O(\lambda^2)\). All second-place widths are \(O(R)\) since \(\sqrt{\sigma_2(n_t)}\asymp R\).

Let \(T\) on the two real spaces of linear forms take components in these frames and multiply by the corresponding eight widths, using \(R\) at the second place. The image \(\Lambda=T(O_K^4)\) of the two-place lattice has covolume
\[
 (2\sqrt2)^4R^8\lambda^3e^2\asymp R^{3\xi}.
\]
Let \(b_1\le\cdots\le b_8\) be the Euclidean real successive minima, obtained by successively taking shortest vectors outside the previous real span. In an orthonormal basis adapted to their flag, divide coordinate \(i\) by \(b_i\). A nonzero lattice vector whose last nonzero coordinate is \(i\) had norm at least \(b_i\). The transformed lattice therefore has minimum at least one. Its quotient contains an injectively projected open ball of radius \(1/2\), giving \(\prod_i b_i\ll\operatorname{covol}(\Lambda)\).

Choose successive vectors outside the previous \(K\)-span with minimal transformed length \(\lambda_i'\). At least \(i\) among the first \(2i-1\) real independent vectors are \(K\)-independent, since a \(K\)-plane of dimension \(i-1\) has real dimension at most \(2i-2\) after both embeddings. Thus \(\lambda'_i\le b_{2i-1}\) and \(\prod_i(\lambda_i')^2\ll R^{3\xi}\). Reorder the corresponding integral rows \(n_i\) by decreasing length \(L_i\). For \(z_0\in Z_J\) put \(x_i=n_i\cdot(z-z_0)\). Both absolute values of this integral pairing are \(O(L_i)\). Full affine rank implies that each row has a nonzero pairing, of absolute norm at least one. Hence \(L_i\gg1\), and \(t_i=\log_R\max(1,L_i)^2\) has the required bounds.

Write \(U=(n_i)_{i=1}^4\). Both embeddings of its entries are bounded by \(R^{O(1)}\), by the lower bounds on the eight widths and \(L_1\ll R^{O(1)}\). Substitution of \(z=z_0+U^{-1}x\) followed by multiplication by \((\det U)^2\) for \(Q\), or by \((\det U)^D\) for \(P\), gives the asserted integral coefficients. The first multiplier is positive at both places, and the projective change is invertible. An affine plane pulls back to an affine plane of numerators. Three distinct points of a positive-radius sphere cannot be collinear, so the verified fixed-norm circle bound E5 applies whenever the plane contains at least three points. \(\square\)
