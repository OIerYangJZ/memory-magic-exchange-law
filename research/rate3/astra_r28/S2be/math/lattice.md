[PROVED] Let \(F=\mathbb Q(\sqrt2)\), \(R=\mathbb Z[\sqrt2]\), \(n\in R\) totally positive, \(V=|\mathrm N_{F/\mathbb Q}n|\), and
\[
 S(n)=\{z\in R^4:z\cdot z=4n\},\qquad R_s=2\sqrt{\sigma_s(n)}\quad (s=1,2).
\]
Write \(v_s=\sigma_s(v)\), \(h(v)=|v_1|\,|v_2|\). For some \(\varepsilon\in R^\times\), \(z\mapsto\varepsilon z\) bijects \(S(n)\) with \(S(\varepsilon^2 n)\), with both new radii \(\asymp V^{1/4}\) and the same quaternion rotation in each embedding.

*Proof.* The radii have product \(4\sqrt V\). A power of \(1+\sqrt2\) balances them since its two absolute values are \(1+\sqrt2\) and its reciprocal. Scalar multiplication preserves quaternion conjugation actions. \(\square\)

[PROVED] For every real affine two-plane \(A\subset\mathbb R^4\),
\[
 \#\{z\in S(n):z_1\in A\}\ll_\delta V^\delta\qquad(\delta>0).
\]

*Proof.* Three distinct points of a sphere cannot be collinear. With at least three points choose \(z_0,z_1^*,z_2^*\in S(n)\) above \(A\), \(u=z_1^*-z_0,\ v=z_2^*-z_0\). Write
\[
 a=u\cdot u,\quad w=av-(u\cdot v)u,\quad b=w\cdot w,\quad
 p(z)=u\cdot z,\quad q(z)=w\cdot z .
\]
The nonzero orthogonal vectors \(u,w\) span the direction plane over \(F\). Indeed the triple wedges expressing membership vanish over \(F\) if they vanish in the first embedding. The orthogonal projection of each such \(z\) on their orthogonal complement is constant. Since \(z\cdot z=4n\),
\[
 b p(z)^2+a q(z)^2=b p(z_0)^2+a q(z_0)^2=T\in R .
\]
The pair \((p(z),q(z))\) determines \(z\). If \(T=0\), the pair is zero. Otherwise \(E=F(\sqrt{-ab})\) is totally imaginary quadratic over \(F\), and
\[
 \beta=b p(z)+q(z)\sqrt{-ab}\in\mathcal O_E,\qquad
 \beta\bar\beta=bT .
\]
In each embedding \(|u_s|,|v_s|\ll R_s,\ |w_s|\ll R_s^3,\ |b_s|\ll R_s^6,\ |T_s|\ll R_s^{10}\). Hence \(W=|\mathrm N_{E/\mathbb Q}(bT)|\ll V^{16}\).

Put \(A_E=\mathcal O_E\). It is a rank-four abelian lattice, lying between the lattice of an integral field basis and its trace dual. Every nonzero ideal has finite index, since it contains a nonzero principal ideal, whose index is the absolute determinant of multiplication by its generator. Thus nonzero primes are maximal. Every nonzero proper ideal \(I\) contains a product of nonzero primes, by induction on its index. For nonprime \(I\), take \(x,y\notin I,\ xy\in I\), and use \((I+xA_E)(I+yA_E)\subset I\).

For a nonzero prime \(\mathfrak p\) choose \(0\ne x\in\mathfrak p\) and a product of primes of minimum length contained in \(xA_E\). One factor is \(\mathfrak p\), and the product of the others contains \(y\notin xA_E\). Thus \(c=y/x\notin A_E\) and \(c\mathfrak p\subset A_E\). With \(\mathfrak p^{-1}=\{v\in E:v\mathfrak p\subset A_E\}\), the ideal \(\mathfrak p\mathfrak p^{-1}\) contains \(\mathfrak p\) strictly, since \(c\mathfrak p\subset\mathfrak p\) would make \(c\) integral by the characteristic polynomial on the lattice \(\mathfrak p\). Hence \(\mathfrak p\mathfrak p^{-1}=A_E\). For \(I\subseteq\mathfrak p\), \(\mathfrak p^{-1}I\) is an integral ideal strictly containing \(I\) by the same characteristic polynomial argument on \(I\). Iteration factors \(I\) into primes. Primality, maximality and cancellation of invertible factors give uniqueness.

Since \((\beta)(\bar\beta)=(bT)\), only ideal divisors of \((bT)\) occur. At most four primes of \(A_E\) lie over a rational prime \(p\), by the surjection from the order-\(p^4\) ring \(A_E/pA_E\) to the product of their residue fields. Each factor over \(p\) in \((bT)\) costs at least one power of \(p\) in its index \(W\), since the successive nonzero quotients \(I/\mathfrak p I\) in the product chain are vector spaces over \(A_E/\mathfrak p\). Thus the number of possible divisors is \(\le\prod_{p^j\parallel W}(j+1)^4\ll_\delta V^\delta\), since \(j+1\le p^{\eta j}\) for \(p\ge2^{1/\eta}\), with a constant per smaller \(p\). Generators of a given ideal with the same relative norm differ by an integral unit whose conjugates all have modulus one. Their monic integer minimal polynomials have degree at most four and coefficients bounded by \(6\), giving \(O(1)\) such units uniformly in \(E\). The element \(\beta\) determines both coordinates. \(\square\)

[PROVED] Let \(n_0\in R^4\) have coordinates generating \(R\), \(h=h(n_0)\). Let \(Z\subset S(n)\) lie on \(n_0\cdot z=c\), and let \(D_3\) be the three-volume of \(\operatorname{conv}\{z_1:z\in Z\}\) in this hyperplane. Then
\[
 |Z|\ll_\delta V^\delta\left(1+(D_3R_2^3/h)^{1/3}\right).
\]

*Proof.* The plane bound gives the result if the affine dimension is at most two. Otherwise fix \(z_0\in Z\). In the first embedding choose three differences \(d_i=z^{(i)}-z_0\) maximizing the absolute triple determinant \(D\). Then \(0<D\le6D_3\), and every first-embedding difference from \(z_0\) is their linear combination with coefficients of absolute value at most one, by Cramer's rule.

Let \(p\) be orthogonal projection to \(n_0^\perp\) over \(F\). The lattice \(pR^4\) in the two embeddings has covolume \(\asymp1/h\). Indeed rounding both rational coefficients of an element of \(F\) in the basis \(1,\sqrt2\) gives absolute norm error \(\le1/2\), hence \(R\) is Euclidean. The primitive vector \(n_0\) extends to an \(R\)-basis of \(R^4\). Its line lattice has covolume \(\sqrt8\,h\), and the basis determinant factors into this covolume times the projected covolume.

Transform a projected lattice point \(v\) into the six coordinates
\[
 \bigl((v_1\cdot(d_i)_1)_{i=1}^3,\ R_2v_2\bigr),
\]
using orthonormal coordinates on the second hyperplane's direction space. The covolume is \(\asymp D R_2^3/h\). A cube of side \(C(D R_2^3/h)^{1/6}\) has volume greater than this covolume. Two points in the cube coincide modulo the lattice by integration over a fundamental domain, giving a nonzero transformed lattice vector with coordinates bounded by that side, denoted by \(\lambda\). For its preimage \(v\),
\[
 v\cdot(z-z_0)\in R,\qquad |\sigma_s(v\cdot(z-z_0))|\ll\lambda\quad (s=1,2)
\]
by lifting \(v\) to \(R^4\), the maximal determinant choice, and \(|(z-z_0)_2|\le2R_2\). For two different integral values the product of their two embedding differences has absolute value at least one. The number of values is \(O(1+\lambda^2)\). Each value restricts the original hyperplane to a two-plane since \(0\ne v\perp n_0\). Apply the plane bound. \(\square\)

[PROVED] Suppose also that \(n_0\) lies in an \(F\)-plane \(P\subset F^4\). For any \(R\)-basis \(u,v\) of \(P\cap R^4\) put
\[
 H_P=|u_1\wedge v_1|\,|u_2\wedge v_2| .
\]
If the first-embedding diameter of \(Z\) is \(D_1\), then
\[
 |Z|\ll_\delta V^\delta(1+D_1R_2 H_P/h).
\]

*Proof.* A change of basis multiplies the two wedge lengths by absolute values of conjugate units, of product one. Primitivity of \(n_0\) gives a basis \(n_0,v\) of \(P\cap R^4\), by Euclidean reduction. For fixed \(z_0\in Z\) project \(z-z_0\) to \(P\). Its image is \(bw\), where
\[
 b=(z-z_0)\cdot v\in R,\qquad
 w\in P,\quad w\cdot n_0=0,\quad w\cdot v=1,\quad
 |w_s|=|(n_0)_s|/|(n_0)_s\wedge v_s|.
\]
Thus the two coordinate intervals for \(b\) have lengths \(O(D_1/|w_1|)\) and \(O(R_2/|w_2|)\). Norm spacing gives \(O(1+D_1R_2H_P/h)\) distinct \(b\)'s. A fibre is in an affine two-plane. \(\square\)

[PROVED] Let \(\Pi=g\operatorname{span}_{\mathbb R}(1,k)\), \(|g|=1\), \(Q=V^y\ge1\), \(\Delta=V^{-\gamma}\le1\), and for a fixed \(C\ge1\) put
\[
 \mathcal B=\{(a_1,a_2): |P_\Pi a_1|\le C\sqrt Q,\
 |P_{\Pi^\perp}a_1|\le C\sqrt Q\,\Delta,\
 |a_2|\le C\sqrt Q\}.
\]
The \(F\)-span of \(R^4\cap\mathcal B\) has rank \(d\in\{0,2,4\}\). With \(P\) this span for \(d=2\), \(H_P=V^X\),
\[
 \#(R^4\cap\mathcal B)\ll_C
 \begin{cases}
 1& d=0,\\
 Q^2/H_P=V^{2y-X}&d=2,\\
 Q^4\Delta^2=V^{4y-2\gamma}&d=4 .
 \end{cases}
\]
Primitive normal directions of height \(\asymp Q\) and first-place angle \(O(\Delta)\) from \(\Pi\) have representatives in such a body.

*Proof.* Right multiplication by \(k\) preserves \(R^4,\Pi,\Pi^\perp,\mathcal B\) and squares to \(-1\). Thus the span is an \(F(k)\)-space. For positive rank take \(d\) independent integral vectors in the body. Together with their \(\sqrt2\)-multiples they generate a rank-\(2d\) real sublattice inside the saturated lattice of the span. Its parallelepiped lies in a fixed dilate of the body section. In each coset its translates from points in the body are disjoint up to boundary and lie in another fixed dilate. The number of body points, after multiplying by the index, is therefore at most a constant times sectional volume divided by the covolume of the saturated lattice. In rank four these quantities are \(O_C(Q^4\Delta^2)\) and \((\sqrt8)^4\). In rank two they are \(O_C(Q^2)\) and \(8 H_P\) by the basis \(u,v,\sqrt2u,\sqrt2v\). Multiplication by a suitable power of \(1+\sqrt2\) balances any primitive normal's two lengths within constant factors of their geometric mean. \(\square\)
