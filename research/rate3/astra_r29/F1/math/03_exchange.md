[PROVED] In \(\mathrm{PU}(2)\) let
\[
 \mathcal W_t=\{W:t_{\min}(W)=t\},\qquad
 \mathcal W_{\le t}=\bigcup_{k=0}^t\mathcal W_k,\qquad
 \mathcal G=\{G_1R_zG_2:G_1,G_2\in\mathrm{PU}(2)\}.
\]
For \(T_e(C)=\{W:d_{\rm proj}(W,C)\le e\}\), put
\[
 U_t(e)=\sup_{C\in\mathcal G}\#(\mathcal W_t\cap T_e(C)),\qquad
 V_t(e)=\sup_{C\in\mathcal G}\#(\mathcal W_{\le t}\cap T_e(C)).
\]
For \(u,n\in\mathbb Z_{\ge0}\) and \(e>0\),
\[
 U_{u+n}(e)\le36\cdot2^u U_n(e),\qquad
 V_{u+n}(e)\le72\cdot2^u V_n(e).
 \tag{1}
\]

*Proof.* Write \(R_a(\theta)\) for the rotation about the coordinate axis \(a\in\{x,y,z\}\). For any Clifford \(B\),
\[
 BTB^{-1}=R_a(\pm\pi/4),\qquad
 R_a(-\pi/4)=R_a(\pi/4)R_a(-\pi/2),
 \qquad R_a(\pm\pi/2)\in\mathcal W_0 .
\]
Commuting Cliffords to the right gives
\[
 W=R_{a_1}(\pi/4)\cdots R_{a_u}(\pi/4)B,\qquad B\in\mathcal W_0 .
\]
In a minimal word \(a_i\ne a_{i+1}\), since \(R_{a_i}(\pi/4)^2\in\mathcal W_0\).
A projective Clifford is determined by the images of the Pauli matrices \(X,Z\), two perpendicular signed coordinate axes. Thus
\[
 \#\mathcal W_0\le 6\cdot4,\qquad
 \#\mathcal W_u\le24\cdot3\cdot 2^{u-1}\quad(u\ge1),\qquad
 \#\mathcal W_{\le u}\le72\cdot2^u .
\]
Cutting a minimal word at its \(u\)-th \(T\) gives minimal factors, since shortening either shortens their product. Hence
\[
 \mathcal W_{u+n}\subseteq\mathcal W_u\mathcal W_n,\qquad
 \mathcal W_{\le u+n}\subseteq\mathcal W_{\le u}\mathcal W_{\le n}.
\]
For \(A\in\mathrm{PU}(2)\), bi-invariance gives
\[
 A^{-1}T_e(G_1R_zG_2)=T_e((A^{-1}G_1)R_zG_2),\qquad (A^{-1}G_1)R_zG_2\in\mathcal G .
\]
Summing over the left factors gives (1). \(\square\)

[PROVED] For the processes of Theorem \(\mathrm{rate52}\), put \(L=\log_2(1/\varepsilon)\), \(K=Q-1\), and define \(\mathfrak R_{\rm all}\) by
\[
 \alpha\in\mathfrak R_{\rm all}\quad\Longleftrightarrow\quad
 \alpha>0,\quad \exists A_\alpha,L_\alpha<\infty\quad
 \forall L\ge L_\alpha,\ r\ge2,\ 1\le i<r:
 \quad \bar T_i\ge
 \alpha\big[(1-2\delta)m\log_2K-2mh_2(\delta)-S-mA_\alpha\big].
\]
Let \(a=2/5,\ 0<\tau<1/5,\ b=a-\tau,\ \beta=1+(1-b)/a=\tfrac52(1+\tau)\). Then
\[
 U_k(2^{-ak})\le2^{bk+o(k)}
 \quad\Longrightarrow\quad (0,\beta)\subseteq\mathfrak R_{\rm all},\qquad
 \beta(a-\tau/3)-1=\frac{\tau(1-5\tau)}6>0 .
 \tag{2}
\]

*Proof.* Monotonicity and \(b>0\) give
\[
 V_k(2^{-ak})\le\sum_{h=0}^k U_h(2^{-ah})\le 2^{bk+o(k)} .
\]
For \(t\ge0\) set \(J=2^{t/\beta}\), \(n=\lfloor(\log_2 J)/a\rfloor\), \(u=t-n\). Since \(\beta a=1+\tau\), \(0\le n\le t\) and \(J^{-1}\le2^{-an}\). By (1),
\[
 V_t(J^{-1})\ll 2^u V_n(2^{-an})
 \le 2^{t-(1-b)n+o(t)}
 =2^{t/\beta+o(t)} .
 \tag{3}
\]
Fix \(1<\alpha<\beta\), \(\lambda=1/\alpha\), \(k_*=\lceil\alpha\log_2K\rceil\). Since \(\varepsilon<\sin(\pi/(2Q))\le\pi/(2Q)\),
\[
 \log_2K\le L+\log_2(\pi/2),\qquad k_*\le\beta L\quad(L\ge L_\alpha).
\]
Thus for \(t\le k_*\), \(\varepsilon\le2^{-t/\beta}\). With the error term of (3), uniformly in \(L\),
\[
 Z_\lambda=\sum_{t=0}^{k_*}\max(1,V_t(\varepsilon))2^{-\lambda t}
 \le B_\alpha:=1+\sum_{t\ge0}2^{-(1/\alpha-1/\beta)t+o(t)}<\infty .
\]
The Gibbs lemma with \(A_\alpha=1+\log_2 B_\alpha\) yields, on any fixed tube alphabet with \(\#\operatorname{supp}A\le K\),
\[
 I(A;W)\le\lambda\,\mathbb E\, t_{\min}(W)+A_\alpha .
\]
For \(i<r\) let \(Z\) consist of the other shares and tape, \(M\) the restart snapshot after round \(i\), and \(A_j,W_j,E_j\) the share, committed unitary and success event at coordinate \(j\). By the conditional decoding and restart inequalities in the proof of Theorem \(\mathrm{rate52}\),
\[
 m[(1-\delta)\log_2K-h_2(\delta)]-S\le\sum_j I(A_j;W_j\mid M,Z),
 \qquad
 \operatorname{supp}(W_j\mid M,Z,E_j=1)\subseteq T_\varepsilon(C_j(M,Z))
\]
with \(C_j(M,Z)\in\mathcal G\) and \(m^{-1}\sum_j\Pr(E_j=0)\le\delta<1/2\). Conditioning on \(E_j\), applying Gibbs on success and \(I\le\log_2K\) on failure, and using concavity of \(h_2\) across contexts and coordinates, gives
\[
 \sum_j I(A_j;W_j\mid M,Z)
 \le\lambda\bar T_i+m[A_\alpha+h_2(\delta)+\delta\log_2K].
\]
Combining proves \(\alpha\in\mathfrak R_{\rm all}\). For \(0<\alpha\le1\), apply any \(1<\alpha'<\beta\) and \(\bar T_i\ge0\). \(\square\)

[PROVED] \(\displaystyle (0,4551/1808)\subseteq\mathfrak R_{\rm all},\qquad
 \sup\mathfrak R_{\rm all}\ge4551/1808.\)

*Proof.* The critical tube bound of \(\texttt{02\_tubes.md}\) and the Appendix E signed numerator representation give \(U_k(2^{-2k/5})\le2^{(2/5-31/4520)k+o(k)}\). Apply (2) with
\[
 \frac52\left(1+\frac{31}{4520}\right)=\frac{4551}{1808} .\qquad\square
\]

[CONDITIONAL: S4al] \(\displaystyle (0,81/32)\subseteq\mathfrak R_{\rm all},\qquad
 \sup\mathfrak R_{\rm all}\ge81/32.\)

*Proof.* The S4al bound in \(\texttt{02\_tubes.md}\) gives \(U_k(2^{-2k/5})\le2^{(2/5-1/80)k+o(k)}\). Apply (2) with
\[
 \frac52\left(1+\frac1{80}\right)=\frac{81}{32} .\qquad\square
\]
