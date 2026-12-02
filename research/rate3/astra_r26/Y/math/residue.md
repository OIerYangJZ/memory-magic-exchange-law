[PROVED] Let \(N=2^t,\ J\ge2,\ z=e_3,\ \ell\equiv1\bmod 8\) be prime, \(\mathfrak l\mid\ell\) in \(R=\mathbb Z[\sqrt2]\), and \(\bar p=p\bmod\mathfrak l\). For \(M_x(T),C(T)\) of 25G §1, with the sixteen-cap kernel at \(J\),
\[
 0\le M_x(T)-C(T)\ll N^{o(1)}\big(\ell NJ^2+N^2/\ell\big).
 \qquad
 (J,\ell)=(N^{4/11},N^{1/22+o(1)})\ \Longrightarrow\
 \sup_x(M_x(T)-C(T))\le N^{43/22+o(1)}.
\]

*Proof.* Let \(e_{n,p}\) be unit degree-\(n\) zonal vectors with \(\langle e_{n,p},e_{n,q}\rangle=P_n(p\cdot q)\). For \(u\in\Omega_\ell=\{v\in\mathbb F_\ell^3:v\cdot v=1\}\) put
\[
 \xi_{n,u}=\tfrac16\sum_{\bar p=u} e_{n,p},\qquad
 a_{n,c}=\sum_{u_3=c}\langle e_{n,x},\xi_{n,u}\rangle .
\]
Each section \(u_3=c\) has at most \(2\ell\) points by \((u_1+i u_2)(u_1-i u_2)=1-c^2\) in \(\mathbb F_\ell\). With \(b_n\) as in 24C K1, the autocorrelation of \(\mathbf1_{\{-1,1\}}\) equals \(T\). Hence
\[
 \begin{aligned}
 M_x(T)-C(T)
 &=\sum_{n\ge1}(2n+1)b_n^{16}\sum_c |a_{n,c-1}+a_{n,c+1}|^2\\
 &\le8\ell\sum_{n\ge0}(2n+1)b_n^{16}\sum_u\|\xi_{n,u}\|^2
 =\tfrac{8\ell}{36}\sum_{\bar p=\bar q} k_{16}(d(p,q)).
 \end{aligned}
\]
The identity follows from the addition theorem and the multipliers of the sixteen cap averages. By 24C K1, \(0\le k_{16}(\gamma)\ll J^2\mathbf1_{\gamma\le16/J}\).

Lift the last pairs to \(g,h\in G_t\) with \(p=gz,\ q=hz\). For \(k=g^{-1}h\), \(\bar k z=z,\ d(z,kz)\le16/J\), since \(g^{\pm1}\) are integral at \(\mathfrak l\). Quotients with \(kz=z\) give \(O(N)\) lift pairs by the eight-element stabilizer. Otherwise put \(\ell_{\mathcal T}(k)=2j,\ S=2^j\le N\). By 24A Q3,
\[
 kz=(X,Y,Z)/S,\quad X^2+Y^2+Z^2=S^2,\qquad
 X,Y,S-Z\in\mathfrak l,\quad S+Z\notin\mathfrak l .
\]
Thus \(S-Z\in\mathfrak l^2\), \(0<S-Z\ll SJ^{-2}\), and \(|Z^\bullet|\le S\). For distinct eligible \(Z\), including \(S\) for comparison, \(|Z_1-Z_2|\ge\ell^2/(2S)\) by the integral norm. There are \(O(S^2/(J^2\ell^2))\) nonzero differences \(S-Z\). Each \(Z\) gives \(N^{o(1)}\) quotients by the relative norm fibre and stabilizer bounds in Q3, and each quotient has \(O(N/S)\) lift pairs by the midpoint identity 24A Q1. Therefore
\[
 \sum_{\bar p=\bar q} k_{16}(d(p,q))
 \ll NJ^2+N^{o(1)}J^2\sum_{j=0}^t\frac{N}{2^j}\frac{2^{2j}}{J^2\ell^2}
 \ll N^{o(1)}(NJ^2+N^2/\ell^2).
 \qquad\square
\]

[PROVED] At \(8\mid t\), the pole mass of \(\tfrac16\sum_{p\in D_t}\delta_p\) is \(1/6\), since \(p_3=1\) forces \(p=z\). For the two scalar measures of 25G §5a the corresponding masses are \(\sqrt N/6\) and \((1+3c\sqrt N/(t+3))/6\), \(0<c<1\). Both exceed \(N^{o(1)}\), whereas the latitude fibre count in the quotient bound is \(N^{o(1)}\).

[CONDITIONAL: Ramanujan bound on positive spherical degrees at congruence level \(\mathfrak l\)] On \(\mathcal H_n\otimes\ell^2(\Omega_\ell)\), with \(\mathcal H_n\) the degree-\(n\) harmonic space, let \(\pi_{n,\ell}(g)=\pi_n(g)\otimes\pi_{\Omega_\ell}(g)\) be the diagonal action. If
\[
 \left\|\frac1{24}\sum_{g\in G_t}\pi_{n,\ell}(g)\right\|\le(1+t)\sqrt N\quad(n\ge1),
\]
then \(M_x(T)-C(T)\ll (1+t)^2\ell NJ^2\), giving \(b=39/22\), \(\Delta=4/11\) at the original cutoff, and \(\Delta(\varepsilon)=12/11-2s\) at the weakened cutoff. Indeed the vector \((\xi_{n,u})_u\) is the image of the unit vector \(e_{n,z}\otimes\delta_{\bar z}\) under this average. Retain \(n\ge1\) in the Cauchy–Schwarz bound above, then sum \(\sum_n(2n+1)b_n^{16}\ll J^2\) by K1–K2. Both the level-one estimate of K2 and the estimate on degree zero in 22 D1.3d concern different representations from the one in this hypothesis.
