[PROVED] In \(G=S^3/\{\pm1\}\), put \(H=[\exp(\mathbb R k)]\), \(\mathcal G=\{G_1HG_2\}\), \(p_v([q])=qv\bar q\), \(C_{v,x}=p_v^{-1}(x)\), \(v,x\in S^2\). With \(T_r\) the closed projective metric tube and \(B\) a closed geodesic ball on \(S^2\),
\[
 \mathcal G=\{C_{v,x}\}=\{[S^3\cap\Pi]\},\quad
 T_r(C_{v,x})=p_v^{-1}B(x,4\arcsin(r/2)),\quad m(r)=\mu(T_r(C))=r^2(1-r^2/4),
\]
\[
 {\rm cov}(r,s;C)\asymp (r/s)^2,\qquad 0<s\le r\le\sqrt2.           \tag{1}
\]

\(\mathit{Proof.}\) The centralizer of \(k\) consists of \(\cos t+k\sin t\). Lifts \(g_1,g_2\) give \(v=\bar g_2kg_2,\ x=g_1k\bar g_1\), independently arbitrary. An orthonormal pair \(z,z'\) spans the circle \(z\exp(t\bar z z')\), with \(\bar z z'\) imaginary unit. For \(y=p_v([q])\), the least angle of a rotation carrying \(y\) to \(x\) is \(\phi=\angle(y,x)\), since each rotation of angle \(\theta\in[0,\pi]\) moves a vector by at most \(\theta\), and rotation about a perpendicular axis attains \(\phi\). Quaternion distance to its translate is \(2\sin(\theta/4)\). Inverting gives the tube formula. Haar pushes forward to rotation-invariant probability. The geodesic cap fraction is \(\sin^2(\min(\pi,\beta)/2)\), giving \(m(r)\) above and \(m(r)=1\) beyond \(\sqrt2\). Any cover has at least \(m(r)/m(s)\) members. With \(\beta(h)=4\arcsin(h/2)\), a maximal \(\beta(s)\)-separated subset of \(B(x,\beta(r))\) covers at radius \(\beta(s)\). The disjoint open half-balls lie in \(B(x,\beta(r)+\beta(s)/2)\), so their number is \(O((r/s)^2)\). Pull back using the same \(v\). \(\square\)

[CONDITIONAL: F1] F1.03(1) gives \(U_{u+n}(r)\le36\,2^uU_n(r)\), \(V_{u+n}(r)\le72\,2^uV_n(r)\), where \(V_n\) counts all costs through \(n\) in a common tube.

[PROVED] For \(\mathcal W_n=\{W:k(W)=t_{\min}(W)=n\}\) define
\[
 U_n(r)=\sup_{C\in\mathcal G}|\mathcal W_n\cap T_r(C)|,\qquad
 V_n(r)=\sup_{C\in\mathcal G}|\mathcal W_{\le n}\cap T_r(C)|.
\]
For \(u,n\in\mathbb N_0\),
\[
 U_{u+n}(r)\le36\,2^uU_n(r),\qquad V_{u+n}(r)\le72\,2^uV_n(r).     \tag{2}
\]

\(\mathit{Proof.}\) A projective Clifford has at most \(6\cdot4\) choices of signed images of \(X,Z\), which determine it. Commute the Cliffords to the right using \(R_i(-\pi/4)=R_i(\pi/4)R_i(-\pi/2)\). The rotations \(A_i=R_i(\pi/4)\) in a minimal expression have adjacent distinct axes, since \(A_i^2\) is Clifford. Thus \(\#\mathcal W_u\le24\cdot3\cdot2^{u-1}\) for \(u\ge1\), and \(\#\mathcal W_{\le u}\le72\,2^u\). Cutting after \(u\) costly gates gives two minimal factors (a shorter one shortens their product). At cost \(h\le n+u\) cut after \(\min(u,h)\). For each left factor \(D\) the suffix belongs to \(T_r(D^{-1}C)\), giving (2) upon summation. \(\square\)

[CONDITIONAL: F4] For the fixed-source cap profile of F4.05(1), the scalar functional is \(\Lambda=\inf_c\ell_c\) as in (3) below.

[PROVED] Let \(I\ne\varnothing,\ I\subset(0,1)\), \(0\le f(c)\le1\), \(U_n(2^{-cn})\le2^{nf(c)+o_c(n)}\) for each fixed \(c\in I\). For \(a\ge0\) put
\[
 H_c(a)=\min_{0\le u\le1}(1-u+uf(c)+2(cu-a)_+),\quad
 \ell_c=\begin{cases} f(c)&f(c)\ge c,\\
 \min\big(c/(1+c-f(c)),(f(c)+2c)/3\big)& f(c)<c .
 \end{cases}
\]
Then uniformly in \(L\ge0\), for fixed \(c\),
\[
 \log_2\max(1,V_n(2^{-L}))\le n H_c(L/n)+o_c(n)+O(1),\qquad
 \sup_{a>0}\min(a,\inf_c H_c(a))=\inf_c\ell_c=:\Lambda .           \tag{3}
\]

\(\mathit{Proof.}\) Nesting gives \(V_j(2^{-cj})\le\sum_{h\le j}U_h(2^{-ch})\le 2^{jf(c)+o_c(j)}\), including \(f(c)=0\). Equations (1),(2) bound the logarithm by \(n-j+jf(c)+2(cj-L)_++o_c(j)+O(1)\). Rounding \(un\) to an integer gives an error which is bounded independently of \(L\) and \(\max_{j\le n}|o_c(j)|=o_c(n)\). Minimization at an endpoint or at the kink gives
\[
 H_c(a)=\min\{1-(1-f(c))\min(1,a/c),\ f(c)+2(c-a)_+\}.
\]
It is continuous, nonincreasing, and equals \(a\) exactly at \(\ell_c\), by solving the two linear equations below \(c\) and the constant equation above \(c\). For \(a<\Lambda\), each \(H_c(a)\ge\ell_c\ge\Lambda\). For \(a>\Lambda\), choose \(\ell_{c_j}\to\Lambda\) with \(\ell_{c_j}<a\), giving \(H_{c_j}(a)\le\ell_{c_j}\). At \(a=\Lambda\) the minimum is \(\le\Lambda\), and at \(\Lambda=0\) nonnegativity suffices. \(\square\)

[PROVED] In the canonical-sharing distribution of Theorem \({\rm rate52}\) let \(Q\ge3,\ K_0=Q-1,\ \varepsilon=2^{-L}<\sin(\pi/(2Q)),\ 0\le\delta<1/2\), and put
\[
 B=(1-2\delta)m\log_2K_0-2mh_2(\delta)-S .
\]
For any \(0<\alpha<1/\Lambda\), with \(1/0=\infty\), there are \(A_\alpha,L_\alpha<\infty\) such that
\[
 L\ge L_\alpha,\quad r\ge2,\quad 1\le i<r:\qquad
 \bar T_i\ge\alpha(B-mA_\alpha),\qquad
 \bar T_{\rm pre}\ge(r-1)\alpha(B-mA_\alpha).                       \tag{4}
\]
If \(U_n(2^{-cn})\le2^{cn+o(n)}\) for one fixed \(c\in(0,1)\), then (4) holds for \(\alpha<1/c\) and at \(\alpha=1/c\) with \(A_\alpha=o(L)\).

\(\mathit{Proof.}\) Take \(\ell_c<\lambda'<\lambda=1/\alpha\) and \(n_*=\lceil\log_2K_0/\lambda\rceil\). Since \(\log_2K_0\le L+\log_2(\pi/2)\), \(n_*\le L/\lambda'\) eventually. For \(1\le n\le n_*\), \(H_c(L/n)\le\ell_c\), so
\[
 Z=\sum_{n=0}^{n_*}\max(1,V_n(\varepsilon))2^{-\lambda n}
 \ll 1+\sum_{n\ge1}2^{-(\lambda-\ell_c)n+o_c(n)}=O_\alpha(1).
\]
For \(|{\rm supp}\,D|\le K_0\) and \(W\) in one fixed tube, split on \(k(W)>n_*\). On this event the information is \(\le\log_2K_0\le\lambda n_*\). On its complement relative entropy against weights proportional to \(2^{-\lambda k(w)}\) gives conditional entropy \(\le\lambda\mathbb E[k(W)\mid k(W)\le n_*]+\log_2 Z\). The indicator costs at most one bit. Hence \(I(D;W)\le\lambda\mathbb E k(W)+1+\log_2 Z\) for every \(\lambda>0\). At \(\lambda=c=f(c)\), \(cn\le L+O(1)\) through \(n_*\), and (1) and nesting give \(\log_2 Z\le O(1)+\log_2(n_*+1)+\max_{n\le n_*}|o_c(n)|=o(L)\).

Fix \(i<r\). Let \(A\) be its share vector, \(Z'\) the other shares and random tape, \(M\) the snapshot after \(i\). Given any aggregate, each other-share tuple has probability \(Q^{-m(r-1)}\). Hence conditional on \(Z'\), \(A\) is uniform on a translate of \(\{0,\ldots,K_0-1\}^m\) and its coordinates are independent. For coordinate \(j\) the prefix \(X_j\) is fixed by past shares and tape. Restart fixes the suffix \(Y_j\) given \(M\) and future shares. If the chronological product is \(Y_jW_jX_j\), success \(E_j\) forces \(W_j\in T_\varepsilon(Y_j^{-1}HX_j^{-1})\). Nearest-grid decoding and subtraction determine \(A_j\) there, since the minimum grid separation is \(2\sin(\pi/(2Q))>2\varepsilon\).

Writing \(d_j=\Pr(E_j^c)\le\delta\), the conditional entropy after \(M,Z',W_j\) is \(\le h_2(d_j)+d_j\log_2 K_0\) by adjoining the indicator. Conditional independence and the prefix-free snapshot give \(\sum_j I(A_j;M\mid Z')\le I(A;M\mid Z')\le H(M)\le S\). Thus
\[
 m[(1-\delta)\log_2K_0-h_2(\delta)]-S
 \le\sum_j I(A_j;W_j\mid M,Z') .
\]
Within each context adjoin \(E_j\) again. On success apply the single-tube bound, on failure the bound \(\log_2K_0\). Concavity of \(h_2\), nonnegativity of cost, and \(\sum_j\mathbb E k(W_j)\le\bar T_i\) bound the sum by \(\lambda\bar T_i+m(1+\log_2 Z+h_2(\delta)+\delta\log_2K_0)\). Rearranging and summing over \(i<r\) proves (4), including the uniform endpoint error. \(\square\)
