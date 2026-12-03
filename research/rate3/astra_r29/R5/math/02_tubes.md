[PROVED] With \(A,K,\mathcal S_t,R,R_-,a,e,\mathscr X\) as in (S1)–(S2), put
\[
 N=2^t,\quad A_t(C)=\sup_{\Pi}\#\{w\in\mathcal S_t:|P_{\Pi^\perp}w^+|\le CRe\},
 \quad \lambda=R^{-a+\xi},\quad Q(z)=z\cdot z-4n_t .
\]
For \(D\ge2,\ 0<\xi<\xi_D=(D-1)/(5(D+2)),\ |J|\asymp\lambda\), put \(Y_J=\{w\in\mathscr X:\theta(w)\in J\},\ Z=2Y_J\subset A^4\). For \(t\ge t_0(D,C,\xi)\), uniformly in \(\Pi,J\),
\[
 Z\subset V(Q,P),\quad P\in A[z]_{\le D}\setminus(Q)_{K[z]},\qquad
 \max_{\sigma,\alpha}|[z^\alpha]P^\sigma|\ll_D R^{D(h_D-1)},\quad
 h_D=\binom{D+3}{3}+\binom{D+2}{3}. \tag{T1}
\]

*Proof.* Take the unit radius and tangent in \(\Pi\) at the midpoint, followed by an orthonormal basis of \(\Pi^\perp\). Writing \(z^+/(2R)=(1+r,s_1,u,v)\) in this frame gives, for \(h=\theta-\theta_J\),
\[
 1+r=\sqrt{1-u^2-v^2}\cos h,\quad |r|\ll_C\lambda^2,\quad
 |s_1|\ll\lambda,\quad |u|+|v|\ll_C e,\quad s_1^2=-2r-r^2-u^2-v^2 .
\]
At the other embedding \(|z^-|=2R_-\). Use the ordinary monomials \(\mathcal B_D=\{z^\alpha:|\alpha|\le D,\ \alpha_2\le1\}\). Monic division in \(z_2\) preserves total degree and gives unique remainders. After extracting \((2R_\sigma)^{|\alpha|}\) from column \(\alpha\), let \(U\) be the first-place frame matrix, \(Y=(r,s_1,u,v)\). Between the two normalized quotient bases the maps are
\[
 f\mapsto\operatorname{rem}_{s_1}f(U^{\mathsf T}(e_1+Y)),\qquad
 g\mapsto\operatorname{rem}_{q_2}g(Uq-e_1).
\]
Substitution exchanges the sphere relations. Uniqueness of remainder gives inverse maps. Both matrices have entries \(O_D(1)\) by affine orthogonal substitution and repeated monic square replacement. Only the ordinary evaluations at \(z\) are required to be integral.

For three unrestricted exponents of total degree \(\le m\), the number is \(\binom{m+3}{3}\), and the sum of any one exponent is \(\sum_{j=1}^m\binom{m-j+3}{3}=\binom{m+3}{4}\). Splitting at the restricted exponent \(0,1\) gives the sum vector \((A_D,B_D,A_D,A_D)\), where
\[
 B_D=\binom{D+2}{3},\qquad
 A_D=\binom{D+3}{4}+\binom{D+2}{4}=\tfrac{D+1}{2}B_D,\qquad S_D=3A_D+B_D .
\]
For a full \(h_D\)-row evaluation determinant \(\Delta\in A\), expanding at the two places,
\[
 \begin{split}
 |N_{K/\mathbb Q}\Delta|
 &\ll_{D,C}(RR_-)^{S_D}\lambda^{2A_D+B_D}e^{2A_D},\\
 2S_D-(a-\xi)(2A_D+B_D)-2aA_D
 &= B_D\big((D+2)\xi-(D-1)/5\big)<0 .
 \end{split}
\]
Thus all full minors vanish eventually, uniformly in \(\Pi,J\). If the rank is \(j<h_D\), border \(j\) independent rows and columns of nonzero minor by a free column on those rows. The \(j+1\) signed minors give a nonzero kernel vector for those rows, hence for all rows. Each minor has both-place size \(O_D(R^{Dj})\). At rank zero take \(P=1\). Monic independence gives (T1) even when \(\#Z<h_D\). \(\square\)

[PROVED] If \(\operatorname{aff}_K Z=K^4,\ z_0\in Z\), there exists \(U_0\in{\rm GL}_4(K)\cap{\rm Mat}_4(A)\) with \(x=U_0(z-z_0)\in A^4\) and
\[
 |x_i^\pm|\ll_C R^{t_i/2},\qquad t_1\ge t_2\ge t_3\ge t_4\ge0,\qquad
 \sum_i t_i\le3\xi+O_C(1/\log R). \tag{T2}
\]
The transformed equations \(F,G\) are integral, of both-place coefficient height \(R^{O_D(1)}\) for fixed \(C\), with \(G\notin(F)_{K[x]},\ \deg G\le D,\ F^h\) nonsingular, \(F_2^\pm>0\) as quadratic forms. Every first-place affine two-plane contains \(R^{o(1)}\) transformed points.

*Proof.* At \(+\) the differences have widths \(O_C(W_i)\) in the frame of (T1), with \(W=(R\lambda^2,R\lambda,Re,Re)\). At \(-\) all widths are \(O(R_-)\). On forms \(l\in A^4\) use the lattice map
\[
 l\longmapsto(\operatorname{diag}(W)Ul^+,R_-l^-),\qquad
 \Delta(\Lambda)=(2\sqrt2)^4 (RR_-)^4\lambda^3e^2\asymp R^{8-5a+3\xi}=R^{3\xi}.
\]
Successively choose shortest vectors outside the preceding real spans, with lengths \(b_1\le\cdots\le b_8\). In orthonormal coordinates adapted to the flag, a vector whose last nonzero coordinate is \(j\) has length at least \(b_j\). Dividing coordinate \(i\) by \(b_i\) gives every nonzero vector length at least one. An open ball of radius \(1/2\) injects into the scaled lattice quotient, hence \(\prod b_i\le\Delta(\Lambda)/\operatorname{vol}B_8(1/2)\). A \(K\)-space of rank \(j-1\) has real dimension \(2j-2\) in the two embeddings. The greedy independent \(K\)-forms thus have lengths \(L_j\le b_{2j-1}\) in increasing order, \(\prod L_j^2\le\prod b_i\). At each place
\[
 |(l_j\cdot(z-z_0))^\sigma|\ll_C L_j .
\]
Full affine rank supplies a nonzero pairing for each \(j\). Its integral norm is at least one, so \(L_j\gg_C1\). Reorder by decreasing \(L_j\). Set \(t_j=2\log_R\max(1,L_j)\). This proves (T2).

All widths and their inverses are \(R^{O(1)}\), hence the forms have both-place height \(R^{O(1)}\). For \(d=\det U_0\ne0,\ \phi(x)=z_0+U_0^{-1}x\), take \(F=d^2Q\circ\phi,\ G=d^D P\circ\phi\). The adjugate clears the denominators with the asserted heights. The affine automorphism over \(K\) extends to projective space preserving infinity. The form \(Q^h(Z_0,\ldots,Z_4)=\sum_{i=1}^4 Z_i^2-4n_t Z_0^2\) has rank five. The quadratic part of \(F\) has matrix \(d^2 U_0^{-\mathsf T}U_0^{-1}\). A real affine plane pulls back by the first-place affine map and division by two to a real affine plane in the original shell. Three distinct sphere points on it span it, so E5 applies. Otherwise it costs at most two. \(\square\)

[PROVED] For all such packets there exist \(O_D(1)\) first-place affine hyperplanes \(\mathcal H_J\) with
\[
 n_{J,\mathrm{off}}=\#\{w\in Y_J:w^+\notin\textstyle\bigcup\mathcal H_J\}\le R^{195\xi/226+o(1)} . \tag{T3}
\]

*Proof.* At affine rank \(\le3\), use one hyperplane, since the ranks over \(K\) and at \(+\) agree by minors. Otherwise apply (T1),(T2). In R3, assertions 2–3, take \(T_i=\max(2,C_1R^{t_i/2})\) and \(U_{\rm pl}=R^{o(1)}\) from E5.

* \(F^h\) is a smooth quadric threefold, \(G^h\) has bounded degree and nonzero class, and the points are affine. By the divisor estimate (D1–D3) the prime factors of degrees \(h\) have \(\sum h\le D\). Linear factors give at most one real hyperplane each (take a nonconstant real or imaginary part on the affine chart). For \(h\ge2\), either the points lie on a proper cut of bounded degree or the surface has a geometrically integral presentation \(F=H=0\) over \(K\) of both-place height \(R^{O_D(1)}\), \(\deg_{x_1}H\le1\). Indeed evaluation at integral points gives bounded-height relations by maximal minors. An independent relation on the component is a proper cut. Division in \(x_1\) is possible since \(F_2(e_1)>0\).
* A proper cut has bounded curve-degree sum by (D2). The ellipsoid is bounded at \(+\), the two-place box size is \(O(T_1)\), and its conics cost \(U_{\rm pl}\). By (C1–C3) nonstable curves cost \(O_D(1)\), stable nonplanar curves have even degree at least four and cost \(O_{D,\zeta}((1+T_1)^{1/2+\zeta})\) for \(\zeta>0\). The exponent of the cut is at most \(t_1/4+o(1)\).
* Put \(c=x_4,\ j=\deg_{x_1,x_2,x_3}H\) over \(K(c)\). A nonlinear prime divisor is not contained in \(c=c_0\) by its prime degree \(h\ge2\) in the quadric ring. At \(j\le1\) the nonzero restrictions cut out affine planes in the slices or give empty sets. There are \(O_D(1)\) exceptional slices and \(O(1+T_4^2)\) values by (H3), giving exponent \(t_4+o(1)\) off the exceptional hyperplanes.
* At \(j\ge2\), the top ternary form of \(F\) is nonsingular and absolutely irreducible, and cannot divide the top ternary form of \(H\) of \(x_1\)-degree \(\le1\). Their finitely many projective common zeros miss \([1:0:0]\) by positivity. By (D4) there exists \(m=x_2+kx_3,\ 0\le k\le2j\), such that \(c,m\) are independent, the function-field degree over \(K(c,m)\) is \(2j\ge4\), and a nonzero affine Jacobian minor excludes a proper cut. On the retained points its nonzero norm is an integer of size \(R^{O_D(1)}\). The two integral equations, their heights, this minor, and the positive definite quadratic part give the good-prime and smooth-class hypotheses (L1–L2), with \(O_D(p^4)\) classes for \(p\) in a bounded list at the chosen scale. The bounds \(|c^\pm|\ll T_4,\ |m^\pm|\ll_D T_2\) and four independent function-field monomials of degree at most three give (L3). For the latter independence the degree-filtered spans grow until they generate the field. Translation by a class representative and division by \(p\) preserve plane incidence and reduce the box size to \(O(1+T_1/p)\). The resulting weighted exponent is \(t_1/4+7\sqrt{t_2t_4}/8+o(1)\). The estimate permits zero limiting widths by positive slack before taking the limit.
* For slicing all points, reduce \(G\) modulo \(F\) in \(x_1\). A nonzero coefficient polynomial in \(c\) gives at most \(D\) slices on which the remainder is identically zero. On each other slice with at least two points the ternary positive definite quadratic has positive level after translation, so its homogenization has rank four. The nonzero remainder of \(x_1\)-degree at most one cuts it properly or has no zeros. Curve degree sum is at most \(2D\). (C1–C3) and (H3) give exponent \(t_4+t_1/4+o(1)\), including slices of size one.

Take the union of the exceptional families and pull back by \(w^+\mapsto U_0^+(2w^+-z_0^+)\). The exceptional cuts and low-\(j\) terms have exponent at most \(3\xi/4+o(1)\), since \(\max(t_1/4,t_4)\le(\sum t_i)/4\). For the other terms set \(b=65/226\), \(v=t_4/t_2\) if \(t_2>0\). Then
\[
 f(v)=\frac{1/4+\min(v,7\sqrt v/8)}{2(1+v)}
 \le f(49/64)=b .
\]
The first branch increases. On the second the derivative has the sign of \(7(1-v)-4\sqrt v<0\). It follows that
\[
 t_1/4+\min(t_4,7\sqrt{t_2t_4}/8)
 \le (t_1-t_2)/4+2b(t_2+t_4)\le b\sum_i t_i .
\]
At \(t_2=0\) use \(t_1/4\). Equality in the width optimization occurs at \((64,64,49,49)3\xi/226\). Thus \(3b=195/226\) suffices. All inputs to (C1–C3),(D1–D4),(L1–L3) and slicing are the integral affine data just verified. For example \(\Pi=\langle 1,i\rangle_{\mathbb R}\) has \(\Pi k=\langle k,-j\rangle_{\mathbb R}\ne\Pi\). (T1),(T2) and these substitutions still hold. The rank restriction from right multiplication by \(k\) in the Hopf section argument is replaced by (S5)–(S6). \(\square\)

[CONDITIONAL: S4al] With at most \(D\) exceptional hyperplanes per packet,
\[
 \#\{w\in Y_J:w^+\notin\textstyle\bigcup\mathcal H_J\}
 \le N^{3\eta/4+o(1)}=R^{3\xi/4+o(1)},\qquad \eta=\xi/4 . \tag{T4}
\]

*Proof.* Since \(\log_N R=1/4+O(1/\log N)\), \(|J|\asymp N^{-2/5+\eta}\) and \(0<\eta<(D-1)/(20(D+2))\). At full rank (T1),(T2) give \(N^{O_D(1)}\) integral heights and widths \(H_i=\max(2,C_1 R^{t_i/2})=N^{t_i'/2}\), \(\sum t_i'\le3\eta+o(1)\). At smaller rank take one hyperplane. For full rank all components containing a selected point contain \([1:x]\) and satisfy \(V\not\subset\{x_0=0\}\), including the curves retained on proper cuts. For the restricted projections in (A2), \(F_2>0\) excludes the \(x_1\)-axis point at infinity and cuts \(x_3=x_4=0\) there in at most two points. The corrected (A2) thus applies. The affine chart is common to the homogenized invertible change in (T2).

By (A1) the divisor degrees are \(2j\) with \(\sum j\le D\). Charge the \(j=1\) components to at most \(D\) real hyperplanes. A nonstable component intersects a distinct conjugate on its \(K\)-points. Stable components either admit a proper relation from interpolation, or an integral defining pair of degrees \(2,j\) and height \(N^{O_D(1)}\) as in (A1). The proper cuts cost \(N^{u/4+o(1)}\) by (A3–A4) and E5, with \(u=t_2',v=t_3',s_0=t_4'\). For each remaining surface the geometric complete intersection is integral, the projective quadric smooth, its affine quadratic part positive definite at both places, \(2\le H_4\le\cdots\le H_1\le N^{O_D(1)}\), and its plane bound is \(N^{o(1)}\). Its bounded-height defining pair meets (R1), yielding the good reductions in the global estimate. Thus all quartic and higher-degree hypotheses of (G2),(G3) hold. With \(T=2u+v+s_0\le3\eta+o(1)\), at degree four (G2) gives exponent \((u+s_0)/2\le T/4\).

At degree \(m=2j\ge6\) no hyperplane contains the surface (a hyperplane section of the quadric has degree two). Slicing at \(O(N^{s_0})\) values of \(x_4\) and applying (A4) gives \(s_0+u/4\). (G3) gives \(\max((u+v)/\sqrt m,(u+v)/(2\sqrt m)+u/4)\), up to \(o(1)\). One has \(2(u+v)/\sqrt m+u\le T\). If \(4s_0+u>T\), then \(3s_0>u+v\) and
\[
 T>(7u+4v)/3\ge5(u+v)/3\ge4(u+v)/\sqrt6 .
\]
The smaller exponent is therefore at most \(T/4\). These substitutions use no invariance of the original plane. \(\square\)

[PROVED] Define \(\mathscr P_\vartheta\) by the existence, in every packet above, of \(O_D(1)\) exceptional hyperplanes and an off-hyperplane count \(\le R^{\vartheta\xi+o(1)}\), uniformly for fixed \(C,D,\xi\). For \(\vartheta\ge3/4\),
\[
 \mathscr P_\vartheta,\quad \vartheta\le1
 \quad\Longrightarrow\quad
 \limsup_{t\to\infty}t^{-1}\log_2 A_t(C)
 \le \frac25-\frac{1-\vartheta}{20} . \tag{T5}
\]

*Proof.* Summing (S2) at \(k=1\) over assigned hyperplane sets, and the packet remainders over \(O(R^{a-\xi})\) intervals, gives
\[
 A_t(C)\ll R^{a-\xi/4+o(1)}+R^{a-\xi+\vartheta\xi+o(1)}
 \ll R^{a-(1-\vartheta)\xi+o(1)} .
\]
For any fixed \(0<\xi<1/5\) choose integer \(D>(1+10\xi)/(1-5\xi)\). First take \(\limsup_{t\to\infty}\) with this \(D,\xi\). Then let \(\xi\uparrow1/5\). Since \(\log_2 R/t\to1/4\), (T5) follows. \(\square\)

[PROVED] For \(R_z=\{[R_z(\theta)]:\theta\in\mathbb R\}\), the projective coset family \(\mathcal G=\{G_1R_zG_2:G_1,G_2\in{\rm PU}(2)\}\) and exact-cost projective tube count \(U_t\),
\[
 2U_t(2^{-2t/5})\le A_t((1+\sqrt2)^{4/5}) . \tag{T6}
\]

*Proof.* Unit quaternion lifts \(q,v\) satisfy
\[
 d_{\rm proj}([q],[v])^2=2-2|q\cdot v|=\min_\pm |q\mp v|^2 .
\]
Indeed the two relative eigenvalues are \(e^{\pm i\omega}\) with \(\cos\omega=q\cdot v\). The smaller of \(\cos(\phi+\omega),\cos(\phi-\omega)\) is at most their mean \(\cos\phi\cos\omega\le|\cos\omega|\), attained at \(\phi=0\) or \(\pi\). Left and right quaternion multiplication by units are orthogonal. The lifts of a coset are therefore one antipodally invariant great circle. Conversely for an orthonormal basis \(b_1,b_2\) of a plane, \(h=b_1^{-1}b_2\) is a pure unit. Taking \(g=(1-hk)/|1-hk|\) for \(h\ne-k\), or \(g=i\) otherwise, gives \(gk=hg\). The great circle is \(b_1g\{\exp(k\theta)\}g^{-1}\).

Minimizing over the circle gives
\[
 d_{\rm proj}([q],[\Pi\cap S^3])^2=2-2|P_\Pi q|=2-2\sqrt{1-|P_{\Pi^\perp}q|^2}.
\]
For \(0\le\varepsilon\le\sqrt2\) the tube is exactly \(|P_{\Pi^\perp}q|\le\varepsilon\sqrt{1-\varepsilon^2/4}\). Appendix E supplies a pair \(\pm w\in\mathcal S_t\) for every exact-depth word, with \(q=w^+/R\). Distinct projective words have disjoint pairs. The shell may also contain smaller depths, e.g. \(\sqrt2\cdot1\in\mathcal S_2\) represents the identity. At even depth \(R=N^{1/4}\). At odd depth \(R=(1+\sqrt2)^{1/2}N^{1/4}\). Hence \(\varepsilon=N^{-2/5}\le(1+\sqrt2)^{4/5}R^{-8/5}\). \(\square\)
