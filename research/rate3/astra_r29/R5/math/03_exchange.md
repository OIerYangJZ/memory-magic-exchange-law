[PROVED] In \({\rm PU}(2)\), let \(\mathcal W_t=\{W:t_{\min}(W)=t\}\), \(\mathcal W_{\le t}=\bigcup_{h=0}^t\mathcal W_h\), and set
\[
 T_e(C)=\{W:\min_{V\in C}d_{\rm proj}(W,V)\le e\},\quad
 (U_t(e),V_t(e))=
 \left(\sup_{C\in\mathcal G}\#(\mathcal W_t\cap T_e(C)),
       \sup_{C\in\mathcal G}\#(\mathcal W_{\le t}\cap T_e(C))\right).
\]
For \(u,n\ge0\) integers,
\[
 \#\mathcal W_0=24,\quad \#\mathcal W_u=36\,2^u\ (u\ge1),\quad
 \#\mathcal W_{\le u}=72\,2^u-48,\qquad
 U_{u+n}(e)\le36\,2^u U_n(e),\quad V_{u+n}(e)\le72\,2^u V_n(e). \tag{X1}
\]

*Proof.* The adjoint action on \(X,Y,Z\) is faithful modulo phase, since a matrix commuting with \(X,Z\) is scalar. A Clifford is an orientation-preserving signed permutation, with at most \(6\cdot4\) choices for images of \(Z,X\). Quarter turns about \(z,x\) are \(S,HSH\) projectively, up to the choice of rotation sign. They move \(Z\) to all six signed axes, and the stabilizer contains the four quarter turns about \(Z\), giving 24. Write \(D_a=R_a(\pi/4)\). Transitivity on signed axes makes each \(D_a\) a Clifford conjugate of \(T\). Moving Cliffords to the right conjugates \(T\) to \(D_a^{\pm1}\). Use \(D_a^{-1}=D_a R_a(-\pi/2)\). A minimal word becomes \(D_{a_1}\cdots D_{a_u}B\) with \(B\) Clifford and no equal consecutive axes, since \(D_a^2\) is Clifford. This gives \(24\cdot3\cdot2^{u-1}\) as an upper bound.

For equality use \(s=\sqrt2\), \(A/(s)=\mathbb F_2\) and the adjoint rotation matrices. In \(\mathbb F_2^3\) let \(v_a\) be zero on axis \(a\) and one on both other axes. Then
\[
 s\,{\rm Ad}(D_a)\equiv v_a v_a^{\mathsf T}\pmod s,\qquad
 v_a^{\mathsf T}v_b=1\ (a\ne b).
\]
For the displayed word \(W\), \(s^u{\rm Ad}(W)\equiv v_{a_1}v_{a_u}^{\mathsf T}{\rm Ad}(B)\) is nonzero with exactly one zero row, \(a_1\). Any shorter word would give the zero matrix after the same scaling modulo \(s\). Thus the length is minimal. The zero row recovers \(a_1\), and left cancellation successively recovers all axes and \(B\). Summing the exact counts gives the ball formula.

Cut a minimal \(u+n\) word just after the \(u\)-th occurrence of \(T\). Either factor shortened would shorten the word. Empty end factors can be taken as the identity. For length \(h\le u+n\) cut after \(\min(h,u)\) occurrences. Consequently
\[
 \mathcal W_{u+n}\subset\mathcal W_u\mathcal W_n,\qquad
 \mathcal W_{\le u+n}\subset\mathcal W_{\le u}\mathcal W_{\le n}.
\]
For each left factor \(D\), unitary invariance of the operator norm before minimization over phases gives
\[
 D^{-1}T_e(G_1R_zG_2)=T_e((D^{-1}G_1)R_zG_2),\quad (D^{-1}G_1)R_zG_2\in\mathcal G .
\]
Summing the corresponding bounds for right factors, then taking the supremum, gives (X1). \(\square\)

[PROVED] Put \(a=2/5,\ 0<\tau<1/5,\ b=a-\tau,\ \beta=1+(1-b)/a=\tfrac52(1+\tau)\). Then
\[
 U_k(2^{-ak})\le 2^{bk+o(k)}
 \quad\Longrightarrow\quad V_t(2^{-t/\beta})\le 2^{t/\beta+o(t)},\qquad
 \beta(a-\tau/3)-1=\frac{\tau(1-5\tau)}6>0 . \tag{X2}
\]

*Proof.* Monotonicity gives \(V_n(2^{-an})\le\sum_{h=0}^n U_h(2^{-ah})\). For each \(\zeta>0\) the summands are \(\ll_\zeta 2^{(b+\zeta)h}\). Since \(b>0\) the cumulative bound is \(2^{bn+o(n)}\). Put \(J=2^{t/\beta},\ n=\lfloor t/(a\beta)\rfloor,\ u=t-n\). \(a\beta=1+\tau>1,\ J^{-1}\le2^{-an}\). Using (X1),
\[
 V_t(J^{-1})\le72\,2^u V_n(2^{-an})
 \le 2^{t-(1-b)n+o(t)},\quad
 t-(1-b)n=\tfrac t\beta+(1-b)\{t/(a\beta)\}.
\]
The radius, the error term and the finite-depth constants are uniform in the coset. Finally \((1+\tau)(1-5\tau/6)-1=\tau(1-5\tau)/6\). \(\square\)

[PROVED] For the processes of \(\mathrm{rate52}\), write \(L=\log_2(1/\varepsilon),\ K_0=Q-1,\ m\) for the number of coordinates, \(r\) for the number of rounds and \(S\) for the snapshot charge. Define
\[
 \begin{split}
 D_\delta&=(1-2\delta)m\log_2 K_0-2m h_2(\delta)-S,\\
 \mathfrak R_{\rm all}
 &=\{\alpha>0:\exists A_\alpha,L_\alpha<\infty,\ 
 \forall L\ge L_\alpha,\ \forall r\ge2,\ \forall\,1\le i<r,\ 
 \bar T_i\ge\alpha(D_\delta-mA_\alpha)
 \ \text{for every admissible process}\}.
 \end{split}
\]
The shell hypothesis of (X2) implies \((0,\beta)\subseteq\mathfrak R_{\rm all}\).

*Proof.* Fix \(1<\alpha<\beta,\ \lambda=1/\alpha,\ k_*=\lceil\alpha\log_2 K_0\rceil\). Since \(\varepsilon<\sin(\pi/(2Q))\le\pi/(2Q)\), \(\log_2 K_0\le L+\log_2(\pi/2)\). Thus \(k_*\le\beta L\) for \(L\ge L_\alpha\). For \(t\le k_*\),
\[
 n(t)=\max(1,V_t(\varepsilon))\le \max(1,V_t(2^{-t/\beta}))\le2^{t/\beta+\rho(t)},\quad \rho(t)=o(t).
\]
Enlarge \(\rho\) at finitely many indices if necessary. In the notation of the proof of \(\mathrm{rate52}\), the two substitutions into the same truncated Gibbs inequality are
\[
 \begin{array}{c|c|c}
 &a_0=8/5+\mu,\ T=8/5-4\mu/11,\ \alpha_0=4/a_0 &1<\alpha<\beta\\ \hline
 \text{profile range}& t\le4(L+2)/a_0 & t\le\beta L\\
 \text{cutoff}&\lceil\alpha_0\log_2K_0\rceil&\lceil\alpha\log_2 K_0\rceil\\
 t^{-1}\log_2 n(t)\ \text{upper exponent}&T/4&1/\beta\\
 \text{Gibbs parameter}&1/\alpha_0&1/\alpha\\
 \text{summability gap}&15\mu/44&1/\alpha-1/\beta .
 \end{array}
\]
In particular \(1\le Z_\lambda=\sum_{t=0}^{k_*}n(t)2^{-\lambda t}\le B_\alpha=\sum_{t\ge0}2^{-(\lambda-1/\beta)t+\rho(t)}<\infty\).

For a fixed tube alphabet and \(|\operatorname{supp}A_0|\le K_0\), put \(t=t_{\min}(W)\), \(D={\bf1}_{t>k_*}\), \(q=\Pr(D=1)\). On \(D=0\), nonnegative relative entropy against weights proportional to \(2^{-\lambda t}\) gives
\[
 H(W\mid D=0)\le\lambda\mathbb E[t\mid D=0]+\log_2 Z_\lambda ,
\]
since each cost shell is bounded by its cumulative count \(n(t)\). On \(D=1\), \(I(A_0;W\mid D=1)\le\log_2 K_0\le\lambda k_*\). Using \(H(D)\le1\) and nonnegative costs gives
\[
 I(A_0;W)\le\lambda\mathbb E t + A_\alpha,\qquad A_\alpha=1+\log_2 B_\alpha . \tag{X3}
\]
Zero-probability conditional terms have weight zero.

Fix \(i<r\). Let \(A=a^{(i)}\), \(Z=(a^{(<i)},a^{(>i)},\rho_{\rm tape})\) and \(M\) be the snapshot just after \(i\). Given \(Z\), \(c=\sum_{s\ne i}a^{(s)}\) is fixed and \(A\) is uniform on \([K_0]^m-c\bmod Q\), where \([K_0]=\{0,\ldots,K_0-1\}\). Indeed the joint mass of the first \(r-1\) shares and \(x\) is \(Q^{-m(r-1)}K_0^{-m}{\bf1}_{x\in[K_0]^m}\) with the final share determined. The tape is independent. In particular \(H(A_j\mid Z)=\log_2 K_0\) and the \(A_j\) are conditionally independent given \(Z\).

For coordinate \(j\), write the final product \(P_jW_jD_j\), with \(W_j\) the projective round-\(i\) segment. The prefix \(P_j=P_j(a^{(<i)},\rho_{\rm tape})\) is fixed by \(Z\). Restart makes the suffix \(D_j=D_j(M,a^{(>i)})\) fixed by \(M,Z\). On coordinate success \(E_j\),
\[
 d_{\rm proj}(P_jW_jD_j,R_z(2\pi(A_j+c_j)/Q))\le\varepsilon
 \quad\Longrightarrow\quad
 W_j\in T_\varepsilon(C_j(M,Z)),\quad C_j(M,Z)=P_j^{-1}R_zD_j^{-1}\in\mathcal G . \tag{X4}
\]
Both factors in (X4) may vary with the context. Given the context the radius is exactly \(\varepsilon\). The conditional projective shell counts are bounded by \(U_t(\varepsilon)\), and the cumulative alphabet in (X3) by \(V_t(\varepsilon)\).

Given \(W_j,M,Z\), nearest-grid decoding of \(P_jW_jD_j\) recovers \(A_j\) on \(E_j\), since the grid separation is \(2\sin(\pi/(2Q))>2\varepsilon\). Splitting the conditional entropy at the decoding-error indicator gives \(H(A_j\mid W_j,M,Z)\le h_2(\delta)+\delta\log_2 K_0\) (error probability \(\le\delta<1/2\)). Conditional independence gives
\[
 \sum_j I(A_j;M\mid Z)\le\sum_j I(A_j;M\mid Z,A_{<j})
 =I(A;M\mid Z)\le H(M)\le S .
\]
The last inequality follows from prefix-free serialization, \(\sum_M2^{-|M|}\le1\), and \(\mathbb E|M|\le S\). The chain rule now gives
\[
 m[(1-\delta)\log_2 K_0-h_2(\delta)]-S\le\sum_j I(A_j;W_j\mid M,Z). \tag{X5}
\]
At a fixed context \((s,z)\) let \(d_j=\Pr(E_j^c\mid s,z)\). On \(E_j\) apply (X3),(X4), since \(A_j\) still has at most \(K_0\) possible values. On \(E_j^c\) use \(\log_2 K_0\). Hence
\[
 I(A_j;W_j\mid s,z)\le h_2(d_j)+d_j\log_2K_0+A_\alpha
 +\lambda\,\mathbb E[t_{\min}(W_j)\mid s,z] .
\]
Here \((1-d_j)\mathbb E[t_{\min}\mid E_j,s,z]\le\mathbb E[t_{\min}\mid s,z]\). The mean of the \(d_j\) over coordinates and contexts is at most \(\delta\). Concavity of \(h_2\) and monotonicity on \([0,1/2]\) bound the mean conditional entropy term by \(h_2(\delta)\). The emitted \(T\) records satisfy \(\sum_jt_{\min}(W_j)\le T_i\) pathwise. Therefore (X5) gives
\[
 \bar T_i\ge\alpha[(1-2\delta)m\log_2K_0-2m h_2(\delta)-S-m A_\alpha]. \tag{X6}
\]
All constants are independent of \(i,r,m,Q,M,Z\). For \(0<\alpha\le1\) use any \(1<\alpha'<\beta\) when the corresponding bracket is nonnegative, and \(\bar T_i\ge0\) otherwise. \(\square\)
