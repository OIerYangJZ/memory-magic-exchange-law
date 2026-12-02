[PROVED] \(N=2^t,\ J=N^{5/13},\ M=\lfloor J\rfloor,\ H=\lfloor M/16\rfloor,\ m=1+\lfloor M/8\rfloor,\ u=\lceil N^{3/8}\rceil,\ k=\lfloor2t/13\rfloor,\ G=\mathbb Z[\sqrt2]/(\sqrt2)^k,\ Q=|G|=2^k\). Let \(f\) be the weight of 24A F4, \(0\le f\le1,\ f|_{[-1,1]}=1,\ \operatorname{supp}f\subset[-7/4,7/4]\). For distinct unit-weight points \(0\le y_0<\cdots<y_{B-1}<1\), put \(y_{i+B}=y_i+1\), \(c_i\in G\), \(e(v)=\exp(2\pi i v)\), and
\[
\begin{aligned}
S_h(\chi)&=\sum_{i=0}^{B-1}\chi(c_i)e(h y_i),&
w_h&=m^{-1}(1-|h|/m)_+,\\
\mathcal A&=H^{-1}\sum_{h\ne0}f(h/H)|S_h(1)|^2,&
V_\chi&=\sum_{h\ne0}w_h|S_h(\chi)|^2,\qquad V=V_1,\\
X&=\sum_{i=0}^{B-1}\sum_{u<j<B}\big(1-H(y_{i+j}-y_i)\big)_+,&
\mathcal A&\le (8m/H)V\qquad(t\gg1).
\end{aligned}
\]
Indeed \(|h|\le7H/4\Rightarrow w_h\ge1/(8m)\), since \(m\ge2H\).

[PROVED] \(\displaystyle V\ll\mathcal A+B^2/H.\)
Put \(L=\lfloor H/2\rfloor\), \(v_L(h)=L^{-1}(1-|h|/L)_+\), \(K_L(y)=L^{-2}|\sum_{a=0}^{L-1}e(ay)|^2\). For \(z\in\mathbb Z\),
\[
\begin{aligned}
\sum_hv_L(h-z)|S_h(1)|^2
&=\sum_{i,j}e(z(y_i-y_j))K_L(y_i-y_j)
\le\sum_{i,j}K_L(y_i-y_j)\\
&=\sum_h v_L(h)|S_h(1)|^2
\le B^2/L+(H/L)\mathcal A .
\end{aligned}
\]
For \(t\gg1\), \(m<5L\) and
\(w_h\le 2\sum_{a=-5}^5 v_L(h-aL)\): for \(|h|<m\) choose \(|h-aL|\le L/2\). Sum against \(|S_h(1)|^2\).

[FALSE: \(y_{a,b}=a/K+b/(10Kn)\)] \(\displaystyle \mathcal A\le N^{10/13+o(1)}\ \Longrightarrow\ V\le N^{4/5+o(1)}\quad (\forall(y_i),\ B\asymp N^{8/13}).\)
\[
\begin{gathered}
K=\lfloor15H/8\rfloor,\quad n=\lfloor N^{8/13}/K\rfloor,\quad B=Kn,\quad
0\le a<K,\quad 0\le b<n,\quad y_{a,b}=a/K+b/(10Kn),\\
S_h(1)=K\mathbf1_{K\mid h}\sum_{b=0}^{n-1}e(hb/(10Kn)),\qquad
K>7H/4\ (t\gg1)\quad\Longrightarrow\quad\mathcal A=0,\\
\Re S_K(1)\ge B\cos(\pi/5),\qquad K/m\le15/16,\qquad
V\ge w_K|S_K(1)|^2\gg B^2/m\asymp N^{11/13},\qquad 11/13>4/5 .
\end{gathered}
\]

[FALSE: \(y_i=i/B,\ c_i=g_{\lfloor i/n\rfloor}\)] \(\displaystyle V\le N^{10/13+o(1)}\ \Longrightarrow\ \sum_{\chi\in\widehat G} V_\chi\le N^{4/5+o(1)}\quad(\forall(y_i,c_i),\ B\asymp N^{8/13}).\)
Let \(\xi\) be the nontrivial character of \(G\twoheadrightarrow\mathbb Z[\sqrt2]/(\sqrt2)\cong\mathbb F_2\), and enumerate \(G=\{g_0,\ldots,g_{Q-1}\}\) with \(\xi(g_a)=1\) for \(a<Q/2\) and \(\xi(g_a)=-1\) otherwise. Then
\[
\begin{gathered}
n=\lfloor N^{8/13}/Q\rfloor,\quad B=Qn,\quad
y_i=i/B,\quad c_i=g_{\lfloor i/n\rfloor},\quad 0\le i<B,\qquad
\#\{i:c_i=c\}=n\quad(c\in G),\\
S_h(1)=B\mathbf1_{B\mid h},\qquad B>m\quad(t\gg1),\qquad V=0,\\
S_1(\xi)=2\sum_{0\le i<B/2}e(i/B)=\frac4{1-e(1/B)},\qquad
\sum_{\chi}V_\chi\ge w_1|S_1(\xi)|^2\gg B^2/m\asymp N^{11/13}.
\end{gathered}
\]
For distinct latitude labels \(Z_i\in\mathbb Z[\sqrt2]\) with \([Z_i]=c_i\), put \(F(v)=\sum_h w_he(hv)\), \(P=\sum_{i\ne j,\ c_i=c_j}F(y_i-y_j)\), \(M_0=(Qn^2-B)/m\). By character orthogonality,
\[
P-M_0=Q^{-1}\sum_{\chi}V_\chi-(1-1/m)B
\gg N^{9/13},\qquad 9/13>8/13 .
\]

[FALSE: \(y_i=i/(2B)\)] \(\displaystyle X\le N^{10/13+o(1)}\ \Longrightarrow\ \mathcal A\le N^{4/5+o(1)}\quad(\forall(y_i),\ B\asymp N^{8/13}).\)
\[
\begin{gathered}
B=\lfloor N^{8/13}\rfloor,\quad y_i=i/(2B)\quad(0\le i<B),\qquad
\min_i(y_{i+1}-y_i)=1/(2B),\\
2B/H\asymp N^{3/13}=o(u),\qquad j>u\quad\Longrightarrow\quad
y_{i+j}-y_i\ge j/(2B)>1/H\quad(t\gg1),\qquad X=0,\\
S_1(1)=\frac{2}{1-e(1/(2B))},\qquad
\mathcal A\ge H^{-1}|S_1(1)|^2\gg B^2/H\asymp N^{11/13}.
\end{gathered}
\]

[PROVED] For predicates \(P,Q\) on a configuration space \(\mathscr C\) with distinguished orbit \(d\),
\[
\begin{aligned}
\neg\forall c\in\mathscr C\,(P(c)\Rightarrow Q(c))
&\ \Longleftrightarrow\ \exists c\in\mathscr C\,(P(c)\land\neg Q(c)),\\
\{\exists c\in\mathscr C\,(P(c)\land\neg Q(c))\}
&\ \not\models\ P(d)\land\neg Q(d).
\end{aligned}
\]
For the second assertion take \(\mathscr C=\{0,1\}\), \(d=0\), \(P=\{0,1\}\), \(Q=\{0\}\).

[FALSE: \(\mu_N=(q+\sqrt N\sum_{l\in I}(-1)^{l/2}(2l+1)F_l)\sigma\)] For every sequence of Clifford-invariant positive measures \(\mu\) of mass \(q=2N-1\) on \(S^2\), with \(J=N^{4/11},\ N=2^t,\ z=e_3\), put
\[
 A_l^\mu(x)=\int P_l(x\cdot p)\,d\mu(p),\qquad
 S_J^\mu(x)=\iint H_J(x\cdot p,x\cdot q')\,d\mu(p)d\mu(q')-q^2
 =\sum_{l\ge1}(2l+1)b_l^{16}A_l^\mu(x)^2
 \quad(24\mathrm C\ \mathrm{K1}).
\]
With \(\mathcal M_t\) of 24C R4, consider the implication
\[
 \left[
 \sup_{l\ge1,x}|A_l^\mu(x)|\le\sqrt N,\quad
 \frac{d\mu}{d\sigma}\le 3N,\quad
 \sup_{x\notin\mathcal M_t}S_J^\mu(x)\ll N^{16/11}
 \right]\quad\Longrightarrow\quad
 S_J^\mu(z)\le N^{\,2(4/11+2/5)+o(1)} .
\]

*Counterexample.* \(\sigma=\) probability area, \(\omega=\tfrac16\sum_{i=1}^3(\delta_{e_i}+\delta_{-e_i})\),
\[
 F_l(x)=\int P_l(x\cdot v)\,d\omega(v),\qquad
 k=\lfloor\sqrt J\rfloor,\quad m=\lceil J/4\rceil,\quad
 I=\{2n:m\le n<m+k\}\subset[J/2,J]\quad(t\gg1).
\]
For \(a=\cos s\), \(w=a+i\sin s\cos v\),
\[
 P_l(a)=\frac1\pi\int_0^\pi w^l\,dv,\qquad
 P_l(\cos s)=\frac{\sqrt2}{\pi}\int_0^s
       \frac{\cos((l+1/2)y)}{\sqrt{\cos y-\cos s}}\,dy\quad(0<s<\pi).
\]
Indeed the first generating function integrates \((1-\rho w)^{-1}\) by \(u=\tan(v/2)\), giving \((1-2a\rho+\rho^2)^{-1/2}\) for \(0<\rho<1\). For the second, sum the cosines against \(\rho^l\), then put \(\sin(y/2)=\sin(s/2)\sin v\). The result is
\[
 \frac{2(1-\rho)}{\pi}\int_0^{\pi/2}
 \frac{dv}{(1-\rho)^2+4\rho\sin^2(s/2)\sin^2v}
 =(1-2a\rho+\rho^2)^{-1/2}\qquad (u=\tan v).
\]
The first identity gives \(|P_l(a)|\le1\). For \(|a|\ge1/2\),
\(\Re(1+w^2)\ge2a^2\ge1/2\), so every consecutive partial sum of \((-1)^n w^{2n}\) has modulus at most \(4\). Summation by parts gives
\[
 \left|\sum_{l\in I}(-1)^{l/2}(2l+1)P_l(a)\right|\ll J .
\]
For \(|a|\le1/2\), \(|w|^l\le\exp(-3l\sin^2v/8)\), giving \(|P_l(a)|\ll l^{-1/2}\) by integration. Thus the same sum is \(O(k\sqrt J)=O(J)\). Averaging in \(v\) against \(\omega\) gives
\[
 \left\|\frac{d\mu_N}{d\sigma}-q\right\|_\infty\ll\sqrt N J=N^{19/22}=o(N).
\]
For bounded \(t\) take \(\mu_N=q\sigma\). Clifford invariance follows from that of \(\omega\). The rotational product identity of 24C K1 and Legendre orthogonality give
\[
 \int P_l(x\cdot p)P_h(v\cdot p)\,d\sigma(p)
 =\frac{\mathbf1_{h=l}}{2l+1}P_l(x\cdot v).
\]
Thus \(\mu_N(S^2)=q\) and \(A_l^{\mu_N}(x)=\sqrt N\,(-1)^{l/2}F_l(x)\) for \(l\in I\), zero for all other \(l\ge1\).

For \(l\ge1\), \(|P_l(\cos s)|\ll(l\sin s)^{-1/2}\). By parity it suffices to take \(s\le\pi/2\). For \(s\le2/l\) use \(|P_l|\le1\). Otherwise split the second integral above at \(s-1/l\). On the last interval \(\cos y-\cos s\gg(s-y)\sin s\). On the first the increasing amplitude is \(O((l/\sin s)^{1/2})\), and integration by parts against the cosine gives the bound. For \(x\notin\mathcal M_t\), testing the definition of \(D_x(J^{-1})>N^{-3/11}\) at \(a=e_i\) gives \(|x\times e_i|\ge N^{-3/11}-J^{-1}\gg N^{-3/11}\). Since \(|b_l|\le1\),
\[
 \sup_{x\notin\mathcal M_t} S_J^{\mu_N}(x)
 \ll N k J(J N^{-3/11})^{-1}\ll N^{1+2/11+3/11}=N^{16/11}.
\]
At \(z\), \(F_l(z)=1/3+(2/3)P_l(0)=1/3+O(J^{-1/2})\) on \(I\), and \(b_l\ge1/2\) by 24C K2. Hence
\[
 S_J^{\mu_N}(z)\asymp NkJ\asymp N^{17/11},\qquad
 \frac{17}{11}-2\left(\frac4{11}+\frac25\right)=\frac1{55}>0 .
 \qquad\square
\]
