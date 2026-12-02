[PROVED] Let \(F=\mathbb Q(\sqrt2)\), \(R=\mathbb Z[\sqrt2]\), \(z=k\), \(V_j=\mathcal H_j(S^2)^C\), \(d_j=2j+1\), with probability area on \(S^2\). Let \(\mathcal F_j\) be any orthonormal simultaneous eigenbasis of the odd prime Hecke operators in \(V_j\). For \(P\to\infty\) put
\[
 \mathcal P(P)=\{\mathfrak l\nmid2:P e^{-\sqrt{\log P}}<q_{\mathfrak l}=|R/\mathfrak l|\le P\},
 \qquad p=\#\mathcal P(P).
\]
Then \(p=P^{1+o(1)}\).

*Proof.* Rounding the two coordinates of \(x+y\sqrt2\) modulo \(R\) gives \(|x^2-2y^2|\le1/2\) for the remainder, so \(R\) is norm-Euclidean. At an odd rational prime \(l\), the polynomial \(X^2-2\) has two roots or none according as \(\chi_8(l)=1\) or \(-1\), where \(\chi_8(1,3,5,7)=(1,-1,-1,1)\) on residues modulo eight. Indeed folding \(2b\), \(1\le b\le(l-1)/2\), into \([1,(l-1)/2]\) by signs gives a permutation with \((l-1)/2-\lfloor l/4\rfloor\) minus signs. Taking products gives the quadratic character of two. The ramified prime is \((\sqrt2)\). Thus the ideal counting coefficients equal \(a(n)=(1*\chi_8)(n)\). Bounded partial sums of \(\chi_8\) give
\[
 A(X)=\sum_{n\le X}a(n)=cX+O(\sqrt X),\qquad c=\sum_{n\ge1}\frac{\chi_8(n)}n>0.
\]
Indeed in \(\sum_{uv\le X}\chi_8(v)\), use \(\lfloor X/v\rfloor=X/v+O(1)\) through \(v\le\sqrt X\), then bounded partial sums for each \(u\le\sqrt X\) in the rest. Each block \(1/(8n+1)-1/(8n+3)-1/(8n+5)+1/(8n+7)\) is positive.

Write \(\Lambda_F(k)=\sum_{q_{\mathfrak l}^e=k,\ e\ge1}\log q_{\mathfrak l}\). Then \(0\le\Lambda_F(k)\le2\Lambda(k)\). For rational primes \(\sum_{b<l\le2b}\log l\le\log\binom{2b}{b}\le2b\log2\) for integral \(b\). Dyadic summation and summation over prime powers give \(\sum_{k\le X}\Lambda(k)\ll X\). By partial summation and ideal factorization,
\[
 cX\log X+O(X)=\sum_{n\le X}a(n)\log n
 =\sum_{k\le X}\Lambda_F(k)A(X/k)
 =cX\sum_{k\le X}\frac{\Lambda_F(k)}k+O(X).
\]
The last error is \(O(\sqrt X\sum_{k\le X}\Lambda(k)/\sqrt k)=O(X)\).
Since \(\sum_{\mathfrak l,e\ge2}(\log q_{\mathfrak l})q_{\mathfrak l}^{-e}<\infty\), subtraction at the two endpoints gives \(\sum_{\mathfrak l\in\mathcal P(P)}(\log q_{\mathfrak l})/q_{\mathfrak l}=\sqrt{\log P}+O(1)\). Hence \(P^{1-o(1)}\le p\le A(P)\ll P\). \(\square\)

[PROVED] Use the S2 primitive sphere operators \(H_{\mathfrak a}=48^{-1}\sum_{w}\pi(R_w)\) for odd \(\mathfrak a=(m)\), with \(m\) totally positive, \(w\) primitive of reduced norm \(m\) in the S2 order. For \(\mathfrak a=(1)\) use the Clifford average. Put \(M=|N_{F/\mathbb Q}m|\), \(u=z\cdot R_w z=\cos\theta\), and \(\nu_{\mathfrak a}=48^{-1}\sum_w\delta_\theta\). Then
\[
 \sup_{\theta}\nu_{\mathfrak a}(\{\theta\})\ll_\epsilon (2M)^\epsilon,\qquad
 \min_{u\ne v}|u-v|\ge (32M)^{-1},
 \quad u,v\in\cos(\operatorname{supp}\nu_{\mathfrak a})\cup\{-1,1\},
 \qquad
 \int_{0<\theta<\pi}\frac{d\nu_{\mathfrak a}(\theta)}{\sin\theta}\ll_\epsilon (2M)^{1+\epsilon}.
 \tag{1}
\]

*Proof.* Write \(w=a+bi+cj+ek\). The order basis \(1,(1+i)/\sqrt2,(1+j)/\sqrt2,(1+i+j+k)/2\) gives \(2a,2b,2c,2e\in R\). Write \(s=4(a^2+e^2)\), \(v=4(b^2+c^2)=4m-s\), so \(u=(s-v)/(4m)\), \(s,v\ge0\) at both embeddings. The numerators \(4mu\in R\), including those at \(u=\pm1\), have conjugate absolute values \(\le4m'\). The nonzero integral norm of their differences gives the spacing.

For \(s\ne0\), the elements \(2a+2e i\) have relative norm \(s\) in \(E=F(i)\), and \(0<N_{F/\mathbb Q}s\le16M\). The same applies to \(2b+2ci\) and \(v\). Each norm has \(O_\epsilon((2M)^\epsilon)\) representations. Indeed \(T=\mathbb Z[\zeta]\), \(\zeta=e^{\pi i/4}\), contains \(R[i]\) and is Euclidean for \(|N_{E/\mathbb Q}|\). For \(h=\sum_{a=0}^3 x_a\zeta^a\in E\), round each \(x_a\) to the nearest integer, with residual coefficients \(y_a\) and residual element \(g\). For the two embeddings \(\zeta\mapsto\zeta,-\zeta\),
\[
 (|g_1|^2+|g_2|^2)/2=\sum_a y_a^2\le1,\qquad
 |N_{E/\mathbb Q}g|=|g_1 g_2|^2\le(\sum_a y_a^2)^2.
\]
In the equality case of the first inequality choose all ties \(y_a=1/2\), giving \(|g_1|\ne|g_2|\). Thus the residual norm is \(<1\). A solution \(\alpha\bar\alpha=s\) divides the rational integer \(N_{F/\mathbb Q}s\) in \(T\). For a rational prime \(l\) the factorization of \(l\) in \(T\) has at most four irreducibles counted with multiplicity, by \(N_{E/\mathbb Q}l=l^4\) and multiplicativity of integral norms. Consequently the number of divisor classes modulo units for an integer \(n\le16M\) is \(\le\prod_{l^h\parallel n}(4h+1)^4\ll_\epsilon(2M)^\epsilon\). For the last bound use \((4h+1)^4\le l^{\epsilon h}\) at all sufficiently large primes and absorb the finitely many smaller primes by reducing \(\epsilon\) first. Associates of the same relative norm differ by units of modulus one at both embeddings. There are boundedly many since \(T\) embeds as a lattice in \(\mathbb C^2\). Relative norm zero gives only zero. Multiplying the two bounds proves the atom estimate. The spacing gives \(\sin\theta\gg M^{-1/2}\) in the interior, and \(O(1+Mh^2)\) possible cosines with \(\sin\theta\le h\), \(0<h\le1\). Summing over dyadic \(h\) proves (1). \(\square\)

[PROVED] Put \(k_j^\circ(\mathfrak a)=\int_{(0,\pi)}P_j(\cos\theta)\,d\nu_{\mathfrak a}(\theta)\), \(P_j(1)=1\). For \(j\ge1\), and for \(H\ge2,\ M\le H^{4/3}\), respectively,
\[
 |k_j^\circ(\mathfrak a)|\ll_\epsilon j^{-1/2}(2M)^{1+\epsilon},\qquad
 \frac1H\sum_{H\le j\le2H}|k_j^\circ(\mathfrak a)|
 \ll_\epsilon (2M)^\epsilon\big(\sqrt{M/H}+M/H\big).
 \tag{2}
\]

*Proof.* The generating function \((1-2ut+t^2)^{-1/2}\) gives
\[
 P_j(\cos\theta)=\pi^{-1}\int_0^\pi(\cos\theta+i\sin\theta\cos\phi)^j\,d\phi
\]
by summing the geometric series under the integral and integrating by \(\tan(\phi/2)\). Its absolute value is \(\ll (\sqrt j\sin\theta)^{-1}\) by \((1-\sin^2\theta\sin^2\phi)^{j/2}\le e^{-j\sin^2\theta\sin^2\phi/2}\). Now apply (1).

For \(G(\theta)=\sum_{H\le j\le2H}a_j\sqrt{d_j}P_j(\cos\theta)\),
\[
 \int_0^\pi|G|^2\sin\theta\,d\theta=2\sum_j|a_j|^2,\qquad
 \int_0^\pi|G'|^2\sin\theta\,d\theta=2\sum_j j(j+1)|a_j|^2.
\]
These follow from Legendre orthogonality and integration by parts in the Legendre equation. Around every distinct interior \(\theta_i\) take an interval \(I_i\) of radius \(1/(100H)\). By (1) these lie in \((0,\pi)\) with \(\sin\theta\asymp\sin\theta_i\) there. They overlap at most \(O(1+M/H)\) times by cosine spacing and the Lipschitz bound for cosine. The fundamental theorem of calculus and Cauchy–Schwarz give
\[
 |G(\theta_i)|^2\ll H\int_{I_i}|G|^2+H^{-1}\int_{I_i}|G'|^2,\qquad
 \sum_i\sin\theta_i|G(\theta_i)|^2\ll(H+M)\sum_j|a_j|^2.
\]
Writing \(b_i=\nu_{\mathfrak a}(\{\theta_i\})\), (1) yields \(\sum_i b_i^2/\sin\theta_i\ll_\epsilon (2M)^{1+\epsilon}\). Cauchy–Schwarz on \(\sum_i b_i G(\theta_i)\) and duality show
\[
 \sum_{H\le j\le2H}d_j|k_j^\circ(\mathfrak a)|^2\ll_\epsilon (2M)^{1+\epsilon}(H+M).
\]
A further Cauchy–Schwarz gives (2). \(\square\)

[PROVED] For \(j,H\to\infty\),
\[
 \max_{f\in\mathcal F_j}|f(z)|^2\ll j^{5/6+o(1)},\qquad
 \sum_{f\in\mathcal F_j}|f(z)|^4\ll j^{11/6+o(1)},\qquad
 \sum_{H\le j\le2H}\sum_{f\in\mathcal F_j}|f(z)|^4\ll H^{8/3+o(1)}
 \tag{3}
\]
with \(\max\varnothing=0\).

*Proof.* For \(\mathfrak l\in\mathcal P(P)\) put \(q=q_{\mathfrak l}\), \(X_{\mathfrak l}=q^{-1/2}H_{\mathfrak l}\), \(Y_{\mathfrak l}=q^{-1}H_{\mathfrak l^2}=X_{\mathfrak l}^2-(1+q^{-1})I\). Fix \(f\in\mathcal F_j\). Choose signs in \(B_f=\sum_{\mathfrak l}(\pm X_{\mathfrak l}\pm Y_{\mathfrak l})\) to make each eigenvalue on \(f\) nonnegative. The eigenvalue of \(B_f\) on \(f\) is \(\ge p/2\), since \(|x|+|x^2-1-q^{-1}|\ge1/2\) on \(\mathbb R\). Write \(\alpha_{\mathfrak a}\) for the nonnegative coefficients of \(H_{\mathfrak a}\) in the all-plus square \((\sum_{\mathfrak l}(X_{\mathfrak l}+Y_{\mathfrak l}))^2\). They dominate the absolute coefficients of every \(B_f^2\), and
\[
 M\le P^4,\quad
 \sum\alpha_{\mathfrak a}\ll p+p^2 P^{-1+o(1)},\quad
 \sum\alpha_{\mathfrak a}\sqrt M\ll p^2,\quad
 \sum\alpha_{\mathfrak a}M\ll p^2P^2.
 \tag{4}
\]
Indeed distinct-prime products of spheres give the single product-ideal sphere. Their normalized coefficients are \(1/\sqrt M\), with \(P^{2-o(1)}\le M\le P^4\). At one prime write \(H_e=H_{\mathfrak l^e}\), \(H_0=I\). A neighbor of a vertex at distance \(e\ge1\) has one inward and \(q\) outward choices, giving \(H_1^2=H_2+(q+1)I\) and \(H_1 H_e=H_{e+1}+qH_{e-1}\) for \(e\ge2\). Hence
\[
 H_2^2=H_4+(q-1)H_2+q(q+1)I.
\]
After normalization the coefficients of same-prime terms sum to \(O(1)\) per prime even when weighted by \(\sqrt M\), proving (4).

Let \(e_{j,z}\) be the evaluation vector in \(V_j\). Positivity of the squared operator on the spectral side gives
\[
 \frac{p^2}{4d_j}|f(z)|^2
 \le d_j^{-1}\langle e_{j,z},B_f^2 e_{j,z}\rangle
 \le\sum_{\mathfrak a}\alpha_{\mathfrak a}\left(\nu_{\mathfrak a}(\{0,\pi\})+|k_j^\circ(\mathfrak a)|\right).
 \tag{5}
\]
Indeed the full spherical reproducing kernel is \(d_jP_j(x\cdot y)\) by rotation invariance, the zonal Legendre equation and its trace \(d_j\). Each primitive sphere absorbs Clifford averaging on either side, so its evaluation matrix coefficient divided by \(d_j\) is \(\int P_j(\cos\theta)\,d\nu_{\mathfrak a}\). Equations (1), (2), (4), (5) imply
\[
 d_j^{-1}\max_f|f(z)|^2
 \ll j^{o(1)}(P^{-1}+j^{-1/2}P^2)\quad(P=j^{1/6}),
\]
\[
 H^{-1}\sum_{H\le j\le2H}d_j^{-1}\max_f|f(z)|^2
 \ll H^{o(1)}(P^{-1}+H^{-1/2}+P^2/H)\quad(P=H^{1/3}).
\]
In the second bound the majorant in (5) has coefficients independent of \(j,f\). Finally \(\sum_{f\in\mathcal F_j}|f(z)|^2=\|e_{j,z}\|^2\le d_j\). Thus \(\sum_f|f(z)|^4\le d_j\max_f|f(z)|^2\), giving (3). \(\square\)
