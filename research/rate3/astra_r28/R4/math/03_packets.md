[CONDITIONAL: base quadric lemma] At the base parameters \(\Pi=g\operatorname{span}(1,k)\), \(\xi=1/100\), \(e\asymp R^{-8/5}\), \(\lambda\asymp R^{-8/5+\xi}\), the evaluation kernel of the fourteen integral monomials with one square omitted is nonzero on a phase packet of doubled numerators.

[CONDITIONAL: base (C)] For \(F,G\in K[c_1,c_2,c_3,c_4]_{\le2}\) with \(F_2\) definite positive at both places, the nonproportional slices at \(c_4=s\in K\), in two translated cubes of radius \(T\) over \(d_0^{-1}S^3\) and of plane occupancy at most \(U\), have cardinality \(\ll_{d_0} U+(1+T)^{13/25}\).

[PROVED] For every real \(\Pi\), \(a=8/5\), \(0<\xi<1/20\), \(e=R^{-a}\), \(\lambda=R^{-a+\xi}\), let \(E\subset S^4\) be a packet of doubled numerators \(z=2w,\ w\cdot w=n\), \(|P_{\Pi^\perp}q|\ll e\), \(s(q)\in J\), \(|J|\ll\lambda\), \(q=z_1/|z_1|\). Both radii are \(\asymp R\). There is \(G\in K[z]_{\le2}\setminus KQ\) with \(G(E)=0\), \(Q(z)=z\cdot z-4n\), for all large \(R\).

*Proof.* In the original coordinates omit \(z_3^2\) (indices \(0,1,2,3\)). The fourteen degrees sum to \(4+9\cdot2=22\). In the orthonormal frame consisting of the middle radius, its tangent and two transverse axes, write \(q=(1+p,l,u,v)\). The widths about \((1,0,0,0)\) are \(O(\lambda^2),O(\lambda),O(e),O(e)\) by \(1-\sqrt{1-u^2-v^2}\cos(s-s_J)=O(e^2+\lambda^2)\). Eliminate \(l^2=-2p-p^2-u^2-v^2\) after rotation and translation. The resulting change-of-column coefficients are uniformly bounded polynomials of bounded degree in the entries of the orthogonal frame. In the new monomials the four degree sums are \((6,4,6,6)\), since in all fifteen monomials they are \((6,6,6,6)\). For any fourteen rows, column scaling gives \(|\sigma_1\Delta|\ll R_1^{22}\lambda^{16}e^{12}\) and \(|\sigma_2\Delta|\ll R_2^{22}\), where \(R_i=|\sigma_i z|\). Thus the unnormalized integral determinant satisfies
\[
 |N\Delta|\ll R^{44}\lambda^{16}e^{12}
 =R^{-4/5+16\xi},\qquad
 -4/5+16/25=-4/25 .
 \tag{Q}
\]
Since \(\Delta\in S\), the bound \(|N\Delta|<1\) forces every fourteen-row minor to vanish. Fewer than fourteen rows also give a kernel. The missing square has coefficient one in \(Q\). \(\square\)

[PROVED] Let \(Z\subset d_0^{-1}S^3\) lie in translated cubes of radius \(T\ge1\) at both places. At the first place suppose \(f=g=0\) on \(Z\), with \(f,g\in\mathbb R[x_1,x_2,x_3]_{\le2}\), \(f_2\) definite positive, \(g\notin\mathbb R f\). If every real affine plane meets \(Z_1\) in at most \(U\ge1\) points, then, uniformly in both real polynomials,
\[
 \# Z\ll_{d_0} U+(1+T)^{13/25},\qquad
 \# Z\ll_{d_0,\epsilon} U+(1+T)^{1/2+\epsilon}\quad(\epsilon>0).
 \tag{C'}
\]

*Proof.* For at least two points translate by one of them and multiply by \(d_0\), giving two integral coordinate triples bounded by \(B=\max(3,2d_0T)\). The translated quadric containing two different real points is an ellipsoid of positive radius by completing squares. In real affine coordinates and a homogenizing variable \(t\), its complexification is
\[
 \det\begin{pmatrix}t+x_3&x_1+i x_2\\x_1-i x_2&t-x_3\end{pmatrix}=0 .
\]
A nonzero rank-one matrix is \(uv^t\) projectively, with a unique pair in \(\mathbb P^1\times\mathbb P^1\). Conjugation of the original real coordinates interchanges the factors and conjugates them. The homogeneous quadratics in the entries yield all nine \((2,2)\) monomials by pairing factors. The ten-dimensional source has kernel spanned by the determinant. Thus the homogenized \(g\) gives a nonzero biform \(J\).

Coprime biforms of bounded bidegrees intersect in \(O(1)\) points. Indeed remove factors in \(u\) alone, treating each such fibre by substitution in the other form. For the remaining forms of positive \(v\)-degree their Sylvester determinant in \(v\) is nonzero over \(\mathbb C(u)\), since a nontrivial syzygy with multiplier degrees below the opposite degrees contradicts coprimality by division. Clearing denominators introduces only vertical factors. In each projective chart the resultant has bounded degree in \(u\), and both forms cannot vanish on an entire remaining fibre. This also treats constant-in-\(v\) factors by substitution. Factors of \(J\) are bihomogeneous by additivity of extreme degrees. A component different from its conjugate has only \(O(1)\) real points. An invariant component has equal bidegrees, hence is \((1,1)\) or \((2,2)\). In the first case a nonzero real or imaginary part of its linear equation on the matrix entries gives a real plane or an empty affine locus. At most two such components cost \(O(U)\), including multiplicities. Any remaining component has bidegree \((2,2)\), exhausts \(J\), and occurs once.

On the irreducible \((2,2)\) curve, restrictions of polynomials of affine degree \(\le j\) have dimension \(h_0=1,\ h_j=4j\ (j\ge1)\). Indeed the restrictions to the quadric after homogenization are all \((j,j)\) forms. A form vanishing along the curve is divisible by \(J\), by the intersection bound and the infinitely many fibres of \(J\) over \([u]\). The plane at infinity removes only finitely many points. Subtracting the dimension of multiples gives \((j+1)^2-(j-1)^2\) for \(j\ge1\). Extend an ordinary monomial basis in the original integral coordinates degree by degree to degree \(D\). Its size and degree sum are
\[
 H=4D,\quad A=\sum_{j=1}^D j(h_j-h_{j-1})=2D(D+1)-1 .
\]
The independence here is over \(\mathbb C\). The evaluations of the chosen monomials at integral points still lie in \(S\).

Scale the original first-place coordinates to \(p=z_1/B\). For the scaled equations put \(L=\nabla f\times\nabla g\). Some \(L_i\) is generically nonzero because on a smooth product chart the restriction of \(g\) is the reduced irreducible equation times a unit, and in characteristic zero some first partial derivative of that equation is nonzero of smaller degree. Every coordinate fibre is bounded by the intersection bound with its \((1,1)\) plane. For \(s=p_i\), differentiation where \(L_i\ne0\) is \((L\cdot\nabla)/L_i\). Cut \([-1,1]\) at its ends and at the abscissas of the box walls, \(L_i=0\), and zeros of each nonidentically zero numerator of \(\partial_s^k p_j\), \(1\le k\le H\), on the curve. These sets have \(O_D(1)\) abscissas by the intersection bound and the differentiation rule. On each open interval the compact-box implicit branches extend throughout the interval because an interior limit is off the walls and has \(L_i\ne0\), so the local graph continues uniquely. Thus one fibre bounds the number of branches. Cut fibres themselves cost \(O_D(1)\).

On such a graph \(|\partial_s^k p_j|\) is monotone for \(1\le k<H\), with constant sign of the derivative of order \(k\). At distance \(d\) from the nearer end, take a \(k\)-fold forward or backward difference of step \(d/(2k)\) towards nondecreasing magnitude. Its integral representation gives \((d/(2k))^k|\partial_s^k p_j|\le2^k\). Within \(B^{-3}\) of an end on one side, two distinct \(z_{1,i}\) would have a nonzero integral difference of absolute norm \(\le B^{-2}2B<1\). Thus each end costs one fibre. Divide the rest into \(O(1+\log B)\) intervals of length at most their distance from the ends, using dyadic distances and the midpoint. After rescaling each to unit length, derivatives of the basis monomials in \(p\) through order \(H-1\) are bounded in terms of \(D\) only.

Subdivide into intervals of length \(\le B^{-\beta}\). For \(H\) rows on the same graph and interval, divided-difference row elimination gives
\[
 |\Delta_1|\ll_D B^A B^{-\beta\binom H2},\quad
 |\Delta_2|\ll_D B^A,\quad
 |N\Delta|\ll_D B^{2A-\beta\binom H2}.
\]
Indeed the row factors form the Vandermonde product. An order-\(k\) divided difference is bounded by the supremum of the \(k\)-th derivative divided by \(k!\), by repeated Rolle. Coincident parameters give zero. For \(D=100,\ H=400,\ A=20199,\ \beta=51/100\), the last exponent is \(40398-40698=-300\). More generally \(2A/\binom H2\to1/2\). For fixed \(\epsilon>0\) take \(D\) large and \(\beta=1/2+\epsilon/2\). Then all such determinants vanish for large \(B\). A nonzero combination of the basis vanishes on the piece, but has nonzero restriction to the curve. The intersection bound gives \(O_D(1)\) points there, also when there are fewer than \(H\) rows. Summing costs \(O_D((1+\log B)B^\beta)\). Bounded \(B\) gives a bounded lattice count. \(\square\)

[PROVED] With \(E\) as in (Q), either \(E\) lies in at most two affine \(K\)-hyperplanes or
\[
 |E|\le R^{759\xi/800+o(1)}\le R^{19\xi/20+o(1)}.
 \tag{P}
\]
Using the second bound of (C'), the exponent can be replaced by \(15\xi/16+o(1)\).

*Proof.* Let \(T_1\) rotate to the four axes of (Q) and divide by \(R\lambda^2,R\lambda,Re,Re\). Let \(T_2=R^{-1}I\). Differences have transformed cube norm \(O(1)\). The two-place lattice of \(S^4\) after this map has determinant
\[
 D_\Lambda=(\sqrt8)^4|\det T_1\det T_2|\asymp R^{-8}\lambda^{-3}e^{-2}=R^{-3\xi}.
\]
For its cube minima \(l_1\le\cdots\le l_8\), \(\prod l_i\asymp D_\Lambda\). The determinant of independent minimum vectors gives the lower bound. For the upper bound choose nested spans of successively shortest independent vectors and a lattice basis adapted to these saturated sublattices. In a cube of radius \(M\to\infty\), use residues of basis coordinates modulo the least powers of two \(k_i>2M/l_i\). For the last differing coordinate \(j\) of a collision, division of the difference by \(k_j\) gives a lattice vector outside the \((j-1)\)-span of norm \(<l_j\), since \(k_j\mid k_i\) for \(i\le j\). Thus the cube count is \(\le\prod k_i\le(4M)^8/\prod l_i\). Tiling by any fixed lattice parallelepiped gives count \((2M)^8/D_\Lambda+O_\Lambda(M^7)\).

For successive \(K\)-minima \(\mu_i\), \(\mu_i\le l_{2i-1}\le l_{2i}\le\sqrt2\mu_i\) because \(2i-1\) rationally independent vectors have \(K\)-rank at least \(i\), and \(i\) independent vectors and their \(\sqrt2\)-multiples are rationally independent. Take columns of \(V\) successively at the four \(K\)-minima. With \(D=\det V\), Hadamard gives
\[
 1\le|ND|\ll (\prod\mu_i)^2/D_\Lambda\ll1.
\]
Each \(|\det(T_j V_j)|\ll\prod\mu_i\) and their product is \(\gg(\prod\mu_i)^2\). Each is comparable to \(\prod\mu_i\). For \(x=Vc\in S^4\) of bounded transformed norm, Cramer's rule gives \(|\sigma_j c_i|\ll1/\mu_i\) and \(Dc_i\in S\). Thus \(d_0c_i\in S\) for a fixed integer divisible by every possible \(|ND|\).

Affine rank \(\le3\) gives one hyperplane. Otherwise use coordinates \(z=z_0+Vc\), \(z_0\in E\). The differences span and have bounded transformed norm, so \(\mu_4\ll1\). Put \(t_i=\log_R\mu_i^{-2}\). Then \(t_1\ge t_2\ge t_3\ge t_4\ge-o(1),\ \sum t_i=3\xi+o(1)\). Transform \(Q,G\) to \(F,P\). If \(P(\cdot,s)=uF(\cdot,s)\) on a whole polynomial slice at an occurring \(s=c_4\), the nonzero \(c_1^2\)-coefficient of \(F\) gives \(u\in K\), independent of \(s\). A nonzero coefficient of \(P-uF\) in the three other variables is a polynomial of degree at most two in \(c_4\), so at most two levels are proportional. Hence \(P-uF=(c_4-s)A(c)\) with \(A\ne0\) of degree \(\le1\). The entire packet lies in at most two hyperplanes, including the constant-\(A\) case.

Otherwise each slice is nonproportional, positive definite at both places, in two integral-coordinate cubes of radius \(T\ll1+\mu_1^{-1}\) after multiplying by \(d_0\). Each plane in these coordinates maps to a plane of the original shell, hence \(U=R^{o(1)}\) by (L5). The number of slice levels is \(O(1+\mu_4^{-2})\) by (H3). With \(2b\) the curve exponent, the total exponent is
\[
 t_4+b t_1\le 3b\xi+(1-3b)t_4+o(1)\le\tfrac34(1+b)\xi+o(1)
 \quad(0<b<1/3).
\]
Indeed \(t_1\le3\xi-3t_4+o(1)\) and \(4t_4\le3\xi+o(1)\). Equation (C') gives \(2b=13/25<53/100\). Using \(b=53/200\) gives \(759/800<19/20\). At \(b=13/50\) the coefficient is \(189/200=15/16+3/400\). Using \(b=1/4+\epsilon/2\) for every fixed \(0<\epsilon<1/6\) and taking the infimum after the uniform limsup gives \(15/16\). \(\square\)
