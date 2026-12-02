[PROVED] Let \(K=\mathbb Q(\sqrt2)\), \(\mathfrak o=\mathbb Z[\sqrt2]\), \(z'=\sigma_2(z)\), \(D\in\mathbb Z_{\ge1}\). Let \(Q,G\in\mathbb R[z_1,z_2,z_3]\), with \(Q\) a quadratic defining a nonsingular real ellipsoid, \(\deg G\le D\), \(Q\nmid G\). Put
\[
 Z_H=\{z\in\mathfrak o^3:Q(z)=G(z)=0,\ \max(|z|_\infty,|z'|_\infty)\le H\},\qquad H\ge2.
\]
There are at most \(D\) real affine planes \(P_i\) such that, for all \(\epsilon>0\),
\[
 \#(Z_H\setminus\textstyle\bigcup_i P_i)\ll_{D,\epsilon} H^{1/2+\epsilon}.
 \tag{1}
\]
On each conjugation-invariant irreducible component \(C\) of bidegree \((j,j)\), \(j\ge2\), in the two rulings of the complex projective ellipsoid,
\[
 \#(Z_H\cap C)\ll_{D,\epsilon} H^{1/j+\epsilon}.
 \tag{2}
\]

*Proof.* By a real affine change of variables the projective closure of \(Q=0\) has equation \(X^2+Y^2+Z^2=T^2\). Under
\[
 \begin{pmatrix}T+Z&X+iY\\X-iY&T-Z\end{pmatrix}=p q^{\mathsf T},
 \qquad ([p],[q])\in\mathbb P^1\times\mathbb P^1,
\]
complex conjugation is \(([p],[q])\mapsto([\bar q],[\bar p])\). Degree-\(d\) forms in the four homogeneous coordinates restrict onto the space of all biforms of bidegree \((d,d)\), by pairing the \(d\) left and \(d\) right factors of a monomial. The kernel consists of multiples of the matrix determinant. Indeed reduction by the product of the two diagonal entries eliminates all monomials divisible by that product, and the remaining monomials have distinct images. Thus \(G\), homogenized to degree \(D\), gives a nonzero biform. Its irreducible factors are bihomogeneous since the least and greatest degrees in each grading are additive under multiplication.

Two coprime biforms of bounded bidegrees have \(O(1)\) common projective zeros, with constant depending only on the degrees. In each affine product chart, vertical factors give bounded intersections by substitution. For the remaining factors of positive degrees in the second variable the resultant in that variable is nonzero and of bounded degree by its Sylvester determinant. Each root has boundedly many common points above it, since an identically common fibre would give a common factor. In particular a biform vanishing on an irreducible component is divisible by its defining factor.

A non-invariant factor has \(O_D(1)\) real zeros by intersection with its distinct conjugate. An invariant irreducible factor has bidegree \((j,j)\), \(1\le j\le D\). For \(j=1\) its equation is linear in the entries of \(pq^{\mathsf T}\). Its real affine zeros lie in a real plane, or are empty. There are at most \(D\) such factors. Fix an invariant \(C\) with \(j\ge2\) and factor \(J\). Lift \(J\) to a homogeneous form of degree \(j\) in the original coordinates. The induced conjugation preserves the line \(\mathbb C J\), so after multiplying by a scalar and taking the real part of the lift there is a real lift. Denote its dehomogenization by \(P\).

In the original integral affine coordinates let \(h_d\) be the dimension over \(\mathbb C\) of restrictions to \(C\) of polynomials of degree \(\le d\). The component is contained in no hyperplane by the biform intersection bound. Hence restriction on its affine part has the same kernel as homogeneous restriction in degree \(d\), after homogenization. Biform multiples of \(J\) give
\[
 h_d=(d+1)^2-(d-j+1)_+^2,\qquad x_+=\max(0,x).
\]
Choose a basis of ordinary affine monomials through degree \(d\), extending a basis at each degree. With \(h=h_d\) and total degree sum \(A\),
\[
 h=2jd+O_D(1),\qquad A=\sum_{k=1}^{d} k(h_k-h_{k-1})=j d^2+O_D(d).
 \tag{3}
\]

Scale the first embedding to \(z/H=v\in[-1,1]^3\), and write \(f(v)=Q(Hv),\ g(v)=P(Hv)\). On the scaled curve let \(L=\nabla f\times\nabla g\). Some \(L_i\) is nonzero generically on the curve. Indeed on a smooth affine chart of the quadric, the reduced irreducible local equation from \(J\) has nonzero differential generically, since in characteristic zero a nonconstant irreducible polynomial cannot divide all its first derivatives. Use \(s=v_i\). Each \(s\)-fibre has \(O_D(1)\) points by the biform intersection bound. Where \(L_i\ne0\), differentiation along a real graph over \(s\) is \(\mathcal D=(L\cdot\nabla)/L_i\). Cut \([-1,1]\) at its ends and at the \(s\)-coordinates of the curve's intersections with
\[
 L_i=0,\qquad v_\ell=\pm1,\qquad
 \operatorname{num}(\mathcal D^k v_\ell)=0\quad(1\le k\le h,\ 1\le\ell\le3),
\]
omitting identically vanishing numerators. There are \(O_{D,d}(1)\) cuts, since these polynomials have bounded degrees and their homogenizations restrict to biforms. Each complementary interval \((a,b)\) has \(O_D(1)\) graph branches in the box. The implicit function theorem gives local graphs, compactness continues them to the ends of the interval since \(L_i\ne0\) and no wall is crossed, and one fibre bounds their number.

For a graph coordinate \(v_\ell(s)\), put \(r=\min(s-a,b-s)\). Each derivative of order \(1\le k<h\) has constant sign and monotone magnitude or vanishes. A forward or backward \(k\)-th finite difference of step \(r/(2k)\), taken toward increasing derivative magnitude, is an iterated integral of that derivative. Therefore
\[
 |v_\ell^{(k)}(s)|\le 2^k(2k/r)^k.
\]
Within scaled distance \(H^{-3}\) of an endpoint there are \(O(1)\) possible \(z_i\), since distinct values have first separation at least \(1/(2H)\) by the nonzero integral norm of their difference. Their fibres contribute \(O_D(1)\). The rest is covered by \(O(1+\log H)\) dyadic intervals of length at most a constant times their distance to the nearer endpoint. After linear rescaling of each to unit length all graph coordinates have derivatives of orders \(0,\ldots,h-1\) bounded by \(O_{D,d}(1)\).

In a subinterval of relative length \(\delta\), let \(\Delta\in\mathfrak o\) be the determinant of the \(h\) basis monomials on any \(h\) points of one graph. Dividing out column powers of \(H\), then taking successive row divided differences, gives
\[
 |\Delta|\ll_{D,d}H^A\delta^{\binom h2},\qquad |\Delta'|\ll_{D,d} H^A.
\]
Indeed the extracted Vandermonde is at most \(\delta^{\binom h2}\), and the divided differences are bounded by the respective derivative suprema divided by their factorials by Rolle's theorem. Repeated abscissae on a graph give equal rows. Take \(\delta=c_{D,d}H^{-2A/\binom h2}\) with \(c_{D,d}>0\) sufficiently small. Then \(|\Delta\Delta'|<1\), so \(\Delta=0\). Some nonzero linear combination of the chosen monomials vanishes at all points of this subinterval. It restricts nontrivially to \(C\) by basis independence, hence cuts out \(O_{D,d}(1)\) points by the biform intersection bound. By (3),
\[
 \#(Z_H\cap C)\ll_{D,d}(1+\log H)H^{2A/\binom h2},\qquad
 \frac{2A}{\binom h2}=\frac1j+O_D(1/d).
\]
Taking \(d=d(D,\epsilon)\) sufficiently large gives (2), and summing the components gives (1). \(\square\)

[PROVED] Let \(F(z,c)\in K[z_1,z_2,z_3,c]\) be quadratic with positive definite quadratic part in the first embedding. Let \(G(z,c)\in K[z,c]\) have degree \(\le D\), \(F\nmid G\). Then
\[
 \#\{c_0\in K:F(z,c_0)\mid G(z,c_0)\}\le D.
 \tag{4}
\]

*Proof.* Divide \(G\) by \(F\) in \(z_1\), whose quadratic coefficient in \(F\) is a nonzero constant. The nonzero remainder has \(z_1\)-degree \(<2\) and total degree \(\le D\), since each reduction replaces \(z_1^2\) by a polynomial of total degree \(\le2\). At every exceptional \(c_0\) all its coefficients in the \(z\)-monomials vanish. A nonzero such coefficient has degree \(\le D\) in \(c\). \(\square\)

[PROVED] In \(S=\mathbb C[t,z_1,z_2,z_3,z_4]\) let \(Q,H,G\) be homogeneous of degrees \(2,j,k\ge1\), respectively, with \(Q\) irreducible, \(H\notin(Q)\), \((Q,H)\) prime and \(G\notin(Q,H)\). Suppose \(Q(1,z)=0\) is a real ellipsoid. For \(T\ge2\) let
\[
 Z\subset\{z\in\mathfrak o^4: Q(1,z)=H(1,z)=G(1,z)=0,\quad |z|_\infty,|z'|_\infty\le T\},\qquad U=1+\max_{\dim P=2}\#(Z\cap P)
\]
with \(P\) real affine. Then
\[
 \# Z\ll_{j,k,\epsilon} U+T^{1/2+\epsilon}\qquad (\epsilon>0).
 \tag{5}
\]

*Proof.* Let \(M=S/(Q,H,G)\). Successive multiplication by \(Q,H,G\) on the preceding quotients is injective. Taking the differences of graded dimensions under each quotient gives
\[
 \sum_{d\ge0}(\dim M_d) s^d=\frac{(1-s^2)(1-s^j)(1-s^k)}{(1-s)^5},\qquad
 \dim M_d=2jk\,d+O_{j,k}(1).
 \tag{6}
\]
Take the irreducible components of the projective zero set, discarding those in \(t=0\). The decomposition is finite by the ascending chain condition for polynomial ideals. Indeed for a polynomial ring in one more variable over a Noetherian ring the leading coefficient ideals for polynomials in an ideal of degrees at most \(n\) stabilize, and lifts of generators up to stabilization generate the ideal by leading term subtraction. Induction gives the chain condition, hence termination of successive splittings of reducible closed sets.

For an infinite component \(C\), write \(A_C=S/I(C)\), a graded domain, \(h_C(d)=\dim(A_C)_d\). Two linear coordinates with nonconstant ratio on \(C\) give \(h_C(d)\ge d+1\). For any finite collection of distinct infinite components choose for each a homogeneous separator vanishing on all others but not on it, by multiplying equations that distinguish pairs. Multiplication by these separators embeds the direct sum of the corresponding restriction spaces, shifted in degree, into the restrictions on the union: lift the summands to forms, multiply by the separators and restrict their sum. By (6) there are at most \(2jk\) infinite components. For any hyperplane \(l=0\) not containing \(C\), multiplication by \(l\) is injective. If \(r\) distinct points lie on \(C\cap\{l=0\}\), their evaluation on forms of each sufficiently large degree has rank \(r\) by products of separating linear forms. Thus
\[
 h_C(d)-h_C(d-1)\ge r\quad(d\gg_r 1),\qquad
 r\le \liminf_{d\to\infty}h_C(d)/d\le 2jk.
 \tag{7}
\]

Each such \(C\) admits a bounded integral linear form \(L=z_1+pz_2+p^2z_3+p^3z_4\) nonzero at all its points at infinity. Indeed (7) with \(l=t\) gives at most \(2jk\) such points, each excluding at most three integers \(p\), so \(0\le p\le6jk\) suffices. The forms \(t,L\) have no common projective zero on \(C\). Thus \(A_C/(t,L)\) is finite dimensional: if a coordinate were not nilpotent there, adjoining its inverse would give a nonzero finitely generated \(\mathbb C\)-algebra, hence a complex point, a contradiction. For the latter implication take a maximal ideal. A field finitely generated as an algebra over \(\mathbb C\) is algebraic: choose a maximal algebraically independent subset of its generators and invert one polynomial in this subset to make the remaining generators integral. A field integral over a domain forces the domain to be a field by the monic relation of the inverse of each nonzero element. A polynomial ring in at least one variable localized by one polynomial is not a field. Algebraic closedness now gives the complex point. Consequently \(A_C\) is a finite graded module over \(B=\mathbb C[t,L]\), by lifting homogeneous generators of the finite quotient and inducting in degree. The forms \(t,L\) are algebraically independent, since dependence of two degree-one forms in a domain over \(\mathbb C\) would make them proportional, and a finite graded module over \(\mathbb C[t]\) has bounded graded dimensions.

Put \(e=[\operatorname{Frac} A_C:\operatorname{Frac} B]\). Choose a basis \(u_1,\ldots,u_e\) over \(\operatorname{Frac} B\) from homogeneous module generators. Some nonzero homogeneous \(b\in B\) gives
\[
 \sum_i B u_i\subset A_C\subset b^{-1}\sum_i B u_i.
\]
Indeed for each homogeneous generator clear denominators in its basis expansion and take equal-degree parts of the relation using one nonzero homogeneous part of the denominator, then multiply these denominators. Hence \(h_C(d)=ed+O_C(1)\), and \(1\le e\le2jk\). By (7) each proper hyperplane meets \(C\) in at most \(e\) distinct points. Each proper homogeneous equation \(g\) of degree \(m\) also has finitely many points on \(C\), at most \(em\), since multiplication by \(g\) gives \(h_C(d)-h_C(d-m)\ge r\) for any \(r\) selected intersections and large \(d\), and summing over \(d\) gives \(r\le em\).

If \(C\ne\bar C\), choose a homogeneous equation of \(\bar C\) not identically zero on \(C\). This is possible since both are irreducible infinite and a proper polynomial section of either is finite. Their intersection is finite. The real points outside the invariant infinite components therefore form a finite set of isolated real points of the full cut (finite unions of real loci of the invariant components are closed). Their number is \(O_{j,k}(1)\). Indeed put \(W(z)=\sum_{f=Q,H,G}|f(1,z)|^2\) in real coordinates. Around any selected isolated zeros take disjoint closed balls with \(W>0\) on their boundaries. For \(2b_0>\deg W+2\) and sufficiently small \(\delta>0\), \(W+\delta\sum_i z_i^{2b_0}\) has an interior minimum in each ball. Its four derivative equations have highest terms \(2b_0\delta z_i^{2b_0-1}\). Reduction by these terms decreases total degree, so the quotient of the polynomial ring by the derivatives has dimension at most \((2b_0-1)^4\). Evaluations at any distinct critical points are independent by polynomial interpolation. This bounds the number of balls uniformly.

For invariant \(C\), its affine complex span is conjugation-invariant. If the span has dimension \(\le2\), its real points lie in a real affine plane. Otherwise \(e\ge3\) by (7), taking a hyperplane through three affine independent points but not containing \(C\). Put \(l=L/t\), \(x_i=z_i/t\) on the affine chart. The function field \(E=\mathbb C(x_1,\ldots,x_4)\) of \(C\) has degree \(e\) over \(\mathbb C(l)\), since adjoining the independent indeterminate \(t\) gives the fraction fields above. In characteristic zero it has \(e\) distinct embeddings over \(\mathbb C(l)\) into an algebraic closure: extend embeddings through generators by the distinct roots of each successive irreducible polynomial. For each pair of embeddings their four-tuples of \(x_i\)-values differ. Thus some
\[
 y=x_1+q x_2+q^2 x_3+q^3 x_4,\qquad 0\le q\le3\tbinom e2,\quad q\in\mathbb Z,
\]
has \(e\) distinct images and generates \(E\). Its primitive irreducible plane equation \(P(l,y)=0\) has \(\deg_yP=e\). Every polynomial relation is divisible by \(P\), by division over \(\mathbb C(l)\) and clearing contents. If \(d_0=\deg P\), restrictions of degree-\(d\) affine polynomials in \(l,y\) therefore have dimension \(\binom{d+2}2-\binom{d-d_0+2}2=d_0d+O_P(1)\) for large \(d\). They embed, after homogenization, into \((A_C)_d\). Hence \(d_0\le e\), so \(d_0=e\). The plane equation is real up to a scalar. Outside a finite set of \(l\)-values its \(e\) roots give precisely the \(e\) points of \(C\) above \(l\): express each \(x_i\) rationally in \((l,y)\), exclude poles, leading coefficient zeros and discriminant zeros, and substitute these identities in defining equations of \(C\). For \(l\) real and sufficiently large, none of these points is real because the affine ellipsoid is compact. Complex conjugation therefore pairs them, so \(e\) is even and \(e\ge4\).

Both \(l\) and \(y\) at the selected integral affine points belong to \(\mathfrak o\) with both embeddings bounded by \(O_{j,k}(T)\). Every \(l\)-fibre contains at most \(e\) points of \(C\). The plane monomials \(l^iy^a\), \(0\le a<e\), \(i+a\le d\), are independent modulo \(P\); their number is \(h=ed+O_{j,k}(1)\) and their total degree sum is \(A=(e/2)d^2+O_{j,k}(d)\). Scale both plane coordinates in the first embedding by the same \(O_{j,k}(T)\) bound into the unit square. Cut the scaled real plane curve at the box walls, at zeros of \(P_y\) and of the nonidentically zero numerators of the graph derivatives through order \(h\), using \(\partial_l-(P_l/P_y)\partial_y\) on the scaled equation. Each set of cuts has bounded cardinality by the univariate resultant with \(P\), whose degree is bounded in terms of \(d,j,k\); irreducibility excludes common factors. Between cuts there are at most \(e\) graph branches by continuation in the compact square. The finite difference, endpoint spacing, dyadic rescaling and divided-difference inequalities of (1) now give \(O_{d,j,k}((1+\log T)T^{2A/\binom h2})\) subintervals on which the integral monomial determinants vanish. Each subinterval gives a relation coprime to \(P\) by \(\deg_yP=e\), hence \(O_{d,j,k}(1)\) projected points by the resultant. Each has at most \(e\) lifts. Since \(2A/\binom h2=2/e+O_{j,k}(1/d)\), this gives \(O_{j,k,\epsilon}(T^{2/e+\epsilon})\) per nonplanar invariant component. Summing yields (5). \(\square\)

[PROVED] Let \(C\) be a conjugation-invariant irreducible nonplanar projective curve, in the projective closure of a compact affine ellipsoid in \(\mathbb A^l\), \(l\in\{3,4\}\). Let its graded dimensions satisfy \(h_C(d)=e d+O_C(1)\), \(e\le D\), as in (3) or (7) and its proof. Suppose \(Z\subset C\cap\mathfrak o^l\) in the affine chart, with
\[
 |z_i|,|z_i'|\le H_i,\qquad 1\le H_1\le\cdots\le H_l\le N^{C_0},\qquad t_i=\log_N H_i^2.
\]
For a nonconstant integral linear form \(L\) on \(C\) of coefficient size \(O_D(1)\), set \(m=[\mathbb C(C):\mathbb C(L)]\). If \(|L(z)|,|L(z)'|\le H_L\) on \(Z\), \(1\le H_L\ll_D N^{C_0}\), then
\[
 2\le m\le e,\qquad 2\mid m,\qquad \#Z\le H_L^{2/m}N^{o(1)}.                \tag{8}
\]
If the affine span of \(C\) has dimension \(l\), then
\[
 \#Z\le N^{\min(t_1/2,\ t_{l-1}/4)+o(1)}.                                  \tag{9}
\]
The upper logarithmic errors are uniform for fixed \(D,C_0\) and bounded coefficients of \(L\).

*Proof.* The hyperplane intersection argument of (7) gives at most \(e\) points in each \(L\)-fibre and at infinity. The function field is finitely generated of transcendence degree one by the finite projection argument after (7). Thus it is finite separable over \(\mathbb C(L)\). As in (5), choose an integral \(Y=\sum_{i=1}^l q^{i-1}z_i\) separating its \(m\) embeddings by avoiding at most \((l-1)\binom m2\) integers \(q\). The primitive plane equation \(P(L,Y)=0\) has \(\deg_Y P=m\) and \(\deg P\le e\) by the graded dimension comparison in (5). In particular \(q\) is bounded in terms of \(D\). For generic real values of \(L\) sufficiently large the \(m\) distinct geometric points are conjugate in pairs by compactness, using the rational expressions of the \(z_i\) in \(L,Y\) away from the finitely many exceptional fibres as in (5). This gives \(2\mid m\).

Write \(H_Y=c_D H_l\) with \(c_D\) large enough to bound both embeddings of \(Y\). For \(L^iY^b\) with \(0\le b<m\), \(i+b\le d\), put
\[
 h=md+O_D(1),\qquad A_L=\sum i=\tfrac12md^2+O_D(d),\qquad A_Y=\sum b=O_D(h),\qquad B=\tbinom h2.
\]
Scale the first plane coordinates by \(H_L,H_Y\), respectively. The graph cuts and derivative bounds in (5) depend only on the degrees after this scaling. A scaled endpoint interval of length \((2H_L)^{-3}\) has \(O(1)\) integral abscissae by separation \(\ge1/(2H_L)\) before scaling. On each of the \(O_D(1+\log(2H_L))\) dyadic intervals per branch, the two-place evaluation determinant on a subinterval of relative length \(\delta\) has norm
\[
 \ll_{D,d} H_L^{2A_L}H_Y^{2A_Y}\delta^B.
\]
Choose \(\delta=c_{D,d} H_L^{-2A_L/B}H_Y^{-2A_Y/B}\) as in (1). Vanishing gives an auxiliary polynomial coprime to \(P\) by independence of the monomials of \(Y\)-degree \(<m\). The resultant and the fibre bound yield
\[
 \#Z\ll_{D,d} (1+\log(2H_L))H_L^{2/m+O_D(1/d)}H_Y^{O_D(1/d)}.
\]
Letting \(d\to\infty\) after the upper logarithmic limit gives (8).

For full affine span \(L=z_1\) is nonconstant, so (8) gives \(N^{t_1/2+o(1)}\). At a point at infinity of \(C\), the first \(l-1\) coordinates cannot all vanish, since the \(z_l^2\)-coefficient of the ellipsoid is nonzero. Some \(L=\sum_{i=1}^{l-1}p^{i-1} z_i\), \(0\le p\le (l-2)e\) integral, consequently avoids all the points at infinity by (7). Then the degree of \(\mathbb C(C)/\mathbb C(L)\) equals \(e\) by the finite module and homogeneous-basis argument after (7). Nonplanarity gives \(e\ge3\) by a hyperplane through three affine independent points not containing \(C\), so evenness gives \(e\ge4\). Applying (8) with \(H_L\ll_D H_{l-1}\) proves (9). \(\square\)
