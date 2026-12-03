[PROVED] Let \(O=\mathbb Z[\sqrt2]\), \(K=\operatorname{Frac}O\), and let \(P\subset O^4\) lie on a nonsingular affine \(K\)-ellipsoid with positive definite quadratic part at both places. Suppose both-place coordinate diameters are \(O(N^{t_i/2})\), with \(O(1)\ge t_1\ge t_2=u\ge t_3=v\ge t_4=w\ge0\), and every real affine two-plane contains \(N^{o(1)}\) points of \(P\). For every curve union \(C\) on the ellipsoid of bounded total degree,
\[
 \#(P\cap C)\le N^{\min(u/4,\,v/2)+o(1)}.                                      \tag{C1}
\]
For a class of the original numerators modulo \(p^k O^4\) in the coordinates of (2) of \(01\), \(p^{2k}=N^{\kappa+o(1)}\), the exponent in (C1) is at most
\[
 d'_\kappa=\min\{(u-\kappa)_+/4,\ (v-\kappa)_+/2,\ (v-\kappa)_++(w-\kappa)_+\}.    \tag{C2}
\]

*Proof.* The \(u/4\) bound is checked S4al (A4). Ignore components at infinity. Each non-\(K\)-stable geometric component contributes \(O_M(1)\) points by intersection with a distinct conjugate, for total degree \(\le M\), by checked (A1). Planar components contribute \(N^{o(1)}\). On a remaining \(K\)-stable geometrically integral component \(D\), some \(L\in\{x_3,x_4\}\) is nonconstant, since two constant coordinates put \(D\) in a plane. Translate by a sampled point, preserving all degree bounds.

Put \(m'=[K(D):K(L)]\). The extension is finite separable. Over an open subset of the affine \(L\)-line each geometric fibre has \(m'\) distinct points. Indeed choose a primitive linear coordinate combination for the separable coordinate tuples, express the four coordinates rationally in it and \(L\), and invert the finitely many denominators in \(K[L]\) and the discriminant to obtain the monic separable presentation there. The fibre is cut by a proper affine hyperplane, so \(m'\le M\) by (A1). For a regular real value outside the bounded range of \(L\) on the real ellipsoid the fibre has no real point. Complex conjugation therefore pairs its geometric points and \(m'\ge2\) is even. One original coordinate \(Y\) is outside \(K(L)\), since all four generate \(K(D)\). Consequently
\[
 \{L^iY^j:0\le i\le d,\ 0\le j\le1\}
\]
is independent on \(D\), with \(h=2(d+1)\) columns, degree sums \(S_L=d(d+1)\), \(S_Y=d+1\).

Complete \(L\) by the three other coordinate functions \(Y_1,Y_2,Y_3\). Each plane image \((L,Y_i)\) has an irreducible relation of degree \(\le M\), by degree comparison on the graded image ring as in checked (A3). The derivative in \(Y_i\) is nonzero generically by separability. The three pullbacks therefore have a generically invertible Jacobian in the \(Y_i\). Interpolate all degree-\(\le M\) relations on \(P\cap D\). Any extra relation cuts \(D\) in \(O_M(1)\) points by (A1). Otherwise integral cofactor bases of this kernel have both-place height \(N^{O_M(1)}\) in the translated coordinates, and among these forms some three have a Jacobian minor \(J\) in the complementary coordinates nonzero generically. The set \(D\cap\{J=0\}\) costs \(O_M(1)\) by (A1).

For each other row assign an odd rational prime \(l\le(\log N)^4\) avoiding the nonzero norm of its minor, possible by the binomial prime count in \(01\) and the polynomial bound on the norm. Fix \(\delta>0\) and for each such prime take the least power \(B=l^b\ge N^{v/4+\delta}\). For this prime at most \(l^8\) classes modulo \(l O\) are occupied. Within an assigned class the invertible minor leaves one free coordinate, so each successive lift has at most \(l^2\) choices. Thus all primes together give \(N^{v/2+2\delta+o(1)}\) classes modulo their respective \(BO\).

In one class the dependent coordinates expand in integral power series in the centered free coordinate at each prime over \(l\). The invertible minor solves the coefficients successively, and uniqueness modulo successive prime powers identifies the series with every row in the class. Alternation in any full column determinant \(\Delta\) requires distinct one-variable exponents. Its norm, if nonzero, satisfies
\[
 2(v/4+\delta)\binom h2\ \le\ \log_N|\mathrm N\Delta|
 \ \le\ v d(d+1)+t_1(d+1)+o_d(1).
\]
The lower bound uses divisibility by \(B^{\binom h2}\) at every prime over the unramified rational prime \(l\), equivalently membership in \(B^{\binom h2}O\). The upper bound multiplies the two archimedean column estimates. Since \(\binom h2=(d+1)(2d+1)\), fixed sufficiently large \(d=d(\delta,\sup t_1)\) gives a contradiction. Each class thus lies in a proper degree-\(\le d+1\) cut of \(D\) by the independent columns, also when there are fewer than \(h\) rows. Summing the \(O_{M,d}(1)\) points per class and taking \(\delta\downarrow0\) proves (C1). For (C2), subtract one point and divide the integral transformed coordinates by \(p^k\) in the specified class. The diameters have exponents \((t_i-\kappa)_++o(1)\), and plane occupancy is preserved. Apply (C1) and the last-two-coordinate bound (3) of \(01\). \(\square\)

[PROVED] In a full-rank spherical node of radius \(O(N^{-r})\), \(T_r=2-5r\), the exponents of (C2) satisfy
\[
 d'_\kappa\le (T_r-3\kappa)_+/10+o(1).
\]
For \(a\le r\le3/8\) put \(k_r=\frac43(3/8-r)\). The strict fine-base loss inequality for spherical subdivision, using this bound at each such node, is
\[
 \eta+3(3/8-a)+\frac1{80}<\frac{2-5a+3\eta}{4}
 \quad\Longleftrightarrow\quad \eta<7a-\frac{51}{20}.                  \tag{C3}
\]

*Proof.* If \(X=d'_\kappa>0\), then \(u\ge\kappa+4X\), \(v\ge\kappa+2X\), whence \(3\kappa+10X\le 2u+v+w\le T_r+o(1)\). The no-class exponent is at most \(T_r/10+o(1)\). In (1)–(3) of \(01\), write \(\kappa=k_r+O(h)\) with positive mesh slack. The richness threshold can be taken within \(O(h)+o(1)\) of \(\max(2k_r,T_r/10+17k_r/10)\). The slopes in \(r\) of \(3r+2k_r\) and \(3r+T_r/10+17k_r/10\) are \(1/3\) and \(7/30\). Thus \(\eta+3(r-a)\) plus this threshold is largest at \(r=3/8\), where \(T_r=1/8\), \(k_r=0\). This gives (C3). \(\square\)
