[PROVED] Let \(K=\mathbb Q(\sqrt2)\), \(\mathcal R=\mathbb Z[\sqrt2]\), with embeddings \(1,\bullet\). Let \(Q=0\) be a nonsingular real ellipsoid in \(\mathbb A^3\), let \(Q_2\) be a real polynomial of degree at most two whose restriction to the ellipsoid is not identically zero, and let \(H\ge2\). Put
\[
 S=\{z\in\mathcal R^3: Q(z)=Q_2(z)=0,\ \|z\|_\infty,\|z^\bullet\|_\infty\le H\}.
\]
There are at most two real affine planes \(E_j\) such that, uniformly in both quadrics,
\[
 \#(S\setminus\textstyle\bigcup_j E_j)\ll_\epsilon H^{1/2+\epsilon}\qquad(\epsilon>0).
 \tag{C}
\]
Under an injective affine map into a three-flat, each \(E_j\) maps into an affine two-plane.

*Proof.* Write \(t\) for the homogenizing coordinate. A real affine change of variables gives \(Q:x^2+y^2+z^2=t^2\). Its complex projective points are the rank-one matrices
\[
 \begin{pmatrix}t+z&x+iy\\x-iy&t-z\end{pmatrix}=u v^{\mathsf T},\qquad ([u],[v])\in\mathbb P^1\times\mathbb P^1
\]
up to scale. Complex conjugation in the original coordinates acts by \(([u],[v])\mapsto([\bar v],[\bar u])\). The homogenization of \(Q_2\) to degree two restricts to a nonzero biform \(F\) of bidegree \((2,2)\). Its irreducible factors are bihomogeneous, by additivity of the minimal and maximal degree under multiplication in each grading. A conjugation-invariant factor has bidegree \((1,1)\) or \((2,2)\). Every \((1,1)\) form is a linear form in the four matrix entries, hence an invariant factor of this degree gives a real plane section (or the section at infinity). For a non-invariant factor the real zeros lie on its intersection with its distinct conjugate. Two coprime biforms of bidegrees \((a,b),(c,d)\), all indices at most two, have \(O(1)\) common points. Indeed for \(b,d>0\) their homogeneous resultant in \(v\) is nonzero and has degree at most \(ad+bc\) in \(u\), by its Sylvester determinant. Above each root at least one form is nonzero in \(v\), since otherwise a common linear factor in \(u\) divides both. A factor of degree zero in \(v\) gives the same bound by restriction to its fibres. Thus only an irreducible \((2,2)\) factor remains to be counted. Write \(C\) for its curve.

Use the original integral affine coordinates \(z=(z_1,z_2,z_3)\). The biform \(t\) has invertible \(2\times2\) coefficient matrix, since in the sphere coordinates it is half the matrix trace. Thus \(t=0\) expresses \([v]\) projectively linearly in \([u]\). Substitution into \(F\) gives a nonzero binary quartic, so \(C\cap\{t=0\}\) has at most four points. Choose \(L=z_1+p z_2+p^2 z_3\), \(p\in\{0,\ldots,8\}\), whose projective linear form vanishes at none of these points. Each point excludes at most two choices. Every affine \(L\)-fibre on \(C\) has at most four points: an invertible \((1,1)\) form cuts out a graph as above, and a rank-one form gives two rulings, each with at most two intersections.

For indeterminate \(l\), the form \(L-lt\) is invertible over \(\mathbb C(l)\). Its graph gives four distinct points of \(C\) over \(\overline{\mathbb C(l)}\). Indeed substitution in \(F\) gives a binary quartic. Its roots miss the boundaries of fixed affine \(u,v\) charts and \(t=0\) on the generic fibre, since each such boundary meets \(C\) in finitely many points. The resulting univariate quotient by the quartic is a domain: adjoining \(l=L/t\) to the affine coordinate ring of \(C\) on \(t\ne0\) and inverting nonzero polynomials in \(l\) is a localization of a domain, and eliminating \(v\) by the graph identifies the two rings on the generic fibre. Hence the quartic is irreducible and separable in characteristic zero. Some \(Y=z_1+qz_2+q^2z_3\), \(q\in\{0,\ldots,12\}\), separates all four points: each difference of two distinct points excludes at most two choices. Its minimal polynomial over \(\mathbb C(l)\) has degree four.

The projection \((L,Y)\) lies on an irreducible plane polynomial \(P(L,Y)\) of bounded total degree with \(\deg_Y P=4\). Indeed on the graph of \(L-lt\), substitution in \(F\) and \(Y-yt\) gives binary forms of degrees four and two, of bounded coefficient degrees in \(l,y\) since the graph substitution is linear in \(l\). Their resultant is nonzero for indeterminate \(y\) and vanishes on the projected curve. The primitive minimal polynomial divides it. Conjugation invariance gives \(P\) real up to a scalar. In particular the monomials
\[
 L^iY^j,\qquad i+j\le D,\quad 0\le j<4,
 \qquad h=4D+O(1),\quad A=\sum(i+j)=2D^2+O(D)
 \tag{1}
\]
are linearly independent on the curve for \(D\ge4\).

Both coordinates and their conjugates lie in \([-BH,BH]\) for an absolute \(B\). Scale the first embedding by \(BH\) into \([-1,1]^2\), writing \((x,y)\) for the scaled coordinates. The scaled curve in this square decomposes into \(O_D(1)\) points and graphs \(y=f(x)\), \(a<x<b\), on each of which the derivatives of orders \(1,\ldots,h\) have constant signs or vanish identically. To see this, cut at the square boundary, the zeros of \(P_Y\) on the curve, and the zeros of the non-identically-zero numerators of the first \(h\) implicit derivatives. These numerators have bounded degrees by repeated differentiation. Their intersections with \(P\) have bounded cardinality: the resultant in the second variable of two coprime polynomials of bounded degree is nonzero and of bounded degree, and \(P\) has at most four roots above each abscissa. Between the cut abscissae the distinct real roots give smooth graphs by the implicit function theorem. On each graph,
\[
 |f^{(k)}(x)|\ll_k \min(x-a,b-x)^{-k},\qquad 1\le k<h.
\]
Indeed \(|f^{(k)}|\) is monotone. In a direction of increase take the \(k\)-fold finite difference with step of absolute value \(\min(x-a,b-x)/(2k)\). Its iterated integral of \(f^{(k)}\) has absolute value at least the step to the \(k\)-th power times \(|f^{(k)}(x)|\), and the finite difference has absolute value at most \(2^k\).

Within scaled distance \(H^{-3}\) of an endpoint there are \(O(1)\) possible \(L\)'s: distinct integral \(L\)'s have first separation at least \((2BH)^{-1}\) by their nonzero integral difference norm, and the unscaled interval has length \(BH^{-2}\). Each has at most four preimages. The rest splits into \(O(1+\log H)\) dyadic intervals of lengths at most their distances from the endpoints, up to a constant. On rescaling each interval to unit length the monomials of (1) in the scaled coordinates have uniformly bounded derivatives through order \(h-1\).

In a subinterval of relative length \(\delta\), take any \(h\) projected points. The evaluation determinant of (1) in the first embedding has absolute value \(\ll_D H^A\delta^{h(h-1)/2}\). Indeed for distinct abscissae row divided differences factor out the Vandermonde, and each divided difference of order \(k\) is bounded by the supremum of the \(k\)-th derivative divided by \(k!\), by repeated Rolle's theorem. Repeated abscissae on a graph give zero determinant. The conjugate determinant is \(\ll_D H^A\) by expansion. Their product is an integer. For \(\delta=c_D H^{-2A/\binom h2}\) with sufficiently small \(c_D>0\), every such determinant vanishes. A nonzero combination of (1) thus vanishes on the subinterval's points and is coprime to \(P\) by \(\deg_Y P=4\). The resultant bound gives \(O_D(1)\) intersections, each with at most four lifts. Consequently
\[
 \#S\ll_D (1+\log H) H^{2A/\binom h2},\qquad
 \frac{2A}{\binom h2}=\frac12+O(D^{-1}).
\]
Taking \(D\) sufficiently large in terms of \(\epsilon\) proves (C). \(\square\)
