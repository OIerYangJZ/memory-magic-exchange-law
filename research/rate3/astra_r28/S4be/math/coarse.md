[PROVED] Let \(K=\mathbb Q(\sqrt2)\), \(\mathfrak o=\mathbb Z[\sqrt2]\), and \(w\in\{w\in\mathcal O:w\cdot w=n_t\}\), with \(\mathcal O\subset\tfrac12\mathfrak o^4\) as in Appendix E. Write \(\sigma_1,\sigma_2\) for the two embeddings and \(R=\sqrt{\sigma_1 n_t}\asymp\sqrt{\sigma_2 n_t}\asymp 2^{t/4}\). For any real two-plane \(\Pi\), let \(\mathcal C=\Pi\cap S^3\), and let \(s(w)\) be the argument of \(P_\Pi\sigma_1w\) in an orthonormal basis of \(\Pi\). Set
\[
 a=8/5,\qquad \xi=1/25,\qquad e=R^{-a},\qquad \lambda=R^{-a+\xi}.
\]
For fixed \(C_0>0\) and any interval \(J\) of length \(\le C_0\lambda\), let
\[
 S=\{w:\operatorname{dist}(\sigma_1w/R,\mathcal C)\le C_0e,\ s(w)\in J\}.
\]
Uniformly in \(\Pi,J\), either \(\#S\le R^{19\xi/20+o(1)}\) or \(S\) is contained in the union of at most two affine \(K\)-hyperplanes.

*Proof.* Put \(z=2w,\ R_j=2\sqrt{\sigma_jn_t},\ Q(z)=z\cdot z-4n_t\). Use the fourteen monomials of degree \(\le2\) omitting \(z_3^2\) (indices \(0,1,2,3\)). For any fourteen points, their evaluation determinant \(\Delta\) belongs to \(\mathfrak o\), with \(|\sigma_2\Delta|\ll R_2^{22}\), since the sum of the degrees is \(22\). Rotate the unit coordinates \(\sigma_1z/R_1\) to the radial and tangent directions at the midpoint of \(J\) and two axes of \(\Pi^\perp\). The coordinates become \((1+p,l,u,v)\), where
\[
 |p|\ll \lambda^2,\quad |l|\ll\lambda,\quad |u|+|v|\ll e,\qquad
 l^2=-2p-p^2-u^2-v^2 .
\]
Indeed the in-plane length is \(\sqrt{1-u^2-v^2}\), and the phase displacement is \(O(\lambda)\). By substitution and the displayed relation, each original normalized monomial is a combination with bounded coefficients of the fourteen monomials in \(p,l,u,v\) omitting \(l^2\). Their column bounds have product \(O(\lambda^{2\cdot6+4} e^{6+6})\). Thus
\[
 |\operatorname N_{K/\mathbb Q}\Delta|
 \ll (R_1R_2)^{22}\lambda^{16}e^{12}
 \ll R^{44-28a+16\xi}=R^{-4/25}.
\]
For large \(R\) all such determinants vanish. There is a nonzero polynomial \(G\) in the span over \(K\) of the fourteen original monomials with \(G(2S)=0\). The coefficient of \(z_3^2\) gives \(G\notin KQ\).

Let \(A_1\) rotate to the same four physical axes and divide the resulting coordinates by \(R\lambda^2,R\lambda,Re,Re\), respectively. Set \(A_2=R^{-1}I\). With
\[
 \Lambda=\{(A_1\sigma_1v,A_2\sigma_2v):v\in\mathfrak o^4\},
 \qquad \|v\|_*=\max_{j=1,2}\|A_j\sigma_jv\|_\infty ,
\]
one has
\[
 d_\Lambda=\operatorname{covol}\Lambda
 =(2\sqrt2)^4|\det A_1\det A_2|\asymp R^{-8}\lambda^{-3}e^{-2}=R^{-3\xi},
 \qquad \|z-\widetilde z\|_*\ll1\quad(z,\widetilde z\in2S).
\]
Let \(\ell_1,\ldots,\ell_8\) be the successive minima of \(\Lambda\) in the cube. Then \(\prod_j\ell_j\asymp d_\Lambda\). For the lower bound take the determinant of independent vectors realizing the minima. For the upper bound let \(U_i\) be the flag obtained by adjoining at each step a shortest lattice vector outside \(U_{i-1}\), of length \(\ell_i\). Take a lattice basis adapted to the flag: each \(\Lambda\cap U_i\) is saturated in \(\Lambda\cap U_{i+1}\), with infinite cyclic quotient. For \(M\) large let \(k_i\) be the smallest power of two strictly greater than \(2M/\ell_i\). Two lattice points in \([-M,M]^8\) congruent in each basis coordinate modulo \(k_i\) must coincide. Otherwise, for the last differing coordinate \(j\), their difference divided by \(k_j\) belongs to \(\Lambda\setminus U_{j-1}\) and has norm \(<\ell_j\), since \(k_j\mid k_i\) for \(i\le j\). Counting residues and using translates of a fixed fundamental parallelepiped gives
\[
 (2M)^8/d_\Lambda+O_\Lambda(M^7)\le\prod_i k_i\le(4M)^8/\prod_i\ell_i .
\]

Let \(\mu_i\) be the least radius containing \(i\) vectors independent over \(K\) in \(\mathfrak o^4\) for \(\|\cdot\|_*\). A \(K\)-linearly independent \(i\)-tuple together with its \(\sqrt2\)-multiples is independent over \(\mathbb Q\). Any \(2i-1\) vectors independent over \(\mathbb Q\) have \(K\)-rank at least \(i\). Consequently
\[
 \mu_i\le\ell_{2i-1}\le\ell_{2i}\le\sqrt2\,\mu_i,\qquad
 \prod_{i=1}^4\mu_i^2\asymp d_\Lambda .
\]
Choose independent columns \(v_i\) at the four \(K\)-minima, \(V=(v_1,\ldots,v_4)\). For \(D=\det V\), Hadamard's inequality in each embedding gives
\[
 1\le |\mathrm ND|
 =\frac{\prod_j|\det(A_j\sigma_j V)|}{|\det A_1\det A_2|}
 \ll \frac{\prod_i\mu_i^2}{d_\Lambda}\ll1.
\]
Both \(|\det(A_j\sigma_j V)|\asymp\prod_i\mu_i\), by the individual upper bounds and the product lower bound. For \(\|x\|_*\ll1,\ x\in\mathfrak o^4,\ x=Vc\), Cramer's rule now gives
\[
 |\sigma_j c_i|\ll\mu_i^{-1},\qquad Dc_i\in\mathfrak o,\qquad d_0c_i\in\mathfrak o ,
\]
where the absolute integer \(d_0\) is a common multiple of the possible integers \(|\mathrm ND|\).

If the affine \(K\)-rank of \(2S\) is at most three there is one hyperplane. Otherwise fix \(z_0\in2S\), write \(z=z_0+Vc\), and put \(t_i=\log_R\mu_i^{-2}\). The differences span \(K^4\), so \(\mu_4\ll1\) and
\[
 t_1\ge t_2\ge t_3\ge t_4\ge-o(1),\qquad
 \sum_i t_i=3\xi+o(1),\qquad t_4\le3\xi/4+o(1).
\]
Let \(F(c)=Q(z_0+Vc)\), \(P(c)=G(z_0+Vc)\). If for some occurring \(s=c_4\) the restrictions obey \(P(\cdot,s)=bF(\cdot,s)\), then \(b\in K\) and \(P-bF=(c_4-s)A(c)\) for a nonzero affine polynomial \(A\). This gives at most two hyperplanes for \(2S\) and hence for \(S\).

In every other case slice at \(c_4=s\). The two restricted equations are independent, and the quadratic part of \(F(\cdot,s)\) is positive definite at both real places. In the three coordinates \(d_0(c_1,c_2,c_3)\) the points are integral and have both embeddings in \([-T,T]^3\) with \(T\ll1+\mu_1^{-1}\). Any real affine plane in the first embedding of the slice maps into an affine plane in the original coordinates of \(w\). By Appendix E, Lemma E5, it contains at most \(U=R^{o(1)}\) points: three noncollinear points span the plane, and a line meets the sphere in at most two points. The bound of \(\texttt{curves.md}\) therefore gives \(\ll U+(1+T)^{53/100}\) points per slice. The lattice of the two embeddings of \(d_0s\) has fixed covolume and positive minimum distance, so \(\ll1+\mu_4^{-2}\) slices occur. Thus
\[
 \log_R\#S\le t_4+\tfrac{53}{200}t_1+o(1)
 \le\tfrac{159}{200}\xi+\tfrac{41}{200}t_4+o(1)
 \le\tfrac{759}{800}\xi+o(1)<\tfrac{19}{20}\xi .
 \qquad\square
\]
