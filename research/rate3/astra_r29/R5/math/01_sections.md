[PROVED] \(K=\mathbb Q(\sqrt2),\ A=\mathbb Z[\sqrt2],\ s=\sqrt2,\ x^\pm=\sigma_\pm x,\ h(x)=|x^+||x^-|\), with Euclidean norms also on exterior powers and \(o(1)\) taken as \(t\to\infty\). Put
\[
 \mathcal O=A+A(1+i)/s+A(1+j)/s+A(1+i+j+k)/2,\qquad
 \mathcal O^*=\{z\in K^4:z\cdot\mathcal O\subset A\},
\]
\[
 n_{2j}=2^j,\quad n_{2j+1}=(2+s)2^j,\quad
 R=\sqrt{n_t^+},\quad R_-=\sqrt{n_t^-}\asymp R,\quad
 \mathcal S_t=\{w\in\mathcal O:w\cdot w=n_t\},\quad q=w^+/R .
\]
For primitive \(m\in A^4,\ V=m^\perp,\ n\in V\cap\mathcal O^*\) primitive in \(\mathcal O^*\), let \(E\subset\mathcal S_t\cap\{n\cdot w=b\}\).
If \(P_{V^+}E^+\) lies in an \(O(L)\times O(S)\) rectangle in its affine section plane, then
\[
 |E|\ll R^{o(1)}\left(1+\sqrt{LSR^2h(m)/h(n)}\right). \tag{S1}
\]

*Proof.* Rounding the coefficients of an element of \(K\) in \(1,s\) gives absolute norm error at most \(1/2\), hence \(A\) is Euclidean. Use \(V^\pm=\operatorname{span}_{\mathbb R}\sigma_\pm V\), \(\Delta(\Lambda)=\operatorname{covol}_{\operatorname{span}_{\mathbb R}\Lambda}\Lambda\) in the two embeddings, and \(P_V\) for the \(K\)-orthogonal projection. Put
\[
 \Gamma=P_V\mathcal O,\qquad D=V\cap n^\perp,\qquad M=\Gamma\cap D,\qquad
 M^\vee=\{\ell\in D:\ell\cdot M\subset A\}.
\]
Since \(A^4\subset\mathcal O\subset\tfrac12 A^4\), primitivity of \(m\) gives \(Am\subset \mathcal O\cap Km\subset\tfrac12 Am\). Hence \(\Delta(\mathcal O\cap Km)\asymp h(m)\). In an orthogonal projection with rational kernel, adjoining lifts of a basis of the image lattice to a basis of the kernel lattice gives a block triangular volume determinant. Thus \(\Delta(\Gamma)\asymp 1/h(m)\). The ideal \(n\cdot\Gamma=n\cdot\mathcal O=A\), since a generator \(c\) gives \(n/c\in\mathcal O^*\cap Kn=An\). Inside \(V\), projection of \(\Gamma\) onto \(Kn\) consequently has covolume \(2s/h(n)\). Thus
\[
 \Delta(M)=\Delta(\Gamma)h(n)/(2s)\asymp h(n)/h(m). \tag{G3a}
\]
The Euclidean pairing of embedded vectors is \(\operatorname{Tr}_{K/\mathbb Q}(x\cdot y)\). The trace dual of \(A\) is \((2s)^{-1}A\), by pairing with \(1,s\). Since \(AM=M\), the Euclidean dual of \(M\) is the embedded \((2s)^{-1}M^\vee\) (a trace-dual basis spans the real dual). In \(K\)-dimension two,
\[
 \Delta(M^\vee)=|N(2s)|^2/\Delta(M)=64/\Delta(M).
\]
For \(L,S>0\), let \(Y=C\sqrt{LSR^2/\Delta(M)}\). Take in \(D^+\) the rectangle of half-widths \(Y/L,Y/S\) in the two given directions, and in \(D^-\) the disk of radius \(1/R\). The product body \(B\) has \(\operatorname{vol}(B/2)=\pi Y^2/(4LSR^2)>\Delta(M^\vee)\) for fixed large \(C\). Integrating \(\sum_{v\in M^\vee}{\bf1}_{B/2}(z+v)\) over a fundamental domain gives two distinct congruent points of \(B/2\), hence \(0\ne\ell\in B\cap M^\vee\). For fixed \(w_0\in E\),
\[
 f(w)=\ell\cdot(w-w_0)=\ell\cdot P_V(w-w_0)\in A,\qquad
 |f(w)^+|\ll Y,\qquad |f(w)^-|\le 2R_-/R .
\]
(H3) gives \(O(1+Y)\) values. Each fixes, together with \(n\cdot w=b\), an affine two-plane since \(0\ne\ell\perp n\). A line meets the sphere in at most two points. Thus three distinct fibre points span their plane and E5 gives \(R^{o(1)}\) points, uniformly. E5 applies to the fixed-norm shell by its doubled integral differences, both-place size \(O(R)\), and norm equation. The empty set is immediate. A zero side follows by enlargement and a limit. \(\square\)

[PROVED] Put \(a=8/5,\ e=R^{-a},\ \Pi\in\operatorname{Gr}_2(\mathbb R^4),\ C_0>0\) fixed, and
\[
 \mathscr X=\{w\in\mathcal S_t:|P_{\Pi^\perp}q|\le C_0e\},\qquad
 \theta=\arg P_\Pi q
\]
in an orthonormal basis of \(\Pi\). Partition the circle into \(J\) of lengths \(\asymp eR^\xi,\ 0\le\xi\le1/5\). Let \(\mathcal E_J\) consist of at most \(R^{o(1)}\) subsets of the packet, each in a first-place affine hyperplane. Uniformly for fixed length-comparison constants and fixed multiplicity majorant,
\[
 \sum_J\sum_{E\in\mathcal E_J}|E|^k\le R^{a-\xi+3k\xi/4+o(1)}
 \qquad (1\le k\le4). \tag{S2}
\]

*Proof.* There are \(R^{a-\xi+o(1)}\) sets. For the fourth moment the target is \(a+2\xi\). Empty sets contribute zero. Sets with first-place affine rank \(\le2\) have size \(R^{o(1)}\) by E5. At rank three, minors give the same rank over \(K\). A primitive \(n\in\mathcal O^*\) on the normal line gives \(n\cdot w=b\in A\). For three independent differences, twice the Hodge dual of the wedge of their doubles lies in \(2A^4\cap Kn\subset An\), and has height \(O(R^6)\). Thus (H2) gives
\[
 1\le h(n)=R^y\ll R^6.
\]
Orient \(\nu=\pm n^+/|n^+|\) with \(\nu\cdot q=c\ge0\). The section radius is \(r=R\sqrt{1-c^2}\). At \(r=0\) the section is a singleton. At \(r\le R^{-1}\), each doubled coordinate difference is integral with widths \(O(R^{-1}),O(R)\) and has \(O(1)\) possible values by (H3). Otherwise \(r=R^{1-g},\ 0\le g<2\).

For phase diameter \(O(eR^u),\ 0\le u\le \xi+O(1/\log R)\), put \(L=R^{1-a+u},\ S=R^{1-a}\). The planar projection is \(R(1+O(e^2))(\cos\theta,\sin\theta)\). Its displacement from the midpoint tangent segment of length \(O(L)\) is \(O(L^2/R+Re^2)\ll S\), and the two transverse coordinates are \(O(S)\). Every difference has length \(O(L)\) and every two-fold wedge is \(O(LS)\), by expansion about the same tangent direction. For \(d=w^+-w_0^+\) in the section and its outward radial unit vector \(\omega=(w_0^+-Rc\nu)/r\), one has
\[
 \omega\cdot d=-|d|^2/(2r).
\]
Expanding a three-fold determinant along \(\omega\) gives \(O(L^3S/r)\), since projection onto the section tangent two-plane contracts two-fold wedges. For three differences \(d_i\) from \(w_0^+\) of maximal absolute determinant \(D_0>0\), all \(w^+-w_0^+\) have coefficients in \([-1,1]^3\) in this basis by Cramer's rule. Thus \(D_0\ll\min(L^3S/r,r^3)\), and the convex hull has 3-volume \(O(D_0)\). At smaller rank use E5. For the F2 inequality here, \(M_0=\mathcal O\cap n^\perp\) has \(\Delta(M_0)\asymp h(n)\) by projection onto \(Kn\) as in (G3a), and \(\Delta(M_0^\vee)=8^3/\Delta(M_0)\). Take \(|\ell^+\cdot d_i|\le Y\ (1\le i\le3),\ |\ell^-|\le R^{-1}\), with \(Y=C R(D_0/h(n))^{1/3}\). The half-body volume is \(\asymp Y^3/(D_0R^3)>\Delta(M_0^\vee)\) for large fixed \(C\). The argument of (S1) gives a nonzero dual form, at most \(O(1+Y)\) values on differences by (H3), and a plane at each value by independence from \(n\). E5 therefore gives, for \(R^p\) points of positive limiting size exponent,
\[
 \begin{split}
 R^p&\ll R^{o(1)}\left(1+R\left(\frac{\min(L^3S/r,r^3)}{R^y}\right)^{1/3}\right),\\
 y&\le g-\tfrac25+3(u-p)+o(1),\qquad y\le6-3g-3p+o(1).
 \end{split} \tag{S3}
\]
Indeed \(3+3\log_R L+\log_R S-\log_R r=g-2/5+3u\).

Split each set at extrema of \(\cos(\theta-\arg P_\Pi\nu)\) when \(P_\Pi\nu\ne0\), with any origin otherwise. This costs a constant by \((\sum_{j=1}^h b_j)^4\le h^3\sum b_j^4\). For a piece of diameter \(\ell\), use \(u=[\log_R(\ell/e)]_+\) if \(g\le a\), and \(u=0\) if \(g>a\), with \(u=0\) also for a singleton. Bin \(g,y,u,p=\log_R|E_{\rm piece}|\) at mesh \(v=(\log R)^{-1/2}\). All are bounded, since the four doubled coordinates have \(O(R^2)\) choices each by (H3). There are \(O((1+v^{-1})^4)\) bins. Along any sequence, pass to a subsequence of bins of largest contribution, with convergent parameters (also \(\xi\) if varying). Write their limits with the same letters. If \(p\le3\xi/4\), then the contribution is at most \(R^{a-\xi+4p+o(1)}\), as required, including \(\xi=p=0\). Hence take \(p>3\xi/4\). Applying (S3) first with the entire packet width \(u=\xi\) to the piece gives \(g\ge2/5-3\xi/4\ge1/4\) in the limit. In particular for all such pieces
\[
 |q-\nu|^2=2(1-c)\le2R^{-2g},\quad |P_{\Pi^\perp}\nu|\ll R^{-g}+e,\quad
 A_0=|P_\Pi\nu|=1-o(1).
\]
Here and in the geometric inequalities before passage to exponents, powers use the individual \(g,y,u,p\). Put \(\theta_n=\arg P_\Pi\nu\). The section equation gives
\[
 |A_0\cos(\theta-\theta_n)-c|\ll e(R^{-g}+e).
\]
If \(g\le a,\ \ell>e\), monotonicity gives an endpoint cosine difference at least \(1-\cos\ell\gg\ell^2\). Hence \(\ell^2\ll eR^{-g}\). At an intermediate phase the sine has absolute value \(\ll eR^{-g}/\ell\). The distance of any phase in the piece to \(\theta_n+\pi\mathbb Z\) is \(\ll\ell+eR^{-g}/\ell\ll R^{-g-u}\). If \(g\le a,\ell\le e\), the same bound holds with \(u=0\) by \(|q-\nu|\). If \(g\ge a\) every phase is within \(O(R^{-g})=O(e)\) of the normal phase, by the same inequality and the lower bounds on the projected lengths, so \(u=0\) is admissible up to constants. Split bins at \(g=a\) if necessary.

One normal modulo units fixes the phase modulo \(\pi\), even when the offsets vary. Counting disjoint partition intervals meeting the two arcs and using the list multiplicity gives at most \(R^{B+o(1)}\) pieces per such normal, where at the limits
\[
 \begin{array}{ll}
 g\le a:&g\le a-2u,\quad 0\le u\le\xi,\quad
 B=[a-g-u-\xi]_+,\quad g+B\le a-2u,\quad 2g-a+B\le a-4u,\\
 g\ge a:&u=B=0 .
 \end{array} \tag{S4}
\]
For \(B>0\), \(g+B=a-u-\xi\le a-2u\). For \(B=0\) use the bound on \(g\). Adding \(g-a\le-2u\) gives the second inequality.

Balance normals by (H1). With \(\gamma=\min(g,a)\) they lie, taking bin extrema, in the product body
\[
 |P_\Pi v^+|\le R^{y/2+o(1)},\quad |P_{\Pi^\perp}v^+|\le R^{y/2-\gamma+o(1)},\quad
 |v^-|\le R^{y/2+o(1)} .
\]
Let \(V\) be the \(K\)-span of the body's \(\mathcal O^*\)-points, \(d=\dim_K V\). Take \(d\) fixed along the subsequence. At \(d=1\), \(V\cap\mathcal O^*=An\) has one primitive direction modulo units (G2). For \(d\ge2\) let \(R^X=h(v_1\wedge\cdots\wedge v_d)\) for an \(A\)-basis of \(V\cap A^4\), with \(X=0\) at \(d=4\). A wedge of \(d\) independent integral body points is an \(A\)-multiple of this basis wedge, so \(0\le X\le dy+o(1)\) by (H2). In the two embeddings the columns \(v_i,sv_i\) have covolume \((2s)^dR^X\), by factoring the two real basis volumes. The inclusions \(2A^4\subset\mathcal O^*\subset A^4\) change this by a bounded index. At \(d=3\) the saturated module is a direct summand of \(A^4\) (its quotient is torsion-free over the PID \(A\)). Extension to a basis makes its Hodge dual a primitive normal \(m\in A^4\), of height \(h(m)=R^X\).

The dimension of \(V^+\cap\Pi^\perp\) is at least \(d-2\). Along \(d-2\) orthonormal axes there, the first-place section has widths \(O(R^{y/2-\gamma+o(1)})\). Along its other axes and at the second place the widths are \(O(R^{y/2+o(1)})\). Its two-place volume is \(\ll R^{dy-(d-2)\gamma+o(1)}\). Choose \(d\) independent body points \(b_j\). They and \(sb_j\) are \(2d\) real independent by the two embedding ranks and the invertible scalar matrix \(\left(\begin{smallmatrix}1&s\\1&-s\end{smallmatrix}\right)\). Their lattice has a fundamental parallelepiped inside a fixed dilate of the sectional body. Its translates by the points in one coset have disjoint interiors in a fixed dilate. Multiplication by the coset index cancels the sublattice covolume. Thus the number of normal directions is at most \(R^{P_d+o(1)}\) with
\[
 (P_1,P_2,P_3,P_4)=(0,\,2y-X,\,3y-\gamma-X,\,4y-2\gamma). \tag{S5}
\]

For \(g\le a\) put \((L_0,S_0)=(L,S)\). For \(g>a\) put \((L_0,S_0)=(r,r)\). At \(d=2\), \(P_Vw\) lies on an affine line. For \(\Gamma=P_V\mathcal O\), \(\Gamma^\vee=V\cap\mathcal O^*\) by \(\ell\cdot P_Vw=\ell\cdot w\) on \(V\), hence \(\Delta(\Gamma)\asymp R^{-X}\) by trace duality. The kernel of \(n\cdot\Gamma=A\) is \(A\kappa\). Projecting onto \(Kn\) gives \((2s)h(\kappa)=\Delta(A\kappa)=\Delta(\Gamma)h(n)/(2s)\), so \(h(\kappa)\asymp h(n)R^{-X}\), as in G3(b). The image diameters are \(O(L_0),O(R)\) at the two places. By (H3) there are \(O(1+L_0 R/h(\kappa))\) images. Fibres are in translates of \(V^\perp\), hence E5 applies. At \(d=3\), \(P_Vw\) is in \(P_V\{n\cdot w=b\}\), an affine plane in \(V\). Projecting the approximating segment orthogonally onto this affine plane gives a segment of length \(O(L_0)\) within distance \(O(S_0)\) of all the images. For \(g>a\) use their diameter \(O(r)\). Apply (S1). As \(p>0\), these give
\[
 d=2:\ p\le 1+\log_R L_0+X-y,\qquad
 d=3:\ 2p\le2+\log_R(L_0S_0)+X-y \tag{S6}
\]
at limiting exponents (or with \(o(1)\) before elimination).

The bin exponent is \(\le P_d+B+4p\). Substitution of (S3),(S6) into (S5), and then (S4), gives
\[
\begin{array}{c|c|c}
 d\ (g\le a) & P_d\text{ upper bound}&P_d+B+4p\text{ upper bound}\\ \hline
 1&0&a+2u+(g-a)/3\\
 2&g+4u-4p&a+2u\\
 3&g+7u-8p&a+5u-4p\\
 4&2g-a+12u-12p&a+8u-8p
\end{array}
\qquad
\begin{array}{c|c}
 d\ (g\ge a) & P_d+4p\text{ upper bound}\\ \hline
 1&4(2-g)\\
 2&8-4g\\
 3&16-a-8g-4p\\
 4&24-2a-12g-8p .
\end{array}
\]
At rank three \(P_3\le2y-\gamma+2+\log_R(L_0S_0)-2p\). At rank one use \(y\ge0\) in (S3). The first table is \(\le a+2\xi\) since \(p\ge3\xi/4,\ u\le\xi\). The second is \(\le a\) since \(g\ge8/5\). The subpower bin count preserves the bound. Finally, for \(1\le k\le4\), Hölder gives the exponent
\[
 (1-k/4)(a-\xi)+(k/4)(a+2\xi)=a-\xi+3k\xi/4 .
\]
All estimates used only dimensions of real intersections with \(\Pi^\perp\). \(\square\)

[PROVED] For fine phase intervals \(F\) of lengths \(\asymp e\), put \(A_F=\#\{w\in\mathscr X:\theta(w)\in F\}\). Then
\[
 \sup_{\Pi,(F)}\sum_F A_F^4\le R^{8/5+o(1)} . \tag{S8}
\]

*Proof.* With \(v=(\log R)^{-1/2}\), subdivide each \(F\) at spacing \(eR^{-v}\) and the transverse disk in unit coordinates at square spacing \(eR^{-2v}\). There are \(O(R^{5v})\) boxes per \(F\). Write \(q=(\sqrt{1-|z|^2}\cos h,\sqrt{1-|z|^2}\sin h,z)\) in the midpoint frame. Since \(|z|\ll e\), the oscillation of the first component is \(O((eR^{-v})^2+e(eR^{-2v}))\). For four differences of numerators the row widths at \(+\) and at \(-\) are respectively
\[
 O(R^{1-2a-2v}),\ O(R^{1-a-v}),\ O(R^{1-a-2v}),\ O(R^{1-a-2v});
 \qquad O(R),\ O(R),\ O(R),\ O(R).
\]
The ordinary determinant \(\Delta\in 2^{-4}A\) therefore has \(|N\Delta|\ll R^{8-5a-7v}=\exp(-7\sqrt{\log R})<2^{-8}\) eventually. Thus \(\Delta=0\). Every box lies in a real affine hyperplane. Apply (S2) with \(\xi=0,k=4\) to its box sets in each \(F\), and then
\[
 \sum_F A_F^4\ll R^{15v}\sum_{F,B}|E_{F,B}|^4\le R^{a+o(1)} .
\]
\(\square\)
