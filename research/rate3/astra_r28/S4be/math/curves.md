[PROVED] Let \(K=\mathbb Q(\sqrt2)\), \(\mathfrak o=\mathbb Z[\sqrt2]\), \(z'\) denote coordinatewise conjugation in \(K\), and \(d_0\ge1\) be a fixed integer. Let \(F,G\in\mathbb R[z_1,z_2,z_3]\) have degrees at most two, with \(F_2\) positive definite and \(G\notin\mathbb RF\). Suppose
\[
 Z\subset\{z\in d_0^{-1}\mathfrak o^3:F(z)=G(z)=0\},\qquad
 Z\subset c_1+[-T,T]^3,\qquad
 Z'\subset c_2+[-T,T]^3,\quad T\ge1,
\]
\[
 \sup_{P\subset\mathbb R^3\ {\rm affine\ plane}}\#(Z\cap P)\le U,\quad U\ge1.
 \qquad\text{Then}\qquad \#Z\ll_{d_0} U+(1+T)^{13/25}.
\]

*Proof.* For \(\#Z\ge2\), fix \(z_0\in Z\), replace \(z\) by \(d_0(z-z_0)\), and transform the equations accordingly. Now \(z\in\mathfrak o^3\), \(|z|_\infty,|z'|_\infty\le B=\max(2,2d_0T)\). Completing the square in \(F\) gives a nonsingular ellipsoid, since its level contains two distinct points. In real affine coordinates \(x\) and homogenizing coordinate \(t\), its projective equation is \(\sum_{i=1}^3 x_i^2=t^2\). Over \(\mathbb C\) this is the rank-one matrix quadric
\[
 M=\begin{pmatrix}t+x_3&x_1+ix_2\\x_1-ix_2&t-x_3\end{pmatrix}
 =uv^{\mathsf T},\qquad ([u],[v])\in\mathbb P^1\times\mathbb P^1 .
\]
Conjugation interchanges the two projective factors and conjugates their entries. Substituting \(M=uv^{\mathsf T}\) into the degree-two homogenization of \(G\) gives a nonzero biform \(J\) of bidegree \((2,2)\). Indeed the ten quadratic monomials in the matrix entries give the nine distinct monomials of bidegree \((2,2)\), with the sole relation \(\det M=0\).

Two coprime biforms of bounded bidegrees have \(O(1)\) common projective pairs. After removing factors in \(u\) alone, the resultant in the two homogeneous \(v\)-coordinates is nonzero for coprime forms of positive \(v\)-degree. Its degree in \(u\) is bounded by the Sylvester determinant. Over each root at least one form is nonzero in \(v\), since otherwise the corresponding linear factor in \(u\) divides both. Factors in \(u\) alone are treated by substitution of their roots.

Each irreducible factor of \(J\) is bihomogeneous, by additivity of the highest and lowest degrees under multiplication in each grading. A factor distinct up to scalars from its conjugate contributes \(O(1)\) real points, by the intersection bound. A conjugation-invariant factor has bidegree \((j,j)\), \(j=1\) or \(2\). A \((1,1)\) form is linear in the entries of \(M\), so its real zeros lie in a real projective plane (take a nonzero real or imaginary part of the linear form in real projective coordinates). At most two such factors contribute \(O(U)\) affine points. It remains to bound the points on \(C=\{J=0\}\) when \(J\) is irreducible of bidegree \((2,2)\).

For \(d\ge0\) the degree-\(d\) homogeneous polynomials in the original projective coordinates restrict on the quadric to all biforms of bidegree \((d,d)\), by pairing the \(d\) entries of \(u\) with the \(d\) entries of \(v\) in each monomial. Among them those vanishing on \(C\) are exactly the multiples of \(J\), by the intersection bound and the infinitely many fibres of \(C\) over \([u]\). The chart \(t=1\) omits only finitely many points of \(C\), since \(t\) has bidegree \((1,1)\). Thus the dimensions of the degree-\(\le d\) affine restrictions are
\[
 h_0=1,\qquad h_1=4,\qquad h_d=(d+1)^2-(d-1)^2=4d\quad(d\ge2).
\]
In the integral coordinates \(z\), select a basis of restricted ordinary monomials by extending one at each degree. For \(D=100\) its cardinality and total degree are
\[
 H=h_D=400,\qquad A=\sum_{d=1}^D d(h_d-h_{d-1})=20199 .
\]

Put \(p=z/B\in[-1,1]^3\) in the first embedding. Let \(f,g\) be the equations in \(p\), \(L=\nabla f\times\nabla g\). Some \(L_j\) is generically nonzero on \(C\). In affine charts of the smooth quadric the reduced equation is the irreducible biform \(J\) times an invertible factor, and a nonconstant irreducible affine polynomial in characteristic zero does not divide all its first partial derivatives. Thus \(dg\) restricted to the tangent space of \(f=0\) is generically nonzero. Fix such a \(j\) and put \(s=p_j\). Every \(s\)-fibre has \(O(1)\) points by intersection with its \((1,1)\) hyperplane form. Where \(L_j\ne0\), differentiation on \(C\) with respect to \(s\) is \((L\cdot\nabla)/L_j\), so the derivatives \(\partial_s^k p_i\), \(1\le k\le H\), have polynomial numerators of degree \(O_H(1)\) and denominators powers of \(L_j\). Cut \([-1,1]\) at the \(s\)-coordinates of the intersections with the box walls, with \(L_j=0\), and with each such numerator that does not vanish identically on \(C\). These sets have \(O_H(1)\) points by homogenization and the biform intersection bound. On each complementary interval \((l,r)\), the real curve in the box consists of \(O(1)\) graphs over \(s\). Indeed each local implicit graph continues to both interval endpoints by compactness, with all interior points off the walls and \(L_j\ne0\), and one fibre bounds the number of graphs.

Along each graph, \(\partial_s^k p_i\) has constant sign or vanishes identically for \(1\le k\le H\), and its absolute value is monotone for \(k<H\). For \(\ell=\min(s-l,r-s)\) take a \(k\)-fold finite difference of step length \(\ell/(2k)\) in a direction of nondecreasing \(|\partial_s^k p_i|\). Its iterated integral and the bound \(|p_i|\le1\) give
\[
 (\ell/(2k))^k|\partial_s^k p_i(s)|\le 2^k,\qquad 1\le k<H.
\]
Within distance \(B^{-3}\) of a cut abscissa on either side there are \(O(1)\) possible values of \(z_j\), since two such values differ by \(\alpha\in\mathfrak o\) with \(|\alpha|\le B^{-2}\), \(|\alpha'|\le2B\), and \(0<|\alpha\alpha'|\in\mathbb Z\) if \(\alpha\ne0\). For bounded \(B\) the lattice box itself has bounded cardinality. Each such value gives \(O(1)\) points. Divide the rest into \(O(1+\log B)\) intervals per graph by dyadic distances to its ends. Each interval has length at most a constant times its distance to the nearer end of the graph. After affine rescaling of each interval to length one, all coordinates \(p_i\) and the selected monomials \(p^\beta\) have derivatives through order \(H-1\) bounded by constants depending only on \(D\).

Divide each rescaled interval into \(O(B^{51/100})\) pieces of length at most \(B^{-51/100}\). For \(H\) points on one such piece write \(\Delta=\det(z_\nu^\beta)_{\nu,\beta}\in\mathfrak o\). In the first embedding the column factors are \(B^{|\beta|}\). Taking divided-difference rows of orders \(0,\ldots,H-1\) of \(p^\beta\) bounds the remaining determinant by \(O_D(1)\) times the Vandermonde in the parameters. Indeed each divided difference of order \(k\) is bounded by the derivative supremum divided by \(k!\), by repeated Rolle's theorem. Coincident parameters on one graph give coincident rows. Expansion of the conjugate determinant gives \(|\Delta'|\ll_D B^A\). Hence
\[
 |\Delta\Delta'|\ll_D B^{2A-(51/100)\binom H2}=B^{-300}\,O_D(1)<1
\]
for sufficiently large \(B\), so \(\Delta=0\). Every evaluation matrix on one piece has rank less than \(H\). A nonzero linear combination of the selected monomials therefore vanishes on all its points and is nonzero as a restriction to \(C\), by the basis choice. Its degree-\(D\) homogenization gives a biform coprime to \(J\), so the piece contains \(O_D(1)\) points. Thus
\[
 \#Z\ll_D U+(1+\log B)B^{51/100}
 \ll_{d_0} U+(1+T)^{13/25}.\qquad\square
\]
