[PROVED] \(\mathbf{C1}\). Let \(P\subset O^4\) lie on an affine quadric with positive definite quadratic part at both places and nonsingular projective closure. Suppose
\[
 \operatorname{diam} x_i^\pm(P)\ll N^{t_i/2},\quad
 O(1)\ge t_1\ge t_2=u\ge t_3=v\ge t_4=w\ge0,\qquad
 \sup_{\dim\pi=2}\#(P^+\cap\pi)\le N^{o(1)}
\]
for affine real \(\pi\). For bounded total degree curves \(\mathcal C\) and a single class modulo \(p^lO^4\), \(p^{2l}=N^{\kappa+o(1)}\),
\[
 \#(P\cap\mathcal C\cap(z+p^lO^4))\le N^{D_\kappa+o(1)},\qquad
 D_\kappa=\min\{(u-\kappa)_+/4,(v-\kappa)_+/2\}.
\]
A class taken before a \(K\)-invertible integral affine change has the same bound.

*Proof.* An integral affine map sends one class into one class. Subtraction of a class member and division by \(p^l\) preserve integrality, definiteness and plane occupancy and replace \(t_i\) by \((t_i-\kappa)_++o(1)\). Work at \(l=0\). Proper intersection with the quadric, or with a distinct conjugate of a geometric curve component, costs \(O_{\deg\mathcal C}(1)\) by the supplied degree bounds. A planar component costs \(N^{o(1)}\) (its real points have real affine span of dimension at most two). Fix a remaining geometrically integral \(K\)-component \(C\) of degree \(m\) on the quadric. Its infinity divisor on the normalization has degree \(m\) and no real support, hence \(m\) is even. A degree-two curve is planar by the hyperplane-section bound, hence \(m\ge4\).

For \(s=4\), choose \(L\) a bounded integral combination of the last three coordinates missing the points of \(C\) at infinity. Their common base point \([0:1:0:0:0]\) violates definiteness. Each point excludes one proper linear subspace. A product of at most \(m\) nonzero linear forms cannot vanish on all of \(\{0,\ldots,m\}^3\). Then \([x_0:L]\) has generic fibre degree \(m\). A bounded integral linear form \(Y\) separates the points of the separable generic fibre by the same finite-grid argument on pairwise differences. Thus \([K(L,Y):K(L)]=m\ge4\).
For \(s=2\), take \(L=x_3\) or \(x_4\) nonconstant, since otherwise \(C\) is planar. On the smooth projective model the generic fibre of \(L\) has \([K(C):K(L)]\) distinct points outside the finitely many branch values and images of missing points. A real fibre there beyond the bounded real range on the ellipsoid consists of conjugate pairs, so this degree is even and positive. Some original coordinate \(Y\notin K(L)\) since the coordinates generate the function field. In both cases \(1,Y,\ldots,Y^{s-1}\) are independent over \(K(L)\).

Translate by a sampled point. Bound each embedding of \(L,Y\) by \(H_L,H_Y\) respectively, with \(H_L\asymp_m\max(2,N^{u/2})\) for \(s=4\), \(H_L\asymp_m\max(2,N^{v/2})\) for \(s=2\), and \(H_Y\asymp_m\max(2,N^{t_1/2})\). For the columns \(L^iY^j\), \(0\le i\le n,\ 0\le j<s\), set
\[
 b=s(n+1),\quad M=\tbinom b2,\quad I=sn(n+1)/2,\quad J=(n+1)s(s-1)/2 .
\]
The plane image has degree \(\le m\) by pulling back a generic line. Normalize the first-place variables by \(H_L,H_Y\). Cut the bounded plane image at boundary intersections, singular and vertical critical points, and zeros of nonidentically zero derivative numerators through order \(b\). Implicit differentiation and the degree bound give \(O_{m,n}(1)\) cuts. Constant or straight graphs satisfy the same bounds directly. On each resulting graph \(y=f(x)\), at distance \(\rho\) from the nearer endpoint, \(|f^{(j)}|\ll_j\rho^{-j}\) for \(1\le j<b\) by taking a \(j\)-fold difference of step \(\pm\rho/(2j)\) toward increasing \(|f^{(j)}|\), using the signs of derivatives through order \(b\). Normalized endpoint intervals of length \(H_L^{-3}\) have \(O(1)\) scalar values by norm spacing, each with at most \(m\) preimages on \(C\). On the remaining \(O(1+\log N)\) dyadic intervals of length \(O(\rho)\), rescaling gives bounded derivatives through order \(b-1\). For a relative subinterval of length \(\lambda\), successive divided differences factor the Vandermonde product out of a \(b\)-row evaluation determinant. At the other place use column bounds. Thus
\[
 |\mathrm N\Delta|\ll_{m,n}H_L^{2I}H_Y^{2J}\lambda^M .
\]
Repeated abscissae on one graph give repeated image rows. Take \(\lambda=c_{m,n}(H_L^{2I}H_Y^{2J})^{-1/M}\) with \(c_{m,n}\) sufficiently small. All full minors vanish. A nonzero column relation cuts \(C\) properly by independence, in \(O_{m,n}(1)\) points. Since \(I/M\to1/s\), \(J/M\to0\), the two counts have exponents \(u/4,v/2\), respectively (first \(N\to\infty\), then \(n\to\infty\)). \(\square\)

[PROVED] \(\mathbf{C2}\). Let \(Q(z)=z\cdot z-4n_j\), \(R_\pm=2\sqrt{n_j^\pm}\), and let a subpacket have angular length \(O(N^{-a+b})\) and transverse radius \(O(N^{-a})\), \(0\le b<a\). For a degree-\(D\) full integral evaluation minor in the monic shell basis, if \(\Delta\ne0\), then
\[
 I=\binom{D+2}{3},\quad L=(D+1)I/2,\quad b_0=2a-3/4,
\quad \log_N|\mathrm N\Delta|
 \le(3/2-4a+2b)L+(1/2-a+b)I+o_D(1)
 =(b-b_0)D^4/6+O_{a,b}(D^3)+o_D(1).
\]
For a ball of radius \(O(N^{-r})\) on the normalized sphere use \((a,b)=(r,0)\).

*Proof.* In unit midpoint coordinates \((1-U,X,Y,Z)\),
\[
 X^2=2U-U^2-Y^2-Z^2,\qquad
 (|U|,|X|,|Y|,|Z|)\ll (N^{-2a+2b},N^{-a+b},N^{-a},N^{-a}).
\]
For \(X^iY^j Z^k U^l\) with \(i\le1,\ i+j+k+l\le D\), the number and exponent sums by stars and bars are
\[
 h_D={D+3\choose3}+{D+2\choose3}=\sum_{n=0}^D(n+1)^2,\quad
 (I,L,L,L),\quad L={D+3\choose4}+{D+2\choose4}.
\]
Division of the original variables by each radius extracts \((R_+R_-)^{3L+I}\) from the norm. The first-place affine rotation followed by monic reduction has bounded coefficients at fixed \(D\) and preserves the degree filtration. Hadamard in the two bases bounds the norm by \(O_D(1)c_R^{3L+I}N^{(-a+b)(2L+I)-2aL}\). For a ball choose a sampled unit direction \(q\) as radial axis. Then \(q\cdot(q'-q)=-|q'-q|^2/2\) for each sampled unit direction \(q'\). A negative quartic coefficient forces all minors to vanish for large fixed \(D\). The monic columns are independent modulo \(Q\), giving a proper cut. \(\square\)

[PROVED] \(\mathbf{C3}\). In a node of \(\mathbf{C2}\), use any containing packet's integral coordinates satisfying \(\mathbf{C1}\). Put \(\gamma=b-b_0\), or \(\gamma=3/4-2r\) in a ball. For fixed \(B_0\), \(\kappa>2\gamma_+/3\) and positive fixed slack in \(z_*>2\kappa+D_\kappa\),
\[
 \sum_{\substack{S\subset Q^h\ {\rm geom.\ integral\ surface}\\
 \deg S\le 2B_0,\ |S\cap{\rm node}|>N^{z_*}}}\deg S\le 2D(B_0,\gamma,\kappa).
\]

*Proof.* In the homogeneous shell ring \(A\), the given quadric divisor lemma gives \(I_A(S_i)=(G_i)\), \(j_i=\deg G_i=\deg S_i/2\). Distinct prime generators have intersection ideal equal to their product ideal. A proper bounded-degree cut costs \(N^{D_0+o(1)}\) by \(\mathbf{C1}\). \(D_0-D_\kappa\le\kappa/2\). Thus at degree \(j_i\) the kernel on rich sample rows consists precisely of the multiples of the generator modulo \(Q^h\). Maximal minors in the monic basis give its representative over \(O\) of height \(N^{O_{B_0}(1)}\) at both places. A nonzero affine Jacobian minor of the prime complete intersection exists at its generic point by separability. Its zero locus costs \(N^{D_0+o(1)}\).

Suppose distinct generators first exceed total degree \(D\). For \(r_i=D-\sum_{h<i}j_h\), take a restriction basis of size \(n_i=h_{r_i}-h_{r_i-j_i}\) on \(S_i\), \(h_{t<0}=0\). Multiply by earlier generators. The resulting basis of \(A_D\) has nonzero integral transition determinant of polynomial height. For \(j_i=1\) exclude also a spatial pivot and the rank-four discriminant of the restricted projective quadric (a rich real sphere section has positive radius). Exclude primes dividing the absolute norms of these numbers. An additional nonzero row Jacobian norm excludes \(O_{D,B_0}(\log N)\) primes per smooth row. Averaging over odd \(p\le(\log N)^4\) leaves one \(p\) retaining at least half the rows in every group, with a unit Jacobian minor at each prime over \(p\). The groups number at most \(D+1\). Indeed \(\log{2t\choose t}\ge t\log4-\log(2t+1)\) and each prime-power contribution is \(\le\log(2t)\), giving \(\pi(2t)\gg t/\log t\).

Take the least \(l\) with \(p^{2l}\ge N^\kappa\). Of at most \(p^8p^{4(l-1)}=N^{2\kappa+o(1)}\) classes, one per group contains \(>N^{D_\kappa+\epsilon}\) rows for fixed \(\epsilon>0\). Indeed each smooth lift has two free coordinates at each prime over \(p\), and the product of residue cardinalities is \(p^2\). By \(\mathbf{C1}\) no proper cut of degree \(\le D\) contains such a class sample. Select \(n_i\) rows on which the multiplied restriction block has full rank. The full evaluation matrix is block triangular. The monic-basis determinant differs by a \(p\)-unit.

At a prime over \(p\), smooth implicit coordinates have integral power series in two free differences in \(\mathfrak p^l\) (solve successively by the unit Jacobian). Distinct local monomials in a nonzero determinant term give valuation \(\ge l E_2(n_i)\), \(E_2(n)=(2\sqrt2/3)n^{3/2}+O(n)\) by counting total degrees. For \(j_i\ge2\), \(n_i=j_i r_i^2+O_{B_0}(r_i+1)\) and \((2\sqrt2/3)\sqrt{j_i}\ge1\), so
\[
 E_2(n_i)\ge j_i r_i^3-O_{B_0}((r_i+1)^2)
 \ge\sum_{t=\max(0,r_i-j_i+1)}^{r_i}t(t+1)^2-O_{B_0}((r_i+1)^2).
\]
For \(j_i=1\), the supplied F3 rectangle bound gives \(l r_i(r_i+1)^2\). In a unit chart after splitting the smooth quadric the coordinates are \((1,U,V,UV)\). Center each parameter inside its class and sum the degrees of \(U^aV^b,\ 0\le a,b\le r_i\). Previous factors are integral row factors. Summing the blocks at the primes over \(p\) gives
\[
 \log_N|\mathrm N\Delta|\ge (\kappa+o(1))
 \left[\sum_{m=0}^D m(m+1)^2-O_{B_0}(D^3)\right],
 \qquad \sum_{m=0}^D m(m+1)^2=\frac{D(D+1)(D+2)(3D+5)}{12}.
\]
With \(D\) fixed sufficiently large, \(\kappa/4>\gamma/6\) contradicts \(\mathbf{C2}\). The congruence and determinant were taken in the original integral shell variables. The proper-cut estimates apply in any indicated parent coordinates. \(\square\)

[PROVED] \(\mathbf{C4}\). In a full-rank packet with widths from \(\mathbf{P1}\), every geometric divisor of bounded generator degree \(j\ge2\) contains at most \(N^{T/4+o(1)}\) points.

*Proof.* Shift and balance the four integral coordinate rows, replacing \(t_i\) by \((t_i)_+\) at cost \(O(1/\log N)\). Each row has embedded lengths polynomial in \(N\) by \(\mathbf{P1}\) and the least singular value of \(A_\theta\). The inverse has polynomial height after clearing the determinant. The transformed shell is a nonsingular projective quadric with definite quadratic part at both places. E5 bounds every plane fibre, and (H3) gives \(\#Z_J\le N^{v+w+o(1)}\) by fixing the last two coordinates. Interpolation as in \(\mathbf{C3}\) gives either a proper curve cut (cost \(\le N^{u/4+o(1)}\)) or a generator of polynomial height. The supplied F3 surface estimate gives for \(m=2j=4\) exponent \((u+w)/2\), at most \(T'/4\) for \(T'=2u+v+w\le T+O(1/\log N)\). For \(m\ge6\) the exponent is at most
\[
 \min\{w+u/4,\ \max((u+v)/\sqrt m,\ u/4+(u+v)/(2\sqrt m))\}.
\]
Here \(u+2(u+v)/\sqrt m\le T'\). If \(4w+u>T'\), then \(3w>u+v\), hence \(T'>(7u+4v)/3\ge 11(u+v)/6\ge4(u+v)/\sqrt m\). This proves the claim. \(\square\)

[PROVED] \(\mathbf{C5}\). Put \(a_0=381/1040\), \(k_b=2(b-b_0)_+/3\), \(Z(b)=2k_b+D_{k_b}\) in the final packet coordinates. For any real two-plane, under
\[
 a_0\le a<9/20,\qquad \max(0,b_0)<\eta\le (25a-9)/11,\qquad \eta<a ,
\]
each full-rank packet of length \(\asymp N^{-a+\eta}\) has a family \(\mathcal H_J\) of \(O_{a,\eta,h}(1)\) affine hyperplanes such that, for sufficiently small fixed \(h>0\),
\[
 \#(Z_J\setminus\textstyle\bigcup\mathcal H_J)
 \le N^{\max(T/4,Z(\eta),E)+O(h)+o(1)},\qquad
 E=\begin{cases}\eta+3(3/8-a)+1/80,&a\le3/8,\\0,&a>3/8.\end{cases}
\]
A deficient packet is contained in one hyperplane.

*Proof.* For \(a>3/8\) seed at \(b=b_0-h>0\). By \(\mathbf{C2}\) and divisor decomposition there are boundedly many bounded-degree surfaces per seed, excluding components at infinity. Coarsen in nested phase intervals up to \(b=\eta\), with increments \(\le h\) in \(O_{a,\eta,h}(1)\) levels (take ceilings of successive subdivision ratios). In each parent retain child divisors containing \(>N^{Z(b)+4h}\) parent points. With \(\kappa=k_b+h\) this exceeds \(N^{2\kappa+D_\kappa+h}\). \(\mathbf{C3}\) bounds the list size. Generator degrees never increase. The number of child lists per final packet at this level is \(O_h(N^{\eta-b+O(h)})\). For \(b\ge b_0\),
\[
 Z(b')-Z(b)\ge(2-1/2)(k_{b'}-k_b)=b'-b\qquad (b'\ge b).
\]
The strip \(b_0-h\le b\le b_0\) costs another \(O(h)\) in exponent. All discarded points therefore cost \(N^{Z(\eta)+O(h)+o(1)}\).

For \(a\le3/8\) subdivide first into phase intervals of length \(\asymp N^{-a}\). Subdivide \((\theta,y_1,y_2)\) on levels \(a\le r\le3/8+h\) of mesh \(\le h\) in cells of side \(O(N^{-r})\). The sphere parametrization in \(\mathbf{P1}\) has bounded derivatives there. Across the final packet a level contributes \(O_h(N^{\eta+3(r-a)+O(h)})\) child lists. Seed by \(\mathbf{C2}\) at \(r=3/8+h\). A deficient nonempty node may instead keep one containing \(K\)-hyperplane of positive section radius. Two distinct points exclude tangency. For a singleton choose a coordinate functional nonparallel to its radius. This section is geometrically integral. At a full-rank ball node use its own width sum \(T_r=2-5r+O(1/\log N)\). For \(D_\kappa>0\),
\[
 T_r\ge 2u+v+w+O(1/\log N)\ge3\kappa+10D_\kappa+O(1/\log N).
\]
Thus, with \(k_r=2(3/4-2r)_+/3\), \(\kappa=k_r+h\), a threshold exponent \(\max(2k_r,T_r/10+17k_r/10)+O(h)\) with positive slack suffices for \(\mathbf{C3}\). On \([a,3/8]\) the functions \(3r+2k_r\) and \(3r+T_r/10+17k_r/10\) have slopes \(1/3,7/30\). At \(3/8\) their maximum is \(9/8+1/80\). Including the last strip gives total discard exponent \(\le E+O(h)\). The resulting bounded lists at \(b=0\) coarsen in phase as above with \(b_0\le0\). In either construction the surviving linear generators supply real hyperplanes (take a nonzero real affine equation or real or imaginary part). Apply \(\mathbf{C4}\) to all other survivors. All bounds are uniform in the frame. \(\square\)

[PROVED] \(\mathbf{C6}\). For \(s=4n_j\ne0\), the curve
\[
 z_0=z_1,\qquad z_1z_3=z_2^2,\qquad \sum_{i=0}^3 z_i^2=s
\]
is geometrically integral and nonplanar, with generic \(z_3\)-fibre of size four.

*Proof.* On \(z_1\ne0\), put \(t=z_2/z_1\). Then \(z_3=t^2z_1\) and \(z_1^2(t^4+t^2+2)=s\). The quartic has four simple roots, so the extension of \(\bar K(t)\) is quadratic. A second affine linear equation would give \(c+z_1(b_0+b_1t+b_2t^2)=0\), forcing all coefficients to vanish. The two points with \(z_1=0\) occur at \(u=1/t=0\) on \(z_1=u^2z_3,\ z_2=u z_3,\ z_3^2(1+u^2+2u^4)=s\), smooth there. For generic \(z_3\), the equation \(2z_1^2+z_3z_1+z_3^2=s\) has two simple nonzero roots and each gives two square roots of \(z_3z_1\). \(\square\)
