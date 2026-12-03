[PROVED] Let \(K=\mathbb Q(\sqrt2)\), \(O=\mathbb Z[\sqrt2]\), \(N=2^t\), \(s=4n_t\), \(Q=X\cdot X-s\), and \(Z\subset Z_J\) in the notation of (1) of `sections.md`, in doubled coordinates. Put
\[
 a=3/8,\quad 0<\eta<a,\quad \lambda=N^{-a+\eta},\quad e=N^{-a},
 \qquad \sigma=1/8+3\eta .
\]
Suppose \(Z\) lies in one residue class modulo an odd ideal \(\mathfrak a\subset O\), \(A_0=|O/\mathfrak a|\). For five points \(z_0,\ldots,z_4\in Z\), put \(\Delta=\det(z_i-z_0)_{1\le i\le4}\). Then
\[
 \Delta\in\mathfrak a^5,\qquad |\operatorname N\Delta|\ll N^\sigma.                       \tag{1}
\]
For \(G\in O[X]\) vanishing on \(Z\), set
\[
 \mathfrak b(z)=\mathfrak a+\big(z_i\partial_jG(z)-z_j\partial_iG(z):1\le i<j\le4\big).
\]
If \(Z\) has affine rank four, then
\[
 \min_{z\in Z}|O/\mathfrak b(z)|\gg A_0^6 N^{-\sigma}.                                \tag{2}
\]
If all but at most one point of the entire packet belong to \(Z\), then for fixed \(\epsilon>0\) either of the conditions
\[
 A_0\ge N^{\sigma/5+\epsilon},\qquad
 \exists\,G\in O[X],\ z\in Z:\quad G|_Z=0,\quad
 A_0^6/|O/\mathfrak b(z)|\ge N^{\sigma+\epsilon}
\]
gives a nonzero section of degree at most three with order at least two throughout the packet for large \(N\). In particular, common smooth reduction of \(Q=G=0\) with Jacobian rank two at the common residue at every \(\mathfrak p\mid\mathfrak a\) suffices here at \(A_0\ge N^{\sigma/6+\epsilon}\).

*Proof.* In midpoint coordinates at the first embedding the four difference widths are \(O(N^{1/4})(\lambda^2,\lambda,e,e)\) by the sphere equation; at the second they are all \(O(N^{1/4})\). Thus \(|\operatorname N\Delta|\ll N^2\lambda^3e^2\). Locally at \(\mathfrak p^k\Vert\mathfrak a\), choose a uniformizer \(\pi\) and write \(z_i-z_0=\pi^k u_i\). Some coordinate of \(z_0\) is a unit since \(s\) is a unit at every odd prime. For each \(u_i\),
\[
 2z_0\cdot u_i=-\pi^k u_i\cdot u_i,\qquad \nabla G(z_0)\cdot u_i\equiv0\pmod{\pi^k}.
\]
The first row functional is primitive. In a local unimodular basis making it the first coordinate, the other three coefficients of the second row generate the ideal of two-row minors of the two functionals. If \(b=v_{\mathfrak p}(\mathfrak b(z_0))\), the constraints on the \(u_i\) give one coordinate divisible by \(\pi^k\) and, after eliminating the first coordinate from the second functional, another divisible by \(\pi^{k-b}\) when \(b<k\). Hence \(v_{\mathfrak p}(\Delta)\ge 5k+(k-b)\); the first constraint alone gives \(5k\). In full rank, differences from any prescribed \(z_0\in Z\) span \(K^4\), so select four with \(\Delta\ne0\). Multiplying over \(\mathfrak p\mid\mathfrak a\) proves (1),(2). In the last assertion (1) or (2) puts the class on a \(K\)-hyperplane \(L=0\); rank two modulo every indicated prime gives \(\mathfrak b(z)=O\). At a remaining point \(P\) use \(F=L^2(P\cdot X-s)\), since \(P\cdot X-s=-|X-P|^2/2\) on \(Q\). Without an exception take \(F=L^2\). \(\square\)

[PROVED] With the same notation, put \(A_0=N^{\kappa+o(1)}\). In affine rank four, let \(r_2\) be the rank of the evaluation on \(Z\) of \(V_2=K[X]_{\le2}/KQ\). Then
\[
\begin{array}{rl}
 28\kappa>1/2+16\eta &\Longrightarrow r_2\le13,\\[2pt]
 24\kappa>1/2+16\eta-1+\max\{4(a-\eta),2a\}
       &\Longrightarrow r_2\le12 .
\end{array}                                                                         \tag{3}
\]
In particular, two independent quadratic sections occur strictly below the affine-determinant threshold in (1) throughout
\[
 \tfrac16<\eta<\tfrac7{32},\qquad
 \kappa_2(\eta)<\kappa<\sigma/5,\qquad
 \kappa_2(\eta)=
 \begin{cases}(1+12\eta)/24,&\eta\le3/16,\\(1/4+16\eta)/24,&\eta\ge3/16.\end{cases}
\]
At \(\eta=3/16\) one may take \(\kappa=131/960\). Every integral polynomial vanishing on such a full-rank class then satisfies \(|O/\mathfrak b(z)|\gg N^{21/160+o(1)}\) throughout it.

*Proof.* A basis in degree at most two has 5 affine columns and 9 homogeneous quadratic monomials, omitting one square by monic division. If \(r_2\ge l\), \(l=13,14\), the independent affine columns extend to \(l\) independent columns in this basis, with a nonzero minor on \(l\) rows. The sum of their degrees is \(2l-6\). At \(+\) scale to the unit sphere and use radial displacement \(r\), phase coordinate \(v\) and normal coordinates \(y_1,y_2\). Substitute and eliminate \(v^2=-2r-r^2-|y|^2\) to obtain bounded coefficients in the basis with phase exponent at most one. Its fourteen monomials have width weights (the factor for weight \(w\) is \(N^{-w}\))
\[
 w(r)=2(a-\eta),\quad w(v)=a-\eta,\quad w(y_j)=a,\qquad
 \sum_{\nu} w(X^\nu)=16(a-\eta)+12a,\quad
 w_{\max}=\max\{4(a-\eta),2a\}.
\]
Every nonzero exterior product uses distinct monomials. At \(-\) all unit monomials are bounded. The absolute norm of the minor is therefore \(\ll N^{1/2+16\eta}\) for \(l=14\), and \(\ll N^{1/2+16\eta-1+w_{\max}}\) for \(l=13\), after restoring the two radii to the column degrees.

At \(\mathfrak p^k\Vert\mathfrak a\), choose integral linear coordinates \((U,T_1,T_2,T_3)\) in the differences \(X-z_0\), with \(U=z_0\cdot(X-z_0)\) and the \(T_j\) spanning a complement over \(O_{\mathfrak p}\) (localized or completed). Modulo \(\mathfrak p\), the tangent form of the quadratic part is nondegenerate on \(z_0^\perp\) since \(z_0\cdot z_0=s\) is a unit. In odd characteristic some tangent vector has nonzero quadratic value by polarization. Choose the dual coordinate frame using a lift of this vector as the \(T_1\) direction, so the \(T_1^2\) coefficient in \(Q\) is a unit. Eliminate \(T_1^2\) integrally. Now \(U=-|X-z_0|^2/2\) on \(Q\); its values belong to \(\mathfrak p^{2k}\), while \(T_j\in\mathfrak p^k\) at the points. The valuations of the fourteen columns divided by \(k\) are bounded below, in the adapted monomial basis, by the multiset
\[
 0,1,1,1,2,2,2,2,2,2,3,3,3,4 .
\]
The original columns are integral combinations of these. Thus the norm of a nonzero minor is \(\ge A_0^{28}\) at \(l=14\), and \(\ge A_0^{24}\) at \(l=13\), using the thirteen smallest weights in the latter case. This proves (3). The comparison of \(\kappa_2\) with \(\sigma/5\) gives the stated interval. At the specified parameters \(\sigma=11/16\) and \(6(131/960)-11/16=21/160\); apply (2). \(\square\)

[PROVED] In the second range of (3), a class \(Z\subset Z_J\) lies on at most one affine hyperplane together with curves of bounded total degree on the shell. In particular, the sum of the cardinalities in any choice of \(N^{o(1)}\) such classes per packet over the full phase partition at \(\eta=3/16,\ \kappa=131/960\) is at most \(N^{3/8-9/320+o(1)}\), counting each class once per packet.

*Proof.* In rank at most three take a containing hyperplane. Otherwise homogenize two independent quadratic sections from (3). In the factorial homogeneous cone ring of the smooth projective quadric (S4al), a common prime divisor has generator degree at most one by independence. At most one occurs, and its normalized equation descends to \(K\) by uniqueness. After its removal the residual sections meet in a proper intersection of degree at most eight; a unit residual leaves an empty intersection. Thus only the hyperplane and bounded-degree curves are needed. In the integral linear-form coordinates of the packet the two-place exponents satisfy \(t_1\ge t_2\ge t_3\ge t_4\ge0\), \(\sum t_i\le\sigma+O(1/\log N)\), by the successive minima proof of G1, 01_packets (2), using the four widths of (1) independently of its degree window. For any proper affine curve contributions S4al (A4) with E5 gives \(N^{t_2/4+o(1)}\le N^{\sigma/8+o(1)}\) per class. The coordinates may be taken for the entire packet when it has full rank. A deficient packet is counted by its containing hyperplane, with the prescribed subpower multiplicity. Thus the curve sum has exponent at most \(3/8-(5\eta/8-1/64)\); use (7) of `sections.md` for the hyperplane sum. At \(\eta=3/16\) the two savings are \(13/128\) and \(9/320\). \(\square\)

[PROVED] For degree \(d\ge2\) let \(h=\dim V_d\), \(I=\binom{d+2}3\), \(L=(d+1)I/2\). Consider a square determinant on \(V_d\) with complete intrinsic jet blocks of orders \(<m_i\) at sites of the common class in (1). Put
\[
 \mu_i=\binom{m_i+2}3,\quad h=\sum_i\mu_i,\quad W=\sum_i\binom{m_i+2}4 .
\]
There are integral jets for which the column-width upper exponent minus the common-class divisibility exponent, omitting a nonnegative content term, is
\[
 B(\kappa)=\eta(d+2)I+I/8+(1/8-\eta)W-\kappa(dh-3W).                              \tag{4}
\]
For \(0\le\kappa\le\sigma/5\) and every block satisfying \(m_i>d/2\),
\[
 B(\kappa)\ge
 \frac{3(d-1)h(1+4\eta)}{40(2d+3)}>0.                                               \tag{5}
\]
Thus the two comparisons in (4) do not force this determinant to vanish in the full-affine-rank range. Formula (5) concerns square systems made of complete blocks of these sizes.

*Proof.* At a site \(z=gp\) with \(\sum Op_i=O\) choose a unimodular matrix \([C,u]\) with \(p^t C=0,\ p^tu=1\). Such a basis exists since \(O\) is a principal ideal domain. Take the coefficients of orders \(<m_i\) after substituting
\[
 X=z+2g(CT+uH),\qquad H=-|CT+uH|^2\in(T)^2 O[[T_1,T_2,T_3]] .
\]
Solving by homogeneous degree gives integral coefficients, the shell equation, and an invertible tangent parametrization over \(K\). At each odd \(\mathfrak p\mid\mathfrak a\), \(g\) is a unit. Fix a site \(z_0\) of the class and use the basis in the coordinates \((U,T'_1,T'_2,T'_3)\) of the proof of (3), eliminating \((T'_1)^2\), now in total degree \(\le d\). The weights are two on \(U\) and one on each \(T'_j\). Around any site \(z\) the constant term of \(U\) has valuation at least \(2k\); its linear coefficients have valuation at least \(k\), since \(z_0\equiv z\bmod\mathfrak p^k\) and \(z^t C=0\). The constant terms of \(T'_j\) have valuation at least \(k\). All higher coefficients are integral. For each monomial of weight \(w\), a Taylor coefficient of order \(j\) consequently has valuation at least \(k(w-j)\), by multiplication. In the basis truncating one tangent exponent at one, its exponent sum is \(I\); each other variable has sum \(L\), by counting the two three-variable simplices. The sum of the weights is \(4L+I=dh\). Integral change from the original monic basis and summation of the row orders gives valuation at least \(k(dh-3W)\).

At the real places put \(R_\pm=\sqrt{s^\pm}\asymp N^{1/4}\). Scaling the ordinary monomials to unit coordinates costs \((R_+R_-)^{3L+I}\) in the product determinant. At \(+\) rotate and translate to midpoint coordinates \((r,v,y)\) as in (3), and take the monic basis eliminating \(v^2\). The transition matrices on the unit sphere are bounded for fixed \(d\). Extract the factor \(\lambda^{2L+I} e^{2L}\); the residual columns have bounded jets in the chart \((v/\lambda,y/e)\), since
\[
 r=-\frac{v^2+|y|^2}{1+\sqrt{1-v^2-|y|^2}} .
\]
At \(-\) use orthogonal tangent charts on the unit sphere, with bounded jets in fixed orders. Substituting a chart with linear Jacobian \(J\) transforms its complete block by a triangular matrix in the orders, of determinant \((\det J)^{\binom{m_i+2}4}\): on order \(j\) the diagonal block is \(\operatorname{Sym}^j J\), and the sum of one coordinate exponent over \(|\alpha|<m_i\) is \(\binom{m_i+2}4\). The three-volume of \(C^\pm\) is \(|p^\pm|\,|\det[C,u]^\pm|\), by resolving \(u\) along the unit normal. The tangent projection at \(+\) has volume factor \(|1+r|\); at \(-\) it is isometric. Thus the product of the absolute chart Jacobians from the displayed integral parametrization is
\[
 \frac{64|1+r|\,|\operatorname N g|^2}{(R_+R_-)^2\lambda e^2}.
\]
Multiplication over the blocks yields the first three terms of (4) in \(N\)-units, besides the factors \(\prod_i |\operatorname N g_i|^{2\binom{m_i+2}4}\ge1\) and bounded constants. Subtract the proved local exponent.

Since \((x+1)(x+2)(x+3)=6\mu_i\le6h\) at \(x=m_i-1\), one has \(m_i-1<4d/3\): at \(x=4d/3\), \((x+1)(x+2)(x+3)-6h=10d^3/27+5d^2/3+5d/3>0\). Thus \(3W<dh\) by \(4W=\sum\mu_i(m_i-1)\). Using \((d+2)I=(dh+I)/2\),
\[
 B(\kappa)\ge B(\sigma/5)
 =(1+4\eta)\left[\frac I8+\frac15\left(W-\frac{dh}{8}\right)\right].
\]
The block hypothesis gives \(W\ge(d-1)h/8\); substitute \(I/h=d/(2d+3)\). \(\square\)
