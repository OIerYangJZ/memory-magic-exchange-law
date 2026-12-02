[PROVED] In coordinates \([t_0:z_1:z_2:z_3:z_4]\) put
\[
 Q=\sum_{i=1}^4z_i^2-10t_0^2,\quad
 S_4=V\!\left(Q,\sum_{i=1}^4(i-1)z_i^2-15t_0^2\right),\quad
 S_6=V(Q,z_1t_0^2-z_2^3),\quad C_d=S_d\cap\{z_4=t_0\}.
\]
Over \(\bar K\), \(S_4,S_6,C_4,C_6\) are integral in the affine chart and their projective closures have degrees \(4,6,4,6\), respectively.

*Proof.* For \(S_4\), with \(y=z_2,\ w=z_4,\ t_0=1\),
\[
 z_3^2=(15-y^2-3w^2)/2,\qquad z_1^2=(5-y^2+w^2)/2.
\]
These are distinct irreducible conics (their homogeneous matrices have rank three). Their square classes are independent in \(\bar K(y,w)^*/\bar K(y,w)^{*2}\) by the valuations at the two conics. At \(w=1\) the polynomials are \((12-y^2)/2,(6-y^2)/2\), with disjoint simple roots. In both cases the monic double-square quotient is free on \(1,z_1,z_3,z_1z_3\) over the parameter ring and embeds in a degree-four field extension. Indeed \((a+b\sqrt f)^2\) lies in the base field only if \(ab=0\). At infinity \(Q\) and the second diagonal quadratic have a proper intersection, also after imposing \(z_4=0\), because the restrictions are nonproportional and \(Q\) restricts irreducibly. For \(S_6\) eliminate \(z_1=z_2^3\). With \(u=z_3+i z_4,\ v=z_3-i z_4\) its equation is \(uv=10-z_2^2-z_2^6\), irreducible by division in \(u\). For \(C_6\) one obtains \(z_3^2=9-z_2^2-z_2^6\), whose right side has simple roots, since a nonzero common root with its derivative would have \(z_2^4=-1/3,\ z_2^2=27/2\). At infinity \(S_6\) has the conic \(z_2=0,\ \sum z_i^2=0\), and \(C_6\) has its finite intersection with \(z_4=0\). Hence no top-dimensional component is at infinity. Successive multiplication in the homogeneous coordinate ring gives total degrees \(4,6,4,6\). Each unique top-dimensional component has multiplicity one by affine integrality. \(\square\)

[PROVED] For the quartic over any \(\mathbb F_q\) of characteristic \(p>5\), put
\[
 \Lambda=\{0,1,2,3,3/2\},\quad
 A_\lambda=\operatorname{diag}(10\lambda-15,-\lambda,1-\lambda,2-\lambda,3-\lambda).
\]
With \(\chi\) the quadratic character and \(\det' A_\lambda\) the product of the nonzero entries,
\[
 \#S_4(\mathbb F_q)=q^2+q+1+q\sum_{\lambda\in\Lambda}\chi(\det' A_\lambda).
\]
For the projection \((z_4,z_2)=(w,y)\) in \(t_0=1\), its fibre sizes belong to \(\{0,1,2,4\}\). For the counterexample in (A) with \(L_1=z_4,\ L_2=z_3\), the number of rational base points is \(1+\chi(-1)\).

*Proof.* The five ratios in the pencil are distinct mod \(p\), each giving rank four, and the pencil member \(Q\) has full rank. In the quadratic-sum calculation of (G5), the rank-four correction has sign \(\chi(\det' A_\lambda)\), since the fourth power of the one-variable Gauss sum is \(q^2\) (complex conjugation multiplies it by \(\chi(-1)\)). The fibre count is the product of two square-root counts given \(w,y\). In the base locus the remaining coordinates satisfy \(z_1^2+z_2^2=0\) in \(\mathbb P^1\). \(\square\)

[PROVED] Identify \((a,b)\) with \(a+b\sqrt2\) in both-place integer computations. For \(B_0\in\mathbb Z_{\ge1}\),
\[
 \max_\sigma|\sigma(a+b\sqrt2)|\le B_0
 \quad\Longleftrightarrow\quad |a|\le B_0,\ 2b^2\le(B_0-|a|)^2.
\]
For \(p\) inert the residue coordinate \(a+pb,\ 0\le a,b<p\), represents \(a+b\sqrt2\) mod \(p\), and for split \(p\) the residue fields have \(p\) elements. The two sides of the first equivalence both equal the constraint \(|a|+\sqrt2|b|\le B_0\). \(\square\)

[PROVED] Let \(e_j\) be the three pure unit quaternion axes. On doubled numerators \(v\), the three depth transitions used in the finite computations are
\[
 v\longmapsto (a_t+b_t e_j)v/2,\qquad
 (a_t,b_t)=
 \begin{cases}(2+\sqrt2,\sqrt2),&2\mid t,\\
              (\sqrt2,2-\sqrt2),&2\nmid t .
 \end{cases}
\]
The depth-zero rows are \(\pm2e_i\) (including scalar axis), all \((\pm1,\pm1,\pm1,\pm1)\), and \(\sqrt2(\pm e_i\pm e_j)\) for distinct axes. At \(t=4,8\) put \(R=2^{1+t/4}\). For a degree-two minor in coordinates \((r,X,Y,Z)=(v_0,v_3,v_1,v_2)\) with
\[
 0\le R-r\le RB^2,\quad |X|\le RB,\quad |Y|,|Z|\le Re
\]
at the first place, its two Hadamard bounds are \(14^7 R^{22}B^{16}e^{12}\) and \(14^7 R^{22}\).

*Proof.* Normalizing a step gives the angle-\(\pi/4\) rotation about \(e_j\). The odd step multiplies the even numerator by the positive first-place unit \(\sqrt2-1\). The squared norms of the two multipliers are \(2+\sqrt2\) and \(2-\sqrt2\), the ratios \(n_{t+1}/n_t\). The initial rows are the doubled binary octahedral units. In each archimedean column the Euclidean length is at most \(\sqrt{14}\) times its entry bound. Replacing \(r\) by \(R-r\) multiplies the determinant by \((-1)^6\) by the triangular binomial change. Apply (P1) with \(I=4,\ L=6\). \(\square\)

[PROVED] On \(S_4\) at \((1,2,2,1)\) modulo \(7\), take the six pairs \((z_3,z_4)=(2,1)+7^k(i,j)\) for \(i,j\ge0,\ i+j\le2\). The evaluation determinant of \(1,z_3,z_4,z_3^2,z_3z_4,z_4^2\) has \(7\)-valuation \(8k\), and that of \(1,z_3,z_4,z_1,z_2,z_3z_4\) has valuation at least \(8k\) for the lifts with \(z_1\equiv1,z_2\equiv2\bmod 7\).

*Proof.* The dependent square roots satisfy \(z_2^2=15-2z_3^2-3z_4^2,\ z_1^2=10-z_2^2-z_3^2-z_4^2\), and their derivatives \(2z_1,2z_2\) are units. At each new digit this determines one lift. For the free monomials translate, then divide by \(7^{k(i+j)}\) columnwise. Binomial-polynomial evaluation on the triangular grid is unitriangular in total-degree order, with diagonal factorials for the ordinary powers. Their product is \(4\), a \(7\)-unit. In both determinants the valuation lower bound is \(k(0+1+1+2+2+2)=8k\) by (G6)'s local minor argument. \(\square\)

[PROVED] Put \(S_{4b}=V(Q,z_4^2-t_0z_1)\). Its affine slice \(z_4=w\) lies in the plane \(z_1=w^2,\ z_4=w\) and satisfies \(z_2^2+z_3^2=10-w^2-w^4\). The section at infinity is supported on a conic.

*Proof.* At \(t_0=0\) the support is \(z_4=0,\ z_1^2+z_2^2+z_3^2=0\). In the affine chart, substitution gives \((z_2+i z_3)(z_2-i z_3)=10-w^2-w^4\), an irreducible equation. The homogeneous complete intersection has degree four and the affine component has multiplicity one. \(\square\)

[PROVED] For the independent-real-rows determinant in (P1), put
\[
 \mathcal L=\{(i+2l,j,k): i=0,1,\ i+j+k+l\le d\},\qquad
 (x,y,z)=\beta/(4d)\quad(\beta\in\mathcal L).
\]
In identical row and column order on \(\mathcal L\), the column-scaled determinant has nonzero limit
\[
 \prod_{\alpha=(i+2l,j,k)\in\mathcal L}
 \frac{(i+2l)!\,j!\,k!}{2^l(4d)^{|\alpha|}} .
\]

*Proof.* The index condition is \(\lceil\alpha_1/2\rceil+\alpha_2+\alpha_3\le d\), a coordinatewise lower set. Replace each ordinary power on the integer grid by its monic falling factorial. This change is triangular with diagonal one. In any linear extension of coordinatewise order, evaluation of the products of falling factorials is triangular with the displayed factorial products on the diagonal. The factors \(2^{-l}(4d)^{-|\alpha|}\) are the limiting column factors in (P1). \(\square\)

[NUMERICAL] \(\displaystyle t\in\{2,4,6,8\},\ x=c/|c|,\ c\in\{(0,0,1),(1,1,1),(1,2,3)\},\
 \theta_0=0.137,\ m=\lceil N^{1/3}\rceil,\ b_F=\lceil2\pi/(me)\rceil,\
 b_J=\max(1,\lfloor b_F/\lceil N^{1/100}\rceil\rfloor)\).
For phase cell \(f=0,\ldots,b_F-1\) within \(I\), its packet index is \(\lfloor f b_J/b_F\rfloor\). The cap test uses binary64 and \(4(1-|P_\Pi q|^2)\le e^2+10^{-13}\). The chosen hyperplane mass in a packet is \(\max_{i,\xi}\#\{v\in J:v_i=\xi\}\). Matrix ranks and \(a+b\sqrt2\) determinants in the shell tables use exact integer arithmetic. The depth-one cap uses \(c=(0,-\sqrt{2-\sqrt2},\sqrt{2+\sqrt2})\). For the curve determinant set \(z_4=1,\ z_3=2+7^k i,\ 0\le i<4\), with columns \((1,z_3,z_3^2,z_3^3)\) and \((1,z_3,z_1,z_2)\). The independent-real-rows table uses \(\eta=1/40,\ t=8,16,40,80,160,320,640\) and 100 decimal digits.
