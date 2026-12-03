[PROVED] Let \(V=\mathbb Z_2[\sqrt2]\), \(\pi=\sqrt2\), \(v(\pi)=1\), \(v(n_t)=t\), \(D\ge1\). For \(0\le k\le t\) put
\[
 {\cal M}_{t,k}=\{M\in M_2(V):\det M=n_t,\ M_{10},M_{11}\in\pi^k V,\ M_{00}\in V^\times\},
 \qquad S_D=\sum_{r=0}^D r(r+1)^2 .
\]
Use the monomial basis of the degree-\(\le D\) quotient by \(\det M-n_t\) omitting multiples of \(M_{01}M_{10}\). For its full square evaluation determinants \(\Delta\) on \({\cal M}_{t,k}\),
\[
 \min_{\Delta\ne0}v(\Delta)=\tfrac{k}{2}S_D+O_D(1)
 \qquad(t-k\longrightarrow\infty).
\]
The prefix condition at depth \(k\ge1\) specifies an image line modulo \(\pi^k\). There are \(3\cdot2^{k-1}\) such lines.

*Proof.* Division by \(M_{01}M_{10}=M_{00}M_{11}-n_t\), in a monomial order with \(M_{01}M_{10}\) leading, gives the basis. Its columns are indexed by \(0\le i,j\le r\le D\), with \(u=\min(i,j)\), \(v_0=\max(i,j)\), and monomials
\[
 M_{00}^{r-v_0}M_{01}^{i-u}M_{10}^{j-u}M_{11}^{u}.
\]
The column is divisible by \(\pi^{kj}\), and \(\sum_{r,i,j}j=S_D/2\). Take
\[
 M(s,x,y)=
 \begin{pmatrix}s&sx\\ \pi^k sy&\pi^k(sxy+n_t\pi^{-k}/s)\end{pmatrix},
 \qquad (s,x,y)\in V^\times\times V^2 .
\]
After division by \(\pi^{kj}\), the column converges to \(s^rx^iy^j\). These monomials are independent on \(V^\times\times V^2\), by successive univariate polynomial identities. Fix as many parameter triples as columns with nonsingular limiting evaluation matrix. The valuation of its normalized determinant is eventually the fixed valuation of the limit.

In the lattice model of the tree, a primitive determinant-\(n_t\) matrix has elementary divisors \(1,\pi^t\) up to units. With \(L=M V^2\), the vertices from \(V^2\) to \(L\) are represented by \(L+\pi^jV^2\), \(0\le j\le t\), since consecutive lattices have index two and the endpoints have distance \(t\). Modulo \(\pi^k\), the \(k\)-th lattice is a free summand of rank one. Their number is \((2^{2k}-2^{2k-2})/(2^k-2^{k-1})\) by counting primitive generators. For the line spanned by the first basis vector, \(M(1,0,0)\) and \(M(1,1,0)\) have distinct projective matrix reductions even modulo \(\pi\). \(\square\)

[PROVED] Put \(N=2^t\), \(e=N^{-2/5}\), \(B=eN^\eta\), \(0\le\eta<2/5\), \(k=\kappa t+O(1)\), \(0\le\kappa<1\). For a full degree-\(\le D\) sphere determinant after removing a length-\(k\) prefix, let
\[
 I=\binom{D+2}{3},\qquad L=\tfrac{D+1}{2}I,\qquad S_D=3L+I .
\]
The two-place column bound forces vanishing for
\[
 \eta<\eta_{D,\kappa}:=\frac{D-1}{20(D+2)}
                 +\frac{3D+5}{4(D+2)}\,\kappa,\qquad
 \sup_{D\ge2}\eta_{D,\kappa}=\frac1{20}+\frac{3\kappa}{4}.
\]
For \(3\eta\ge2\kappa\), summing the fourth root of the dual covolume over prefix classes and phase packets gives the exponent
\[
 \frac25-\eta+\kappa+\frac{3\eta-2\kappa}{4}
 =\frac25-\frac{\eta}{4}+\frac{\kappa}{2}.
\]
The supremum saving certified by this sum and the column test, for fixed \(\kappa\), is at most \(1/80-5\kappa/16\).

*Proof.* On an exact-depth shell, remove the fixed prefix by inverse left multiplication on unit quaternions. This maps the Hopf core and the packet isometrically to another Hopf core and packet. The suffix has depth \(t-k\) and numerator radii \(R_1,R_2\asymp N^{(1-\kappa)/4}\). In a first-place unit frame of the rotated core at its phase midpoint write the coordinates as \((1-U,X,Y,Z)\), with widths \(O(B^2),O(B),O(e),O(e)\) for \(U,X,Y,Z\). The sphere gives \(X^2=2U-U^2-Y^2-Z^2\). The degree-\(\le D\) basis \(X^iY^jZ^lU^s\), \(i\le1\), has sum of \(i\) equal to \(I\) and each other index sum equal to \(L=\binom{D+3}{4}+\binom{D+2}{4}\). Both changes between this basis and the unit unrotated monomial basis have bounded coefficients by orthogonal substitution and monic reduction. Both have degree sum \(S_D\), also \(\sum_{r\le D}r(r+1)^2\) by their degree filtration. Doubling the integral numerators clears the fixed coordinate denominators. The absolute integral norm of the resulting determinant is at most
\[
 O_D(1)(R_1R_2)^{S_D}B^{2L+I}e^{2L}
 = O_D(1)N^{(I-L)/10+(2L+I)\eta-S_D\kappa/2}.
\]
Negativity gives the stated range. Each rotated packet has dual linear-form widths \(R_1 B^2,R_1 B,R_1 e,R_1 e\) at the first place and \(R_2\) in four coordinates at the second. Scaling the two-place lattice of integral forms by these widths gives covolume \(\asymp(R_1R_2)^4 B^3e^2\asymp N^{3\eta-2\kappa}\). There are \(\asymp N^\kappa\) prefixes up to the bounded Clifford frames and \(\asymp N^{2/5-\eta}\) phase packets for \(0\le\eta<2/5\). Substitution of \(\eta\le1/20+3\kappa/4\) gives the saving bound. \(\square\)
