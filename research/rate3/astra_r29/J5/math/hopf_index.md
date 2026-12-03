[PROVED] Put \(K=\mathbb Q(\sqrt2)\), \(O=\mathbb Z[\sqrt2]\), \(N=2^j\), \(a=3/8\), \(h=1/8\), \(e=N^{-a}\). Let \(z=2w\in O^4\) be signed doubled numerators of Appendix E with \(z\cdot z=s=4n_j\), \(R_\pm=\sqrt{s^\pm}\asymp N^{1/4}\). Write \(J_0z=z\mathbf k\), so that \(J_0^2=-1\). Let \(\Pi\) be a \(J_0\)-invariant real two-plane, \(P\) any subset of the distinct numerators with \(|P_{\Pi^\perp}z^+|\le C R_+ e\), and
\[
 L(P)=\sum_{x,y\in P}\left(O(x-y)+O J_0(x-y)\right)\ \subset O^4 .
\]
For \(0\le\delta\le 1/16\),
\[
 |P|\ge N^{3/8-\delta}
 \quad\Longrightarrow\quad
 \operatorname{rank}_O L(P)=4,\qquad
 [O^4:L(P)]\le N^{1/11+32\delta/11+o(1)}.                         \tag{1}
\]
More generally take a full rank \(J_0\)-invariant \(O\)-sublattice \(\Lambda\) with \(P\subset z_*+\Lambda\), \(I=[O^4:\Lambda]=N^\kappa\). For fixed \(0<\eta<a/2\), \(\kappa\ge 8\eta/3+\epsilon_0\), \(\epsilon_0>0\),
\[
 |P|\le N^{a-\eta+[h+3\eta-\kappa]_+/4+o(1)}.                      \tag{2}
\]
In particular at \(I\ge N^{1/11+\gamma}\), \(\gamma>0\) fixed,
\[
 |P|\le N^{3/8-\min(\gamma/4,\,3/88)+o(1)}.                       \tag{3}
\]

*Proof.* For a rank \(d\) module \(M\) in a \(K\)-subspace of \(K^4\) write \(D(M)\) for the product of the Euclidean \(d\)-volumes of an \(O\)-basis in the two embeddings. Its Minkowski covolume is \(8^{d/2}D(M)\), by the determinant of the embedding matrix on \(1,\sqrt2\). Unit changes of basis have absolute norm one. The ring \(O\) is a PID by the norm-Euclidean division of F3. Taking the dot-product dual in the span gives \(D(M^\vee)=1/D(M)\) by inverse transpose in orthonormal frames. If \(n\in M^\vee\) is primitive, take a basis of \(M\cap n^\perp\) and append \(b\in M\) with \(n\cdot b=1\). Expansion along the real unit normals gives
\[
 D(M\cap n^\perp)=D(M)|n^+||n^-|.                                 \tag{4}
\]
If the \(K\)-span of \(L(P)\) is proper, its dimension is zero or two, by \(J_0^2=-1\) and \(\mathbf i\notin K\), where \(\mathbf i^2=-1\). Then E5 gives \(|P|\le N^{o(1)}\). Otherwise four independent differences or \(J_0\)-images of differences have lengths \(O(R_\pm)\). Consequently \(I\le [O^4:L(P)]\ll N^2\) whenever \(\Lambda\) contains \(L(P)\). In this case \(I O^4\subset\Lambda\subset O^4\), \(O^4\subset\Lambda^\vee\subset I^{-1}O^4\). Thus bounded real widths of exponent \(O(1)\) on these lattices allow common denominators and two-place heights \(N^{O(1)}\).

Partition the phase circle in \(\Pi\) into consecutive intervals of comparable length \(B=eN^\eta\). Each packet has first-place coordinate widths \(O(R_+ B^2,R_+ B,R_+e,R_+e)\) in the radial, tangent and normal directions at its midpoint, by \(q=z^+/R_+\), \(|q_\perp|\ll e\), \(|q_\Pi|=\sqrt{1-|q_\perp|^2}\). The second-place widths are \(O(R_-)\). Write \(T=h+3\eta-\kappa\).

In a packet of full affine rank let \(z_0\) be one of its points, \(U\) an \(O\)-basis matrix of \(\Lambda\), \(Y=U^{-1}(z-z_0)\in O^4\), \(F(Y)=|z_0+UY|_{\rm alg}^2-s\), where \(|z|_{\rm alg}^2=z\cdot z\). Let \(g\) generate the coefficient ideal of \(F\), \(F_0=F/g\). Every entry of \(2U^{\mathsf T}U\) belongs to \(gO\), whence
\[
 |\mathrm N g|^4\le 2^8 I^2.                                      \tag{5}
\]
In \(A_d=O[Y]_{\le d}\) the submodule \(F_0 A_{d-2}\) is saturated: reduction of \(\varpi C=F_0 E\) modulo any prime element \(\varpi\) forces \(E\equiv0\bmod\varpi\). Lift a basis of the free quotient and append the products \(F_0 Y^\alpha,\ |\alpha|\le d-2\); the resulting basis of \(A_d\) is unimodular. At each real place use orthonormal coordinates \(X\) for \(z\) translated at a point of its sphere (the phase midpoint at \(+\)). The physical shell polynomial \(F_X\) is monic in \(X_2^2\), with \(X_2\) tangent at \(+\). Use the quotient monomials of total degree \(\le d\) with \(X_2\)-degree at most one, completed by \(F_X X^\alpha\), \(|\alpha|\le d-2\), a basis of determinant of modulus one by monic division.

Write
\[
 A=\binom{d+2}{3},\quad
 H=\binom{d+4}{5}-\binom{d+2}{5}=(d+1)A/2,\quad
 M=\binom{d+2}{4},\quad M/H=(d-1)/(2(d+1)).
\]
Affine substitution with linear part \(S\) on four variables of degree \(\le d\) has determinant \((\det S)^{\binom{d+4}5}\), by summing exponents for diagonal matrices, unitriangularity for shears and translations, and multiplicativity. At each place substitution from \(Y\) to the \(X\) chart uses linear part \(U^{-1}\) composed with an orthogonal matrix. On the ideal part the multiplier \(1/g\) occurs \(M\) times. Dividing the full determinant by the ideal-block determinant gives for a full square evaluation minor on the integral quotient basis
\[
 |\mathrm N\Delta|= I^{-H}|\mathrm N g|^M
      |\det\operatorname{ev}_{+}(X^\alpha)|\,|\det\operatorname{ev}_{-}(X^\alpha)|
 \ll_d I^{-3H/4}(R_+R_-)^{3H+A} B^{2H+A} e^{2H}.
\]
Here the four exponent sums on the physical quotient monomials are \(H,A,H,H\), by summing the simplices with \(X_2\)-degrees zero and one. Thus the upper exponent in \(N\) is
\[
 (2\eta-3\kappa/4)H+(h+\eta)A.
\]
For \(\kappa\ge 8\eta/3+\epsilon_0\) take a sufficiently large fixed \(d\). The integral determinant vanishes. There is a degree-\(\le d\) polynomial vanishing throughout the packet and nonzero modulo the shell, including when there are fewer points than columns.

Scale the two real components of \(\Lambda^\vee\) by the respective packet widths in the indicated frames. Its covolume is \(\asymp N^T\). For its successive Euclidean minima \(b_i\), dividing coordinates in an adapted orthonormal flag by \(b_i\) gives minimum at least one (use the last nonzero coordinate in the flag); packing a half-unit ball gives \(\prod_{i=1}^8 b_i\ll N^T\). Select \(K\)-independent forms of lengths \(\le b_1,b_3,b_5,b_7\) since each \(K\)-dimension contributes at most two real dimensions. Each selected form has some nonzero integral value on a difference; the absolute norm lower bound gives length \(\gg1\). In their integral value coordinates on \(z-z_0\) the packet has two-place widths \(O(N^{t_i/2})\) with \(t_1\ge t_2\ge t_3\ge t_4\ge0\), \(\sum_i t_i\le T+O(1/\log N)\). The forms and inverse have polynomial heights by the inverse widths, the denominator bound and Cramer's rule. The transformed shell is a smooth projective quadric with affine quadratic part definite at each real place. Plane occupancy remains \(N^{o(1)}\) by E5. The degree-\(\le d\) proper cut persists in the new coordinates; a kernel vector of polynomial heights exists by maximal minors on a monic quotient basis after division by a nonzero square coefficient of the transformed shell (the fixed-degree denominators have polynomial heights). By checked S4al in the box form of G1, 01_packets (4), at most \(O_d(1)\) hyperplanes plus \(N^{[T]_+/4+o(1)}\) other points suffice per packet. In lower affine rank use one hyperplane.

It remains to sum arbitrary \(O_d(1)\) chosen hyperplanes per packet on the coset. Set \(P_0=[T]_+/4\). A section of positive cardinality exponent spans its hyperplane by E5. Normalize its primitive normal \(n\) in \(\Lambda^\vee\), so \(n\cdot\Lambda=O\), and put \(|n^+||n^-|=N^y\). The height exponent \(y\) is bounded: three independent differences give a normal of polynomial height in \(O^4\subset\Lambda^\vee\), division to primitive does not increase its two-place product, and \(In\in O^4\). Unit balance gives \(|n^\pm|\asymp N^{y/2}\).

On the first unit sphere write \(\nu\cdot q=c\ge0\), \(\nu=\pm n^+/|n^+|\), \(r=R_+\sqrt{1-c^2}=R_+N^{-g}\). Radius zero costs one. If \(g\ge 1/2\) then \(|z_i^+-z_j^+|\ll R_-^{-1}\), and norm spacing in each of four coordinates costs \(O(1)\). With \(\alpha=|P_\Pi\nu|\), split each packet at the extrema of \(\alpha\cos(\theta-\theta_n)\), where \(\theta_n=\arg P_\Pi\nu\) for \(\alpha>0\) (arbitrary otherwise). For a piece of phase diameter \(\ell\), put \(N^u=\max(1,\ell/e)\). Discard pieces with sizes \(\le N^{P_0+\varepsilon}\), contributing \(\ll_d N^{a-\eta+P_0+\varepsilon}\) in all, for fixed \(\varepsilon>0\). For the remaining pieces write size \(N^p\), \(p>P_0+\varepsilon\). Bin the bounded exponents in mesh \((\log N)^{-1/2}\), absorbing all bin errors into \(o(1)\).

Differences in a piece have lengths \(O(R_+ eN^u)\) at \(+\), and components perpendicular to the core tangent \(O(R_+ e)\), since \(2\eta<a\). In its three-dimensional hyperplane the section-radial component from a chosen base point is \(O((R_+ eN^u)^2/r)\) by the section sphere equation. Choose the second axis along the projected core tangent in the section tangent plane (any axis there if it vanishes). The remaining width is \(O(R_+e)\). For \(g\ge a\) all three widths are also \(O(r)\). The difference lattice is contained in \(M_0=\Lambda\cap n^\perp\), \(D(M_0)=N^{\kappa+y}\) by (4). Scale its dual by those three first-place widths and by \(R_-\) at the conjugate place. The product of its six widths divided by \(D(M_0)\) equals, up to constants, \(N^{g+3u-\kappa-y}\), or \(N^{3/2-3g-\kappa-y}\) using \(r,r,r\). A shortest nonzero form has squared length \(\ll\) this covolume to the \(1/3\) power, by ball packing. Its values on the differences are integral and have \(O(1+\text{squared length})\) possibilities by norm spacing. Each level cuts to a two-plane and costs \(N^{o(1)}\) by E5. Since \(p>\varepsilon\),
\[
 y+\kappa\le g+3(u-p)+o(1),\qquad
 y+\kappa\le 3/2-3g-3p+o(1).                                      \tag{6}
\]

For \(r\le R_+/2\), \(|q-\nu|\ll N^{-g}\), \(\alpha\gg1\), \(|P_{\Pi^\perp}\nu|\ll N^{-\min(g,a)}\). Resolving \(\nu\cdot q=c\) parallel and perpendicular to \(\Pi\) gives
\[
 |\alpha\cos(\theta-\theta_n)-c|\ll e(N^{-g}+e),\qquad
 |\theta-\theta_n|\ll N^{-g}\pmod{2\pi}.
\]
For \(g\le a\) and \(\ell>e\), monotonicity gives a cosine increment \(\gg\ell^2\), hence \(g+2u\le a+o(1)\); by the mean value theorem and the Lipschitz bound for sine, \(|\sin(\theta-\theta_n)|\ll eN^{-g}/\ell+\ell\ll N^{-g-u}\). For \(\ell\le e\) use the second displayed bound. The number of pieces per normal direction in the bin, allowing all offsets, is \(\le N^{b+o(1)}\) with
\[
 b=[a-g-u-\eta]_+,\qquad g+b\le a-2u+o(1),\qquad
 2g-a+b\le a-4u+o(1).                                               \tag{7}
\]
Indeed only \(O_d(1)\) pieces are selected in each packet. For \(g\ge a\) the number is \(O_d(1)\).

For \(r>R_+/2\) one has \(g=o(1)\), \(|\alpha\cos(\theta-\theta_n)-c|\ll e\). Set \(m=\min(u,-\log_N\alpha)\), with \(m=u\) for \(\alpha=0\). The number of pieces per normal direction is \(\le N^{b+o(1)}\), \(b=a-\eta-u+m\). For \(m=u\) this is the packet count. For \(m<u\) the monotone increment gives \(\ell^2\ll e/\alpha\), and \(|\sin(\theta-\theta_n)|\ll e/(\alpha\ell)+\ell\ll N^{m-u}\); dividing the arc length by \(B\) gives the claim since \(2\eta<a\).

In a small-section bin the balanced normals are in a two-place body with radii \(N^{y/2+o(1)}\) except for the two directions in \(\Pi^\perp\) at \(+\), reduced by \(N^{-\min(a,g)}\). In a large-section bin the two reduced directions are in \(\Pi\), with factor \(N^{-m}\). Use rotationally invariant balls in each pair. Let \(V\) be the \(K\)-span of body points of \(\Lambda^\vee\). The body and \(\Lambda^\vee\) are \(J_0\)-invariant, so \(\dim V\) is two or four in a nonempty bin. For \(d'=\dim V\), take \(d'\) independent body vectors and their \(\sqrt2\) multiples. The resulting sublattice tiles its real span with fundamental cells contained in a constant body dilation. Counting these cells on each coset in \(\Lambda^\vee\cap V\) bounds the number of sampled directions by the sectional volume in a constant dilation divided by \(\operatorname{covol}(\Lambda^\vee\cap V)\), up to constants. Thus the number exponent is at most \(4y-2\min(a,g)+\kappa\) (small, rank four), \(4y-2m+\kappa\) (large, rank four), or \(2y-X\) (rank two), where \(N^X=D(\Lambda^\vee\cap V)\).

In rank two the module \(\Lambda^\vee\cap V\) is saturated, hence extends by a complement to \(\Lambda^\vee\). All its integral linear functionals extend to integral functionals on \(\Lambda^\vee\); their representing vectors in \(V\) are exactly \(P_V\Lambda\), with \(P_V\) the \(K\)-orthogonal projection. Hence \(D(P_V\Lambda)=N^{-X}\), \(n\cdot P_V\Lambda=O\). By (4) the line module \(P_V\Lambda\cap n^\perp\) has an \(O\)-generator of product of lengths \(N^{y-X}\). Projected sample differences lie on this line, and projection fibres have dimension two. At the conjugate place the projected diameter is \(O(R_-)\). At \(+\) it is \(O(R_+ e N^u)\) in a small section and also \(O(r)\). In a large section it is \(O(R_+e N^{u-m})\): \(V^+\) has orthonormal basis \(\nu,J_0\nu\) and projection to \(V^+\) scales lengths in \(\Pi\) by \(\alpha\). Norm spacing on the generator coefficients and E5 on each fibre give, respectively,
\[
 \begin{array}{ll}
 p\le h+u+X-y+o(1),\quad p\le 1/2-g+X-y+o(1)& (r\le R_+/2),\\
 p\le h+u-m+X-y+o(1)& (r>R_+/2).
 \end{array}                                                        \tag{8}
\]
In (7)–(8) the nonzero size exponent permits removing the additive \(O(1)\) from the spacing bound.

Let \(E\) denote the mass exponent of the bin. For a small section with \(g\le a\), multiplying the direction, packet and size bounds gives in ranks two and four respectively, by (6)–(8),
\[
 \begin{aligned}
 E&\le b+g+h+4u-3p-\kappa+o(1)
    \le a+h+2\eta-3p-\kappa+o(1),\\
 E&\le b+2g+12u-11p-3\kappa+o(1)
    \le a+3h+8\eta-11p-3\kappa+o(1).
 \end{aligned}                                                      \tag{9}
\]
Here \(a=3h\). At \(g\ge a\), (6) and (8) give respectively \(E\le 2-4g-3p-\kappa+o(1)\) and \(E\le 6-12g-2a-11p-3\kappa+o(1)\), also bounded by the right sides of (9). For large sections the two bounds before simplification are
\[
 E\le p+b+h+4(u-p)-m-\kappa+o(1),\qquad
 E\le p+b+12(u-p)-2m-3\kappa+o(1).
\]
Substitute \(b=a-\eta-u+m\), \(u\le\eta+o(1)\), \(2\eta<a=3h\); again (9) holds. In (9), \(4P_0\ge h+3\eta-\kappa\) and \(p\ge P_0\) give \(E\le a-\eta+P_0+o(1)\) in both ranks. Sum the bins, restore the discarded pieces and let \(\varepsilon\downarrow0\) after the uniform limsup. Summation of the nonhyperplane contribution over \(O(N^{a-\eta})\) packets proves (2).

For (1) take \(\Lambda=L(P)\) in full rank and set
\[
 \kappa_\delta=1/11+32\delta/11,\qquad
 \eta_\delta=3\kappa_\delta/8=3/88+12\delta/11
             =h+4\delta-\kappa_\delta .
\]
Then \(\delta<\eta_\delta<a/2\). At \(\kappa\ge\kappa_\delta+\gamma\), (2) has exponent at most \(a-\delta-\min(\gamma/4,\eta_\delta-\delta)+o(1)\), contrary to the hypothesis of (1). Taking \(\delta=0\) in this exponent without the richness hypothesis gives (3). \(\square\)
