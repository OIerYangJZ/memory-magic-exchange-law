[PROVED] Put \(K=\mathbb Q(\sqrt2),\ O=\mathbb Z[\sqrt2],\ N=2^t\),
\(n_t=2^{t/2}\) for even \(t\), \(n_t=(2+\sqrt2)2^{(t-1)/2}\) for odd \(t\), and
\[
 R=\sqrt{n_t^+}\asymp\sqrt{n_t^-}\asymp N^{1/4},\quad
 \mathcal S_t=\{w\in\mathcal O:w\cdot w=n_t\},\quad
 A=3/2,\quad e=R^{-A},\quad 0<\xi<A.
\]
Here \(\mathcal O\) is the order of Appendix E, \(2w\in O^4\),
\(q=w^+/R\), and \(\theta=\arg P_\Pi q\) for a based real two-plane \(\Pi\).
Partition its phase circle into intervals \(|J|\asymp R^{-A+\xi}\), and put
\[
 Z_J=\{2w:w\in\mathcal S_t,\ |P_{\Pi^\perp}q|\le Ce,\ \theta\in J\}.
\]
For any \(\mathcal H_J\) of at most \(R^{o(1)}\) real affine hyperplanes per \(J\), let
\[
 E_{J,H}=\{w\in\mathcal S_t:|P_{\Pi^\perp}q|\le C e,\ \theta\in J,\ w^+\in H\},
 \qquad r_H=\operatorname{rad}(H\cap S_R^3).
\]
Omit empty intersections. Uniformly in \(\Pi,J,\mathcal H_J\) with fixed width constants and family-size envelope,
\[
 \sum_{J,H:\,r_H>R/2}|E_{J,H}|\le R^{A-(5/8)\min(\xi,1/4)+o(1)},\qquad
 \sum_{J,H:\,r_H\le R/2}|E_{J,H}|^4\le R^{2+2\xi+o(1)}.                 \tag{1}
\]
In particular for \(1/8<\eta<3/8,\ \xi=4\eta\), the hyperplane inequality of I6 holds for arbitrary \(H_J\), with
\[
 \delta_H(\eta)=\min\{5/128,(\eta-1/8)/4\},\qquad
 \sup_\Pi\sum_J\#(Z_J\cap H_J)\le N^{3/8-\delta_H(\eta)+o(1)} .      \tag{2}
\]

*Proof.* Fix \(0<\omega<\min(\xi,1/4)\). Subdivide each \(J\) into
\(\lceil |J|R^{A-\omega}\rceil\) equal intervals \(I\). Their lengths are \(\asymp\lambda=R^{-A+\omega}\);
there are \(O(R^{A-\omega})\) in total. For \(H\in\mathcal H_J\), let \(E\) be its points above \(I\).
At affine rank \(\le2\), E5 gives \(|E|=R^{o(1)}\) as an upper bound, including all irrational affine spans by taking three noncollinear points or at most two points.
Otherwise \(H\) is defined over \(K\) in shell coordinates by three independent differences.
For \(r_H>R/2\), fix \(q_0\in E^+/R\), and use section axes in \(H-H\): \(d_1\) radial from the section centre at \(q_0\), \(d_2\) along the projected midpoint core tangent in the section tangent plane if nonzero, and \(d_3\) perpendicular to that core tangent.
Writing \(q-q_0=x d_1+v d_2+y d_3\), one has
\[
 |v|\ll\lambda,\quad |y|\ll e,\quad
 x=-\frac{|q-q_0|^2}{2r_H/R},\quad |x|\ll\lambda^2,\quad
 v^2=-2(r_H/R)x-x^2-y^2.
\]
Indeed projection off the core tangent has diameter \(O(e+\lambda^2)=O(e)\).
Delete from \(2w\) the coordinate of largest absolute unit-normal coefficient, giving \(Z\in O^3\);
the omitted coordinate is an affine \(K\)-function of \(Z\).
The shell becomes a smooth ternary affine ellipsoid \(F(Z)=0\) with positive definite quadratic part at both places and smooth projective closure. Its equation has polynomial two-place height after denominators are cleared, by minors of shell points. In particular all its diagonal quadratic coefficients are nonzero. The matrix \(B\) of coordinate deletion on the three axes has singular values \(1,1,|\nu_j|\) with \(|\nu_j|\ge1/2\), for unit normal \(\nu\).

In degree at most \(b\), the monomials in \(Z\) with second exponent at most one are independent modulo \(F\). Their sums of exponents are \((L,I_0,L)\), where
\[
 I_0=\binom{b+1}{2},\qquad L=(2b+1)I_0/3.
\]
At the first place the same monomials in \(Z^+/(2R)\) are bounded linear combinations (coefficients \(O_b(1)\)) of the monomials in \(x,v,y\) with \(v\)-exponent \(\le1\), by the bounded affine substitution and the relation for \(v^2\). At the conjugate place \(|Z^-|\ll R\). Every full evaluation minor \(\Delta\in O\) therefore satisfies
\[
 |\mathrm N\Delta|\ll_b R^{2(2L+I_0)}\lambda^{2L+I_0}e^L
   =R^{(-1/2+2\omega)L+(1/2+\omega)I_0}.
\]
Choose fixed \(b\) making this exponent negative. The kernel gives a polynomial \(G\notin(F)\) of degree \(\le b\) vanishing on \(E\), also if there are fewer rows than columns. Maximal minors give polynomial two-place height.

For \(a\in O^3\) the lattice of pairs
\[
 (\operatorname{diag}(R\lambda^2,R\lambda,Re)B^t a^+,Ra^-)
\]
has covolume \(\asymp R^6\lambda^3 e=R^{3\omega}\). A nonzero \(a\) has a nonzero integral pairing with some difference \(Z-Z_0\), as \(E\) spans \(H\). The length bounds both conjugate pairings up to absolute width constants, hence is \(\gg1\). For successive minima \(b_1\le\cdots\le b_6\) use \(\prod b_i\ll R^{3\omega}\): in orthonormal coordinates adapted to a minimum flag, division of coordinate \(i\) by \(b_i\) gives minimum at least one, and disjoint half-unit balls give the inequality. Among the first \(2j-1\) independent vectors select a form outside the \(K\)-span of the previously selected \(j-1\) forms, \(1\le j\le3\).
In the resulting integral coordinates \(X_i=a_i\cdot(Z-Z_0)\), reordered, the two-place diameters are \(O(R^{t_i/2})\), with
\[
 t_1\ge t_2\ge t_3\ge0,\qquad \sum_i t_i\le3\omega+O(1/\log R)
\]
by \(\prod_{j=1}^3 b_{2j-1}^2\le\prod_i b_i\). The transformation and its inverse have polynomial two-place height by the width bounds, Cramer's rule and the norm of the nonzero integral determinant.
Adjoin \(X_4=0\) and extend the transformed ternary equation to a smooth projective quadric by adding \(X_4^2\) to the affine equation with positive definite quadratic part at both embeddings (use the unscaled shell equation). The proper cut by \(G\) inside \(X_4=0\) consists of curves of bounded total degree. Affine two-plane fibres on this slice cost \(R^{o(1)}\) by E5 under the inverse affine map. The checked S4al curve estimate (A4), with \(t_4=0\) and affine components only, yields
\[
 |E|\le R^{t_2/4+o(1)}\le R^{3\omega/8+o(1)} .
\]
Summation gives exponent \(A-5\omega/8\). Taking the infimum after the uniform limsup gives the first bound of (1).

For \(0<r_H\le R/2\), orient the unit normal by \(\nu\cdot q=c=\sqrt{1-(r_H/R)^2}\). Write \(r_H=R^{1-g}\). Radius zero costs at most one. At \(g\ge2\), two-place coordinate widths for doubled differences are \(O(R^{-1}),O(R)\); (H3) gives \(O(1)\) points. At rank \(\le2\) use E5. Otherwise write \(H:\ n\cdot w=b\) over \(K\), \(n\) primitive in the dual order \(\mathcal O^*\), \(b\in O\).
For \(h(n)=|n^+|\,|n^-|=R^y\) one has \(0\le y\le6+o(1)\) by (H2) and twice the Hodge dual of three independent doubled differences, a nonzero integral multiple of \(n\) in \(On\). Set
\[
 h=8-5A=1/2,\qquad P=(h+3\xi)/4 .
\]
Split the phase interval at the extrema of \(\cos(\theta-\theta_n)\), \(\theta_n=\arg P_\Pi\nu\). Here \(\alpha=|P_\Pi\nu|\ge c-O(e)>1/2\) since \(\nu\cdot q=c\). This split costs a constant factor in the fourth power. For fixed \(\beta>0\), pieces of size at most \(R^{P+\beta}\) cost at most \(R^{A-\xi+4P+4\beta+o(1)}\) in total; write \(R^p\) for the size of any remaining piece. Bound \(p=O(1)\) by (H3). Put \(\gamma=\min(g,A)\). Since \(|q-\nu|\ll R^{-g}\),
\[
 |P_{\Pi^\perp}\nu|\ll R^{-\gamma},\qquad
 |\alpha\cos(\theta-\theta_n)-c|\ll e(R^{-g}+e),\qquad
 \operatorname{dist}(\theta,\theta_n)\ll R^{-g}.
\]
For \(g\le A\) and phase diameter \(\ell\) of the piece, set \(u=0\) if \(\ell\le e\), and \(\ell=eR^u\) otherwise. In the latter case, on the monotone arc the endpoint cosine difference is \(\ge1-\cos\ell\gg\ell^2\); by the mean value theorem and the sine Lipschitz bound, \(|\sin(\theta-\theta_n)|\ll eR^{-g}/\ell+\ell\ll R^{-g-u}\).
Consequently, to \(o(1)\) in exponents,
\[
 0\le u\le\xi,\quad g\le A-2u,\quad
 B=[A-g-u-\xi]_+,\quad g+B\le A-2u,\quad 2g-A+B\le A-4u .
\]
For any one normal direction the possible phases lie in arcs of length \(O(R^{-g-u})\) modulo \(\pi\); thus there are at most \(R^{B+o(1)}\) pieces including all offsets. At \(g>A\) take \(u=B=0\) since the phase span about \(\theta_n\) is \(O(e)\).
All these bounds on piece counts refer to bins in \((p,g,y,u)\) of mesh \((\log R)^{-1/2}\); there are \(R^{o(1)}\) such bins. We use limiting exponents along subsequences of maximal bins below.

For \(g\le A\) put \(L_0=R^{1-A+u},S_0=R^{1-A}\). In the first embedding points in the piece lie within \(O(S_0)\) of a core tangent segment of length \(O(L_0)\), since \(L_0^2/R\ll S_0\) by \(2u\le A-g\) up to the fixed width constants. For \(w_0\) of the piece the section-radial coordinate of \(d=w^+-w_0^+\) equals \(-|d|^2/(2r_H)\). The two-fold wedges of differences have size \(O(L_0S_0)\) also after projection to the tangent plane. Expanding along the radial coordinate bounds each three-fold determinant by \(O(L_0^3 S_0/r_H)\); a largest independent triple controls the convex hull volume within a constant by Cramer's rule. At \(g>A\) take \(L_0=S_0=r_H\) and volume \(O(r_H^3)\). By F2, a first-place section hull of volume \(V_0\) gives at most \(R^{o(1)}(1+R(V_0/R^y)^{1/3})\) points, using \(w-w_0\in n^\perp\cap\mathcal O\), \(|w^-|\ll R\), and E5 for plane fibres. Hence
\[
 y\le
 \begin{cases}
 6-4A+g+3u-3p, &g\le A,\\
 6-3g-3p,&g\ge A .
 \end{cases}                                                     \tag{3}
\]
In each bin balance the representatives \(n\) by units using (H1). Let \(V\) be the \(K\)-span of the dual-order points in the closed symmetric body
\[
 |P_\Pi n^+|\le R^{y/2+o(1)},\quad |P_{\Pi^\perp}n^+|\le R^{y/2-\gamma+o(1)},
 \quad |n^-|\le R^{y/2+o(1)}
\]
with outer bin bounds. Put \(d=\dim_K V\); for \(d=2,3\) put \(R^X=h(\bigwedge(V\cap O^4))\), the saturated basis-wedge height. The number of normal directions is \(\le R^{P_d+o(1)}\), where
\[
 P_1=0,\quad P_2=2y-X,\quad P_3=3y-\gamma-X,\quad P_4=4y-2\gamma .
\]
Indeed rank one uses G2. Otherwise the two-place covolume of \(V\cap O^4\) equals \((2\sqrt2)^d\) times its basis-wedge height, comparable to the covolume of \(V\cap\mathcal O^*\) by bounded index. At least \(d-2\) real independent orthonormal axes of \(V^+\) are in \(\Pi^\perp\), giving sectional volume \(\ll R^{dy-(d-2)\gamma+o(1)}\) at the two places together. The sublattice generated by \(d\) independent points in the body and their \(\sqrt2\)-multiples has a fundamental parallelepiped in a fixed dilation of the body. Packing translates within each coset and summing over cosets gives the volume divided by the full covolume up to a constant.

In rank two the projection of the piece onto \(V\) is on a rational line whose parameter generator has height \(\asymp R^{y-X}\) by G3(b). The projected two-place diameters are \(O(L_0),O(R)\). Counting parameter values by (H3) and the fibres by E5 gives the first inequality below. In rank three \(V=m^\perp\) for a primitive \(m\in O^4\) of height \(R^X\) by the saturated wedge identity. The projected piece lies in a rectangle of sides \(O(L_0),O(S_0)\) in its affine two-plane, by projecting the containing segment and its neighborhood. The checked F1 section fibration (01_sections, (1)) yields the second inequality, using \(p>0\):
\[
 d=2:\ p\le 1+\log_R L_0+X-y,\qquad
 d=3:\ 2p\le 2+\log_R(L_0S_0)+X-y .                               \tag{4}
\]
For \(g\le A\), substituting (3),(4) gives
\[
 P_2\le g+h+4u-4p,\quad P_3\le g+2h+7u-8p,\quad
 P_4\le 2g-A+3h+12u-12p .
\]
For \(d=2,3,4\) the bin exponents \(P_d+B+4p\) are respectively at most
\[
 A+h+2u,\qquad A+2h+5u-4p,\qquad A+3h+8u-8p .
\]
In rank one (3), \(y\ge0\) and \(g+B\le A-2u\) give
\(B+4p\le A+h+2u+(g-A)/3\).
All four bounds are at most \(A+h+2\xi\), since \(4p\ge h+3\xi\).
For \(g\ge A\), (3),(4) give at ranks \(1,2,3,4\) respectively
\[
 P_d+4p\le 8-4g,\quad 8-4g,\quad 16-A-8g-4p,\quad 24-2A-12g-8p .
\]
These are at most \(A+h+2\xi\) as well. Sum the bins, use \(A-\xi+4P=A+h+2\xi=2+2\xi\), and let \(\beta\downarrow0\) after the uniform limsup. This proves the second bound of (1).
Hölder with \(O(R^{A-\xi+o(1)})\) pairs gives small-section first-moment exponent \(A-(\xi-h)/4\). The map \(w\mapsto2w\) takes hyperplanes bijectively to hyperplanes and preserves normalized phase and tube width. Conversion by \(R\asymp N^{1/4}\) now gives (2). \(\square\)

[PROVED] In the notation of (1), let \(H:n\cdot w=b_H\) have positive radius \(r=R^{1-g}\), with \(h(n)=R^y\) for a primitive dual-order normal. For a fine interval \(|I|\asymp R^{-A+\omega}\), assume \(0<\omega<1/4\) and, with a fixed \(\epsilon_0>0\),
\[
 -\tfrac12+2\omega+g-\tfrac23 y\le-\epsilon_0 .
\]
Then uniformly in the plane, interval and section,
\[
 |E_{I,H}|\le R^{[g+3\omega-y]_+/8+o(1)} .                        \tag{5}
\]

*Proof.* Put \(M=n^\perp\cap\mathcal O\) and \(M^*=\{l\in n^\perp:l\cdot M\subset O\}\). By F1 of Appendix F,
\(\operatorname{covol}M\asymp h(n)\) and \(\operatorname{covol}M^*\asymp h(n)^{-1}\).
By packing balls in the six-dimensional two-place space there is a nonzero vector of \(M\) of length \(\ll h(n)^{1/6}\). Dividing out its content in a free \(O\)-basis gives a primitive \(a_2\in M\) with \(h(a_2)\ll h(n)^{1/3}\), since the content has absolute norm at least one. Complete to a basis \(a_1,a_2,a_3\) by the principal ideal property. Fix \(w_0\in E_{I,H}\), omitting empty pieces. The differences have integral coordinates \(U_i\in O\) in this basis. At the two real places the section is given in these coordinates by
\[
 F(U)=\left|w_0+\sum_i a_iU_i\right|^2-n_t=0,\qquad f=a_2\cdot a_2,\qquad
 |\mathrm N f|=h(a_2)^2\ll R^{2y/3}.
\]
Use the monic basis modulo \(F\) in degrees \(\le b\), with \(U_2\)-exponent at most one.

In real orthonormal coordinates \(x,v,z\) on the section direction space at each place put \(w-w_0=R(xd_1+v d_2+z d_3)\) in that embedding. At the first place take the radial and tangent axes used for (1). The physical monic relation is \(F(U)/R^2=0\) with coefficient one at \(v^2\) at both places. The first-place coordinate widths are
\[
 |x|\ll R^g\lambda^2,\quad |v|\ll\lambda,\quad |z|\ll e,\qquad
 \lambda=R^{-A+\omega}.
\]
At the second place all three coordinates are \(O(1)\). Let \(T_\pm\) denote the linear substitutions \((x,v,z)\mapsto U\) at the two places. Then
\[
 |\det T_+\det T_-|\asymp R^6/h(n)
\]
by the covolume of the basis together with its \(\sqrt2\)-multiples. On ternary polynomials of degree \(\le b\), substitution by \(T\) has determinant \((\det T)^{\binom{b+3}4}\), by triangularizing over \(\mathbb C\) and summing the monomial exponents. Complete the monic quotient basis by the products of \(F/f\) and every monomial of degree \(\le b-2\), a unit-determinant basis up to sign by monic division. Under substitution the monic relation maps to \((R^2/f)(F/R^2)\) in the new variables. Dividing the full determinant by that on the relation subspace therefore gives the absolute quotient determinant
\[
 |\det T|^L(|f|/R^2)^k,\quad
 k=\binom{b+1}3,\qquad L=\binom{b+3}4-\binom{b+1}4 .          \tag{6}
\]
This \(L\) equals the exponent sum \((2b+1)I_0/3\) of (1), and \(3L-2k=2L+I_0\).
Consequently every full evaluation determinant of the integral monomials satisfies
\[
 |\mathrm N\Delta|\ll_b
 R^{(-1/2+2\omega+g-y)L+(1/2+\omega)I_0+(2/3)yk}.
\]
Here the first-place monic columns give \((R^g\lambda^2)^L\lambda^{I_0}e^L\), and the second-place monic columns are bounded. Since \(k/L=(b-1)/(2b+1)<1/2\), the coefficient of \(L\) after absorbing the last term is at most \(-1/2+2\omega+g-2y/3\). Choose fixed \(b\) using \(\epsilon_0\) to force \(\Delta=0\). Thus the affine points lie on a proper polynomial cut of the ternary ellipsoid of bounded degree, by the same kernel argument as for (1).

Apply the minima argument of (1) to the lattice \(M^*\) scaled in the first orthonormal coordinates by \((R^{1+g}\lambda^2,R\lambda,Re)\) and in the second by \(R\). Its covolume is \(\asymp R^{g+3\omega-y}\). At full affine rank in \(H\), nonzero pairings with integral differences again bound each minimum below. In the three independent dual-form coordinates translated at \(w_0\), the points are integral with two-place heights \(O(R^{t_i/2})\), \(t_1\ge t_2\ge t_3\ge0\), \(\sum t_i\le g+3\omega-y+O(1/\log R)\). These affine coordinates are defined over \(K\); the proper bounded-degree curve cut and the two-plane fibre bound persist. Apply S4al (A4) on the additional slice \(X_4=0\) as in (1). In lower affine rank E5 applies directly. This proves (5). \(\square\)

[PROVED] For arbitrary hyperplanes in (1), at \(3/40<\eta<3/8\) one may take
\[
 \boxed{\displaystyle \delta_H(\eta)=\min\left\{\frac{\eta-3/40}{4},\frac5{128}\right\}} .
                                                                    \tag{7}
\]

*Proof.* Write \(\xi=4\eta\). In (5), if the primitive eliminand \(a_2\in M\) can be chosen with \(h(a_2)\le R^{s+o(1)}\), the same conclusion holds under
\[
 2\omega<1/2-g+y-s
\]
with a fixed gap: the exponent contribution \(2s k\) in the quotient determinant is at most \(sL\) for \(s\ge0\).
In ranks \(d=2,3\) of the normal span \(V\), the lattice \(V^\perp\cap O^4\subset M\) has covolume \(\asymp R^X\): the primitive saturated basis wedge is the Hodge dual of that of \(V\cap O^4\) up to a unit, by primitivity and equality of their one-dimensional exterior spans. By packing balls and taking primitive content in \(M\), this gives \(h(a_2)\ll R^{X/(4-d)}\). Together with the choice in (5) one may take
\[
 s=\begin{cases}\min(y/3,X/(4-d)),&d=2,3,\\ y/3,&d=4.\end{cases}
\]
The exponents here and below are limits along the chosen bins.

Take \(3/10<\xi\le37/40\), \(b=(\xi-3/10)/4\). Suppose small sections have a limiting bin of \(R^{m+o(1)}\) pieces with \(m+p\ge A-b\). Thus \(m\le A-\xi,\ p\ge\xi-b\ge3/10\). In particular the rank and height estimates for positive \(p\) apply. At \(g\ge A\), the four bounds in (1)'s proof give bin mass exponents at most \(2-3p,2-3p,5/2-7p,3-11p\) respectively, all less than \(A-b\). At \(g\le A\) in rank one, if \(B>0\) then \(m+p\le B+u+g/3\le A-\xi\); if \(B=0\) then \(m=0\) and \(p\le u+g/3\le A/2\). Hence \(d\in\{2,3,4\}\).

Put \(k_0=g-y\), \(D_1=k_0+s\), \(D_2=14 k_0+10s-32(p-u)\). The bin inequalities give
\[
 D_1+2b<1/2,\qquad D_1+8b<5/4,\qquad D_2<5 .                     \tag{8}
\]
The following rational linear combinations verify (8). Use \(a=1\) for \(A-\xi-g-u\ge0\), and \(a=0\) otherwise. Number the inequalities
\[
\begin{array}{rll}
1&u\le\xi, &2\quad g+2u\le A,\\
3&m\le A-\xi,&4\quad -m-p\le -A+b,\\
5&y-g-3u+3p\le0,&6\quad m+4p\le2+2\xi,\\
7&3s-y\le0,&8\quad (2a-1)(g+u)\le(2a-1)(A-\xi),\\
9&m-P_d+a(g+u)\le a(A-\xi).&
\end{array}
\]
For \(d=2\) rows 10 and 11 are \(p-u-X+y\le1/2,\ 2s-X\le0\); for \(d=3\) they are \(2p-u-X+y\le1,\ s-X\le0\). These are (3),(4) and the bounds on normal directions, together with (1).
Each row of the following table gives \((d,a,j)\), the nonzero \((i,\lambda_i)\) to sum row \(i\) with weight \(\lambda_i\), and the resulting upper bound for \(D_j\).
\[
\begin{array}{ccc|l|l}
d&a&j& (i,\lambda_i)&\sum_i\lambda_i\,\mathrm{RHS}_i\\\hline
2&1&1&(3,1/2),(4,4/3),(5,1/3),(8,1/2),(9,5/6),(10,1/3),(11,1/2)
 &11/12-11\xi/6+4b/3\\
2&0&1&(2,2),(3,5/2),(4,4),(5,1),(9,3/2),(10,1),(11,1/2)
 &5/4-5\xi/2+4b\\
3&1&1&(3,11/19),(4,18/19),(5,6/19),(7,4/19),(8,11/19),(9,7/19),(11,7/19)
 &33/38-29\xi/19+18b/19\\
3&0&1&(2,9/7),(3,2),(4,18/7),(5,6/7),(7,1/7),(9,4/7),(11,4/7)
 &15/14-2\xi+18b/7\\
4&1&1&(3,17/30),(4,4/5),(5,4/15),(7,1/3),(8,17/30),(9,7/30)
 &17/20-41\xi/30+4b/5\\
4&0&1&(2,1),(3,5/3),(4,2),(5,2/3),(7,1/3),(9,1/3)
 &1-5\xi/3+2b\\
2&1&2&(1,22),(3,27),(4,36),(8,5),(9,9),(10,4),(11,5)
 &19/2-19\xi+36b\\
2&0&2&(1,8),(2,14),(3,27),(4,36),(9,9),(10,4),(11,5)
 &19/2-19\xi+36b\\
3&1&2&(1,22),(3,28),(4,32),(7,2),(8,6),(9,4),(11,4)
 &9-16\xi+32b\\
3&0&2&(1,12),(2,10),(3,28),(4,32),(7,2),(9,4),(11,4)
 &9-16\xi+32b\\
4&1&2&(1,52/3),(2,6),(3,88/3),(4,32),(7,10/3),(9,8/3)
 &9-44\xi/3+32b\\
4&0&2&(1,44/3),(2,26/3),(3,88/3),(4,32),(7,10/3),(9,8/3)
 &9-44\xi/3+32b
\end{array}
\]
Substitute \(b=(\xi-3/10)/4\). For every \(D_1\) bound the sum with \(2b\) decreases strictly on \([3/10,37/40]\) from a value \(\le1/2\). Its sum with \(8b\) is less than \(5/4\) at both endpoints. Every \(D_2\) bound decreases from a value \(\le23/5\). This proves (8).

Since \(p-u\ge-b\), (8) implies
\[
 \max\{b,(k_0-8(p-u))/5\}<
 \min\{1/4,(1/2-k_0-s)/2\} .
\]
Indeed \(b\le5/32<1/4\), \(k_0-8(p-u)\le D_1+8b<5/4\); comparison with the second upper endpoint uses \(D_1+2b<1/2\) and \(D_2<5\), respectively. Fix \(\omega\) strictly between these endpoints for the limiting bin. All of its pieces at sufficiently large \(R\) satisfy the intrinsic comparison with a fixed gap. Cover the actual phase span of each piece by \(O(1+R^{u-\omega+o(1)})\) fine intervals. The generalized (5) yields
\[
 p\le [u-\omega]_++[k_0+3\omega]_+/8 .
\]
If \(u\le\omega\), the right side is at most \((1/2+3/4)/8<3/10\) by (8).
If \(u>\omega\), then \(u-\omega<p\) by \(p-u\ge-b\) and \(\omega>b\); also \(u-\omega+(k_0+3\omega)/8<p\) by the choice of \(\omega\). Both cases contradict the inequality. Summing the bins gives the small-section exponent \(A-b\). The large-section bound of (1) gives exponent \(A-5/32\le A-b\). For \(\xi>37/40\), subdivide to \(\xi'=37/40\) and apply this bound to the inherited hyperplanes. Finally \(b/4=(\eta-3/40)/4\) and \(b(37/40)/4=5/128\). \(\square\)

[PROVED] The scalar inequalities (3),(4) and the comparison used for (7) permit mass exponent \(A\) for every \(0<\xi\le 3/10\). Indeed, for \(1/5\le\xi\le3/10\) take
\[
 d=2,\quad g=11/10,\quad y=4/5,\quad X=2/5,\quad u=1/5,\quad
 s=1/5,\quad p=3/10,\quad m=6/5.
\]
For \(0<\xi<1/5\) take instead \(u=\xi,\ p=1/10+\xi,\ m=7/5-\xi\) with the same \((d,g,y,X,s)\). Then
\[
 m+p=3/2,\qquad g-y+s=1/2 .
\]
*Proof.* In the first case \(B=0\), \(m=P_2=6/5\), \(g+2u=3/2\), \(y=g+3u-3p\), \(p=1/2+u+X-y\), and \(m+4p=12/5\le2+2\xi\). In the second case \(B=2/5-2\xi\), \(m\le P_2+B\) since \(\xi\le1/5\); \(g+2u\le3/2\), and the same equalities for \(y,p\) hold. Now \(m+4p=9/5+3\xi\le2+2\xi\). In both cases \(u\le\xi\), \(m\le A-\xi\), \(s=\min(y/3,X/2)\); no \(\omega>0\) satisfies \(2\omega<1/2-g+y-s\). \(\square\)
