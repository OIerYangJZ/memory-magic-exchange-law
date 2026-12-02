[PROVED] **P1.** \(N=2^t,\ q=2N-1,\ x\in S^2,\ w(u)=\#\{p\in D_t:|x\cdot p|=u\}/6,\ J=N^{4/11}\ge2,\ W=NJ^{5/4}=N^{16/11}\).
\[
\begin{gathered}
 A_j=\sum_u w(u)P_j(u),\quad B_j=\sum_u w(u)^2P_j(u)^2,\quad
 c=\cos(1/J),\quad b_j=(1-c)^{-1}\int_c^1 P_j(y)\,dy,\quad m_j=b_j^{16},\\
 e_j=(2j+1)A_j^2,\qquad d_j=(2j+1)B_j,\qquad
 E(n)=\sum_{0<j\le n,\ 2\mid j}e_j,\qquad D(n)=\sum_{0<j\le n,\ 2\mid j}d_j,\\
 K(u,v)=\sum_{2\mid j,\ j\ge0}(2j+1)m_jP_j(u)P_j(v),\qquad
 S=\sum_{2\mid j,\ j>0}m_je_j,\qquad D_*=\sum_{2\mid j,\ j\ge0}m_jd_j,\\
 Q_x:=\sum_{u\ne v} w(u)w(v)K(u,v)-q^2=S-D_* .
\end{gathered}
\]
For even \(d\ge M\), even cutoffs \(0=n_0<\dots<n_r=M\) and \(0=l_0<\dots<l_k\le d\), set
\[
\begin{aligned}
 Y&=\sum_{i=1}^{r}[E(n_i)-E(n_{i-1})]\max_{n_{i-1}<j\le n_i,\ 2\mid j}m_j,\\
 Z&=\sum_{i=1}^{k}[D(l_i)-D(l_{i-1})]\min_{l_{i-1}<j\le l_i,\ 2\mid j}m_j,\\
 V&=N(t+1)^2\sum_{M<j\le d,\ 2\mid j}(2j+1)m_j,\qquad
 T=N(t+1)^2(2J)^{16}/(7d^{14}).
\end{aligned}
\]
Then
\[
 0\le S\le Y+V+T,\qquad D_*\ge Z,\qquad Q_x\le Y+V+T-Z .
\]
Indeed \(m_j,e_j,d_j\ge0,\ A_0=q,\ |A_j|\le(t+1)\sqrt N\) for even \(j>0\) (R24-C K2), and \(|b_j|\le 2J/(j+1)\) by trigonometric Bernstein and the Legendre equation. Thus the omitted tail is bounded by \(N(t+1)^2(2J)^{16}\,2\int_d^\infty s^{-15}ds=T\). At \(x=\hat z\), antipodal symmetry and the support of the cap kernel give \(Q_{\hat z}=\mathrm{LHS}(\mathrm{R3})\), with the subtraction \(-q^2\) included.

[PROVED] **P2.** For \(t\ge3,\ \kappa\in\{4/11,5/13,2/5\},\ j=2^{\kappa t},\ h=2^{\lceil t/2\rceil},\ \eta=2h\sin^2(1/(2j))\), put
\[
 \mathcal L=\left\{(a,b):1\le b\le h/\sqrt2,\quad
 a=1+\lfloor b\sqrt2\rfloor,\quad a-b\sqrt2\le\eta,\quad
 a+b\sqrt2\le2h,\quad 2\mid a\ (t\text{ odd})\right\}.
\]
With \(f\) of D1.1c and \(\epsilon(a,b)=(h-a)\bmod 2\) for even \(t\), \(b\bmod2\) for odd \(t\),
\[
 \#(D_t\cap B(\hat z,1/j))=
 1+\sum_{(a,b)\in\mathcal L}(8-4\epsilon(a,b))\,
 f((a-b\sqrt2))\,f((2h-a+b\sqrt2))
 \ll N^{o(1)}(1+N/j^2).
\]
Indeed for \(m=h(1-p_3)>0\) in the cap, \(0<m\le\eta\le h/(2j^2)<1\), \(0<m^\bullet\le2h\). Writing \(m=a-b\sqrt2\) forces \(b\ge1\) since \(b\le-1\Rightarrow m^\bullet=m+2b\sqrt2<0\) and \(b=0\Rightarrow m\in\mathbb Z\). Hence \(a=1+\lfloor b\sqrt2\rfloor\). The parity constraint and the multiplicity follow from D1.1c, and \(m=0\) has multiplicity one. Distinct \(m\) are spaced by \((2h)^{-1}\) by the integral norm of their difference. The ideal divisor bound gives \(f((m)) f((2h-m))\le N^{o(1)}\).

[NUMERICAL] **P3.** \(x=\hat z,\ 3\le t\le40,\ \mathcal C=\{1/5,1/4,3/10,1/3,2/5\},\ \mathcal N_t=\{2\lfloor N^a/2\rfloor:a\in\mathcal C\}\).
\[
\begin{aligned}
 \{n_0,\ldots,n_r\}&=\{0,2,4,\ldots,2048\}\cup\mathcal N_t,\qquad
 \{l_0,\ldots,l_k\}=\{0\}\cup\mathcal N_t,\qquad
 d=2\max(1024,\lceil8J\rceil),\\
 \mathtt{pole\_r3.csv}&:\quad
 (t,J,d,M,q^2/W,Y/W,V/W,T/W,(Y+V+T)/W,Z/W,(Y+V+T-Z)/W),\\
 \max_{3\le t\le40}\ (Y+V+T-Z)/W&\simeq1.13965590,\qquad
 (t,q^2/W)_{\rm argmax}\simeq(40,14790646.9088).
\end{aligned}
\]
\[
\begin{gathered}
 (A_j/\sqrt N)_{j=2,4,\ldots,2048}=\mathtt{r22/spectral.c}(t),\\
 (E,D)|_{\mathcal N_t}: \mathtt{r22/latitude.c},\ \mathtt{r22/latitude.py}\ (3\le t\le16),\quad
 \mathtt{r22/data/latitude\{,\_high\}.csv}\ (17\le t\le40).
\end{gathered}
\]

[NUMERICAL] **P4.** For \(x=\hat z,\ k\in\{1/3,2/5\},\ j_0=N^k,\ n=2\lfloor j_0/2\rfloor\),
\[
\begin{aligned}
 \mathtt{pole\_pc.csv}:\quad
 &\left(t,\operatorname{num}k,\operatorname{den}k,j_0,\frac{E(n)}{Nj_0},
      \frac{D(n)}{Nj_0},\frac{E(n)-D(n)}{Nj_0}\right),\\
 \max_{k,\,3\le t\le40} \frac{E(n)-D(n)}{Nj_0}&\simeq-1.49625878,\qquad
 \frac{E(n)-D(n)}{Nj_0}\bigg|_{t=40,\,k=2/5}\simeq-87.60562572 .
\end{aligned}
\]
\[
 \mathtt{pole\_r3\_direct.csv}:\quad
 \left(t,\ S_v/W,\ D_v^*/W,\ (S_v-D_v^*)/W, N(t+1)^2(2J)^{16}/(7v^{14}W),\ B_0(2J)^{16}/(7v^{14}W)\right),
\]
\[
 \begin{gathered}
 v=2\lceil8J\rceil,\quad S_v=\sum_{0<j\le v,\,2\mid j}m_je_j,\quad
 D_v^*=\sum_{0\le j\le v,\,2\mid j}m_jd_j,\\
 t\in\{3,\ldots,16\}\ (\mathtt{r22/latitude.c};\ \mathtt{r24/C/cap\_slabs.py}),\qquad
 t\in\{20,24,27,30\}\ (\mathtt{r24/C/data/cap\_slabs.csv}),\\
 (S_v-D_v^*)/W\big|_{t=30}\simeq-5.29838353.
 \end{gathered}
\]

[NUMERICAL] **P5.** \(C=\#(D_t\cap B(\hat z,1/j)),\ j=N^\kappa,\ n_+=\#\{p_3:p\in D_t\cap B(\hat z,1/j)\}\).
\[
\begin{aligned}
 \mathtt{pole\_caps.csv}:\quad &(t,\operatorname{num}\kappa,\operatorname{den}\kappa,j,n_+,C,
              6q\sin^2(1/(2j)),C/j),\quad 3\le t\le40,\\
 t=40:\quad &(\kappa,n_+,C)\in\{(4/11,96,5921),(5/13,37,2177),(2/5,18,1025)\},\\
 &(f((m)),f((2h-m)))=\mathtt{r22/fibre\_sample.c:norm\_count}(m,2h-m)
 \quad\text{componentwise},\\
 &C=\sum_{p\in D_t}\mathbf1_{p_3\ge\cos(1/j)}
 \quad (3\le t\le12,\ \mathtt{r22/spectral.py:move}).
\end{aligned}
\]

[PROVED] **P6.** For \(R=\mathbb Z[\sqrt2]\), the odd integral ideals have the nonrepeating parametrization
\[
 I=c(d,r+\sqrt2),\quad c,d\ge1\text{ odd},\quad 0\le r<d,\quad r^2\equiv2\pmod d,
 \quad QI=c^2d .
\]
Indeed a Hermite basis \(a,b+c\sqrt2\) with \(a,c>0,\ 0\le b<a\) is stable under \(\sqrt2\) exactly when \(c\mid a,b\) and \((b/c)^2\equiv2\pmod{a/c}\). Hence
\[
 A+B\sqrt2\in I\iff c\mid B,\quad cd\mid A-rB.
\]
For \(a(n)=\sum_{QI=n}2^{\omega(I)}\chi_{-4}(QI)\) on odd \(n\), \(a\) is multiplicative, and for odd primes \(p\) and \(k\ge1\)
\[
 a(p^k)=\begin{cases}
 4k\chi_{-4}(p)^k,&p\equiv1,7\pmod8,\\
 2\mathbf1_{2\mid k},&p\equiv3,5\pmod8 .
 \end{cases}
\]
Indeed in the split case the exponent pair \((i,k-i)\) has weight four for \(0<i<k\), two otherwise. In the inert case \(Q(p)=p^2\).

[NUMERICAL] **P7.** Let \(J=D=N^{4/11},\ p=2P_D,\ z=f_t-p\) from S1, \(v=\min(2048,2\lceil8J\rceil)\), and
\[
 \mathcal E(g)=E_J(g),\quad \mathcal S(g)=\sum_{0<j\le v,\,2\mid j} (2j+1)b_j^{16}A_j(g)^2,\quad
 C_{\mathcal H}=\mathcal H(f_t)-\mathcal H(p)-\mathcal H(z),
 \quad M=\tfrac16\sum_w |p(w)|,\quad
 T_v=(2J)^{16}/(7v^{14}W).
\]
\[
\begin{aligned}
 \mathtt{pole\_divisors.csv}:\ 
 &(t,J,W,\#\{I\text{ odd}:QI\le D\},\sum p,\sum z,\\
 &\quad (\mathcal E(p),\mathcal E(z),C_{\mathcal E},\mathcal E(f_t))/W,\ v,\
 (\mathcal S(p),\mathcal S(z),C_{\mathcal S},\mathcal S(f_t))/W,\
 M^2T_v,(M+(t+1)\sqrt N)^2T_v),\quad 3\le t\le20,\\
 t=20:\quad &(\mathcal E(p),\mathcal E(z),\mathcal S(p),\mathcal S(z))/W
 \simeq(0.00721144,1.12631063,0.00452971,0.69941194).
\end{aligned}
\]
\[
 A_j(g)=\tfrac16\sum_w g(w)P_j(w/s),\qquad
 p(w)=16c(w)\sum_{I\ {\rm in}\ {\rm P6},\ QI\le D}
       \chi_{-4}(QI)\mathbf1_{s^2-w^2\in I}\quad(w\ne\pm s),\qquad p(\pm s)=0 .
\]

[NUMERICAL] **P8.** With \(B=[s\cos(1/J),s]\times[-s,s],\ D=J=N^{4/11},\ V=2N(1-\cos(1/J)),\ U=\sum_{(w,w')\in B}2P_D(w)\),
\[
 \begin{aligned}
 C_D&=\sum_{n\le D,\ n\text{ odd}}a(n)/n,\qquad F=(12/\sqrt8)C_D V,\\
 \mathtt{pole\_band.csv}:\quad
 &(t,\lfloor D\rfloor,\#(B\cap\iota R),V,C_D,F,U,\
 \#(D_t\cap B(\hat z,1/J))-U,\
 (U-F)/(D\log(2\lfloor D\rfloor)\log(2N))),\qquad3\le t\le40,\\
 t=40:\quad &(\#(B\cap\iota R),C_D,F,U,\#(D_t\cap B(\hat z,1/J))-U)
 \simeq(681,0.70620844,5761.46258,5800,121).
 \end{aligned}
\]
