[PROVED] \(\displaystyle K=\mathbb Q(\sqrt2),\ O=\mathbb Z[\sqrt2],\ N=2^t,\ n_{2j}=2^j,\ n_{2j+1}=2^j(2+\sqrt2),\ R_\pm=\sqrt{\sigma_\pm n_t},\ R=R_+,\ R_+R_-=\sqrt N.\)
Let \(z=2w,\ w\in\mathcal O,\ w\cdot w=n_t,\ q=z^+/(2R)\), with \(\mathcal O\) of Appendix E. Put \(e=N^{-a},\ B=N^{-a+b}\), and
\[
 Z_J=\{z:\ |P_{\Pi^\perp}q|\le Ce,\ \arg P_\Pi q\in J\},\qquad
 |J|\le CB,\quad \Pi\in{\rm Gr}_2(\mathbb R^4),\quad b\le a.
\]
For the full minors in the monic basis of \(K[z]_{\le D}/(Q)\), \(Q=z\cdot z-4n_t\), put \(I=\binom{D+2}3,\ L=(D+1)I/2,\ b_0=2a-3/4\). Then
\[
 \log_N|{\rm N}\Delta|\le U_D+O_D(1/\log N),\qquad
 U_D=\begin{cases}
 (3/2-4a+2b)L+(1/2-a+b)I,&b\ge0,\\
 (3/2-4a+b)L+(1/2-a)I,&b<0 .
 \end{cases}                                                     \tag{1}
\]
\(\Delta\ne0\) is understood. For a spherical ball of radius \(CN^{-r}\) use \((a,b)=(r,0)\).

*Proof.* In the radial, longitudinal and transverse axes at the midpoint,
\[
 q=(1+x,v,y_1,y_2),\quad
 (|x|,|v|,|y_1|,|y_2|)\ll(\max(B,e)^2,B,e,e),\quad
 2x+x^2+v^2+y_1^2+y_2^2=0 .
\]
For \(B\ge e\) eliminate \(v^2\), for \(B<e\) eliminate \(y_1^2\). Rotation, translation and these degree-nonincreasing reductions have bounded coefficients at fixed \(D,C\). The two slices of monomials with eliminated-variable degree \(0,1\) give respectively \(\binom{D+3}3,\binom{D+2}3\) columns. The exponent sum in each unrestricted variable is
\(\binom{D+3}4+\binom{D+2}4=L\), and the restricted sum is \(I\). Write \(S=3L+I\). Division of the original columns by \((2R)^{|\alpha|}\) at \(+\), and by \((2R_-)^{|\alpha|}\) at \(-\), costs \((4\sqrt N)^S\) in the norm. The normalized minus determinant is bounded. The plus determinant is bounded by the product of the local column bounds times a bounded transition determinant. Its width factor is \(B^{2L+I}e^{2L}\) or \(e^{3L+I}B^L\). This gives (1). At a ball centre the three tangential widths coincide. If \(U_D<0\), all full minors vanish eventually by integrality. Border a maximal nonsingular minor with one further column to obtain a nonzero kernel vector of both-place height \(N^{O_D(1)}\). Rank zero permits a coordinate vector. The original monic basis, with second exponent \(\le1\), is independent modulo \(Q\). \(\square\)

[PROVED] For a packet with \(b=\eta\ge0\) put \(T=2-5a+3\eta\). For a ball put \(T=2-5r\). In full affine \(K\)-rank there exist \(z_0\) in the sample and \(M\in{\rm GL}_4(K)\cap O^{4\times4}\) such that
\[
 x=M(z-z_0),\quad |x_i^\pm|\ll N^{t_i/2},\quad t_1\ge t_2=u\ge t_3=v\ge t_4=w_4\ge0,\quad \sum_i t_i\le T+O(1/\log N).
                                                               \tag{2}
\]
The sample has size \(\le N^{v+w_4+o(1)}\). Every nonlinear geometric surface divisor of bounded generator degree on \(Q^h\) contains at most \(N^{T/4+o(1)}\) sample points.

*Proof.* For a row \(l\in O^4\) use the Euclidean lattice of
\((R\,{\rm diag}(B^2,B,e,e)U l^+,R_-l^-)\) with \(U\) the orthogonal frame of (1). Put \(B=e=N^{-r}\) for a ball. Its covolume is exactly \((2\sqrt2)^4(RR_-)^4B^3e^2=64N^T\). Each pairing on a difference has both moduli \(\ll\) the lattice length. A nonzero row has a nonzero integral pairing in full rank, hence length \(\gg1\). For the increasing real minima \(m_j\), choose a shortest independent flag and divide the orthogonal increments by \(m_j\). A lattice vector with last nonzero increment \(j\) had length \(\ge m_j\), hence has new length \(\ge1\). Packing half-unit balls gives \(\prod m_j\ll N^T\). A \(K\)-space of dimension \(i-1\) has two-place span of real dimension \(2i-2\). Successively choose independent rows of lengths \(\lambda_i\le m_{2i-1}\). Then \(\prod\lambda_i^2\le\prod m_j\). Reorder \(2\log_N\max(1,\lambda_i)\) to give (2). The inverse widths bound the entries of \(M\) polynomially at both places. The substitution and its inverse preserve the affine plane count of E5, and clearing \(\det M\) preserves polynomial height and definiteness of the shell. By H3 the last two coordinates have \(O(N^{v+w_4})\) pairs. Their fibres are affine two-planes.

By S4al (A1) a surface of generator degree \(j\ge2\) either has all the sampled points in a bounded-degree proper cut or has an integral equation modulo the shell of polynomial height. The first alternative costs \(N^{u/4+o(1)}\) by (A4). In the second discard empty affine parts and apply (A2). Write \(m=2j\), \(T'=2u+v+w_4\le T+O(1/\log N)\). For \(m=4\), (G2) has exponent \((u+w_4)/2\le T'/4\). Since a hyperplane section has degree two, \(x_4=\mathrm{const}\) cuts a degree-\(m\) integral surface properly for \(m>2\). For \(m\ge6\), (A4) on these slices, and (G3) on the surface, give the exponent
\[
 \min\{w_4+u/4,\ \max((u+v)/\sqrt m,\ (u+v)/(2\sqrt m)+u/4)\}.
 \]
Here \(u+2(u+v)/\sqrt m\le T'\). If \(4w_4+u>T'\), then \(3w_4>u+v\) and \(T'>(7u+4v)/3\ge11(u+v)/6\ge4(u+v)/\sqrt m\). This proves the surface bound. \(\square\)

[PROVED] On an affine ellipsoid over \(K\) definite at both places, suppose \(P\subset O^4\) has the coordinate diameters of (2) and affine two-plane counts \(N^{o(1)}\). For a curve union of degree \(\le M_0\), the point exponent is \(\le\min(u/4,v/2)\). In an original residue class modulo \(p^jO^4\), \(p^{2j}=N^{\kappa+o(1)}\), every proper bounded-degree cut of a bounded-degree surface divisor has exponent at most
\[
 D_\kappa=\min\{(u-\kappa)_+/4,\ (v-\kappa)_+/2,\ (v-\kappa)_++(w_4-\kappa)_+\}.
                                                               \tag{3}
\]
Dropping the middle entry gives (3) of H1.01.

*Proof.* Translate by one integral point for polynomial coordinate heights. S4al (A1),(A4) give the \(u/4\) bound, the proper-cut degree bound and the \(O_{M_0}(1)\) intersection bound with a distinct conjugate curve. A planar component costs \(N^{o(1)}\). For a remaining geometrically integral \(K\)-curve \(C\), one of \(x_3,x_4\), denoted \(l\), is nonconstant. The extension \(K(C)/K(l)\) is separable of degree \(m'\). A linear combination separating the \(m'\) conjugate coordinate tuples generates it. Clearing denominators for the coordinates and the monic minimal polynomial, and excluding its discriminant and denominators on the base line, gives fibres with \(m'\) distinct affine points. A general real fibre beyond the maximum of \(l\) on the ellipsoid has conjugate pairs only. Thus \(m'\) is even, \(2\le m'\le M_0\) by the hyperplane cut. Choose a coordinate \(y\notin K(l)\). The \(H=2(d+1)\) columns \(l^i y^j\), \(0\le i\le d,\ 0\le j\le1\), are independent on \(C\).

For each complementary coordinate \(y_h\) the plane image \((l,y_h)\) has degree \(\le M_0\) by the homogeneous image-ring inclusion, and its defining relation has nonzero \(y_h\)-derivative by separability. These three relations have independent complementary gradients generically. Interpolation of all degree-\(\le M_0\) relations by minors on \(P\cap C\) either gives an extra cut of size \(O_{M_0}(1)\), or gives a polynomial-height basis for the geometric relations. Three basis gradients have a nonzero complementary minor \(J\) on \(C\). Its zeros cost \(O_{M_0}(1)\).

For a remaining point, \(0<|{\rm N}J|\le N^{O_{M_0}(1)}\), with \(O_{M_0}(\log N)\) prime divisors. From \(4^n/(2n+1)\le\binom{2n}n\le(2n)^{\pi(2n)}\) (each prime contributes a power at most \(2n\)), \(\pi(2n)\gg n/\log(2n)\). Assign the point an odd prime \(p\le(\log N)^4\) avoiding its norm. Fix \(\epsilon>0\) and the least \(P_p=p^j\ge N^{v/4+\epsilon}\). An initial class mod \(pO\) admits at most \(p^2\) lifts per digit for assigned points, since one free digit determines three dependent digits by \(J\). The sum of the numbers of classes mod \(P_pO\) is at most \(N^{v/2+2\epsilon+o(1)}\), using \(p^8\) initial classes. In each local completion over \(p\), expand the dependent differences in \(l-l_*\) at a row. The same unit Jacobian determines the coefficients of each homogeneous order. The resulting integral power series agree with the rows by successive congruence uniqueness. In a determinant, equal powers in the row expansion cancel by alternation. Thus a nonzero full minor would satisfy
\[
 2(v/4+\epsilon)(d+1)(2d+1)\le\log_N|{\rm N}\Delta|
 \le v d(d+1)+t_1(d+1)+O_d(1/\log N).
 \]
The lower bound uses both places over a split \(p\), or residue degree two at an inert \(p\). Large fixed \(d\) contradicts the inequality. By independence, each class lies on a proper cut of degree \(\le d+1\), with at most \(M_0(d+1)\) points. Let \(\epsilon\downarrow0\). Within an original congruence class \(x-x_*\in p^j O^4\) since \(M\) is integral. Division by \(p^j\) changes diameters to exponents \((t_i-\kappa)_++o(1)\). Plane incidence is preserved. Applying the curve and last-two-coordinate bounds gives (3). \(\square\)

[PROVED] Write \(U_D=\delta_Y D^4/6+O(D^3)\), with \(\delta_Y=b-b_0,\ b/2-b_0,\ 3/4-2r\) in the positive-\(b\), negative-\(b\), and ball cases respectively (use the first at \(b=0\)). Suppose the exponents for proper bounded-degree cuts in \(Y\) and in each class are \(d_0,d_\kappa\). Uniformly for fixed positive margins,
\[
 \kappa>\tfrac23(\delta_Y)_+,\quad z_*>\max(d_0,2\kappa+d_\kappa)
 \ \Longrightarrow\
 \sum_{\substack{S\ {\rm distinct\ integral\ geometric\ divisors}\\
 j(S)\le B_0,\ |Y\cap S|>N^{z_*}}}j(S)\le D_* .
                                                               \tag{4}
\]
\(D_*\) is fixed independently of the rows and frame.

*Proof.* The monic shell dimensions are \(h_l=\sum_{i=0}^l(i+1)^2\), zero for \(l<0\). In the factorial shell ring of (A1), a rich divisor has restriction kernel in degree \(j(S)\) equal to its generator line because any extra relation defines a proper cut. A polynomial-height integral representative \(G_i\) follows by minors. In the affine chart \(Q,G_i\) have a generically nonzero two-column Jacobian minor since their ideal is prime and the characteristic-zero function field has two independent derivations. Its vanishing is a proper cut. Select distinct divisors until \(\sum j_i>D\) for the first time. For \(\ell_i=D-\sum_{h<i}j_h,\ m_i=h_{\ell_i}-h_{\ell_i-j_i}\), lift monomial bases of the \(m_i\)-dimensional restrictions, multiplying by \(\prod_{h<i}G_h\). Successive principal restriction kernels give a full basis with nonzero polynomial-height integral transition determinant \(c\).

Exclude primes dividing \({\rm N}(2c)\). For each linear \(G_i\) exclude also the norms of a nonzero spatial elimination coefficient and the cleared determinant of the restricted quaternary form. The section has positive real radius (at least two points), so this determinant is nonzero. Exclusions cost \(O_{D,B_0}(\log N)\) primes. At each smooth row choose a nonzero Jacobian minor whose norm loses \(O_{D,B_0}(\log N)\) primes. Sum the bad fractions in the \(\le D+1\) groups, then average over primes \(\le(\log N)^4\). The preceding prime bound and the \(o(1)\) singular fractions give one odd prime good for at least half of every group. For \(p^j\) least with \(p^{2j}\ge N^\kappa\), smooth rows occupy at most \(p^8p^{4(j-1)}=N^{2\kappa+o(1)}\) classes on each divisor, by the two free lift digits. Choose a class with \(>N^{d_\kappa+\epsilon}\) points per group. Each own block has full column rank there, since every nonzero block combination cuts the divisor properly. Select independent rows per block. The entire determinant is block triangular, nonzero, and equals \(c\Delta\) up to sign.

At \(\mathfrak p\mid p\) normalize \(v(p)=1\). For \(j_i\ge2\) the same integral series argument in two free differences gives \(v(\det_i)\ge j E_2(m_i)\), where \(E_2(n)\) sums the first \(n\) bivariate monomial degrees. If \(\ell=\ell_i\ge1\), then \(m_i\ge\ell^2+(\ell+1)^2\) and
\[
 E_2(m_i)\ge 2\ell m_i-\binom{2\ell+2}3\ge\ell m_i
 \ge\sum_{s=\max(0,\ell-j_i+1)}^\ell s(s+1)^2.
 \]
The middle inequality follows from \(3m_i\ge(2\ell+2)(2\ell+1)\). \(\ell=0\) costs zero. For \(j_i=1\) the eliminated unimodular quaternary quadric splits as \(AD-BC=0\) over a valued extension with integral change of basis, by successively splitting off unit diagonal entries by odd-characteristic polarization and adjoining their unit square roots and \(\sqrt{-1}\). The changes have unit determinants. One entry is a unit throughout the class since the homogeneous coordinates include \(1\). Divide by that entry and use \((1,U,V,UV)\). Removing previous row factors of nonnegative valuation, the columns are integral combinations of \(U^iV^h,\ 0\le i,h\le\ell\). Translating the parameters by the base row gives valuation at least \(j\sum_{i,h}(i+h)=j\ell(\ell+1)^2\). Unit row scalings preserve it. Thus at either splitting type,
\[
 \log_N|{\rm N}\Delta|\ge\kappa S_D,\qquad
 S_D=\sum_{\ell=0}^D\ell(\ell+1)^2=(3D+5)I/2 .
 \]
Choose \(D_*\) with \(\kappa S_{D_*}>U_{D_*}\), possible since \(S_D=D^4/4+O(D^3)\). The contradiction with (1) proves (4). A fixed upper bound on the lower-order coefficients and a fixed positive gap in \(3\kappa/2-\delta_Y\) give a single \(D_*\). \(\square\)
