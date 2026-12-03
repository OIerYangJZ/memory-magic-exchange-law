[PROVED] Let \(G=\mathrm{PU}(2)\), \(z=(0,0,1)\in S^2\), \(H=\operatorname{Stab}_G(z)\), \(d=d_{\rm proj}\), \(T_e(C)=\{g:d(g,C)\le e\}\). For finite \(A,B\subset G\) put
\[
 P(A,B;C,e)=\sum_{a\in A}|B\cap T_e(a^{-1}C)|.
\]
For minimal \(T\)-count \(k\), \(\mathcal W_j=\{a:k(a)=j\}\), and \(u+v=t\),
\[
 |\mathcal W_t\cap T_e(C)|
 = \frac1{24}\sum_{\substack{a\in\mathcal W_u,\ b\in\mathcal W_v\\ k(ab)=t}}
       {\bf1}_{T_e(C)}(ab)
 \le P(\mathcal W_u,\mathcal W_v;C,e).
 \tag{1}
\]
For every \(m\ge1,\ e>0\),
\[
 P(\mathcal W_m,\mathcal W_m;H,e)\ge |\mathcal W_m|,\qquad
 P(\mathcal W_m,\mathcal W_{m+1};H,e)\ge |U|\,2^m,\qquad U=\mathcal W_0 .
 \tag{2}
\]
Consequently a bound \(P(\mathcal W_{\lfloor t/2\rfloor},\mathcal W_{\lceil t/2\rceil};H,2^{-3t/8})\le 2^{\beta t+o(t)}\) requires \(\beta\ge1/2\).

*Proof.* Cut a minimal word after its \(u\)-th costly gate. Shortening either factor shortens the word. Bi-invariance gives \(b\in T_e(a^{-1}C)\iff ab\in T_e(C)\). For each product in the exact shell, the vertex \(ao\) is the unique depth-\(u\) point of the geodesic to \(abo\). Its \(24\) representatives yield exactly \(24\) pairs, since each determines \(b\) of cost \(v\). This proves (1). Inversion preserves \(k\), since \(T^{-1}=TS^{-1}\), \(S=T^2\in U\). At \(t=2m\) take \((a,a^{-1})\). In the trivalent word tree with root \(o\), \(k(a)=d_{\rm tree}(o,ao)\), \(\operatorname{Stab}(o)=U\). Among the \(3\cdot2^{m-1}\) vertices at distance \(m\), exactly \(2^m\) have geodesic from \(o\) starting away from the edge \([o,To]\). For each of their \(|U|\) representatives \(a\),
\[
 k(a^{-1}T)=d_{\rm tree}(ao,To)=m+1,\qquad a(a^{-1}T)=T\in H.
\]
This gives (2), with \(|\mathcal W_m|=|U|\,3\cdot2^{m-1}\). \(\square\)

[PROVED] For the \(b=0\) sampling law of G1 \(06\), independently at each depth \(j\), let \(X_j\) be the union of the following sets for all sufficiently large \(j\). Here \(\mu\) is Haar probability on \(G\), \(\sigma\) is area probability on \(S^2\), and \(s(g)=|gz-z|/2\).
\[
\begin{array}{c|c|l}
 &\text{cardinality}&\text{law}\\ \hline
 L_j&2^j&\mu\\
 V_j&\lceil2^{3j/4}\rceil&d\nu=(2s(g))^{-1}d\mu(g)\\
 G_j&Q_j=\lfloor\kappa/\delta_j\rfloor,\quad \delta_j=2^{-3j/8}
 &g_h\sim\mu(\cdot\mid B_{\delta_j/2}(R_z(2\pi h/Q_j))),\quad 0\le h<Q_j\\
 D_j&O(j+1)&\text{distinct elements of }H .
\end{array}
\]
Fix \(0<\kappa<1\). Take independent draws within each shell before conditioning. For shell events \(E_j\) of probability bounded below by a positive constant, let \(\mathbb P_*=\bigotimes_j\mathbb P_j(\cdot\mid E_j)\). For \(t=2m+1,\ e=2^{-3t/8}\), almost surely under \(\mathbb P_*\),
\[
 |X_t\cap T_e(H)|\gg 2^{3t/8},\qquad
 2^{t/4}\ll P(X_m,X_{m+1};H,e)\ll t^2 2^{t/4}\qquad(m\to\infty).
 \tag{3}
\]
The \(E_j\) can impose all the shell concentration tests of G1 \(06\). In particular (1) fails at \(C=H\) with ratio at least \(2^{t/8}/O(t^2)\) for these realizations.

*Proof.* The disjoint samples \(G_t\) lie in \(T_{e/2}(H)\) and \(Q_t\asymp 2^{3t/8}\). In the unit-quaternion coordinates \((\alpha,\beta)\in\mathbb C^2\), \(|\alpha|^2+|\beta|^2=1\), with \(H=\{\beta=0\}\),
\[
 d(g,H)^2=2-2|\alpha|,\qquad s(g)=|\beta|,\qquad
 g\in T_e(H)\ \Longrightarrow\ s(g)\le e .
\]
Thus \(ab\in T_e(H)\) implies \(|bz-a^{-1}z|\le2e\). Under \(\mu\), \(gz\sim\sigma\) and \(s(g)^2\) is uniform on \([0,1]\), by spherical cap area. Under \(\nu\), \(s(g)\) is uniform on \([0,1]\). The laws \(\nu,\mu\) are inversion invariant since \(|g^{-1}z-z|=|gz-z|\).

For \(p\in S^2,\ D=|p-z|/2,\ B=\{x:|x-p|\le2e\}\), if \(g\sim\nu\), then
\[
 \mathbb P(gz\in B)\ll
 \begin{cases}
 e,&D\le2e,\\
 e^2/D,&D>2e .
 \end{cases}
\]
Indeed \(s(g)\le3e\) in the first case. In the second the projected density is \(1/(2s(g))\ll 1/D\) on \(B\) and \(\sigma(B)\le e^2\). For independent \(\nu\) factors this bounds the hit probability by
\[
 O\!\left(\int_0^{2e} e\,dD + \int_{2e}^1(e^2/D)\,dD\right)
 = O(e^2\log(2/e)).
\]

For \(g\) uniform in a projective ball of radius \(\delta/2\le1/2\), the density of \(gz\) with respect to \(\sigma\) is \(O(\delta^{-2})\). Indeed Haar measure disintegrates over \(x=gz\) with uniform phase on each fibre \(gH\), by right \(H\)-invariance. A fibre meeting the ball intersects it in phase length \(O(\delta)\), by chord distance to any one point of intersection. The ball has Haar mass \(\asymp\delta^3\), by integrating \(\sin^2\phi\) in the quaternion three-sphere up to angle \(2\arcsin(\delta/4)\). Inversion maps each grid ball to a ball of the same radius.

For \(i,j\in\{m,m+1\}\), \(i+j=t\), the following bounds on unconditioned expectations include either order of the indicated factors. Each follows by multiplying the number of pairs by the cap probability for the independent factors.
\[
\begin{array}{c|l}
 \text{factors}&\mathbb E\,P(\cdot,\cdot;H,e)\ \ll\\ \hline
 L_i,\ X_j & 2^t e^2\\
 V_i,\ V_j & 2^{3t/4}e^2\log(2/e)\\
 V_i,\ G_j & 2^{3i/4+3j/8}e\\
 V_i,\ D_j & (t+1)2^{3i/4} e\\
 G_i,\ G_j & 2^{3t/8}e^2\delta_i^{-2}\\
 G_i,\ D_j & (t+1)2^{3i/8}\\
 D_i,\ D_j & (t+1)^2
\end{array}
\]
Their sum is \(O(2^{t/4})\), since \(i,j=t/2+O(1)\). For the independent conditioned shells the mean increases by at most the factor \(1/(\mathbb P_i(E_i)\mathbb P_j(E_j))\). Markov's inequality gives
\[
 \sum_{m\ge1}\mathbb P_*\big(P(X_m,X_{m+1};H,e)> t^2 2^{t/4}\big)<\infty .
\]
For \(Y_0=P(L_m,L_{m+1};H,e)\), the unconditioned hit indicators of distinct pairs are pairwise independent. For pairs sharing one factor, condition on that factor and use Haar invariance for each remaining factor. Thus
\[
 \mathbb E Y_0=2^t\mu(T_e(H))=2^t e^2(1-e^2/4)\asymp 2^{t/4},
 \qquad \operatorname{Var}(Y_0)\le\mathbb E Y_0 .
\]
Consequently \(\mathbb P_*(Y_0<\mathbb E Y_0/2)\ll2^{-t/4}\) by Chebyshev and the lower bounds on \(\mathbb P_i(E_i)\). Taking both union bounds over \(m\ge M\) and sending \(M\to\infty\) proves (3).

For the concentration tests take all the G1 \(06\) discretized balls, tubes, double intersections, concentric tubes and arc neighborhoods. At radius \(\ge 2^{-j}\), the nets of frames and centers use a bounded number of real coordinates in \([-1,1]\) at precision \(\gg2^{-j}\), with \(O(j+1)\) radius and length choices per parameter. Thus the number of tests is at most \(\exp(h(j+1))\) for a fixed \(h\). For any test let \(Y\) count its random samples before conditioning and \(\lambda=\mathbb E Y\). Independence gives \(\mathbb E\exp(\pm Y)\le \exp((\exp(\pm1)-1)\lambda)\). Hence the event \(\lambda/2-u\le Y\le2\lambda+u\) fails with probability at most \(2\exp(-u)\). Taking the intersection of these events with \(u=(h+3)(j+1)\) gives \(\mathbb P_j(E_j)\ge1-2\exp(-3(j+1))\). Pairwise distinctness of the continuous samples, including across depths and from the deterministic points, has probability one. \(\square\)
