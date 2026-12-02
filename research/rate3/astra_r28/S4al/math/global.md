[PROVED] Put \(K=\mathbf Q(\sqrt2),\ A=\mathbf Z[\sqrt2]\). For prime ideals \(\mathfrak p\subset A\), \(q=|A/\mathfrak p|\),
\[
 \sum_{q\le X}\frac{\log q}q=\log X+O(1)\qquad(X\ge2).
 \tag{1}
\]

*Proof.* Rounding the coefficients of an element of \(K\) gives an error of absolute norm at most \(1/2\), hence \(A\) is norm-Euclidean. Its units are \(\pm(1+\sqrt2)^k\): for a positive unit \(1<u<1+\sqrt2\), \(u'=\pm1/u\), and \((u-u')/(2\sqrt2)\) cannot be a nonzero integer. Every nonzero ideal has a unique generator with \(z>0,\ 1\le z/|z'|<(1+\sqrt2)^2\). The region with \(|zz'|\le X\) in this sector is \(\sqrt X\) times a bounded piecewise smooth region of positive area. Tiling by fundamental parallelograms of the fixed Minkowski lattice gives
\(I(X)=\#\{\mathfrak a:0<N\mathfrak a\le X\}=cX+O(1+\sqrt X)\), \(c>0\).

Write \(\psi_K(X)=\sum_{q^k\le X}\log q\le2\psi_{\mathbf Q}(X)\), by factoring rational primes in the quadratic ring. For rational primes, \(\sum_{n<p\le2n}\log p\le\log\binom{2n}{n}\le2n\log2\). Dyadic summation, then summation over powers, gives \(\psi_{\mathbf Q}(X)\ll X\). Consequently \(\sum_{q^k\le X}(q^k)^{-1/2}\log q\ll\sqrt X\). Unique ideal factorization gives
\[
 cX\log X+O(X)=\sum_{N\mathfrak a\le X}\log N\mathfrak a
 =\sum_{q^k\le X}\log q\ I(X/q^k)
 =cX\sum_{q^k\le X}\frac{\log q}{q^k}+O(X).
\]
The \(k\ge2\) terms are bounded by \(O(\sum_{n\ge2}\log n/n^2)\). \(\square\)

[PROVED] Let \(R\ge 3\), \(2\le H_4\le H_3\le H_2\le H_1\le R^C\), \(Z=(H_2H_4)^{1/2}\). In \(\mathbf P^4_K\) write \(t\) for the homogenizing coordinate. Suppose \(S=V(Q,G)\) is a geometrically integral quartic complete intersection of quadrics, \(Q\) is nonsingular and its affine quadratic part is positive definite at both places. Suppose the coefficients of \(Q,G\) are in \(A\), bounded by \(R^C\) at both places. Let \(P\subset S(K)\cap\mathbf A^4(A)\) satisfy
\[
 |z_i|,|z_i'|\le H_i,\qquad
 \sup_{\dim\Pi=2}\#(P\cap\Pi)\le U=R^{o(1)}.
\]
Then for every \(\epsilon>0\), uniformly in these data,
\[
 \#P\ll_{C,\epsilon} R^\epsilon Z^2. \tag{2}
\]

*Proof.* If \(S_\infty=S\cap V(t)\) has a curve in \(z_4=0\), it contains the entire nonsingular conic \(Q=t=z_4=0\) (positive definiteness in three variables). Every hyperplane \(z_4=c t\) then cuts a degree-four divisor containing this conic, leaving affine components of total degree at most two. Each is planar, so each value costs \(O(U)\). The \(O(H_4^2)\) values give (2).

Otherwise \(S_\infty\cap V(z_4)\) is finite of cardinality at most four. Put \(u=z_4\). Some \(v=z_2+bz_3+b^2z_4\), \(0\le b\le8\) integral, misses all those points (their simultaneous base point is real and cannot lie on \(Q_\infty\)). Thus \([t:u:v]\) has no base point on \(S\); a projective fibre is a plane section without points at infinity, hence finite. The generic fibre consists of four distinct points: the two restricting quadrics on its plane have no common component and their quotient has length four (the graded dimensions are those of two degree-two equations in three variables, by successive multiplication); the generic fibre is a domain by localization, separable in characteristic zero. A bounded integral linear form \(y\) separates these four points by avoiding the six difference hyperplanes, e.g. coefficients \((1,a,a^2,a^3)\), \(0\le a\le18\). For \(D\ge4\) the monomials
\[
 u^iv^jy^l,\qquad i+j+l\le D,\quad 0\le l<4
 \tag{3}
\]
are independent on \(S\) since \([K(S):K(u,v)]=4=\deg_{K(u,v)} y\). Their count is \(h=2D^2+O(D)\), their sums of \(i,j\) each \(2D^3/3+O(D^2)\), and their sum of \(l\) is \(O(D^2)\). Let \(E(n)\) be the sum of the first \(n\) degrees of the monomials in two variables in increasing order, including 0. Summing the \(s+1\) monomials in degree \(s\) gives \(E(n)=c_2 n^{3/2}+O(n)\), \(c_2=2\sqrt2/3\). For any \(h\) points the determinant \(\Delta\in A\) of (3) therefore satisfies, if nonzero,
\[
 \frac{\log |N\Delta|}{E(h)}\le \log Z+O_C(1+(\log R)/D),\qquad E(h)=8D^3/3+O(D^2).
 \tag{4}
\]
Here the \((h!)^2\) determinant factor contributes \(O((\log D)/D)\).

The singular locus of \(S\) costs \(O_{C,\epsilon}(R^\epsilon H_2^{1/2}+U)\) by the bounded-degree curve bound of \(\texttt{algebra.md}\): intersect with a Jacobian minor nonzero at the generic point. Such a minor exists since the finite generic projection above is separable and the two equations define the reduced generic fibre. For each smooth point choose a nonzero affine Jacobian minor \(b_z\in A\) of \((Q,G)\), \(1\le|N b_z|\le R^{O_C(1)}\).

Write \(Q,G\) as symmetric matrices after multiplying them by 2. A pencil member over \(\bar K\) of rank \(\le2\) would factor as two linear forms, forcing the integral surface into a hyperplane. The order-three minors of the matrix pencil, homogeneous cubics in its two parameters, have no common projective zero. Two bounded integer linear combinations have no common zero: choose a nonzero first cubic and avoid its at most three roots with the second combination. The homogeneous resultant is nonzero. Its product with \(2\det Q\), denoted \(b\), has nonzero absolute norm \(\le R^{O_C(1)}\). For \(\mathfrak p\nmid b\) the reduced pencil contains at most five singular quadrics and none of rank \(\le2\). Over \(\mathbf F_q\) a projective quadric in five coordinates of odd rank has \(1+q+q^2+q^3\) points, and rank four differs from this by at most \(q^2\). Indeed, diagonalize and use additive-character orthogonality on the single equation. For a nontrivial character, the one-variable quadratic sum has absolute value \(\sqrt q\) (square its absolute value and substitute difference and sum), and scaling its argument by \(s\ne0\) multiplies it by the quadratic character of \(s\); odd ranks cancel on summing over \(s\ne0\). For rank four the projective error is at most \(q^2\) after discarding the zero vector and dividing by \(q-1\). Summing the pencil counts counts each projective point once and each common zero \(q\) extra times. Thus
\[
 \#S(\mathbf F_q)\le q^2+O(q). \tag{5}
\]

For \(0\ne c\in A\), \(|Nc|\le R^{O_C(1)}\), (1) gives
\[
 \sum_{\mathfrak p\mid c}\frac{\log q}q\le 2\log\log R+O_C(1)
\]
by cutting at \((\log R)^2\) and using \(\sum_{\mathfrak p\mid c}\log q\le\log|Nc|\). Thus each smooth point can be assigned one prime \(\mathfrak l\nmid b b_z\), \(N\mathfrak l\le(\log R)^4\), by (1) for large \(R\). There are \(R^{o(1)}\) choices. Fix the class of assigned points for one \(\mathfrak l\).

For a prime ideal \(\mathfrak p\), consider points congruent modulo \(\mathfrak p^k\), \(k\ge1\), with Jacobian of rank two modulo \(\mathfrak p\). Relative to an actual lift, two coordinates freely parameterize the other two by formal power series with coefficients integral at \(\mathfrak p\). Indeed after fixing the two free differences, solve each homogeneous degree recursively using the invertible two-column minor. The series converge for arguments in \(\mathfrak p\) in the completion. Uniqueness follows by subtracting the equations and using the same invertible minor successively modulo powers of \(\mathfrak p\). In a class modulo \(\mathfrak p^k\) the free differences are in \(\mathfrak p^k\). Any \(n\)-rowed integral polynomial evaluation minor on these points has valuation at least \(k E(n)\): expand the column series, truncate modulo any fixed power, and omit terms with repeated parameter monomials. For several classes use Laplace expansion in blocks of rows; rows singular modulo \(\mathfrak p\) may be left as singletons. In particular each smooth residue class modulo \(\mathfrak l\) has at most \((N\mathfrak l)^{2(k-1)}\) occupied lifts modulo \(\mathfrak l^k\), again by the two free coordinates.

For the determinant of \(h\) smooth points, at \(\mathfrak p\nmid b\), \(\mathfrak p\ne\mathfrak l\), let \(h_{\mathfrak p}\) count rows with \(\mathfrak p\nmid b_z\). From (5), convexity, and the preceding minor bound,
\[
 v_{\mathfrak p}(\Delta)\ \ge\
 \frac{c_2 h_{\mathfrak p}^{3/2}}{q(1+O(1/q))}-O(h).
\]
Use \((h_{\mathfrak p}/h)^{3/2}\ge1-\tfrac32(1-h_{\mathfrak p}/h)\). Sum over \(q\le D\), with weights \(\log q\), dividing by \(E(h)\). The \(O(h)\) errors sum to \(O(hD/E(h))=O(1)\) by \(\psi_K(D)\ll D\). Also \(\sum_q(\log q)/q^2=O(1)\), and the bad-prime deficits average to \(O_C(1+\log\log R)\) by the bound for \(b b_z\). The replacement of \(c_2 h^{3/2}\) by \(E(h)\) costs \(O((\log D)/D)\). In a single class modulo \(\mathfrak l^k\), including the unrestricted root \(k=0\), a nonzero determinant consequently satisfies
\[
 \frac{\log|N\Delta|}{E(h)}\ge\log M+\log D-O_C(1+\log\log R),\qquad M=(N\mathfrak l)^k.
 \tag{6}
\]

Fix \(0<\gamma<1\). At each level \(M\), choose \(D=\max(D_\gamma,\lceil ZR^\gamma/M\rceil)\), with \(D_\gamma\) making the \((\log R)/D\) error in (4) smaller than \(\gamma\log R/4\). Equations (4),(6) are incompatible for large \(R\). Hence in each occupied node there is a nonzero combination of (3) vanishing on its points, independent on \(S\). Its intersection with \(S\) consists of curves of total degree at most \(4D\) (successive multiplication by the restricting homogeneous polynomial subtracts the degree-shifted Hilbert function of \(S\)). Choose levels \(M_0=1<M_1<\cdots<M_J\) by taking powers of \(N\mathfrak l\) with step \(\max(1,\lfloor\gamma\log R/\log N\mathfrak l\rfloor)\) in \(k\), stopping at the first single power \(M_J\ge ZR^\gamma\) if a step passes it. Then \(J=O_{C,\gamma}(1)\), \(M_j/M_{j-1}\le R^\gamma\) for large \(R\), \(M_J\le ZR^{\gamma+o(1)}\), \(D_J=O_\gamma(1)\). At level \(j\), (5) and the smooth lift bound give \(O(M_j^2)\) nodes.

In a child and its parent, points on any two *distinct* irreducible curves, one from either divisor, number \(O(D_{j-1}D_j)\) in total: two distinct curves of degrees \(d,e\) have \(O(de)\) intersections (generic plane projection retaining distinct images, then a resultant in a direction separating the intersection points). This also bounds intersections of curves common to both lists when different components are chosen. Summing over levels costs
\[
 \sum_{j=1}^J O(M_j^2D_j D_{j-1})\ll_{C,\gamma} Z^2 R^{3\gamma+o(1)} .
\]
Every remaining point belongs to one identical component from root through leaf. Such a component occurs in the root divisor (at most \(4D_0\) possibilities) and has terminal degree \(O_\gamma(1)\). By the bounded-degree curve estimate of \(\texttt{algebra.md}\), each contributes \(O_{C,\gamma}(U+R^\gamma H_2^{1/2})\). Since \(H_2^{1/2}\le Z\), all root components cost \(O_{C,\gamma}(Z^2R^{2\gamma+o(1)})\). Sum over \(\mathfrak l\) and take \(4\gamma<\epsilon\). \(\square\)

[PROVED] Replace the quartic in (2) by a geometrically integral surface \(S=V(Q,G)\) of fixed degree \(m=2\deg G\ge4\), with the same coefficient and box hypotheses. Suppose for every \(\kappa>0\) there is \(b\in A\), \(0<|Nb|\le R^{O_{C,m,\kappa}(1)}\), such that
\[
 \#S_{\rm aff}(\mathbf F_q)\le (1+\kappa)q^2\qquad
 (\mathfrak p\nmid b,\quad q>q_0(m,\kappa)). \tag{7}
\]
Then with \(W=(H_2H_3)^{1/\sqrt m}\),
\[
 \#P\ll_{C,m,\epsilon}R^\epsilon(W^2+W H_2^{1/2}). \tag{8}
\]

*Proof.* The simultaneous base line of \(z_3,z_4\) at infinity is a real projective line, hence not contained in the positive definite \(Q_\infty\). Some \(u=z_3+a z_4\), \(a=O_m(1)\) integral, therefore misses the generic point of each component of \(S_\infty\). The finite \(S_\infty\cap V(u)\) has at most \(m\) points. Some \(v=z_2+b'z_3+(b')^2z_4\), \(b'=O_m(1)\) integral, avoids all of them since the base point is real. As in (3), the generic fibre is the reduced intersection of two plane curves of degrees \(2,m/2\); indeed the localized affine ring is a domain, finite over \(K(u,v)\), and separable. Its degree is \(m\) by the same graded calculation. Bounded integer coefficients suffice for a primitive \(y\), by separation on the generic geometric fibre. Take \(0\le l<m\) in (3). Then
\[
 h=mD^2/2+O_m(D),\quad \sum i=\sum j=mD^3/6+O_m(D^2),
 \quad E(h)=m^{3/2}D^3/3+O_m(D^2).
\]
The analogue of (4) has right side \(\log W+O_{C,m}(1+(\log R)/D)\). The singular locus again costs \(O_{C,m,\gamma}(U+R^\gamma H_2^{1/2})\). Absorb the bounded small primes into \(b\); assign \(\mathfrak l\nmid b b_z\) as before and use (7) in the class counts. The analogue of (6) has lower bound
\[
 \log M+(1+\kappa)^{-1/2}\log D-O_{C,m,\kappa}(1+\log\log R).
\]
Fix \(\gamma>0\) and choose \(\kappa>0\) so that \((1-(1+\kappa)^{-1/2})\log D\le\gamma\log R/4\) for all \(D\le R^{2C+2}\) and \(R\ge3\). Take \(D=\max(D_{m,\gamma},\lceil WR^\gamma/M\rceil)\) and adjust \(D_{m,\gamma}\) as in (4). For large \(R\) all determinants vanish. The degree sum at a node is now \(\le mD\). The same hierarchy to \(M_J\ge WR^\gamma\) costs \(O_{C,m,\gamma}(W^2R^{3\gamma+o(1)})\) for distinct-component intersections and \(O_{C,m,\gamma}(WR^\gamma(U+R^\gamma H_2^{1/2}))\) for persistent root curves. This proves (8). \(\square\)
