[PROVED] Let \(K=\mathbb Q(\sqrt2)\), \(\mathfrak o=\mathbb Z[\sqrt2]\), \(k=ij\) in \((-1,-1)_K\), \(n\in\mathfrak o\) totally positive, \(V=|\mathrm N n|\), \(R_i=2\sqrt{\sigma_i n}\), and
\[
 Z(n)=\{z\in\mathfrak o^4:z\cdot z=4n\},\qquad
 q=\sigma_1 z/R_1,\qquad \pi(q)=qk\bar q .
\]
Let \(a=2/5,\ 0<\eta<1/80,\ e=V^{-a},\ B=V^{-a+\eta}\). For \(x=gk\bar g,\ |g|=1\), use the oriented orthonormal basis \(g,gk\) of \(\Pi=g\operatorname{span}_{\mathbb R}(1,k)\). Put \(\theta(q)=\arg P_\Pi q\) in this basis. For any fixed \(C\ge1\) and interval \(I\) of length \(\le CB\), set
\[
 S_I=\{z\in Z(n):|\pi(q)-x|\le Ce,\ \theta(q)\in I\}.
\]
For all sufficiently large \(V\), some \(G\in K[Z_1,\ldots,Z_4]_{\le2}\setminus KQ\), \(Q(Z)=Z\cdot Z-4n\), vanishes on \(S_I\).

*Proof.* For \(p=\bar g q\) one has
\[
 |\pi(q)-x|=|pk-kp|=2|P_{\Pi^\perp}q|.
\]
Rotate the basis of \(\Pi\) to the radius and unit tangent at the midpoint of \(I\). In these axes and two orthonormal transverse axes write \(q=(1-U,X,Y,Z)\). Then
\[
 |X|\ll B,\quad |Y|+|Z|\ll e,\quad |U|\ll B^2+e^2,\quad
 X^2=2U-U^2-Y^2-Z^2 .
\]
In the original integral coordinates take all monomials of degrees \(0,1,2\) except the square of the first coordinate. Their degree sum is \(4+2\cdot9=22\). For fourteen rows let \(D\in\mathfrak o\) be the resulting determinant. At place one factor \(R_1^{22}\) from its columns. Substitution of the orthogonal frame and translation by one, followed by elimination of \(X^2\), expresses its normalized columns in the fourteen monomials \(X^iY^jZ^lU^h\) with \(i\le1,\ i+j+l+h\le2\), with bounded coefficients. Their index sums in that order are \((4,6,6,6)\). At place two each column of degree \(s\) is \(O(R_2^s)\). Thus
\[
 |\mathrm N D|\ll (R_1R_2)^{22} B^{16}e^{12}
 \ll V^{11-28a+16\eta}=V^{-1/5+16\eta}=o(1).
\]
The evaluation matrix has rank \(<14\) over \(K\), also if \(\#S_I<14\). Its kernel gives \(G\); the omitted square gives \(G\notin KQ\). \(\square\)

[PROVED] Uniformly for the packets \(S_I\) above there exist at most two affine \(K\)-hyperplanes \(H_1,H_2\) such that
\[
 \#\bigl(S_I\setminus(H_1\cup H_2)\bigr)
 \le V^{15\eta/16+o(1)}.                                         \tag{1}
\]

*Proof.* Multiplication of \(z\) by an integral unit, and of \(n\) by its square, permits \(R_i\asymp V^{1/4}\); use a power of \((1+\sqrt2)^2\) to preserve the first phase. Affine dimension \(\le3\) gives one hyperplane. Otherwise fix \(z_0\in S_I\). Define a map \(T\) on the Minkowski space of integral linear forms \(v\in\mathfrak o^4\). In the first real factor use the frame above and multiply components by \(R_1B^2,R_1B,R_1e,R_1e\); in the second factor multiply by \(R_2\). The image lattice has covolume
\[
 (\sqrt8)^4(R_1R_2)^4B^3e^2\asymp V^{3\eta}.
\]
For its eight real successive minima \(\mu_i\) in the Euclidean ball, \(\prod_i\mu_i\ll\operatorname{covol}(T\mathfrak o^4)\). Indeed take successively shortest independent lattice vectors and orthonormal axes along their flag. Dividing component \(i\) by \(\mu_i\) gives minimum length at least one: a vector with last nonzero coordinate \(j\) originally had length \(\ge\mu_j\). The radius-\(1/2\) ball injects up to its boundary into the resulting torus. Take successively shortest \(K\)-independent forms \(v_1,\ldots,v_4\) with \(\lambda_j=\|Tv_j\|\). Since a \(K\)-subspace of dimension \(j-1\) spans real dimension at most \(2j-2\) across both embeddings, \(\lambda_j\le\mu_{2j-1}\). Thus
\[
 s_j(z)=v_j\cdot(z-z_0)\in\mathfrak o,\qquad
 |\sigma_i s_j(z)|\ll\lambda_j,\qquad \prod_{j=1}^4\lambda_j^2\ll V^{3\eta}.
\]
Full affine dimension gives some \(s_1(z)\ne0\), hence \(1\le|\mathrm N s_1(z)|\ll\lambda_1^2\). Write \(h_j=\max(1,\lambda_j)^2\); thus \(P=\prod h_j\ll V^{3\eta}\).

Use the \(s_j\) as affine coordinates over \(K\), and denote the transformed \(Q,G\) by \(f,g_1\). There are \(O(h_1)\) values \(c=s_1\): distinct integral levels differ in the first embedding by \(\gg1/\max(1,\lambda_1)\). If \(g_1(c,\cdot)=\alpha f(c,\cdot)\) as polynomials, \(\alpha\) is determined independently of \(c\) by the coefficient of \(s_2^2\), nonzero in \(f\) by definiteness. Each such \(s_1-c\) divides the nonzero polynomial \(g_1-\alpha f\); there are at most two. In the other slices the positive definite ternary quadric and the independent equation satisfy the estimate of \(\mathrm{curve.md}\) with \(T\ll 2+\lambda_4\). An affine plane in the slice maps into an affine plane of the original shell, whence \(U=V^{o(1)}\) by \(\mathrm{lattice.md}\). For every fixed \(0<\epsilon<1/6\) their total contribution is
\[
 \ll_\epsilon V^{o(1)}h_1h_4^v,\qquad v=\tfrac14+\tfrac12\epsilon<\tfrac13.
\]
Since \(P\ge h_1^3h_4\) and \(h_1\le h_4\), \(h_1h_4^v\le P^{(1+v)/4}\). Taking logarithms, the limsup of the exponent is at most \(3\eta(1+v)/4\) for every such \(\epsilon\). Letting \(\epsilon\downarrow0\) gives (1). \(\square\)
