[PROVED] Let \(O=\mathbb Z[\sqrt2]\), \(z\mapsto z'\) its second embedding, \(T\ge2\). Let \(Q,G\in\mathbb R[z_1,z_2,z_3]\), \(\deg Q=2,\ \deg G\le2\), with \(Q=0\) a nonsingular affine ellipsoid and \(G\) nonzero somewhere on it. Put
\[
 S=\{z\in O^3:Q(z)=G(z)=0,\quad \max(\|z\|_\infty,\|z'\|_\infty)\le T\}.
\]
There are at most two real affine planes \(E_i\) such that
\[
 \#(S\setminus{\textstyle\bigcup_i} E_i)\ll_\varepsilon T^{1/2+\varepsilon}\qquad (\varepsilon>0).
\]
In particular, if each plane contains at most \(U\) points of \(S\), then \(\#S\ll U+T^{13/25}\) with absolute constant.

*Proof.* Homogenize with coordinate \(t\). A real affine change of coordinates gives the projective quadric \(X^2+Y^2+Z^2=t^2\). On it
\[
 \begin{pmatrix}t+Z&X+iY\\X-iY&t-Z\end{pmatrix}=u v^{\mathsf T}
 \quad\text{projectively},\qquad ([u],[v])\in\mathbb P^1_{\mathbb C}\times\mathbb P^1_{\mathbb C}.
\]
Indeed each nonzero rank-one matrix has unique image and row lines. Conjugation interchanges the two lines and conjugates their coordinates. The degree-two homogenization of \(G\) restricts to a nonzero biform \(F\) of bidegree \((2,2)\). Its factors are bihomogeneous by additivity of the extreme degrees in each grading.

Two coprime biforms of bounded degrees have \(O(1)\) common points, with constant depending only on the degrees. In the four standard affine charts write their dehomogenizations \(f(s,v),g(s,v)\). If both have positive \(v\)-degrees \(m,n\), they are coprime over \(\mathbb C(s)\). The square matrix of
\[
 (A,B)\longmapsto Af+Bg,\qquad
 \deg_v A<n,\quad\deg_v B<m,\quad\deg_v(Af+Bg)<m+n
\]
has nonzero determinant by coprimality. At a common finite zero \((s_0,v_0)\) its specialized image vanishes at \(v_0\), so \(s_0\) is a root of this determinant of bounded degree. At each \(s_0\) at least one polynomial remains nonzero since \(s-s_0\) cannot divide both. If one \(v\)-degree is zero, use its roots in \(s\) directly. This proves the intersection bound.

The real points of a factor distinct from its conjugate lie on their finite intersection (factors taken up to scalars). An invariant irreducible factor has bidegree \((1,1)\) or \((2,2)\). Each of the at most two factors of type \((1,1)\) is a projective linear form in the four matrix entries, and its conjugation invariance makes its plane real. Discard the plane at infinity if it occurs. It remains to count points when \(F\) itself is irreducible. Write \(C=\{F=0\}\). Its intersection with every projective plane has bounded cardinality by the intersection bound and bidegree \((2,2)\).

In the original affine coordinates \(z=(z_1,z_2,z_3)\), the restrictions to \(C\) of monomials of degree at most \(k\) span a space of dimension \(h_0=1\), \(h_k=4k\) for \(k\ge1\). Indeed homogenizing to degree \(k\) identifies their span with the restricted homogeneous forms of degree \(k\) on \(t\ne0\). Their pullbacks span all biforms of degree \((k,k)\), since every monomial of this bidegree is a product of \(k\) matrix entries. A biform vanishing on \(C\) is a multiple of \(F\) by the finite-intersection bound. Here \(C\) has infinitely many points off \(t=0\), since over generic \(s\) the nonconstant polynomial \(F(s,v)\) has a root and every plane cuts \(C\) in finitely many points. Hence the dimension is \((k+1)^2-\max(k-1,0)^2\) for \(k\ge1\).
Extend a monomial basis successively at each degree through \(D\ge 64\). Its size and total degree are
\[
 h=4D,\qquad A=\sum_{k=1}^D k(h_k-h_{k-1})=2D^2+2D-1 .
\]

Scale only the first embedding by \(T^{-1}\) into \([-1,1]^3\) and denote the scaled coordinates by \((x,y,z)\), in an order chosen below. The scaled equations are \(q=g=0\). Some component of \(\nabla q\times\nabla g\) does not vanish identically on \(C\). Indeed outside finitely many points an affine biform chart satisfies \(F_v\ne0\) on \(F=0\), by irreducibility in characteristic zero and the intersection bound (homogenize the derivative in the chart). There \(dg\) restricted to the smooth quadric is nonzero, since \(g\) on that chart equals \(F\) times a nowhere-zero factor away from \(t=0\). Permute coordinates so that \(J=q_y g_z-q_z g_y\) is such a component. Cut the \(x\)-axis at the abscissae of \(J=0\) on \(C\) and of the intersections with the six boundary planes. On \(J\ne0\) implicit differentiation of \(q=g=0\) gives
\[
 \binom{dy/dx}{dz/dx}
 =-\begin{pmatrix}q_y&q_z\\g_y&g_z\end{pmatrix}^{-1}\binom{q_x}{g_x}.
\]
For the first \(h\) derivatives of \(y,z\) the denominators are powers of \(J\) and the numerator degrees are bounded in terms of \(h\) by repeated differentiation. Also cut at the abscissae of all zeros on \(C\) of these numerators unless identically zero there. The intersection bound applied to the projective homogenizations on the quadric gives \(O_h(1)\) cuts. Each vertical plane contributes \(O(1)\) points above a cut. Between cuts the curve in the cube is a union of \(O(1)\) smooth graphs \((x,f(x),g_1(x))\), since each local graph extends across the interval by compactness of the cube, the excluded boundary and \(J\ne0\), and one fibre bounds their number.

For either graph coordinate \(p\) on \((a,b)\), its first \(h\) derivatives have fixed signs or vanish. For \(1\le k<h\), write \(d(x)=\min(x-a,b-x)\). In the direction of increase of \(|p^{(k)}|\), the \(k\)-fold difference with step of absolute size \(s=d(x)/(2k)\) has absolute value at least \(s^k|p^{(k)}(x)|\) by its iterated integral and the fixed sign. Since \(|p|\le1\), this difference has magnitude at most \(2^k\). Thus \(|p^{(k)}(x)|\ll_k d(x)^{-k}\).

The scaled abscissae of distinct integral first coordinates differ by at least \((2T^2)^{-1}\), by their nonzero difference norm. Within \(T^{-3}\) of \(a,b\) there are \(O(1)\) points by the vertical-plane bound. Divide the remaining interval on each side of its midpoint into \(O(1+\log T)\) dyadic intervals of lengths at most their distance from the nearest endpoint. Rescaling each such interval to length one gives bounded derivatives through order \(h-1\) of the scaled basis monomials along its graph, by the preceding estimates and the product rule.

On a subinterval of relative length \(\ell\), the evaluation determinant \(\Delta\in O\) of the original basis monomials at any \(h\) points satisfies
\[
 |\Delta|\ll_D T^A\ell^{\binom h2},\qquad |\Delta'|\ll_D T^A.
\]
Indeed divide each first-embedding column by \(T^{\deg}\), then replace rows by successive divided differences over the first \(1,\ldots,h\) abscissae. This extracts their Vandermonde product. Each order-\(j\) divided difference equals the \(j\)-th derivative at an intermediate point divided by \(j!\), by applying Rolle's theorem \(j\) times to the interpolation remainder. Repeated abscissae on one graph give identical rows. The conjugate bound follows by determinant expansion. Take
\[
 \ell=c_D T^{-2A/\binom h2},\qquad 0<c_D\ll_D1.
\]
Then \(|\Delta\Delta'|<1\) implies \(\Delta=0\). All evaluation rows from the subinterval have rank \(<h\), so a nonzero linear combination of the basis monomials vanishes on its points. By basis independence it is nonzero on \(C\), hence the finite-intersection bound gives \(O_D(1)\) points. Summing yields
\[
 \#S\ll_D(1+\log T)T^{2A/\binom h2},\qquad
 \frac{2A}{\binom h2}\xrightarrow[D\to\infty]{}\frac12,\qquad
 \left.\frac{2A}{\binom h2}\right|_{D=64}=\frac{16638}{32640}<\frac{13}{25}.
 \qquad\square
\]
