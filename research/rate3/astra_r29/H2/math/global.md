[PROVED] \(K=\mathbb Q(\sqrt2),\ O=\mathbb Z[\sqrt2],\ N=2^j\).
Let \(Q=\{w\cdot w=4n_j\}\), with the doubled signed numerators of Appendix E,
\(R=2\sqrt{n_j^+}\asymp R'=2\sqrt{n_j^-}\asymp N^{1/4}\).
For a real two-plane \(\Pi\), put
\[
 X=X_j(\Pi,A)=\{w\in (2\mathcal O)\cap Q(K):\ |P_{\Pi^\perp}w^+|\le C R^{1-A}\},
 \qquad 4/3<A<2,\quad a=A/4 .
\]
For an absolutely irreducible surface divisor \(V\) of degree \(\le D\) on the projective shell meeting the affine chart, uniformly in \(V,\Pi\),
\[
 \#(X\cap V)\le
 \begin{cases}
 R^{2-9A/20+o(1)}=N^{1/2-9a/20+o(1)}, & V\text{ a hyperplane section},\\
 R^{2-A/2+o(1)}=N^{1/2-a/2+o(1)}, & V\text{ a nonlinear divisor}.
 \end{cases}                                                     \tag{1}
\]
Here and below plane occupancy is \(R^{o(1)}\) by E5 since three distinct points on a sphere in an affine plane span it. Constants may depend on \(D,A,C\).

*Proof.* Let \(P\subset O^k\) have full affine rank and polynomial coordinate heights. Suppose its difference widths in orthogonal frames at the two embeddings are \(W_1,\ldots,W_k\) and \(O(R)\) in every direction respectively, with \(R^{-O(1)}\le W_i\le R^{O(1)}\). For a row \(l\in O^k\) measure its first embedding in the first frame scaled by \(W_i\), its conjugate scaled by \(R\), using Euclidean length for the pair. The resulting lattice has covolume \(\asymp R^k\prod W_i\). If the widths are given after an invertible real change with matrix and inverse bounded, the same assertion holds with fixed-factor changes in covolume, using the transpose of that matrix on the forms. The successive Euclidean minima \(b_1\le\cdots\le b_{2k}\) have product \(\ll R^k\prod W_i\). In an orthonormal flag of shortest independent vectors, divide coordinate \(i\) by \(b_i\). The rescaled lattice has minimum at least one, by the last nonzero coordinate, and hence covolume bounded below by packing. The first \(2i-1\) independent vectors have \(K\)-rank at least \(i\). Choose independent integral forms with lengths \(L_i\le b_{2i-1}\). Each takes a nonzero integral value on some difference and both values there are \(O(L_i)\), whence \(L_i\gg1\). Order the new coordinates \(z_i=l_i(w-w_0)\) with
\[
 |z_i^\pm|\le R^{t_i/2},\qquad t_1\ge\cdots\ge t_k\ge0,\qquad
 \sum t_i\le\log_R(R^k\textstyle\prod W_i)+O(1/\log R).             \tag{2}
\]
The forms and their inverses have polynomial height by the width bounds, adjugation and the integral determinant norm.

For a nonlinear \(V\), if \(X\cap V\) has affine rank at most three, a hyperplane through it cuts \(V\) properly. Its bounded-degree curves in the original coordinates, of both-place size \(O(R)\), contain \(R^{1/2+o(1)}\) points by S4al, algebra (B),(C) and E5. Otherwise apply (2) with \(k=4\) and widths \(O(R,R,Re,Re)\), \(e=R^{-A}\). The new shell remains a nonsingular ellipsoid with positive definite quadratic part at both places. Put \(u=t_2,v=t_3,s=t_4,T=2u+v+s\le8-2A+o(1)\).
A non-\(K\)-stable component meets its distinct conjugate along bounded-degree curves. A stable component either contributes only such curves or has an integral equation on the shell of polynomial height, by S4al, algebra, divisor decomposition. The curves contribute \(R^{u/4+o(1)}\). For a stable component of degree \(m\ge4\), S4al, global (2),(7),(8), reduction (1), and the curve-slicing inequality in packets (2) give exponents
\[
 m=4:\ (u+s)/2;\qquad
 m\ge6:\ \min\!\left\{s+u/4,\ \max\!\left((u+v)/\sqrt m,\ (u+v)/(2\sqrt m)+u/4\right)\right\}.
\]
These estimates use only the transformed coordinates, plane occupancy and the given surface equation. Each exponent is at most \(T/4\). For \(m\ge6\), \(u+2(u+v)/\sqrt m\le T\). If \(s+u/4>T/4\) then \(3s>u+v\), whence \(T>(7u+4v)/3\ge4(u+v)/\sqrt6\). This proves the nonlinear bound.

For a hyperplane \(H\), assume \(X\cap H\) spans \(H\), so \(H\) has a \(K\)-equation of polynomial height by minors. A zero-radius section costs one point. Write \(r\) for the section radius. First let \(r>R/2\). Fix \(\xi<(3A-4)/2\) sufficiently close to this endpoint, so that \(\xi>0,\ 2\xi<A,\ v_0=6-4A+3\xi>0\). Partition the core circle into \(O(R^{A-\xi})\) arcs of length \(O(\lambda)\) with \(\lambda=eR^\xi\). In an occupied arc fix \(q_0=w_0^+/R\) and let \(T_0\) be the unit core tangent at its midpoint. Every \(q=w^+/R\) in the arc satisfies
\[
 |q-q_0|\ll\lambda,\qquad |P_{T_0^\perp}(q-q_0)|\ll e+\lambda^2\ll e .
\]
In the direction space of \(H^+\) choose orthonormal coordinates \(x,v,y\) for \(q-q_0\), respectively radial in the section at \(q_0\), tangent along the projection of \(T_0\) to the tangent plane when nonzero, and tangent perpendicular to \(T_0\). Then
\[
 |x|\ll\lambda^2,\qquad |v|\ll\lambda,\qquad |y|\ll e,\qquad
 v^2=-2(r/R)x-x^2-y^2 .
\]
Delete the original coordinate of \(w\) with largest absolute first-place unit normal coefficient, obtaining \(Z\in O^3\). The projection on the direction space and its inverse have norms \(\le2\). The deleted coordinate is an affine \(K\)-form in \(Z\). The substituted shell equation \(F\) has positive definite quadratic part at both places and is nonsingular on its projective closure since \(r>0\).

Use the monomials in \(Z\) of degree \(\le d\) with second exponent at most one. They are independent modulo \(F\) by division. Their exponent sums are \((L,I,L)\), \(I=\binom{d+1}{2}\), \(L=(2d+1)I/3\). At the first place scale out the column degrees in \(R\), substitute the bounded affine functions of \((x,v,y)\) for \(Z^+/R\), and eliminate \(v^2\) by the monic displayed relation. The normalized columns are bounded linear combinations of the same number of monomials in \((x,v,y)\) with \(v\)-exponent at most one. Multilinearity and the unscaled conjugate bound give every full integral minor \(\Delta\)
\[
 |N_{K/\mathbb Q}\Delta|\ll_d R^{2(2L+I)}\lambda^{2L+I}e^L
 = R^{(4-3A+2\xi)L+(2-A+\xi)I} O_d(1).
\]
Fix \(d\) large enough that the exponent is negative. The integral norm forces \(\Delta=0\), so every packet on \(H\) lies on a proper degree-\(O_d(1)\) curve cut of \(F\). Interpolation gives a cutting polynomial of polynomial height. Packets of affine rank at most two already cost \(R^{o(1)}\). Otherwise use (2) with \(k=3\) in the retained coordinates, widths \(O(R\lambda^2,R\lambda,Re)\) through the bounded projection, giving
\[
 t_1+t_2+t_3\le v_0+o(1).
\]
For each curve component \(C_1\) of the proper cut, non-\(K\)-stable and planar components cost \(R^{o(1)}\) by intersection with a distinct conjugate and E5 respectively. For every other component S4al, algebra (B),(C) gives \(R^{t_2/4+o(1)}\), embedding the ternary ellipsoid in a quaternary one by adding \(z_4^2\) to its equation and imposing \(z_4=0\).

Also \(L_0=z_3\) is nonconstant on \(C_1\) by nonplanarity. If its function field were \(K(L_0)\), then \(z_1,z_2\) would be rational functions of \(L_0\) and evaluating the shell identity at all sufficiently large real \(L_0\) would contradict boundedness of the first-place ellipsoid. Thus some \(Y\in\{z_1,z_2\}\) lies outside \(K(L_0)\). The \(h=2(d'+1)\) columns \(L_0^iY^b\), \(0\le i\le d',\ b=0,1\), are independent on \(C_1\).
Apply the smooth-prime construction of S4al, algebra (B), on \(C_1\). Up to \(O_{\deg C_1}(1)\) points, assign a good odd \(p\le(\log R)^3\) to each point, with an invertible Jacobian minor modulo \(pO\). For \(P=p^k\) the number of assigned classes is \(\ll P^2 R^{o(1)}\) per prime, and every full minor in one class has norm either zero or at least \(P^{h(h-1)}\). These class and valuation bounds in (B) precede the choice of its evaluation columns and apply to arbitrary integral polynomials. Here the norm upper bound is
\[
 (h!)^2 R^{t_3d'(d'+1)+t_1(d'+1)}.
\]
Given \(\delta>0\), take \(k\) least with \(P^2\ge R^{t_3/2+\delta}\), and \(d'\gg_{A,\delta}1\). All full minors vanish. Independence gives a proper cut of \(C_1\) in each class, of bounded size. Letting \(\delta\downarrow0\) bounds the count by \(R^{t_3/2+o(1)}\). Hence the packet exponent satisfies
\[
 p\le \min(t_2/4,t_3/2)+o(1),\qquad 10p\le 2t_2+t_3+o(1)\le v_0+o(1).
\]
Summing the packets and taking \(\xi\uparrow(3A-4)/2\) gives limiting exponent
\[
 A-(3A-4)/2+(A/2)/10=2-9A/20.
\]

For \(0<r\le R/2\) put \(r=R^{1-g}\). If \(g\le A\), E2 or F4(i) gives at most two phase arcs of total length \(O(\sqrt{e(r/R+e)})\), hence \(O(R^{(A-g)/2})\) arcs of length \(e\) suffice. Within such an arc every difference has size \(O(Re)\). Its section-radial component at a fixed point has absolute value at most \(O(R^2e^2/r)\) by the section sphere equation. The first-place three-volume of the convex hull is therefore \(O(R^4 e^4/r)\). By F2 with primitive normal height \(\gg1\) from (H2), each arc costs \(R^{(6-4A+g)_+/3+o(1)}\). Doubling all numerators changes only absolute constants in F2. The total exponent is at most \(\max(A/2,2-5A/6)\). For \(g>A\) the whole convex hull has three-volume \(O(r^3)\). F2 gives exponent \((2-g)_+\). Both bounds are at most \(2-9A/20\) for \(4/3<A<2\). \(\square\)

[PROVED] For a family of bounded-degree divisors on the shell, let \(M_1,M_2\) count its distinct hyperplane and nonlinear geometric surface components. Let \(E\) count the points of the coarse tube off this union. Uniformly at \(a=3/8\),
\[
 \#X\le E+M_1N^{53/160+o(1)}+M_2N^{5/16+o(1)} .
\]
In particular, for fixed \(\delta>0\),
\[
 E\le N^{3/8-\delta},\qquad M_1\le N^{7/160-\delta},\qquad
 M_2\le N^{1/16-\delta}
 \quad\Longrightarrow\quad
 \#X\le N^{3/8-\delta+o(1)} .
\]
At \(a=2/5\) the corresponding component exponents are \(8/25,3/10\).

*Proof.* Sum (1). \(3/8-53/160=7/160\), \(3/8-5/16=1/16\). \(\square\)

[PROVED] For \(8\mid j\), let \(\widetilde\mu\) be any positive lift to \(Q(\mathbb R)\) of either pole control \(\widetilde A=2I,\rho_j\). In coordinate order with the pole fibre \(\mathcal F=\{w_3=w_4=0\}\cap Q(\mathbb R)\), put
\[
 H=\{w_3=0\},\qquad V=Q\cap\{w_3=w_4^2\},\qquad
 \Pi=\{w_3=w_4=0\},\qquad \mathcal T=\{|P_{\Pi^\perp}w|\le C R^{1-A}\}.
\]
Then \(V\) is geometrically integral of degree four and
\[
 \min\{\widetilde\mu(H\cap\mathcal T),\widetilde\mu(V\cap\mathcal T)\}
 \ \ge\ \widetilde\mu(\mathcal F)\ \gg\ N^{1/2}/(j+3).
\]

*Proof.* The pole coefficients in state-count normalization are \(\sqrt N\) and \(1+3b\sqrt N/(j+3)\), \(0<b<1\), respectively (S4al, main, pole controls). Orbit normalization costs at most a constant factor. Both sections contain \(\mathcal F\). Eliminating \(w_3\) gives the affine equation \(uv=4n_j-z^2-z^4\), \(u=w_1+iw_2,\ v=w_1-iw_2,\ z=w_4\), irreducible over \(\bar K\) by primitivity as a linear polynomial in \(u\). At infinity the two homogenized quadrics have only the conic \(x_0=w_4=w_1^2+w_2^2+w_3^2=0\). Hence the projective closure has degree four by the complete-intersection degree formula for the two quadrics and generic reducedness on the affine chart. \(\square\)

[PROVED] Let \(\mathcal P\subset O^4\) lie on a nonsingular affine ellipsoid over \(K\) with positive definite quadratic parts at both places, polynomial coordinate heights and real plane occupancy \(R^{o(1)}\). Suppose that the coordinate diameters at both places are \(\ll R^{t_i/2}\), with \(O(1)\ge t_1\ge t_2\ge t_3\ge t_4\ge0\). For every union \(\mathcal C\) of curves on the ellipsoid of bounded total degree,
\[
 \#(\mathcal C\cap\mathcal P)\le R^{\min(t_2/4,t_3/2)+o(1)}.       \tag{3}
\]

*Proof.* Translate by one integral point. S4al, algebra (B),(C), gives the \(t_2/4\) bound. Reduce to a geometrically integral nonplanar \(K\)-curve \(C\) as in (1). At least one of \(z_3,z_4\), say \(L_0\), is nonconstant on \(C\), since two fixed coordinates define a plane. If all four coordinates belonged to \(K(L_0)\), evaluation of their rational functions at sufficiently large real \(L_0\) would give points of the ellipsoid with unbounded coordinate \(L_0\). Hence some coordinate \(Y\notin K(L_0)\). The independent columns \(L_0^iY^b\), \(0\le i\le d'\), \(0\le b\le1\), and smooth classes from the proof of (1) give \(R^{t_3/2+o(1)}\). \(\square\)

[PROVED] In a radius-\(N^{-3/8}\) Hopf cap let \(\mathcal B\) be a cover by \(O(N^{1/20})\) radius-\(N^{-2/5}\) Hopf caps. Let \(e_B\) count doubled signed numerators projecting to \(B\) and outside a chosen union of bounded-degree surface divisors. Write \(h_B,s_B\) for its numbers of hyperplane and nonlinear components. Then
\[
 \#(D_j\cap{\textstyle\bigcup}\mathcal B)
 \ll \sum_{B\in\mathcal B}\!\left(e_B+
          h_B N^{8/25+o(1)}+s_B N^{3/10+o(1)}\right).
\]
In particular
\[
 \max_{B\in\mathcal B}(h_B+s_B)=N^{o(1)},\qquad
 \max_{B\in\mathcal B}e_B\le N^{8/25+o(1)}
 \quad\Longrightarrow\quad
 \#(D_j\cap{\textstyle\bigcup}\mathcal B)\le N^{37/100+o(1)}.
\]

*Proof.* A maximal separated net at spacing \(N^{-2/5}\) in the coarse cap has cardinality \(O((N^{2/5-3/8})^2)=O(N^{1/20})\) by disjoint half-radius caps. The Hopf preimage of each cap is contained in a tube of width \(O(N^{-2/5})\) about its central fibre. Apply (1) on each tube to the selected components, count the remaining points by \(e_B\), and use \(8/25+1/20=37/100\). \(\square\)

[PROVED] Suppose \(0<\epsilon\le1/8\), \(c=3/8\), and \(C_j(2^{-cj})\le2^{(c-\epsilon)j+o(j)}\). Then every \(\alpha<(1+\epsilon)/c\) is a two-round rate. The same implication holds for all rounds with the uniform exact-cost coset tube count in place of \(C_j\). Thus the preceding \(37/100\) sufficient bound at every centre would give every \(\alpha<67/25\).

*Proof.* Set \(s=c/(1+\epsilon)\). At radius \(d2^{-st}\) for fixed \(d>0\), choose \(j=st/c+O_d(1)\) with \(d2^{-st}\le2^{-cj}\), of the required parity for states. The checked parity-ball prefix bound (S4al, main (2)) gives \(C_t(d2^{-st})\ll2^{t-j}C_j(2^{-cj})\). For exact-cost words, split a minimal word after \(t-j\) costly gates. The two factors have minimal costs \(t-j,j\), and the prefix acts by a left isometry taking a coset tube to another coset tube. There are \(O(2^{t-j})\) prefixes: commute cliffords to the right of the Pauli-axis \(\pi/4\) rotations, absorbing negative signs by Clifford quarter-turns; a repeated adjacent axis shortens the word. There are at most \(3\cdot2^{t-j-1}\) axis sequences for positive length and \(24\) final cliffords. Both counts have exponent at most
\[
 1-(1-c+\epsilon)s/c=s .
\]
The given Gibbs lemma at cutoff \(\lceil\alpha\log_2(Q-1)\rceil\), as in (2) of \(\mathrm{gluing.md}\), gives every \(\alpha<1/s\). For \(c-\epsilon=37/100\) one has \(\epsilon=1/200\) and \(1/s=67/25\). \(\square\)
