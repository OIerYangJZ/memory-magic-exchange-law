[PROVED] Let \(N=2^t\), \(q=2N-1\), \(J=N^{4/11}\), \(a=1/J\), \(W=NJ^{5/4}\), \(c=\cos a\). For \(x\in S^2\) set
\[
 w(u)=\tfrac16\#\{p\in D_t:|x\cdot p|=u\},\qquad
 A_j=\sum_u w(u)P_j(u),\qquad B_j=\sum_u w(u)^2 P_j(u)^2.
\]
For convolution with the probability density \(\mathbf1_{d(z,v)\le a}/\sigma(B(z,a))\) on the sphere, its degree-\(j\) multiplier satisfies
\[
 b_0=1,\qquad b_j=\frac{\int_c^1P_j(y)\,dy}{1-c}
 =\frac{1+c}{j(j+1)}P'_j(c)\quad(j\ge1),\qquad
 |b_j|\le\frac{2J}{j+1},\qquad
 b_j\ge\tfrac12\quad(1\le j\le J).
\]
Indeed, by Funk–Hecke and the Legendre equation the two identities hold. Trigonometric Bernstein gives \(\sin(a)|P'_j(c)|\le j\), and \((1+c)/\sin a=\cot(a/2)\le2J\). Markov's inequality gives \(1-P_j(y)\le j^2(1-y)\le j^2a^2/2\) for \(c\le y\le1\).

[PROVED] For even \(d\), put
\[
 S_d=\sum_{2\mid j,\ 2\le j\le d}(2j+1)b_j^{16}A_j^2,\qquad
 D_d=\sum_{2\mid j,\ 0\le j\le d}(2j+1)b_j^{16}B_j .
\]
Let \(K\) be the latitude kernel of sixteen successive cap convolutions projected onto the even zonal harmonics about \(x\). Then
\[
 \begin{aligned}
 K(u,v)&=\sum_{2\mid j,\ j\ge0}(2j+1)b_j^{16}P_j(u)P_j(v),\\
 S_\infty-D_\infty
 &=\sum_{u\ne v} w(u)w(v)K(u,v)-q^2,\\
 K(u,v)&=0\quad (|\arccos u-\arccos v|>16a,\ 0\le u,v\le1),\qquad
 E_t(J;\hat z,x)\le 2^{16}S_\infty.
 \end{aligned}
\]
Indeed the zonal projection integrates over rotations about \(x\), the even projection averages over antipodes, and sixteen steps of length at most \(a\) have length at most \(16a\). For nonnegative \(u,v\), the minimum angular distance over those rotations and antipodes is \(|\arccos u-\arccos v|\). Orthogonality gives the series. Its constant term contributes \((\sum_u w(u))^2=q^2\) by the \(\mathfrak p^t\) shell identity D1.1a. The low-degree bound for \(b_j\) gives the last inequality. Moreover
\[
 \begin{aligned}
 0&\le S_\infty-S_d\le N(t+1)^2(2J)^{16}d^{-14}/7,\\
 0&\le D_\infty-D_d\le B_0(2J)^{16}d^{-14}/7.
 \end{aligned}
\]
Indeed \(|A_j|\le (t+1)\sqrt N\) for even \(j>0\) by A1.2, Ramanujan, and Cauchy–Schwarz on the degree-\(j\) evaluation vectors with norms at most \(\sqrt{2j+1}\). Also \(B_j\le B_0\) and \(\sum_{j>d}(2j+1)(j+1)^{-16}\le 2\int_d^\infty s^{-15}\,ds\).

[PROVED] Let \(x_i=v_i/\|v_i\|\), where
\[
 v_0=(0,0,1),\qquad v_1=(1,\sqrt3,\sqrt5),\qquad
 v_2=(N^{-1}\sqrt3,N^{-1}\sqrt5,1).
\]
For \(i\in\{1,2\}\), every occupied absolute latitude has weight \(1/3\). Indeed \(1,\sqrt3,\sqrt5\) are linearly independent over \(\mathbb Q(\sqrt2)\) by the independent sign automorphisms in \(\mathbb Q(\sqrt2,\sqrt3,\sqrt5)\). Hence \(x_i\cdot(p\pm p')=0\) implies \(p=\mp p'\) by D1.1a, and \(D_t=-D_t\).

[PROVED] With \(\theta=\arccos u\), mesh \(h=\pi/(2G)\), and \(k=\lfloor\theta/h\rfloor\), let \(I_G\) interpolate in \(\theta\) at \((k-6)h,\ldots,(k+7)h\) and reflect across \(0,\pi/2\) for even \(j\). Put
\[
 e_m=\frac{(7!)^2}{14!}(mh)^{14},\quad
 \widetilde A_j=\sum_u w(u) I_G[P_j(\cos\theta)](\arccos u),\quad
 \widetilde B_j=\sum_u w(u)^2 I_G[P_j(\cos\theta)^2](\arccos u).
\]
Then in exact arithmetic,
\[
 |\widetilde A_j-A_j|\le q e_j,\quad
 |\widetilde B_j-B_j|\le B_0 e_{2j},\quad
 |\widetilde S_d^{1/2}-S_d^{1/2}|\le q\sqrt{\sum_{2\mid j,\,2\le j\le d}(2j+1)b_j^{16}e_j^2},\quad
 |\widetilde D_d-D_d|\le B_0\sum_{2\mid j,\,2\le j\le d}(2j+1)b_j^{16}e_{2j}.
\]
The interpolation remainder and trigonometric Bernstein give the first two inequalities (D2.1c). The reverse triangle inequality and summation give the other two. Writing \(\gamma_l=4^{-l}\binom{2l}{l}\), one has
\[
 P_j(\cos\theta)=\sum_{l=0}^j\gamma_l\gamma_{j-l}\cos((j-2l)\theta),\qquad
 \int_0^{\pi/2}\cos(2k\theta)\sin\theta\,d\theta=(1-4k^2)^{-1}.
\]
The first identity follows by factoring the Legendre generating function. Subtracting \(q/(1-4k^2)\) from each cosine moment leaves the interpolated degree-\(j\) moment unchanged for even \(j>0\), since the exact polynomial integrates to zero. For the second grid measure of masses \(w(u)^2\), matching cosine moments through index \(d\) on the grid of \(d+1\) nodes preserves its pairing with \(P_j(\cos\theta)^2\) for even \(j\le d\), since the polynomial is a sum of \(\cos(2k\theta)\) with \(k\le j\).

[NUMERICAL] \(\texttt{cap\_slabs.csv}\).
\[
\begin{gathered}
 (t,i)\in\{8,12,16\}\times\{0,1,2\}\ \cup\ \{20,24,27,30\}\times\{0\},\qquad
 x=x_i,\quad d=2\lceil8J\rceil,\quad G=2^{\lceil\log_2(12d)\rceil},\\
 (\texttt{q2},\texttt{sharp},\texttt{smooth\_trunc},\texttt{equal\_trunc},\texttt{unequal\_centered\_trunc})/W
 = W^{-1}\big(q^2,\widetilde E_t,\widetilde S_d,\widetilde D_d,\widetilde S_d-\widetilde D_d\big),\\
 (\texttt{smooth\_tail\_bound},\texttt{equal\_tail\_bound})/W
 = (N(t+1)^2,B_0)\frac{(2J)^{16}}{7Wd^{14}} .
\end{gathered}
\]

[PROVED] For \(u_p=|x\cdot p|\), \(n=|D_t|=6q\), and \(0<h\le1\), define
\[
 H=\#\{(p,p'):u_p=u_{p'}\},\quad C_h=\#\{(p,p'):0<|u_p-u_{p'}|\le h\},\quad
 m_h(u)=\min(1,u+h)-\max(0,u-h),\quad L_h=\tfrac16\sum_p m_h(u_p).
\]
The Haar pushforward of \(|x\cdot z|\) is uniform on \([0,1]\). Therefore its pair probability is \(c_h=\int_0^1m_h(u)du=2h-h^2\). For \(\Delta=\sum w(u)\delta_u-q\,du\),
\[
 \iint_{0<|u-v|\le h}d\Delta(u)d\Delta(v)=C_h/36-2qL_h+q^2c_h=:U_h.
\]
If \(u_0\le\cdots\le u_{n-1}\) are the ordered state latitudes with repetitions and \(r_i=\#\{j:u_j\le u_i+h\}\), then
\[
 C_h=n-H+2\sum_{i=0}^{n-1}(r_i-i-1).
\]
Indeed each unordered pair of distinct indices with gap at most \(h\) is counted once in the sum. For \(x=x_0\), distinct folded levels differ by at least \(1/(2N)\) by taking the two real embeddings of the numerator difference. For \(x=x_1,x_2\), \(H=2n\) by linear independence above.

[NUMERICAL] \(\texttt{spacing.csv}\).
\[
\begin{gathered}
 t\in\{8,12,16\},\quad i\in\{0,1,2\},\quad x=x_i,\qquad
 (h_0,h_1,h_2)=(N^{-21/11},J^{-1},2J^{-1/2}),\quad h=h_{\texttt{scale}},\\
 (\texttt{ordered\_equal},\texttt{ordered\_unequal\_in\_slab},\texttt{haar\_ordered},
 \texttt{marginal\_sum},\texttt{unequal\_centered})=(H,C_h,n^2c_h,L_h,U_h),\\
 \gamma=2^{-38},\quad
 \texttt{unordered\_interval\_checks}=\#\{(l,r): l<r,\ |(\widetilde u_r-\widetilde u_l)-h|\le\gamma\}
 \quad(\widetilde u_l\text{ in floating-point order; binary64 boundary searches}),\\
 s=2^{t/2},\qquad (a,b)\in\mathbb Z^2,\quad |a|+\sqrt2|b|\le s,\qquad
 p_k=(a+b\sqrt2)/s,\\
 (l,r)\text{ in boundary searches}:\qquad
 |\,|x\cdot p_l|-|x\cdot p_r|\,|\ \lesseqgtr\ h
 \quad\text{by interval arithmetic at }35,70,140\text{ decimal digits successively until separated.}
\end{gathered}
\]

[NUMERICAL] For each \(t\in\{8,12,16\}\), let \(z_{ik}\) be the binary64 coordinates returned by \(\texttt{cap\_states}\) and \(Q_{ik}=a_{ik}+\sqrt2 b_{ik}\) their nearest numerator labels at denominator \(s=2^{t/2}\). With \(Q_i=(Q_{i1},Q_{i2},Q_{i3})\),
\[
 \max_{i,k}\left|z_{ik}-\operatorname{fl}(Q_{ik}/s)\right|<2^{-45},\qquad
 \#\{Q_i\}=12N-6,\qquad
 \forall i:\quad \sum_k(a_{ik}^2+2b_{ik}^2)=N,\quad \sum_k a_{ik}b_{ik}=0.
\]

[PROVED] Let \(s_0=\lfloor3t/11\rfloor\), \(u_p=x\cdot p\), \(p_g=g\hat z\), and \(\mathcal G_t\) be the parity word ball of A1.2. For \(p,p'\in D_t\), put
\[
 M(p,p')=\#\{(g,h)\in\mathcal G_t^2:p_g=p,\ p_h=p',\ \ell(hg^{-1})\le 2s_0\}.
\]
For each \(k\) with \(\ell(k)=2s\) choose \(a_k\) with \(\ell(a_k)=\ell(ka_k)=s\) when \(s>0\), and \(a_k=I\) when \(s=0\). Then
\[
 M(p,p')=4\sum_{s=0}^{s_0}\sum_{\ell(k)=2s}\sum_{v\in D_{t-s}}
 \mathbf1_{(p,p')=(a_kv,ka_kv)},\qquad
 0\le M(p,p')\le16 .
\]
Indeed the \(\mathfrak p^t\) midpoint identity C3 gives \(g\in a_k\mathcal G_{t-s}\) at quotient \(h=kg\), and D1.1a gives four words over each state in \(D_{t-s}\). Applying D1.1a separately to \(p,p'\) gives the upper bound.

[NUMERICAL] \(\texttt{long\_pairs.csv}\). For \(t\in\{6,8\}\), \(x=x_i\), \(w=N^{-21/11}\), \(d=2\lceil8J\rceil\), set
\[
 L_{pp'}=16-M(p,p'),\qquad m_{pp'}=\mathbf1_{|u_p-u_{p'}|>w},\quad
 f_{pp'}=\mathbf1_{|\arccos u_p-\arccos u_{p'}|\le16/J},
 \quad H_{pp'}=f_{pp'}\sum_{j=0}^d(2j+1)b_j^{16}P_j(u_p)P_j(u_{p'}).
\]
With sums over ordered \((p,p')\in D_t^2\) and \(\langle B\rangle=24^{-2}\sum_{p,p'}B_{pp'}\), the columns satisfy
\[
\begin{aligned}
 (\texttt{long\_mid\_support\_word\_pairs},\texttt{short\_word\_pairs})&=(\sum Lmf,\sum M),\\
 (\texttt{short\_mass},\texttt{long\_micro\_mass})/W
 &=W^{-1}(\langle MH\rangle,\langle L(1-m)H\rangle),\\
 (\texttt{long\_mid\_centered},\texttt{full\_centered})/W
 &=W^{-1}(\langle LmH\rangle-q^2,16\langle H\rangle-q^2),\\
 \texttt{kernel\_tail\_bound}/W&=q^2(2J)^{16}/(7d^{14}W).
\end{aligned}
\]
The last bound follows from \(|P_j|\le1\), the tail estimate for \(b_j^{16}\), and \(24^{-2}\#\mathcal G_t^2=q^2\).
