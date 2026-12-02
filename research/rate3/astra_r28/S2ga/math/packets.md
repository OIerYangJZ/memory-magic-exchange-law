[PROVED] \(K=\mathbb Q(\sqrt2)\), \(\mathfrak o=\mathbb Z[\sqrt2]\), \(\sigma_1=1\), \(\sigma_2={}'\), \(N=2^t\),
\[
 a=\frac25,\qquad \eta=\frac1{80},\qquad s=a-\eta=\frac{31}{80},\qquad e=N^{-a},\qquad B=\kappa N^{-s}.
\]
Let \(\mathcal G_t\) be the dyadic Clifford parity ball, \(k=e_3\) the pure unit quaternion, \(D_t=\{R_g k:g\in\mathcal G_t\}\), \(\pi(q)=qk\bar q\) for \(|q|=1\). Its signed unit lifts have distinct doubled numerators \(w\in\mathfrak o^4\) with
\[
  w\cdot w=4n_t,\qquad n_t=
  \begin{cases}
    2^{t/2}&2\mid t,\\
    (2+\sqrt2)2^{(t-1)/2}&2\nmid t,
  \end{cases}
  \qquad R_i=2\sqrt{\sigma_i n_t}\asymp N^{1/4},\qquad q=w/R_1 .
\]
Indeed a numerator at distance \(j\le t,\ j\equiv t\bmod2\), of norm \(n_j\) in the quaternion order \(\mathcal O\subset\tfrac12\mathfrak o^4\) (24B B5, 25D D0.3), is multiplied by \((\sqrt2)^{(t-j)/2}\) before doubling. Equality of doubled numerators implies equality of signed lifts.
\[
 x=\pi(g),\quad |g|=1,\quad \Pi_x=g\,\mathrm{span}_{\mathbb R}(1,k),\quad
 \theta(q)=\arg_{(g,gk)}P_{\Pi_x}q,\quad
 \mathcal W(x,I)=\{w:|\pi(q)-x|\le e,\ \theta(q)\in I\}.
\]
There is an absolute \(0<\kappa<1\) such that for \(|I|\le B\) there exists \(G\in K[w_1,\ldots,w_4]_{\le2}\setminus K S\), \(S(w)=w\cdot w-4n_t\), with \(G|_{\mathcal W(x,I)}=0\).

Indeed \(|P_{\Pi_x^\perp}q|=|\pi(q)-x|/2\) by quaternion multiplication. In the frame of the midpoint radius and tangent of \(I\) and two orthogonal transverse axes, write \(q=(1-U,X,Y,Z)\). Then
\[
 |X|\ll B,\quad |Y|+|Z|\ll e,\quad |U|\ll B^2,\quad X^2=2U-U^2-Y^2-Z^2 .
\]
Take the \(14\) monomials of degree \(\le2\) omitting \(w_1^2\). Their degree sum is \(22\). For \(14\) rows let \(\Delta\in\mathfrak o\) be their evaluation determinant. On the unit sphere the corresponding monomials in the rotated translated coordinates omitting \(X^2\) give another basis. In both directions the basis coefficients are bounded by substitution and monic elimination. The sums of the exponents of \(X,Y,Z,U\) are \(4,6,6,6\). Hence
\[
 |\mathrm N_{K/\mathbb Q}\Delta|
 \ll (R_1R_2)^{22} B^{16}e^{12}
 \le C\kappa^{16}N^{11-16s-12a}=C\kappa^{16}
\]
with absolute \(C\) whenever \(e\le B\). Choose \(\kappa\) with \(C\kappa^{16}<1\); then \(e\le B\) for large \(t\). Thus the evaluation rank is \(<14\) over \(K\), including \(|\mathcal W|<14\). The omitted square excludes a nonzero multiple of \(S\). \(\square\)

[PROVED] Uniformly in \(x,I\) as above there exist at most two affine \(K\)-hyperplanes \(H_i\) such that
\[
 \#\big(\mathcal W(x,I)\setminus\textstyle\bigcup_i H_i\big)
 \ \le\ N^{15\eta/16+o(1)}.                                      \tag{1}
\]

If the affine rank is at most three, take one containing hyperplane. Otherwise fix \(w_0\in\mathcal W(x,I)\). Put \(d=(R_1B^2,R_1 B,R_1 e,R_1 e)\) in the ordered axes \(U,X,Y,Z\). If \(O\) gives those orthonormal coordinates, the differences \(\Delta w=w-w_0\) satisfy \(|(O\Delta w)_j|\ll d_j,\ |(\Delta w)'|\ll R_2\).
Use the lattice
\[
 \Lambda=\big\{T(u,u')=\big(\mathrm{diag}(d)\,O u,\ R_2u'\big):u\in\mathfrak o^4\big\},\qquad
 \mathrm{covol}\,\Lambda\asymp(R_1R_2)^4 B^3 e^2\asymp N^{3\eta}.
\]
For its successive Euclidean minima \(\mu_1,\ldots,\mu_8\), choose a shortest vector outside each preceding real span. In orthonormal coordinates adapted to this flag, divide coordinate \(j\) by \(\mu_j\). A lattice vector with last nonzero coordinate \(j\) had norm \(\ge\mu_j\), so the rescaled lattice has minimum \(\ge1\). Packing the ball of radius \(1/2\) modulo that lattice gives \(\prod_j\mu_j\ll \mathrm{covol}\,\Lambda\).
Choose \(u_1,\ldots,u_4\) successively shortest outside preceding \(K\)-spans for \(\lambda_i=|T(u_i,u_i')|\). Since \(2i-1\) independent real lattice vectors have \(K\)-rank at least \(i\),
\[
 \lambda_1\le\cdots\le\lambda_4,\qquad \lambda_i\le\mu_{2i-1},\qquad
 \prod_{i=1}^4\lambda_i^2\ll N^{3\eta}.
\]
Set \(z_i=\langle u_i,w-w_0\rangle\in\mathfrak o\). Then \(|z_i|+|z_i'|\ll\lambda_i\). Some \(z_1\ne0\) by affine rank four, whence \(\lambda_1\gg1\). For \(h_i=\max(1,\lambda_i)^2\) this gives \(\prod_i h_i\ll N^{3\eta}\). There are \(O(h_1)\) values of \(z_1\), since distinct first coordinates in this range are separated by \(\gg1/\lambda_1\) by the norm of their difference.

Under the invertible affine change \(w\mapsto z\), denote the two quadrics by \(S_0,G_0\). In a slice \(z_1=c\), the homogeneous quadratic part of \(S_{0,c}\) is positive definite at both embeddings. If \(G_{0,c}=b S_{0,c}\), the coefficient of \(z_2^2\) fixes \(b\in K\) independently of \(c\). Then \(z_1-c\mid G_0-bS_0\ne0\), hence at most two such slices occur. In any other slice with at least two points the first real section of \(S_{0,c}\) is a nonsingular ellipsoid. A quadratic vanishing on it is proportional to \(S_{0,c}\), by diagonalizing to the unit sphere and evaluating at \(\pm e_i,(e_i+e_j)/\sqrt2\). Each planar part pulls back to an affine plane on the original norm shell and contains \(N^{o(1)}\) points by Appendix E, Lemma E5 (any three distinct points on the section sphere span a plane). The estimate in \(\mathtt{curve.md}\) with \(T\asymp\max(2,\lambda_4)\) gives \(O_\epsilon(T^{1/2+\epsilon})+N^{o(1)}\) points per remaining slice. Since \(h_4\ll N^{3\eta}\), this is \(\le N^{o(1)}h_4^{1/4}\) uniformly.

For \(v=1/4\), \(h_1\le h_4,\ 3v\le1\) imply
\[
 h_1h_4^v\le(h_1^3h_4)^{(1+v)/4}\le \Big(\prod_i h_i\Big)^{(1+v)/4}
 \ll N^{3\eta(1+v)/4}= N^{15\eta/16}.
\]
Summing the slices proves (1). \(\square\)
