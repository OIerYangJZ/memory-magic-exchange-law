[PROVED] Let \(K=\mathbb Q(\sqrt2)\), \(\mathfrak o=\mathbb Z[\sqrt2]\), \(R\asymp N^{1/4}\), \(a=8/5\), \(\xi=1/100\), \(b=a-\xi\), \(e\asymp R^{-a}\), \(\lambda\asymp R^{-b}\). Let \(S\) consist of signed fixed-norm numerators \(w\) over a chordal \(e\)-cap at any \(x\), with phases in an interval of length \(\le\lambda\). Put \(z=2w\in\mathfrak o^4\), \(S_2=2S\), \(Q(z)=z\cdot z-4n_t\). There exists \(G\in K[Z_0,Z_1,Z_2,Z_3]_{\le2}\setminus KQ\) vanishing on \(S_2\).

*Proof.* Write \(R_j=2\sqrt{\sigma_j(n_t)}\asymp R\) and \(q_j=\sigma_j(z)/R_j\). On the unit sphere choose the fourteen monomials of degree at most two with the square of one specified coordinate omitted. Their residues modulo \((q\cdot q-1)\) form a basis in degrees \(\le2\). Their degrees sum to \(4+2\cdot9=22\). For fourteen rows from \(S_2\), let \(D\in\mathfrak o\) be their evaluation determinant on the unnormalized coordinates. Then \(|\sigma_2D|\ll R_2^{22}\).

Rotate the first embedding to axes given by the core radius and tangent at the phase midpoint, followed by two perpendicular axes. Write the resulting coordinates as \((1+r,s,u,v)\). Then
\[
 |r|\ll\lambda^2+e^2\ll\lambda^2,\qquad |s|\ll\lambda,\qquad
 |u|+|v|\ll e.
\]
Use the monomials in \((r,s,u,v)\) omitting \(s^2\). The relation is \(s^2=-2r-r^2-u^2-v^2\). The change of basis and its inverse are uniformly bounded by substitution, orthogonal rotation and reduction by the monic square relation. The exponent sums of \((r,s,u,v)\) in these fourteen monomials are \((6,4,6,6)\). Thus
\[
 |\mathrm N D|\ll (R_1R_2)^{22}\lambda^{16}e^{12}
 \ll R^{44-28a+16\xi}=R^{-4/5+16\xi}=o(1).
\]
Hence all fourteen-row determinants vanish. The kernel over \(K\) gives a nonzero combination of the original monomials on \(S_2\), independent of \(Q\) by its omitted square. \(\square\)

[PROVED] In the first embedding let \(T_1\) be rotation to the four preceding axes followed by division by \((R\lambda^2,R\lambda,Re,Re)\), respectively. Put \(T_2=R^{-1}I_4\) and
\[
 \|v\|_* =\max_{j=1,2}\|T_j\sigma_jv\|_\infty,\qquad
 \mu_i=\inf\{h:\dim_K\operatorname{span}_K\{v\in\mathfrak o^4:\|v\|_*\le h\}\ge i\}.
\]
There are \(K\)-independent \(v_i\in\mathfrak o^4\), \(\|v_i\|_*\le\mu_i\), and an absolute positive integer \(d_0\) such that
\[
 \prod_{i=1}^4\mu_i^2\asymp R^{-3\xi},\qquad
 z=\sum_i c_i v_i\in\mathfrak o^4,\quad \|z\|_*\ll1
 \quad\Longrightarrow\quad d_0 c_i\in\mathfrak o,\quad
 \max_j|\sigma_j c_i|\ll\mu_i^{-1}.
\]

*Proof.* The image lattice \(\Lambda=(T_1,T_2)(\mathfrak o^4)\subset\mathbb R^8\) has covolume
\[
 (2\sqrt2)^4|\det T_1\det T_2|\asymp (R^8\lambda^3e^2)^{-1}\asymp R^{-3\xi}.
\]
For its real cube minima \(\ell_1,\ldots,\ell_8\), \(\prod_j\ell_j\asymp\det\Lambda\). Indeed the lower bound follows by taking the determinant of eight independent lattice vectors at their minima. For the upper bound choose a rational flag \(V_i\) through successively independent shortest vectors, and a lattice basis adapted to \(V_i\cap\Lambda\) by saturation. On the cube of radius \(H\), reduce its lattice coordinates modulo nonincreasing powers of two \(2H/\ell_i<k_i\le4H/\ell_i\), \(H\to\infty\). For a collision with last differing coordinate \(i\), the difference divided by \(k_i\) lies in \(\Lambda\setminus V_{i-1}\) with cube norm less than \(\ell_i\), a contradiction. Comparing \(\prod k_i\) to the cube count \((2H)^8/(\det\Lambda)+O_\Lambda(H^7)\), by fundamental parallelepipeds, proves the upper bound.

Any \(2i-1\) independent integral lattice vectors have \(K\)-rank at least \(i\). Conversely \(i\) independent vectors over \(K\) together with their \(\sqrt2\)-multiples are independent over \(\mathbb Q\). Hence
\[
 \mu_i\le\ell_{2i-1}\le\ell_{2i}\le\sqrt2\mu_i.
\]
Choose the \(v_i\) successively at these \(K\)-minima. For \(V=(v_1,\ldots,v_4)\), \(D=\det V\ne0\),
\[
 1\le |\mathrm ND|
 =\frac{\prod_j|\det(T_j\sigma_jV)|}{|\det T_1\det T_2|}
 \ll\frac{\prod_i\mu_i^2}{|\det T_1\det T_2|}\ll1.
\]
Each transformed determinant is \(\ll\prod_i\mu_i\), and their product is \(\gg\prod_i\mu_i^2\), so each is \(\gg\prod_i\mu_i\). Cramer's rule in the transformed coordinates gives \(|\sigma_j c_i|\ll1/\mu_i\). In the original coordinates \(D c_i\in\mathfrak o\), so a common multiple of all integers \(1\le |\mathrm ND|\ll1\) gives \(d_0\). \(\square\)

[PROVED] For every \(S\) above,
\[
 |S|\le R^{19\xi/20+o(1)}
 \quad\text{or}\quad
 S\subset H_1\cup H_2
 \qquad(H_1,H_2\text{ affine }K\text{-hyperplanes}).
\]

*Proof.* Affine rank at most three gives one hyperplane. Otherwise fix \(z_0\in S_2\). The vectors \(z-z_0\) have \(\|z-z_0\|_*\ll1\) and span \(K^4\), so \(\mu_4\ll1\). Write \(z=z_0+V c\), \(t_i=\log_R(\mu_i^{-2})\). Then
\[
 t_1\ge t_2\ge t_3\ge t_4\ge-o(1),\quad \sum_i t_i=3\xi+o(1),
 \quad t_4\le3\xi/4+o(1).
\]
The polynomial \(F(c)=Q(z_0+Vc)\) has positive-definite quadratic part in both embeddings. Put \(G_0(c)=G(z_0+Vc)\). For \(s=c_4\), if \(G_0(\cdot,s)=u F(\cdot,s)\), then \(u\in K\) by comparison of quadratic coefficients, and \(G_0-uF=(c_4-s)A\) with \(A\ne0\) affine of degree at most one. All of \(S_2\) lies in the corresponding union of at most two hyperplanes.

Otherwise every occurring slice satisfies the two independent quadratic equations of the curve bound in `curves.md`. In that bound affine planes contain at most \(U=R^{o(1)}\) of these points by the fixed-norm circle estimate E5, transported by \(c\mapsto (z_0+Vc)/2\). With \(T\ll1+\mu_1^{-1}\), replacing coordinates by \(d_0c_i\), the bound \(O(U(1+T)^{53/100})\) gives \(R^{(53/200)t_1+o(1)}\) points per slice. The parameter \(d_0s\in\mathfrak o\) has both absolute values \(\ll\mu_4^{-1}\), so the fixed lattice in \(\mathbb R^2\) therefore gives \(O(1+\mu_4^{-2})\) values. Thus
\[
 \log_R |S|\le t_4+\tfrac{53}{200}t_1+o(1)
 \le \tfrac{159}{200}\xi+\tfrac{41}{200}t_4+o(1)
 \le \tfrac{759}{800}\xi+o(1)<\tfrac{19}{20}\xi+o(1).
 \qquad\square
\]
