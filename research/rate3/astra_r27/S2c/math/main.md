[PROVED] \(\displaystyle 0<d\le 1/10,\quad \beta=5/2+d,\quad t\in\mathbb N,\quad N=2^t=J^\beta,\quad r=J^{-1},\quad L=J^{d/4},\quad z=e_3.\)
Use chord distance, probability area \(\sigma\), \(m_a=a^2/4\ (0\le a\le2)\), \(B_{y,a}=|C|^{-1}\sum_{c\in C}\mathbf1_{B(cy,a)}\) for the rotational Clifford group \(C\). Put
\[
\begin{gathered}
 S_k=\sum_{0\le i\le k,\ i\equiv k\ (2)}H_{\mathfrak P^i},\quad \mathfrak P=(\sqrt2),\quad q_k=S_k1=2^{k+1}-1,\quad
 A=\sum_{\mathfrak l\nmid 2,\ L\le q_{\mathfrak l}\le2L}H_{\mathfrak l},\quad q_{\mathfrak l}=\mathrm N\mathfrak l,\quad b=A1,\quad P=A/b,\\
 K_v(x)=\langle B_{x,vr},S_tA^2 B_{z,r}\rangle/(b m_r),\quad \mu_v=q_t b m_{vr},\quad K=K_2,\\
 F=\mathbb Q(\sqrt2),\quad R=\mathbb Z[\sqrt2],\quad
 \mathcal O=R\cdot1+R\tfrac{1+i}{\sqrt2}+R\tfrac{1+j}{\sqrt2}+R\tfrac{1+i+j+k}{2}\subset(-1,-1)_F,\\
 R_w x=w x\bar w/\operatorname{nrd}(w),\quad\operatorname{nrd}(w)=w\bar w,\quad H(a)=|a|\,|a'|,\quad
 D_x(r)=\inf_{0\ne a\in R^3} \bigl(rH(a)+|a'|\,|a\times x|\bigr),\\
 M_w=|\mathrm N_{F/\mathbb Q}\operatorname{nrd}w|,\quad
 \mathcal R=\{x\in S^2:\ |R_wx-x|>4r\ \ (w\in\mathcal O\setminus F,\ M_w\le4L^2)\},\quad
 \mathcal U=\mathcal R\cap\{x:D_x(r)>J^{-1/2-3d/2}\}.
\end{gathered}
\]
For each fixed \(d\), \(X\ll J^{e+o(1)}\) denotes \(\forall\eta>0\ \exists C_{d,\eta},t_{d,\eta}\ \forall t\ge t_{d,\eta}:X\le C_{d,\eta}J^{e+\eta}\), uniformly in the displayed centres. The checked estimates (24B L3–L5, 26Y (1)–(4), 26Z (4)) give
\[
\begin{gathered}
 b=J^{d/2+o(1)},\qquad \mu_v=J^{1/2+3d/2+o(1)},\quad \|K_v-\mu_v\|_2\ll_v (1+t)\sqrt N r\qquad(v=2,3,4),\\
 K=\mu_2+c_x\sqrt N\,a_t(x),\qquad c_x=1/6+o(1)\quad(x\in\mathcal R),\\
 0\le K(x)\ll \min\{J^{1+3d/2+o(1)},\ J^{o(1)}(1+NL^2rD_x(r))\},\\
 \{K>J\}\subseteq\Omega_t\subseteq\bigcup_{i=1}^{u_t}B(y_i,r),\qquad u_t\ll (1+t)^4 J^{1/2+d},\qquad
 \dim_{\mathrm H}(\limsup_t\Omega_t)\le 1/2+d .
\end{gathered}
\]
Here \(a_t\) is the normalized coefficient of 24B L5, \(H_{\mathfrak a}\) the primitive sphere sum, and the prime on a vector denotes the other real embedding. In particular for every fixed \(\xi>0\) and all sufficiently large \(t\),
\[
 \{x\in\mathcal R:a_t(x)>J^{1-\beta/2+\xi}\}\subseteq\{K>J\}\subseteq\Omega_t .
\]
Writing \(\mathfrak R_2\) for the two-round rates, the checked reduction 24B P4 is
\[
 \mathrm{S2}(d):=\left[\sup_{x\in\mathcal R}(a_t(x))_+\le J^{-1/4-d/2+o(1)}\right]
 \quad\Longrightarrow\quad (0,5/2+d)\subseteq\mathfrak R_2 .
\]

[PROVED] For \(u,v\in\mathcal O\setminus\{0\}\) with \(R_u\ne R_v\), \(x\in S^2\) and \(h\ge0\),
\[
 |R_ux-R_vx|\le h\quad\Longrightarrow\quad D_x(r)\le (4r+2h)\sqrt{M_uM_v} .                                      \tag{1}
\]
Indeed \(w=\bar u v\), \(a=2\operatorname{Im} w\in R^3\setminus\{0\}\), \(n_i=\sigma_i(\operatorname{nrd}w)\),
\[
 |a|\le2\sqrt{n_1},\qquad |a'|\le2\sqrt{n_2},\qquad |a\times x|=\sqrt{n_1}|R_wx-x|,\qquad n_1n_2=M_uM_v.
\]

[PROVED] Fix an integer \(s\ge1\). Choose one rotation per coset in the pointwise expansion on \(C\)-invariant functions,
\[
 P^s f(x)=\sum_g\nu_s(g) f(g^{-1}x),\qquad \nu_s(g)\ge0,\quad \sum_g\nu_s(g)=1,\qquad
 \sum_g\nu_s(g)^2\le (2s)!\,b^{-s}.                              \tag{2}
\]
All the \(g\) are distinct and have integral representatives with \(M_g\le (2L)^s\). Indeed each primitive sphere in \(A^s\) has its own vector of local distances. In each sphere its distinct right cosets give the distinct vertices of that sphere in the product of the local trees (24B L3). The unnormalized weight at a vertex is the number of walks of length \(s\) from the root. Its square sums to the number of closed walks of length \(2s\). In each factor match each step away from the local root with its first return across that edge. For a fixed matching of all \(2s\) indices there are at most \(b\) choices at each of the \(s\) opening steps. At a closing step its matched coordinate and the unique parent there determine the step. Division by \(b^{2s}\) gives (2). Multiplying the \(s\) prime numerators gives the norm bound, also after deleting scalar factors at local backtracks.

[PROVED] Put
\[
 s=s(d)=\lceil 2/d-6\rceil-1,\qquad \delta_d=sd/4-1/4-d/2,\qquad
 1/2-7d/4\le sd/4<1/2-3d/2,\qquad \delta_d\ge1/4-9d/4\ge1/40.
\]
For every fixed \(d\), uniformly for \(D_x(r)>J^{-1/2-3d/2}\),
\[
 \boxed{\quad P^sK(x)\le J^{1-\delta_d+o(1)},\qquad
 P^s\mathbf1_{C\Omega_t}(x)\le J^{-\delta_d+o(1)}.\quad}           \tag{3}
\]
In particular, for every fixed \(\xi\ge0\),
\[
 P^s\mathbf1_{\{K>J^{1+\xi}\}}(x)\le J^{-\delta_d-\xi+o(1)}.
\]
Indeed \(r(2L)^s=o(J^{-1/2-3d/2})\). By (1) the centres \(y_g=g^{-1}x\) from (2) are pairwise more than \(4r\) apart for large \(t\). Each of the at most \(24u_t\) covering balls of \(C\Omega_t=\bigcup_{c\in C}c\Omega_t\) contains at most one such centre. Thus
\[
 P^s\mathbf1_{C\Omega_t}(x)\le\sqrt{24u_t}\,\|\nu_s\|_{\ell^2}.
\]
For \(y\in B(y_g,r/2)\), cap inclusion gives \(K_3(y)\ge K(y_g)\). The disjoint balls give
\[
 m_{r/2}\sum_g(K(y_g)-\mu_3)_+^2\le\|K_3-\mu_3\|_2^2,\qquad
 P^sK(x)\le\mu_3+O_s\big((1+t)\sqrt N\,b^{-s/2}\big).
\]
Now \(\beta/2-sd/4=1-\delta_d>1/2+3d/2\). The last probability estimate follows from \(K\ge0\).

[PROVED] For each \(x\) with \(D_x(r)>J^{-1/2-3d/2}\), set \(Q=JD_x(r)/64\), and let \(P_Q\) be the odd prime sum for norms in \([Q,2Q]\) divided by its degree \(b_Q\). For each fixed \(\xi\ge0\) set \(E_t(\xi)=\{K>J^{1+\xi}\}\). Uniformly at these centres,
\[
 \begin{aligned}
 P_Q K(x)&\le \mu_3+J^{o(1)}\sqrt N/Q\le J^{3/4+2d+o(1)},\\
 P_Q\mathbf1_{E_t(\xi)}(x)&\le J^{1/2+d-2\xi+o(1)}/Q^2,\qquad
 P_Q\mathbf1_{C\Omega_t}(x)\le J^{-1/2+4d+o(1)} .
 \end{aligned}
\]
If also \(x\in E_t(\xi)\), then
\[
 P_Q\mathbf1_{E_t(\xi)}(x)\le J^{-1/2+4d-4\xi+o(1)} .
\]
Indeed \(J^{1/2-3d/2}/64<Q\le (J+1)/64\) by testing a coordinate axis. Each prime coset now has weight \(1/b_Q\), where \(b_Q\asymp Q^2/\log Q\) by 24B L3. Distinct cosets give distinct rotations, since their projective local distances determine the prime. Equation (1) gives separation greater than \(4r\), since \(12r(2Q)<D_x(r)\). Apply the disjoint-ball proof of (3); for \(E_t(\xi)\) the number of branch centres in the set is at most \(O((1+t)^2 N/J^{2+2\xi})\) by the same squared excess estimate. Finally \(K(x)>J^{1+\xi}\) and the mixed-norm bound imply \(Q\ge J^{1/2-3d/2+\xi-o(1)}\).

[PROVED] For every \(m\ge1\), \(T_m=H_{\mathfrak P^m}=S_m-S_{m-2}\) with \(S_{-1}=0\), \(D_m=T_m1=3\cdot2^{m-1}\), and every union \(E\) of at most \(V\) chord-\(r\) caps,
\[
 \sup_{x\in S^2}\frac1{D_m}T_m\mathbf1_{CE}(x)
 \ll V r^2+(1+m)2^{-m/2}\sqrt V,\qquad CE=\bigcup_{c\in C}cE .      \tag{4}
\]
Indeed \(E^+=\{y:\mathrm{dist}(y,CE)\le r\}\) has \(\sigma(E^+)\le24V m_{2r}\). For \(u\in B(x,r)\), \(T_m\mathbf1_{CE}(x)\le T_m\mathbf1_{E^+}(u)\) by rotating the same ball. Integrate there. For \(P_0 f=(\int f\,d\sigma)1\), the checked parity-ball bound \(\|S_j(I-P_0)\|_{2\to2}\le(1+j)2^{j/2}\) on \(L^2(\sigma)^C\) gives
\[
 D_m^{-1}\|T_m(I-P_0)\|_{2\to2}\ll(1+m)2^{-m/2},\qquad
 m_r^{-1/2}\|\mathbf1_{E^+}\|_2\ll\sqrt V .
\]
Consequently for fixed \(\epsilon>0\) and \(m=\lceil(1/2+d+\epsilon)\log_2J\rceil\), the normalized mass of dyadic branches in \(C\Omega_t\) is uniformly \(\ll(1+t)^4(J^{-3/2+d}+J^{-\epsilon/2})\).

For the countable group \(\Gamma=\langle R_w:0\ne w\in\mathcal O\rangle\) and every \(x\), \(\dim_{\rm H}\Gamma x=0\). The dyadic probability measures \(\omega_{m,x}(f)=T_m\Pi_C f(x)/D_m\) are supported on \(\Gamma x\) and satisfy
\[
 \sup_{x\in S^2}\sup_{\mathrm{Lip}(f)\le1}
 \left|\omega_{m,x}(f)-\int f\,d\sigma\right|\ll (1+m)^{1/2}2^{-m/4}.
\]
Indeed subtract the mean, so \(\|f\|_2\le2\); rotations preserve the Lipschitz constant. Comparing evaluation with integration over \(B(x,a)\) costs at most \(a\), and the centered norm bound gives \(O((1+m)2^{-m/2}/a)\) for the normalized integral. Take \(a=(1+m)^{1/2}2^{-m/4}\).

[PROVED] For all \(t\ge2\), \(1\le h\le t/2\),
\[
 T_{2h} S_t\ \ge\ 2^h S_t,\qquad
 \frac{T_{2h}K(x)}{D_{2h}}\ge\frac{2}{3}\,2^{-h}K(x)\quad (x\in S^2).       \tag{5}
\]
The order is coefficientwise in the tree algebra. At a vertex of depth \(j\le t\), \(j\equiv t\ (2)\), count paths of length \(2h\) without backtracking into the parity ball. For \(j\ge h\) first follow \(h\) edges toward the root. Each of the \(2^h\) continuations ends at depth \(\le j\). For \(0<j<h\) first go to the root, leaving \(2^{2h-j}\) continuations at depth \(2h-j\le t\). At the root the whole sphere qualifies. At \(j=t\) the first \(h\) edges toward the root are necessary. This proves sharpness of the coefficient and (5) by positivity. More precisely, on the trivalent tree put \(f=\mathbf1_{\{|v|=t\}}/D_t\). At the root \(o\) and at every \(u\) of depth \(2h\),
\[
 (S_t f)(o)=1,\qquad (S_t f)(u)=\frac{2}{3}2^{-h} .
\]
Indeed a vertex at depth \(t\) must share the first \(h\) edges of \([o,u]\), giving \(2^{t-h}\) vertices. Thus the lower bound in (5) can hold with equality on the average and the same attenuated value on every branch. If \(K(x)=J^{1+\xi+o(1)}\), \(0\le\xi\le3d/2\), the right side of (5) can reach \(J\) only for \(2^h\le J^{\xi+o(1)}\), when
\[
 D_{2h}\le J^{2\xi+o(1)},\qquad 2\xi\le 3d<1/2+d.
\]

[PROVED] Hold \(r,L,A,b\) at depth \(t\). Write \(K_{v,j}^{r,L}\) for \(K_v\) with only \(S_t\) replaced by \(S_j\). For every dyadic rotation \(g\) of length \(m\ge0\),
\[
 K^{r,L}_{2,t+m}(gx)\ge K(x)\qquad(x\in S^2).
\]
Indeed \(g\mathcal G_t\subseteq\mathcal G_{t+m}\) by the triangle inequality on the tree and parity. For \(f=A^2 B_{z,r}\ge0\), the positive rotation sum for \(S_{t+m}f\) therefore dominates \((S_t f)\circ g^{-1}\). Integrate over \(B(gx,2r)\); the Clifford projection of the test cap can be dropped before the domination by invariance of \(S_{t+m}f\).

If \(v=2,3,4\), \(\|K^{r,L}_{v,t+m}-q_{t+m} b m_{vr}\|_2\ll (1+t+m)2^{m/2}\sqrt N r\), by the proof of 26Y (3) with \(S_{t+m}\). Thus for \(H>2q_{t+m} b m_{3r}\) the number of mutually \(r\)-separated centres with \(K^{r,L}_{2,t+m}>H\) is at most \(O((1+t+m)^2 2^m N/H^2)\), by cap inclusion and disjoint radius-\(r/3\) balls. For \(H=J^{1+\xi}\), \(0\le\xi\le3d/2\), the ratio of \(2^m N/H^2\) to the total number \(O(2^m)\) of such translates of one point is bounded below by a constant times
\[
 N/H^2=J^{1/2+d-2\xi}\ge J^{1/2-2d}.
\]

[PROVED] At \(8\mid t\), let \(S^\circ=(q_t-\lambda)P_0+\lambda I\), \(\lambda=\sqrt N\) or \(\lambda=1+3a\sqrt N/(t+3)\), \(0<a<1\) fixed (24B P2). Define \(K^\circ\) by replacing \(S_t\) by \(S^\circ\). Both controls commute with every Hecke sum and preserve positivity. At \(z\), \(D_z(r)=r\) and
\[
 K^\circ(z)\ge \lambda\langle B_{z,2r},B_{z,r}\rangle/m_r=\lambda/6,\qquad
 \frac{K^\circ(z)}{1+NL^2r D_z(r)}\gg_a \frac{J^{3/4-d}}{1+t}.
\]
Indeed \(H(v)\ge1\) by a nonzero integral coordinate norm, and \(v=e_3\) attains the infimum. Use \(A^2\ge bI\) on nonnegative inputs and the six disjoint Clifford pole caps. Thus the mixed-norm bound used in the S2 reduction fails for each control.

Moreover, every exact dyadic distance-eight branch \(g\) has \(gz\) of least \(\sqrt2\)-denominator exponent \(7\) or \(8\) (22, latitude D1.1a). Every atom \(u\) of \(A^2\Pi_C\delta_z\) has \(4m u\in R^3\) with \(m\) odd of absolute norm \(\le4L^2\), so its local dyadic denominator exponent is at most four. Hence \(u\ne gz\), and a differing coordinate of \(4m(\sqrt2)^8(u-gz)\) has nonzero integral norm. All conjugate unit-vector coordinates have magnitude at most one. Thus \(|u-gz|\gg 1/(2^8 L^2)>3r\) eventually. The scalar part then gives zero overlap, so for both controls
\[
 T_8K^\circ(z)=D_8(q_t-\lambda)b m_{2r}=o\big(2^4 K^\circ(z)\big).
\]

[PROVED] For every fixed \(d\), (3) gives the following equivalence with a same-depth persistence assertion. Write \(X_t=\mathcal U\cap\Omega_t\). Then
\[
\begin{aligned}
 \mathrm{S2}(d)\quad\Longleftrightarrow\quad
 &\forall\xi>0\ \exists t_0\ \forall t\ge t_0\ \forall x\in X_t:\\[-2pt]
 &K(x)>J^{1+\xi}\ \Longrightarrow\ P^{s(d)}\mathbf1_{C\Omega_t}(x)\ge J^{-\delta_d/2} .
\end{aligned}                                                       \tag{6}
\]
Indeed (3) makes the consequent impossible for large \(t\). Off \(\Omega_t\) the kernel is at most \(J\), and for \(D_x(r)\le J^{-1/2-3d/2}\) the mixed-norm bound gives \(K\le J^{1+o(1)}\). On \(\mathcal R\), \(c_x\asymp1\) and \(\mu_2=o(J)\).
Equivalently, by (3) and \(K\ge0\),
\[
 \mathrm{S2}(d)\quad\Longleftrightarrow\quad
 \sup_{x\in X_t}\big(K(x)-J^{\delta_d}P^{s(d)}K(x)\big)_+\le J^{1+o(1)}
 \qquad(\sup\varnothing:=0).
\]

[OPEN] For the exact \(S_t=\sum_{i\equiv t\ (2),\,0\le i\le t}H_{\mathfrak P^i}\) and the fixed source \(z=e_3\),
\[
 \exists d\in(0,1/10]\quad\forall\xi>0\quad\exists t_0\quad\forall t\ge t_0\quad\forall x\in X_t:\qquad K(x)\le J^{1+\xi}\ ?
\]
\[
 \exists d\in(0,1/10]:\qquad
 \sup_{x\in X_t}(a_t(x))_+\le J^{-1/4-d/2+o(1)}\ ?,\qquad
 (-1/4+d)-(-1/4-d/2)=3d/2 .
\]

[PROVED] With the fixed source \(z=e_3\), write \(F^{*}\) for the kernel in \(\mathtt{model.md}\) at \(\lambda=N^{2/5}\). For every fixed \(0<d\le1/10\) there are \(c_d>0,t_d\) such that for all \(t\ge t_d\) there exists \(x_t\in\mathcal U\cap\{F^{*}>J\}\) with
\[
 F^{*}(x_t)-J^{\delta_d}P^{s(d)}F^{*}(x_t)\ \ge\ c_d J^{1+2d/5}.
\]
Indeed the pole, odd operators, masses and variance bounds in the proof of (3) apply to \(F^*\). At the height-\(\lfloor t/5\rfloor\) centre of \(\mathtt{model.md}\), \(F^*(x_t)\gg N^{2/5}=J^{1+2d/5}\), whereas \(J^{\delta_d}P^{s(d)}F^{*}(x_t)\le J^{1+o(1)}\). The same family satisfies (5), the fixed-pole transfers (1)–(4) of \(\mathtt{odd.md}\), the mixed-norm and covering bounds, and \(\sup_y\nu_t^*(B(y,N^{-2/5}))\asymp N^{2/5}\). Thus these inequalities admit failure of (6) for every fixed \(d\) and of every critical-cap saving \(N^{-\tau}\), \(\tau>0\), upon replacing the parity-ball polynomial by this positive commuting operator.
