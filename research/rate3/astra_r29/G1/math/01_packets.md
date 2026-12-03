[PROVED] Let \(K=\mathbb Q(\sqrt2)\), \(O=\mathbb Z[\sqrt2]\), \(x^\pm=\sigma_{1,2}x\), \(N=2^t\). For the order \(\mathcal O\) of Appendix E put
\[
n_t=\begin{cases}2^{t/2},&2\mid t,\\(2+\sqrt2)2^{(t-1)/2},&2\nmid t,\end{cases}
\quad R=\sqrt{n_t^+}\asymp R_-=\sqrt{n_t^-}\asymp N^{1/4},
\quad \mathcal S_t=\{w\in\mathcal O:w\cdot w=n_t\}.
\]
Fix \(3/2<A<2,\ C>0,\ D\in\mathbb Z_{\ge2}\), and
\[
0<\xi<\xi_D:=2A-3-\frac{A-1}{D+2},\qquad
e=R^{-A},\quad \lambda=R^{-A+\xi},\quad s=8-5A+3\xi.
\]
Give \(\Pi\in\operatorname{Gr}_2(\mathbb R^4)\) an orthonormal basis. Partition its unit circle into \(\asymp\lambda^{-1}\) intervals \(J\) of length \(\asymp\lambda\). Define
\[
Z_J=\{2w:w\in\mathcal S_t,\ |P_{\Pi^\perp}w^+|\le CRe,\
                   \arg P_\Pi w^+\in J\}\subset O^4,\qquad Q(z)=z\cdot z-4n_t.
\]
Uniformly in \(\Pi,J\), for \(R\) sufficiently large,
\[
Z_J\subset V(Q,P),\qquad P\in O[z]_{\le D}\setminus(Q),\qquad
\max_{\alpha,\sigma}|[z^\alpha]P^\sigma|\ll_{D,C}R^{O_D(1)}. \tag{1}
\]
If \(\operatorname{aff}_K Z_J=K^4\), there are \(z_0\in Z_J\), \(M\in\operatorname{Mat}_4(O)\cap\operatorname{GL}_4(K)\) and \(O_{A,\xi,C}(1)\ge t_1\ge t_2\ge t_3\ge t_4\ge0\) with
\[
x=M(z-z_0)\in O^4,\quad |x_i^\pm|\le H_i=R^{t_i/2},\quad H_4\ge2,\quad
\sum_i t_i\le s+O_C(1/\log R). \tag{2}
\]
In particular \(s<0\) forces \(\dim_K\operatorname{aff} Z_J\le3\) eventually.

*Proof.* In radial and tangent axes at the midpoint of \(J\), followed by a basis of \(\Pi^\perp\), write \(z^+/(2R)=(1+r,v,y_1,y_2)\). For \(\theta=\arg P_\Pi z^+-\operatorname{mid}J\),
\[
 1+r=\sqrt{1-|y|^2}\cos\theta,\qquad v=\sqrt{1-|y|^2}\sin\theta,\qquad
 |r|\ll_C\lambda^2,\quad |v|\ll\lambda,\quad |y|\le Ce,\quad
 v^2=-2r-r^2-y_1^2-y_2^2 .
\]
By monic division, the unit-coordinate monomials \(r^i v^j y_1^k y_2^\ell\), \(i+j+k+\ell\le D,\ j\le1\), form a filtered basis on the sphere. In the original coordinates on either unit sphere use the same multi-indices. Orthogonal substitution, translation and monic reduction in either direction give uniformly bounded transition matrices at place \(+\). The degree sums in each basis are \((L,I,L,L)\), where
\[
 I=\binom{D+2}{3},\qquad L=\binom{D+3}{4}+\binom{D+2}{4}
 =\tfrac{D+1}{2}I,\qquad S=3L+I.
\]
For any full-column minor \(\Delta\) of the original integral monomials on \(Z_J\), extracting \(2R\) and \(2R_-\) to the column degrees and then changing the first unit basis gives
\[
 |\mathrm N_{K/\mathbb Q}\Delta|\ll_{D,C}R^{2S}\lambda^{2L+I}e^{2L}
 = R^{I(D+2)(\xi-\xi_D)}O_{D,C}(1)<1.
\]
Thus \(\Delta=0\) by \(\Delta\in O\). Adjoin one further column to a maximal nonzero minor on independent rows. The signed minors of the augmented matrix give a nonzero integral kernel vector on all rows, bounded by \(R^{O_D(1)}\) at both places. The original monomials are independent modulo \(Q\) by monic division. An empty \(Z_J\) allows \(P=1\). This proves (1).

For affine rank four, take \(z_0\in Z_J\). On the two-place lattice of linear forms \(l\in O^4\) scale the indicated orthonormal coordinates of \(l^+\) by \(R\lambda^2,R\lambda,Re,Re\), respectively, and all coordinates of \(l^-\) by \(R_-\). The differences \(z-z_0\) have the corresponding widths up to \(O_C(1)\). The scaled lattice \(\Lambda\) has
\[
 \operatorname{covol}\Lambda=(2\sqrt2)^4 R^4R_-^4\lambda^3 e^2\asymp R^s .
\]
Take \(u_j\in\Lambda\) successively shortest outside \(\langle u_1,\ldots,u_{j-1}\rangle_{\mathbb R}\), and \(m_j=|u_j|\) for \(1\le j\le8\). In an orthonormal frame adapted to this flag, a vector of last nonzero coordinate \(j\) has length at least \(m_j\). Dividing coordinate \(i\) by \(m_i\) leaves minimum length at least one, since \(m_i\le m_j\) for \(i\le j\). The open ball of radius \(1/2\) injects modulo that lattice, giving \(\prod_j m_j\ll R^s\). A \(K\)-linear subspace of dimension \(k\) has two-place real span of dimension at most \(2k\). Among the first \(2i-1\) vectors one can therefore choose a row \(l_i\in O^4\) outside the \(K\)-span of the \(i-1\) preceding rows. Its scaled length \(L_i'\) satisfies \(L_i'\le m_{2i-1}\), hence \(\prod_i (L_i')^2\ll R^s\). Each row has a nonzero integral pairing \(l_i\cdot(z-z_0)\) by affine rank four. Both embeddings of every such pairing are \(\ll_C L_i'\), so \(1\ll_C (L_i')^2\) by the norm. Order the rows by decreasing length and take \(H_i=\max(2,C' L_i')\) with \(C'\) a fixed diameter constant. This proves (2).

All entries of \(M^\pm\) are \(R^{O(1)}\) by the inverse widths and (2). For \(d=\det M\ne0\) put
\[
 F(x)=d^2Q(z_0+M^{-1}x),\qquad G(x)=d^D P(z_0+M^{-1}x).
\]
Their coefficients are integral with both-place height \(R^{O_D(1)}\) by the adjugate formula. Then \(G\notin(F)\), \(F^h\) is nonsingular, and \(F_2\) is positive definite at each place. A real affine two-plane pulls back to a real affine two-plane of \(w^+\). Three distinct sphere points are noncollinear. Taking their two doubled differences in \(O^4\), the binary norm reduction in E5 applies to the entire section of \(\mathcal S_t\): both-place coordinate heights are \(O(R)\) and \(w\cdot w=n_t\) throughout. It gives at most one solution in the zero-norm case and at most \(12\,\tau(|N_{K/\mathbb Q}M|)^2=R^{o(1)}\) otherwise, with \(0<|N_{K/\mathbb Q}M|\le R^{O(1)}\) the integer in E5 and \(\tau\) the divisor function. \(\square\)

[PROVED] For every fixed \(0<\xi<2A-3\) take \(D+2>(A-1)/(2A-3-\xi)\). Uniformly in \(\Pi,J\) there are \(O_D(1)\) real affine hyperplanes \(\mathcal H_J\) in \(w^+\)-space with
\[
 \#\{z=2w\in Z_J:w^+\notin\textstyle\bigcup\mathcal H_J\}
       \le R^{(65/226)s+o(1)} . \tag{3}
\]

*Proof.* One hyperplane suffices in affine rank \(\le3\). Otherwise use (1)–(2). Put \(T=\sum_i t_i\). For \(F,G,x,H_i\) above, the checked S4ga divisor and surface estimates (R3, \(\mathbf D_1\)–\(\mathbf D_4,\mathbf L_3,\mathbf C_3\)) give, off \(O_D(1)\) hyperplanes, the exponents \(t_1/4\) for proper curve cuts, \(t_4\) for the slices in \(\mathbf D_4\) with \(j\le1\), and \(t_1/4+(7/8)\sqrt{t_2t_4}\) for the smooth pieces with projection degree \(\ge4\). Their hypotheses are the two-place integral box and polynomial heights, plane count, smooth projective quadric, definite quadratic part and \(G\notin(F)\) established above. For a second bound divide \(G\) by \(F\) in \(x_1\). The nonzero remainder of \(x_1\)-degree at most one vanishes identically on at most \(D\) slices \(x_4=c\), by a nonzero coefficient polynomial in \(c\). Retain those hyperplanes. On every other slice containing at least two points, \(F_c\) is a nonsingular ternary ellipsoid of positive radius. The remainder cuts it properly by \(x_1\)-degree. By \(\mathbf D_2,\mathbf C_3\) its bounded-degree curves cost \(R^{t_1/4+o(1)}\). By (H3) there are \(O(H_4^2)\) slices, including singletons. Thus on the smooth pieces the exponent is at most
\[
 t_1/4+\min(t_4,(7/8)\sqrt{t_2t_4}).
\]
For \(v=t_4/t_2\) and \(t_2>0\),
\[
 \max_{0\le v\le1}\frac{1/4+\min(v,(7/8)\sqrt v)}{2(1+v)}
 =\frac{1/4+49/64}{2(1+49/64)}=\frac{65}{226}=:b .
\]
The left branch increases, and the derivative on \([49/64,1]\) has the sign of \(7(1-v)-4\sqrt v<0\). Hence the smooth exponent is at most \((t_1-t_2)/4+2b(t_2+t_4)\le bT\), also for \(t_2=0\). The other exponents are at most \(T/4\). Pull the hyperplanes back to \(w^+\)-space and use (2). \(\square\)

[CONDITIONAL: S4al] Under the same hypotheses there are at most \(D\) real affine hyperplanes \(\mathcal H_J\) with
\[
 \#\{z=2w\in Z_J:w^+\notin\textstyle\bigcup\mathcal H_J\}
       \le R^{s/4+o(1)}. \tag{4}
\]

*Proof.* In affine rank four use \(F,G,x,H_i\) from (1)–(2). The S4al divisor and interpolation alternatives (R2, (A1)–(A4), with \(V\not\subset\{x_0=0\}\) in (A2)) give at most \(D\) hyperplane components, bounded-degree curve cuts, and geometrically integral surfaces of degree \(m=2j\ge4\) with integral complete-intersection equations of two-place height \(R^{O_D(1)}\). Components at infinity have no affine points. Put \(u=t_2,\ v=t_3,\ w'=t_4,\ T'=2u+v+w'\le\sum_i t_i\). The curve cuts have exponent at most \(u/4\) by (A4). For \(m=4\), (G2) of R2 gives exponent \((u+w')/2\le T'/4\). For \(m\ge6\), (G3) of R2 with \(W=(H_2H_3)^{1/\sqrt m}\), and (A4) on the proper slices \(x_4=c\), give the exponent
\[
 \min\left\{w'+u/4,\,\max\left(\frac{u+v}{\sqrt m},
                                  \frac{u+v}{2\sqrt m}+\frac u4\right)\right\}.
\]
Indeed there are \(O(H_4^2)\) slices by (H3), and no surface of degree \(m>2\) on this smooth quadric is contained in a hyperplane. Since \(2(u+v)/\sqrt m+u\le T'\), the second entry of the maximum is \(\le T'/4\). If \(w'+u/4>T'/4\), then \(3w'>u+v\), whence
\[
 T'>(7u+4v)/3\ge 11(u+v)/6\ge 4(u+v)/\sqrt6 .
\]
Thus each remaining exponent is at most \(T'/4\). Pull back and use (2). In affine rank \(\le3\), take one containing hyperplane. \(\square\)
