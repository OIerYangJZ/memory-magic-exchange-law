[PROVED] Let \(O=\mathbb Z[\sqrt2],\ K=\mathbb Q(\sqrt2),\ N=2^n,\ h=4N^{-3/8}\). For an Appendix E numerator \(w\) put
\[
 z=2w\in O^4,\quad R_\pm=\sqrt{m_n^\pm}\asymp N^{1/4},\quad
 q^\pm=z^\pm/(2R_\pm),\quad t=q_0^+,\quad s_\pm=|\operatorname{Im}q^\pm|.
\]
Allow both signs. Fix \(t\) with \(s_+=N^{-a}\ge h\), \(0\le a\le3/8\). Uniformly in first-place balls \(B\) of radius \(O(h)\), the number of points of this trace in \(B\) is
\[
 \ll N^{\beta(a)+o(1)},\qquad
 \beta(a)=\frac a{10}+\frac8{15}(a-1/8)_+.                                      \tag{1}
\]

*Proof.* In a ball of radius \(O(e)\), \(e=hN^{-\lambda}\le s_+\), choose one sampled imaginary unit direction as radial axis. The imaginary numerator differences at the first place have widths \(O(R_+e^2/s_+,R_+ e,R_+ e)\) by the sphere equation. At the conjugate place all three widths are \(O(R_-)\). Scale the two-place lattice of integral linear forms on the three imaginary coordinates by these widths in this frame. Its covolume is
\[
 \asymp (R_+R_-)^3e^4/s_+\asymp N^{a-4\lambda}.
\]
In affine rank at most two use E5. In rank three choose three \(K\)-independent shortest forms successively, of lengths \(b_1\le b_2\le b_3\). Each has a nonzero integral pairing with some point difference, so \(b_i\gg1\). For real successive lengths \(l_j\), the packing proof of F3, 02_packets (1), gives \(\prod_{j\le6}l_j\ll N^{a-4\lambda}\) by dividing the coordinates along their orthonormal flag by \(l_j\). Since a \(K\)-line has two-place real span of dimension two, more generally \(b_i\le l_{2i-1}\). Thus \(\prod b_i^2\ll N^{a-4\lambda}\). Pairing the differences with the three forms in descending order gives integral affine coordinates \(X_1,X_2,X_3\) of both-place sizes \(O(N^{u_i/2})\), where
\[
 u_1\ge u_2\ge u_3\ge0,\qquad \sum_i u_i\le a-4\lambda+O(1/\log N).
\]
The transformed sphere has positive definite quadratic part at both places.

On that ball use first the original imaginary coordinates, with the basis of monomials of degree \(\le d\) whose third-coordinate exponent is at most one. They are independent modulo the sphere equation by division in the third variable. Their number and degree sum are
\[
 H=(d+1)^2,\qquad B_d=\sum_{k=1}^d k(2k+1)=d(d+1)(4d+5)/6 .
\]
Normalize the first-place sphere by \(2R_+s_+\), rotate the ball to the north pole and use the stereographic coordinate \(\zeta\) centered there. Then \(|\zeta|\ll e/s_+\) for \(e/s_+=o(1)\). The three normalized original coordinates are bounded-coefficient linear combinations of \(2\Re\zeta,2\Im\zeta,1-|\zeta|^2\), divided by \(1+|\zeta|^2\). After multiplication of each row by \((1+|\zeta|^2)^d\), the normalized columns are bounded-coefficient combinations of \(\zeta^i\bar\zeta^j\), \(0\le i,j\le d\). The sum of \(i+j\) in this square is \(d(d+1)^2\). Thus every full integral evaluation minor satisfies
\[
 |\operatorname N_{K/\mathbb Q}\Delta|
 \ll_d (R_+ R_- s_+)^{B_d}(e/s_+)^{d(d+1)^2}.
\]
For fixed \(\epsilon>0\) choose \(\lambda=(a-1/8)_+/3+\epsilon\). The exponent divided by \(d^3\) is at most \(a/3-1/24-\lambda+O(1/d)\le-\epsilon+O(1/d)\). In particular \(e/s_+=o(1)\). Take \(d\gg_\epsilon1\) and then \(N\) large. All minors vanish, also vacuously for fewer than \(H\) rows. A nonzero \(K\)-combination cuts the trace sphere properly, in curves of total degree \(\le2d\), by the proper-section degree estimate of checked S4al. Apply the invertible integral linear coordinate change above to these curves.

In these coordinates every such curve union costs
\[
 N^{\min(u_2/4,u_3/2)+o(1)}\le N^{(u_1+u_2+u_3)/10+o(1)}.                     \tag{2}
\]
For \(u_2/4\) use F3, 02_packets (2), adjoining a fourth coordinate identically zero and adding its square to the equation. For \(u_3/2\), nonstable components meet a distinct conjugate in boundedly many points, and planar components satisfy E5. For a remaining geometrically integral \(K\)-curve \(C\), \(L=X_3\) is nonconstant. For a regular real value outside the range of \(L\) on the real ellipsoid, the fibre cardinality \([K(C):K(L)]\) is even. Indeed exclude the finitely many branch values, images of points missing from the affine chart, and singular fibres. Complex conjugation pairs all the points. Thus some coordinate \(Y\) lies outside \(K(L)\). The \(J=2(D+1)\) columns \(L^iY^j\), \(0\le i\le D,\ 0\le j\le1\), are independent on \(C\), with exponent sums \(I=D(D+1),\ K_0=D+1\). The plane image has bounded degree, and each \(L\)-fibre contains at most \(\deg C\) affine points by proper hyperplane section.

Set \(T_i=C_d\max(2,N^{u_i/2})\) and normalize the plane variables by \((T_3,T_1)\). Cut each real graph of the plane image inside the unit square (up to signs) at its boundary, vertical critical values and zeros of the nonidentically zero numerators of its first \(J\) implicit derivatives. Their numbers are bounded in \(d,D\) by implicit differentiation and the plane resultant, as in F3, 02_packets (2). On each remaining graph \(f\), if \(b\) is the distance to the nearer endpoint, \(|f^{(j)}|\ll_j b^{-j}\) for \(j<J\) by integrating the \(j\)-fold finite difference with step \(\pm b/(2j)\) toward increasing \(|f^{(j)}|\), using \(|f|\le1\) and the constant derivative signs. The normalized intervals within \(T_3^{-3}\) of endpoints contain \(O(1)\) distinct \(L\) by the nonzero integer norm of a difference. Partition the rest dyadically into \(O(1+\log N)\) intervals of length \(O(b)\). After rescaling each to unit length the normalized columns have derivatives through \(J-1\) bounded in \(d,D\). On a subinterval of relative length \(\rho\), the divided-difference determinant bound and the conjugate-place column bound give
\[
 |\operatorname N\Delta|\ll_{d,D}T_3^{2I}T_1^{2K_0}\rho^{J(J-1)/2}.
\]
Choose \(\rho=c_{d,D}(T_3^{2I}T_1^{2K_0})^{-2/[J(J-1)]}\) with \(c_{d,D}\) small. Every full minor vanishes. Column independence on \(C\) and proper intersection bound the number of points per subinterval in terms of \(d,D\). As \(D\to\infty\), \(2I/[J(J-1)]\to1/2\) and \(2K_0/[J(J-1)]\to0\). This gives \(u_3/2\). For the last inequality of (2), if the minimum is \(m\) then \(u_1,u_2\ge4m,\ u_3\ge2m\).

An \(O(h)\)-ball on the imaginary two-sphere of radius \(s_+\ge h\) is covered by \(O((h/e)^2)\) balls of radius \(O(e)\), by spherical cap area and packing. Its exponent is at most \(2\lambda+(a-4\lambda)_+/10+o(1)\), including rank-deficient balls. Since \(a-4(a-1/8)_+/3\ge0\), sending \(\epsilon\downarrow0\) gives (1). \(\square\)

[PROVED] For each great circle \(C\), put \(Z(C)=\{w:d([q^+],C)\le h\}\). Uniformly in \(C\), for \(h\le S\le 1/8,\ a=-\log_N S\),
\[
 \#\{w\in Z(C):S\le s_+\le 2S\}\ll N^{\beta(a)+o(1)}
       \bigl(1+\sqrt N S^2+\sqrt{S/h}\bigr).                              \tag{3}
\]
In particular
\[
 \sup_C\#\{w\in Z(C):s_+\le N^{-1/8}\}\le N^{21/80+o(1)},\qquad
 \sup_C\#\{w\in Z(C):s_+\le N^{-5/76-\delta}\}
 \le N^{3/8-\min(19\delta/10,9/80)+o(1)}\quad(\delta>0).                 \tag{4}
\]

*Proof.* Orient the lift of each point toward positive scalar, so \(1-t\asymp S^2\). The normalized first-place scalar trace spacing is \(\Delta\gg N^{-1/2}\) by its nonzero integral difference norm and \(|z_0^-|\le2R_-\). There are \(O(1+\sqrt N S^2)\) choices. Write the scalar coordinate on the core as \(A\cos u\), \(0\le A\le1\). Proximity to a lift at trace \(t\) requires
\[
 |t-A\cos u|\ll hS
\]
by comparing squared distances to the positive scalar unit. In any nonempty bin \(A\gg1\), and the allowable phases for each trace form \(O(1)\) intervals. Write \(L_t\) for their total length. Within \(O(hS+\Delta)\) of \(A\) the \(O(1+hS/\Delta)\) traces each cost \(O(\sqrt{hS})\). Farther away, at distance between \(j\Delta\) and \((j+1)\Delta\) below \(A\), the \(O(1)\) traces each cost \(O(hS/\sqrt{j\Delta})\) by the sine derivative. Summing \(j\ll1+S^2/\Delta\) gives
\[
 \sum_t L_t\ll\sqrt{hS}+\Delta^{-1}hS^2.
\]
Here if any far bin contributes then \(S^2\gg\Delta\), since \(1-t\ll S^2\). For each trace cover its intervals and their \(h\)-neighborhood by \(O(1+L_t/h)\) balls of radius \(O(h)\). Apply (1). For \(s_+\le h\), scalar and one imaginary coordinate give \(O((1+\sqrt N h^2)(1+\sqrt N h))\) fibres, each bounded by E5. For \(S\ge h\), the exponents in (3) are the three affine branches from \(\beta(a)+\max(0,1/2-2a,3/16-a/2)\), with the break in \(\beta\) at \(1/8\). On \([1/8,3/8]\) the maximum is at an endpoint by convexity, with values \(21/80,41/240\). On \([5/76,1/8]\) the exponent is \(1/2-19a/10\). Dyadic summation proves (4). \(\square\)

[PROVED] Uniformly in \(C\), for each fixed \(\delta>0\),
\[
 \begin{aligned}
 \#\{w\in Z(C):s_+\ge N^{-1/8},\ s_-\le N^{-1/16-\delta}\}
  &\ll N^{3/8-\min(2\delta,1/64)+o(1)},\\
 \#\{w\in Z(C):s_+\ge N^{-1/8},\ s_-\le N^{-1/5}\}
  &\ll N^{17/64+o(1)} .
 \end{aligned}                                                               \tag{5}
\]

*Proof.* Write \(y=N^{-1/16-\delta}\) or \(N^{-1/5}\), respectively. After splitting the sign of \(q_0^-\), its range has length \(O(y^2)\). Nonzero integral norms give first-place trace spacing \(\gg N^{-1/2}y^{-2}\). There are \(O(1+\sqrt N y^2)\) traces in all, and at most \(O(1+\sqrt N y^2 h)\) traces in any scalar interval of length \(O(h)\). For a fixed trace only the phases with \(|t-A\cos u|\ll h\) can contribute. They form \(O(1)\) intervals, also for \(A=0\), whose total lengths summed over traces are \(O(1+\sqrt N y^2 h)\) by integrating the pointwise interval multiplicity.

Use covering radius \(\ell=N^{-23/64}\) in the first case and \(\ell=N^{-17/64}\) in the second. Then \(h\ll\ell\ll s_+\). In the fixed-trace dual lattice above use conjugate widths \(O(R_- y)\) in each coordinate. For cap radius \(O(\ell)\) its covolume is
\[
 \ll N^{3/2}y^3\ell^4/s_+\ll
 \begin{cases} N^{-3\delta}, &y=N^{-1/16-\delta},\\
 N^{-3/80}, &y=N^{-1/5} .
 \end{cases}
\]
Full affine rank would force three independent dual lengths \(\gg1\) and hence covolume \(\gg1\) by the packing argument. E5 thus gives \(N^{o(1)}\) points per ball. Cover the allowable arcs by balls of radius \(O(\ell)\). Their total number is
\[
 \ll 1+\sqrt N y^2+\ell^{-1}(1+\sqrt N y^2h).
\]
Substitution gives (5). \(\square\)
