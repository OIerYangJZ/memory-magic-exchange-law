[PROVED] Let \(K=\mathbb Q(\sqrt2)\), \(\mathfrak o=\mathbb Z[\sqrt2]\), \(\sigma\in\{1,2\}\), \(D_0\in\mathbb Z_{\ge1}\) fixed. Let \(F,G\in K[z_1,z_2,z_3,t]\) have degree at most two, with \(F_2\) (quadratic part) positive definite at both real places and \(G\notin KF\). Write \(F_c=F(\cdot,c)\), \(G_c=G(\cdot,c)\). Let
\[
 \mathcal E=\{c\in K:G_c\in KF_c\},\qquad
 Z_c\subset\{z\in D_0^{-1}\mathfrak o^3:F_c(z)=G_c(z)=0\}.
\]
Suppose \(Z_c^\sigma\) is contained in a translate of \([-T,T]^3\) for each \(\sigma\), \(T\ge1\), and \(\#(Z_c^1\cap P)\le U\) for every real affine plane \(P\), \(U\ge1\). Then
\[
 |\mathcal E|\le2,\qquad
 c\notin\mathcal E\ \Longrightarrow\
 |Z_c|\ll_{D_0} U+(1+T)^{13/25}.
 \tag{C}
\]

*Proof.* The coefficient of \(z_1^2\) in \(F_c\) is a nonzero constant. Hence the proportionality scalar on \(\mathcal E\) must be a fixed \(\lambda\). A nonzero coefficient of \(G-\lambda F\), expanded in the \(z\)-monomials, is a polynomial in \(t\) of degree at most two.

Fix \(c\notin\mathcal E\) with \(|Z_c|\ge2\). Translate by a point of \(Z_c\) and multiply the three coordinates by \(D_0\). Henceforth \(z\in\mathfrak o^3\), \(|z_i^\sigma|\le T\), after enlarging \(T\) by a fixed factor. By completion of squares the projective quadric \(Q=\{F_c^h=0\}\subset\mathbb P^3\) is smooth at both places, since a positive definite quadratic level containing two distinct real points has positive squared radius. It has no real points at infinity and no real projective lines.

Over \(\mathbb C\), a nonsingular quadratic form in four variables is equivalent to \(X_0X_3-X_1X_2\). Its nonzero rank-one matrices are \(pq^{\mathsf T}\), \((p,q)\in\mathbb P^1\times\mathbb P^1\). In these coordinates a hyperplane cuts out a form of bidegree \((1,1)\), and \(G_c\), homogenized to degree two, cuts out a nonzero form \(J\) of bidegree \((2,2)\). Indeed the only quadratic relation between the four entries \(p_iq_j\) is their determinant, by comparison of degree-two monomials. The two families of lines have \(p\) or \(q\) fixed, since two rank-one matrices span a line of rank-one matrices only if their left or their right factors are proportional. Complex conjugation interchanges the two families, since otherwise the unique line of either family through a real point would be real.

For coprime factors of bounded bidegrees their intersections are bounded in number. On each of the four affine product charts, after removing vertical factors, the resultant in the second coordinate is a nonzero polynomial in the first, of degree at most \(ae+bc'\) for bidegrees \((a,b),(c',e)\), by its Sylvester determinant. Each root has boundedly many common second coordinates, since an identically common vertical fibre would be a common factor. Vertical factors are counted by direct substitution.

Factor \(J\) over \(\mathbb C\). Each component distinct from its complex conjugate contains only boundedly many real points, by intersection with its conjugate. A conjugation-invariant component has bidegree \((j,j)\), \(j=1,2\), since conjugation exchanges the families of lines and hence exchanges the two degrees. For \(j=1\) its equation is linear in the four matrix entries, so its real points lie in a real plane (take a nonzero real or imaginary part of the linear equation in real coordinates). For \(j=2\), \(J\) itself is absolutely irreducible. Absolute irreducibility holds at both places by extension of the field embedding to the algebraic closure. It remains to bound the points on this quartic.

Degree-\(\le d\) polynomials in the original affine coordinates restrict to a space of dimension \(h_0=1\), \(h_d=4d\) for \(d\ge1\). Indeed, after homogenizing to degree \(d\), their restrictions to \(Q\) give every form of bidegree \((d,d)\), by pairing the \(d\) left and \(d\) right factors of each monomial. Those vanishing on the quartic are the multiples of \(J\), by the resultant bound. Thus \(h_d=(d+1)^2-(d-1)^2\) for \(d\ge1\). Passing to the affine chart preserves dimension since the component is not contained at infinity. The same computation descends to \(K\) because the kernel is the degree-\(d\) part of \((F_c^h,G_c^h)\). Indeed, lift the multiplier of \(J\) to a homogeneous polynomial and subtract its product with \(G_c^h\). The remainder vanishes on all rank-one matrices and is divisible by the determinant (reduce monomials by \(X_0X_3=X_1X_2\)). Ranks of the resulting coefficient matrices are invariant under scalar extension. Choose \(D=100\) and a basis of ordinary \(z\)-monomials over \(K\), extending a basis at each degree to one at the next. Its size and sum of degrees are
\[
 H=4D=400,\qquad S=\sum_{d=1}^D d(h_d-h_{d-1})=2D(D+1)-1=20199.
\]

At either place scale the coordinates to \(v=z^\sigma/T\in[-1,1]^3\). Write \(f,g\) for the transformed equations, \(L=\nabla f\times\nabla g\). Some \(L_j\) is not identically zero on the curve, since on a smooth chart of \(Q\), the reduced irreducible equation \(J=0\) has nonzero differential at a generic zero (in characteristic zero an irreducible polynomial cannot divide all its partial derivatives). Use \(s=v_j\) with such a \(j\). Every \(s\)-fibre is bounded in cardinality by the resultant bound, since the quartic is contained in no hyperplane. Off \(L_j=0\), implicit differentiation on the curve gives \(\partial_s=(L\cdot\nabla)/L_j\). The zero sets on the curve of \(L_j\), the box-wall intersections, and the zeros of the nonidentically zero numerators of \(\partial_s^k v_i\) for \(1\le k\le H+1\) comprise \(O_D(1)\) points by the resultant bound. Degrees of these numerators are bounded in terms of \(k\) by the differentiation rule. Cut at their \(s\)-coordinates and at the ends of \([-1,1]\). On each complementary interval the curve inside the box is a union of \(O_D(1)\) graphs. The implicit graphs continue until an endpoint by compactness and \(L_j\ne0\), and one fibre bounds their number. The functions \(\partial_s^k v_i\), \(k\le H\), are monotone there.

For a graph coordinate \(v_i(s)\) and a point at distance at least \(r\) from the interval's ends,
\[
 |\partial_s^k v_i(s)|\le 2^k(k/r)^k,\qquad 1\le k\le H.
\]
Indeed, the \(k\)-th finite difference of step \(r/k\) is an integral of the \(k\)-th derivative over a \(k\)-cube. Choose the forward or backward difference where that monotone derivative retains sign and has magnitude at least \(|\partial_s^k v_i(s)|\). The difference has magnitude at most \(2^k\). Split into dyadic intervals of length comparable to the distance \(r\) to the nearer endpoint, stopping at distance \(T^{-3}\). Within either remaining endpoint interval, any two integral \(z_j\)'s have difference of field norm \(O(T^{-2}T)<1\), for large \(T\), hence agree. Each such fibre contributes \(O_D(1)\). Bounded \(T\) gives \(O(1)\) possibilities since the Minkowski embedding of \(\mathfrak o\) is discrete. On every dyadic interval reparametrize by \(s=s_0+ru\), so all graph coordinates and their \(u\)-derivatives up to order \(H\) are \(O_D(1)\).

In each embedding subdivide these intervals in \(u\) into pieces of length \(\le T^{-51/200}\). There are \(O_D((1+\log T)T^{51/200})\) pieces per embedding. For \(H\) points in one pair of pieces form the determinant \(\Delta\in\mathfrak o\) of the monomial evaluations. In each embedding \(z^\alpha=T^{|\alpha|}v^\alpha\) gives a factor \(T^S\). For the \(v^\alpha\) the determinant is bounded by a constant times the Vandermonde product of the \(H\) parameters, because the divided-difference rows have entries bounded by the suprema of derivatives of orders \(0,\ldots,H-1\) divided by the corresponding factorials. Repeated parameters give zero determinant. Thus
\[
 |\operatorname N_{K/\mathbb Q}\Delta|
 \ll_D T^{2S-(51/200)H(H-1)}
 =T^{-300}\,O_D(1)<1
\]
for large \(T\). All such determinants vanish. A nonzero \(K\)-linear combination of the basis monomials therefore vanishes on the points in the pair of pieces. Its restriction to the quartic is nonzero by independence. The resultant bound gives \(O_D(1)\) points there. Summing over pairs and endpoint fibres gives \(O_D((1+\log T)^2T^{51/100})\ll(1+T)^{13/25}\). The plane components contribute \(O(U)\). \(\square\)
