[PROVED] \(G=\mathrm{PU}(2)=S^3/\{\pm1\}\), \(H=\{[\cos\theta+k\sin\theta]:\theta\in\mathbb R\}\), \(\mathcal G=\{G_1HG_2:G_1,G_2\in G\}\),
\[
 T_e(C)=\{W:d_{\rm proj}(W,C)\le e\},\qquad
 \operatorname{cov}(r,s;C)=\min\big\{m:T_r(C)\subseteq\textstyle\bigcup_{i=1}^m T_s(C_i),\ C_i\in\mathcal G\big\}.
\]
For \(0<s\le r\le\sqrt2\), uniformly in \(C\in\mathcal G\),
\[
 \operatorname{cov}(r,s;C)\asymp (r/s)^2.                                      \tag{1}
\]

*Proof.* For \(v,x\in S^2\subset\operatorname{Im}\mathbb H\), put \(p_v([q])=qv\bar q\), \(C_{v,x}=p_v^{-1}(x)\). For unit lifts \(g_i\) of \(G_i\),
\[
 G_1HG_2=C_{v,x},\qquad v=\bar g_2 k g_2,\qquad x=g_1 k\bar g_1,
\]
since the unit centralizer of \(k\) is \(S^3\cap\operatorname{span}(1,k)\). Every \(v,x\) occurs by quaternion rotations. Conversely for an orthonormal basis \(z,z'\) of a real two-plane, \(v=\bar z z'\) is unit imaginary and its great circle is \(z\exp(\mathbb R v)\).

Put \(y=p_v([q])\), \(\phi=\angle(y,x)\in[0,\pi]\). For \([h]\in G\), the principal rotation angle of \(h\) is \(\theta=2\arccos|\operatorname{Re} h|\), and \(d_{\rm proj}([q],[hq])=\sqrt{2-2|\operatorname{Re} h|}=2\sin(\theta/4)\). If \(hy\bar h=x\) then \(\theta\ge\phi\), with equality for a rotation in the \(y,x\) plane (any perpendicular axis for \(x=-y\)). Thus with geodesic balls on \(S^2\),
\[
 d_{\rm proj}([q],C_{v,x})=2\sin(\phi/4),\qquad T_e(C_{v,x})=p_v^{-1}B(x,\beta(e)),\qquad
 \beta(e)=4\arcsin(e/2)\asymp e\quad(0\le e\le\sqrt2).
\]
A maximal \(\beta(s)\)-separated subset of \(B(x,\beta(r))\) covers it at radius \(\beta(s)\). Its disjoint open balls of radius \(\beta(s)/2\) lie in \(B(x,\beta(r)+\beta(s)/2)\). The area fraction of a ball of radius \(b\) is \(\sin^2(\min(b,\pi)/2)\), giving \(O((r/s)^2)\) centers. Pull back with \(p_v\). For normalized Haar measure \(\mu\) on \(G\), \((p_v)_*\mu\) is rotation invariant, whence
\[
 \mu(T_e(C))=\sin^2(\beta(e)/2)=e^2(1-e^2/4).
\]
Subadditivity gives the lower bound in (1), including covers using different \(v\). \(\square\)

[PROVED] For projective Clifford+\(T\) unitaries let \(k(W)=t_{\min}(W)\),
\[
 \mathcal W_n=\{W:k(W)=n\},\qquad
 U_n(e)=\sup_{C\in\mathcal G}\#(T_e(C)\cap\mathcal W_n),\qquad
 V_n(e)=\sup_{C\in\mathcal G}\#(T_e(C)\cap\textstyle\bigcup_{j\le n}\mathcal W_j).
\]
For \(u,n\ge0\) integers and \(e>0\),
\[
 U_{u+n}(e)\le36\cdot2^uU_n(e),\qquad V_{u+n}(e)\le72\cdot2^u V_n(e).            \tag{2}
\]

*Proof.* A Clifford permutes signed Pauli axes, and the images of the \(X,Z\) axes determine it projectively, giving at most \(6\cdot4=24\) Cliffords. Commuting them to the right in a minimal word gives \(R_{a_1}(\pi/4)\cdots R_{a_u}(\pi/4)B\), \(a_i\in\{x,y,z\}\), \(B\) Clifford: conjugation sends \(T\) to \(R_a(\pm\pi/4)\), and \(R_a(-\pi/4)=R_a(\pi/4)R_a(-\pi/2)\). Consecutive axes differ since \(R_a(\pi/4)^2\) is Clifford. Thus \(\#\mathcal W_u\le36\cdot2^u\), including \(u=0\), and \(\sum_{j\le u}\#\mathcal W_j\le72\cdot2^u\). Cutting a minimal word after \(u\) gates of cost one yields factors of minimum costs \(u,n\) when its cost is \(u+n\). Cutting a word of cost \(h\le u+n\) after \(\min(u,h)\) such gates yields costs \(\le u,\le n\). For each first factor \(D\),
\[
 D^{-1}T_e(G_1HG_2)=T_e((D^{-1}G_1)HG_2).
\]
Summing the second-factor counts proves (2). \(\square\)

[PROVED] Let \(\varnothing\ne I\subset(0,1)\), \(f:I\to[0,1]\). Suppose for each fixed \(c\in I\) that
\[
 U_n(2^{-cn})\le 2^{nf(c)+o_c(n)}.                                                \tag{3}
\]
Define, for \(a>0\),
\[
 H_c(a)=\min_{0\le u\le1}\{1-u+uf(c)+2(cu-a)_+\},\qquad
 \ell_c=
 \begin{cases}
 f(c),& f(c)\ge c,\\
 \min\{c/(1+c-f(c)),\ (f(c)+2c)/3\},& f(c)<c.
 \end{cases}
\]
Then, for \(L\ge0\), \(n\ge1\), and each fixed \(c\in I\),
\[
 \log_2\max\{1,V_n(2^{-L})\}\le nH_c(L/n)+o_c(n)+O(1),\qquad
 \sup_{a>0}\min\{a,\inf_{c\in I} H_c(a)\}=\inf_{c\in I}\ell_c=: \Lambda,           \tag{4}
\]
with \(H_c(0)\) defined by continuity. In the model and distribution of Theorem \(\mathrm{rate52}\), put \(K_0=Q-1\), \(\varepsilon=2^{-L}<\sin(\pi/(2Q))\), and
\[
 B=(1-2\delta)m\log_2 K_0-2m h_2(\delta)-S .
\]
For each \(0<\alpha<1/\Lambda\) (\(1/0=\infty\)) there are \(A_\alpha,L_\alpha<\infty\) such that
\[
 L\ge L_\alpha,\quad r\ge2,\quad 1\le i<r
 \quad\Longrightarrow\quad \bar T_i\ge\alpha(B-mA_\alpha),
 \qquad \bar T_{\rm pre}\ge (r-1)\alpha(B-m A_\alpha).                             \tag{5}
\]

*Proof.* Since \(2^{-cj}\le 2^{-ch}\) for \(h\le j\), (3) gives
\[
 V_j(2^{-cj})\le\sum_{h=0}^jU_h(2^{-ch})\le 2^{jf(c)+o_c(j)}.
\]
For \(0\le j\le n\), (2) and (1) give
\[
 \log_2\max\{1,V_n(2^{-L})\}\le n-j+jf(c)+2(cj-L)_++o_c(j)+O(1).
\]
Use \(j=un+O(1)\) for a minimizer, and \(\max_{j\le n}|o_c(j)|=o_c(n)\). The slope changes only at \(u=a/c\), so
\[
 H_c(a)=\min\{1-(1-f(c))\min(1,a/c),\ f(c)+2(c-a)_+\}.
\]
It is continuous and nonincreasing. Above \(a=c\) it equals \(f(c)\), and below \(c\) the two affine candidates meet the diagonal at \(c/(1+c-f(c))\) and \((f(c)+2c)/3\). Hence \(H_c(\ell_c)=\ell_c\). If \(a<\Lambda\), then \(H_c(a)\ge\ell_c\ge\Lambda\) for all \(c\). If \(a>\Lambda\), choose \(c_j\) with \(\ell_{c_j}\to\Lambda\) and \(\ell_{c_j}<a\), giving \(\inf_cH_c(a)\le\Lambda\). Together with nonnegativity these give (4), including \(\Lambda=0\).

Choose \(c\) with \(\ell_c<\lambda=1/\alpha\), choose \(\ell_c<\lambda'<\lambda\), and put \(n_*=\lceil\alpha\log_2 K_0\rceil\). The grid condition implies \(\log_2K_0\le L+\log_2(\pi/2)\), hence \(n_*\le L/\lambda'\) for large \(L\). For \(1\le n\le n_*\), \(H_c(L/n)\le H_c(\ell_c)=\ell_c\). Consequently, uniformly in \(L\),
\[
 Z=\sum_{0\le n\le n_*}\max\{1,V_n(\varepsilon)\}2^{-\lambda n}
 \ll 1+\sum_{n\ge1}2^{-(\lambda-\ell_c)n+o_c(n)}=O_\alpha(1).
\]
If \(|\operatorname{supp}A|\le K_0\) and \(\operatorname{supp}W\subseteq T_\varepsilon(C)\), split on \(k(W)>n_*\). On that branch \(I\le\log_2K_0\le\lambda n_*\); on its complement the entropy is at most \(\lambda\mathbb E[k(W)\mid k(W)\le n_*]+\log_2 Z\) by relative entropy against weights proportional to \(2^{-\lambda k(W)}\). The branch indicator costs at most one bit. Thus
\[
 I(A;W)\le\lambda\mathbb E k(W)+ A_\alpha,\qquad A_\alpha=1+\log_2\sup_{L\ge L_\alpha}Z .
\]

Fix \(i<r\), let \(A\) be the round-\(i\) share vector, \(Z'\) the other shares and random tape, \(M\) the restart snapshot, and \(W_j\) the round-\(i\) projective segment on coordinate \(j\). Given \(Z'\), \(A\) is uniform on a translate of the product alphabet of size \(K_0^m\): each tuple of other shares has probability \(Q^{-m(r-1)}\) given any aggregate, by canonical sharing. Given \((M,Z')\), the past words \(X_j\) are fixed by the past shares and tape, the future words \(Y_j\) by the snapshot, future shares and tape. With chronological composition \(Y_j W_j X_j\), coordinate success \(E_j\) implies
\[
 W_j\in T_\varepsilon(Y_j^{-1}HX_j^{-1}).
\]
On \(E_j\), nearest-grid decoding of \(Y_jW_jX_j\) and subtraction of the other shares recover \(A_j\), by grid separation. Put \(d_j=\Pr(E_j^c)\le\delta<1/2\); adjoining \(\mathbf1_{E_j}\) bounds \(H(A_j\mid M,Z',W_j)\le h_2(d_j)+d_j\log_2 K_0\). Conditional independence of the \(A_j\) gives \(\sum_jI(A_j;M\mid Z')\le I(A;M\mid Z')\le S\) by the snapshot entropy bound. Hence
\[
 m[(1-\delta)\log_2K_0-h_2(\delta)]-S
 \le\sum_{j=1}^m I(A_j;W_j\mid M,Z').
\]
On \(E_j\) in a fixed context \((M,Z')\), apply the single-tube information inequality; on failure use \(I\le\log_2K_0\). Concavity gives \(\mathbb E h_2(\Pr(E_j^c\mid M,Z'))\le h_2(d_j)\), whence
\[
 I(A_j;W_j\mid M,Z')\le \lambda\mathbb E k(W_j)+A_\alpha+h_2(d_j)+d_j\log_2K_0 .
\]
Now \(\sum_j\mathbb E k(W_j)\le\bar T_i\); summing gives (5). \(\square\)

[PROVED] For \(c\in(0,1)\), in the notation of (3)–(5),
\[
 U_n(2^{-cn})\le2^{cn+o(n)}
 \quad\Longrightarrow\quad
 (0,1/c)\subseteq\mathfrak R_{\rm all},\qquad
 \bar T_i\ge c^{-1}(B-m\,o(L))\quad(1\le i<r).
\]

*Proof.* Set \(I=\{c\}\), \(f(c)=c\). Then \(\ell_c=c\). At the endpoint set \(n_*=\lceil(\log_2K_0)/c\rceil\). For \(n\le n_*\), \(cn\le L+O(1)\); (1) and (3) yield \(V_n(\varepsilon)\le2^{cn+o(n)+O(1)}\). Hence \(\log_2 Z\le O(1)+\log_2(n_*+1)+\max_{n\le n_*}|o(n)|=o(L)\), uniformly in the coset, round and grid. Apply the same split with \(\lambda=c\). \(\square\)
