[PROVED] Let \(\mathfrak o=\mathbb Z[\sqrt2]\), \(H\ge2\), \(k\ge2\). Let \(Q=0\) be a nonsingular ellipsoid in \(\mathbb R^3\), \(F\) a polynomial of degree \(\le k\) nonzero on some point of the ellipsoid. Write
\[
 \mathcal Z=\{z\in\mathfrak o^3:Q(z)=F(z)=0,\ 
                 \max(\|z\|_\infty,\|z^\bullet\|_\infty)\le H\}.
\]
There are at most \(k\) affine planes \(P_i\) such that, uniformly in the coefficients,
\[
 \#(\mathcal Z\setminus\textstyle\bigcup_iP_i)
       \ll_{k,\epsilon} H^{1/2+\epsilon}\qquad(\epsilon>0).
 \tag{C}
\]

*Proof.* Homogenize in \(t\). After a real affine change of coordinates the projective quadric is \(X^2+Y^2+Z^2=t^2\). Over \(\mathbb C\) its parametrization and real structure are
\[
 \begin{pmatrix}t+Z&X+iY\\X-iY&t-Z\end{pmatrix}
             = u v^{\mathsf T}\quad\text{projectively},
 \qquad ([u],[v])\longmapsto([\bar v],[\bar u]).
\]
The inverse takes the column and row lines of a nonzero rank-one matrix. The restriction of the degree-\(k\) homogenization of \(F\) is a nonzero biform of bidegree \((k,k)\). Its irreducible factors are bihomogeneous by additivity of maximum and minimum degree in each grading. Two coprime biforms of bounded bidegrees have \(O_k(1)\) common zeros when the degrees are \(O_k(1)\). Indeed, in the four affine charts, split off vertical factors and take the resultant in the second variable. Its determinant has bounded degree in the first variable. Above each zero at least one specialized polynomial is nonzero, since otherwise there is a common vertical factor. Vertical factors are counted by restriction to their fibres. In particular each component distinct from its conjugate contributes \(O_k(1)\) real points.

An invariant component has bidegree \((j,j)\), \(1\le j\le k\). For \(j=1\) its equation is linear in the four matrix entries. Its affine real locus lies in a real plane or is empty. There are at most \(k\) such components. Fix an invariant component \(C\) of bidegree \((j,j)\), \(j\ge2\), with irreducible biform \(f\). All subsequent integral coordinates are the original \(z\). The restrictions to \(C\) of polynomials in \(z\) of degree \(\le l\) have complex dimension
\[
 h_l=(l+1)^2-(l-j+1)_+^2 .
 \tag{1}
\]
Indeed degree-\(l\) homogenizations give every biform of bidegree \((l,l)\) by pairing the \(l\) factors in \(u\) with those in \(v\). A biform vanishing on \(C\) is divisible by \(f\) by the resultant argument. The affine chart is dense, as \(f\) cannot divide the nonzero \((1,1)\) form \(t\). Choose bases of ordinary monomials successively extending a basis at each degree. For the basis at degree \(D\ge k\) let \(h=h_D\) and \(S\) be the sum of its degrees. Then
\[
 h=2jD+O_k(1),\qquad S=\sum_{l=1}^D l(h_l-h_{l-1})=jD^2+O_k(D),
 \qquad {2S\over\binom h2}={1\over j}+O_k(D^{-1}).
 \tag{2}
\]

In the first embedding scale \(z=H y\), \(\|y\|_\infty\le1\). The curve on the quadric has a defining equation \(G\) there of degree \(\le j\) restricting to \(f\) in homogeneous coordinates. To take real coefficients, scale \(f\) to be fixed by the real structure, lift it by the surjectivity above and average the lift with its conjugate. Write \(Q_0,G_0\) for the two scaled affine equations. On the smooth quadric the differential of the restricted equation is nonzero generically on \(C\). Indeed in an affine product chart the irreducible equation of the component cannot divide all its nonzero partial derivatives in characteristic zero. Hence some component \(L_i\) of \(L=\nabla Q_0\times\nabla G_0\) does not vanish identically on \(C\). Set \(s=y_i\). Every fibre has \(O_k(1)\) points by intersection with a plane, since \(j\ge2\). Where \(L_i\ne0\), differentiation along the curve is \(L\cdot\nabla/L_i\). Thus each derivative of a coordinate through order \(h\) is a quotient of polynomials of degree \(O_{k,D}(1)\), with a power of \(L_i\) as denominator.

Cut the \(s\)-axis at \(\pm1\) and at the abscissae on \(C\) of the box walls, of \(L_i=0\), and of the zeros of the derivative numerators through order \(h\) that do not vanish identically on \(C\). The resultant bound gives \(O_{k,D}(1)\) cuts. Between cuts there are \(O_k(1)\) smooth graphs over each interval \((a,b)\). The implicit function theorem gives local graphs, compactness in the closed box and \(L_i\ne0\) continue them to either endpoint, and one fibre bounds their number. The derivatives \(y_l^{(u)}\), \(1\le u<h\), on each graph are monotone. With \(r_s=\min(s-a,b-s)\),
\[
 |y_l^{(u)}(s)|\le 2^u(2u/r_s)^u .
\]
Use the forward or backward \(u\)-fold finite difference with step \(r_s/(2u)\) in the direction where the monotone derivative retains its sign and has magnitude at least its value in absolute value at \(s\). Its iterated integral has magnitude at least \((r_s/(2u))^u|y_l^{(u)}(s)|\), and the difference is bounded by \(2^u\).

Distinct original abscissae \(z_i\) are separated by \((2H)^{-1}\), since their differences have nonzero integral norm. Within scaled distance \(H^{-3}\) of the cuts there are \(O_{k,D}(1)\) points of \(\mathcal Z\cap C\). Divide the rest of each graph into \(O(1+\log H)\) intervals of length at most a constant times their distance to the ends. In their parameters rescaled to length one all coordinate derivatives through order \(h-1\) are bounded by \(O_{k,D}(1)\), and so are the derivatives of the \(h\) basis monomials in \(y\).

For \(h\) points in an interval of relative length \(b_0\) take the determinant \(\Delta\in\mathfrak o\) of those monomials evaluated at \(z\). In the first embedding factor out \(H^S\) from the columns. Successive divided-difference rows factor out the Vandermonde in the parameters. Each divided difference of order \(u\) is bounded by the supremum of the \(u\)-th derivative divided by \(u!\), by repeated Rolle. Repeated parameters on a graph repeat the point. Consequently
\[
 |\Delta|\ll_{k,D}H^S b_0^{\binom h2},\qquad
 |\Delta^\bullet|\ll_{k,D} H^S .
\]
For \(b_0=c_{k,D}H^{-2S/\binom h2}\) with sufficiently small \(c_{k,D}>0\), the integral norm vanishes. On each such subinterval the evaluation matrix thus has a nonzero kernel, also when there are fewer than \(h\) points. The corresponding polynomial is nonzero on \(C\) by basis independence. Its intersection with \(C\) has \(O_{k,D}(1)\) points by the biform resultant. Hence
\[
 \#(\mathcal Z\cap C)\ll_{k,D}(1+\log H)H^{\,2S/\binom h2}.
\]
Take \(D=D(k,\epsilon)\) large in (2) and sum over the components. \(\square\)
