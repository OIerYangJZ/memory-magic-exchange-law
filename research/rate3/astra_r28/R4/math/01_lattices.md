[PROVED] \(K=\mathbb Q(\sqrt2),\ S=\mathbb Z[\sqrt2],\ x_j=\sigma_j x,\ h(x)=|x_1||x_2|\), also for exterior powers. Let
\[
 S^4\subseteq M\subseteq\tfrac12 S^4,\qquad
 M^*=\{v:v\cdot M\subset S\},\qquad
 M\in\{\mathcal O,S^4\}.
\]
For a \(K\)-subspace \(V\) of dimension \(d\), let \(V_j=\operatorname{span}_{\mathbb R}\sigma_j V\), \(V_\infty=V_1\times V_2\), and \(H_V=h(v_1\wedge\cdots\wedge v_d)\) for an \(S\)-basis of \(V\cap S^4\) (the subscripts on the \(v_i\) here index basis vectors). Then
\[
 \det(V\cap S^4)=(\sqrt8)^dH_V,\qquad
 \det(V\cap M^*)\asymp H_V,\qquad H_{V^\perp}=H_V .
 \tag{L1}
\]
Here \(\det\) of a lattice is its Euclidean covolume in its real span.

*Proof.* Rounding both coefficients of \(a+b\sqrt2\) to integers gives absolute norm error \(\le1/2\), hence \(S\) is norm-Euclidean. The saturated module \(V\cap S^4\) extends to a basis of \(S^4\), by Euclidean row reduction. Its basis wedge is primitive. The basis and its \(\sqrt2\)-multiples have two-place determinant equal to the product of the two real wedge lengths times \(|\det\left(\begin{smallmatrix}1&\sqrt2\\1&-\sqrt2\end{smallmatrix}\right)|^d\). Basis changes multiply a wedge by a unit of absolute norm one. Since \(2S^4\subseteq M^*\subseteq S^4\), the sectional indices are bounded by \(|S/2S|^d\). The Hodge star of a primitive wedge is primitive, spans the exterior line of the orthogonal complement and has the same two lengths. Thus it and a saturated complementary wedge differ by a unit. \(\square\)

[PROVED] Let \(D=D_1\times D_2\subset V_\infty\) be a product of origin-symmetric convex bodies. Let \(\Lambda\) be a full two-place \(S\)-lattice there. If \(D\cap\Lambda\) contains \(d\) vectors independent over \(K\), then
\[
 \#((z+D)\cap\Lambda)\ll_d \operatorname{vol}_{2d}(D)/\det\Lambda
 \quad(z\in V_\infty).
 \tag{L2}
\]
For a real two-plane \(\Pi\), \(d\ge2\), \(0<\psi\le1\), and \(H>0\), put
\[
 D=V_\infty\cap\{(x,x'):|P_\Pi x|\le\sqrt H,\ |P_{\Pi^\perp}x|\le\psi\sqrt H,\ |x'|\le\sqrt H\}.
\]
Then \(\operatorname{vol}_{2d}(D)\ll_d H^d\psi^{d-2}\). For \(d=1\) there is at most one primitive normal direction in \(V\cap M^*\), modulo units.

*Proof.* The chosen vectors and their \(\sqrt2\)-multiples form a real basis because the placewise matrices are nonsingular and \(\sqrt2\) has opposite conjugates. Their integral span \(\Lambda_0\) has a half-open parallelepiped inside \(d(1+\sqrt2)D\). In each coset, disjoint translates based at the counted points have total volume at most \((1+d(1+\sqrt2))^{2d}\operatorname{vol}(D)\). Multiply the count per coset by \([\Lambda:\Lambda_0]=\det\Lambda_0/\det\Lambda\). Furthermore
\[
 \dim(V_1\cap\Pi^\perp)=d-\operatorname{rank}(P_\Pi|_{V_1})\ge d-2.
\]
Take \(d-2\) orthonormal vectors there and complete them in \(V_1\). The corresponding coordinate bounds are \(\psi\sqrt H\) in the first \(d-2\) directions and \(\sqrt{2H}\) in the other two. All \(d\) second-place coordinates are bounded by \(\sqrt H\). In rank one, primitivity means generating the fixed module \(V\cap M^*\) over \(S\) (G2). \(\square\)

[PROVED] Let \(n\in M^*\) be primitive, \(n\in V\), \(d=2,3\). Orthogonal projection \(P_V\) is over \(K\). For \(L=P_VM\cap n^\perp\),
\[
 \det(P_VM)\asymp H_V^{-1},\qquad
 \det L=\det(P_VM)\,h(n)/\sqrt8\asymp h(n)/H_V .
 \tag{L3}
\]
Suppose \(Z\) is a set of points of \(M\) with fixed squared norm, \(n\cdot z=c\), and second-place diameter \(O(R)\). Suppose every real affine two-plane contains at most \(U\ge2\) points of \(Z_1\). For \(d=2\) let \(D_1\) bound the projected first-place diameter. For \(d=3\) suppose the first-place projected convex hull lies in a rectangle of area \(A_1\) in its affine two-plane. Then
\[
 \#Z\ll
 \begin{cases}
 U(1+D_1 R H_V/h(n))&d=2,\\
 U+ A_1R^2H_V/h(n)&d=3 .
 \end{cases}                                                    \tag{L4}
\]

*Proof.* For a basis matrix \(E\) of \(V\), \(P_V=E(E^tE)^{-1}E^t\). Projecting a basis adapted to the saturated kernel gives
\[
 \det(P_VM)=\det M/\det(M\cap V^\perp).
\]
Use (L1) and \(S^4\subseteq M\subseteq\tfrac12 S^4\). For \(n\cdot M=(u)\), primitivity gives \(n/u\in M^*\cap Kn=Sn\), so \(u\) is a unit. Also \(n\cdot P_VM=n\cdot M\). The orthogonal projection of \(P_VM\) onto the two normal axes thus has covolume \(\sqrt8/h(n)\), giving (L3). For \(d=2\), \(L=S\kappa\), \(\sqrt8 h(\kappa)=\det L\). The two scalar coordinate widths on its translate are \(D_1/|\kappa_1|, O(R)/|\kappa_2|\). Norm spacing (H3) gives the first count before the factor \(U\). Each fibre is contained in a two-plane.

For \(d=3\), projected points lie in the translate \(n\cdot u=c\) in \(V\). If their differences have \(K\)-rank \(\le1\), the preimage has affine dimension \(\le1+\dim V^\perp=2\). Otherwise two independent differences are in the product of the doubled rectangle and a two-dimensional ball of radius \(O(R)\). Use (L2) in that product and (L3). A fibre is a line, and the restriction of the positive squared norm to it has nonzero quadratic coefficient, giving at most two lifts. In particular a projected patch of diameter \(D_1\) allows \(A_1\ll D_1^2\). A patch within distance \(S_0\) of a segment of length \(L_0\ge S_0\) allows \(A_1\ll L_0S_0\) by orthogonally projecting the segment onto the affine two-plane. Its \(S_0\)-neighborhood lies in a rectangle of sides \(L_0+2S_0,2S_0\). \(\square\)

[PROVED] In the body of (L2) in ambient rank four, take \(M=\mathcal O,\ H=4,\ \psi=11/32,\ \Pi=\operatorname{span}(e_0,e_1+2e_2)\). Then \(\operatorname{rank}_K(D\cap\mathcal O^*)=3\).

*Proof.* Write \(\pi=\sqrt2\). Pairing with the order basis gives
\[
 \mathcal O^*=\{x\in S^4:x_0+x_1,\ x_0+x_2\in\pi S,\ \sum x_j\in2S\}.
\]
The three independent vectors \(2e_0,\ \pi(e_0+e_2),\ \pi(e_1+e_2)\) are dual vectors of conjugate length 2. Their first-place squared tangential and perpendicular lengths are \((4,0),(18/5,2/5),(18/5,2/5)\), and \(2/5<(11/16)^2\). Conversely for \(x_3=b+c\sqrt2\) of a body point, \(|b+c\sqrt2|\le11/16,\ |b-c\sqrt2|\le2\). Thus \(2\sqrt2|c|\le 2+11/16<2\sqrt2\), so \(c=b=0\). \(\square\)

[PROVED] For \(M=\mathcal O,\ n=2e_1,\ \mathfrak m=e_0+q e_3,\ V=\mathfrak m^\perp\), \(q\) a positive even integer, the exact rank-three determinant is
\[
 h(n)=4,\quad H_V=1+q^2,\quad
 \det(P_V\mathcal O\cap n^\perp)=\frac{2}{1+q^2}.
\]

*Proof.* Pairing \(n\) with the last order basis element gives one. In the order basis \(1,A,B,AB\), with \(A=(1+i)/\sqrt2,\ B=(1+j)/\sqrt2\), the coordinates of \(\mathfrak m\) are \(1+q,-\sqrt2 q,-\sqrt2 q,2q\). They generate the unit ideal since \(\gcd(1+q,2q)=1\). Thus \(\mathcal O\cap K\mathfrak m=S\mathfrak m\). Applying the two orthogonal determinant factorizations of (L3) with \(\det\mathcal O=4\) gives \(4h(n)/(8h(\mathfrak m))=2/(1+q^2)\). \(\square\)

[PROVED] Let \(Z=\{z\in M:z\cdot z=n_0\}\), \(n_0\in S\) totally positive, with radii \(R_1,R_2\asymp R\to\infty\). Uniformly in \(n_0\), for any real affine two-plane \(P\), and for any subset \(Y\subset Z\) on \(n\cdot z=c\) with primitive \(n\in M^*\) and first-place convex three-volume \(V_3\),
\[
 \#(Z_1\cap P)\le R^{o(1)},\qquad
 \#Y\le R^{o(1)}\big(1+R(V_3/h(n))^{1/3}\big).
 \tag{L5}
\]

*Proof.* For \(n_0=n_t,M=\mathcal O\) these are E5 and F2. For general \(n_0\), double the coordinates. Three noncollinear integral points on the plane give integral differences \(u,v\), and \(w=(u\cdot u)v-(u\cdot v)u\) is nonzero and perpendicular to \(u\). Put \(b=w\cdot w,\ a=u\cdot u,\ P_z=z\cdot u,\ Q_z=z\cdot w\) in the doubled coordinates. On this affine plane \(bP_z^2+aQ_z^2=T\) is constant by the fixed norm, and \((P_z,Q_z)\) determines \(z\). For \(T>0\), \(bP_z+Q_z\sqrt{-ab}\) is an algebraic integer of relative norm \(bT\) in a quartic CM field. Both embeddings of all coefficients and \(bT\) are \(R^{O(1)}\). The ideal-divisor count in the proof of E5 gives at most \(O(\prod_{p^j\parallel |N_{K/\mathbb Q}(bT)|}(2j+1)^4)=R^{o(1)}\) elements, since only ideal divisors of \((bT)\) occur, at most four primes lie over each \(p\), and two generators of equal relative norm differ by an integral unit with all conjugates of modulus one. There are \(O(1)\) such units by the degree-four coefficient bounds. For each \(\epsilon>0\), \((2j+1)^4\le p^{\epsilon j}\) for sufficiently large \(p\), and the finitely many smaller primes cost \(O_\epsilon(1)\) after enlarging \(\epsilon\). For \(T=0\) there is at most one point. A line meets the sphere in at most two points.

For the three-volume estimate assume affine dimension three. Choose a base point and three differences \(d_i\) maximizing their first-place absolute determinant in the hyperplane. This determinant \(D\le6V_3\). Every difference from the base point has coordinates of modulus \(\le1\) in that first-place basis. The lattice \(P_{n^\perp}M^*\) has covolume \(\det M^*/(\sqrt8 h(n))\) by primitivity. Map its two factors by \(v_1\mapsto(v_1\cdot (d_i)_1)_{i=1}^3\) and \(v_2\mapsto Rv_2\). The determinant of the new lattice is \(\ll V_3 R^3/h(n)\). A cube of volume strictly greater than this determinant has two distinct points equal modulo the lattice, by integrating translate multiplicities on a fundamental parallelepiped. Thus a nonzero \(v\) has transformed coordinates \(O((V_3R^3/h(n))^{1/6})\). For all base differences \(d\), \(v\cdot d\in S\) by lifting \(v\) to \(M^*\). Both embeddings satisfy the same bound up to constants. By (H3) there are \(O(1+(V_3R^3/h(n))^{1/3})\) values. Each is an affine two-plane slice. \(\square\)
