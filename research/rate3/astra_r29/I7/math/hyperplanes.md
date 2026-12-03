[PROVED] Let \(K=\mathbb Q(\sqrt2)\), \(O=\mathbb Z[\sqrt2]\), \(N=2^j\), \(a=3/8\), \(e=N^{-a}\). Use the order \(\mathcal O\) and norm \(n_j\) of Appendix E. Write \(R_\pm=\sqrt{n_j^\pm}\asymp N^{1/4}\), \(h(w)=|w^+||w^-|\), \(k=(0,0,0,1)\), \(\pi(q)=qk\bar q\) for \(|q|=1\), and \(\Pi_x=\{q:xq=qk\}\) for \(x\in S^2\). For every real affine hyperplane \(H\subset\mathbb R^4\) and fixed \(C>0\),
\[
 A_H=\#\{w\in\mathcal O:w\cdot w=n_j,\quad w^+\in H,\quad
 |P_{\Pi_x^\perp}w^+|\le C R_+ e\}\ \le N^{5/16+o(1)}
 \tag{1}
\]
uniformly in \(x,H\). For a spanning set choose its primitive normal \(n\in\mathcal O^*\), let \(V=Kn+K(nk)\), and put
\[
 \nu=n^+/|n^+|,\quad \alpha=|P_{\Pi_x}\nu|,\quad
 h=h(n)=N^y,\quad H_V=h(u_1\wedge u_2)=N^X
\]
for an \(O\)-basis \((u_1,u_2)\) of \(V\cap O^4\). With
\[
 D_x(e)=\inf_{0\ne z\in O^3}h(z)\bigl(e+|z^+\times x|/|z^+|\bigr)
\]
one has
\[
 1\le H_V\le h^2,\qquad |\pi(\nu)+x|=2\alpha,\qquad
 D_x(e)\le H_V(e+2\alpha).
 \tag{2}
\]
If the section radius in unit coordinates is \(r\ge1/2\), put \(\lambda=\min(\sqrt e,eh^{1/3})\). Then
\[
 A_H\le N^{o(1)}\min\left\{
 1+\lambda^{-1}\sqrt{\frac e{e+\alpha}},\quad
 1+N^{1/2}\frac{H_V}{h}\sqrt{e(e+\alpha)}
 \right\}.
 \tag{3}
\]
If \(0\le r<1/2\) then \(A_H\le N^{3/16+o(1)}\).

*Proof.* By E5 a set of affine dimension at most two has size \(N^{o(1)}\). Otherwise \(H\) has the stated normal by Appendix F. The right action of \(k\) preserves \(\Pi_x,\Pi_x^\perp\) and is an orthogonal complex structure. The involution \(L_xR_k\) has eigenspaces \(\Pi_x,\Pi_x^\perp\) of eigenvalues \(-1,+1\). Hence
\[
 |P_{\Pi_x}\nu|^2=\tfrac12(1+x\cdot\pi(\nu)).
\]
Since \(n,nk\in O^4\), their wedge is a nonzero integral multiple of \(u_1\wedge u_2\), of height \(h^2\). Write \(u_2=u_1(s+tk)\), \(s,t\in K\), and set
\[
 d=\langle u_2,u_1 k\rangle=t(u_1\cdot u_1)\in O\setminus\{0\},\qquad
 z=\operatorname{Im}(u_2\bar u_1)\in O^3 .
\]
Both places give \(|z^\pm|=|d^\pm|=|u_1^\pm\wedge u_2^\pm|\), and \(z^+/d^+=\pi(\nu)\). This proves (2).

Write \(q=w^+/R_+\), \(\nu\cdot q=b\), \(r=\sqrt{1-b^2}\). For any phase interval of length \(e\le L\le\sqrt e\), differences of the corresponding \(q\)'s have size \(O(L)\) and lie within \(O(e)\) of the tangent line to the core at the interval midpoint, since \(L^2\le e\). Hence their pairwise wedges have size \(O(Le)\). Relative to one fixed section point the component of each difference along the section radius is \(O(L^2/r)\) by the sphere identity. Expansion in this direction bounds every triple wedge by \(O(L^3e/r)\), since orthogonal projection contracts pairwise wedges. A maximal triple of differences from the fixed point spans a parallelepiped whose constant dilate contains all the differences by Cramer's rule. F2 and E5 therefore bound the interval count by
\[
 N^{o(1)}\left[1+\left(N^{3/2}L^3e/(rh)\right)^{1/3}\right].
 \tag{4}
\]
An interval of lower affine rank already satisfies this bound by E5. For \(r\ge1/2\), \(L=\lambda\) makes (4) at most \(N^{o(1)}\), since \(N^{3/2}e^4=1\).

Write \(q=\sqrt{1-|z_0|^2}\,u(\theta)+z_0\), where \(u(\theta)\) parametrizes the core circle and \(z_0\perp\Pi_x\), \(|z_0|\le Ce\). The two coordinates of \(P_V u(\theta)\) in the real frame \((\nu,\nu k)\) are \(\alpha(\cos(\theta-\theta_0),\sin(\theta-\theta_0))\) with a choice of orientation. Consequently \(|\alpha\cos(\theta-\theta_0)-b|\ll e\); its solution consists of \(O(1)\) intervals of total length \(O(\sqrt{e/(e+\alpha)})\), by monotonicity between the extrema and \(1-\cos u\gg u^2\) for \(0\le u\le\pi\). Cover by \(\lambda\)-intervals to obtain the first entry of (3).

At the first place \(\big||P_V q|-\alpha\big|\ll e\); at fixed \(\nu\cdot q=b\) the squared second coordinate \((\nu k\cdot q)^2\) thus ranges over an interval of length \(O(e(e+\alpha))\). Therefore \(P_V w^+\) ranges over at most two intervals of length \(O(R_+\sqrt{e(e+\alpha)})\) on its affine line. The conjugate diameter is \(O(R_-)\). By the projected line lattice identity in G3(b), differences belong to an \(O\)-line with generator of height \(\asymp h/H_V\). The norm spacing (H3) bounds the number of values in the two intervals by the second entry of (3) without \(N^{o(1)}\). Every fibre fixes two affine forms and costs \(N^{o(1)}\) by E5.

For \(0<r<1/2\) choose the sign of \(\nu\) so \(b\ge0\). Since \(|q-\nu|\ll r\), one has \(|P_{\Pi_x^\perp}\nu|\ll r+e\), \(\alpha\gg1\) for large \(j\) (indeed \(|q-\nu|\le\sqrt{2(1-\sqrt3/2)}\)). The phase constraint now has right-hand side \(O(e(r+e))\). For \(r\ge e\) it admits \(O(1+\sqrt{r/e})\) arcs of length \(e\); (4) with \(L=e\) gives
\[
 A_H\ll N^{o(1)}(1+\sqrt{r/e})(1+r^{-1/3})\ll N^{3/16+o(1)} .
\]
For \(0<r<e\) the whole first-place convex hull has three-volume \(O(R_+^3r^3)\), so F2 gives \(N^{o(1)}(1+N^{1/2}r)\le N^{1/8+o(1)}\). Radius zero costs at most one.

For \(r\ge1/2\), if \(y\ge3a/2\) then \(\lambda=\sqrt e\) and the first entry of (3) costs at most \(N^{3/16+o(1)}\). Otherwise put \(b_0=-\log_N(\max(e,\alpha))\) and \([u]_+=\max(u,0)\). From (3),
\[
 \log_N\max(1,A_H)\le
 \left[\min\left(a-y/3-(a-b_0)/2,\;1/2+X-y-(a+b_0)/2\right)\right]_++o(1).
 \tag{5}
\]
With \(X\le2y\), the minimum is bounded by its first entry at \(b_0=a\) and by the average of the two entries. This gives
\[
 \min\{3/8-y/3,\ 1/4+y/3\}\le5/16 .
\]
\(\square\)

[PROVED] For spherical-area almost every \(x\), every fixed \(d_0>a/3\), and all sufficiently large \(j\), there exist primitive \(n_j\in\mathcal O^*\) with
\[
 D_x(e)>N^{-d_0},\qquad
 h(n_j)=N^{a/2+o(1)},\quad H_{V_j}=N^{a+o(1)},\quad
 |P_{\Pi_x}(n_j^+/|n_j^+|)|=N^{-a+o(1)} .
 \tag{6}
\]
For these parameters (5) permits \(5/16+o(1)\) and (2) permits \(D_x(e)=N^{o(1)}\).

*Proof.* Take the symmetric product body of vectors with bounds \(Ce^{-1/4}\) on \(P_{\Pi_x^\perp}n^+\) and \(n^-\), and \(Ce^{3/4}\) on \(P_{\Pi_x}n^+\). Its half-dilate has volume exceeding the covolume of \(\mathcal O^*\) for fixed large \(C\), uniformly in \(x,e\). Overlap modulo the lattice gives a nonzero vector in the body. Making it primitive divides its height by a positive integer and preserves \(\alpha\). Thus
\[
 h\ll e^{-1/2},\qquad h\alpha\ll e^{1/2}.
\]
Up to units the number of integral vectors of dimension \(m\) with \(H\le h<2H\) is \(O((1+H)^m)\), by balancing and (H3). A fixed normal gives area \(O(s^2)\) for \(\alpha\le s\) by (2). Thus for every fixed \(\delta>0\) the area with such a normal of height \(h\le e^{-1/2}N^{-\delta}\) and \(h\alpha\ll\sqrt e\) is
\[
 \ll \sum_{H\le e^{-1/2}N^{-\delta}} H^4 e/H^2\ll N^{-2\delta},
\]
with dyadic \(H\ge1\). The area with some \(h\ll e^{-1/2}\) and \(\alpha\le eN^{-\delta}\) is likewise \(O(N^{-2\delta})\). The area of the union over \(j\ge J\) is \(O_\delta(2^{-2\delta J})\). Intersecting the resulting full-measure sets over rational \(\delta>0\), every sequence of such lattice choices satisfies \(h=N^{a/2+o(1)}\) and \(\alpha=N^{-a+o(1)}\).

For \(B\le H_V<2B\), balance the denominator \(d\) in (2) by a unit, multiplying \(z\) by the same unit. There are \(O(1+B)\) choices of \(d\) and \(O(1+B)\) choices of \(z_1\) with \(|z_1^\pm|\le|d^\pm|\). For each choice \(z_2^2+z_3^2=d^2-z_1^2\) has \((2+B)^{o(1)}\) solutions of these sizes by the binary norm divisor bound in the proof of E5 (one solution for zero right-hand side). Thus the number of possible \(\pi(\nu)=z^+/d^+\) is \(O((1+B)^{2+o(1)})\). For \(H_V\le N^{a-\delta}\), \(\alpha\le N^{-a+\delta/4}\), the area of centres is \(O(N^{-3\delta/2+o(1)})\). Summation over \(j\) gives \(X\ge a-o(1)\) almost surely, and (2) gives \(X\le a+o(1)\).

Finally \(D_x(e)\le N^{-d_0}\) implies a vector of height \(h\le2N^{a-d_0}\) making sine of angle \(\ll N^{-d_0}/h\) with the centre. The exceptional area is
\[
 \ll\sum_{H\le2N^{a-d_0}} H^3(N^{-d_0}/H)^2\ll N^{a-3d_0}
\]
when the sum is nonempty. Summation over \(j\) and countable intersection for rational \(d_0>a/3\) prove (6). Substituting \(y=a/2,\ X=b_0=a\) in (5) gives \(5a/6=1/2-a/2=5/16\). \(\square\)

[PROVED] Let \(a=3/8\), \(d_0>a/3\), and fix
\[
 \max\{0,3(a-d_0)/4\}<y<a/2.
\]
For every sufficiently large \(j\) there are \(x_j\in S^2\) and primitive \(n_j\in\mathcal O^*\) such that
\[
 D_{x_j}(e)>N^{-d_0},\qquad
 h(n_j)=N^{y+o(1)},\qquad H_{V_j}=N^{2y+o(1)},\qquad
 e\le |x_j+\pi(\nu_j)|\le 2e .
 \tag{7}
\]
In particular \((d_0,y)=(1/4,33/232)\) satisfies (7).

*Proof.* Put \(e_0=N^{-2y}\). For each centre \(x\) the product-body argument in (6) gives a primitive normal with \(h\ll N^y\), \(h\alpha\ll N^{-y}\). For fixed \(0<\eta<y/4\) the centres admitting such a normal with \(h<N^{y-\eta}\) have area \(O(N^{-2\eta})\) by the dyadic count in (6) with \(e_0\) in place of \(e\). Else \(\alpha\ll N^{-2y+\eta}\). The centres with this angular bound and \(H_V<N^{2y-3\eta}\) have area
\[
 \ll N^{(2y-3\eta)(2+o(1))-4y+2\eta}=N^{-4\eta+o(1)}
\]
by the denominator count in (6). The balls of radius \(O(N^{-2y+\eta})\) about the remaining \(-\pi(\nu)\) therefore cover at least half the sphere in area for large \(j\). There are \(\gg N^{4y-2\eta}\) distinct such centres.

Identify \(O^4\) with \(O[k]^2\) by \(n=A+iB\), \(A,B\in O[k]\) in the quaternion basis. For distinct Hopf images, \(\Delta=A_1B_2-A_2B_1\ne0\); \(|\Delta^+||\Delta^-|\ge1\) by the integral norm of \(\Delta\bar\Delta\in O\). The Hermitian Gram identity and \(|\pi(\nu_1)-\pi(\nu_2)|=2|P_{V_1^\perp}\nu_2|\) give
\[
 |\pi(\nu_1)-\pi(\nu_2)|
 =\frac{2|\Delta^+|}{|n_1^+||n_2^+|}
 \ge\frac{2}{h(n_1)h(n_2)}\gg N^{-2y},
\]
since \(|\Delta^-|\le|n_1^-||n_2^-|\). As \(2y<a\), the chordal annuli of radii \([e,2e]\) about the chosen centres are disjoint for all large \(j\). Their area is \(\gg N^{4y-2\eta-2a}\), whereas the area with \(D_x(e)\le N^{-d_0}\) is \(O(N^{a-3d_0})\) by (6). Choose \(2\eta<4y-3(a-d_0)\). Some annulus contains the required centre, with \(N^{y-\eta}\le h\ll N^y\) and \(N^{2y-3\eta}\le H_V\ll N^{2y}\). Taking \(\eta\downarrow0\) diagonally gives (7). \(\square\)

[PROVED] Fix \(x\in S^2\). Suppose a nonempty family of primitive normals satisfies
\[
 h(n)\le N^{y+o(1)},\qquad \alpha(n)\le N^{-\beta+o(1)},\qquad \beta>2y.
\]
Uniformly, all its members have the same plane \(V=Kn+K(nk)\) for all large \(j\); their number up to units is \(\ll N^{2y+o(1)}/H_V\). In particular \(H_V=N^{2y+o(1)}\) permits only \(N^{o(1)}\) directions. Each such \(n\) has at most
\[
 O\bigl(1+N^{1/2}h(n)(e+\alpha(n))\bigr)
 \tag{8}
\]
offsets \(n\cdot w\) on the tube. At \(y=33/232\), \(\beta=a\), \(H_V=N^{2y+o(1)}\), (8) gives \(N^{31/116+o(1)}\) offsets in total.

For \(0\le u\le3/32\), the points on all homogeneous sections of normal height \(\le N^u\) satisfy the uniform incidence bound
\[
 \sum_{\substack{n\in\mathcal O^*_{\rm prim}/O^\times\\h(n)\le N^u}}
 \#\{w\in\mathcal O:w\cdot w=n_j,\ n\cdot w=0,\ |P_{\Pi_x^\perp} w^+|\le C R_+e\}
 \ \le\ N^{\max(4u,\,1/8+u)+o(1)} .
 \tag{9}
\]

*Proof.* By (2) the points \(\pi(\nu)\) of the family lie within \(O(N^{-\beta+o(1)})\) of \(-x\). The separation in (7) for distinct images is \(\gg N^{-2y-o(1)}\). Equal images have the same complex line; its \(K\)-plane is \(V\) since it is defined over \(K\).

In a layer \(h=N^{y+o(1)}\), balance the representatives by units. For \(b=-\log_N\max(e,\alpha)\) in a bin of width \(o(1)\), take the symmetric product body with bounds \(N^{y/2+o(1)}\) on \(P_{\Pi_x^\perp}n^+,n^-\) and \(N^{y/2-b+o(1)}\) on \(P_{\Pi_x}n^+\) at the outer endpoints. For counting only in \(V\) with \(h\le N^{y+o(1)}\), omit the angular restriction. In either case the body and \(O^4\) are invariant under right multiplication by \(k\). Its integral points span a \(K\)-space of dimension \(m=0,2,4\), since \(k^2=-1\) and \(-1\) is nonsquare in \(K\). For \(m>0\), take \(m\) independent points and their \(\sqrt2\)-multiples. The resulting full-rank sublattice in the span has a fundamental cell inside a fixed dilation of the sectional body. In every coset of this sublattice the cells at body points have disjoint interiors in a fixed dilation. Summing the cosets bounds the point count by sectional volume divided by the covolume of the saturated lattice, up to a fixed factor. In rank two its span is \(V\) and the covolume is \(8H_V\) by an integral basis and its \(\sqrt2\)-multiples. In rank four the covolume is constant. Thus the counts for the body with angular restriction satisfy
\[
 m=2:\quad \ll N^{2y+o(1)}/H_V,\qquad
 m=4:\quad \ll N^{4y-2b+o(1)}.
\]
The unrestricted body intersected with the fixed \(V\) has the same rank-two bound. Both embeddings of \(m_H=n\cdot w\in O\) have sizes \(O(|n^+| R_+(\alpha+e))\), \(O(|n^-|R_-)\) respectively. Norm spacing gives (8).

For \(m_H=0\), the annulus in the proof of (3) gives \(\big||\nu k\cdot q|-\alpha\big|\ll e\); the projected line count in (3) is therefore at most \(N^{o(1)}(1+N^{1/8}H_V/h)\). Also \(|\alpha\cos(\theta-\theta_0)|\ll e\) gives \(O(1)\) phase arcs of total length \(O(e/\max(e,\alpha))\), including \(\alpha=0\). In each interval of length \(e\), (4) at \(r=1\), \(L=e\), costs \(N^{o(1)}\); hence this section costs at most \(N^{b+o(1)}\). If its points fail to span the prescribed hyperplane, E5 gives \(N^{o(1)}\) directly. The rank-four incidence exponent in a layer is at most \(4y-2b+b\le4y\); the rank-two count is
\[
 \ll N^{o(1)}(N^{2y}/H_V+N^{1/8+y}).
\]
Sum the \(O((1+\log N)^2)\) layers of widths \(1/\log N\) in \(y,b\). This proves (9). \(\square\)
