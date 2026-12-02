[PROVED] **D2.S1.** For even \(j\ge2\), in the orthonormal cosine basis \(m=0,4,\ldots,4\lfloor j/4\rfloor\) of B1, let
\[
 e=(1,0,\ldots,0)^\top,\quad P=(I+2R)/3,\quad
 D_{mm}=(-1)^{m/4},\quad A=3PDP|_{\mathrm{ran}\,P}.
\]
Writing \(U_s^{\mathrm{Ch}}(\cos\theta)=\sin((s+1)\theta)/\sin\theta\), put
\[
 v_{-1}=0,\quad v_s=U_s^{\mathrm{Ch}}(A/\sqrt8)Pe,\qquad
 q_{j,s}=\langle Pe,v_s\rangle,\qquad
 U_t(J)=\frac1J\sum_{1\le l\le J/2}(4l+1)q_{2l,t}^2.
\]
Indeed the unprojected evaluation vector at \(\hat z\) is \(\sqrt{2j+1}\,e\); apply B1.

[PROVED] **D2.S1a.** For \(\sigma\in\{-1,1\}\), \(Y_\sigma=(I+\sigma D)/2\), let \(w_s^\sigma=Y_\sigma v_s\). On \(\mathrm{ran}\,Y_\sigma\),
\[
 w_{-1}^\sigma=0,\quad w_0^\sigma=Y_\sigma Pe,\qquad
 w_{s+1}^\sigma=\frac{\sigma}{\sqrt2}\big(4Y_\sigma R Y_\sigma-I\big)w_s^\sigma-w_{s-1}^\sigma .
\]
For \(v=Pv\),
\[
 Y_\sigma A v=3\sigma Y_\sigma P(2Y_\sigma-I)v
 =3\sigma(2Y_\sigma P Y_\sigma-I)Y_\sigma v.
\]
The Chebyshev product identities give
\[
 q_{j,2s}=\sum_\sigma\big(\|w_s^\sigma\|^2-\|w_{s-1}^\sigma\|^2\big),\qquad
 q_{j,2s+1}=\sum_\sigma \langle w_s^\sigma,w_{s+1}^\sigma-w_{s-1}^\sigma\rangle .
\]

[PROVED] **D2.S1b.** Let \(b_a=4^{-a}\binom{2a}{a}\), \(e_m=\sqrt{(j+m)(j-m+1)}\), \(c_0=1\), \(c_m=\sqrt2\ (m>0)\).
In column \(k\in4\mathbb N_0\), for the normalized, uncompressed quarter-turn entries \(u_m=d^j_{mk}(\pi/2)\) in the signs of B1,
\[
 u_0=(-1)^{j/2}\sqrt{b_{(j+k)/2}b_{(j-k)/2}},\quad
 u_1=k u_0/e_1,\quad
 e_m u_{m-1}+e_{m+1}u_{m+1}=2ku_m,\quad R_{mk}=c_mc_k u_m\quad(4\mid m).
\]
Indeed the associated Legendre formula at zero gives
\[
 P_j^k(0)=(-1)^{(j+k)/2}\frac{(j+k)!}{2^j((j+k)/2)!((j-k)/2)!},\qquad
 d^j_{0k}(\pi/2)=\sqrt{\frac{(j-k)!}{(j+k)!}}P_j^k(0).
\]
Then \(u_{-1}=u_1\) by B1. Quarter-turn transpose symmetry gives \(R_{km}=R_{mk}\) on these orders.

[NUMERICAL] **D2.S1c.**
\[
\mathcal B=\{k_0,k_0+8,\ldots,k_0+8(l-1)\},\quad l\le32,\qquad\begin{array}{c|c}
 \max_{k\in\mathcal B}k\le 0.70j & u_0,u_1\longrightarrow u_m\quad (m\le k)\\
 \max_{k\in\mathcal B}k>0.70j & (\widetilde u_{j+1},\widetilde u_j)=(0,1),\quad
 u_m=u_0\widetilde u_m/\widetilde u_0 \\
 \text{downward rescaling} & (\widetilde u_{m+1},\widetilde u_m)\mapsto
 2^{-400}(\widetilde u_{m+1},\widetilde u_m)\quad (|\widetilde u_m|>2^{400})\text{ at block boundaries}\\
 \text{block scale factor} & 2^{-400d}\mathbf 1_{0\le d\le2},\quad d=\#\{\text{subsequent rescalings}\}
\end{array}
\]
\[
 q_{j,t}^{\mathrm{axes}}=\frac{1}{6\sqrt{2^t}}\sum_{v\in D_t}P_j(|v_z|),\quad 0\le t\le6;\qquad
 q_{j,t}^{\mathrm{cache}}=\sum_b F_{0b}^2 U_t^{\mathrm{Ch}}(\lambda_b/\sqrt8),\quad F_{0b}=\langle e,F_{j,b}\rangle .
\]

[PROVED] **D2.S2.** For \(v_0=Pe\), \(v_{-1}=0\),
\[
 v_{t+1}=(I+2R)D v_t/\sqrt2-v_{t-1},\qquad q_{j,t}=(v_t)_0.
\]
Indeed \(Pv_t=v_t\) and \((I+2R)Dv_t=Av_t\).

[NUMERICAL] **D2.S3.** In \(\texttt{spectral\_checks.csv}\), let \(A_{j,t}=q_{j,t}^{\rm axes}\), \(C_{j,t}=q_{j,t}^{\rm cache}\) as in D2.S1c, and \(G_{j,t}=(v_t)_0\) from D2.S2 with every Wigner column evaluated downward. For any array \(H\) write \(\mathcal E_{J,t}(H)=J^{-1}\sum_{2\mid j,\,2\le j\le J}(2j+1)H_{j,t}^2\). The row indices and the two value columns are
\[
\begin{array}{c|c|c|cc}
\texttt{method}&\texttt{j}&\texttt{t}&\texttt{recurrence}&\texttt{independent}\\\hline
\texttt{axes}&j&t&q_{j,t}&A_{j,t}\\
\texttt{axes\_max}&\arg\max_{2\mid j,\,2\le j\le65536}|q_{j,t}-A_{j,t}|&t&q_{j,t}&A_{j,t}\\
\texttt{cache}&j&t&q_{j,t}&C_{j,t}\\
\texttt{full\_matrix}&j&t&q_{j,t}&G_{j,t}\\
\texttt{cache\_energy}&J&t&\mathcal E_{J,t}(q)&\mathcal E_{J,t}(C)\\
\texttt{direct\_energy}&32768&45&\mathcal E_{32768,45}(q)&\mathcal E_{32768,45}(G)\\
\texttt{direct\_degree\_max}&\arg\max_{2\mid j,\,2\le j\le32768}|q_{j,45}-G_{j,45}|&45&q_{j,45}&G_{j,45}
\end{array}
\]
Both matrix recurrences use the quarter-turn recurrence and \(u_0\) of D2.S1b.
