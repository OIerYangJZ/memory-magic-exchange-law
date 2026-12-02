[PROVED] Let \(K=\mathbb Q(\sqrt2)\), \(\mathfrak o=\mathbb Z[\sqrt2]\), \(n=n_tm\gg0\) at both embeddings, \(P=|\mathrm N_{K/\mathbb Q}n|\le4J^{5/2+\rho}\), \(\rho=3d/2\), \(R_i=2\sqrt{\sigma_i(n)}\), \(r=J^{-1}\). Write \(u=2w\in\mathfrak o^4\), \(Q(u)=u\cdot u-4n\), \(q=\sigma_1(u)/R_1\), \(x=g\mathbf k\bar g\) with \(|g|=1\), \(\Pi=g\operatorname{span}_{\mathbb R}(1,\mathbf k)\). Let \(k\ge2\) be an integer, \(0<\lambda<1/2\), and
\[
 (k+2)\lambda+\frac{3k+5}{4}\rho\le\frac{k-1}{8}.
 \tag{1}
\]
Partition the phase circle into equal intervals of lengths \(\asymp B\), at most \(B=c_kJ^{-1+\lambda}\). For a packet \(S\) of distinct \(u\)'s with \(Q(u)=0\), \(|q\mathbf k\bar q-x|\le 3r\), and \(\arg(g^{-1}P_\Pi q)\) in one interval,
\[
 \exists G\in K[u_1,u_2,u_3,u_4]_{\le k}\setminus(Q),
 \qquad G|_S=0.
 \tag{2}
\]
For \(k=2\), (1) is \(16\lambda+11\rho\le1/2\), and \(G\) has degree at most two.

*Proof.* In the orthonormal first-place frame of the core radius and tangent at the interval midpoint and two transverse directions, write \(q=(1-U,X,Y,Z)\). Since \(|P_{\Pi^\perp}q|=|q\mathbf k\bar q-x|/2\),
\[
 |X|\ll B,\qquad |Y|+|Z|\ll r,\qquad |U|\ll B^2+r^2\ll B^2,
 \qquad X^2=2U-U^2-Y^2-Z^2 .
\]
In the integral coordinates use the monomials of total degree \(\le k\) with exponent of \(u_1\) at most one. By monic division these are a basis modulo \((Q)\) through degree \(k\). In unit-sphere coordinates the columns
\[
 X^iY^jZ^pU^l,\qquad i\le1,\qquad i+j+p+l\le k
\]
are another such basis. The change of basis on the unit sphere and its inverse have entries \(O_k(1)\) by orthogonal substitutions, translations of length one and monic reduction. Put \(I=\sum i=\binom{k+2}{3}\). Stars and bars gives
\[
 \sum j=\sum p=\sum l=\binom{k+3}{4}+\binom{k+2}{4}
 =\frac{k+1}{2}I,\qquad
 D=\sum(i+j+p+l)=\frac{3k+5}{2}I,
\]
\[
 T=\sum(i+2l)=(k+2)I,\qquad E=\sum(j+p)=(k+1)I .
\]
For every square full-column minor \(\Delta\in\mathfrak o\) on rows of \(S\), scaling the original columns costs \(R_i^D\) at place \(i\). Expansion in the adapted columns at place one and the bounded unit coordinates at place two gives
\[
 |\mathrm N\Delta|\ll_k (R_1R_2)^D B^T r^E
 \ll_k c_k^T J^{I((k+2)\lambda+(3k+5)\rho/4-(k-1)/8)} .
\]
Choose \(c_k>0\) sufficiently small. By (1) the integer norm has absolute value less than one. All these minors vanish, also giving the rank deficiency when there are fewer rows than columns. The kernel over \(K\) gives (2). \(\square\)

[PROVED] For a packet \(S\) in (2) of affine \(K\)-rank four there are independent forms \(v_j\in\mathfrak o^4\), \(1\le j\le4\), numbers \(1\le h_1\le h_2\le h_3\le h_4\), and \(u_0\in S\) such that
\[
 z_j=v_j\cdot(u-u_0)\in\mathfrak o,\qquad
 \max_{a=1,2}|\sigma_a(z_j)|\ll \sqrt{h_j},\qquad
 \prod_{j=1}^4 h_j\ll_k J^{2\rho+3\lambda}.
 \tag{3}
\]

*Proof.* In the first orthonormal frame above, scale the coordinates of a form by
\((R_1B^2,R_1B,R_1r,R_1r)\), and scale its second-place coordinates by \(R_2\). Let \(T_0\) denote this real linear map and \(\Lambda=T_0\sigma(\mathfrak o^4)\) the image of the two-place embedding lattice. Then
\[
 \det\Lambda=(\sqrt8)^4(R_1R_2)^4 B^3r^2\ll_k J^{2\rho+3\lambda}.
\]
Take successively shortest independent real lattice vectors of lengths \(\mu_1\le\cdots\le\mu_8\). In an orthonormal frame adapted to their successive spans divide coordinate \(i\) by \(\mu_i\). A lattice vector with last nonzero coordinate \(i\) has original length at least \(\mu_i\), hence new length at least one. The open ball of radius \(1/2\) injects into the new quotient torus, whence \(\prod_i\mu_i\ll\det\Lambda\). Take successively shortest \(K\)-independent forms in this norm with transformed lengths \(s_j\). The images of a \(K\)-space of dimension \(j-1\) span a real space of dimension at most \(2j-2\). Thus \(s_j\le\mu_{2j-1}\) and \(\prod_j s_j^2\ll\det\Lambda\). The side lengths of the packet differences give \(|\sigma_a(z_j)|\ll s_j\). Full affine rank supplies a difference with \(z_1\ne0\), so \(1\le|\mathrm N z_1|\ll s_1^2\). Taking \(h_j=\max(1,s_j)^2\) proves (3). \(\square\)

[PROVED] For each packet \(S\) of (2) there is a family \(\mathcal H_S\) of at most \(k\) affine \(K\)-hyperplanes such that, over the phase partition for each fixed norm and cap,
\[
 \sum_S \#\left(S\setminus\bigcup_{H\in\mathcal H_S}H\right)
 \le J^{1+(10\rho-\lambda)/16+o(1)} .
 \tag{4}
\]

*Proof.* A nonempty packet of affine rank at most three lies in one affine \(K\)-hyperplane. Otherwise use (3) and change affinely to \((z_1,z_2,z_3,z_4)\). Write \(F,G_0\) for \(Q,G\) in these coordinates. The quadratic part of \(F\) is positive definite at both places. Normalize its constant leading coefficient in \(z_4^2\) to one and reduce \(G_0\) modulo \(F\) in \(z_4\). The remainder \(D_0\ne0\) has total degree \(\le k\) and degree at most one in \(z_4\). A nonzero coefficient in its expansion in \(z_2,z_3,z_4\) is a polynomial of degree at most \(k\) in \(z_1\). Thus at most \(k\) slices \(z_1=b\) have \(D_0(b,\cdot)\equiv0\). Take these hyperplanes with \(b\in\mathfrak o\) for \(\mathcal H_S\).

In any other slice the real quadric \(F(b,\cdot)=0\) is empty, a point, or a nonsingular ellipsoid. In the last case \(D_0(b,\cdot)\) cannot vanish identically on it. Indeed over an open subset of the \((z_2,z_3)\)-projection there are two distinct real roots in \(z_4\). Vanishing on both would force both coefficients in \(z_4\) to vanish on this open set. Apply the ellipsoid curve bound of \(\texttt{02-curves.md}\) at \(H\asymp\max(2,\sqrt{h_4})\). Outside \(O_k(1)\) real affine planes the count is \(\ll_{k,\eta}H^{1/2+\eta}\) for every \(\eta>0\). Each plane pulls back to an affine plane on the fixed mixed-norm shell, with at most \(J^{o(1)}\) points by the fixed-norm circle bound. The number of slice values is \(O(h_1)\) by (3) and lattice counting in \(\sigma(\mathfrak o)\). Thus for \(v=1/4+\eta/2\le1/3\) the count outside \(\mathcal H_S\) is at most \(J^{o(1)}O_{k,\eta}(h_1h_4^v)\). Since \(h_1^3h_4\le\prod_j h_j\) and \(h_1\le h_4\),
\[
 h_1 h_4^v\le(\textstyle\prod_j h_j)^{(1+v)/4}.
\]
There are \(O_k(J^{1-\lambda})\) packets. Their exterior count has upper exponent at most
\[
 1-\lambda+\left(\frac5{16}+\frac\eta8\right)(2\rho+3\lambda)
 =1+\frac{10\rho-\lambda}{16}+\frac\eta8(2\rho+3\lambda).
\]
Let \(\eta\downarrow0\). \(\square\)
