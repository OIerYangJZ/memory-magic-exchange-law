[PROVED] Let \(K=\mathbb Q(\sqrt2)\), \(O=\mathbb Z[\sqrt2]\), \(N=2^j\), \(W=4n_j\), \(R_\pm=\sqrt{W^\pm}\asymp N^{1/4}\). Write \(Z=\{2w:w\in\mathcal O,\ w\bar w=n_j\}\subset O^4\), \(Q(z)=z\bar z-W\), \(q=z^+/R_+\), and fix a real two-plane \(\Pi\subset\mathbb R^4\). Put \(e=N^{-c}\), \(5/16<c\le3/8\), and \(X=\{z\in Z:|P_{\Pi^\perp}q|\le C_0e\}\). Suppose \(V\) is a geometrically integral nonlinear surface component of \(Q=F=0\), \(\deg F=d=O(1)\), with \(F\) real and \(F|_Q\ne0\). In an orthonormal basis of \(\Pi\) put \(u(\theta)=(\cos\theta,\sin\theta)\),
\[
 f(y)=F(R_+y),\qquad M=\sup_{|y|\le2}|\nabla f(y)|,\qquad
 A=\sup_\theta |f(u(\theta))|.
\]
For \(M>0,\ A/M\gg N^{-\kappa}\), \(0\le\kappa<c\), put \(b=(c-\kappa)/(2d)\). Then
\[
 \#(V\cap X)\le N^{\,1/2-c/2-3b/4+o(1)}.                                      \tag{1}
\]
If the occupied phases lie in \(O_d(1)\) arcs of length \(O(N^{-b})\), (1) holds for any such \(0\le b\le c\), including \(A=0\). At \(c=3/8,\ d=2,\ \kappa=0\) the exponent is \(31/128\); at \(c=b=3/8\) it is \(1/32\).

*Proof.* At an occupied phase, \(u=P_\Pi q/|P_\Pi q|\) satisfies \(|q-u|\ll e\), so \(|f(u)|\le C_1eM\). The sublevel set \(\{|f(u(\theta))|\le C_1eM\}\) is a union of \(O_d(1)\) arcs and points since its boundary satisfies one of two trigonometric polynomial equations of degree \(\le d\). A constant restriction with \(A/M\gg N^{-\kappa}\) has empty sublevel set for large \(N\). In an arc of length \(l>0\) choose \(2d+1\) equally spaced angles in a subarc of length \(\min(1,l)\). At the corresponding unit complex numbers \(\zeta\), the ordinary polynomial \(\zeta^d f(u(\arg\zeta))\) of degree \(\le2d\) has modulus \(\le C_1 eM\). Each Lagrange denominator has size \(\gg_d\min(1,l)^{2d}\), and each numerator has modulus \(\le 2^{2d}\) on the unit circle. Thus \(A\ll_d eM\min(1,l)^{-2d}\), giving \(l\ll_d N^{-b}\).

In an arc of length \(O(L)\), \(L=N^{-b}\ge e\), use its core midpoint, core tangent, and two perpendicular axes. First-place difference widths are \(O(R_+L^2,R_+L,R_+e,R_+e)\), since the midpoint component of \(q\) is \(\sqrt{1-|P_{\Pi^\perp}q|^2}\cos(\theta-\theta_0)\). Conjugate widths are \(O(R_-)\). Scale the rows \(n\in O^4\) of linear forms in these axes by the eight widths. The two-place lattice covolume is \(\asymp (R_+R_-)^4L^3e^2\asymp N^T,\ T=2-3b-2c\). If the points have full affine rank, choose four independent \(K\)-rows of lengths \(\lambda_i\le l_{2i-1}\) for the increasing real successive minima \(l_i\). In an orthonormal flag of successive shortest vectors, dividing coordinate \(i\) by \(l_i\) leaves all nonzero lattice vectors of length at least one, so \(\prod l_i\ll N^T\) by packing. Each row has a nonzero integral pairing with some point difference and consequently \(\lambda_i\gg1\). After translating by one point, the row coordinates have both-place bounds \(N^{t_i/2}\) in descending order, \(\sum_i t_i\le T+O(1/\log N)\), by \(\prod_i\lambda_i^2\le\prod_i l_i\). The row matrices and their inverses have polynomial heights by the original width bounds and the determinant norm. The transformed shell is a nonsingular ellipsoid positive definite at both places. Real two-plane occupancy is \(N^{o(1)}\) by E5. By S4al algebra (A2), either the points of \(V\) lie on bounded-degree curves or \(V\) has a defining pair of polynomial height on the shell. In the curve case F3, 02_packets (2), costs \(N^{t_2/4+o(1)}\); otherwise F3, 06_surfaces (1) and its final width inequalities cost \(N^{(2t_2+t_3+t_4)/4+o(1)}\le N^{T/4+o(1)}\).

In smaller affine rank the points lie in a hyperplane, which cuts the nonlinear integral \(V\) properly in bounded total degree. Translate by a point and multiply all coordinates by one unit with \(|s^+|\asymp L^{-1/2}\), \(|s^-|\asymp L^{1/2}\). Both-place coordinate bounds are \(O(N^{1/4}L^{1/2})\). F3, 02_packets (2), with E5 gives exponent \(1/8-b/4\le T/4\), since \(b+c\le3/4\). Summing the arcs proves (1). \(\square\)

[PROVED] For \(0\ne a\in O^3\) write \(H(a)=|a^+||a^-|\le N^h\), \(v=a^+/|a^+|\), \(h=O(1)\), \(h\ge0\). Write \(p_v(q)=qv\bar q\), \(Y=qv\bar q\in S^2\) and let \(G\) be any real polynomial of fixed bounded degree with \(G|_{S^2}\ne0\). Uniformly in \(x\in S^2\),
\[
 \#\{z\in Z: |Y-x|\le C_0N^{-c},\ G(Y)=0\}
 \le N^{\,\min\{(1+h-c)/4,\ (3(1+h)-4c)/10\}+o(1)} .                        \tag{2}
\]
In particular, for \(v=\mathbf k,\ c=3/8\) one such divisor contributes \(\le N^{3/20+o(1)}\); any union of \(\le N^{9/40-\delta}\) such divisors contributes \(\le N^{3/8-\delta+o(1)}\).

*Proof.* By (H1) multiply \(a\) by a first-place-positive unit to balance \(|a^\pm|\asymp H(a)^{1/2}\). The pure quaternion \(y=z a\bar z\in O^3\) lies on \(y\cdot y=W^2(a\cdot a)\), with radii \(S_\pm=W^\pm|a^\pm|\asymp N^{1/2}H(a)^{1/2}\), and \(Y=y^+/S_+\). For fixed \(y\), the equation \(z a=(y/W) z\) puts \(z^+\) in a real two-plane whenever there is a solution \(z_0\), since \(z_0^{-1}z\) commutes with \(a\). E5 bounds each fibre by \(N^{o(1)}\). Real affine planes in \(y\)-space have occupancy \(N^{o(1)}\): three distinct spherical points span the plane; Cramer's rule in two independent integral differences and the binary completion of squares in E5 give \(D U^2+V^2=B\), with \(D\) totally positive, both-place coefficient heights \(N^{O(1+h)}\), and an injective coordinate map into \(O^2\). E5's CM norm-divisor bound gives \(N^{o(1)}\), including the single possible solution for \(B=0\).

The \(y\)'s satisfy a bounded-degree proper cut of the ternary sphere by \(G(y/S_+)\) at the first place. A \(K\)-polynomial of the same degree cutting the sphere properly exists by interpolating on these integral points: the real kernel is the scalar extension of the \(K\)-kernel, and the given polynomial lies outside the subspace of shell multiples. Translating and balancing the differences with a unit \(|s^+|\asymp e^{-1/2}\) bounds all coordinates at both places by \(O(N^{(1+h-c)/2})\). Embed in a quaternary positive definite ellipsoid by adjoining \(y_4^2\) to the translated ternary equation and imposing \(y_4=0\). F3, 02_packets (2), with the plane bound gives the first exponent in (2).

For the second exponent, ranks \(\le2\) already cost \(N^{o(1)}\). In rank three the two tangent directions and \(x\) have respective first-place difference widths \(O(S_+e,S_+e,S_+e^2)\), by \(x\cdot Y=1-|Y-x|^2/2\); the three conjugate widths are \(O(S_-)\). The three-row version of the preceding lattice proof gives integral coordinates of polynomial height, with both-place sizes bounded by \(N^{t_i/2}\), \(t_1\ge t_2\ge t_3\ge0\),
\[
       \sum_i t_i\le 3(1+h)-4c+O(1/\log N).
\]
Adjoin a fourth coordinate identically zero as above. F3, 02_packets (2), gives the exponent \(t_2/4\). For the exponent \(t_3/2\) consider any nonplanar, geometrically integral \(K\)-component \(C\) of the cut; nonstable components meet a distinct conjugate in \(O(1)\) points. The shortest coordinate \(L=y_3^{\rm new}\) is nonconstant on \(C\), since one affine plane fixes it in the ternary chart. Some coordinate \(Y_0\) is outside \(K(L)\): otherwise evaluating the rational coordinate functions at large real \(L\) would give points on the bounded first-place ellipsoid with unbounded third coordinate. Thus \(L^iY_0^k,\ 0\le i\le D,\ 0\le k\le1\), are independent on \(C\). With \(s=2(D+1)\), their evaluation determinant satisfies
\[
    |\mathrm N\Delta|\ll_D N^{t_3D(D+1)+t_1(D+1)} .
\]
Use the smooth classes from S4al algebra (B): outside \(O_{\deg C}(1)\) points, each point is assigned an odd prime \(p\le(\log N)^3\); the assigned classes modulo \(P=p^l\) number \(\ll P^2 N^{o(1)}\), and for any \(s\) integral polynomial columns every nonzero minor in a class has \(|\mathrm N\Delta|\ge P^{s(s-1)}\). These are the smooth lifting and row-expansion inequalities of (B). For \(\epsilon>0\) choose \(l\) least with \(P^2\ge N^{t_3/2+\epsilon}\), then \(D\) sufficiently large in terms of \(\epsilon,h\). Every minor vanishes, so each class lies on a proper cut of bounded degree and costs \(O_{D,\deg C}(1)\). Sending \(\epsilon\downarrow0\) gives \(p_C:=\log_N\#(C\cap\{y\})\le\min(t_2/4,t_3/2)+o(1)\); hence \(10p_C\le2t_2+t_3+o(1)\le\sum_i t_i+o(1)\). \(\square\)

[PROVED] Suppose a geometrically integral \(K\)-surface divisor \(V\) of the shell has a real affine point and is invariant under all right multiplications \(q\mapsto q\exp(v\theta)\), \(v\in S^2\). Then \(v\) is parallel to some \(0\ne a\in O^3\), and (2) applies to all its points in the tube \(|p_v(q)-x|\le C_0N^{-c}\) whenever \(H(a)\le N^h\). If \(V\) has a homogeneous defining polynomial \(F(z)\in O[z]\) generating its ideal modulo \(Q\), of fixed degree \(d\), one can take
\[
     H(a)\ll_d\left(\|{\rm coeff}(F)^+\|\,\|{\rm coeff}(F)^-\|\right)^2 .        \tag{3}
\]

*Proof.* By S4al algebra (A2), in the affine coordinate ring \(B=K[z]/(Q)\) the ideal of \(V\) is generated by a single class \(f\) of bounded degree. The degree filtration has domain \({\rm gr}(B)=K[z]/(z\cdot z)\), also after scalar extension to \(\mathbb R\). Thus degrees of nonzero classes add and the least-degree part of \((f)\) is the \(K\)-line \(Kf\). The circle acts by real scalars on \(\mathbb R f\); its continuous character in \(\mathbb R^\times\) is trivial by compactness and connectedness. Define
\[
 U=\{s\in K^3: D_sf=0\text{ in } B\},\qquad D_sg(z)=dg_z(zs).
\]
Here \(D_sQ=0\); these conditions are linear over \(K\). Hence \(v\in U_\mathbb R\), and \([D_s,D_t]=D_{st-ts}\) makes \(U_\mathbb R\) closed under cross products. Dimension at least two would imply dimension three and vanishing of all derivatives tangent to the real three-sphere. Then \(f\) would be constant there and zero at the given point. The real sphere is Zariski dense in \(Q=0\) by stereographic parametrization after extension to \(\mathbb R\); this contradicts \(f\ne0\). Consequently \(U\) is a \(K\)-line, giving \(a\). If \(F\) is homogeneous, \(D_sF\) is homogeneous of the same degree; vanishing on \(Q=0\) implies vanishing identically by real dilation. Thus \(a\) can be taken as the cross product of two independent coefficient rows of \(D_sF=0\), proving (3).

On the first real shell take complex coordinates \(u,w\) in which right multiplication by \(\exp(v\theta)\) multiplies both by \(e^{i\theta}\). Average the polynomial representative over \(\theta\); this leaves \(f\) unchanged on the shell. The remaining monomials have equal degrees in \((u,w)\) and \((\bar u,\bar w)\), and are products of the four entries of \((u,w)^{\mathsf T}(\bar u,\bar w)\). In normalized coordinates these entries are affine linear functions of \(p_v(q)\): their trace is one and the other three real coordinates are the rotated Hopf coordinates \(2\Re(u\bar w),2\Im(u\bar w),|u|^2-|w|^2\) up to signs. The averaged polynomial is therefore \(G(p_v(q))\), of bounded degree, with \(G|_{S^2}\ne0\) by \(f\ne0\). Apply (2). \(\square\)

[FALSE: \(F=\Re(w^2-3u^2),\ x=(\sqrt3/2,0,-1/2)\)] For a geometrically integral nonlinear surface of the shell with a fixed integral defining equation of bounded degree and bounded coefficient height, vanishing identically along an isolated full Hopf fibre over \(x\) implies \(D_x(N^{-3/8})\le N^{-1/4+o(1)}\).

*Counterexample.* In \(\mathbb H=\mathbb C_{\mathbf k}\oplus\mathbf j\mathbb C_{\mathbf k}\), put \(z=u+\mathbf j w,\ u=A+\mathbf k B,\ w=C+\mathbf k D\). Then \(F=C^2-D^2-3A^2+3B^2\). On \(Q=0\),
\[
 C^2=(W+2A^2-4B^2)/2,\qquad D^2=(W-4A^2+2B^2)/2 .
\]
The two right-hand sides are nonproportional irreducible conics over \(\bar K\) (their projective homogenizations have full rank). Their square classes in \(\bar K(A,B)\) are independent by the valuations at the two conics. Adjoining \(C,D\) thus gives degree four, and the affine algebra is a domain by its freeness over \(\bar K[A,B]\) with basis \(1,C,D,CD\). The projective closure is geometrically integral and has degree four: the two projective quadrics intersect properly, and at infinity \(A^2+B^2+C^2+D^2=0\) is irreducible and does not divide \(F\), so no surface component lies there.

Right fibre rotations multiply \(u,w\) by the same phase; \(F\) vanishes on the whole fibre precisely for \(w^2=3u^2\), or \(w=\pm\sqrt3\,u\). The centres are obtained by conjugating \(\mathbf k\) by \((1\pm\sqrt3\,\mathbf j)/2\), giving \(x_\pm=(\pm\sqrt3/2,0,-1/2)\). Write \(H=|s^+||s^-|\) and \(\delta_s=|s^+\times x_+|/|s^+|\) for \(0\ne s=(s_1,s_2,s_3)\in O^3\). If \(s_2\ne0\), \(H\delta_s\ge|s^-||s_2^+|\ge1\). If \(s_2=0\), then \(s_1+\sqrt3s_3\ne0\) since \(\sqrt3\notin K\). Its absolute norm in \(K(\sqrt3)\) is at least one, and the other three factors have product \(\ll |s^+||s^-|^2\). Thus \(\delta_s=|s_1^++\sqrt3s_3^+|/(2|s^+|)\gg H^{-2}\), and
\[
   D_{x_+}(e)=\inf_s H(e+\delta_s)\gg \sqrt e=N^{-3/16}\qquad(e=N^{-3/8}).
\]
The same computation with the opposite sign holds for \(x_-\). \(\square\)

[PROVED] Let \(d\ge2\) be fixed, \(m=\binom{d+3}{3}\), \(r=d+1\), \(0\le\lambda<c\). Let \(\mathcal V_d(\lambda)\) be the union of the geometrically integral nonlinear surface components of \(Q=F=0\) for nonzero homogeneous \(F\in O[z_1,z_2,z_3,z_4]\) of degree \(d\) with coefficient vector \(\mathbf f\) of height \(|\mathbf f^+||\mathbf f^-|\le N^\lambda\). Uniformly in \(\Pi\),
\[
 \#(X\cap\mathcal V_d(\lambda))\le
 N^{\,1/2-c/2+
       \max\{m\lambda-3c/(4d),\ (m-r)\lambda\}+o(1)} .                          \tag{4}
\]
In particular at \(c=3/8,\ d=2\) the exponent is
\[
       \max\{11/64+10\lambda,\;5/16+7\lambda\}<3/8
       \quad(0\le\lambda<1/112).                                                 \tag{5}
\]
Let \(\mathcal V_{\le2}^{\rm aff}(\lambda)\) be the union of the nonlinear surface components obtained in the same way from all affine polynomials of degree at most two, with height defined by the vector of their fifteen coefficients. For \(c=3/8,\ 0\le\lambda<1/8\),
\[
 \#(X\cap\mathcal V_{\le2}^{\rm aff}(\lambda))\le
 N^{\max\{31/128+15\lambda,\;37/128+12\lambda,\;5/16+10\lambda\}+o(1)} .
                                                                                \tag{7}
\]
The exponent in (7) is \(<3/8\) for \(0\le\lambda<1/160\).

*Proof.* Multiply \(F\) by a unit so that \(|\mathbf f^\pm|\ll_d N^{\lambda/2}\). Let \(T_\Pi:\mathbb R^m\to\mathbb R^r\) restrict a degree-\(d\) form to the homogeneous binary polynomial on an orthonormal ordered basis of \(\Pi\), in ordinary monomial coordinates. Every binary form extends by orthogonal projection. Thus \(T_\Pi\) is surjective, and the largest absolute \(r\)-rowed minor is bounded below uniformly by compactness of the space of orthonormal frames. Norm equivalence for binary forms gives
\[
       |T_\Pi\mathbf f^+|\ll_d R_+^{-d} A,\qquad
       R_+^{-d} M\ll_d |\mathbf f^+|,
\]
since \(f(y)=R_+^d F^+(y)\). For \(0\le k\le c\), the condition \(A/M\le N^{-k}\) therefore restricts \(T_\Pi\mathbf f^+\) to a box of side \(O_d(N^{\lambda/2-k})\). Fix the \(m-r\) coefficients outside a maximal minor. Each has \(O(1+N^\lambda)\) choices by (H3). Inverting the minor confines each remaining coefficient to a first-place interval of length \(O_d(N^{\lambda/2-k})\) and a conjugate interval of length \(O_d(N^{\lambda/2})\). Norm spacing bounds their joint possibilities by \(O_d((1+N^{\lambda-k})^r)\). Consequently the number of balanced coefficient vectors in this sublevel set is
\[
      \ll_d N^{m\lambda-r\min(\lambda,k)}.                                      \tag{6}
\]
Without the sublevel condition the bound is \(O_d(N^{m\lambda})\).

For a homogeneous restriction one has
\[
     \zeta^d f(u(\arg\zeta))=P(\zeta^2),\qquad \deg P\le d\qquad(|\zeta|=1).
\]
The interpolation proof of (1) now uses \(d+1\) nodes \(\zeta^2\) in a phase arc of length \(\min(1,l)\); their separation is \(\gg_d\min(1,l)\). Thus if \(A/M\gg N^{-k}\), \(k<c\), every occupied arc in that proof has length \(O_d(N^{-(c-k)/d})\). Equation (1) then bounds each nonlinear component with \(b=(c-k)/d\). For \(A/M\le N^{-c}\), including \(A=0\), use \(b=0\) and (6) at \(k=c\). For \(A/M\ge1\) use \(b=c/d\) and the unrestricted coefficient count. Partition \(N^{-c}<A/M<1\) dyadically, taking (6) at the upper endpoint and the arc bound at the lower endpoint. Rounding costs \(O_d(1)\) factors; a bin meeting \(N^{-c}\) uses \(b=0\). Each \(F\) has \(\le2d\) surface components. Only its nonlinear components enter (1) and (4). The exponent after subtracting \(1/2-c/2\) is at most the maximum on \(0\le k\le c\) of
\[
      m\lambda-r\min(\lambda,k)-\frac{3(c-k)}{4d}.
\]
This function is convex and \(\lambda<c\), giving the two endpoint values in (4). For \(d=2\), \(m=10,\ r=3\). At \(\lambda=1/112\) the second entry of (5) is \(3/8\) and its first entry is smaller.

For (7) write \(F=F_2+F_1+F_0\) in homogeneous parts and balance the full coefficient vector as before. Polynomials with \(F|_Q=0\), constant polynomials, and linear polynomials give no nonlinear surface components. The restriction at scale \(R_+\) is
\[
          R_+^{-2} f(u)=F_2^+(u)+R_+^{-1}F_1^+(u)+R_+^{-2}F_0^+,\qquad
          R_+^{-2}M\ll N^{\lambda/2}.
\]
Its even Fourier coordinates consist of the constant, cosine and sine of \(2\theta\); the odd coordinates consist of cosine and sine of \(\theta\). For \(A/M\le N^{-k}\) all five have absolute value \(O(N^{\lambda/2-k})\). The binary-form restriction in degrees two and one has uniformly invertible minors of respective sizes three and two in these Fourier coordinates, by the same surjectivity and compactness argument. Fix all ten coefficients outside the chosen minors, including \(F_0\). Inverting each minor bounds the first-place interval lengths of the three quadratic coefficients by \(O(N^{\lambda/2-k})\), and those of the two linear coefficients by \(O(R_+N^{\lambda/2-k})\). The conjugate bounds remain \(O(N^{\lambda/2})\) throughout. Therefore the number of vectors is
\[
      \ll N^{15\lambda-3\min(\lambda,k)
                            -2\min(\lambda,(k-1/4)_+)} .
\]
Use the ordinary trigonometric estimate (1) with \(d=2\), \(b=(c-k)/4\), and the same endpoint conventions as in (6). The resulting piecewise linear exponent is convex on each of \([0,1/4]\), \([1/4,3/8]\). For \(\lambda<1/8\), its three endpoint values give (7). At \(\lambda=1/160\) the third endpoint is \(3/8\) and the other two are smaller. \(\square\)
