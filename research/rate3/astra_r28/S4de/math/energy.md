[PROVED] Let \(K=\mathbb Q(\sqrt2)\), \(O=\mathbb Z[\sqrt2]\), \(\mathcal O\) the Clifford quaternion order, \(k\) the unit Hopf axis, and \(D_t\) the orbit of \(k\) under the projective parity ball of depth \(t\). Write \(v'\) for the second embedding of \(v\in K^3\) and
\[
 D_x(e)=\inf_{0\ne v\in O^3}|v||v'|\big(e+|v\times x|/|v|\big).
\]
Let \(N=2^t\), \(e=N^{-2/5}\), \(m=\lceil N^{1/3}\rceil\), \(I_i=[2\pi i/m,2\pi(i+1)/m)\), \(0\le i<m\). For \(x=gk\bar g\), let \(\mathscr S_x\) be the signed parity-ball lifts with \(|qk\bar q-x|\le e\), \(s(q)\) the projected phase in the frame \((g,gk)\), \(q'\) the normalized second embedding, and
\[
 n_i=\#\{q\in\mathscr S_x:s(q)\in I_i\},\quad A_x=\sum_i n_i,\quad
 M_t=2(12N-6)e^2,\quad B(q,v)=\max(e,|s(q)-s(v)|_{\mathbb R/2\pi\mathbb Z}).
\]
Let \(P_t(x)\) count ordered pairs in a common \(I_i\) satisfying
\( |q'-v'|B(q,v)^{2/3}>c_0N^{-67/200}\) for the absolute \(c_0>0\) of D0.3. With \(\mathcal R_t=\{x:D_x(e)>N^{-21/100}\}\),
\[
 \begin{aligned}
 \sup_{x\in S^2}\sum_i n_i^2
   &\le N^{7/15-13/640+o(1)}=N^{857/1920+o(1)},\\
 \sup_{x\in\mathcal R_t}
 \left[P_t(x)-\frac{2M_t A_x-M_t^2}{m}\right]
   &\le N^{67/150-1/3200+o(1)},\\
 \sup_{x\in S^2}A_x&\le N^{499/1280+o(1)} .
 \end{aligned}                                                           \tag{1}
\]
In particular every \(0<\alpha<3840/1523\) is a two-round exchange rate, including all \(0<\alpha<300/119\).

*Proof.* The common norm is obtained from every exact numerator of length \(j\le t\), \(j\equiv t\pmod 2\), by multiplication by \((\sqrt2)^{(t-j)/2}\); the two signs give distinct signed numerators. Double the numerators to use \(O^4\). Subdivide every \(I_i\) into \(\lceil 2\pi/(me)\rceil\) equal fine intervals. For fixed \(0<\eta<1/20\), group these in consecutive packets \(J\) of \(\asymp N^\eta\) intervals, with the numbers per packet differing by at most one in each \(I_i\). Put \(a=2/5\), \(n_J=\#\{q\in\mathscr S_x:s(q)\in J\}\). By (2) of \(\texttt{exponents.md}\), each packet consists of a set of size \(b_J\le N^{51\eta/64+o(1)}\) and \(O_\eta(1)\) subsets \(E\) of hyperplanes. There are \(O(N^{a-\eta})\) packets. By (1) of \(\texttt{sections.md}\) and Cauchy–Schwarz,
\[
 \sum_J n_J^2
 \ll_\eta \sum_J b_J^2+\sum_{J,E}|E|^2
 \le N^{a-\eta+102\eta/64+o(1)}+N^{a+\eta-\eta/2+o(1)}
 \le N^{a+\eta-13\eta/32+o(1)}.
\]
Each \(I_i\) contains \(O(N^{a-1/3-\eta})\) packets. Thus
\[
 \sum_i n_i^2\le N^{2a-1/3-13\eta/32+o(1)}.
\]
In particular the fixed choices \(d=200\), \(\eta=197/4000<199/4040\) give \(13\eta/32=2561/128000>1/50\). Taking the upper logarithmic limit in \(N\) and then \(\eta\uparrow1/20\) gives the first bound of (1). Use
\[
 P_t(x)\le\sum_i n_i^2,\quad M_t^2/m\ll N^{1/15},\quad
 A_x^2\le m\sum_i n_i^2,\quad
 \frac{7}{15}-\frac{13}{640}=\frac{67}{150}-\frac1{3200}.
\]
For the orbit cap the sign and stabilizer multiplicity gives \(8\#(D_t\cap B(x,e))=A_x\) (D0.4). In particular its exponent is at most \(39/100\); on the complementary Diophantine range \(D_x(e)\le N^{-21/100}\), C1 also gives \(N^{o(1)}(1+NeD_x(e))\le N^{39/100+o(1)}\). For \(s_0=1523/3840\), a cap of radius \(N^{-s_0}\) is covered by \(O(N^{2(a-s_0)})\) critical caps, by packing disjoint caps of radius \(e/2\). Its count is \(\le N^{499/1280+2(a-s_0)+o(1)}=N^{s_0+o(1)}\). The two-round single-scale Gibbs implication of D0.4 applies since \(\sum_{t\ge1}2^{-(1/\alpha-s_0)t+o(t)}<\infty\) for \(\alpha<1/s_0\). \(\square\)

[PROVED] Put \(H(v)=|v||v'|\), \(d_x(v)=|v\times x|/|v|\). For \(w\in\mathcal O\setminus K\), \(v=\operatorname{Im}w\), write \(h_w=|R_wx-x|\), \(n_1=|w|^2\), and
\[
 K_x=1+N\min\left\{eD_x(e),\ 
       \inf_{w\in\mathcal O\setminus K}
       \left(e^2 H(v)+h_w^2 n_1 |v'|/|v|\right)\right\}.
\]
Then \(A_x\le N^{o(1)}\min(N^{499/1280},K_x)\). In any rank-two layer of \(\texttt{sections.md}\) one also has \(A_x\le N^{o(1)}(1+N^{1-a+X-\gamma})\).

*Proof.* Apply the eightfold multiplicity to C1 of 24C and L1 of 24B. For the L1 term one may restrict to \(H(v)\le N\), since a fixed order element with axis \(k\) gives a bounded unscaled allowance and \(e^2N\to\infty\). After balancing \(2v\in O^3\) by units, its coordinates then have polynomial height. For a state \(p\) in the cap the latitude relative to \(\pm v/|v|\) has range of length \(O(e^2+d_x(v)^2)\) by the chord identity. The two-place numerator pairings \(2v\cdot ((\sqrt2)^t p)\in O\) therefore have interval lengths of product \(O(NH(v)(e^2+d_x(v)^2))\). Norm spacing and the exact latitude-fibre bound used in L1 give the stated uniform allowance since \(2|v|d_x(v)=\sqrt{n_1}\,h_w\). The last bound uses \(D_x(e)\ll N^{X-\gamma}\) from the integral quaternion \(\operatorname{Im}(u_2\bar u_1)\) in (6) of \(\texttt{sections.md}\). \(\square\)

[CONDITIONAL: S4a] For the occupancies \(a_F\) of the fine phase intervals above, put \(p=41/10\). Uniformly on \(\mathcal R_t\),
\[
 \sum_F a_F^j\le N^{2/5-(13/1280)(p-j)/(p-1)+o(1)}\quad(1\le j\le p),
 \qquad
 \sum_F a_F^4\le N^{2/5-13/39680+o(1)} .
\]
The centered pair statistic also satisfies
\[
 P_t(x)-\frac{2M_t A_x-M_t^2}{m}
 \ll N^{o(1)}\min\big(N^{857/1920},\ N^{1/15+4/31}K_x^{21/31}\big)+O(N^{1/15}).
\]
*Proof.* Use \(\sum_F a_F=A_x\) from (1), \(\sum_F a_F^p\le N^{2/5+o(1)}\) from S4a, \(\texttt{moment.md}\), and Hölder with weights \((p-j)/(p-1)\), \((j-1)/(p-1)\). At \(j=2\) use also \(A_x\le N^{o(1)}K_x\) and \(\sum_i n_i^2\ll N^{1/15}\sum_F a_F^2\) by Cauchy–Schwarz. \(\square\)

[PROVED] For \(8\mid t\), both fixed-source controls \(\widetilde A=2I\) and \(\rho_t\) violate the fourth-moment input of \(\texttt{sections.md}\), the C1 bound at \(k\), and the uniform phase energy in (1).

*Proof.* Their pole atoms in D0.4a have masses \(b_t=\sqrt N\) and \(b_t=1+3c\sqrt N/(t+3)\), \(0<c<1\). For any positive lift over the pole cap, writing \(a_F^*,n_i^*\) for its phase masses gives
\[
 \sum_F(a_F^*)^4\ge b_t^4/(\#F)^3\gg_c N^{4/5}/(t+3)^4,
 \qquad
 \sum_i(n_i^*)^2\ge b_t^2/m\gg_c N^{2/3}/(t+3)^2 .
\]
The integral norm of a nonzero coordinate gives \(H(v)\ge1\), and \(v=k\) attains \(D_k(e)=e\). Hence \(1+NeD_k(e)=1+N^{1/5}=o(b_t N^{-1/10})\). \(\square\)
