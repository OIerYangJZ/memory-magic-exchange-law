[PROVED] Let \(N=2^t,\ s=(\sqrt2)^t,\ O=\mathbb Z[\sqrt2]\), and let
\[
 D_t=s^{-1}\{(X,Y,Z)\in O^3:X^2+Y^2+Z^2=N\}.
\]
For \(E\subset D_t\) take all the original quaternion lifts of points of \(E\). Every S4al packet admits its original auxiliary polynomial and its original list of at most \(d\) hyperplanes, with at most \(N^{3\eta/4+o(1)}\) retained points off that list. All the S4al and S4be section upper bounds and fourth-moment upper bounds hold on the retained lifts. Indeed polynomial vanishing restricts to subsets. Every assigned hyperplane count, every fixed section incidence count, and every fine-cell count decreases weakly for each fixed choice of tubes, intervals and hyperplanes. The sums of their positive powers decrease weakly. A bounded positive reweighting multiplies each count or its \(k\)-th power by at most \(\max(1,\|c\|_\infty)^k\) for the corresponding power \(k\). In particular the geometric constraints hold with unit masses on every subset used below. The scalar controls at \(8\mid t\) have an equatorial fibre of mass \(\gg\sqrt N/(t+3)\), whereas the integral equation \((X+iY)(X-iY)=N-Z^2\) on a nonpolar latitude gives \(N^{o(1)}\) solutions (the norm-fibre bound of F3). Thus neither control has the integral-fibre input.

[PROVED] Fix \(5/2\le\beta\le3\), \(H\asymp N^{1/\beta},\ L=N/H\). Let \(I\) be a central band, let \(X\subset D_t\cap\{p_3\in I\}\) have \(B=|X|\), and let \(R_*\) be the maximum of 1 and its latitude multiplicities. For \(1\le h\le H\) put
\[
 f_z(h)=\sum_{p\in X:\,sp_3=z}e^{8ih\arg(p_1+ip_2)}.
\]
If \(R_*=N^{o(1)}\), there exists a union \(E\) of whole fibres of \(X\) satisfying
\[
 \left(H^{-1}\sum_{h=1}^H\left|\sum_{p\in E}e^{8ih\arg(p_1+ip_2)}\right|^2\right)^{1/2}
 \gg B/(R_*\sqrt H).
\]
Indeed the Fejér identity, its nonnegative kernel and its diagonal give
\[
 \sum_{|h|\le H}(1-|h|/(H+1))\sum_z |f_z(h)|^2\ge(H+1)B,
 \qquad \sum_z |f_z(0)|^2\le R_* B .
\]
For some positive \(h\), \(\sum_z|f_z(h)|\gg B/R_*\). One of four sectors of angle \(\pi/2\) captures at least a quarter of this absolute sum. Projection onto its bisector proves the claim. By the signed coordinate permutations and \(|D_t|=12N-6\), the region \(0\le p_3\le1/\sqrt3\) contains \(\gg N\) points. Some band in its partition into \(\asymp H\) intervals has \(\gg L\) points. After any deletion retaining \(L N^{-o(1)}\) of these points the lower exponent is
\[
 L/\sqrt H=N^{1-3/(2\beta)},\qquad
 1-3/(2\beta)\ge1/\beta\ \Longleftrightarrow\ \beta\ge5/2 .
\]
In particular at \(\beta=5/2\) the lower bound is \(L^{2/3-o(1)}\). For \(\beta>5/2\) it exceeds the coefficient-blind sufficient threshold \(N^{1/\beta+o(1)}\).

[PROVED] Let \(J=N^{5/13}\), \(H=\lfloor\lfloor J\rfloor/16\rfloor\), and use \(A_j,\mathcal R_j,K_H\) of G3–G5. There exist \(j\) and \(E\subset D_t\) obtained by deleting whole latitudes in \(A_j\), with \(B_j=|A_j|\gg N^{8/13}\), such that
\[
 |D_t\setminus E|\le 8N^{-1/52} B_j,\qquad
 \sum_{(p,q)\in\mathcal R_j\cap E^2} K_H(\phi_p-\phi_q)
       -|A_j\cap E|^2/H\ \ge N^{21/26-o(1)} .
\]
Indeed take the barrier weights \(c_z\) of G4 at \(\epsilon=N^{-1/52}\), with
\(\sum_{p\in A_j}c_{sp_3}=B_j\),
\(\|c-1\|_\infty\le\epsilon\) and weighted excess \(\ge N^{21/26-o(1)}\).
Retain each band latitude independently with probability \(c_z/(1+\epsilon)\), and retain everything outside the band. Each pair in \(\mathcal R_j\) has distinct latitudes by the condition on \(\Delta\). Thus the expected excess equals the weighted excess divided by \((1+\epsilon)^2\), minus \(H^{-1}\operatorname{Var}(|A_j\cap E|)\), where the variance is at most \(2\epsilon R_*B_j\). Put \(D=|D_t\setminus E|\). For fibre sizes \(r_z\le R_*\), \(e^{r_z/R_*}-1\le2r_z/R_*\), hence
\[
 \mathbb E e^{D/R_*}\le e^{4\epsilon B_j/R_*},\qquad
 \Pr(D>8\epsilon B_j)\le e^{-4\epsilon B_j/R_*}.
\]
The excess has absolute value \(O(B_j^2)\) since \(\|K_H\|_\infty=O(1)\). The exceptional event therefore costs \(o(1)\) in expectation. The variance correction is \(o(N^{21/26-o(1)})\) by the fibre bound and \(B_j\le N^{8/13+o(1)}\). Duplicating the same number of distinct surviving states outside the band restores the exact original total mass with multiplicities in \(\{0,1,2\}\) and the displayed band statistic unchanged. The excess threshold in G5 is \(N^{10/13+o(1)}\), with \(21/26-10/13=1/26\).

[PROVED] For \(5/13\le e\le2/5\), \(J=N^e\), \(L=N/\lfloor J\rfloor\), the two-step absolute dyadic-difference majorant of round 25 F, Lemma 1, on any retained band \(X\subset A_j\) of mass \(B\), satisfies
\[
 \sum_{h\ne0}w_h\inf_{\lambda,(\mu_u)}\mathscr Y_{X,h}
 \ge \frac{(1-R_*/m)^2 B^2}{2\sqrt V R_*^2},
 \quad m=1+\lfloor\lfloor J\rfloor/8\rfloor,\quad
 V=2^{\lceil\log_2(4L)\rceil},\quad
 w_h=m^{-1}(1-|h|/m)_+ .
\]
Here \(G=O/(\sqrt2)^{\log_2 V}\); different band latitudes have integral nonzero difference norm at most \(2L<V\), so give different residues. Write \(a(n)=f_n(h)\) on \(G\), \(s_h=\sum|a|^2\), \(C_u=\sum_n |a(n+u)a(n)|^2\); \(R_*\le N^{o(1)}\) by the integral fibres. For a probability \(\lambda\) on \(G\) put \(W(u)=\sum_z\lambda(z)\lambda(z+u)\). The two successive Cauchy–Schwarz upper bounds with absolute terminal off-diagonals retain nonnegative terms of sizes \(VW(0)s_h\) and \(V\sum_{u\ne0}W(u)\sqrt{C_u}\), since \(V\sum_z\mu_u(z)^2\ge1\). Moreover
\[
 \sum_u W(u) C_u
 =\sum_n\left(\sum_z\lambda(z)|a(n+z)|^2\right)^2\ge s_h^2/V,
 \quad C_0\le R_*^2s_h,\quad C_u\le VR_*^4 .
\]
If \(W(0)\ge s_h/(2VR_*^2)\) the first term is \(\ge s_h^2/(2R_*^2)\); otherwise the second is \(\ge s_h^2/(2\sqrt V R_*^2)\) by \(\sqrt{C_u}\ge C_u/(\sqrt V R_*^2)\). The Fejér diagonal gives \(\sum_{h\ne0}w_h s_h\ge B(1-R_*/m)\); weighted Cauchy–Schwarz proves the assertion. Thus \(B\ge L N^{-o(1)}\) gives a lower bound \(N^{3(1-e)/2-o(1)}\) even after arbitrary deletions satisfying this density. In particular \(X=A_j\) in a rich band attains the obstruction on the actual orbit, with exponents \(12/13>10/13\) and \(9/10>4/5\) at the respective endpoints. A necessary mass condition to bring this majorant below \(N^{2e+o(1)}\) is
\[
 B\le N^{(1+3e)/4+o(1)}
 =\begin{cases}N^{7/13+o(1)}&e=5/13,\\N^{11/20+o(1)}&e=2/5.\end{cases}
\]

[PROVED] Let \(q\) be the norm of an odd prime of \(O\), \(k=\mathbb F_q\), \(\psi\) a nontrivial additive character of \(k\), and
\[
 K(a,b)=\sum_{u\in k^\times}\psi(au+b/u),\qquad a\ne0.
\]
The complete-factor absolute-value step in round 25 E, S5, satisfies
\[
 q^{-1}\sum_b |K(a,b)|\asymp q^{1/2}
\]
for the factors accompanying the full \(D_t\), independently of its packet counts. Indeed \(\sum_b |K(a,b)|^2=q(q-1)\) by orthogonality. The sum \(q^{-2}\sum_{a,b}|K(a,b)|^4\) counts quadruples of units having equal pair sums and equal pair inverse sums. For nonzero pair sum these two equalities determine the product, hence the unordered pair. For zero pair sum there are \((q-1)^2\) quadruples. Thus the count is \(\le3(q-1)^2\). All nonzero \(a\) have equal fourth moments over \(b\) by rescaling \(u\). Consequently \(q^{-1}\sum_b |K(a,b)|^4\le3q(q-1)\). Hölder and Cauchy–Schwarz give the two asserted bounds. For the sharp-cutoff S7 scalar profile, \(Y=N^{3/5}\), \(G(x)=N^{2/3}\cos(\pi(x-N)/Y)\) gives \(|G(N+Y)-G(N)|/Y=2N^{1/15}\). The rescaled \(G_1(x)=N^{-1/15}G(x)\) has \(\|G_1'\|_\infty\le\pi\) and \(|G_1(N+Y)-G_1(N)|=2Y\). For a summatory realization using unit masses, partition \([0,1/\sqrt3]\) into intervals of width at most \(Y/N\) and choose a rich one. The Fejér fibre selection above, at \(H\asymp N^{2/5}\), gives \(E\) in this interval with \(|\sum_E e^{8ih\phi_p}|\ge Y N^{-o(1)}\) for a single \(h\). Put \(G_E(v)=\sum_{p\in E:\,N(1+p_3)\le v}e^{8ih\phi_p}\). The latitude bound gives \(\sup_v |G_E(v)|\le YN^{o(1)}<N^{2/3}\), yet \(\sup_{N\le v\le2N}|G_E(v+Y)-G_E(v)|\ge YN^{-o(1)}\), enclosing the chosen interval and discarding at most two endpoint fibres. More generally, \(|G_E(v+Y)-G_E(v)|\le(1+Y)N^{o(1)}\) for any such unit multipliers, since the heights \(N(1+p_3)\) are \(1/2\)-separated on distinct latitudes by the conjugate norm. Thus the unscaled cosine increment exceeds this count bound, whereas the integral subset attains the exponent of \(Y\) under the full-interval envelope. The smoothed benchmark \(N^{1/2+\theta}(N/Y)^{1/2}/Y=N^{1/10+\theta}\) also exceeds one for \(\theta\ge0\). None of these scalar tests fixes the four-divisor coefficients in E11.

[PROVED] Let \(J=N^{4/11}\), \(64/J\le w=o(1)\). There is a unit-mass \(E\subset D_t\), invariant under all signed coordinate permutations, and an \(x\notin\mathcal M_t\) of R4, such that
\[
 |D_t\setminus E|\ll Nw,\qquad
 R^*_{t,E}(x)-q_E^2\gg N^2 w,\qquad q_E=|E|/6,
\]
where \(R^*_{t,E}\) restricts the positive pair sum of R6 to \(E^2\), using the original pair tests. In particular \(w=64/J\) gives \(N^{18/11}\), and \(w=1/\log N\) gives \(N^{2-o(1)}\).

Indeed take the R4 axis \(x\propto (b^2-1,b,1)\), \(b^3=b+1,\ b>1\). Partition \([-1/2,1/2]\) into \(\lfloor1/w\rfloor\) equal intervals. Some \(I\) contains \(x\cdot p\) for \(O(Nw)\) points. Remove all signed coordinate permutations of these points. For uniform probability area \(\sigma\), let \(C\) average an angular \(1/J\)-cap and \(P_x\) average rotations around \(x\). The density \(v=C^8P_x(\sum_{p\in E}\delta_p/6)\) has mean \(q_E\). Since \(y\mapsto x\cdot y\) is 1-Lipschitz and the smoothing moves support by at most \(8/J\), \(v=0\) on the strip with latitude in \(I\) at distance \(>8/J\) from both ends. Its \(\sigma\)-area is at least \((w-16/J)/2\). The operators commute, \(C=C^*\), \(P_x=P_x^*=P_x^2\). Thus the K1 kernel of \(C^{16}P_x\) gives
\[
 \frac1{36}\sum_{p,p'\in E} H_J(x\cdot p,x\cdot p')-q_E^2
 =\int(v-q_E)^2\,d\sigma\gg q_E^2w .
\]
The omitted pairs have nonnegative weight and form a subset of the omitted pairs for \(D_t^2\), of total weight \(\le N^{16/11+o(1)}\) by R1. Now \(q_E\asymp N\) and \(N^2w\gg N^{18/11}\). If the mass is prescribed to be \(2N-1\), multiply the weights on \(E\) by \((2N-1)/q_E=1+O(w)\). The excess multiplies by its square. This proves failure of the empirical R6 inequality under the hereditary geometric upper bounds, including for unit-weight models of density \(1-o(1)\) with their own constant term.

[PROVED] There exist signed-permutation invariant unit-mass sets \(E_t\subset D_t\), \(x_t\notin\mathcal M_t\) of R4, and integers \(K=N^{1/4+o(1)}\), with
\[
 \#(D_t\setminus E_t)\ll\sqrt N,\qquad
 \mathcal E_E(K;x_t):=\sum_{2\le l\le K,\,2\mid l}
 (2l+1)\left|\frac16\sum_{p\in E_t} P_l(x_t\cdot p)\right|^2
 \gg \frac{N^{3/2}}{\log N},
 \qquad R^*_{t,E_t}(x_t)-q_{E_t}^2\gg N^{3/2}.
\]
For the state-ball rotation sum \(T_D=24^{-1}\sum_{g\in\mathcal G_t}U_g\), \(U_g f(y)=f(g^{-1}y)\), restrict the sum to \(ge_3\in E_t\) to define \(T_E\). Then
\[
 \|T_E-T_D\|_{2\to2}\ll\sqrt N,\qquad
 \|T_E|_{L^2_0}\|\le \|T_D|_{L^2_0}\|+O(\sqrt N).
\]
In particular the \(O((t+1)\sqrt N)\) operator envelope is stable at every harmonic degree. The model violates the fixed-source square-function inequality for every \(0\le\delta\le1/2\), since at this cutoff its right side has exponent
\[
 \log_N(K^2+NK^{3/2-\delta})=11/8-\delta/4+o(1)<3/2 .
\]

Indeed write \(g_e(x)=\inf_{0\ne a\in O^3}H(a)(e+|\sin\angle(x,a)|)\), \(H(a)=|a|\,|a^\bullet|\), \(e=N^{-4/11}\), \(V=N^{-3/11}\).
A unit multiple balances \(|a|,|a^\bullet|\ll\sqrt D\) for \(D\le H(a)<2D\), using powers of \(1+\sqrt2\). There are \(O(D^3)\) such representatives by the fixed rank-six lattice and \(H(a)\ge1\) by a nonzero integral coordinate norm. Consequently
\[
 \sigma\{g_e\le V\}\ll\sum_{D=2^j\le 2V/e,\ j\ge0}D^3(V/D)^2
 \ll V^3/e=N^{-5/11}.
\]
The other piece of \(\mathcal M_t\) has area \(O(2^{\lfloor t/22\rfloor}N^{-30/44})=o(1)\). For \(r=N^{-1/4}\), averaging \(\#(D_t\cap B(x,r))\) over \(x\) gives \((12N-6)(1-\cos r)/2\ll \sqrt N\). Some \(x=x_t\notin\mathcal M_t\) satisfies \(\#(D_t\cap B(x,r))\ll\sqrt N\). Delete all signed coordinate permutations of these points to obtain \(E_t\); both \(B(x,r)\) and \(B(-x,r)\) are empty in \(E_t\). Each deleted point has four word lifts, and each \(U_g\) has norm one. At \(J=N^{4/11}\), the density \(C^8 P_x(\sum_{p\in E_t}\delta_p/6)\) vanishes on \(B(x,r-8/J)\). This gives variance \(\gg N^2r^2=N^{3/2}\) by the preceding positive-kernel identity, and R1 discards \(O(N^{16/11+o(1)})\).

For the hard degree cutoff, take \(m=\lceil8/r\rceil\), \(k=\lceil2\log N\rceil\), \(K=k(m-1)\). Put
\[
 F(\theta)=m^{-2}\left|\sum_{j=0}^{m-1} e^{ij\theta}\right|^2,\qquad
 f(\cos\theta)=\tfrac12(F(\theta)^k+F(\pi-\theta)^k),\qquad
 a_0=\tfrac12\int_{-1}^1 f(u)\,du .
\]
This is an even polynomial of degree at most \(K\), by the cosine expansion. Its range is \([0,1]\). For \(0\le\theta\le (m\sqrt k)^{-1}\),
\[
 F(\theta)=m^{-2}\sum_{j,h<m,\ j,h\ge0}\cos((j-h)\theta)\ge1-1/(2k);
 \qquad a_0\gg(m^2 k)^{-1}.
\]
For \(r\le\theta\le\pi\), \(F(\theta)\le [m\sin(\theta/2)]^{-2}\le (\pi/8)^2\). Thus \(f(x\cdot p)\le(\pi/8)^{2k}=o(N^{-1})\) on \(E_t\). With \(d\mu_E=\frac16\sum_{p\in E_t}\delta_p\), Legendre orthogonality and Cauchy–Schwarz give
\[
 (1-o(1))q_E^2a_0^2
 \le \left|\int f(x\cdot p)\,d\mu_E(p)-q_Ea_0\right|^2
 \le \mathcal E_E(K;x)\,\frac12\int_{-1}^1 f(u)^2\,du
 \le \mathcal E_E(K;x) a_0 .
\]
This proves the lower bound at \(K\). For a model of the exact original total mass with integer multiplicities, choose the centre also at distance \(>r\) from every point with a signed-permutation orbit of size less than 48. These exceptional points lie on the planes \(p_i=0\) or \(p_i=\pm p_j\). Each plane contributes \(N^{o(1)}\) points: the binary numerator equation there has the form \(Y^2+cX^2=N\), \(c\in\{1,2\}\). In \(\mathbb Z[e^{i\pi/4}]\) the principal ideal of \(Y+i\sqrt c\,X\) divides \((N)\), giving \(O((1+t)^4)\) choices since all primes above 2 are in a fixed field of degree four. Equal ideals give a unit ratio of absolute value one in both complex places, of which there are finitely many by boundedness in the embedding lattice. Thus the extra excluded caps have area \(N^{-1/2+o(1)}\). All deleted orbits now have size 48. Duplicate an equal number of distinct surviving orbits of size 48, of which there are \(\gg N\). This gives a signed-permutation invariant measure on \(D_t\) with multiplicities \(0,1,2\), constant term \(2N-1\), the same cap holes and \(O(\sqrt N)\) additional operator perturbation. The omitted R1 pair terms increase by a factor at most four. Both lower bounds therefore hold with this exact original total. Multiplying \(\mu_E\) and \(T_E\) by \((2N-1)/q_E=1+O(N^{-1/2})\) restores the original mass with \(O(\sqrt N)\) operator perturbation, since \(\|T_E\|_{2\to2}\le 2N-1\).

[OPEN] For the full unweighted shell and its fixed Hecke coefficients, with the respective pair tests of G5, R6 and the four-factor sum of E9a, determine whether
\[
 \max_j(P_j^*-B_j^2/H)\le N^{10/13+o(1)},\qquad
 \sup_{x\notin\mathcal M_t}(R_t^*(x)-(2N-1)^2)\le N^{16/11+o(1)},\qquad
 \max_j\mathcal T_j\le N^{10/13+o(1)}.
\]
