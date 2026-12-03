[PROVED] Let \(K=\mathbb Q(\sqrt2)\), \(A=\mathbb Z[\sqrt2]\), \(N=2^t\), \(0<\eta<1/20\). In the integral affine packet coordinates let
\[
 |z_i^\sigma|\ll N^{t_i/2}\quad(\sigma:K\hookrightarrow\mathbb R),\qquad
 t_1\ge t_2=u\ge t_3=v\ge t_4=s\ge0,\qquad T=t_1+u+v+s\le3\eta+o(1).
\]
Let \(V=V(Q,G)\subset\mathbb P^4_K\) be a geometrically integral complete-intersection surface of fixed degree \(m\ge4\), with equations of bounded degree and both-place polynomial height, where \(Q\) is the transformed shell quadric, nonsingular with definite affine leading part at both places. Write \(P\) for its packet points. Every real affine plane contains \(N^{o(1)}\) of them. Then for \(m\ge6\),
\[
 \log_N(1+|P|)\le {24\eta\over 11\sqrt6+8}+o(1).
 \tag{1}
\]

*Proof.* Let \(x_0\) be the homogenizer. The base line of \(z_3,z_4\) in \(x_0=0\) meets the definite infinity quadric in at most two complex points. Choose a bounded integral \(a\) so that \(L_1=z_3+az_4\) contains no component of the infinity curve. Its intersection with that curve has length at most \(m\). Choose bounded integral \(b\) so that \(L_2=z_2+bz_3+b^2z_4\) misses its support; the simultaneous base point \([1:0:0:0]\) misses the infinity quadric. The linear projection \([x_0:L_1:L_2]\) is finite, since its centre misses \(V\) and a positive-dimensional projective fibre would meet that centre. Its generic degree is \(m\) by a complementary linear section. A bounded integral linear form \(Y\) separates the generic geometric fibre by avoiding the finitely many pair difference hyperplanes, using separability in characteristic zero. For the independent columns
\[
 L_1^iL_2^jY^k,\qquad i+j+k\le D,\quad 0\le k<m
\]
one has \(h=mD^2/2+O_m(D)\), \(\sum i=\sum j=mD^3/6+O_m(D^2)\), \(\sum k=O_m(D^2)\), \(E_2(h)=m^{3/2}D^3/3+O_m(D^2)\). Bounding the nonzero full determinant columnwise at both places gives the upper hypothesis of \(\mathrm{determinant.md}\), (2), with \(Z=N^{(u+v)/(2\sqrt m)}\). Independently slice at the \(O(1+N^s)\) possible values of \(z_4\) and apply the bounded-degree curve estimate there. Each slice is proper since the complete intersection spans \(\mathbb P^4\). Thus the exponent is at most
\[
 \min\left(s+u/4,\max\left((u+v)/\sqrt6,\ (u+v)/(2\sqrt6)+u/4\right)\right)+o(1).
\]
For \(u>0\) put \(r=v/u,\ k=s/u,\ A_r=\max((1+r)/\sqrt6,(1+r)/(2\sqrt6)+1/4)\). Dividing by \(3\eta+o(1)\) bounds the ratio by
\[
 {\min(k+1/4,A_r)\over2+r+k}\le {A_r\over7/4+r+A_r}.
\]
The unrestricted maximum in \(k\ge0\) occurs at \(k=A_r-1/4\). Where \(A_r\le1/2\) the right side is at most \(2/9\). Otherwise \(A_r=(1+r)/\sqrt6\), and the right side increases up to \(r=1\), giving (1). For \(u=0\) the slicing exponent vanishes. \(\square\)

[PROVED] For \(m=4\), fix \(0<\kappa\le1\). If
\[
 T\le(3-\kappa)\eta\qquad\text{or}\qquad t_1-s\ge\kappa\eta ,
\]
then
\[
 \log_N(1+|P|)\le (3/4-\kappa^2/48)\eta+o(1).
 \tag{2}
\]

*Proof.* Let \(Q=0\) be the shell quadric and \(x_0\) the homogenizer. If the infinity curve contains the conic \(Q=z_4=x_0=0\), each degree-four divisor \(z_4=cx_0\) contains this conic at infinity. Slicing at the \(O(1+N^s)\) values of \(z_4\) leaves affine components of total degree at most two. This gives exponent \(s+o(1)\). Otherwise the infinity intersection with \(z_4=0\) is finite of length at most four, since the ternary infinity conic is irreducible. A bounded integral \(b\) makes \(W=z_2+bz_3+b^2z_4\) avoid its points, since their simultaneous base point \([1:0:0:0]\) misses the definite quadric. The linear projection by \((x_0,U,W)\), \(U=z_4\), thus has no base point and the degree of the generic fibre is four by the degree of a complementary linear section. Its extension is separable. A bounded integral linear form \(Y\) separates the four geometric generic points by avoiding their six difference hyperplanes, e.g. with coefficients \((1,b_1,b_1^2,b_1^3)\) for a bounded integral \(b_1\). For fixed positive rational \(\alpha,\beta\), take the independent columns
\[
 U^i W^j Y^\ell,\qquad \alpha i+\beta j\le D,\quad 0\le\ell<4,\quad i,j\ge0 .
\]
For \(m=4\), their count and exponent sums are
\[
 h={mD^2\over2\alpha\beta}+O(D),\quad
 \sum i={mD^3\over6\alpha^2\beta}+O(D^2),\quad
 \sum j={mD^3\over6\alpha\beta^2}+O(D^2),\quad \sum\ell=O(D^2).
\]
The first \(h\) monomials in two parameters in increasing total degree have degree sum \(E(h)=(2\sqrt2/3)h^{3/2}+O(h)\). Thus every nonzero full determinant satisfies
\[
 {\log|\operatorname N\Delta|\over E(h)}
 \le z\log N+O_{\alpha,\beta}\bigl(1+(\log N)/D\bigr),\qquad
 z={s\sqrt{\beta/\alpha}+u\sqrt{\alpha/\beta}\over2\sqrt m}.
\]
The columns are integral and of degree \(O_{\alpha,\beta}(D)\). Thus (2) of \(\mathrm{determinant.md}\) applies with \(Z=N^z\), giving exponent \(\max(2z,z+u/4)+o(1)\).

For \(s\ge u/4>0\), choose \(\alpha/\beta\to s/u\), giving \(z=\sqrt{us}/2\) in the limiting exponent. For uniformity one may take subsequences with convergent \(t_i\) and approximate their limiting ratio by fixed rationals. The exponent \(\max(2z,z+u/4)\) equals \(\sqrt{us}\) in this range. For \(s<u/4\) use slicing at \(z_4\) with the bounded-degree curve estimate to give \(s+u/4\); for \(u=0\) use the same slicing. Put \(A_0=t_1-u+v-s\). The gap below \(T/4\), up to \(o(1)\), is at least
\[
 \begin{cases}
 A_0/4+(u-s)/2,&\text{infinity conic},\\
 A_0/4+(\sqrt u-\sqrt s)^2/2,&s\ge u/4,\ \text{finite infinity intersection},\\
 A_0/4+u/4-s/2,&s<u/4,\ \text{finite infinity intersection}.
 \end{cases}
\]
If \(t_1-s\ge\kappa\eta\), then \(A_0\ge\kappa\eta/2\) or \(u-s\ge\kappa\eta/2\). In the second case \(u\le(3\eta+o(1))/2\) and \((\sqrt u-\sqrt s)^2/2\ge (u-s)^2/(8u)\). For \(s<u/4\), \(u/4-s/2\ge u/8\). These inequalities give (2); the alternative \(T\le(3-\kappa)\eta\) gives it directly. \(\square\)

[PROVED] Let \(m=4\) and let three bounded integral linear combinations \(y\) of the \(z_i\) project \(V\) onto a dense subset of an affine hypersurface of degree four. Let \(f\in A[y_1,y_2,y_3]\) be its primitive equation, of both-place polynomial coefficient height. Put
\[
 B\ge 2,\quad |y_i^\sigma|,|z_j^\sigma|\le B\ll N^{t_1/2}+1,\qquad
 A_\infty=\prod_\sigma\max_{|\nu|=4}|f_\nu^\sigma|,\qquad
 Z=\max(1,B A_\infty^{-1/16}).
\]
Then, including the case of an infinity conic,
\[
 |P|\le N^{o(1)}(Z^2+Z B^{1/2}).
 \tag{3}
\]
In particular, if \(t_1-s<\kappa\eta,\ A_\infty\ge N^{b_0\eta}\) with \(b_0>0,\ 0<\kappa\le\min(1/32,b_0/16)\), then
\[
 \log_N(1+|P|)\le (3/4-\min(b_0/16,1/8))\eta+o(1).
 \tag{4}
\]

*Proof.* Write \(f_m\) for the degree-\(m\) homogeneous part, \(m=4\). For some \(v=(1,i,j)\), \(0\le i,j\le2m\) integral,
\[
 |\operatorname N f_m(v)|\gg_m A_\infty.
\]
Indeed normalize the two polynomials \(f_m^\sigma(1,X,Y)\) separately to coefficient maximum one. Their product is nonzero and cannot vanish on the entire grid by univariate interpolation. The maximum modulus of this product on the grid has positive minimum on the compact pair of coefficient spheres. The matrix with columns \(v,e_2,e_3\) is unimodular; substituting it in \(f\) and its inverse in the point coordinates changes \(B\) by at most a fixed factor. The coefficient \(a=f_m(v)\) of \(y_1^m\) is now the graded-lex leading coefficient.

Fix \(D\ge m\), put \(\mathcal M_j=\{y^\alpha:|\alpha|\le j\}\), \(n=|\mathcal M_D|,\ b=|\mathcal M_{D-m}|,\ h=n-b,\ S_j=\sum_{\mathcal M_j}|\alpha|=3\binom{j+3}{4}\). On any \(h\) rows let \(E\) be the \(h\times n\) evaluation matrix on \(\mathcal M_D\), and \(C\) the \(b\times n\) coefficient matrix of \(y^\beta f\), \(y^\beta\in\mathcal M_{D-m}\). These rows of \(C\) form a basis over \(K\) of the degree-\(\le D\) relations on \(V\), since the image is dense and its ideal is \((f)\). If \(E\) has full row rank, complementary exterior powers for its kernel give
\[
 \det E_I=\pm\lambda\,\det C_{I^c}\quad(|I|=h),\qquad \lambda\in K^\times.
\]
Indeed row reduction on a nonsingular minor expresses the other minors divided by that minor as the same signed minors of the reduced matrix on both sides. For each prime ideal the reduction of \(f\) is nonzero by primitivity, so its multiplication map is injective and some \(b\)-minor of \(C\) is a unit there. Hence \(\lambda\in A\), and all simultaneous prime-power divisibilities of the evaluation minors hold for \(\lambda\). Take \(I=\{y^\alpha\in\mathcal M_D:\alpha_1<m\}\). In graded-lex order the complementary columns yield a triangular minor with diagonal \(a\), giving
\[
 |\operatorname N\det E_I|=|\operatorname N\lambda|\,|\operatorname N a|^b,\quad
 b=\binom{D-1}{3},\qquad
 |\operatorname N\det E_I|\le(h!)^2 B^{2(S_D-S_{D-m}-mb)}.
\]
Now \(h=mD^2/2+O_m(D)\), \(E(h)=m^{3/2}D^3/3+O_m(D^2)\),
\[
 b=D^3/6+O_m(D^2),\quad
 S_D-S_{D-m}-mb=mD^3/3+O_m(D^2).
\]
Multiplication over both places therefore yields
\[
 {\log|\operatorname N\lambda|\over E(h)}
 \le {2\over\sqrt m}\log B-{\log A_\infty\over2m^{3/2}}+
 O\bigl(1+(\log N)/D\bigr)\le\log Z+O\bigl(1+(\log N)/D\bigr).
\]
Apply (2) of \(\mathrm{determinant.md}\) to the full projected columns of restriction rank \(h\) on the original quartic, taking \(d_P=\lambda\). The columns are integral polynomials on \(V\), so the simultaneous prime-power divisibilities are computed using smooth classes and Jacobian minors on \(V\), also at smooth source points with singular image. The unit-minor argument applies at every prime, including primes dividing \(a\). An additional polynomial relation outside \((f)\) cuts the original surface properly since its image is dense in \(f=0\). Using the upper coordinate exponents \(t_i'=2\log_N B\) at this application gives \(N^{t_2'/4}=B^{1/2}\) for the bounded-degree curve cost, proving (3).

Finally, \(t_1\le 3\eta/4+\kappa\eta+o(1)\). The exponents in (3) are at most \(\max(0,t_1/4,t_1-b_0\eta/8,3t_1/4-b_0\eta/16)+o(1)\), giving (4). \(\square\)
