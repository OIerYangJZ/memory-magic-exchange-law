[PROVED] Let \(K=\mathbb Q(\sqrt2)\), \(O=\mathbb Z[\sqrt2]\), \(N=2^t\), \(D_t=\mathcal G_t k\), with \(\mathcal G_t\) the Clifford parity ball acting by conjugation. Put
\[
 C_t(r)=\sup_{x\in S^2}\#\{v\in D_t:|v-x|\le r\},\quad
 A=4a,\quad e=N^{-a},\quad R=\sqrt{n_t^+}\asymp\sqrt{n_t^-}\asymp N^{1/4}.
\]
Here \(n_t=2^{t/2}\) for even \(t\), \(n_t=(2+\sqrt2)2^{(t-1)/2}\) for odd \(t\), and \(+,-\) denote the two embeddings. Let \(3/2<A<2\), \(D\ge2\), and
\[
 0<\xi<\xi_D(A):=2A-3-\frac{A-1}{D+2},\qquad
 \lambda=R^{-A+\xi},\qquad s=8-5A+3\xi>0 .
 \tag{1}
\]
For \(x=gk\bar g\), \(|g|=1\), let \(\Pi=g\langle1,k\rangle_{\mathbb R}\). Partition \(\arg P_\Pi q\) into intervals \(J\) of length \(\asymp\lambda\). Above \(|qk\bar q-x|\le e\), let \(Z_J\) be the doubled fixed-norm numerators \(z=2w\in O^4\) of the signed lifts in \(J\). Uniformly in \(x,J\),
\[
 Z_J\subset V(Q,P),\qquad Q=z\cdot z-4n_t,\quad
 P\in O[z]_{\le D}\setminus(Q),\qquad H_\infty(P)\le R^{O_D(1)},
 \tag{2}
\]
where \(H_\infty\) is the maximum coefficient modulus at either embedding. If \(\operatorname{aff}_K Z_J=K^4\), there are \(z_0\in Z_J\), \(M\in\mathrm{Mat}_4(O)\cap\mathrm{GL}_4(K)\) and widths
\[
 x'=M(z-z_0),\qquad |(x'_i)^\pm|\ll T_i=R^{t_i/2},\qquad
 t_1\ge t_2\ge t_3\ge t_4\ge0,\qquad \sum_{i=1}^4t_i\le s+O(1/\log R).
 \tag{3}
\]

*Proof.* For a word of length \(j\le t\), \(j\equiv t\bmod2\), multiply its numerator by \((\sqrt2)^{(t-j)/2}\). Its norm becomes \(n_t\). With \(q=z^+/(2R)\), the Hopf identity gives \(2|P_{\Pi^\perp}q|=|qk\bar q-x|\). Rotate coordinates at the midpoint of \(J\) and write \(q=(1+h,v,y_1,y_2)\) in that frame. Then
\[
 |y_i|\ll e,\quad |v|\ll\lambda,\quad
 |h|\ll\lambda^2+e^2\ll\lambda^2,\quad v^2=-2h-h^2-y_1^2-y_2^2 .
\]
The degree-\(\le D\) monomials in \((h,v,y_1,y_2)\) with \(v\)-degree at most one form a basis modulo this relation. In the original frame use monomials with the second exponent at most one. On the unit sphere the transition matrices in both directions are \(O_D(1)\) by affine orthogonal substitution and monic reduction. The four sums of column degrees in the respective variables in either basis are \((L,I,L,L)\), where
\[
 I=\binom{D+2}{3},\qquad L=\binom{D+3}{4}+\binom{D+2}{4}=\tfrac{D+1}{2}I,\qquad S=3L+I .
\]
For any full column determinant \(\Delta\) on the original integral rows, extract the radius of each sphere to the power \(S\), and change the unit basis at the first place. Thus
\[
 |\mathrm N_{K/\mathbb Q}\Delta|\ll_D R^{2S}\lambda^{2L+I}e^{2L},\qquad
 \frac{2S-(A-\xi)(2L+I)-2AL}{I}
 =(D+2)(\xi-\xi_D(A))<0 .
\]
Since \(\Delta\in O\), \(\Delta=0\) for large \(R\). A maximal nonzero minor and its one-column replacements give a nonzero integral kernel vector of both-place height \(R^{O_D(1)}\); for an empty packet use \(P=1\). The normal-form monomials are independent modulo \(Q\), proving (2).

For an integral row \(n\in O^4\), use the Minkowski lattice whose coordinates are its first embedding in the rotated frame multiplied coordinatewise by \((R\lambda^2,R\lambda,Re,Re)\), and its second embedding multiplied by \(R\). Its covolume is
\[
 (2\sqrt2)^4R^8\lambda^3 e^2\asymp R^s .
\]
Let \(b_1,\ldots,b_8\) be successive Euclidean minima in increasing order. In an orthonormal basis adapted to a greedy minimal flag, dividing coordinate \(i\) by \(b_i\) gives a lattice with minimum at least one: a vector last nonzero in position \(j\) originally has length at least \(b_j\). Packing a half-unit ball gives \(\prod_i b_i\ll R^s\). A \(K\)-space of dimension \(j-1\) has real Minkowski span of dimension \(2j-2\). Thus four \(K\)-independent rows can be selected in succession with lengths \(m_j\le b_{2j-1}\). Their pairings with \(z-z_0\) at both places are \(O(m_j)\). Full affine rank gives a nonzero pairing for each row. Its nonzero integer norm gives \(m_j\gg1\). Order the rows by decreasing length and use \(t_i=2\log_R\max(1,m_i)\) in that order. Since \(\prod_j m_j^2\le\prod_i b_i\), (3) follows.

The entries of \(M^\pm\) are \(R^{O(1)}\) by the four widths. For \(d=\det M\ne0\), \(1/|d^\pm|\le |d^\mp|\). The transforms \(F=d^2Q(z_0+M^{-1}x')\) and \(G=d^{\deg P}P(z_0+M^{-1}x')\) are integral of polynomial height. The homogenization of \(F\) is nonsingular, the quadratic part is positive definite at both places, and \(G\notin(F)\). Each affine real plane contains \(R^{o(1)}\) packet points by pullback and E5. \(\square\)

[PROVED] Put \(b=65/226\). Under (1) there is a family \(\mathcal H_J\) of \(O_D(1)\) real affine hyperplanes such that
\[
 \#\left(Z_J\setminus\bigcup_{H\in\mathcal H_J}H\right)\le R^{bs+o(1)} .
 \tag{4}
\]
The maximum over the widths in (3) of the minimum of the S4ga slicing and weighted surface exponents is \(bs+o(1)\).

*Proof.* Rank at most three gives one hyperplane. In full rank apply (2)–(3). In the checked S4ga divisor decomposition \((\mathbf D_1\text{--}\mathbf D_5)\), proper curve cuts cost \(R^{t_1/4+o(1)}\). Indeed a nonplanar component with infinitely many real points on the bounded real quadric has even degree \(d'\ge4\), so its two-place curve count is \(O_\epsilon((1+T_1)^{2/d'+\epsilon})\). Nonstable components have boundedly many rational points, and conics cost \(R^{o(1)}\) by E5. The affine slices outside the exceptional hyperplanes cost \(R^{t_4+o(1)}\). On the remaining smooth surfaces the two exponents are
\[
 E_{\rm sl}=t_4+t_1/4,\qquad E_{\rm w}=t_1/4+\tfrac78\sqrt{t_2t_4}.
 \tag{5}
\]
For the first inequality, divide \(G\) by \(F\) in \(x'_1\). The remainder is nonzero of \(x'_1\)-degree at most one. Outside \(O_D(1)\) values of \(x'_4\) it cuts the ternary ellipsoid properly whenever the slice has at least two points. Its curves have total degree \(\le2D\). There are \(O(1+T_4^2)\) values of \(x'_4\) by H3. For the second inequality use checked S4ga \(\mathbf L_1\text{--}\mathbf L_3\) for projection degree at least four. All the coordinate and height hypotheses now follow from (3) and its proof. Equivalently, in the width hypotheses of these algebraic estimates take growth parameter \(R_0=R^{20s/3}\), packet-width parameter \(1/20\), and widths \(3t_i/(20s)\). The same \(T_i\) then occur, their squared-width exponents sum to at most \(3/20+O(1/\log R_0)\), and all coefficient heights are \(R_0^{O_{D,A,\xi}(1)}\).

For \(v=t_4/t_2\) when \(t_2>0\),
\[
 \max_{0\le v\le1}\frac{\frac14+\min(v,\frac78\sqrt v)}{2(1+v)}
 =\frac{\frac14+49/64}{2(1+49/64)}=b.
\]
The first branch is increasing and the second has derivative of sign \(7(1-v)-4\sqrt v<0\) on \([49/64,1]\). Thus
\[
 \min(E_{\rm sl},E_{\rm w})
 \le(t_1-t_2)/4+2b(t_2+t_4)\le b\sum_i t_i.
\]
For \(t_2=0\) use \(t_1/4\). Both \(t_4\) and \(t_1/4\) are at most \(\sum_i t_i/4\). Equality in (5)'s width optimization is attained at \((t_1,t_2,t_3,t_4)=s(64,64,49,49)/226\). Pulling back the hyperplanes proves (4). \(\square\)
