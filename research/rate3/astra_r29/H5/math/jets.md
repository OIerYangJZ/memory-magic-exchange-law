[PROVED] Let \(K=\mathbb Q(\sqrt2)\), \(O=\mathbb Z[\sqrt2]\), \(\rho_\pm=\sqrt{n^\pm}\asymp R\asymp N^{1/4}\), \(Q(Z)=Z\cdot Z-n\), \(n\in O\). For \(d\ge2\) fixed put
\[
 h=\tbinom{d+3}{3}+\tbinom{d+2}{3},\qquad
 I=\tbinom{d+2}{3},\quad L=(d+1)I/2,\quad S=3L+I .
\]
Let \(0<A<2\), \(0\le \xi<A\), \(e=R^{-A}\), \(\lambda=R^{-A+\xi}\).
In one orthonormal frame let \(z_i\in Q(O)\) satisfy
\[
 z_i^+/\rho_+=(1+r_i,v_i,y_{i1},y_{i2}),\qquad
 |r_i|\ll \lambda^2,\quad |v_i|\ll\lambda,\quad |y_i|\ll e .
\]
For integers \(M_i\ge1\) take
\[
 \mu_i=\tbinom{M_i+2}{3},\qquad w_i=\tbinom{M_i+2}{4},\qquad
 \sum_i\mu_i=h,\qquad W=\sum_i w_i .
\]
Write \(z_i=g_i p_i\), \(g_i O=\sum_j z_{ij}O\).
There are integral full jet evaluations of orders \(<M_i\) on \(Q\) at \(z_i\) for which the square determinant \(\Delta\) on the degree-\(\le d\) monomial basis satisfies
\[
 |\mathrm N_{K/\mathbb Q}\Delta|
 \ll_d \bigg(\prod_i|\mathrm N g_i|^{2w_i}\bigg)
 R^{E_d(A,\xi,W)},\qquad
 E_d=(6-4A+2\xi)L+(2-A+\xi)I+(3A-4-\xi)W. \tag{1}
\]
The implied constant may depend on the fixed width and radius constants.

*Proof.* The nearest integers to the two rational coefficients of any \(x\in K\) give \(u\in O\) with \(|\mathrm N(x-u)|\le1/2\). Thus \(O\) is norm Euclidean. Suppress \(i\) and complete \(p\cdot u=1\) to an \(O\)-basis \([B,u]\) of \(O^4\) with columns of \(B\) spanning \(\ker p^t\), by the Euclidean algorithm. Use \(T=(T_1,T_2,T_3)\) and
\[
 Z(T)=z+2g(BT+uH(T)),\qquad
 H+ (BT+uH)\cdot(BT+uH)=0,\qquad H\in (T)^2 O[[T]].
\]
Successive homogeneous terms give \(H\) uniquely with integral coefficients. Substitution gives \(Q(Z(T))=0\). The differential \(2gB\) has rank three, so \(T\) gives formal local coordinates over \(K\). The block rows are \([T^\alpha]P(Z(T))\), \(|\alpha|<M\). They are integral on \(O[Z]\).

At either unit sphere use monomials of degree \(\le d\) with second exponent \(\le1\). Monic division gives a basis. Factoring the radius from each column gives the factor \((\rho_+\rho_-)^S\) in the product of the two determinants. Indeed the four sums of exponents are \((L,I,L,L)\), by summing the three-variable simplices of degrees \(d,d-1\).
Rotation and translation to \((r,v,y)\) at \(+\) give a change of basis bounded with bounded inverse, by substitution and monic division using \(v^2=-2r-r^2-|y|^2\). Put \(V=v/\lambda, Y=y/e\). The function
\[
 \frac{r}{\lambda^2}
 =-\frac{V^2+(e/\lambda)^2 |Y|^2}
 {1+\sqrt{1-\lambda^2 V^2-e^2|Y|^2}}
\]
and its derivatives up to order \(\max_i M_i\) are uniformly bounded on fixed bounded sets. After extracting \(\lambda^{2L+I}e^{2L}\) from columns at \(+\), all rows taken in the variables \((V,Y)\) are bounded. At \(-\) take the orthogonal tangent projection at each unit seed as its chart. All corresponding unit monomial jets are bounded.

For a coordinate change with linear part \(C\), substitution on the full Taylor series truncated below order \(M\) is block triangular by order. The diagonal blocks are \(\operatorname{Sym}^k C^t\), \(0\le k<M\). Their product determinant equals \((\det C)^w\), \(w=\sum_{|\alpha|<M}\alpha_1=\binom{M+2}{4}\), first for diagonal matrices, then by triangularization over \(\mathbb C\). The three-volume of \(B^\sigma\) is \(|p^\sigma|\,|\det[B,u]^\sigma|\), since the component of \(u^\sigma\) in the unit normal is \(1/|p^\sigma|\). Projection to \((v,y)\) multiplies the tangent volume at \(+\) by \(|1+r_i|\). Thus the absolute product of the two chart Jacobians from \(T\) to the indicated coordinates is
\[
 J_i=\frac{64\,|\mathrm N g_i|^2 |1+r_i|}
 {(\rho_+\rho_-)^2\lambda e^2}.
\]
Here \(|\mathrm N\det[B,u]|=1\) and \(|p^+||p^-|=\rho_+\rho_-/|\mathrm N g|\).
The product of bounded determinants is multiplied by
\[
 (\rho_+\rho_-)^S\lambda^{2L+I}e^{2L}\prod_i J_i^{w_i}.
\]
This gives (1). Since \(\Delta\in O\), an upper bound \(o(1)\) for its absolute norm gives \(\Delta=0\). \(\square\)

[PROVED] For \(1<A<2\), the comparison \(E_d<0\) in (1), optimized over all full-block patterns and with \(|\mathrm N g_i|\asymp1\), admits exactly
\[
 0\le\xi<\xi_d(A)=2A-3-\frac{A-1}{d+2}. \tag{2}
\]
For \(W>0\), the strict upper endpoint before intersection with \(0\le\xi<A\) is
\[
 \xi_d(A)-
 \frac{W(3A-4-\xi_d(A))}{(d+2)I-W}.
\]
In \(N\)-units with \(a=A/4, \eta=\xi/4\), taking the union over fixed degrees gives \(0\le\eta<2a-3/4\) for \(3/8<a<1/2\) and the empty set for \(5/16<a\le3/8\). An arbitrary content factor in (1) is \(\ge1\).

*Proof.* From \(\mu_i\le h\) and \(\binom{2d+3}{3}>h\) one has \(M_i\le2d\). Hence
\[
 W=\frac14\sum_i(M_i-1)\mu_i
 <dh/2=(d+2)I-I/2 .
\]
Now \(2L+I=(d+2)I\), and
\[
 E_d=((d+2)I-W)(\xi-\xi_d)+(3A-4-\xi_d)W,\qquad
 3A-4-\xi_d=(A-1)(1+1/(d+2))>0 .
\]
The all-simple pattern has \(W=0\). In particular \(E_d(3/2,0,W)=(I+W)/2\). \(\square\)

[PROVED] At \(\xi=0\), allow the normalized nodes at the two real places to vary independently on their real quadrics. For any block pattern in (1) with generically nonsingular full jet evaluation on degree-\(\le d\) sections, the supremum of the product of the two absolute normalized chart determinants after all extractions in (1) is \(\asymp_d1\) as \(R\to\infty\). This assertion concerns archimedean chart determinants on the product of real shells.

*Proof.* Set \(b=e\), \(U=r/b^2\), \(V=v/b\), \(Y=y/b\). The projective quadrics in the scaled coordinates are
\[
 2UX_0+b^2U^2+V^2+Y_1^2+Y_2^2=0 .
\]
Replacing \(X_0\) by \(X_0+b^2U/2\) gives the quadric at \(b=0\). Its quadratic form has signature \((4,1)\), as does the original projective real sphere. The degree-\(\le d\) filtered basis homogenizes to all degree-\(d\) sections modulo the quadric, by monic division. Projective linear equivalence preserves the rank of their full jet evaluation at transported points since local coordinate substitution and multiplication by a local unit are invertible on each truncated local ring. On \(X_0=1\) at \(b=0\), one has \(U=-(V^2+|Y|^2)/2\). The determinant there is a polynomial in the coordinates \((V_i,Y_i)_i\). Generic nonsingularity makes this polynomial nonzero since the affine chart is dense. Thus inside any fixed open bounded packet interior one can choose distinct seeds where the determinant is nonzero. At those fixed \((V_i,Y_i)_i\) the scaled chart functions and all their fixed derivatives converge to the \(b=0\) functions by the square-root formula. The resulting determinants stay bounded away from zero. At the second place choose a fixed nonsingular real configuration, using the same projective equivalence, in charts of bounded size. The bounded invertible basis change and the upper bounds in (1) finish the comparison. \(\square\)

[PROVED] Let \(5/4<A\le3/2\) and \(0<\xi<A\) be fixed. At \(h=h(d)\) distinct sites take the order-zero minor \(\Delta_0\) of a matrix containing all jets of any prescribed positive multiplicities at a set of at least \(h\) sites. On the product of the first-place packet and the second-place sphere, allowing independent real nodes at the two places, there exists \(C>1\) independent of \(d,R\) such that
\[
 \sup|\Delta_{0,+}\Delta_{0,-}|
 \ \ge\ C^{-dh}R^{E_d(A,\xi,0)},\qquad
 E_d(A,\xi,0)\ge\xi(d+2)I\ge \xi dh/2 .                         \tag{3}
\]
Here the real packet includes a fixed positive fraction of each of the widths \(\lambda,e,e\) in local angular coordinates. The supremum in (3) tends to infinity as \(R\to\infty\), uniformly over \(d\ge2\).

*Proof.* In the frame of the packet use stereographic variables \((\lambda V,eY_1,eY_2)\) on a fixed cube \([-b,b]^3\), \(0<b<1/8\), sufficiently small for the prescribed widths. With \(W_0=V^2+(e/\lambda)^2|Y|^2\) and \(D_0=1+\lambda^2W_0\), the unit sphere coordinates are
\[
 (1+r,v,y)=\left(1-\frac{2\lambda^2 W_0}{D_0},
                   \frac{2\lambda V}{D_0},\frac{2eY}{D_0}\right).
\]
Take \(r^i v^j y^\gamma\), \(0\le j\le1,\ i+j+|\gamma|\le d\). Extract \(\lambda^{2i+j}e^{|\gamma|}(-2)^i2^{j+|\gamma|}\) from each column and multiply each row by \(D_0^d\). The resulting column polynomials are
\[
 F_{ij\gamma}=W_0^i V^jY^\gamma
                 (1+\lambda^2W_0)^{d-i-j-|\gamma|},\qquad
 \deg F_{ij\gamma}\le 2d .
\]
The monomials \(V^{2i+j}Y^\gamma\) are distinct. Order their indices by increasing total degree and then by decreasing \(V\)-exponent, breaking ties arbitrarily. The coefficient matrix of \(F_{ij\gamma}\) on these rows is triangular with diagonal one. Indeed its lowest homogeneous term is \(W_0^iV^jY^\gamma\), whose unique term with highest \(V\)-exponent is \(V^{2i+j}Y^\gamma\).

On polynomials of degree \(\le2d\) on \([-b,b]^3\), any monomial coefficient functional is integration against a signed measure of total variation \(\le C_b^d\). To see this, expand in the tensor products of \(T_k(x/b)\), \(0\le k\le2d\), where \(T_k(\cos\theta)=\cos k\theta\). Their expansion coefficients are cosine integrals of total variation \(\le 2^3\) under \(x_\ell=b\cos\theta_\ell,\ 0\le\theta_\ell\le\pi\), by cosine orthogonality with normalized measure. The sum of absolute monomial coefficients of \(T_k(x/b)\) is \(\le(1+2/b)^k\), by \(T_{k+1}=2xT_k-T_{k-1}\) before scaling. The \((2d+1)^3\) terms give the asserted bound.

Multilinear integration of the evaluation determinant against the \(h\) coefficient measures gives the triangular coefficient determinant \(1\). Consequently the supremum of the absolute evaluation determinant of the \(F_{ij\gamma}\) is at least \(C_b^{-dh}\). A nonzero determinant uses distinct nodes. Undoing the row factors costs at most \((1+3b^2)^{dh}\). The extracted powers of two have absolute product \(\ge1\). Orthogonal changes of frame have determinant of absolute value one on the filtered unit-sphere quotient, since the absolute determinant is a continuous homomorphism from the compact group \(O(4)\) into \(\mathbb R_{>0}\). Translation of the first coordinate from \(1+r\) to \(r\) has triangular change of basis with diagonal one. Hence on the first unit sphere the original basis gives supremum at least \(C^{-dh}\lambda^{2L+I}e^{2L}\). On the second sphere take the same construction with \(\lambda=e=1\), obtaining \(C^{-dh}\). Restoring \((\rho_+\rho_-)^S\ge C^{-dh} R^{2S}\) and adjoining any additional distinct nodes proves the first inequality of (3). Finally
\[
 E_d(A,\xi,0)=I\big[(3-2A)d+5-3A+(d+2)\xi\big],\qquad
 (d+2)I=(dh+I)/2 .
\]
Thus the right side of (3) is at least \((R^{\xi/2}/C)^{dh}\). \(\square\)
