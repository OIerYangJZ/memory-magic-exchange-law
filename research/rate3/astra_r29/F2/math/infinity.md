[PROVED] Let \(A=\mathbb Z[\sqrt2]\), \(K=\mathbb Q(\sqrt2)\), \(\|v\|_*=\max_{\sigma=1,2}\|v^\sigma\|_\infty\). For a \(K\)-form \(f\ne0\) put \(h(f)=\|f_0^{(1)}\|_\infty\|f_0^{(2)}\|_\infty\), with \(f_0\) proportional to \(f\) and primitive integral. This height is well defined and \(\|f_0\|_*\ll h(f)^{1/2}\) for some choice.

*Proof.* Rounding the two rational coefficients gives a remainder of absolute norm at most \(1/2\), hence \(A\) is norm Euclidean. Primitive choices differ by units. Balance using a power of \(1+\sqrt2\). \(\square\)

[PROVED] Let \(S=V(Q,G)\subset\mathbb P^4_K\) be a geometrically integral complete intersection of quadrics, \(Q\) nonsingular, \(Q_2=Q|_{x_0=0}\) positive definite at both places. Put \(G_2=G|_{x_0=0}\), \(C=V(Q_2,G_2)\subset\mathbb P^3\), and
\[
 \pi_{ijk}(x_0,z)=(x_0,z_2-iz_1,z_3-jz_1,z_4-kz_1),
 \qquad 0\le i,j,k\le7.
\]
Retain the projections birational on \(S\); let \(f_p\) be the primitive quartic image equation, \(p=(1,i,j,k)\) its centre at infinity. If \(h(f_p|_{x_0=0})\le H\), \(H\ge2\), for all retained projections, then either

\[
\begin{split}
 &\langle Q_2,G_2\rangle_K\text{ has an integral basis of size }\|\cdot\|_*\ll H^{C_0},\quad\text{or}\\
 &C=2D,\quad D\text{ a nonsingular conic in }L=0,\quad L\text{ integral},\quad
 \|L\|_*\ll H^{C_0},\qquad
 Q_2\Big(\sum_{j\ne i}k_j y_j\Big)\propto T(y),\quad \|T\|_*\ll H^{C_0},
\end{split}
\]
where \(L_i\ne0,\ k_j=L_i e_j-L_j e_i\), \(T\) is primitive integral, and one may take \(C_0=280\).

*Proof.* The ideal of \(S\) is \((Q,G)\); it spans \(\mathbb P^4\). The leading forms are independent: a dependence gives a pencil member \(x_0L'\), forcing \(S\) into a hyperplane. The curve \(C\) has degree four by the complete-intersection Hilbert series. Every rational \(p\) at infinity misses the positive definite \(Q_2=0\). The projection is finite since in each chart of its image the remaining coordinate satisfies the monic quadratic obtained by division by \(Q(p)\). Write \(A_Q,A_G\) for the two symmetric matrices. On a line \(x+sp\) the second common intersection from \(x\in S\) requires
\[
 2x^TA_Qp+sQ(p)=2x^TA_Gp+sG(p)=0.
\]
If \(Q(p)A_Gp-G(p)A_Qp\ne0\), its zero pairing with \(x\) is proper in \(S\); linear elimination in the line coordinate gives a rational inverse generically. Some coordinate \(c_3(p)\) of this cubic vector is nonzero on infinity. Otherwise infinity is contained in the union of at most five eigenspaces of \(A_Q^{-1}A_G\), hence in one of them. A pencil member would have rank at most one. A finite birational projection has image degree four: two generic hyperplanes avoid the locus where the inverse is undefined and cut a section of length four on \(S\). The image is a hypersurface; its infinity set is the projection of \(|C|\) by finiteness and preservation of \(x_0\).

For \(x\in\mathbb P^3(\overline K)\setminus |C|\) the resultant
\[
 E_x(p)=\operatorname{Res}_{s,t}\big(Q_2(sx+tp),G_2(sx+tp)\big)
\]
is nonzero as a polynomial in \(p\): the union of the lines joining \(x\) to \(|C|\) has dimension at most two, by parametrization by a curve and a line parameter. Its degree in \(p\) is four by \(t\mapsto at\) in the binary resultant. The product \(E_xc_3\) cannot vanish on the whole grid by interpolation. Therefore the pulled-back quartics \(f_p(0,\pi_p z)\) cut out \(|C|\) set-theoretically, and under the hypothesis have integral representatives of size \(\ll H^{1/2}\) by unit balancing.

Choose successively nine bounded integral hyperplanes avoiding all previous section points on \(|C|\) and containing no component. At each step at most \(32\) old points and one chosen point on each of at most four components give forbidden linear conditions; a bounded grid suffices. Each hyperplane meets every component and has at most four section points. In each hyperplane take two bounded integral linear combinations of the restricted quartics with finite intersection: avoid the at most four factors of a nonzero first combination when choosing the second. Use bounded rational plane coordinates whose infinity line avoids their finite intersection of at most sixteen points. Take a first affine coordinate \(\alpha\) separating these points and a second \(\beta\), avoiding infinity points of the plane curves in the two coordinate directions. Such choices avoid boundedly many incidence conditions and are available on bounded grids. Elimination resultants in either affine variable are nonzero of degree at most \(32\), with coefficients in \(A\) of sizes \(\ll H^4\) by the Sylvester matrices of order at most eight (clear bounded rational denominators). A sampled point has at most four conjugates over \(K\) since its hyperplane section on \(|C|\) has at most four points. Thus \(E=K(\alpha,\beta)=K(\alpha)\) has degree \(d_E\le4\), the equality following from separation of its conjugates. Let \(a,b\) be the respective leading coefficients of the elimination polynomials and put \(x=a\alpha,\ y=b\beta\). These are integral since multiplication of a root by the leading coefficient gives an integral root of the corresponding monic polynomial. At every place extending either real embedding they are \(O(H^4)\), since for any nonzero leading coefficient \(c\) and any root \(\rho\) the root bound gives \(|c\rho|\le |c|+\max_{k<d}|c_k|\). The homogeneous representative \((ab,bx,ay)\) and its image \(p_*\) in the original plane coordinates, after clearing bounded rational denominators, are integral and have all archimedean sizes \(\ll H^8\).

Any quadric vanishing at all sampled points contains each component of \(|C|\), since each contains at least nine distinct points and a proper quadratic section has at most eight. For a linear or quadratic form \(F\) over \(K\), impose the equations
\[
 \operatorname{Tr}_{E/K}(x^j F(p_*))=0,\qquad 0\le j<d_E.
\]
These are equivalent to \(F(p_*)=0\): the powers form a basis of \(E/K\), and the trace pairing is nonsingular by the Vandermonde determinant of the distinct conjugates of \(x\). The coefficient rows belong to \(A\) and have sizes \(\ll H^{12+16}=H^{28}\) at both places. Their matrices have at most ten columns. After choosing maximal independent rows and pivot columns, signed maximal minors give a \(K\)-basis of the kernel with integral entries of sizes \(\ll H^{280}\) (one vector for each free column). Any one-dimensional such kernel has a primitive generator of the same size bound, by dividing by the integral content and balancing by units. All implied constants are absolute.

On the smooth split quadric over \(\bar K\) use the rank-one matrix parametrization \((s_0,s_1)^T(t_0,t_1)\) after linear change. The restriction of \(G_2\) has bidegree \((2,2)\). For a reduced divisor any quadratic relation restricts to a multiple of this polynomial by divisibility by all its distinct factors. The kernel of restriction on quadrics is the span of \(Q_2\), giving the first alternative. A nonreduced divisor has a multiple component of degree at most two. No line is invariant under real conjugation by definiteness. A line and its conjugate are disjoint since a unique intersection point would be real. Disjoint lines belong to the same ruling by the parametrization. Two such lines cannot both occur with multiplicity two in bidegree \((2,2)\). Thus \(C\) is twice a geometrically integral conic, with unique \(K\)-plane \(L=0\), whose equation has the preceding linear height bound. The conic in this plane is the zero set of the restriction of \(Q_2\), nonsingular by definiteness. In the \(k_j\) basis its coordinates are proportional to the three original coordinates indexed by \(j\ne i\); the sampled points give its unique quadratic relation by the preceding minors, now with six columns. This gives the second alternative and the indicated absolute exponent. \(\square\)

[PROVED] Let \(e=N^{-2/5}\), \(0<\eta\le 1/16\) fixed, \(B=eN^\eta\), \(R_1,R_2\asymp N^{1/4}\), and \(U\in M_4(A)\) nonsingular. Write \(D_H=\operatorname{diag}(H_1,H_2,H_3,H_4)\), \(H_1\ge\cdots\ge H_4\ge1\). For some real orthogonal \(O\), suppose
\[
 W_1=O\operatorname{diag}(R_1B,R_1e,R_1e,R_1B^2),\quad W_2=R_2I,\qquad
 \max_\sigma\|D_H^{-1}U^\sigma W_\sigma\|\ll1,\qquad
 \prod_iH_i^2\ll N^{3\eta}.
\]
Suppose \(H_1/H_4\le N^{\eta/4}\), \(H_1\le N^{\eta/2}\) (in particular these hold when \(|2\log_N H_i/\eta-3/4|\le1/100\)). Let \(Q_2\) be proportional to the form with matrix \(M=(\operatorname{adj}U)^T(\operatorname{adj}U)\) on the quartic \(S\) of the projection assertion. With \(\delta=1/18000\), one of its retained projections satisfies
\[
                         h(f_p|_{x_0=0})> N^{\delta\eta}
\]
for sufficiently large \(N\).

*Proof.* For \(\mathcal A_\sigma=D_H^{-1}U^\sigma W_\sigma\),
\[
 |\det\mathcal A_1\det\mathcal A_2|\asymp|\mathrm N\det U|\,N^{3\eta}/\prod H_i^2\gg1.
\]
Thus \(\mathcal A_\sigma^{\pm1}=O(1)\), \(1\le|\mathrm N\det U|\ll1\), \(|\mathrm N\det M|=|\mathrm N\det U|^6\ll1\). The descending eigenvalues \(\lambda_1,\ldots,\lambda_4\) of \(M^{(1)}\) are the squared singular values of \((\det U^{(1)})W_1\mathcal A_1^{-1}D_H^{-1}\). Multiplication on the right by an invertible \(T\) scales each singular value by a factor between \(\|T^{-1}\|^{-1}\) and \(\|T\|\), by min-max on subspaces. Hence
\[
 \lambda_2/\lambda_1\ll N^{-2\eta}(H_1/H_4)^2\le N^{-3\eta/2},\qquad
 \lambda_4/\lambda_3\ll (B^2/e)^2(H_1/H_4)^2\le N^{-4/5+9\eta/2}.
 \tag{1}
\]
Also
\[
 \lambda_2(M^{(1)})\lambda_2(M^{(2)})
 \gg |\mathrm N\det U|^2(R_1R_2e)^2H_1^{-4}\gg N^{1/5-2\eta}.
 \tag{2}
\]
Put \(H=N^{\delta\eta}\), \(K_0=H^{281}\). Assume all retained leading heights are at most \(H\). In the first alternative of the projection assertion take integral symmetric matrices \(P,T\) spanning the leading pencil, of sizes at most \(K_0\) for large \(N\). Their order-two minors on \(aP+bT\) are binary quadratics of size \(O(K_0^2)\). If they have no common projective zero, two bounded integral combinations have nonzero resultant: fix a nonzero first combination and avoid its at most two roots in the second. The resultant has absolute value \(\gg K_0^{-8}\) at the first place by its conjugate bound. For real \((a,b)\) with \(\max(|a|,|b|)=1\), dehomogenize the larger parameter. The Sylvester adjugate expresses the resultant as the sum of the two quadratics times linear polynomials of sizes \(O(K_0^6)\). The largest absolute minor is therefore \(\gg K_0^{-14}\). In the direction of \(M^{(1)}\) all minors are \(O(K_0^2\lambda_2/\lambda_1)\) by the exterior square, contradicting (1).

Otherwise there is a unique rank-one direction since two rank-one matrices cannot span a nonsingular matrix. It is \(K\)-rational. There are integral coordinates \(a,b\) for it of size \(O(K_0^2)\): for a finite root \(\rho\in K\) of a nonzero minor \(c_2X^2+c_1X+c_0\), \(c_2\ne0\), take \((c_2\rho,c_2)\), integral with the indicated bounds by the quadratic equation for \(c_2\rho\). Linear or infinite roots have the same bound. Put \(D=aP+bT\), choose \(P'\) from \(P,T\) independent of \(D\), and take a nonzero row \(L\) of \(D\); \(\|L\|_*\ll K_0^3\). The restriction of \(P'\) to \(\ker L\) is definite up to sign since \(M=\alpha D+\beta P'\) is definite. Its absolute eigenvalues at the first place in an orthonormal frame satisfy \(K_0^{-41}\ll |\lambda(P'|_{\ker L})|\ll K_0\). Indeed in the basis \(k_j=L_i e_j-L_j e_i\), \(L_i\ne0\), its integral matrix has size \(O(K_0^7)\) at both places. Its nonzero determinant is \(\gg K_0^{-21}\) at the first place. Its least absolute eigenvalue is \(\gg K_0^{-35}\); the basis matrix has norm \(O(K_0^3)\).

In an orthonormal frame along \(L\) and its kernel, the lower block of \(M^{(1)}\) thus has eigenvalues between \(c|\beta|K_0^{-41}\) and \(O(|\beta|K_0)\), with coefficients at the first place. Interlacing gives \(\lambda_2\gg|\beta|K_0^{-41}\), \(\lambda_3\ll|\beta|K_0\). The off-diagonal block has norm \(O(|\beta|K_0)\). Since \(90\cdot281\delta<3/2\), (1) gives \(\lambda_2/\lambda_1=o(K_0^{-90})\); hence the upper diagonal entry is \(\lambda_1+O(|\beta|K_0)\) by subtracting the remaining blocks. Eliminating the off-diagonal block uses a bounded triangular congruence with bounded inverse and changes the lower block by \(O(\beta^2 K_0^2/\lambda_1)=o(|\beta|K_0^{-41})\). Therefore \(\lambda_4/\lambda_3\gg K_0^{-42}\), contradicting (1).

In the double conic alternative form \(V=(e_i,(k_j)_{j\ne i})\), with entries of size at most \(K_0\). Its inverses have both-place size \(O(K_0^7)\) by the conjugate bound on its nonzero determinant. The lower three-by-three block of \(V^TMV\) is \(sT\) with \(T\) a primitive integral symmetric matrix of size \(O(K_0)\) and \(s\in A\) by primitivity. To pass from polynomial to matrix coefficients clear the factor two, divide by content and balance units. Every summand of the four-by-four determinant contains at least two entries of this lower block. Thus
\[
 s^2\mid(\det V)^2\det M,\qquad |\mathrm Ns|\ll K_0^8.
\]
At either place the largest eigenvalue on the three-space \(\ker L\) is at least \(\lambda_2(M^\sigma)\) by interlacing. The least singular value of its chosen basis is \(\gg K_0^{-7}\). Consequently \(|s^\sigma|\gg K_0^{-15}\lambda_2(M^\sigma)\). By (2),
\[
    |\mathrm Ns|\gg K_0^{-30}N^{1/5-2\eta},
\]
contradicting the upper bound since \(38\cdot281\,\delta\eta<1/5-2\eta\). \(\square\)
