[PROVED] Let \(N=2^t,\ e=N^{-2/5},\ \mathcal R_t=\{x:D_x(e)>N^{-21/100}\},\ m=\lceil N^{1/3}\rceil\). Use the D0.3 half-open intervals \(I_i\) and fine cells \(F\subset I_i\), \(n_i=\sum_{F\subset I_i}a_F\), \(A_x=\sum n_i\). For \(C_t(b)=\sup_x\#(D_t\cap B(x,b))\), the four projective representatives and their signs give \(A_x=8\#(D_t\cap B(x,e))\) at every centre. D0.4 gives \(M_t=2(12N-6)e^2\asymp N^{1/5}\). Put
\[
 T_t(x)=P_t(x)-(2M_t A_x-M_t^2)/m .
\]
The far-conjugate ordered pairs are a subset of all same-interval pairs, hence \(T_t(x)\le\sum_i n_i^2+M_t^2/m\), \(M_t^2/m\ll N^{1/15}\). On \(\mathcal R_t\) the discarded pairs number \(O(A_xN^{o(1)})\) by D0.3, and \(A_x\le\sum_F a_F^4\le N^{2/5+o(1)}\) by the supplied fourth moment. Expanding the centered squares gives
\[
 (A_x-M_t)^2/m\le\sum_i(n_i-M_t/m)^2
 =T_t(x)+O(N^{2/5+o(1)}) .
\]
For \(\theta\ge2/5\), a bound \(\sup_{\mathcal R_t}T_t\le N^{\theta+o(1)}\) therefore yields the uniform cap exponent
\[
 v=\max(39/100,(1/3+\theta)/2).
\]
Indeed on the complement C1 applies with \(0<e\le1\) and \(NeD_x(e)\le N^{1-2/5-21/100}=N^{39/100}\). On \(\mathcal R_t\), \(1/5<(1/3+\theta)/2\). For \(\theta=7/15-4d/5,\ 0<d\le5/238\), one has \(\theta>2/5\), \((1/3+\theta)/2=(2/5)(1-d)>39/100\) since \(5/238<1/40\).

[PROVED] For S4a put \(p=41/10,\ \eta_a=1/40000\). The uniform cap bound and the nonresonant \(p\)-moment give by Hölder, for \(1\le j\le p\),
\[
 \sum_F a_F^j\le
 (\sum a_F)^{(p-j)/(p-1)}(\sum a_F^p)^{(j-1)/(p-1)}
 \le N^{2/5-\eta_a(p-j)/(p-1)+o(1)}\quad(x\in\mathcal R_t).
\]
The powers of \(\eta_a\) at \(j=4,2\) have coefficients \(1/31,21/31\). Since \(\ell=\lceil2\pi/(me)\rceil\asymp N^{1/15}\), Cauchy–Schwarz gives \(\sum_i n_i^2\le\ell\sum_F a_F^2\). Consequently
\[
 \sup_{\mathcal R_t}\sum_F a_F^4\le N^{2/5-\eta_a/31+o(1)},\quad
 \sup_{\mathcal R_t}T_t\le N^{7/15-21\eta_a/31+o(1)},\quad
 21\eta_a/31-1/60000=1/3720000>0.
\]
At all centres, interpolation of orders \(1,4\) at order \(2\) gives \(\sum_F a_F^2\le A_x^{2/3}(\sum_F a_F^4)^{1/3}\le N^{2/5-1/60000+o(1)}\).

[PROVED] For S4c put \(a=2/5,\ \eta=3/250,\ \epsilon_0=1/10000,\ s=a-\eta\). In each packet let \(b_J\) be the part off the chosen hyperplanes, and take \(E\) to be the subsets in its at most two exceptional hyperplanes. Then
\[
 \sum_J b_J\le A_x\le N^{a+o(1)},\qquad
 b_J\le N^{189\eta/200+o(1)},\qquad (11/200)\eta=33/50000>\epsilon_0 .
\]
By \((b+c+d)^2\le3(b^2+c^2+d^2)\) and sections (6),
\[
 \sum_J n_J^2\le N^{a+\eta-\epsilon_0+o(1)},\qquad
 \sum_i n_i^2\ll N^{s-1/3}\sum_J n_J^2
 \le N^{2a-1/3-\epsilon_0+o(1)}
 =N^{7/15-\epsilon_0+o(1)}
\]
on \(\mathcal R_t\). This gives the same bound for \(T_t\). Also \(A_x^2\le m\sum_i n_i^2\), so the cap exponent there is \(2/5-\epsilon_0/2\). At all remaining centres \(39/100<2/5-\epsilon_0/2\) by C1. Thus \(C_t(e)\le N^{2/5-1/20000+o(1)}\). The centered-exponent difference from \(67/150\) is \(7/15-1/10000-67/150=199/10000\).

[PROVED] Suppose \(C_t(2^{-2t/5})\le2^{(2/5-\tau)t+o(t)}\). For \(b\ge e\) a maximal \(e\)-separated set in \(B(x,b)\) has disjoint caps of radius \(e/2\) in \(B(x,b+e/2)\), and its \(e\)-caps cover \(B(x,b)\). Probability area of a chordal cap of radius \(h\le2\) is \(h^2/4\). Thus the covering cost is \(O((1+b/e)^2)\), also allowing bounded factors in \(b,e\). Taking \(s'=2/5-\tau/3\) gives
\[
 C_t(N^{-s'})\le N^{\,2/5-\tau+2(2/5-s')+o(1)}=N^{s'+o(1)} .
\]
For \(\tau=1/40000\) this is \(s'=47999/120000\).

[PROVED] For direct depth splitting take \(d>0,\ \beta=5/2+d,\ J=2^{t/\beta},\ n=\lfloor(5/2)\log_2J\rfloor,\ u=t-n\). Cutting a length-\(t\) walk after \(u\) steps, including backtracking to realize every shorter vertex of parity \(t\), gives \(D_t\subset\bigcup_{g\in G_u}gD_n\), \(\#G_u\ll2^u\). Rotations preserve caps and \(2^{-2n/5}\ge J^{-1}\). Hence
\[
 C_t(J^{-1})\ll 2^u C_n(2^{-2n/5})
 \le J^{d+(5/2)(2/5-\tau)+o(1)}
 =J^{1+d-5\tau/2+o(1)}.
\]
In particular \(d\le5\tau/2\) yields the single-scale cap exponent \(1/\beta\). In the amplified implication (26Z, (7)) the critical-depth factor \(J^{1-5\tau/2+o(1)}\) instead carries \(J^{3d/2}\), requiring \(d\le\min(1/10,5\tau/3)\) for \(\mathrm{S2}(d)\). The direct inequality above proves the cap estimate for rates without that amplification. For S4a's centered bound take \(d_a=1/48000\), \(4d_a/5=1/60000\). For S4c take \(d_c=1/8000\), \(4d_c/5=1/10000\). Both are \(<5/238\), and the centered reduction gives \(\tau=2d/5\) in each application.

[PROVED] For a single-scale bound \(C_t(2^{-s't})\le 2^{s't+o(t)}\), let \(0<\alpha<1/s'\). In the two-round Gibbs bound of D0.4, for \(t\le\alpha L+O(1)\) the radius \(O(2^{-L})\) fits within \(O(2^{-s't})\). Bounded coverings and the stabilizer factor cost \(O(1)\). For larger depths the phase-grid alphabet bound is \(O(2^L)\). The two contributions to the Gibbs sum are bounded by
\[
 O(1)\sum_{t\ge0}2^{-(1/\alpha-s')t+o(t)}
 \;+\;O(2^L)\sum_{t>\alpha L+O(1)}2^{-t/\alpha}
 =O_\alpha(1).
\]
Thus \((0,1/s')\subset\mathfrak R_2\), where \(\mathfrak R_2\) denotes the two-round exchange rates. This uses the supplied D0.4 reduction at strict \(\alpha<1/s'\).

[PROVED] For \(8\mid t\) the D0.4a scalar and tilted pole controls have atom \(b_t=\sqrt N\) and \(1+3c\sqrt N/(t+3)\), \(0<c<1\), respectively. A positive lift has total pole-cap mass at least \(b_t\), so Hölder on \(\#F\asymp e^{-1}\) gives
\[
 \sum_F (a_F^*)^4\ge b_t^4/(\#F)^3
 \gg_c N^{2-6/5}(t+3)^{-4}.
\]
Also \(D_k(e)=e\) by \(h(v)\ge1\) and \(v=k\). Thus their cap and fourth-moment exponents at \(k\) are at least \(1/2-o(1)\) and \(4/5-o(1)\), respectively. The true-orbit C1 bound there has exponent \(1-2(2/5)=1/5\).

[OPEN] \(\displaystyle\sup_{x\in\mathcal R_t}T_t(x)\le N^{67/150+o(1)}\) (S4c main, last display).

[PROVED] \(\mathrm{R1}\quad\forall J\ \exists\,G\in K[z]_{\le2}\setminus(K\cdot(z\cdot z-4n_t)):\ G(2J)=0\) for both packet sizes, with \(J\) in original numerator coordinates, \(t\) sufficiently large. The uniformly bounded basis pair is \(C,C^{-1}\) after \(S=\mathrm{diag}(R_1^{|\alpha|})\) is extracted, and \(\sup\|CS\|_1=\infty\).

[PROVED] \(\mathrm{R2}\quad \#\mathcal E\le2,\quad |Z_c|\ll_{D_0}U+(1+T)^{13/25}\ (c\notin\mathcal E),\qquad \exists\,E_1,E_2:\ \#(S\setminus(E_1\cup E_2))\ll_\epsilon H^{1/2+\epsilon}\).

[PROVED] \(\mathrm{R3}\quad\displaystyle\sum_B\#\{w\in\mathscr W_x:s(w)\in B,\ w\in\bigcup\mathcal H_B\}\ll_C R^{8/5-1/10000+o(1)},\qquad \sup_{\mathcal R_t}\sum_J\sum_{E\subset J\ {\rm chosen}} |E|^2\le N^{2/5+3/250-1/10000+o(1)}\).

[PROVED] \(\mathrm{S4a}\quad(0,5/2+1/48000)\subset(0,120000/47999)\subseteq\mathfrak R_2.\)

[PROVED] \(\mathrm{S4c}\quad(0,20001/8000)\subseteq\mathfrak R_2.\)
