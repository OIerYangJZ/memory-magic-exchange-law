[CONDITIONAL: supplied S2 arithmetic Hecke realization] Let \(F=\mathbb Q(\sqrt2)\), \(R=\mathbb Z[\sqrt2]\), \(\mathfrak P=(\sqrt2)\), \(D=(-1,-1)_F\), \(\mathcal O=R+R(1+i)/\sqrt2+R(1+j)/\sqrt2+R(1+i+j+k)/2\), \(z=k\). Write \(C\) for the order-24 projective unit group, \(R_w\) for quaternionic rotation at the first embedding, and \(\pi(R)f(x)=f(R^{-1}x)\). The arithmetic data of S2 (24B L2–L5 and the parity-ball identity) are
\[
 \begin{gathered}
 D\otimes F_v=M_2(F_v)\quad(v<\infty),\qquad
 \#\mathrm{Cl}_{\rm right}(\mathcal O)=1,\qquad
 \#\mathcal O^{\operatorname{nrd}=1}=48,\\
 H_{\mathfrak a}
 =\frac1{48}\sum_{\substack{w\in\mathcal O\ {\rm primitive}\\
                        \operatorname{nrd}w=m}}\pi(R_w)
 \quad((m)=\mathfrak a,\ m\gg0,\ (\mathfrak a,\mathfrak P)=1),\\
 S_t=\frac1{24}\sum_{g\in G_t}\pi(g)
     =\frac1{48}\sum_{\operatorname{nrd}w=n_t,\ w\in\mathcal O}\pi(R_w),
 \qquad
 \#\{g\in G_t:gz=y\}=4\,\mathbf1_{D_t}(y),\\
 D_t=\{X/(\sqrt2)^t:X\in R^3,\ X\cdot X=2^t\}.
 \end{gathered}
\]
Here \(G_t\) consists of the projective dyadic words of tree distance \(\le t\) congruent to \(t\bmod 2\), \(n_{2a}=2^a,\ n_{2a+1}=(2+\sqrt2)2^a\). The primitive operators are the spheres of the \((\mathrm N\mathfrak l+1)\)-regular local trees, with local distances \(v_{\mathfrak l}(\mathfrak a)\), acting on \(C\)-invariants. Distinct prime operators commute and \(S_t1=q_t1\), \(q_t=2^{t+1}-1\).

[CONDITIONAL: supplied S2 spectral interval and amplifier size] On \(\mathcal H_j(S^2)^C,\ j>0\), the supplied S2 spectral data (24B L3, L5) are
\[
 \operatorname{spec}(H_{\mathfrak P}/\sqrt8)\subset[-1,1],\qquad
 S_t=2^{t/2}U_t(H_{\mathfrak P}/\sqrt8).
\]
For the odd-prime set \(\mathcal P=\{\mathfrak l\nmid2:\ L\le \mathrm N\mathfrak l\le2L\}\) of prime ideals, \(p=|\mathcal P|\asymp L/\log L\) and \(b=\sum_{\mathfrak l\in\mathcal P}(1+\mathrm N\mathfrak l)\asymp L^2/\log L\).

[CONDITIONAL: supplied S2 localization, baseline and rate reduction] Write \(\sigma\) for probability area, \(m_s=s^2/4\), \(B_{x,s}=\Pi_C\mathbf1_{|\,\cdot-x|\le s}\), \(A=\sum_{\mathfrak l\in\mathcal P}H_{\mathfrak l}\), \(A^\circ=(I-P_0)A\), \(P_0\) the constant projection. With \(0<d\le1/10,\ \beta=5/2+d,\ N=2^t,\ J=N^{1/\beta},\ r=1/J,\ L=J^{d/4}\), define
\[
 \begin{gathered}
 \mathcal R=\{x\in S^2: |R_wx-x|>4r\ \text{for all }w\in\mathcal O\setminus F,\
               |\mathrm N\operatorname{nrd}w|\le4L^2\},\\
 D_x(r)=\inf_{0\ne v\in R^3}|v|\,|v'|\big(r+|v\times x|/|v|\big),\qquad
 \mathcal U_t=\mathcal R\cap\{D_x(r)>J^{-1/2-3d/2}\},\\
 c_x=\frac{\|A^\circ B_{x,2r}\|_2\|A^\circ B_{z,r}\|_2}{b m_r},\qquad
 a_t(x)=\frac{\langle A^\circ B_{x,2r},U_t(H_{\mathfrak P}/\sqrt8)A^\circ B_{z,r}\rangle}
                  {\|A^\circ B_{x,2r}\|_2\|A^\circ B_{z,r}\|_2},\\
 K_t(x)=\frac{\langle B_{x,2r},A^2 S_t B_{z,r}\rangle}{b m_r},\qquad \mu=q_t b m_{2r}.
 \end{gathered}
\]
Here \(v'\) is the conjugate at the second embedding. The supplied conclusions (24B L4–L5, P4 and 26Z (1)–(2)) are
\[
 \begin{gathered}
 K_t=\mu+c_x\sqrt N\,a_t,\qquad c_x=1/6+o(1)\quad(x\in\mathcal R),\\
 0\le K_t(x)\ll N^{o(1)}(1+NL^2rD_x(r))\quad(x\in S^2),\qquad
 \sup_{\mathcal R}a_t\le J^{-1/4+d+o(1)},\\
 \mathrm{S2}(d)\quad\Longleftrightarrow\quad
 \sup_{\mathcal U_t}a_t\le J^{-1/4-d/2+o(1)},\qquad
 \mathrm{S2}(d)\quad\Longrightarrow\quad (0,5/2+d)\subset\mathfrak R_2 .
 \end{gathered}
\]
Here \(\mathfrak R_2\) is the set of two-round exchange rates.
