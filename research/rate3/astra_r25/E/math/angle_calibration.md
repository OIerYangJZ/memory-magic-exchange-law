[PROVED] **AC1.** For an odd ideal \(I=(\delta)\subset R\), \(\delta=a+b\sqrt2\gg0\), and \(r\ge1\), put \(\omega=e^{\pi i/4}\). Then
\[
\begin{aligned}
 A_{8r}(I)
 &=\tfrac18\sum_{u=(u_0,u_1,u_2,u_3)\in\mathbb Z^4\,:\
                 \sum u_i^2=a,\ u_0u_1+u_1u_2+u_2u_3-u_3u_0=b}
 \cos\!\left(8r\arg\sum_{k=0}^3u_k\omega^k\right),\\
 d_r(I)&=A_{8r}(I)-\sum_{K\mid I,\ K\ne I}d_r(K).
\end{aligned}
\]
Indeed the quadratic constraints are \(v\bar v=\delta\) for \(v=\sum u_k\omega^k\).
Each ideal of relative norm \(I\) has eight such generators by D1.1c, with identical \(8r\)-phase. Complex conjugation preserves the solution set. The recursion is \(1*d_r=A_{8r}\). Every odd ideal admits a totally positive generator by norm-Euclideanity of \(R\) and the signatures of its units. If \(n=\mathrm NI\), multiplication by a power of \((1+\sqrt2)^2\) places \(\delta\) in \([\sqrt n/(1+\sqrt2),\sqrt n(1+\sqrt2)]\), hence \(|b|=|\delta-n/\delta|/(2\sqrt2)\le\sqrt{n/2}\).

[NUMERICAL] **AC2.** For the normalizations of A1, \(\lambda=0,\ D=J=N^{5/13}\), \(11\le t\le16,\ 0\le j\le j_*,\ 1\le r<m\), set
\[
 \begin{aligned}
 F_r(z)&=\sum_{p\in D_t:\,sp_3=z}e^{8ir\arg(p_1+ip_2)},\qquad
 L_r(z)=8c(z)\sum_{I\mid M_z,\,\mathrm NI\le D}d_r(I),\\
 C_j(f)&=\sum_{z\in\mathcal Z}c_j(z/s)f(z),\qquad
 H(f)=M^{-1}\sum_{z\in\mathcal Z}W(z/s)f(z),\\
 (l_{jr},b_{jr},v_{jr},h_r,g_r)&=(C_j(L_r),C_j(F_r),C_j(F_r-L_r),H(L_r),H(F_r)).
 \end{aligned}
\]
\[
\begin{aligned}
 \mathtt{angular\_modes.csv}&:\quad(t,j,r,\lambda,D,l_{jr},b_{jr},v_{jr},h_r,g_r),\qquad\#\{(t,j,r)\}=808,\\
 \mathtt{angular\_pole.csv}&:\quad(t,J,M,m,j,\lambda,D,\|l_j\|_m/J,\|v_j\|_m/J,\|g\|_m/J,
                                      \|b_j\|_m/J,\|b_j+g\|_m/J),\quad\#\{(t,j)\}=147,\\
 \max_{t,j,r}|l_{jr}|/J&\simeq2.87948535,\qquad
 \max_{t,j}\|l_j\|_m/J\simeq1.76625240,\qquad
 \max_{t,j}\|v_j\|_m/J\simeq5.65565645,\\
 \max_t\frac{\|g\|_m}{(1+t)\sqrt{N/J}}&\simeq0.08616271,\qquad
 \max_{t,j}\|b_j+g\|_m/J\simeq5.41332121 .
\end{aligned}
\]
\[
 \begin{gathered}
 \mathcal Z/(z\sim-z):\quad \mathtt{pole.py:box\_rows},\quad z^2\ne N,\\
 (A_{8r}(I),d_r(I)):\quad\mathrm{AC1},\ \mathrm{P6};\qquad
 \#\{v:v\bar v=\delta\}=8f((\delta))\quad(\mathtt{r22/fibre\_sample.c}),\\
 F_r:\quad \mathtt{r21/caps.c}\ (11\le t\le16),\qquad
 \max_{j,r}(|\Delta b_{jr}|+|\Delta g_r|)<4\cdot10^{-8}
 \quad(\mathtt{r22/spectral.py:move},\ t=11,12).
 \end{gathered}
\]

[NUMERICAL] **AC3.** For the \(\lambda>0\) rows of \(\mathtt{angular\_modes.csv}\) and \(\mathtt{angular\_pole.csv}\), let
\[
 \begin{gathered}
 \lambda=N^{-15/104},\qquad D=N^{79/208},\qquad u_j=(j+1/2)/M,\qquad
 W_{j,\lambda}(u)=\lambda^{-1}W((u-u_j)/\lambda),\\
 H_j(f)=M^{-1}\sum_z W_{j,\lambda}(z/s) f(z),\qquad
 C_j(f)=\sum_{z:\ z/s\in I_j}f(z)-H_j(f),\qquad
 h_{jr}=H_j(L_r),\quad g_{jr}=H_j(F_r).
 \end{gathered}
\]
\[
\begin{aligned}
 \mathtt{angular\_modes.csv}:\quad &(t,j,r,\lambda,D,l_{jr},b_{jr},v_{jr},h_{jr},g_{jr}),
    \qquad\#\{(t,j,r)\}=808,\\
 \mathtt{angular\_pole.csv}:\quad &(t,J,M,m,j,\lambda,D,\|l_j\|_m/J,\|v_j\|_m/J,\|g_j\|_m/J,
       \|b_j\|_m/J,\|b_j+g_j\|_m/J),\qquad\#\{(t,j)\}=147,\\
 \max_{t,j,r}|l_{jr}|/D&\simeq3.02374625,\qquad
 \max_{t,j}\|l_j\|_m/J\simeq1.77204473,\qquad
 \max_{t,j}\|v_j\|_m/J\simeq5.65370671,\\
 \max_{t,j}\frac{\|g_j\|_m}{(1+t)\sqrt{N/(J\lambda)}}&\simeq0.10799183,\qquad
 \max_{t,j}\|b_j+g_j\|_m/J\simeq5.41332121 .
\end{aligned}
\]

[NUMERICAL] **AC4.** For \(t\in\{11,12\},\ 0\le j\le j_*\), take \(D,P,\lambda,X,Y,g_j\) of E9. Put
\[
 \begin{aligned}
 R_{zr}&=F_r(z)-L_r(z),\qquad H_{zI}=\mathbf1_{I\mid M_z}\quad(D<QI\le P),\\
 K_{IK}&=B_m(I,K)\mathbf1_{Q[I,K]\le P},\qquad
 Q_{zw}=c_zc_w(HKH^{\mathsf T})_{zw},\\
 A_{zw}&=g_j(z/s)g_j(w/s)
 \left[\tfrac2m\sum_{r=1}^{m-1}(1-r/m)R_{zr}R_{wr}-Q_{zw}\right],\\
 \mathcal S&=\{(z,w):b_zb_w\in R^2_{\rm sq}\},\quad
 R^2_{\rm sq}=\{a^2:a\in R\},\qquad
 \mathcal G=\{(z,w)\notin\mathcal S:Q(M_z,M_w)\ge Y\},\\
 V&=V_j,\qquad U=\|v_j\|_m^2,\quad
 C=\sum_{z,w}g_j(z/s)g_j(w/s)Q_{zw},\quad
 E=\sum_{\mathcal S}A_{zw},\quad G=\sum_{\mathcal G}A_{zw},\quad T=U-C-E-G .
 \end{aligned}
\]
\[
\begin{aligned}
 \mathtt{tail\_check.csv}:\quad
 &(t,j,J,D,P,\lambda,X,Y,\#\{z:g_j(z/s)\ne0\},
 \#\{(z,w)\notin\mathcal S\cup\mathcal G:g_j(z/s)g_j(w/s)\ne0\},
 V,U,C,E,G,T,T/J^2,|\sqrt V-\sqrt{T_+}|/D),\\
 \max_j\mathcal T_j/J^2 &\simeq
 \begin{cases}20.74687373&t=11,\\8.99814595&t=12,\end{cases}\qquad
 \max_{t,j}|\sqrt{V_j}-\sqrt{(\mathcal T_j)_+}|/D\simeq3.17413643,\\
 \max_{t,j}\Big|U-C-E-G-\sum_{(z,w)\notin\mathcal S\cup\mathcal G}A_{zw}\Big|&<10^{-6}.
\end{aligned}
\]
Here \(T=\mathcal T_j\), since \(X<7\), every odd nontrivial ideal has norm \(\ge7\), the dyadic valuations of \(b_z,b_w\) are even, and totally positive units are squares. For \(b_z=a+b\sqrt2,\ b_w=c+d\sqrt2\), the gcd of the lattice minors
\[
 q=\gcd(a^2-2b^2,c^2-2d^2,ad-bc,ac-2bd)
\]
gives \(Q(M_z,M_w)=q/2^{v_2(q)}\). The comparison inputs are \(F_r(z)\) from \(\mathtt{r22/spectral.py:move}\), \(U,V\) from AC3, and \(C\) from \(\mathtt{moduli.csv}\).
