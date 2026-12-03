[PROVED] Let \(A=\mathbb Z[\sqrt2]\), \(K=\operatorname{Frac}A\), \(\tau(\sqrt2)=-\sqrt2\), \(z^+=z,\ z^-=\tau z\), \(N=2^j\), \(Q(z)=\sum_{i=1}^4 z_i^2-4n_j\), \(R_\pm=2\sqrt{n_j^\pm}\asymp N^{1/4}\). For two real two-planes \(\Pi_\pm\) through the origin and fixed \(C\ge1\), put
\[
 X_{a,v}=\{z=2w\in A^4:Q(z)=0,\quad
 |P_{\Pi_+^\perp}z^+|\le C R_+N^{-a},\quad
 |P_{\Pi_-^\perp}z^-|\le C R_-N^{-v}\}.
\]
Take \(a>0,\ v\ge0,\ 0\le p\le a\). For \(p>0\) restrict \(X_{a,v}\) to \(\arg P_{\Pi_+}z^+\in J\), \(|J|\le C N^{-p}\), and denote the result by \(Z\). For \(p=0\) take \(Z=X_{a,v}\). If \(d\ge1\) is fixed and
\[
 a+v+p>\frac34+\frac{1/2-p}{d+1},
 \tag{1}
\]
then, uniformly in \(\Pi_\pm,J\), for all large \(N\),
\[
 \exists G\in A[z_1,\dots,z_4]_{\le d}\setminus(Q):
 \quad G|_Z=0,\qquad
 \max_{\alpha,\pm}|[G]_\alpha^\pm|\le N^{O_d(1)} .
\]
The least integers \(d\) satisfying (1) at \((a,v,p)=(2/5,2/5,0),(3/8,2/5,0)\) are respectively \(10,20\).

*Proof.* Use the degree-\(\le d\) monomials with second exponent at most one. Monic division by \(Q\) gives a basis modulo \((Q)\). With \(I=\binom{d+2}{3},\ L=(d+1)I/2\), the four exponent sums are \((L,I,L,L)\) by summing the two simplices of degrees \(d,d-1\) in the three unrestricted exponents. Write \(S=3L+I\). For each full evaluation determinant \(\Delta\in A\), at each embedding extract \(R_\pm^S\) by normalizing the coordinates to the unit sphere.

At the first place use coordinates \((1+r,s,y_1,y_2)\) in an orthonormal frame beginning in \(\Pi_+\) at the midpoint and tangent of \(J\) (arbitrary for \(p=0\)). Then
\[
 |s|\ll N^{-p},\qquad |r|\ll N^{-2p},\qquad
 |y_i|\ll N^{-a},\qquad s^2=-2r-r^2-y_1^2-y_2^2 .
\]
Indeed the radius of the core projection is \(\sqrt{1-|y|^2}\). The radial and tangential directions contribute \(O(|y|^2+|J|^2),O(|J|)\) for \(p>0\). For \(p=0\) the radial and tangential bounds are constant. At the second place use coordinates \((x',s',y_1',y_2')\) with the first two axes in \(\Pi_-\), so \(|y_i'|\ll N^{-v}\). At either place the chart basis with second exponent at most one spans the original normalized columns with coefficients \(O_d(1)\) by orthogonal substitution, bounded translation and monic quadratic reduction. Factoring the chart monomial scales gives
\[
 |\Delta\tau\Delta|\ll_{C,d}
 N^{S/2-(2p+2a+2v)L-pI}
 =N^{(3/2-2(a+v+p))L+(1/2-p)I}.
\]
A nonzero integral norm has absolute value at least one. Under (1) all full minors vanish. An empty evaluation matrix admits \(G=1\). Otherwise the cofactors of a maximal family of independent rows on independent columns and one additional column give \(G\). Their entries before normalization are \(O_d((1+R_\pm)^d)\) at both places. At the two parameter pairs, (1) reduces to \(d+1>10,20\), respectively. \(\square\)

[PROVED] Uniformly for fixed \(a,v\ge0\), writing \(s=a+v\),
\[
 \#X_{a,v}\le N^{\max\{0,1-s,\ 1/2-s/3\}+o(1)}.
 \tag{2}
\]
For \((a,v)=(3/8,0),(2/5,0)\), the entire set is covered, respectively, by \(O(N^{5/16})\), \(O(N^{3/10})\) parallel affine \(K\)-hyperplanes of both-place coefficient heights \(N^{O(1)}\). For paired tubes,
\[
 \#X_{3/8,3/8}\le N^{1/4+o(1)},\qquad
 \#X_{2/5,2/5}\le N^{7/30+o(1)} .
\]

*Proof.* Let \(k\) be the affine \(K\)-rank of a nonempty subset of the shell, \(z_0\) one of its points. For \(k\le2\) a line meets the sphere at most twice, so a set of at least three points spans an affine two-plane. In the latter case E5 applies to \(w=z/2\) since its binary norm reduction uses only the fixed norm and half-integral coordinates of polynomial height at both places. For \(k\ge3\) project onto \(k\) original coordinates injectively on its affine span, using a nonzero \(k\)-minor of independent differences. Let \(W_i^\pm\) be orthogonal bounding-ellipsoid semiaxes for the projected differences at each place, all \(N^{O(1)}\) with reciprocals \(N^{O(1)}\). For the lattice of rows \(l\in A^k\), measure \((l^+,l^-)\) after resolving each row in the corresponding orthonormal frame and multiplying coordinates by its semiaxes. The covolume is \((2\sqrt2)^k\prod_i W_i^+W_i^-\). Write \(m_i\) for the successive Euclidean minima. In an orthonormal basis along a shortest independent flag, divide coordinate \(i\) by \(m_i\). A lattice vector with last nonzero coordinate \(i\) had length at least \(m_i\), hence the transformed minimum is at least one. Packing half-unit balls gives \(\prod_{i=1}^{2k}m_i\ll_k\prod_i W_i^+W_i^-\). The first \(2h-1\) independent vectors have \(K\)-rank at least \(h\). Select successively \(K\)-independent rows of lengths \(L_h\le m_{2h-1}\). Each row pairs nontrivially with some projected integral difference and both values have absolute value \(\ll L_h\). Thus \(L_h\gg1\). The sorted integral coordinates \(x_i\) obtained by applying these rows to the projected differences have widths at both places \(O(N^{t_i/2})\), where
\[
 t_1\ge\cdots\ge t_k\ge0,\qquad
 \sum_i t_i\le \log_N\prod_i W_i^+W_i^-+O(1/\log N)
 \tag{3}
\]
by \(\prod_h L_h^2\le\prod_i m_i\). The chosen rows have polynomial height by these bounds and the lower bounds on the semiaxes.

Each coordinate takes \(O(N^{t_i})\) values since every nonzero integral difference has absolute norm at least one, giving first-place spacing \(\gg N^{-t_i/2}\). On fixing the \(k-2\) narrowest coordinates the original points lie in an affine two-plane, costing \(N^{o(1)}\) by E5. At embedding \(\sigma\) the projected core plane has dimension at most two, and the projected differences perpendicular to it have size \(\ll R_\sigma N^{-a_\sigma}\), \((a_+,a_-)=(a,v)\). Extend this core image to a two-plane if necessary. Take two semiaxes \(O(R_\sigma)\) and \(k-2\) of size \(O(R_\sigma N^{-a_\sigma})\), with fixed implied factors. The right side of (3) is at most \(k/2-(k-2)s+O(1/\log N)\). For \(k=4\) the two smallest exponents sum to at most half this quantity. For \(k=3\) the smallest is at most one third. This proves (2). For \(k=4,v=0\) the single coordinate \(x_4\) takes \(O(N^{(2-2a)/4})\) values, giving the asserted parallel pencil. For \(k\le3\) an integral equation of polynomial height for one containing hyperplane follows by minors of affine differences. \(\square\)

[PROVED] For \(1/2\le u\le1\) put
\[
 q(u)=
 \begin{cases}
 (11-12u)/14,&1/2\le u\le6/11,\\
 1/2-u/3,&6/11\le u\le1 .
 \end{cases}
 \qquad \#X_{u,0}\le N^{q(u)+o(1)}.
 \tag{4}
\]
In particular the integral mass of a union of \(O(N^{1/20})\) such tubes is at most \(N^{37/100+o(1)}\) at \(u=163/300\), and at most \(N^{17/60+o(1)}\) at \(u=4/5\).

*Proof.* Partition the first phase into \(O(N^b)\) intervals, \(0\le b\le u\). In each, the four first-place difference semiaxes from the chart of (1) have sizes \(O(R_+N^{-h})\), \(h=b,2b,u,u\). For affine rank three the product of the projected three semiaxes is at most a constant times the product of the three largest original ones since the coordinate projection is a contraction and its third exterior power has norm at most one. The projected ellipsoid has all semiaxes at least the smallest original one, by surjectivity of the orthogonal coordinate projection onto its target. The conjugate semiaxes are all \(O(R_-)\). Thus (3), E5 and the same plane slicing give total exponent at most
\[
 b+\max\left\{0,\frac{2-3b-2u}{2},
 \frac{3/2-b-u-\min(2b,u)}3\right\} .
\]
Taking respectively \(b=(3-2u)/7,\ 1-4u/3,\ 0\) on \([1/2,6/11],\ [6/11,3/4],\ [3/4,1]\) gives (4). Substitution yields \(q(163/300)=8/25,\ q(4/5)=7/30\). \(\square\)

[PROVED] For \(M\ll N^{1/20}\), let \(a_i\) be unit quaternions, \(1\le i\le M\), and let \(\mathcal S\) consist of unit quaternions of the form
\[
 q=a_i\frac{1-s^2-r^2+2s\mathbf k+2r v}{1+s^2+r^2},\qquad
 v\perp\langle1,\mathbf k\rangle,\quad |v|=1,\quad
 |s|\le1/8,\quad |r|\ll N^{-4/5}.
\]
Then
\[
 \#\{z=2w\in A^4:Q(z)=0,\ z^+/R_+\in\mathcal S\}
 \le N^{17/60+o(1)} .
\]
Using (2) of \(\mathrm{sections}\), the upper bound improves to \(N^{19/100+o(1)}\). In particular the \(N^{3/8+o(1)}\) distinct points in either of the two arrays of H2, \(\mathrm{obstruction}\), with these parameters cannot all be integral.

*Proof.* For each \(i\) the norm of the projection perpendicular to \(a_i\langle1,\mathbf k\rangle\) equals \(2|r|/(1+s^2+r^2)\). Apply (4), or apply (2) of \(\mathrm{sections}\) with \(a=4/5,\ v=0\) to obtain exponent \(1/20+7/50=19/100\). The first array takes \(r=\lambda s^{2d+1},\ 0<\lambda\le N^{-4/5}\). The second takes \(0\le r\le N^{-4/5}\) with \(v\) allowed to vary. Both bounds are strictly below \(3/8\) in the exponent. \(\square\)
