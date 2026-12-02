[PROVED] With (1)–(12) of \(\texttt{main.md}\), let \(C\) be the rotational Clifford group, \(\Gamma\subset S^3\) its double cover, and put
\[
 V_0=C\big(V\cup G_u^{-1}\cup H^{-1}\cup\{1\}\big),\qquad
 W=V_0^{-1}V_0 .
\]
There exists a single \(x_0\in \mathcal B\cap X_d\) such that, for all sufficiently large \(t\),
\[
 \min_{w\in W}D_{wx_0}(r)>J^{-1/2},\qquad
 \min_{v\ne v'\in V}|vx_0-v'x_0|\gg J^{-1/2-3d/2}\gg r.
 \tag{19}
\]
Indeed \(|W|\ll J^{4d}\). By (5) and rotation invariance, the \(r\)-neighbourhood of
\(\{x:\min_{w\in W}D_{wx}(r)\le J^{-1/2}\}\) has area \(O(J^{-1/2+4d})\).
Disjoint \(r/3\)-balls give a cover of this set by \(O(J^{3/2+4d})\) balls of radius \(r\). The limsup has Hausdorff dimension at most \(3/2+4d<2\). Use (10)–(11). For distinct \(v,v'\in V\), the noncentral quotient has an integral representative of \(M\ll J^{3d}\) by the norm bound in (8). Apply (7) to \(x_0\), using \(1\in W\) and \(-1/2-3d/2>-1\).

[PROVED] Write \(\eta_k=48^{-1}\sum_{g\in G_k}\sum_{\pi_{\rm rot}(q)=g}\delta_q\) on \(S^3\), where \(\pi_{\rm rot}:S^3\to SO(3)\) is the double covering. For sign-invariant measures define
\[
 P\nu=\frac1{24}\sum_{j\in G_u}(L_{\tilde j})_*\nu,\qquad
 \mathcal A_2\nu=\sum_{h\in H}c_h(L_{\tilde h})_*\nu,\qquad
 \mathcal K[\nu](x)=\frac1b\int f_r(x,\pi(q))\,d(\mathcal A_2\nu)(q)
 \tag{20}
\]
with \(L_a(q)=aq\), either lift \(\tilde j,\tilde h\). Then \(\eta_t\le P\eta_n\) and \(\mathcal K[\eta_t]=K_t\).
Indeed an endpoint in \(G_t\) has at least 24 factorizations in \(G_uG_n\) from the intermediate stabilizer. Its two signs have equal mass. Equation (2) gives the equality.

[PROVED] For all large \(t\) there are positive finite atomic \(\Gamma\)-bi-invariant measures \(\mu_n=\mu_{n;t},\ \mu_t=\mu_{t;t}\) on \(S^3\) such that
\[
 \begin{gathered}
 \mu_k(S^3)=q_k\quad(k=n,t),\qquad \mu_t\le P\mu_n,\qquad
 \mu_t=\sum_{j\in G_u}(L_{\tilde j})_*\nu_j,\quad 0\le\nu_j\le\mu_n,\\
 \sup_{y\in S^2}\sum_{F'}\mu_k\{q:\pi(q)\in B(y,e_k),\ s_y(q)\in F'\}^{4}
      \le e_k^{-1+o(1)}\quad(k=n,t),                                   \tag{21}\\
 \mu_k(\pi^{-1}B(y,Cr))\ll_C J^{o(1)}(1+2^k r D_y(r))\quad(k=n,t),\\
 \mathcal K[\mu_t](y)\ll J^{o(1)}(1+NL^2rD_y(r)),\qquad
 \mathcal K[P\mu_n](y)\ll J^{1+3d/2+o(1)}.                             \tag{22}
 \end{gathered}
\]
Here \(C>0\) in a cap radius is fixed, and \(F'\) ranges over the critical phase cells of 26Y, phase (1), at depth \(k\).
In the same model, for each \(w\in\mathcal O\setminus F\), with \(B_y(w)\) of (14),
\[
 \mu_k(\pi^{-1}B(y,Cr))\ll_C J^{o(1)}(1+2^k B_y(w)),\qquad
 \mathcal K[\mu_t](x_0)\gg b q_u J.                                    \tag{23}
\]

*Proof.* Let \(Z=Vx_0,\ m=\lfloor J\rfloor,\ M_0=m|Z|\), and let \(\lambda\) be Haar probability on \(S^3\). Independently for \(p\in Z,1\le i\le m\), take \(Q_{pi}\) with law \(\mathbf1_{\pi^{-1}B(p,r/16)}\lambda/m_{r/16}\). Define
\[
 \begin{split}
 \xi&=|\Gamma|^{-2}\sum_{\gamma,\gamma'\in\Gamma}
              \sum_{p\in Z,i}\delta_{\gamma Q_{pi}\gamma'},\qquad
 \delta_n=M_0/q_n,\qquad \delta_t=q_uM_0/q_t,\\
 \mu_n&=(1-\delta_n)\eta_n+\xi,\qquad
 \mu_t=(1-\delta_t)\eta_t+P\xi .
 \end{split}                                                            \tag{24}
\]
Since \(M_0\ll J^{1+2d}\), \(q_n\asymp J^{5/2}\), and \(q_u q_n/q_t\to2\), one has \(0<\delta_n\le\delta_t=o(1)\). Bi-invariance follows from that of the rotation sums. Equation (20) gives the masses and the order inequality.
For the \(E_j\) of (3) let \(\eta_{n,E_j}\) be the restriction of \(\eta_n\) to both signs over \(E_j\). Then \(\nu_j=(1-\delta_t)\eta_{n,E_j}+\xi/24\le\mu_n\) gives the asserted row identity.

The unsigned packet expectation before Clifford averaging has Haar density \(\le m/m_{r/16}\ll J^3\), by disjointness in (19). Thus \(\mathbb E\xi\) has density \(\ll J^3\), and \(\mathbb E P\xi\) has density \(\ll q_u J^3\). A spherical ball in \(S^3\) of radius \(Cs\) has Haar mass \(O_C(s^3)\), by polar integration. At \(s=e_n,e_t\) the respective expected masses of \(\xi,P\xi\) in such a ball are
\[
 O_C(J^3e_n^3)=O_C(1),\qquad O_C(q_u J^3e_t^3)=O_C(J^{-d/5}).
 \tag{25}
\]
For each \(Q_{pi}\), its contribution to the second count is bounded by an absolute constant for fixed \(C\) and all large \(t\). Indeed for fixed \(\gamma,\gamma'\) and distinct \(j,j'\in G_u\), the rotations differ by a noncentral quaternion \(w\) with \(M(w)\ll 2^{2u}\). A nonzero coordinate of \(2\operatorname{Im}w\in R^3\) has integral norm of absolute value at least one. Hence \(|\operatorname{Im}w|/\sqrt{\operatorname{nrd}w}\gg M(w)^{-1/2}\), so the projective quaternion distance between \(\tilde j\gamma Q_{pi}\gamma'\) and \(\tilde j'\gamma Q_{pi}\gamma'\) is \(\gg 2^{-u}\gg e_t\). For the first count boundedness per sample follows directly from Clifford averaging.

If \(0\le X_i\le D\) are independent, then
\(\mathbb E\exp(\sum X_i/D)\le\exp((e-1)\mathbb E\sum X_i/D)\).
Thus each sum is \(O_B(\mathbb E\sum X_i+D\log J)\) except with probability \(O(J^{-B})\). Use nets of mesh \(e_k\) in \(S^3\) with \(O(e_k^{-3})\) points for (25), enlarging the tested balls by the mesh. The two packet measures have mass \(O(\log J)\) in each ball of radius a fixed multiple of \(e_n,e_t\), respectively, with probability tending to one. The transverse quaternion component is \(O(e_k)\), the projected phase varies by \(O(e_k)\) in a cell, and the projected modulus is \(1+O(e_k^2)\), giving cell diameter \(O(e_k)\). There are \(O(e_k^{-1})\) cells. For \(\eta_k\) use 26Y, phase (1), and use \((a+b)^4\le8(a^4+b^4)\) to obtain (21).

Split \(\xi=\xi_\parallel+\xi_\perp\) by \(R_{\gamma'}z\in\{z,-z\}\) or \(R_{\gamma'}z\perp z\). For a term of \(\xi_\perp\), conditional on \(\pi(Q_{pi})\), the rotated perpendicular axis is uniform on the perpendicular great circle, by invariance under the right circle fixing \(z\). A cap of radius \(2r\) cuts an arc of length \(O(r)\) on any great circle. Thus \(\mathbb E\xi_\perp(\pi^{-1}B(y,2r))\ll M_0r\ll J^{2d}\). The same exponential bound for the independent samples and an \(r\)-net in \(S^2\) give, on the same event of probability tending to one,
\[
 \sup_y \xi_\perp(\pi^{-1}B(y,Cr))\ll_C J^{2d}+\log J
 \quad(0<C<\infty\text{ fixed})
\]
by covering with radius-\(r\) caps. Fix such a realization.

For each fixed \(\gamma,\gamma'\) in the parallel sum, a radius-\(Cr\) cap meets points from at most one packet, by (19). All such cap centres lie within \((C+1)r\) of \(\pm R_\gamma v x_0\) for some \(v\in V\). After any one rotation from \(P,\mathcal A_2,\mathcal A_2P\), the same assertions hold with the centres rotated. All resulting packet centres are \(\pm w x_0\), \(w\in W\), because \(R_\gamma v\in V_0\) and the inverse of each left rotation belongs to \(V_0\). Equation (5), (19), and \(D_{-y}=D_y\) give \(D_y(r)\gg_C J^{-1/2}\) throughout these enlarged caps. At depth \(n\), a parallel contribution is \(O(m)\), and at depth \(t\) it is \(O(q_um)\). These are respectively \(O(2^n r D_y(r))\) and \(O(NrD_y(r))\) on the indicated supports. The perpendicular contributions are \(O_C(2^k r^2)\) in both cases, since \(2d<1/2\) and \(q_u\asymp J^d\). The true-shell terms obey 24C C1. Similarly, after \(\mathcal A_2P/b\) the parallel contribution to the overlap is \(O(bq_um)\), supported where \(NL^2rD_y(r)\gg J^{1+3d/2}\). The perpendicular contribution is \(O(bq_u(J^{2d}+\log J))\ll NL^2r^2\). Apply (2) to the true full-depth term. For the last inequality of (22), sum the true short-depth cap bound in (4) for the full sets \(G_n\) with the weights of \(\mathcal A_2P/b\).

For (23) take \(a=2\operatorname{Im}w\) in \(rD_y(r)\), use the displacement identity of (7), and apply
\[
 r |R_wy-y|\sqrt{n_1}|v_2|
 \le\tfrac12\left(r^2 |v_1||v_2|+|R_wy-y|^2 n_1|v_2|/|v_1|\right).
\]
Finally fix \(h,j\) in \(\mathcal A_2P\). At \(p=(hj)^{-1}x_0\in Z\), every one of the \(m\) samples has \(f_r(x_0,hj\pi(Q_{pi}))=1\). Keeping just \(\gamma=\gamma'=1\) in (24) gives
\[
 \mathcal K[\mu_t](x_0)\ge
 \frac{m}{24b|\Gamma|^2}\sum_{h,j}c_h=\frac{m b q_u}{|\Gamma|^2}.
\]
This proves (21)–(23). \(\square\)

[PROVED] In (24), let \(T_{\mu_k} f=\int f(R_q^{-1}\cdot)\,d\mu_k(q)\) on \(L^2(S^2,\sigma)^C\), and \(P_0 f=\int f\,d\sigma\). Then
\[
 \begin{split}
 \|T_{\mu_k}(I-P_0)\|&\ll (1+k)2^{k/2}\quad(k=n,t),\\
 \int\mathcal K[\mu_t]\,d\sigma&=q_tb m_{2r},\qquad
 \int|\mathcal K[\mu_t]-q_tb m_{2r}|^2\,d\sigma\le J^{1/2+d+o(1)} .
 \end{split}
 \tag{26}
\]
Indeed \(M_0\ll J^{1+2d}\ll2^{n/2}\) and \(q_u M_0\ll J^{1+3d}\le2^{t/2}\). A positive sum of rotations has operator norm at most its mass. Apply the dyadic operator estimate of 24B L5 to the true-shell term of (24). Also \(\int f_r(x,p)\,d\sigma(x)=m_{2r}\). For \(G=\mathcal K[P\xi]\) the proof of (22) gives
\[
 \|G\|_\infty\ll bq_u J,\quad
 \|G\|_1=bq_u M_0 m_{2r},\quad
 \|G\|_2^2\le\|G\|_\infty\|G\|_1\ll J^{5d+o(1)} .
\]
Use \(5d\le1/2+d\) and 26Y, endpoint (3), on the true-shell term in (24).
For \(x_0\) of (19), equation (12) gives \(K_t(x_0)=o(bq_u J)\). Equations (23)–(24) and the bound for \(\|G\|_\infty\) therefore give \(\mathcal K[\mu_t](x_0)\asymp bq_u J\). For each \(v\in V\), the \(m\) samples at \(p=vx_0\) with \(\gamma=\gamma'=1\) give \(\mu_n(\pi^{-1}B(vx_0,r))\ge m/|\Gamma|^2\).
