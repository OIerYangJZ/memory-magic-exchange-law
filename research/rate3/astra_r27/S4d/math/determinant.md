[PROVED] Let \(R=\mathbb Z[\sqrt2]\), \(K=\mathbb Q(\sqrt2)\), \(N=2^t\), \(e=N^{-2/5}\), \(m=\lceil N^{1/3}\rceil\). For the signed fixed-norm lifts of D0.3 put
\[
 X_q=2w_q\in R^4,\qquad X_q\cdot X_q=4n_t,\qquad
 q=X_q/r_1,\qquad r_1=2\sqrt{\sigma_1(n_t)},\quad r_2=2\sqrt{\sigma_2(n_t)},\quad
 r_1r_2=4\sqrt N .
\]
Let \(\varpi=5+2\sqrt2\), \(a=\lfloor\sigma\log_{17}N\rfloor\), \(I=(\varpi^a)\), \(D=17^a\), and
\[
 T_{i,c}^{(\sigma)}=\{q\in\mathscr S_x:s(q)\in I_i,\ X_q\equiv c\pmod I\},\qquad
 \mathcal B_d=\{X^\alpha:|\alpha|\le d,\ \alpha_4\le1\},\qquad
 V_{i,c}=(X_q^\alpha)_{q\in T_{i,c}^{(\sigma)},\,X^\alpha\in\mathcal B_d}.
\]
For each integer \(d\ge1\) and fixed \(\sigma>(d+11)/(60(2d+3))\), all sufficiently large \(t\), and every \(x,i,c\) and phase origin,
\[
 V_{i,c}^{\mathsf T}V_{i,c}\succeq0,\qquad
 \det(V_{i,c}^{\mathsf T}V_{i,c})=0,\qquad
 \#\{c:T_{i,c}^{(\sigma)}\ne\varnothing\}\le 2D^3 .
\]
For each \(i,c\) there exists \(0\ne f_{i,c}\in R[X_1,X_2,X_3,X_4]\) supported on \(\mathcal B_d\), vanishing on all \(X_q\) in \(T_{i,c}^{(\sigma)}\), with coefficient absolute values at both embeddings at most \(N^{O_d(1)}\), and
\[
 f_{i,c}\notin (X_1^2+X_2^2+X_3^2+X_4^2-4n_t)K[X_1,X_2,X_3,X_4].
\]

For each fixed \(b>7/20\) the same polynomial conclusion, with \(d=d(b)\), holds on every phase arc of length \(O(N^{-b})\) without a residue restriction.

*Proof.* Write \(k=|\mathcal B_d|\), \(S=\sum_{X^\alpha\in\mathcal B_d}|\alpha|\). Set
\[
 \mathcal A_d=\{(\ell,\epsilon,j,h)\in\mathbb Z_{\ge0}^4:\epsilon\le1,\ \ell+\epsilon+j+h\le d\},\qquad
 U=\sum_{\mathcal A_d}\left((2\ell+\epsilon)/3+2(j+h)/5\right),\qquad
 V=\sum_{\mathcal A_d}(2\ell+\epsilon+j+h).
\]
For any \(k\) rows let \(\Delta\) be the determinant of their square submatrix. Then
\[
 |\sigma_1\Delta|\ll_d r_1^S N^{-U},\qquad
 |\sigma_2\Delta|\ll_d r_2^S,\qquad
 \Delta\in I^V.                                                   \tag{1}
\]
For the first inequality choose orthonormal coordinates \(y_0,y_1,y_2,y_3\) with the first two axes the radius and positive unit tangent of the Hopf core circle at the bin midpoint \(s_0\). For a normalized lift \(q\) in the bin, writing \(\tau=s(q)-s_0\), \(\rho^2=y_2^2+y_3^2=|\pi(q)-x|^2/4\), one has
\[
 (y_0,y_1)=\sqrt{1-\rho^2}\,(\cos\tau,\sin\tau),\qquad
 |1-y_0|\ll N^{-2/3},\quad |y_1|\ll N^{-1/3},\quad |y_2|+|y_3|\ll N^{-2/5}.
\]
In the coordinate ring of \(|q|^2=1\), every original normalized column polynomial is a linear combination of
\[
 (1-y_0)^\ell y_1^\epsilon y_2^j y_3^h,\qquad
 (\ell,\epsilon,j,h)\in\mathcal A_d.
\]
Indeed rotate its coordinates, replace \(y_1^2\) by \(1-y_0^2-y_2^2-y_3^2\), and expand \(y_0=1-(1-y_0)\). These operations preserve the degree filtration, and the coefficients of the transformation are \(O_d(1)\) since all rotation entries have modulus at most one. There are precisely \(k\) resulting monomials. After extracting \(r_1^S\) from the original determinant, factor the evaluation matrix through their evaluation matrix and this bounded \(k\times k\) coefficient matrix. The first inequality in \((1)\) follows by multiplying the column suprema in the new determinant. The second follows from \(|\sigma_2(X_q)|=r_2\).

The quotient \(R/(\varpi)\) has order \(25-8=17\), hence is \(\mathbb F_{17}\). Since \(\mathrm N_{K/\mathbb Q}(4n_t)=16N\), at least one component of each \(X_q\) is nonzero modulo \(\varpi\). Modulo \(\varpi\) there are at most \(2\cdot17^3\) solutions to the norm equation, by fixing the first three components. Each solution modulo \(\varpi^h\), \(h\ge1\), has \(17^3\) lifts modulo \(\varpi^{h+1}\) by the one nonzero linear equation in the four new digits from expanding the square. This gives the bound \(2D^3\) for \(a\ge1\).

For divisibility in \((1)\), let \(A=R_{(\varpi)}\), fix one row \(X_*\), and write \(n=X_*\cdot X_*=4n_t\in A^\times\). Over \(\mathbb F_{17}\) the orthogonal complement of \(X_*\bmod\varpi\) is nondegenerate of dimension three, since \(n\not\equiv0\). It contains a vector of nonzero square length by polarization. Extend this vector to a basis of the complement, lift the three basis vectors to \(A^4\), and project each lift \(v\) to \(v-(v\cdot X_*)X_*/n\). The resulting \(b_1,b_2,b_3\) remain the same basis modulo \(\varpi\), so \((X_*,b_1,b_2,b_3)\) has unit determinant in \(A\), with \(b_1\cdot b_1\in A^\times\).
For every row write
\[
 X=(1+z_0)X_*+\sum_{j=1}^3 z_j b_j,\qquad
 z_0,z_1,z_2,z_3\in IA,\qquad
 z_0=-\frac{(X-X_*)\cdot(X-X_*)}{2n}\in I^2 A .
\]
The last identity follows by expanding \(X\cdot X=X_*\cdot X_*\). The norm equation is
\[
 2n z_0+n z_0^2+\sum_{j,h=1}^3 (b_j\cdot b_h)\,z_j z_h=0 .
\]
The coefficient of \(z_1^2\) is a unit. Substitution for \(z_1^2\) strictly lowers its exponent in each monomial without raising the total degree. Thus the evaluations of the \(X^\alpha\) are \(A\)-linear combinations of the evaluations of the \(k\) monomials \(z_0^\ell z_1^\epsilon z_2^j z_3^h\) from \(\mathcal A_d\). Each such column is divisible by \(\varpi^{a(2\ell+\epsilon+j+h)}\) in \(A\). Factoring the two square matrices gives \(\Delta\in I^V A\). Since \(\Delta\in R\) and \((\varpi)\) is prime, cancellation of a denominator outside \((\varpi)\) gives \(\Delta\in I^V\), proving \((1)\).

By symmetry in \(\ell,j,h\),
\[
 \begin{gathered}
 k=\binom{d+3}3+\binom{d+2}3,\qquad
 B_d=\sum_{\mathcal A_d}\epsilon=\binom{d+2}3,\qquad
 S=\sum_{j=1}^d j(j+1)^2=\tfrac{3d+5}{2}B_d,\\
 45U=22S-7B_d,\qquad 3V=4S-B_d,\\
 \frac{S/2-U}{V}=\frac{S+14B_d}{30(4S-B_d)}
 =\frac{d+11}{60(2d+3)}<\sigma .
 \end{gathered}
\]
If \(\Delta\ne0\), division by \(\varpi^{aV}\) leaves a nonzero algebraic integer of nonzero integer norm. By \((1)\),
\[
 D^V\le |\mathrm N_{K/\mathbb Q}\Delta|
 \ll_d 4^S N^{S/2-U},\qquad D\ge N^\sigma/17.
\]
This is impossible for large \(t\). Thus all \(k\)-row minors vanish. The Gram determinant is the sum of their squares by determinant expansion. If \(r=\operatorname{rank}_K V_{i,c}<k\), the signed \(r\)-row minors of \(r+1\) columns containing \(r\) independent columns, using \(r\) independent rows on these columns, give a nonzero kernel vector, extended by zero on the other columns. For \(r=0\) take a unit coordinate vector. The bounds on the entries of the minors give the asserted height bound. The resulting nonzero polynomial has \(X_4\)-degree at most one, while every nonzero multiple of the displayed monic quadratic has \(X_4\)-degree at least two.

On an arc of length \(O(N^{-b})\), the coordinate bounds are instead \(O(N^{-2\min(b,2/5)}), O(N^{-b}), O(e), O(e)\) for \(1-y_0,y_1,y_2,y_3\). The exponent \(U_b\) in the first bound of \((1)\) satisfies
\[
 U_b=\frac{2\min(b,2/5)+4/5}{3}(S-B_d)+bB_d.
\]
For \(b>7/20\) the limit of \(U_b/S\) is greater than \(1/2\). Choose \(d=d(b)\) with \(U_b>S/2\). Without any congruence, \(\Delta\in R\) gives \(\Delta=0\) by the two embedding bounds and integrality of its norm. The same kernel vector construction applies. \(\square\)

[PROVED] Let
\[
 \Lambda=\{(37,1/96,37/2400),\ (10,1/65,1/1950)\},\qquad
 L_i=\bigcap_{(d,\sigma,\eta)\in\Lambda}
       \ \bigcup_{c:\,|T_{i,c}^{(\sigma)}|\ge N^\eta} T_{i,c}^{(\sigma)} .
\]
At both triples, every \(T_{i,c}^{(\sigma)}\) lies on the additional polynomial above of degree at most \(d\) in its common-norm numerators. Let \(P_{\rm rich}(x)\) count the D0.4 retained ordered pairs with both endpoints in the same \(L_i\). Uniformly in \(x\),
\[
 0\le P_t(x)-P_{\rm rich}(x)\le N^{67/150+o(1)} .
\]

*Proof.* The two determinant thresholds satisfy
\[
 \frac{48}{60\cdot77}<\frac1{96},\qquad
 \frac{21}{60\cdot23}<\frac1{65}.
\]
Write \(n_i=\#\{q\in\mathscr S_x:s(q)\in I_i\}\), \(s_i=n_i-|L_i|\). The residue count gives \(s_i\le2\sum_{(d,\sigma,\eta)\in\Lambda}N^{3\sigma+\eta}\). The supplied fourth-moment estimate and the integrality of the fine-cell occupancies give \(A_x=\sum_i n_i=\sum_F a_F\le\sum_F a_F^4\le N^{2/5+o(1)}\). Pairs touching the complement of \(L_i\) number at most \(2s_i n_i\) in bin \(i\). Sum over \(i\) and use
\[
 3/96+37/2400=3/65+1/1950=7/150,\qquad 2/5+7/150=67/150 .
 \qquad\square
\]
