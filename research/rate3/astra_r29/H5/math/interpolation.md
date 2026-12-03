[PROVED] Let \(K=\mathbb Q(\sqrt2)\), \(O=\mathbb Z[\sqrt2]\), \(Q=\sum_{i=1}^{4}X_i^2-s\), \(s\in O\) totally positive, \(V=K[X_1,\ldots,X_4]/(Q)\), \(V_d=\operatorname{im} K[X]_{\le d}\). For a nonempty finite \(Z\subset V(Q)(O)\), put
\[
 \alpha_m=\min\{d:0\ne F\in V_d,\ F\in\mathfrak m_z^m\ (z\in Z)\},
 \qquad \delta=\alpha_1,\qquad \mathfrak m_z=(X_i-z_i)_{i=1}^4\subset V.
\]
For every \(m\ge1\),
\[
 \delta\le \left\lfloor 2+\frac{3\alpha_m}{m}\right\rfloor,\qquad
 \frac{(\delta-2)_+}{3}\le\inf_{m\ge1}\frac{\alpha_m}{m}\le\delta .
 \tag{1}
\]
For any family of such shells and sets,
\[
 \sup_Z\inf_{m\ge1}\alpha_m(Z)/m<\infty
 \quad\Longleftrightarrow\quad \sup_Z\alpha_1(Z)<\infty .
\]

*Proof.* Put \(d=\alpha_m\), \(L=\lfloor 2+3d/m\rfloor\). Suppose \(\delta>L\). In degree \(L\) the monomials with \(X_4\)-exponent at most one have a nonzero full evaluation minor on \(Z\), by monic division. Take \(F\) in the same normal form in degree \(d\), clearing denominators. For all but finitely many rational primes \(p\), reduce at any prime above \(p\), with residue field \(k\). The minor and one nonzero coefficient of \(F\) survive, \(p\nmid 2N_{K/\mathbb Q}(s)\), and all identities \(F\in (Q)+(X-z)^m\) survive by clearing finitely many denominators. Write bars for reductions. The quadric over \(k\) is smooth and geometrically integral (its homogenization has rank five).

At \(\bar z\), some \(\bar z_i\ne0\). In the local ring on the quadric,
\[
 (X_i-\bar z_i)(X_i+\bar z_i)
   =-\sum_{j\ne i}(X_j-\bar z_j)(X_j+\bar z_j).
\]
Thus three differences generate the maximal ideal \(\mathfrak n\), and
\(\mathfrak n^{3p-2}\subset\mathfrak n^{[p]}\), where \([p]\) denotes the ideal of \(p\)-th powers of elements of the ideal. The quotient by \(\mathfrak m_{\bar z}^{[p]}\) is local Artinian since all four coordinate differences are nilpotent. Hence for \(l=\lceil(3p-2)/m\rceil\), in the ambient polynomial ring,
\[
 \bar F^{\,l}\in(\bar Q)+((X_i-\bar z_i)^p)_i,\qquad
 \bar Q^{\,p-1}\bar F^{\,l}\in ((X_i-\bar z_i)^p)_i .
\]
The second inclusion uses \(\bar Q^p\in((X_i-\bar z_i)^p)_i\). Over the perfect field \(k\) write uniquely
\[
 \bar Q^{\,p-1}\bar F^{\,l}
   =\sum_{\beta\in\{0,\ldots,p-1\}^4}X^\beta G_\beta(X)^p .
\]
The \(X^\beta\) are a free basis over \(k[X_1^p,\ldots,X_4^p]\). Modulo \(X_i^p-\bar z_i^p\) this gives \(G_\beta(\bar z)=0\) for every \(\beta,\bar z\). Some \(G_\beta\notin(\bar Q)\), since otherwise \(\bar Q^p\mid \bar Q^{p-1}\bar F^{\,l}\), contrary to primality and the nonzero normal form. For \(p\) sufficiently large,
\[
 \deg G_\beta\le \left\lfloor\frac{2(p-1)+ld}{p}\right\rfloor\le L .
\]
Monic division contradicts the surviving minor. This proves the first bound. Powers of a degree-\(\delta\) section give \(\alpha_m\le m\delta\), proving the other assertions. \(\square\)

[PROVED] Suppose \(s\) is totally positive, \(d,m\ge1\), \(F\in V_d\setminus\{0\}\), and \(\operatorname{ord}_z F\ge m\) for all \(z\in Z\). There are a section \(P\ne0\) of degree at most \(\lfloor d/m\rfloor\) on the projective shell and a union \(\Gamma\) of curves of total degree \(O(d^2)\) such that
\[
 Z\subset V(P)\cup\Gamma . \tag{2}
\]
Here \(P\) can be taken over \(K\), including \(P=1\). In particular, when \(m>d/2\), at most one affine hyperplane is needed in (2).

*Proof.* Homogenize \(F\) and factor its restriction as \(c\prod_i G_i^{b_i}\) in the geometric cone ring of the smooth projective quadric. By the checked S4al divisor lemma the cone ring is factorial and \(\sum_i b_i j_i\le d\), \(j_i=\deg G_i\). Normalize each generator in a fixed homogeneous monic normal basis by its first nonzero coefficient. The product \(P=\prod_{b_i\ge m} G_i\) is Galois invariant and \(\deg P\le d/m\). Take \(\Gamma\) to contain the pairwise intersections of the distinct divisors and the singular loci of the reduced divisors. A proper section bounds each intersection degree by \(2j_i j_k\). For each reduced divisor a two-by-two Jacobian minor of the shell and \(G_i\) is nonzero generically and vanishes at its singular points, since at the generic point the function field in characteristic zero has three-dimensional differentials on the cone, and the two equations generate its prime ideal in the five-variable polynomial ring. The minor has degree \(j_i\), so its proper section costs at most \(2j_i^2\). The section bounds are those of the checked S4al divisor lemma. Outside \(\Gamma\), the order at a zero on the shell equals the exponent \(b_i\) of its unique smooth divisor. This gives (2). \(\square\)

[PROVED] For doubled shell numerators \(Z\) in a phase packet of length \(O(N^{-a+\eta})\) and transverse width \(O(N^{-a})\), \(0\le\eta\le a<1/2\), put \(\sigma=2-5a+3\eta\). If \(d\) is fixed and \(Z\) admits (2) from an order \(m>d/2\) section, then for some affine hyperplane \(H\)
\[
 \#(Z\setminus H)\le N^{[\sigma]_+/8+o(1)} .                  \tag{3}
\]

*Proof.* Affine rank at most three gives \(H\) directly. Otherwise the first-place difference widths in midpoint radial, phase and normal coordinates are \(O(R\lambda^2,R\lambda,Re,Re)\), the second-place widths \(O(R)\), with \(R\asymp N^{1/4},\ e=N^{-a},\ \lambda=N^{-a+\eta}\). Scale the two-place lattice of integral linear forms by these widths. Its covolume is \(\asymp N^\sigma\). For its eight real successive minima \(\mu_1\le\cdots\le\mu_8\), \(\prod_i\mu_i\ll N^\sigma\) follows by dividing successive orthogonal flag coordinates by the corresponding minima to give minimum length at least one and then packing disjoint half-unit balls. Among the first \(2i-1\) independent vectors choose a row outside the \(K\)-span of the preceding \(i-1\) chosen rows. Each chosen row has length \(\gg1\) since some pairing with an integral difference has nonzero integral norm. In the four resulting integral affine coordinates, ordered by decreasing two-place widths \(H_i=N^{t_i/2}\ge2\),
\[
 \sum_i t_i\le \sigma+O(1/\log N),\qquad 2t_2\le\sum_i t_i ,
\]
by \(\prod_i\mu_{2i-1}^2\le\prod_j\mu_j\). The transformation and its inverse have polynomial heights by the width bounds and the nonzero integral determinant. Each plane pulls back to a plane and costs \(N^{o(1)}\) by E5. The checked S4al curve bound, algebra (A4) with \(V\not\subset\{x_0=0\}\) for affine contributions, bounds a fixed-degree union of curves in these coordinates by \(N^{t_2/4+o(1)}\). Apply (2), discarding components at infinity. \(\square\)

[PROVED] For the ambient Hasse derivatives \(\partial^{[\alpha]}F(z)=[T^\alpha]F(z+T)\), take a complete block \(|\alpha|<m_i\le m\) at each shell point \(z_i\). On \(K[X]_{\le d}/((Q^m)\cap K[X]_{\le d})\) take the monic basis truncating the phase exponent at \(2m-1\). Suppose the matrix is square. Let \(I\) be the sum of the truncated exponents, \(L\) the sum of each other column-coordinate exponent, and \(J=\sum_i\binom{m_i+3}{5}\). With \(A=4a,\ \xi=4\eta,\ R\asymp N^{1/4}\), the two-place width bound for any nonzero such determinant is
\[
 |\mathrm N\Delta|\ll_{d,m} R^{E_{\rm amb}},\qquad
 E_{\rm amb}=(2-A)(I-J)+(6-4A)(L-J)+\xi(I+2L-3J).
 \tag{4}
\]
In particular \(E_{\rm amb}\ge0\) for \(0<A\le3/2,\ 0\le\xi<A\).

*Proof.* All indicated derivatives descend through \((Q^m)\). In unrotated integral coordinates \(\Delta\in O\). Every coordinate has total row derivative order \(J\) by counting four-variable multi-indices. Scaling to the two unit spheres extracts \((R_+R_-)^{I+3L-4J}\), \(R_\pm=\sqrt{s^\pm}\asymp R\). Rotate and translate at the first place to midpoint coordinates \((v,y_1,y_2,r)\) of widths \((\lambda,e,e,\lambda^2)\). On the thickened quadric the change of monic bases and its inverse are bounded for fixed \(d,m\), by monic division by the \(m\)-th power of the translated sphere equation. Each complete order-\(k\) derivative block transforms by the symmetric power of the rotation, with determinant of modulus one. In the rotated basis \(\partial^{[\alpha]}X^\nu=\binom{\nu}{\alpha}X^{\nu-\alpha}\), zero unless \(\alpha\le\nu\). A nonzero summand in the determinant therefore requires \(I\ge J,\ L\ge J\). The first-place width factor is at most \(O_{d,m}(1)\lambda^{I-J+2(L-J)}e^{2(L-J)}\), the conjugate unit determinant is bounded, and \(\lambda=R^{-A+\xi},\ e=R^{-A}\) up to fixed factors. Substitution gives (4), in which every summand is nonnegative in the stated range. \(\square\)
