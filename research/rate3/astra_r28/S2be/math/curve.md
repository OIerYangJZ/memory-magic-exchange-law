[PROVED] Let \(K=\mathbb Q(\sqrt2)\), \(\mathfrak o=\mathbb Z[\sqrt2]\), \(D_0\in\mathbb N_{\ge1}\), \(T\ge2,\ U\ge1\). Let \(F,G\in K[z_1,z_2,z_3]_{\le2}\), \(G\notin KF\), with the quadratic part of \(F\) positive definite in the first embedding. Let
\[
 S\subseteq\{z\in D_0^{-1}\mathfrak o^3:F(z)=G(z)=0\},\qquad
 \sigma_i S\subseteq v_i+[-T,T]^3\quad(i=1,2),\qquad
 \sup_{\substack{P\subset\mathbb R^3\\P\text{ affine plane}}}\#(\sigma_1 S\cap P)\le U .
\]
Then \(\#S\ll_{\varepsilon,D_0} U+T^{1/2+\varepsilon}\) for every \(\varepsilon>0\).

*Proof.* For \(\#S\ge2\), replace \(z\) by \(D_0(z-z_0)\), \(z_0\in S\), and \(T\) by \(2D_0T\). Thus \(S\subset\mathfrak o^3\), \(\|\sigma_i z\|_\infty\le T\). The real quadric contains two distinct points, hence by completion of squares is a nonsingular ellipsoid. Over \(\mathbb R\) its homogenization is affinely equivalent in the chart \(t=1\) to \(x^2+y^2+z^2=t^2\). Over \(\mathbb C\) write
\[
 \begin{pmatrix}t+z&x+iy\\x-iy&t-z\end{pmatrix}=p q^{\mathsf T},
 \qquad ([p],[q])\in\mathbb P^1\times\mathbb P^1 .
\]
Projectively these are exactly the nonzero matrices of determinant zero. Conjugation interchanges the two factors by \(([p],[q])\mapsto([\bar q],[\bar p])\). The restrictions of degree-\(j\) homogeneous forms are all biforms of bidegree \((j,j)\), since the \(j\) left and \(j\) right factors in every monomial can be paired. The degree-two kernel has dimension \(10-9=1\), so the degree-two homogenization of \(G\) restricts to a nonzero \((2,2)\)-form \(J\). Indeed proportionality of \(G,F\) over \(\mathbb C\) would give proportionality over \(K\) by comparing a nonzero coefficient of \(F\).

Two coprime biforms of bounded bidegrees have \(O(1)\) common projective zeros. After removing factors depending only on \(p\), the homogeneous resultant in \(q\) is nonzero and has bounded degree in \(p\) by its Sylvester determinant. Each resulting \(p\)-fibre has boundedly many zeros since simultaneous identically zero restrictions would give a common factor in \(p\). The removed fibres give the same bound by direct substitution. The irreducible factors of \(J\) are bihomogeneous by additivity of extreme degrees in both gradings. A component unequal to its conjugate therefore contains \(O(1)\) real points. An invariant irreducible component has bidegree \((1,1)\) or \((2,2)\). A \((1,1)\)-form is a linear form in the four matrix entries, so its real points in \(t=1\) lie in an affine real plane or are empty. These factors cost \(O(U)\). In the remaining case \(J\) itself is irreducible. Denote its projective curve by \(C\).

In the original affine \(K\)-coordinates the dimension \(h_j\) over \(\mathbb C\) of the restrictions of ordinary monomials of degree \(\le j\) to \(C\) equals
\[
 h_0=1,\qquad h_j=(j+1)^2-(j-1)^2=4j\quad(j\ge1).
\]
Indeed homogenization gives all \((j,j)\)-forms, and a form vanishing on \(C\) is divisible by \(J\) by the resultant bound. The affine chart omits only finitely many curve points, again by the resultant bound. In particular every affine coordinate fibre contains \(O(1)\) points. Extend a monomial basis degree by degree through \(D\ge2\), obtaining \(\mathcal M\) with
\[
 h=\#\mathcal M=4D,\qquad A=\sum_{m\in\mathcal M}\deg m
 =\sum_{j=1}^{D}j(h_j-h_{j-1})=2D(D+1)-1 .
\]
Fix \(D=D(\varepsilon)\) such that \(2A/\binom h2<\beta=\tfrac12+\tfrac{\varepsilon}{2}\), since \(2A/\binom h2\to\tfrac12\).

In the first embedding put \(v=z/T\). Write \(f,g\) for its two transformed equations and \(L=\nabla f\times\nabla g\). Some \(L_j\) is nonzero on a dense open subset of \(C\), since on the smooth quadric the equation \(J\) is reduced, and on an affine product chart at least one of its two partial derivatives is nonzero and coprime to it, by irreducibility and characteristic zero. Fix this \(j\) and put \(s=v_j\). Away from \(L_j=0\), implicit differentiation gives
\[
 \partial_s=\frac{L\cdot\nabla}{L_j}.
\]
Cut \([-1,1]\) at the values of \(s\) of the intersections with \(L_j=0\), the walls of \([-1,1]^3\), and the zeros on \(C\) of those numerators nonzero in \(\mathbb C(C)\) among the numerators of \(\partial_s^k v_i\) for \(1\le k\le h,\ 1\le i\le3\). There are \(O_D(1)\) cut values since the differentiation rule bounds the numerator degrees and homogenization reduces each intersection to the resultant bound. On each complementary interval \((a,b)\), the curve in the box consists of \(O_D(1)\) graphs over \(s\). Indeed each local graph continues throughout the interval by compactness and \(L_j\ne0\), and a single fibre bounds their number. The cut fibres cost \(O_D(1)\).

On every graph \(\partial_s^k v_i\) is monotone for \(1\le k<h\). Put \(u_0=\min(s-a,b-s)\). The \(k\)-th forward or backward finite difference, of step \(u_0/(2k)\), is the integral of the \(k\)-th derivative over a \(k\)-cube, up to sign. In the direction where the derivative keeps its sign and has magnitude at least its value in absolute value at \(s\), this gives
\[
 |\partial_s^k v_i(s)|\le 2^k(2k/u_0)^k .
\]
Within distance \(T^{-3}\) of either endpoint, any two parameter coordinates \(z_j,\tilde z_j\in\mathfrak o\) on that side satisfy
\[
 |\mathrm N_{K/\mathbb Q}(z_j-\tilde z_j)|\le T^{-2}(2T)<1
\]
for \(T>2\), so one fibre suffices. Split the rest into \(O(1+\log T)\) dyadic intervals at either endpoint, also cutting at the midpoint. For an interval of length \(\rho\) and left end \(s_0\) one has \(u_0\gg\rho\). In \(u=(s-s_0)/\rho\) each coordinate and its derivatives through order \(h-1\) are \(O_D(1)\). The same holds for each monomial \(m(v)\in\mathcal M\).

Divide each such \(u\)-interval into \(O(T^\beta)\) intervals of length at most \(T^{-\beta}\). For \(h\) distinct points on one graph in one interval put
\[
 \Delta=\det\big(m(z_i)\big)_{1\le i\le h,\,m\in\mathcal M}\in\mathfrak o .
\]
In the first embedding successive divided differences of orders \(0,\ldots,h-1\) in the rows extract the Vandermonde product of the \(u_i\). The divided differences are bounded by the derivative bounds and repeated Rolle's theorem. In the second embedding the entries have absolute value at most \(T^{\deg m}\). Thus
\[
 |\sigma_1\Delta|\ll_D T^A(T^{-\beta})^{h(h-1)/2},\quad
 |\sigma_2\Delta|\ll_D T^A,\qquad
 |\mathrm N\Delta|\ll_D T^{2A-\beta\binom h2}=o_\varepsilon(1).
\]
Hence \(\Delta=0\) for large \(T\). The evaluation matrix on all points of the piece has rank \(<h\). A nonzero combination of \(\mathcal M\) vanishes there and restricts nontrivially to \(C\) by independence. Its resultant with \(J\) bounds the piece by \(O_D(1)\). Bounded \(T\) gives \(O_\varepsilon(1)\) lattice points by discreteness in both embeddings. Summing yields \(O_{\varepsilon,D_0}(U+(1+\log T)T^\beta)\ll_{\varepsilon,D_0} U+T^{1/2+\varepsilon}\). \(\square\)
