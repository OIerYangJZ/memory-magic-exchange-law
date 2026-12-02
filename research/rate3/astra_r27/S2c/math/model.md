[PROVED] Let \(0<d\le1/10,\ t\in\mathbb N,\ N=2^t,\ \beta=5/2+d,\ J=N^{1/\beta},\ r=J^{-1},\ L=J^{d/4},\ q_t=2N-1\). Let \(F_0=\mathbb Q(\sqrt2)\), \(R=\mathbb Z[\sqrt2]\), \(\mathfrak P=(\sqrt2)\), \(z=k=e_3\). Use chord caps, probability area \(\sigma\), \(m_s=s^2/4\) for \(0\le s\le2\), the rotational Clifford group \(C\), \(B_{x,s}=\Pi_C{\bf1}_{B(x,s)}\), \(P_0 f=\int f\,d\sigma\). Write \(S_j\) for the true dyadic parity ball, \(T_j=S_j-S_{j-2}\) for its exact sphere (\(j\ge2\)), \(e_j=T_j1=3\cdot2^{j-1}\). Let \(A=\sum_{\mathfrak l\in\mathcal P}H_{\mathfrak l}\) over odd prime ideals of norm in \([L,2L]\), \(p=|\mathcal P|\), \(b=\sum_{\mathfrak l\in\mathcal P}(1+\mathrm N\mathfrak l)\). Define
\[
 h=\lfloor t/5\rfloor,\quad Q=2^h,\quad 0<\lambda\le N^{2/5},\qquad
 W=T_h+\tfrac12 T_{h+2},\quad E=e_h+\tfrac12e_{h+2},\quad V_t=\lambda W+(q_t-\lambda E)P_0,\qquad
 F_s(x)=\frac{\langle B_{x,sr},V_t A^2 B_{z,r}\rangle}{b m_r},\quad F=F_2 .
\]
For all sufficiently large \(t\), \(V_t\) preserves positivity, is self-adjoint, commutes with every spherical Hecke operator, and \(V_t1=q_t1\). Uniformly for \(2\le s\le4\),
\[
 \int F_s\,d\sigma=q_t b m_{sr}=:\mu_s,\qquad
 \|F_s-\mu_s\|_2\ll(1+t)\sqrt N\,r,\qquad \mu_4\ll J^{1/2+3d/2}=o(J).
\]
For every maximal \(r\)-separated \(Y\), \(U_t=\{y\in Y:F_3(y)>J\}\) satisfies
\[
 \{F>J\}\subset\Omega_t^*:=\bigcup_{y\in U_t}B(y,r),\quad
 |U_t|\ll(1+t)^2J^{1/2+d},\quad
 \sigma(\Omega_t^*)\ll(1+t)^2J^{-3/2+d},\quad
 \dim_{\rm H}\limsup_{t\to\infty}\Omega_t^*\le1/2+d .
\]

*Proof.* \(\lambda E=O(N^{3/5})<q_t\). The Hecke algebra is commutative and preserves constants and their orthogonal complement. By the checked parity-ball bound (24B L5), subtraction gives \(\|W(I-P_0)\|\ll(1+h)\sqrt Q\), hence \(\|V_t(I-P_0)\|\ll(1+t)\sqrt N\). By 26Z (3), \(\|A^2 B_{z,r}\|_2\ll b\sqrt{m_r}\). On \(C\)-invariants, \(f\mapsto\langle B_{x,sr},f\rangle\) has \(L^2\)-operator norm at most \(m_{sr}\) by Cauchy–Schwarz and Fubini. These give the mean and second moment. If \(|x-y|\le r\), \(F_2(x)\le F_3(y)\). On the disjoint \(B(y,r/3)\), \(y\in U_t\), \(F_4>J\). Thus \(|U_t|m_{r/3}\ll(1+t)^2 Nr^2/J^2\). For every \(\gamma>1/2+d\), \(\sum_t|U_t|(2r)^\gamma<\infty\). \(\square\)

[PROVED] Write \(H(a)=|a||a'|\) with prime denoting the other real embedding and
\[
 D_x(r)=\inf_{0\ne a\in R^3} H(a)(r+|a\times x|/|a|).
\]
For every fixed \(d\) as above and every \(\eta>0\), uniformly in \(\lambda,\ x\in S^2\) and all sufficiently large \(t\),
\[
 F(x)\ll_\eta J^\eta(1+NL^2 rD_x(r)),\qquad
 \sup_x F(x)\ll_\eta\mu_2+\lambda J^\eta .
\]
Every \(x\) with \(F(x)>J\) satisfies \(D_x(r)\gg J^{-1/2-7d/10}\) and \(x\in\mathcal R_t\), where
\[
 \mathcal R_t=\{x:\ |R_wx-x|>4r\text{ for every }w\in\mathcal O\setminus F_0
    \text{ with }|\mathrm N_{F_0/\mathbb Q}\operatorname{nrd}w|\le4L^2\}.
\]

*Proof.* Each \(y=gz\) in either exact sphere of depth \(i\in\{h,h+2\}\) has least \(\sqrt2\)-denominator exponent \(i\) or \(i-1\) (22, latitude D1.1a, 21, computations B1.1). Both embeddings of \(y\) have length one. The summand \(\lambda W A^2\) can contribute only at distance \(\le3r\) from some \(u=R_v y\) with \(m=\operatorname{nrd}v\) odd, \(M=|\mathrm N m|\le4L^2\), including \(v=1\): \(A^2=bI+\sum_{\mathfrak a}H_{\mathfrak a}\) with \(p^2\) ordered terms (24B L3). Clifford averages are absorbed by bi-invariance. The matrices \(4mR_v\) and \(4mR_v^{-1}\) are integral since \(2v_i\in R\). Hence \(4m(\sqrt2)^{h+2} u\in R^3\), and at least one coordinate of \(u\) has \(\mathfrak P\)-valuation \(\le-h+5\) by the inverse matrix bound. If \(a=cu\in R^3\setminus\{0\}\), then \(c\in F_0,\ c^2=a\cdot a\in R\), so \(c\in R,\ \mathfrak P^{h-5}\mid(c)\), and \(H(a)=|\mathrm N c|\gg Q\). Otherwise \(a\times(4m(\sqrt2)^{h+2} u)\in R^3\setminus\{0\}\). A nonzero coordinate has absolute norm at least one, so \(|a\times u||a'|\gg(QM)^{-1}\). Therefore
\[
 D_u(r)\gg\min(rQ,(QL^2)^{-1})\gg J^{-1/2-7d/10},\qquad
 |x-u|\le3r\ \Longrightarrow\ D_u(r)\le4D_x(r).
\]
For each fixed odd norm ideal, take one generator \(m\) throughout. Distinct centers then have distance \(\gg(QM)^{-1}>6r\), by taking a differing coordinate at the common denominator \(4m(\sqrt2)^{h+2}\) and using \(|u_i'-\widetilde u_i'|\le2\). Each center occurs \(O_\eta(J^\eta)\) times in the rotation sum. Indeed at each of the two depths \(i\) the dyadic numerators have common reduced norm \(n_i\), \((n_i)=\mathfrak P^i\) (24B B5, 25D D0.3). If \(vw=\widetilde v\widetilde w\) for factors of respective norms \(m,n_i\), then \(v^{-1}\widetilde v=w\widetilde w^{-1}\in m^{-1}\mathcal O\cap n_i^{-1}\mathcal O=\mathcal O\), a norm-one unit. Fixing a product \(w_0\) above the image, each other product \(w_1\) gives a distinct \(\bar w_0 w_1\in\mathcal O\cap F_0(k)\) of relative norm \((mn_i)^2\). There are at most \(\prod_{\mathfrak p^e\parallel(mn_i)^2}(1+e)\ll_\eta J^\eta\) possible ideals, with generators of fixed norm differing by a root of unity (24B B2). Each overlap costs \(\le m_r\). The total contribution is \(\ll_\eta\lambda J^\eta(1+p^2/b)\ll_\eta\lambda J^\eta\). The Haar term is \((q_t-\lambda E)b m_{2r}\le\mu_2\ll NL^2r^2\) and \(D_x(r)\ge r\). Near model centers, \(NL^2rD_x(r)\gg J^{1+4d/5}\ge N^{2/5}\). Finally, for noncentral \(w\) of absolute norm of reduced norm \(M_w\), \(a=2\operatorname{Im}w\in R^3\setminus\{0\}\) satisfies \(H(a)\le4\sqrt{M_w}\), \(|a\times x||a'|\le 2|R_wx-x|\sqrt{M_w}\) by the axis-angle identity. A \(4r\)-return with \(M_w\le4L^2\) gives \(D_x(r)\ll rL=o(J^{-1/2-7d/10})\). \(\square\)

[PROVED] For each sufficiently large \(t\), choose \(x=gz\) of least denominator exponent \(h\) with \(\ell(g)=h\). For either \(\lambda=N^{2/5}\) or \(\lambda=J^{1+d/8}\),
\[
 F(x)\gg\lambda,\qquad D_x(r)\gg\min(rQ,Q^{-1})\gg J^{-1/2-d/5},\qquad x\in\mathcal R_t .
\]
For \(\lambda=N^{2/5}\), \(\nu_t^*=V_t\Pi_C\delta_z\) satisfies, for every \(\tau>0\),
\[
 N^{2/5}/24\le \sup_y\nu_t^*(B(y,N^{-2/5}))\ll N^{2/5},\qquad
 \lim_{t\to\infty}\frac{\sup_y\nu_t^*(B(y,N^{-2/5}))}{N^{2/5-\tau}}=+\infty .
\]
For all \(0<d\le1/10\) the same \(V_t\), with \(\lambda=N^{2/5}\), satisfies \(\sup_{\mathcal R_t}F\gg J^{1+2d/5}\).

*Proof.* \(D_h\setminus D_{h-1}\ne\varnothing\) since \(|D_j|=6(2^{j+1}-1)\), and the least denominator exponent equals the least word length of a state (21, B1.1). In \(T_h\Pi_C\delta_z\), \(g\) contributes mass at least \(1/24\) by right Clifford invariance. Distinct images from the two dyadic shells have distance \(\gg Q^{-1}>2N^{-2/5}\) and each has at most eight lifts since \(\operatorname{Stab}_\Gamma(z)=\langle T\rangle\) has order eight (22, latitude D1.1a). The Haar mass per cap is \(\ll N^{1/5}\). In \(F\) the \(bI\) term contributes at least \(\lambda/24\) since \(B(x,r)\subset B(x,2r)\) and the rotation sum is bi-invariant. Apply the preceding height bound with \(m=1\). \(\square\)

[PROVED] At this \(x\), for each \(\mathfrak l\in\mathcal P\) of norm \(q\), let \(\mathbb P_{\mathfrak l}\) be normalized counting measure on the norm-fixed primitive lifts of \(H_{\mathfrak l}\). For every \(\eta>0\), all sufficiently large \(t\), and each such \(\mathfrak l\), on a set of lifts of measure at least \(1-2/(q+1)\),
\[
 F(R_wx)\ll_\eta\mu_2+\lambda J^\eta/L .
\]
For every lift of every \(\mathfrak l\in\mathcal P\cup\{\mathfrak l_0\}\), with \(\mathfrak l_0=(7,\sqrt2-3)\), \(D_{R_wx}(r)\gg J^{-1/2-9d/20}\) and \(R_wx\in\mathcal R_t\). Consequently, for \(\lambda=J^{1+d/8}\),
\[
 \frac1b\sum_{\mathfrak l\in\mathcal P}(1+\mathrm N\mathfrak l)
   \mathbb P_{\mathfrak l}\{w:F(R_wx)>J\}\le\frac{2p}{b}\le 2/L .
\]
At \(\mathfrak l_0\), every norm-fixed primitive lift has \(F(R_wx)=(q_t-\lambda E)b m_{2r}<J\) for all sufficiently large \(t\) and either choice of \(\lambda\).

*Proof.* In \(\mathcal O/\mathfrak l\mathcal O=M_2(\mathbb F_q)\), the dyadic pure quaternion \(x\) reduces to \(X\) with \(\operatorname{tr}X=0,\ X^2=-I\), so \(X\) is nonscalar. A lift reduces to a rank-one matrix \(W\). Its kernel line is uniform on \(\mathbb P^1(\mathbb F_q)\): the primitive left ideals of norm \(\mathfrak l\) correspond to the \(q+1\) kernels, with 48 norm-fixed generators each (24B L3, conjugating the right ideals). Since \(\operatorname{im}\operatorname{adj}W=\ker W\), \(W X\operatorname{adj}W\ne0\) except on the at most two \(X\)-eigenlines. Thus \(R_wx\) has a nonintegral coordinate at \(\mathfrak l\) on the stated proportion, as \(2\mathcal O\subset R^4\subset\mathcal O\) in quaternion coordinates.

A common denominator for \(R_wx\) and any model center \(u=R_vy\) divides \(4(\sqrt2)^{h+2}\operatorname{nrd}(w)\operatorname{nrd}(v)\). Distinct points have distance \(\gg(QL^3)^{-1}>3r\) by the conjugate-coordinate bound. A coincident center must have \(\mathfrak l\mid(\operatorname{nrd}v)\), so only \(\le2p-1\) ordered terms occur. The fixed-ideal multiplicity bound gives \(\ll_\eta\lambda J^\eta p/b\) in addition to the Haar term. For every lift, \(a\mapsto 4\operatorname{nrd}(w)R_w^{-1}a\) preserves integrality, multiplies \(H(a)\) by \(16q\), and transports angles to \(x\). Hence \(D_{R_wx}(r)\ge D_x(r)/(16q)\gg J^{-1/2-9d/20}\); the \(4r\)-return bound gives \(R_wx\in\mathcal R_t\). Take \(0<\eta<d/8\) for the probability estimate. At \(\mathfrak l_0\), \(X\) has no eigenline since \(-1\) is nonsquare modulo 7. For \(L>7\) no odd ideal in \(A^2\) is divisible by \(\mathfrak l_0\). \(\square\)

[PROVED] At the same \(x\), put \(m=\lfloor(\log_2J)/4\rfloor\) and sample \(u\) uniformly amongst rotations in the dyadic exact sphere of distance \(m\). For either choice of \(\lambda\),
\[
 \mathbb P\{F(ux)>J\}\le \mathbb P\{F(ux)\ne(q_t-\lambda E)b m_{2r}\}\ll 2^{-m/2}\ll J^{-1/8}.
\]

*Proof.* Each model center has dyadic denominator exponent \(\le h+6\) locally at \(\mathfrak P\). The denominator exponent of \(ugz\) lies in \(\{\ell(ug)-1,\ell(ug)\}\). If \(\ell(ug)>h+7\), the points differ, and a common denominator divides \(4(\sqrt2)^{h+m}\operatorname{nrd}(v)\) since \(\ell(ug)\le h+m\). Their distance is \(\gg(2^{h+m}L^2)^{-1}>3r\), so only the Haar term contributes. In the trivalent tree with Clifford vertex \(o\), \(u^{-1}o\) is uniform on its \(m\)-sphere. Let \(c\) be the common initial length of \([o,u^{-1}o]\) and \([o,go]\). Then \(\ell(ug)=h+m-2c\), and for \(1\le j\le\min(h,m)\), \(\Pr(c\ge j)=1/(3\cdot2^{j-1})\). Take \(j=\lceil(m-7)/2\rceil\). \(\square\)

[PROVED] For each fixed \(0<d\le1/10\), all sufficiently large \(t\), every \(0<\lambda\le N^{2/5}\), every \(k\ge1\) and \(x\in S^2\),
\[
                       (T_{2k}F)(x)\ge2^k F(x).                           \tag{1}
\]

*Proof.* For \(1\le k\le h-2\), the tree coefficients satisfy \(T_{2k}W\ge 2^k W\). In fact, set \(w_h=1,\ w_{h+2}=1/2\) and all other \(w_i=0\). From either \(j=h,h+2\), the numbers of nonbacktracking \(2k\)-paths to depths \(j-2,j,j+2\), respectively, are
\[
 (2^{k-2},2^{k-1},2^k)\quad(k\ge2),\qquad (1,1,4)\quad(k=1).
\]
For \(k\ge2\) the paths first take \(k+1,k,k-1\) steps toward the root, respectively, then the unique outward step avoiding the incoming edge, then two choices at each remaining step. Here \(k+1<j\); for \(k=1\) the purely outward path has two choices at each step, the purely inward path is unique. The weighted row sum at \(j=h\) is at least \(2^k\), and that at \(j=h+2\) at least \(2^{k-1}\). The other depths have nonnegative coefficients. Also \(T_{2k}P_0=e_{2k}P_0\ge2^k P_0\), so applying positivity and rotation-equivariance of cap integration yields (1).

For \(k\ge h-1\), put \(B=(q_t-\lambda E)b m_{2r}\). Uniformly in \(\lambda\), \(B\asymp\mu_2=J^{1/2+3d/2+o(1)}\) by 24B L3. Thus \(QB/N^{2/5}=J^{13d/10+o(1)}\). Take \(0<\eta<d\) in \(\sup_x F\ll_\eta\mu_2+\lambda J^\eta\). Then \(\sup_x F=o(QB)\) uniformly in \(\lambda\). Since \(F\ge B\) and \(e_{2k}/2^k=(3/2)2^k\ge3Q/4\), (1) follows for all \(k\ge h-1\). \(\square\)

[PROVED] Consider families \(\widetilde V_t\) acting on the same Clifford-invariant sphere, with the fixed source \(z\), the same true odd and dyadic Hecke correspondences, and \(\widetilde F_s,\widetilde F,\widetilde\nu_t\) defined as above by substituting \(\widetilde V_t\) for \(V_t\). Suppose that for every fixed \(0<d\le1/10\) the following hold for all sufficiently large \(t\):
\[
\begin{gathered}
 \widetilde V_t1=q_t1,\quad \widetilde V_t=\widetilde V_t^*,\quad
 f\ge0\Rightarrow\widetilde V_tf\ge0,\quad
 [\widetilde V_t,H_{\mathfrak a}]=0\ (\forall\mathfrak a),\quad
 \|\widetilde V_t(I-P_0)\|\ll(1+t)\sqrt N,\\
 \int\widetilde F_s\,d\sigma=\mu_s,\quad
 \|\widetilde F_s-\mu_s\|_2\ll(1+t)\sqrt N r\ (2\le s\le4),\quad
 \widetilde F(x)\le J^{o(1)}\min\{J^{1+3d/2},1+NL^2rD_x(r)\},\\
 \{\widetilde F>J\}\text{ is covered by }J^{1/2+d+o(1)}
     \text{ caps of radius }r,\quad
 \{\widetilde F>J\}\subset\mathcal R_t\cap\{D_x(r)>J^{-1/2-3d/2}\},\\
 T_{2k}\widetilde F\ge2^k\widetilde F\quad(\forall k\ge1).
\end{gathered}
\]
These hypotheses jointly imply neither
\[
 \exists\,d\in(0,1/10]:\ \sup_{x\in\mathcal R_t,\ D_x(r)>J^{-1/2-3d/2}}
             \widetilde F(x)\le J^{1+o(1)}
 \qquad\text{nor}\qquad
 \exists\,\tau>0:\ \sup_x\widetilde\nu_t(B(x,N^{-2/5}))
                       \le N^{2/5-\tau+o(1)} .
\]

*Proof.* Use the single family \(\widetilde V_t=V_t\) with \(\lambda=N^{2/5}\), independently of \(d\). The preceding estimates give all the hypotheses and, for each fixed \(d\), a point in the displayed domain with \(\widetilde F(x)\gg J^{1+2d/5}\); the critical cap supremum is \(\asymp N^{2/5}\). \(\square\)
