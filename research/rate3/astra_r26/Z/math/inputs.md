[PROVED] \(e(v)=\exp(2\pi i v),\ d(n)=\sum_{a\mid n}1,\ F=\mathbb Q(\sqrt2),\ R=\mathbb Z[\sqrt2],\ s=(\sqrt2)^t,\ N=2^t,\ \eta>0.\)

[CONDITIONAL: Duke–Friedlander–Iwaniec, A quadratic divisor problem, Theorem 1] \((S1,S3,S5)\).
For fixed \(W\in C_c^\infty((1,2))\) there exists \(P_W\in\mathbb R[X]_{\le2}\) for real \(W\) such that
\[
 \sum_{n\ge1}d(n)d(n+1)W(n/X)=X P_W(\log X)+O_{W,\eta}(X^{3/4+\eta}).
\]
Take \(a=b=h=1\) and the second smooth factor identically one on the translated support.

[CONDITIONAL: Blomer–Harcos, The spectral decomposition of shifted convolution sums, Theorem 1] \((S1,S5)\).
For fixed cuspidal Hecke representations \(\pi_1,\pi_2\) of level one over \(\mathbb Q\) with trivial central characters, fixed \(W_i\in C_c^\infty((1,2))\), and normalized Hecke eigenvalues \(\lambda_i\), the fixed-shift specialization gives
\[
 \sum_{n\ge1}\lambda_1(n+1)\overline{\lambda_2(n)}
 W_1((n+1)/X)W_2(n/X)
 \ll_{\pi_1,\pi_2,W_1,W_2,\eta} X^{1/2+\vartheta+\eta}
\]
with an admissible Ramanujan exponent \(\vartheta\) at the archimedean place. In the spectral expansion take shift one, absorb the factors \((n/X)^{1/2},((n+1)/X)^{1/2}\) in the tests, and use the small-argument bound at \(y=1/X\). At \(\vartheta=1/4\) the exponent is \(3/4+\eta\).

[CONDITIONAL: Shiu, A Brun–Titchmarsh theorem for multiplicative functions, Theorem 1] \((S3,S5)\).
For \(0<\delta<1,\ X^\delta\le Y\le X\),
\[
 \sum_{X<n\le X+Y} d(n)d(n+1)\ll_\delta Y(\log(2X))^3 .
\]
Cauchy–Schwarz and the modulus-one estimate for \(d^2\) give the result since \(d(p)^2=4\).

[PROVED] \((S1,S3,S5)\).
For \(W_{A,J}(u)=W(J(u-A))\),
\[
 \|W_{A,J}^{(i)}\|_\infty=J^i\|W^{(i)}\|_\infty,\qquad
 \frac{X^{2/3}}{X^{3/5}}=X^{1/15},\qquad
 \frac{X^{1/2}(X/X^{3/5})^{1/2}}{X^{3/5}}=X^{1/10}.
\]
For \(J=N^{5/13},\ L=N/J\), the four-factor angular correlation uses indices \(8r\) with \(1\le r\ll J\); \(L^2/J=N^{11/13}\), \((L^2/J)/N^{10/13}=N^{1/13}\).

[CONDITIONAL: Matthiesen, Linear correlations amongst numbers represented by positive definite binary quadratic forms, Theorem 1.1] \((S3,S5)\).
Let \(f_i\) be fixed primitive positive definite integral binary forms of discriminants \(D_i<0\),
\(r_i(n)=\#\{(v,w)\in\mathbb Z^2:f_i(v,w)=n\}\), and \(\psi_i:\mathbb Z^d\to\mathbb Z\) fixed integral affine-linear forms with nonzero, pairwise nonproportional linear parts. For a fixed convex body \(K\subset[-1,1]^d\) with \(\psi_i(XK)\subset[1,O(X)]\) for large \(X\),
\[
 \sum_{a\in XK\cap\mathbb Z^d}\prod_i r_i(\psi_i(a))
 =X^d\operatorname{vol}(K)\prod_i\frac{2\pi}{\sqrt{-D_i}}\prod_p\beta_p+o(X^d),
\]
\[
 \beta_p=\lim_{b\to\infty}\mathbb E_{a\bmod p^b}
 \prod_i p^{-b}\#\{(v,w)\bmod p^b:f_i(v,w)\equiv\psi_i(a)\pmod {p^b}\}.
\]

[PROVED] \((S3,S5)\).
The linear parts in \((z,h)\) of \(s-z,s+z,s-z-h,s+z+h\) are
\[
 (-1,0),(1,0),(-1,-1),(1,1).
\]
The first two and the last two have determinant zero. For fixed \(h\) all four linear parts in \(z\) are proportional. With \(X=N^{1/2}\), \(X^d/\log(2X)=o(X^d)\) and \(X^d/\log(2X)\gg_\eta X^{d-\eta}\).

[CONDITIONAL: Deshouillers–Iwaniec, Kloosterman sums and Fourier coefficients of cusp forms, Theorem 12] \((S1,S3,S5,S7)\).
For fixed \(g\in C_c^\infty((1,2)^2)\),
\[
 \sum_{(c,d)=1}g(c/X,d/X)e(\bar d/c)\ll_{g,\eta}X^{3/2+\eta},
 \qquad d\bar d\equiv1\pmod c .
\]
Take \(r=s=n=1,\ C=D=X\).

[CONDITIONAL: Deligne, Applications de la formule des traces aux sommes trigonométriques, Théorème 7.8] \((S3,S5,S7)\).
For a prime ideal \(\mathfrak c\) of \(R\), \(Q=|R/\mathfrak c|\), a nontrivial additive character \(\psi\) of \(R/\mathfrak c\), and \(ab\ne0\bmod\mathfrak c\),
\[
 K(a,b)=\sum_{x\in(R/\mathfrak c)^\times}\psi(ax+bx^{-1}),\qquad |K(a,b)|\le 2Q^{1/2}.
\]

[PROVED] \((S3,S5,S7)\).
For \(a\ne0\), character orthogonality and \(K(a,0)=-1\) give
\[
 \sum_b|K(a,b)|^2=Q(Q-1),\qquad
 \max_b|K(a,b)|\le 2\sqrt Q\ \Longrightarrow \frac{Q-1}{2\sqrt Q}\le Q^{-1}\sum_b |K(a,b)|\le\sqrt{Q-1}.
\]
For coprime \((c),(d)\) of norms \(\asymp N^{1/2}\), the modulus of the difference of the two primitive inverse phases is their product, of norm \(L\asymp N\), by the Chinese remainder theorem. The shift window \(|h|\ll s/J,\ |h'|\ll s\) has area \(A\asymp N/J\). In the short-completion error of 25E, spectral S6,
\[
 A Q((c))Q((d))(1+A/L)^{-B}\asymp_B N^2/J\quad(J=N^{4/11}\text{ or }N^{5/13}).
\]

[PROVED] \((S1,S3,S5)\).
Let \(\Gamma=\mathrm{SL}_2(R)\), \(U=\{\pm\left(\begin{smallmatrix}1&v\\0&1\end{smallmatrix}\right):v\in R\}\), \(\mathfrak d=(2\sqrt2)\), \(m,n\in\mathfrak d^{-1}\) totally positive, and \(k\ge4\) even. Write \(r_i\) for the two real embeddings of \(r\). Put
\[
 P_m(z)=\sum_{\gamma\in U\backslash\Gamma} e(\operatorname {Tr}(m\gamma z))
                  \prod_{i=1}^2(c_i z_i+d_i)^{-k},\quad
 S(m,n;c)=\sum_{d\bmod c}^*e(\operatorname {Tr}((m\bar d+nd)/c)).
\]
The coefficient of \(e(\operatorname {Tr}(nz))\) is
\[
 [n]P_m=\sum_{u\in R^\times/\{\pm1\}}\mathbf1_{n=u^2m}
 +\frac{(2\pi)^2}{\sqrt8}\,\mathrm N(n/m)^{(k-1)/2}
 \sum_{0\ne c\in R/\{\pm1\}}\frac{S(m,n;c)}{|\mathrm Nc|}
 \prod_{i=1}^2J_{k-1}\!\left(\frac{4\pi\sqrt{m_i n_i}}{|c_i|}\right).
\]
Indeed \(c=0\) gives the unit sum. For \(c\ne0\), unfold translates of \(d\bmod c\) in the Fourier integral on \(\mathbb R^2/R\); its covolume is \(\sqrt8\). Set \(w_i=z_i+d_i/c_i\); then \((\gamma z)_i=a_i/c_i-1/(c_i^2w_i)\).
At fixed \(y_i=\operatorname {Im}z_i>0\), after summing over reduced residues and integrating the absolute values, the bound for each \(c\) is \(O_{m,y,k}(\prod_i\min(1,|c_i|^{1-k}))\), since
\[
 \int_{\mathbb R}|x+iy|^{-k}e^{-C/(v^2|x+iy|^2)}dx\ll_{y,C,k}\min(1,|v|^{k-1}).
\]
The Minkowski lattice has \(O(1)\) points per unit square, so the bounds sum. For \(c_i\ne0\), expand the inverse exponential and integrate each power of \(w_i^{-1}\) by residues. The factor at place \(i\) is
\[
 c_i^{-k}\int_{\mathbb R+iy_i}w^{-k} e(-n_iw-m_i/(c_i^2w))dw
 =2\pi(-i)^k(n_i/m_i)^{(k-1)/2}|c_i|^{-1}
    J_{k-1}(4\pi\sqrt{m_i n_i}/|c_i|).
\]
Multiplication proves the identity.

[PROVED] \((S1,S3,S5)\).
For fixed \(m,n,k\) above and \(X\ge2\), write \(\mathcal C(X)=\{c: \sqrt X\le|c_i|<2\sqrt X\ (i=1,2)\}/\{\pm1\}\), and \(J(c)=\prod_i J_{k-1}(4\pi\sqrt{m_i n_i}/|c_i|)\). Then
\[
 \sum_{c\in\mathcal C(X)}\frac{|S(m,n;c) J(c)|}{|\mathrm Nc|}\ll_{m,n,k} X^{2-k}.
\]
Indeed \(\#\mathcal C(X)\ll X,\ |S|\le|\mathrm Nc|,\ |J_{k-1}(u)|\ll_k u^{k-1}\) for bounded \(u\), by the Bessel power series. For \(m_i,n_i\asymp X\) the Bessel arguments instead have order \(X^{1/2}\).

[PROVED] \((S1,S3,S5)\).
With Petersson measure \(\prod_i y_i^k dx_i\,dy_i/y_i^2\), let \(\mathcal F_k\) be an orthonormal basis of parallel weight-\(k\) cusp forms on \(\Gamma\). For \(M\ge1,\ m_i\asymp M\),
\[
 \sum_{f\in\mathcal F_k}|[m]f|^2
 =\frac{(4\pi)^{2k-2}(\mathrm Nm)^{k-1}}{\sqrt8\,\Gamma(k-1)^2}\,[m]P_m
 \ll_k M^{2k}.
\]
Indeed the absolute-integral estimates for \(P_m\) are locally uniform in \(y\); the holomorphic mean-value inequality on polydisks gives local normal convergence. Its constant term and every coefficient with a nonpositive embedding vanish by shifting that Fourier integral upwards. For the constant term, integrate the terms \(w^{-k-j}\) directly. Since \(R\) is Euclidean, each cusp is equivalent to infinity. Thus \(P_m\) is a cusp form. Unfolding against a cusp form \(f\) gives
\[
 \langle f,P_m\rangle=\sqrt8\,[m]f\prod_{i=1}^2
 \int_0^\infty y_i^{k-2}e^{-4\pi m_i y_i}dy_i .
\]
Absolute convergence follows from boundedness of \((y_1 y_2)^{k/2}|f(z)|\) and \(k>2\). Expand \(P_m\) in \(\mathcal F_k\). In the coefficient formula, \(|S|\le |\mathrm Nc|\) and \(|J_{k-1}(u)|\ll_k\min(1,u^{k-1})\) by the integral representation and power series. The lattice sum of \(\prod_i\min(1,(M/|c_i|)^{k-1})\) is \(O_k(M^2)\), by division into unit squares.

[CONDITIONAL: Blomer–Harcos, Twisted L-functions over number fields and Hilbert’s eleventh problem, Theorem 1] \((S1,S3,S5)\).
For fixed cuspidal \(\pi\) on \(\mathrm{GL}_2(\mathbb A_F)\) with unitary central character, finite-order Hecke character \(\chi\) of conductor \(\mathfrak q\), and an admissible finite-place Ramanujan exponent \(\theta\),
\[
 L(1/2,\pi\otimes\chi)\ll_{F,\pi,\eta}
  (\mathrm N\mathfrak q)^{1/2-(1-2\theta)/8+\eta}.
\]

[PROVED] \((S1,S5)\).
At \(\theta=7/64\) the preceding exponent is \(103/256\).
For the characters \((u/|u|)^{8r}\) at one archimedean place, the functions \(e^{8ir\phi}\) satisfy \(\|\partial_\phi^a e^{8ir\phi}\|_\infty=(8r)^a\). Thus \(1\le r\le\lfloor N^{5/13}/8\rfloor\) gives unbounded first derivative norms.

[CONDITIONAL: Iwaniec–Sarnak, L∞ norms of eigenfunctions of arithmetic surfaces, Theorem 0.1] \((S2)\).
On a fixed compact arithmetic hyperbolic surface of the quaternionic type in the theorem, for an \(L^2\)-normalized simultaneous Hecke–Laplace eigenfunction \(\varphi\) of Laplace eigenvalue \(1/4+T^2\), \(T\ge1\),
\[
 \|\varphi\|_\infty\ll_\eta T^{5/12+\eta}.
\]

[PROVED] \((S2)\).
With the centered coefficient of 24B, L5–L6, \(\beta=5/2+d,\ \theta=d/4\), the difference of exponents is
\[
 (7\beta/10-2+2\theta)-(1-\beta/2)=17d/10 .
\]
For any orthonormal joint eigenbasis \((f_i)\), a polynomial \(P\), and an operator \(Af_i=\lambda_i f_i\) with real eigenvalues,
\[
 \langle u,P(A)v\rangle=\sum_iP(\lambda_i)
       \langle u,f_i\rangle\overline{\langle v,f_i\rangle}
 \quad(P\text{ real},\ \langle\ ,\ \rangle\text{ linear in its first argument}).
\]

[CONDITIONAL: Bourgain–Rudnick–Sarnak, Spatial statistics for lattice points on the sphere I: Individual results, Theorem 1.7 under the generalized Lindelöf hypothesis] \((S3,S7)\).
Let \(n\equiv3\pmod8\) be squarefree, \(\mathcal E_n=n^{-1/2}\{v\in\mathbb Z^3:|v|^2=n\}\), \(B\subset S^2\) a cap with probability area \(a=n^{-1/4}\), and \(dg\) Haar probability on \(\mathrm{SO}(3)\). Then
\[
 \int\left|\#(\mathcal E_n\cap gB)-a|\mathcal E_n|\right|^2dg
 \ll_\eta n^\eta a|\mathcal E_n| .
\]

[CONDITIONAL: Bourgain–Rudnick, Restriction of toral eigenfunctions to hypersurfaces and nodal sets, Lemmas 2.1 and 2.2] \((S4,S7)\).
For \(R_0\ge2,\ 1\le\lambda\le R_0\), a chord cap of radius \(\lambda\) on \(R_0 S^2\subset\mathbb R^3\) satisfies
\[
 \#(\mathbb Z^3\cap B)\ll_\eta R_0^\eta
       \min\{1+\lambda^2/R_0^{1/2},1+\lambda\}.
\]

[PROVED] \((S3,S4,S7)\).
At \(\lambda=R_0^{3/5}\), \(\min(2\cdot3/5-1/2,3/5)=3/5\).
For \(M_r(x)=\#(D\cap B(x,r))\) on the unit sphere and \(0<r<1/8\), \(M_{2r}(y)\ge M_r(x)\) for \(d(x,y)\le r\). Hence a bound \(\int(M_{2r}-|D|\sigma(B_{2r}))^2d\sigma\le V\) gives
\[
 \sup_x M_r(x)\le |D|\sigma(B_{2r})+O(r^{-1}\sqrt V),
 \qquad V=|D|r^2\ \Longrightarrow\ r^{-1}\sqrt V=\sqrt{|D|}.
\]

[CONDITIONAL: Bombieri–Pila, The number of integral points on arcs and ovals, Theorem 5] \((S4,S7)\).
For an irreducible degree-\(d\) plane algebraic curve over \(\mathbb R\), \(d\ge2\), the number of integral points in a square of side \(B\ge2\) is \(\ll_{d,\eta} B^{1/d+\eta}\).

[PROVED] \((S4,S7;\ \text{Heath-Brown's local determinant})\).
Let \(p\) be prime, \(G,f_1,\ldots,f_D\in\mathbb Z[X,Y]\), and \((x_i,y_i)_{i=1}^D\) integral zeros of \(G\) in one residue class modulo \(p\), with \(G_Y(x_1,y_1)\in\mathbb Z_p^\times\). Then
\[
 p^{D(D-1)/2}\mid \det(f_j(x_i,y_i))_{i,j},\qquad
 |\det(f_j(x_i,y_i))|<p^{D(D-1)/2}\ \Longrightarrow\ \det(f_j(x_i,y_i))=0 .
\]
Indeed recursively solve \(G(x_1+T,y_1+g(T))=0\), \(g(0)=0\) in \(\mathbb Z_p[[T]]\): the new coefficient is multiplied by the unit \(G_Y(x_1,y_1)\). At \(T_i=x_i-x_1\in p\mathbb Z_p\), \(y_1+g(T_i)=y_i\) by uniqueness of the root in \(y_1+p\mathbb Z_p\) (the divided difference is a unit there). Expand the determinant in powers of \(T_i\). Equal exponents give repeated columns; every distinct nonnegative exponent tuple has sum at least \(0+1+\cdots+(D-1)\).

[CONDITIONAL: Walsh, Bounded rational points on curves, Theorem 1.1] \((S4,S7)\).
For an absolutely irreducible projective plane curve \(C/\mathbb Q\) of degree \(d\ge2\),
\[
 \#\{P\in C(\mathbb Q): H_{\mathrm{naive}}(P)\le B\}\ll_d B^{2/d}.
\]

[PROVED] \((S4)\).
A point in each of \(\lfloor e^{-1}\rfloor\) disjoint cells gives a total of \(\lfloor e^{-1}\rfloor\) points and at most one in each cell, for every \(e\in(0,1)\).
At \(e=N^{-2/5}\) this is \(N^{2/5+o(1)}\); the exponent required of the critical cap by 25D D0.4 is \(39/100=2/5-1/100\).

[CONDITIONAL: Milićević, Sub-Weyl subconvexity for Dirichlet L-functions to prime power moduli, Theorem 1] \((S6)\).
Fix a prime \(p\). Uniformly in primitive Dirichlet characters \(\chi\) of conductor \(q=p^a\),
\[
 |L(1/2,\chi)|\ll_{p,\eta} q^{33/200+\eta},\qquad
 \frac16-\frac{33}{200}=\frac1{600}.
\]

[PROVED] \((S6)\).
If \(a_h(n)=\sum_{p\in A_j:\,sp_3\equiv n\, (\sqrt2)^g} e^{8ih\phi_p}\) and \(r_n=a_0(n)\), then \(a_0(n)=0\) on every empty fibre and \(a_0(n)=r_n\) on each occupied fibre. The two-difference absolute-value majorant \(Y\) of 25F, Lemma 1, obeys on some band at \(J=N^{5/13}\)
\[
 \sum_{h\ne0} w_h\inf_{U_1,U_2}Y_{j,h}\ge(N/J)^{3/2}N^{-o(1)}
  =N^{12/13-o(1)},\qquad 12/13-10/13=2/13 .
\]

[CONDITIONAL: Heath-Brown, The density of rational points on curves and surfaces, Theorem 3] \((S4,S7)\).
For an absolutely irreducible homogeneous ternary form \(G\in\mathbb Z[X_0,X_1,X_2]\) of degree \(d\ge2\),
\[
 \#\{x\in\mathbb Z_{\rm prim}^{3}:G(x)=0,\ \|x\|_\infty\le B\}
 \ll_{d,\eta} B^{2/d+\eta}.
\]

[PROVED] \((S1,S5,S6)\).
For \(E=F(i),\ O=\mathbb Z[e^{i\pi/4}]\), let
\[
 A_{8h}(\mathfrak b)=
 \sum_{\mathrm N_{E/F}\mathfrak B=\mathfrak b}
      (\alpha_{\mathfrak B}/|\alpha_{\mathfrak B}|)^{8h},
 \qquad (\alpha_{\mathfrak B})=\mathfrak B.
\]
By the exact fibre identity (24A F2), at \(t\ge2\), for the mesh of M1,
\[
 \sum_{p\in A_j}e^{8ih\phi_p}=
 \sum_{\substack{z\in R:\ z/s\in I_j,\ |z'|<s}}
 4(1+\mathbf1_{\sqrt2\mid z})\,
 A_{8h}((s-z))A_{8h}((s+z)).
\]
Here \((s-z)+(s+z)\) as an ideal sum is supported over 2, and the ramified coefficient is completely multiplicative. The arguments as elements sum to \(2s\), their first-coordinate window has length \(s/\lfloor J\rfloor\), and the second-coordinate window has length \(2s\). Thus the lattice area is \(2N/\lfloor J\rfloor\) and \(|\mathrm N(2s)|=4N\). In particular the fixed-shift, fixed-form rational estimates have different shift, weight, lattice and test-function parameters.
