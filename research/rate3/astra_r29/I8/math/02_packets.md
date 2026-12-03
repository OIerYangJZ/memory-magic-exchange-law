[PROVED] Let \(K=\mathbb Q(\sqrt2)\), \(O=\mathbb Z[\sqrt2]\). Let \(P\subset O^4\) lie on a nonsingular affine quadric with positive definite quadratic part at both places. Suppose the coordinate diameters at both places are \(\ll N^{t_i/2}\), with \(O(1)\ge t_1\ge t_2=u\ge t_3=v\ge t_4=w\ge0\), and every affine real two-plane contains \(N^{o(1)}\) points. For a union of curves of bounded total degree, in any one residue class modulo \(p^lO^4\), \(p^{2l}=N^{\kappa+o(1)}\), the point exponent is at most
\[
 D_\kappa=\min\{(u-\kappa)_+/4,\ (v-\kappa)_+/2\}.
 \tag{1}
\]
This includes \(\kappa=l=0\). The same bound holds for residues taken before an integral affine coordinate change invertible over \(K\).

*Proof.* Translate by a class member and divide by \(p^l\). The new nonnegative exponents are \((t_i-\kappa)_++o(1)\). An integral change maps one class into one class. It suffices to work at \(\kappa=0\). The \(u/4\) estimate is the checked F3, 02_packets, (2). Components outside the quadric meet it in at most twice their degree by S4al (A1). Distinct geometric curve components have bounded intersection by the same estimate. A component not defined over \(K\) meets the \(K\)-points in its intersection with a distinct conjugate. Planar components satisfy the plane bound. On a remaining geometrically integral \(K\)-curve \(C\), one of \(x_3,x_4\), say \(L\), is nonconstant. Otherwise \(C\) is planar. The degree of the finite function-field extension \(K(C)/K(L)\) is even. Indeed outside finitely many \(L\)-values the geometric fibre has that many distinct affine points, by separability, after removing branch values, poles and images of missing points on the smooth projective model. Choose a real value outside the bounded real range of \(L\) and outside that finite set. Complex conjugation acts there without fixed points. Choose an original coordinate \(Y\notin K(L)\), since the coordinates generate \(K(C)\).

For \(0\le i\le m,\ 0\le j<2\), the columns \(L^iY^j\) are independent on \(C\). After translation by a sampled point put \(H_L\asymp\max(2,N^{v/2})\), \(H_Y\asymp\max(2,N^{t_1/2})\) for bounds at both places. The plane image has bounded degree by projection, and each \(L\)-fibre has bounded cardinality by a proper hyperplane section. Apply the real graph subdivision in the proof of checked F3, 02_packets, (2) to this plane image. Explicitly, normalize \(L,Y\) at the first place by \(H_L,H_Y\). Cut at vertical critical points, square-boundary intersections and zeros of the nonidentically zero numerators of implicit derivatives through order \(h=2(m+1)\). Their numbers are bounded at fixed \(m,\deg C\). Away from cut abscissae the graphs and derivatives have fixed signs through order \(h\), with \(|f^{(j)}|\ll_j r^{-j}\) for \(1\le j<h\) at distance \(r\) from the nearer endpoint, by \(j\)-fold differences toward increasing \(|f^{(j)}|\). Endpoint intervals of normalized length \(H_L^{-3}\) have \(O(1)\) values of \(L\) by integral norm spacing. On \(O(\log N)\) dyadic intervals of length \(O(r)\) the rescaled derivatives through \(h-1\) are bounded. Divided differences on a relative subinterval of length \(\lambda\) give, for a full minor \(\Delta\),
\[
 |N_{K/\mathbb Q}\Delta|
 \ll_{m,\deg C}H_L^{2I}H_Y^{2J}\lambda^M,\qquad
 I=m(m+1),\quad J=m+1,\quad M=\tbinom h2.
\]
Here the other embedding contributes its column bounds. With \(\lambda\) a sufficiently small constant times \((H_L^{2I}H_Y^{2J})^{-1/M}\), integrality forces vanishing. The resulting dependence cuts the curve properly in \(O_{m,\deg C}(1)\) points. Sum the intervals, then let \(m\to\infty\), using \(I/M\to1/2,\ J/M\to0\). \(\square\)

[PROVED] Let \(N=2^t\), \(z=2w_0\in O^4\) for signed shell numerators \(w_0\) in the order of Appendix E, \(Q(z)=z\cdot z-4n_t\), \(R_\pm=2\sqrt{n_t^\pm}\asymp N^{1/4}\). In a tube of first-place normalized transverse radius \(O(N^{-a})\) about any real two-plane, partition phase into intervals \(J\) of lengths \(\asymp B=N^{-a+\eta}\). Put
\[
 b_0=2a-3/4,\quad T=2-5a+3\eta,\quad k_b=\tfrac23(b-b_0)_+,\quad
 Z(b)=2k_b+D_{k_b}.
\]
Use \(t_i\) of the entire interval \(J\) as in 01_phase, with \(O(1/\log N)\) adjustments for constant width factors.
Let \(381/1040\le a<9/20,\ \max(0,b_0)<\eta\le(25a-9)/11,\ \eta<a\). For each sufficiently small fixed \(h>0\), each full affine rank packet has \(O_{a,\eta,h}(1)\) affine hyperplanes off which its count is at most
\[
 N^{\max\{T/4,\ Z(\eta),\ E\}+O(h)+o(1)},\qquad
 E=
 \begin{cases}
  \eta+3(3/8-a)+1/80,& a\le3/8,\\
  0,&a>3/8 .
 \end{cases}
 \tag{2}
\]
A deficient packet needs one hyperplane. The errors and cardinality bounds are uniform in the plane and packet.

*Proof.* The chart at the phase midpoint is \((1-U,X,Y,Z)\) in orthonormal radial, longitudinal and transverse coordinates. At phase length \(O(N^{-a+b})\), \(0\le b<a\), the difference widths are \(O(R_+ N^{-2a+2b}),O(R_+N^{-a+b}),O(R_+N^{-a}),O(R_+N^{-a})\). At the second place they are \(O(R_-)\). For a full-rank packet, take the four integral rows at successive \(K\)-minima as in 01_phase. Their balanced evaluations on differences are \(\ll N^{t_i/2}\) at both places and \(\sum t_i=T+O(1/\log N)\). In a ball of normalized radius \(O(N^{-r})\) take one radial and three tangent axes, giving the same assertions with \(T_r=2-5r\). The integral affine coordinate transform and its inverse have polynomial height after clearing denominators. The shell becomes a nonsingular projective quadric with definite quadratic part at both places. Plane occupancy follows from E5. In particular, fixing the last two scalar coordinates gives at most \(N^{v+w+o(1)}\) points by (H3).

For a proper bounded-degree cut on a geometrically integral bounded-degree surface divisor, (1) bounds the point exponent by \(D_\kappa\) in the parent coordinates, also for every subset of the parent. Here and below the degree bounds are fixed before \(N\) tends to infinity. For every nonlinear divisor the parent count is \(\le N^{T/4+o(1)}\). Indeed the interpolation alternative in checked F3, 08_long_packets, gives a proper curve cut or an integral generator of polynomial height. The estimates of checked F3, 06_surfaces, (1), applied with these four heights, give \((u+w)/2\le T/4+o(1)\) at degree four. For degree \(m\ge6\) they give
\[
 \min\{w+u/4,\ \max((u+v)/\sqrt m,\ (u+v)/(2\sqrt m)+u/4)\}.
\]
Put \(T'=2u+v+w\). Always \(u+2(u+v)/\sqrt m\le T'\). If \(w+u/4>T'/4\), then \(3w>u+v\) and \(T'>(7u+4v)/3\ge 11(u+v)/6\ge 4(u+v)/\sqrt m\). The proper-cut alternative costs at most \(u/4+o(1)\).

For a degree-\(d\) full monic evaluation minor of the shell, put \(I=\binom{d+2}{3}\), \(L=(d+1)I/2\). The column exponent in a subpacket of longitudinal parameter \(b\ge0\) is
\[
 \log_N|\mathrm N\Delta|\le
 (3/2-4a+2b)L+(1/2-a+b)I+o_d(1)
 =(b-b_0)d^4/6+O(d^3)+o_d(1).
 \tag{3}
\]
Indeed \(X^2=2U-U^2-Y^2-Z^2\). In the basis \(X^iY^jZ^lU^m,\ i\le1,\ i+j+l+m\le d\), the index sums are \(I,L,L,L\). Orthogonal change, translation and monic reduction in the normalized first-place variables have bounded coefficients at fixed degree. The changes in both directions preserve the degree filtration. Factoring the degree powers of both shell radii gives \((R_+R_-)^{3L+I}\), as in checked F3, 01_global_determinant. The small first-place factors are \(N^{(-a+b)(I+2L)-2aL}\). For a ball take \(a=r,\ b=0\). A negative leading coefficient gives a proper bounded-degree shell cut by vanishing of every full integral minor and independence of the monic columns modulo \(Q\).

Write \(\gamma=b-b_0\) in (3), or \(\gamma=3/4-2r\) in a ball. For bounded generator degree \(B_0\), fixed \(\kappa>\frac23\gamma_+\), and \(z_*>2\kappa+D_\kappa\), divisors containing \(>N^{z_*}\) points of the node have bounded total generator degree. In fact \(D_0\le2\kappa+D_\kappa\), since \(D_\kappa\) has slopes in \([-1/2,0]\). The proof by contradiction takes distinct generators of degrees \(j_i\le B_0\) until their degrees first sum to more than \(d\). By the checked quadric divisor lemma their successive restriction kernels are generated by the preceding products. For each rich divisor its degree-\(j_i\) sampled relations are its restriction kernel, by (1), so a generator has integral coefficients of polynomial height by minors. Its singular rows cost \(N^{D_0+o(1)}\) by a nonzero generic Jacobian minor. As in F3, one odd \(p\le(\log N)^4\) avoids the basis and hyperplane reduction determinants and leaves at least half the rows of each group smooth at both places over \(p\). Each common exclusion and each chosen nonzero row Jacobian norm has \(O_d(\log N)\) prime divisors. Averaging the bad fractions over the primes proves this selection. With \(p^{2l}=N^{\kappa+o(1)}\), the smooth points occupy at most \(p^8p^{4(l-1)}\) classes, by the two free lift coordinates. In one class per divisor the number of rows exceeds \(N^{D_\kappa+\epsilon}\) for some \(\epsilon>0\). By (1) no proper degree-\(O_d(1)\) cut contains them. This supplies a full-rank set of rows on the restriction block of degree \(r=d-\sum_{h<i}j_h\), including its preceding factors.

The block determinant inequalities of checked F3, 08_long_packets, (2) and its \(j_i=1\) rectangle computation apply to exactly these rows in the original integral shell coordinates. For \(j_i\ge2\) the local valuation is at least \(l E(h_r-h_{r-j_i})\), where \(h_r=\sum_{\nu=0}^r(\nu+1)^2\) (zero for \(r<0\)) and \(E(m)=(2\sqrt2/3)m^{3/2}+O(m)\). For \(j_i=1\) it is at least \(l r(r+1)^2\). The basis change is a \(p\)-unit. The nonzero full minor thus has norm exponent at least \((\kappa+o(1))(d^4/4-O_{B_0}(d^3))\), contradicting (3) at sufficiently large fixed \(d\). The argument uses only the two displayed bounds for proper cuts, smooth class counts and (3), in particular also when the small-width coordinates come from a larger parent.

For \(a>3/8\) begin with subintervals at \(b=b_0-h>0\), which have a bounded-degree cut by (3). Increase \(b\) up to \(\eta\) on a mesh of steps at most \(h\), using nested equal subdivisions. In reverse traversal, each parent takes its children's surviving divisors. Keep only those carrying \(>N^{Z(b)+4h}\) points of the parent. With \(\kappa=k_b+h\) the rich-divisor bound just proved leaves boundedly many, and their generator degrees never increase. The starting proper cut decomposes into boundedly many divisors by S4al (A1). Each discarded divisor costs at most the threshold. Across the entire final packet the number of child lists at this level is \(O_h(N^{\eta-b+O(h)})\). On \(b\ge b_0\), \(Z(b)\) has every slope at least \((2-1/2)2/3=1\). The strip below \(b_0\) has width \(h\). Thus all discards cost \(N^{Z(\eta)+O(h)+o(1)}\). The surviving linear divisors give real affine hyperplanes by taking a nonzero real or imaginary part in the affine chart, and the remaining nonlinear ones cost \(N^{T/4+o(1)}\).

For \(a\le3/8\) first partition the packet in phase intervals of size \(O(N^{-a})\). In
\[
 (\sqrt{1-|y|^2}\cos\theta,\sqrt{1-|y|^2}\sin\theta,y_1,y_2)
\]
subdivide the three coordinates at sizes \(O(N^{-r})\) from \(r=a\) to \(3/8+h\), in a mesh of steps at most \(h\). Transverse squares at the root may be chosen to contain the disk. These cells lie in balls of radius \(O(N^{-r})\) by bounded derivatives, and there are \(O_h(N^{\eta+3(r-a)+O(h)})\) child lists at level \(r\) in the parent packet. The finest balls have a proper cut by (3). Coarsen upward. At a nonempty deficient node take a containing affine \(K\)-hyperplane of positive section radius. Any containing hyperplane has positive radius for two distinct rows. For a singleton fix a coordinate other than a radial axis coordinate. The resulting hyperplane section is a geometrically integral quadric surface. Omit empty nodes. In a full-rank node use its own four integral rows. A positive \(D_\kappa\) requires \(u\ge\kappa+4D_\kappa,\ v\ge\kappa+2D_\kappa\), hence \(3\kappa+10D_\kappa\le T_r+O(1/\log N)\). For \(k_r=\tfrac23(3/4-2r)_+\), the preceding rich-divisor argument with \(\kappa=k_r+h\) permits the threshold exponent
\[
 \max(2k_r,\ T_r/10+17k_r/10)+O(h)
\]
with sufficiently large positive mesh slack. On \(a\le r\le3/8\), after adding \(3r\), the two slopes are \(1/3,\ 7/30\). The largest cumulative cost exponent is therefore \(\eta+3(3/8-a)+1/80+O(h)\), including the final strip of width \(h\) at the fine end. After this coarsening the intervals at \(b=0\) have bounded lists. Coarsen in phase to \(\eta\) with the parent coordinates as above. Now \(b_0\le0\), so \(\eta-b+Z(b)\le Z(\eta)\) throughout. Summing the fixed number of levels proves (2). \(\square\)
