[PROVED] Let \(O=\mathbb Z[\sqrt2]\), \(K=\mathbb Q(\sqrt2)\), \(N=2^j\), \(a=3/8,\ e=N^{-a}\), \(W=4n_j\), \(R_\pm=\sqrt{W^\pm}\asymp N^{1/4}\). Write \(Z=\{2w:w\in\mathcal O,\ w\bar w=n_j\}\). For any two-plane \(\Pi\subset\mathbb R^4\), put
\[
 X(\Pi)=\{z\in Z: |P_{\Pi^\perp}z^+|\le C R_+e\}.
\]
Suppose \(H\) is an affine hyperplane spanned by points of \(X(\Pi)\). Write its equation as \(n\cdot z=k_H\) with \(n\in O^4\) primitive, \(k_H\in O\), and define
\[
 h=|n^+||n^-|=N^y,\qquad
 \nu=n^+/|n^+|,\qquad
 \alpha=|P_\Pi\nu|,\qquad \beta=-\log_N\max(\alpha,e).
\]
Let \(R_+r\) be the section radius. If \(r\ge1/2\), \(a/2\le b\le a\), \(2b>1-a-y\) with a fixed positive margin, then in each phase interval of length \(O(N^{-b})\) the section points in \(X(\Pi)\) lie on a curve of bounded total degree and number at most
\[
 N^{[3/2-3b-a-y]_+/10+o(1)}.                                             \tag{1}
\]
In particular, for \(p=\log_N\max(1,\#(H\cap X(\Pi)))\),
\[
 p\le
 \begin{cases}
 \displaystyle\frac{53}{160}-\frac{9y}{20}-\frac{a-\beta}{2}+o(1),
      &r\ge1/2,\quad 0\le y\le1/4,\\[2pt]
 \displaystyle\frac{7}{32}+o(1),&r\ge1/2,\quad y\ge1/4,\\[2pt]
 \displaystyle\frac{3}{16}+o(1),&0\le r<1/2.
 \end{cases}                                                             \tag{2}
\]

*Proof.* Use \(\Lambda=O^4\cap n^\perp\). The ring \(O\) is norm Euclidean by rounding the two rational coefficients in the basis \(1,\sqrt2\). Choose \(t\in O^4\) with \(n\cdot t=1\). An \(O\)-basis \(c_1,c_2,c_3\) of \(\Lambda\), followed by \(t\), is an \(O\)-basis of \(O^4\). In orthonormal coordinates on \((n^\pm)^\perp\) let \(C_\pm\) have columns \(c_i^\pm\). Expansion along the normal in the two determinants gives
\[
               |\det C_+|\,|\det C_-|=h.                                 \tag{3}
\]
In an occupied interval take \(z_0\) in the section. Its other points have \(z=z_0+\sum c_iY_i,\ Y\in O^3\). In \(O[Y]\) put
\[
 F(Y)=(z_0+\textstyle\sum c_iY_i)^2_{\rm Eucl}-W,\qquad
 g=\gcd({\rm coeff}(F)),\qquad F_0=F/g ,
\]
where \(v^2_{\rm Eucl}=v\cdot v\). Then \(g\mid2\). Indeed, at each prime \(\mathfrak p\), the columns \(c_i\) span a three-space modulo \(\mathfrak p\). Its Gram matrix cannot be zero in the nondegenerate four-dimensional dot pairing since its orthogonal complement has dimension one. The coefficient ideal of \(F\) contains twice every entry of that Gram matrix.

Write \(P_D=O[Y]_{\le D}\). The submodule \(F_0P_{D-2}\) is saturated in \(P_D\). If \(\varpi A=F_0 B\) for a prime element \(\varpi\), reduction modulo \(\varpi\) gives \(\bar B=0\) since \(\bar F_0\ne0\). Dividing by \(\varpi\) gives \(A\in F_0P_{D-2}\). The quotient is free. Lift any basis of it to \(\mathcal B_D\); then \(\mathcal B_D\) together with \(F_0Y^\gamma,\ |\gamma|\le D-2\), is a unimodular basis of \(P_D\).

Take orthonormal coordinates \(X_i\) at \(z_0^\pm\) in the two section hyperplanes, independently at the two places. The physical sphere equation \(F_X=0\) has coefficient one on \(X_2^2\). The classes of the monomials \(\mathcal A_D=\{X^\gamma:|\gamma|\le D,\ \gamma_2\le1\}\) are a quotient basis. Together with \(F_X X^\gamma,\ |\gamma|\le D-2\), their determinant in the full monomial basis is \(\pm1\) by monic division. At each place, \(Y=C_\pm^{-1}X\). Substitution \(X\mapsto SX\) on polynomials of degrees \(\le D\) has determinant \((\det S)^{E_D}\), \(E_D=\binom{D+3}{4}\): diagonal substitutions give the formula by summing exponents, elementary shears have triangular matrix with diagonal one, and these substitutions generate the general linear group. On the ideal part \(F_0Y^\gamma\) the substitution determinant relative to \(F_X X^\gamma\) is \((g^\pm)^{-M}(\det C_\pm)^{-E_{D-2}}\), \(M=\binom{D+1}{3}\). The quotient determinant follows by block triangularity. In absolute norm the two unimodular factors from the integral basis cancel. Consequently on any square set of evaluation rows on the section,
\[
 |\mathrm N\det{\rm ev}(\mathcal B_D)|
 =|\mathrm Ng|^M h^{-L}
       |\det{\rm ev}_+(\mathcal A_D)|\,|\det{\rm ev}_-(\mathcal A_D)|,
 \quad
 L=E_D-E_{D-2}=\frac{D(D+1)(2D+1)}6.                                    \tag{4}
\]
The determinant on the left is integral at both places, including for \(\mathcal B_D\) with arbitrarily large coefficients.

Put \(B=N^{-b}\). First-place differences from \(z_0^+\) have length \(O(R_+ B)\) and are within \(O(R_+ e)\) of the line parallel to the core tangent at the interval midpoint, since \(B^2\le e\). Take \(X_1\) along the section radius at \(z_0^+\), \(X_2\) along the projection of this core tangent to the section tangent plane if nonzero, and \(X_3\) orthogonal to them in the hyperplane. At zero projection take any tangent basis. The section equation gives \(|X_1|\le |z^+-z_0^+|^2/(2R_+r)\). Thus the widths for \(X_1,X_2,X_3\) are \(O(R_+B^2,R_+B,R_+e)\); the conjugate widths are all \(O(R_-)\). The three exponent sums in \(\mathcal A_D\) are \(L,I,L\), \(I=\binom{D+1}{2}\), by summing over \(\gamma_2=0,1\). By (3)–(4),
\[
 |\mathrm N\det{\rm ev}(\mathcal B_D)|
 \ll_D h^{-L}(R_+R_-)^{2L+I}B^{2L+I}e^L
 \ll_D N^{(1-2b-a-y)L+(1/2-b)I}.
\]
For large fixed \(D\) the exponent is negative. Thus the evaluation rows have deficient rank even when their number is smaller than \(|\mathcal B_D|\). A nonzero quotient class of bounded degree cuts all the points properly on the ternary sphere. This sphere is geometrically integral since its first-place section radius is positive and its quadratic part is nondegenerate. The cut has bounded total degree by the quadric section degree bound.

The lattice of integral forms on \(\Lambda\), in physical two-place coordinates, has covolume \(\asymp h^{-1}\): its basis matrices are \(C_\pm^{-\mathsf T}\) applied to \(O^3\). Multiply its first-place axes by \(R_+B^2,R_+B,R_+e\) and its second-place axes by \(R_-\). Its covolume is \(\asymp N^T\), \(T=3/2-3b-a-y\). If the interval points affinely span \(H\), every nonzero form pairs nontrivially with some difference; by the integral norm the form's scaled length is \(\gg1\). For the six real successive minima \(s_i\) choose an orthonormal frame along their independent shortest flag. Dividing each coordinate by \(s_i\) gives shortest length at least one. Packing half-unit balls yields \(\prod s_i\ll N^T\). Choose three \(K\)-independent forms of lengths at most \(s_1,s_3,s_5\), respectively, since each \(K\)-rank \(i\) has two-place real dimension \(2i\). Their integral coordinates on the translated sample, ordered by decreasing width, have both-place bounds \(O(N^{t_i/2})\) with \(t_1\ge t_2\ge t_3\ge0,\ \sum t_i\le T+O(1/\log N)\).

In these coordinates every plane contains \(N^{o(1)}\) points by E5. The ternary curve estimate in the proof of (2) of \(\textit{surfaces.md}\) gives exponent \(\min(t_2/4,t_3/2)\le (\sum t_i)/10\). Its bounded-height interpolation uses the integral sample coordinates. The curve cut and the transformed ternary sphere have bounded degree, the sphere has definite quadratic part at both places, and the coordinates have polynomial height by the width bounds. For the coefficients of the coordinate change, each integral form on \(\Lambda\) extends to \(O^4=\Lambda\oplus Ot\); its representative in \(n^\perp\) therefore has denominator dividing \(n\cdot n\). The normal has polynomial height by the wedge of three independent shell differences and may be unit balanced. The inverse widths bound the representatives at both places, and clearing their denominators gives polynomial height also for the inverse coordinate change by minors. In smaller affine rank E5 applies directly. This proves (1).

For any \(\Pi\), let \(\theta\) be the core phase. The affine equation implies \(|\alpha\cos(\theta-\theta_0)-k_H^+/(|n^+|R_+)|\ll e\). Its solution is covered by \(O(1)\) arcs of total length \(O((e/\max(e,\alpha))^{1/2})\), by monotonicity between extrema and \(1-\cos u\gg u^2\) on \([0,\pi]\). Take \(b\) decreasing to \(b_*=\max(a/2,(1-a-y)/2)\), retaining fixed margin before the limit. Covering the arcs gives
\[
 p\le b_*-(a-\beta)/2+[3/2-3b_*-a-y]_+/10+o(1).
\]
The covering exponent is nonnegative since \(b_*\ge a/2\). The fixed-margin bound is uniform by choosing \(b=b_*+\epsilon<a\) and then sending \(\epsilon\downarrow0\). For \(y\le1/4\), \(3/2-3b_*-a-y=(a+y)/2\); for \(y\ge1/4\) it is at most \(5/16\). This gives the first two lines of (2). The small-radius proof of (4) in \(\textit{hyperplanes.md}\) uses only the tube and section geometry and F2; its bound \(3/16\) applies to every \(\Pi\). \(\square\)

[PROVED] With \(k\) the third pure quaternion basis vector, \(\Pi_{v,x}=\{q:qv=xq\}\), and \(\operatorname{Ad}_{\nu}v=\nu v\bar\nu\), put
\[
 \mathcal D_{v,x}^{-}(e)=\inf_{0\ne n\in O^4}
 h(n)^2\big(e+|\operatorname{Ad}_{n^+/|n^+|}v+x|\big).
\]
If \(p>79/320+\epsilon\) for fixed \(\epsilon>0\), the primitive normal of the section satisfies
\[
 h(n)^2\big(e+|\operatorname{Ad}_{\nu}v+x|\big)
 \le N^{-(40/9)(p-79/320)+o(1)}.                                      \tag{5a}
\]
For any fixed affine hyperplane \(H\), uniformly in \(H,x,v\),
\[
 \begin{aligned}
 \#(H\cap X(\Pi_{k,x}))&\le N^{31/116+o(1)},\\
 \#(H\cap X(\Pi_{v,x}))&\le N^{53/160+o(1)},\\
 \mathcal D_{v,x}^{-}(e)\ge N^{-d},\quad 0\le d\le a
 \quad&\Longrightarrow\quad
 \#(H\cap X(\Pi_{v,x}))\le
 N^{\,79/320+9d/40+o(1)}.                                                \tag{5}
 \end{aligned}
\]
For almost every \(x\) with fixed \(v\), or almost every pair \((v,x)\) in product area, the last bound holds with exponent \(79/320+o(1)\).

*Proof.* Nonspanning sets cost \(N^{o(1)}\). For caps, right multiplication by \(k\) makes the projection of the core unit circle to \(\langle\nu,\nu k\rangle\) a circle of radius \(\alpha\). Fixing \(n\cdot z\), the squared coordinate \((\nu k\cdot z^+/R_+)^2\) ranges over an interval of length \(O(e(\alpha+e))\). Hence the integral scalar \(nk\cdot z\) has first-place range in two intervals of length \(O(|n^+|R_+\sqrt{e(\alpha+e)})\) and conjugate diameter \(O(|n^-|R_-)\). By H3 and E5 its levels give
\[
 p\le[1/2+y-(a+\beta)/2]_++o(1).
\]
For \(y\le1/4\) the entry is positive. By (2) and by averaging its first entry with this companion inequality, respectively,
\[
 p\le \min\{53/160-9y/20,\ 73/320+11y/40\}+o(1).
\]
The branches meet at \(y=33/232\), with \(p=31/116\). For \(y\ge1/4\) or \(r<1/2\) use (2).

For any frame \(L_xR_v\) is a symmetric involution whose negative eigenspace is \(\Pi_{v,x}\). Hence \(2\alpha=|\operatorname{Ad}_\nu v+x|\). The first entry of (2) equals \(79/320+9(\beta-2y)/40-11(a-\beta)/40\); the other entries are smaller than \(79/320\). This gives (5a). The lower bound on \(\mathcal D^-_{v,x}\) gives \(\beta\le 2y+d+O(1/\log N)\), hence (5). Setting \(d=a\) also gives the unconditional all-frame bound because \(h(n)\ge1\).

Up to units, \(H\le h(n)<2H\) gives \(O(H^4)\) candidates by balancing and H3. For each \(v,n\), the area of \(|\operatorname{Ad}_\nu v+x|\le N^{-d}/H^2\) is \(O(N^{-2d}/H^4)\). Only \(H^2\le 2N^{a-d}\) need be considered, allowing a factor two for the infimum. The exceptional area for \(\mathcal D^-_{v,x}<N^{-d}\) is \(O((1+j)2^{-2dj})\), uniformly in \(v\). Sum over \(j\) and intersect over rational \(d>0\); the same calculation integrates in \(v\). \(\square\)

[PROVED] Let \(\mathcal H(u)\) be the union of all affine hyperplanes \(m\cdot z=t\), \(m\ne0\), \((m,t)\in O^5\), \(h(m,t)=|(m,t)^+||(m,t)^-|\le N^u\). For \(0\le u\le1/24\), uniformly over all two-planes \(\Pi\),
\[
 \#(X(\Pi)\cap\mathcal H(u))\le
 N^{\max\{53/160,\ 4u,\ 1/4+5u/2,\ 91u/20+23/160,\ 51u/20+43/160\}+o(1)}. \tag{6}
\]
Thus \(u<1/24\) gives an exponent \(<3/8\); \(u=5/136\) gives \(29/80\).

*Proof.* First take \(t\ne0\). At an incident integral point \(z\), any common divisor of the coordinates of \(m\) divides \(t=m\cdot z\). Divide to make \(m\) primitive without increasing \(h(m,t)\). Write \(h(m)=N^y\), \(0\le y\le u\), and balance \(m\) by units, scaling \(t\) with \(m\). Write \(\beta=-\log_N\max(e,|P_\Pi m^+|/|m^+|)\), and bin \(y,\beta\) to width \(1/\log N\). The first-place projection of \(m^+\) to \(\Pi\) has size \(O(N^{y/2-\beta})\). In the \(2\times4\) matrix of its two coordinates on an orthonormal basis of \(\Pi\), some two-column minor has determinant of magnitude \(\ge1/\sqrt6\), since the sum of their squares is one. Fixing the other two coefficients and inverting this minor, H3 bounds the number of \(m\)'s by \(O(N^{4y-2\min(y,\beta)})\). At an incident point,
\[
 |t^\pm|\ll N^{u-y/2},\qquad |t^+|\ll R_+N^{y/2-\beta},\qquad
 |t^+t^-|\ll N^{u-(\beta-1/4)_+}.
\]
Here \(|t^+t^-|\le h(m,t)\le N^u\) gives the product bound when \(\beta\le1/4\). Since \(t\ne0\), \(\beta\le1/4+u+O(1/\log N)\). Split \(|t^-|\) dyadically between \(N^{-O(1)}\) and \(N^{O(1)}\). Norm spacing on each resulting rectangle gives \(N^{u-(\beta-1/4)_++o(1)}\) possible offsets. Moreover \(|t^+|/(R_+|m^+|)\ll N^{u-y-1/4}\), so \(r\ge1/2\). By (2) the exponent per section is at most \(23/160+\beta/2-9y/20\), also for a nonspanning section by E5. Maximizing
\[
 4y+u-2\min(y,\beta)-(\beta-1/4)_+ + 23/160+\beta/2-9y/20
\]
first over \(\beta\) gives the maximum of its values at \(0,1/4\); maximizing over \(y\le u\) gives the last two entries of (6).

For \(t=0\) take primitive normals with \(h=N^{y+o(1)},\ y\le u+o(1)\), also binned in \(\beta\). A section has \(r=1\). Its phases satisfy \(|\alpha\cos(\theta-\theta_0)|\ll e\), a union of \(O(1)\) intervals of total length \(O(eN^\beta)\). Per interval of length \(e\), F2 gives \(N^{o(1)}\) points by the three-volume bound \(O(R_+^3e^4)\) from the two tangent widths \(O(R_+e)\) and the section radial width \(O(R_+ e^2)\). Thus the exponent per normal is at most \(\beta\).

Let \(V\) be the \(K\)-span of all \(O^4\)-vectors in the balanced body of radii \(N^{y/2+o(1)}\) along \(\Pi^\perp\) and at the second place, \(N^{y/2-\beta+o(1)}\) along \(\Pi\). In rank \(s\ge2\) its lattice-point count is
\[
 \le N^{sy-(s-2)\beta+o(1)}/H_V ,
\]
where \(H_V\ge1\) is the two-place height of a saturated basis wedge. Indeed at least \(s-2\) directions of \(V_{\mathbb R}^+\) lie in \(\Pi\); the covolume of the section lattice is \((\sqrt8)^s H_V\). Independent body vectors and their \(\sqrt2\) multiples give a full-rank sublattice whose fundamental parallelepiped fits in a fixed dilate. Packing its translates separately in each coset gives the bound. In rank four or three the incidence exponents are therefore at most \(4y,3y\); rank one gives a single projective direction and costs at most \(53/160\) by (5).

In rank two write \(H_V=N^X\). Two independent body vectors have wedge height \(\ge H_V\). Their conjugate lengths and first-place lengths are \(\ll N^{y/2+o(1)}\). The area of their first-place parallelogram is \(\ge N^{X-y-o(1)}\); its normalized linear combinations of length one thus have coefficients \(O(N^{3y/2-X+o(1)})\). Their projections give
\[
 X\le2y+o(1),\qquad
 \|P_{V^+}|_\Pi\|=\|P_\Pi|_{V^+}\|\ll N^{2y-X-\beta+o(1)}.
\]
For a retained primitive \(n\), extend \(n\) to a basis \(n,l\) of \(V\cap O^4\). With \(n\cdot z=0\) the form \(l\cdot z\) pairs \(P_{n^\perp}l\) with \(P_V z\) at both places. The product of the lengths of these projected coefficient vectors is \(H_V/h(n)\), by the wedge formula. The lengths of \(P_Vz\) are \(O(R_+(e+\|P_{V^+}|_\Pi\|)), O(R_-)\). Norm spacing and E5 therefore bound the exponent per normal by \(1/2+y-\beta+o(1)\), using \(\beta\le a,\ X\le2y+o(1)\). The rank-two incidence exponent is
\[
 2y-X+\min\{\beta,1/2+y-\beta\}+o(1)
 \le 1/4+5y/2+o(1).
\]
Summing the logarithmically many bins proves (6). \(\square\)
