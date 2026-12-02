[PROVED] Put \(K=\mathbb Q(\sqrt2)\), \(\mathfrak o=\mathbb Z[\sqrt2]\), \(a=8/5\), \(R\asymp N^{1/4}\), \(e=N^{-2/5}\asymp R^{-a}\), and \(Q(Z)=Z\cdot Z-4n_t\). Let \(D\ge2\) and
\[
             0<\xi<\frac{D-1}{5(D+2)},\qquad \lambda=R^{-a+\xi}.
\]
For every critical cap and phase interval of length \(O(\lambda)\), the doubled signed fixed-norm numerators \(z=2w\in\mathfrak o^4\) in that interval satisfy
\[
 P_D(z)=0,\qquad
 P_D\in\mathfrak o[Z_1,Z_2,Z_3,Z_4]_{\le D}\setminus(Q),\qquad
 \max_{j,\alpha}|\sigma_j([Z^\alpha]P_D)|\ll_D R^{Dh_D},
 \qquad h_D=\binom{D+3}{3}+\binom{D+2}{3}
\]
for all sufficiently large \(R\). In particular each fixed \(0<\xi<1/5\) is admissible for some fixed \(D\).

*Proof.* Put \(R_j=2\sqrt{\sigma_j(n_t)}\asymp R\), \(q_j=\sigma_j(z)/R_j\). Division by the monic \(Z_2^2\) relation in \(Q\) gives an independent spanning family of the degree-\(\le D\) quotient, the monomials with exponent of \(Z_2\) at most one. Reduction preserves the degree filtration. Let \(B_D\) be the sum of the second exponents, \(A_D\) the sum for each single other coordinate, and \(S_D\) the sum of the total degrees in this family. Counting three-variable monomials of degree at most \(D\) and \(D-1\) gives
\[
 B_D=\binom{D+2}{3},\qquad
 A_D=\binom{D+3}{4}+\binom{D+2}{4}
     =\frac{D+1}{2}B_D,\qquad S_D=3A_D+B_D .
\]
Indeed the sum of one exponent in three-variable monomials of degree at most \(m\) is \(\sum_{j=1}^m\binom{m-j+3}{3}=\binom{m+3}{4}\).

Take the evaluation determinant \(\Delta\in\mathfrak o\) of these \(h_D\) monomials on any \(h_D\) rows. At the second embedding \(|\sigma_2\Delta|\ll_D R_2^{S_D}\). At the first embedding take out \(R_1^{S_D}\) and rotate \(q_1\) into core radius and tangent axes at the interval midpoint, followed by two perpendicular axes. Write these coordinates as \((1+r,s,u,v)\); then
\[
 |s|\ll\lambda,\qquad |u|+|v|\ll e,\qquad |r|\ll\lambda^2+e^2\ll\lambda^2.
\]
In \((r,s,u,v)\) again use all monomials of degree at most \(D\) with \(s\)-exponent at most one. They are a basis by the monic relation \(s^2=-2r-r^2-u^2-v^2\). The transitions in both directions have coefficients \(O_D(1)\): apply the affine orthogonal change or its inverse and reduce successive powers of the omitted square. Thus the determinant in the original normalized monomials is bounded by \(O_D(1)\) times the determinant in the rotated and translated monomials, in absolute value. Bounding the latter column by column gives, with \(b=a-\xi\),
\[
 \begin{aligned}
 |\operatorname N_{K/\mathbb Q}\Delta|
 &\ll_D (R_1R_2)^{S_D}\lambda^{2A_D+B_D}e^{2A_D}\\
 &\ll_D R^{(6-2a-2b)A_D+(2-b)B_D}\\
 &=R^{B_D((D+2)\xi-(D-1)/5)}\,O_D(1)=o(1).
 \end{aligned}
\]
Every such determinant vanishes. Let \(m<h_D\) be the evaluation rank, including the case of fewer than \(h_D\) rows. If \(m=0\), take \(P_D=1\). Otherwise choose \(m\) independent rows and \(m\) independent columns on these rows. Adjoin one further column. The signed \(m\)-column minors of this \(m\times(m+1)\) matrix give a nonzero kernel vector, extended by zeros on the omitted columns. The selected rows span every row over \(K\); hence the corresponding polynomial vanishes on the full set. All minors are integral and bounded at both places by \(O_D(R^{Dm})\). The monomial independence modulo \(Q\) gives \(P_D\notin(Q)\). \(\square\)
