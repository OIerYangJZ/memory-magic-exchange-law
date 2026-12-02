[PROVED] Put \(q=2N-1\), \(\mu=\tfrac16\sum_{p\in D_t}\delta_p\), \(J=N^{4/11}\), \(a=J^{-1}\), \(I_h=\{\phi:|\phi|_{2\pi}\le h\}\), \(m(d\phi)=d\phi/(2\pi)\). Let \(k_{16}(p,v)\) be the kernel of \(C_a^{16}\), and put
\[
 \begin{aligned}
 H^{U}_{J,x}(p,p')&=\int_U k_{16}(p,R_x(\phi)p')\,dm(\phi),\qquad U\subset\mathbb R/2\pi\mathbb Z,\\
 \mathcal B_x&=\{(p,p')\in\mathcal A_x:d_t^\uparrow(p,p')>N^{-7/20}\},\\
 T_h(x)&=\tfrac1{36}\sum_{(p,p')\in\mathcal B_x}H^{I_h^c}_{J,x}(p,p')
              -(1-h/\pi)q^2 .
 \end{aligned}                                                        \tag{1}
\]
Here \(\mathcal A_x\) is the R6 relation, including the unequal folded-latitude, angular, \(L_x\) and \(\Phi_x\) restrictions; \(R_t^*(x)=\tfrac1{36}\sum_{\mathcal A_x}H^{S^1}_{J,x}\). Define the nonnegative errors
\[
 D_x^{(0)}=\tfrac1{36}\sum_{(p,p')\notin\mathcal A_x}H^{S^1}_{J,x}(p,p'),\qquad
 D_x^{(1)}=\tfrac1{36}\sum_{(p,p')\in\mathcal A_x\setminus\mathcal B_x}H^{S^1}_{J,x}(p,p') ,
\]
with both sums inside \(D_t^2\). Then for \(0\le h\le\pi\), with \(\mathcal T_t\) of \(\mathtt{bands.md}\),
\[
 -D_x^{(0)}-O(h\mathcal T_t^2J^2)
 \ \le\ R_t^*(x)-q^2-T_h(x)
 \ \le\ D_x^{(1)}+O(h\mathcal T_t^2J^2).                            \tag{2}
\]
In particular \(h=N^{-37/132}\), \(\mathcal T_t\le N^{1/2+o(1)}\) give the following equivalence on any \(X_t\subseteq S^2\), at the precision of R1:
\[
 \sup_{x\in X_t}(R_t^*(x)-q^2)\le N^{16/11+o(1)}
 \quad\Longleftrightarrow\quad
 \sup_{x\in X_t}T_h(x)\le N^{16/11+o(1)}.                           \tag{3}
\]

With \(S(x)=\iint H_{J,x}^{S^1}\,d\mu\,d\mu-q^2\), one also has
\[
 \int_{S^2} S(x)d\sigma(x)\ll \mathcal T_t^2J,\qquad
 \mathcal T_t\le N^{1/2+o(1)}
 \ \Longrightarrow\quad
 \sigma\{x:R_t^*(x)-q^2>N^{16/11-\epsilon}\}
 \le N^{-1/11+\epsilon+o(1)}.                                       \tag{3a}
\]

*Proof.* The constant marginal of \(k_{16}\) is one. Self-adjointness of \(C_a\) and commutation with \(R_x(\phi)\) give, with \(F=C_a^8\mu-q\),
\[
 \iint H^U_{J,x}\,d\mu\,d\mu-q^2 m(U)
   =\int_U \langle F,U_{R_x(\phi)}F\rangle_{L^2(\sigma)}\,dm(\phi).
\]
By the fourfold word identity,
\(\|F\|_2\le\mathcal T_t\|C_a^8\delta_z-1\|_2\ll \mathcal T_t J\).
The centered integral over \(I_h\) therefore has absolute value \(O(h\mathcal T_t^2J^2)\). Subtracting it from the left-hand difference in (2) leaves the integral over \(I_h^c\) of pairs in \(\mathcal A_x\setminus\mathcal B_x\), minus the integral over \(I_h\) of pairs outside \(\mathcal A_x\), both with factor \(1/36\). Positivity proves (2). For the pure state sum, the V2 and V3 deletions cost \(D_x^{(0)}\le N^{16/11+o(1)}\). In their lattice estimates the weighted row sum is \(\sum_p J/\max(J^{-1},|x\times p|)\ll JN^{1+o(1)}\) directly by (12) of \(\mathtt{packets.md}\) and dyadic summation. Thus V1 and the folded-gap estimate M3 cost \(N^{o(1)}(NJ+N^3J N^{-21/11})\); V3 costs \(N^{o(1)}NJ(1+N N^{-10/11})\), both at most \(N^{16/11+o(1)}\). The angular deletion has zero kernel. Equation (7) of \(\mathtt{packets.md}\) gives \(D_x^{(1)}\le N^{191/132+o(1)}\) with the stated operator bound. Also \(hNJ^2=N^{191/132}\). This proves (3), including the compensation \((h/\pi)q^2\). For (3a) let \(b_j\) be the multipliers of \(C_a\). In the K1 expansion the addition formula and the word operator on degree \(j\) give
\[
 (2j+1)\int_{S^2}\!\left|\int P_j(x\cdot p)d\mu(p)\right|^2d\sigma(x)
 =\|\operatorname{proj}_j\mu\|_2^2/(2j+1)\le\mathcal T_t^2\qquad(j\ge1).
\]
Moreover \(\sum_{j\ge0} b_j^{16}=\int H_{J,x}^{S^1}(z,z)\,d\sigma(x)\ll J\) by the diagonal bound \(J/\max(J^{-1},|x\times z|)\). Therefore \(\int S\ll\mathcal T_t^2 J\); \(R_t^*-q^2\le S\), \(S\ge0\), and Markov gives (3a). \(\square\)

[PROVED] For the sharp positive-even-degree kernel \(L_J\) of (9) of \(\mathtt{packets.md}\), uniformly for \(J_0\le J\le N^{2/5}\),
\[
 NJ\ll \sum_{g\in\mathcal G_t}L_J(x\cdot gy,x\cdot gy)\le NJ N^{o(1)},\qquad
 NJ\ll \sum_{p\in D_t}L_J(x\cdot p,x\cdot p)\le NJ N^{o(1)}.       \tag{D}
\]
At \(J=N^{2/5}\) the sharp threshold for absorbing the true diagonal in \(N^{1+o(1)}J^{3/2-\delta}\) is \(\delta=1/2\).

*Proof.* The upper bounds follow from (13) of \(\mathtt{packets.md}\), including its bound \(L_J(u,u)\ll H_{J}(u,u)\). Write \(u=\cos\theta\), \(m=\lfloor J\rfloor\), \(F_m(s)=m^{-2}|\sum_{a=0}^{m-1}e^{ias}|^2\). With multiplicity in the following four terms set
\[
 V(\cos\phi)=\sum_{b\in(\theta,-\theta,\pi-\theta,\theta-\pi)} F_m(\phi-b).
\]
Invariance under \(\phi\mapsto-\phi\) and \(\phi\mapsto\pi-\phi\) makes \(V\) an even polynomial of degree \(<m\) in \(\cos\phi\). Moreover \(V(u)\ge1\) and \(\|V\|_{L^2(du/2)}^2\ll1/m\), since \(V^2\le4\sum_b F_m(\phi-b)^2\le4\sum_b F_m(\phi-b)\) and \(F_m\) has circle mean \(1/m\). Expand \(V\) in the orthonormal even Legendre polynomials \(\sqrt{2j+1}P_j\). Cauchy–Schwarz gives \(1\le\|V\|_2^2(1+L_J(u,u))\), hence \(L_J(u,u)\gg J\) for sufficiently large \(J\), uniformly in \(u\). There are \(\asymp N\) diagonal indices in either sum. \(\square\)

[PROVED] Let \(e=N^{-2/5}\), \(2\le J\le N^{2/5}\), \(\tau=31/4520\). For a finite family \(\mathcal F\) of critical caps of any fixed multiple of radius \(e\), with centres \(z_F\), put
\[
 v_F=\max(J^{-1},|x\times z_F|),\qquad
 \mathcal D(\mathcal F)=\bigcup_{F\in\mathcal F}(D_t\cap F)^2 .
\]
Uniformly in \(x\) and in the selection of \(\mathcal F\) by its occupancies,
\[
 \sum_{(p,p')\in\mathcal D(\mathcal F)}
   \left(H_{J,x}^{S^1}(p,p')+|L_J(x\cdot p,x\cdot p')|\right)
 \ll J N^{4/5-2\tau+o(1)} \sum_{F\in\mathcal F}v_F^{-1}.           \tag{F}
\]
At \(J=N^{4/11}\), \(\sum_F v_F^{-1}\le N^{16/55+2\tau-\epsilon}\) allows deletion of every such pair from (1) at cost \(N^{16/11-\epsilon+o(1)}\). In particular this applies to the \(\lfloor N^{16/55+2\tau-\epsilon}\rfloor\) most occupied cells in any finite critical-cap mesh with \(|x\times z_F|\ge c_0>0\). At \(J=N^{2/5}\) the corresponding sufficient bound at fixed source for an error \(N^{1-\epsilon+o(1)}J^{3/2-\delta}\) is \(\sum_F v_F^{-1}\le N^{2/5-2\delta/5+2\tau-\epsilon}\).

*Proof.* Bounded coverings extend S4ga to each fixed radius multiple. Thus \(|D_t\cap F|^2\le N^{4/5-2\tau+o(1)}\). On \(F\), \(\max(J^{-1},|x\times p|)\asymp v_F\) because \(e\le J^{-1}\). The diagonal majorant for the sharp kernel and the compact-kernel bound in (6), (9) of \(\mathtt{packets.md}\) bound both kernels by \(O(J/v_F)\). Sum over \(F\). The two budgets follow by substitution; fixed factors in \(\sum_F v_F^{-1}\) are absorbed in \(N^{o(1)}\). \(\square\)

[PROVED] Let \(e=N^{-2/5}\), \(J\in\{N^{4/11},N^{2/5}\}\). There are sets \(Y_t\subseteq D_t\), \(|D_t\setminus Y_t|=o(N)\), with
\[
 \sup_z|Y_t\cap B(z,s)|\le N^{1+o(1)}s^2\quad(e\le s\le1).
\]
For every \(x\in S^2\), including the cubic minor centre \(x_*\) of R4, and a fixed sufficiently small \(c>0\),
\[
 \frac1{36}
 \sum_{\substack{p,p'\in Y_t,\ 0<d(p,p')\le ce\\
 |x\cdot p|,|x\cdot p'|\le9/10,\ d_t^\uparrow(p,p')>N^{-7/20}}}
 H_{J,x}^{S^1}(p,p')\gg N^2e^2J.                                   \tag{4}
\]
At \(J=N^{4/11}\) (4) also holds on intersecting the relation with \(\mathcal A_x\) under the R1 deletion bound. The two exponents in (4) are
\[
 6/5+4/11=86/55=16/11+6/55,\qquad
 N^2 e^2 J=NJ^{3/2}\quad(J=N^{2/5}).                                \tag{5}
\]
In particular deleting all such pairs at the critical scale and charging their absolute mass to an \(N^{1+o(1)}J^{3/2-\delta}\) error requires \(\delta\le0\).

*Proof.* Use the initial truncation \(S_t\) of (1) of \(\mathtt{obstructions.md}\) for \(Y_t\). It discards at most \(2N/\log(2N)\) states by the integral quotient count. Cover larger caps by \(O((s/e)^2)\) critical caps. Signed coordinate symmetry gives \(\sum_{p\in D_t} pp^{\mathsf T}=|D_t|I/3\); hence \(\gg N\) points of \(Y_t\) have \(|x\cdot p|\le9/10\), uniformly in \(x\). Partition the sphere by nearest points of a maximal \(ce/3\)-separated net, with a fixed rule for ties. Disjoint \(ce/6\)-caps give \(O(e^{-2})\) cells of diameter \(\le ce\). The sum of squared occupancies for these belt points is \(\gg N^2e^2\). The state diagonal has \(O(N)\) pairs, and (5) of \(\mathtt{packets.md}\) removes at most \(N^{19/20+o(1)}\) further pairs.

If \(d(p,p')\le ce\) and \(|\phi|\le c/J\), then \(d(p,R_x(\phi)p')\le2c/J\). For \(c\le1/16\), restriction of the fifteen intermediate points in \(C_a^{16}\) to \(B(p,a/4)\) gives
\[
 k_{16}(p,R_x(\phi)p')\ge
 \sigma(B(p,a/4))^{15}\,\sigma(B(p,a))^{-16}\gg J^2 .
\]
Integration on this arc gives \(H_{J,x}^{S^1}\gg J\). At the R6 scale, subtracting the positive mass \(D_x^{(0)}\le N^{16/11+o(1)}\) preserves (4) since \(86/55>16/11\). Equation (5) gives the last assertion. \(\square\)

[PROVED] Put \(s\in\{5/13,4/11\}\), \(r=N^{-s}\),
\[
 \begin{aligned}
 \mathcal C_s&=\{x:D_x(r)\le N^{2s-1}\},\\
 \mathcal L_s&=\{x:\exists w\in\mathcal O\setminus K, r^2\sqrt{M_w}+|R_wx-x|^2M_w\le N^{s-1}\},\qquad
 M_w=\mathrm N_{K/\mathbb Q}(\mathrm{nrd}(w)).
 \end{aligned}
\]
Then \(\sup_{\mathcal C_s\cup\mathcal L_s}\#(D_t\cap B(x,r))\le N^{s+o(1)}\). The cubic direction \(x_*=(b^2-1,b,1)/|(b^2-1,b,1)|\), \(b^3=b+1\), lies outside both sets for all sufficiently large \(t\).

*Proof.* The count follows from C1 and L1 since \(NrN^{2s-1}=N^s\). The real root \(b\) has degree three over \(K\) by the rational root test and coprime degrees. For an integral \(a\ne0\), the field norm of \(a_0+a_1b+a_2b^2\ne0\) gives \(1\ll H(a)^3d_{x_*}(a)^2\), where \(H(a)=|a||a^\bullet|\) and \(d_{x_*}(a)=|a\times x_*|/|a|\). Indeed at each complex root of the cubic the linear form vanishes on \((b^2-1,b,1)\), and the three factors over the other real place of \(K\) are \(O(|a^\bullet|)\). Thus \(D_{x_*}(r)\gg \inf_{H>0}(Hr+H^{-1/2})\gg r^{1/3}\gg N^{2s-1}\). For \(v=\operatorname{Im}w\), \(2v\in\mathfrak o^3\) and
\[
 |R_wx_*-x_*|^2M_w
 =4|v_1|^2 n_2 d_{x_*}(2v)^2
 \gg (|v_1||v_2|)^{-1}\ge M_w^{-1/2},
 \quad n_i=\sigma_i(\mathrm{nrd}(w)).
\]
Here \(|v_2|^2\le n_2\). Consequently \(r^2\sqrt{M_w}+|R_wx_*-x_*|^2M_w\gg r\gg N^{s-1}\). \(\square\)

[PROVED] Write \(\mathcal M_t\) for the R4 major set and \(X_t=S^2\setminus(\mathcal M_t\cup\mathcal L_{4/11})\). The implications to rates for the following residual inequalities are
\[
 \begin{aligned}
 \max_j(P_j^{\rm far}-B_j^2/H)\le N^{10/13+o(1)}
    &\ \Longrightarrow\ (0,13/5)\subseteq\mathfrak R_2,\\
 \sup_{x\in X_t} T_{N^{-37/132}}(x)\le N^{16/11+o(1)},\quad
 \mathcal T_t\le N^{1/2+o(1)}
    &\ \Longrightarrow\ (0,11/4)\subseteq\mathfrak R_2 .              \tag{6}
 \end{aligned}
\]
In the first implication only those bands meeting a radius-\(N^{-5/13}\) cap around a centre outside \(\mathcal C_{5/13}\cup\mathcal L_{5/13}\) in the G5 bulk charts need be tested. For the sharp square function let
\[
 E_t^{\rm rem}(J;x,y)=
 \begin{cases}
 E_t^{\rm far}(J;x,y),&N^{1/3}\le J\le N^{2/5},\\
 E_t(J;x,y),&\text{otherwise},
 \end{cases}                                                        \tag{7}
\]
with the nonconstant signed kernel of (9) of \(\mathtt{packets.md}\). For \(0<\delta<7/60\), \(\mathrm{SF}(\delta)\) is equivalent to its same all-scale inequality for \(E_t^{\rm rem}\). Put \(\beta=5/2+\delta\), \(J_\beta=N^{1/\beta}\), and write \(\mathfrak R\) for the full exchange rates. Then
\[
 0<\delta<7/60,\qquad
 \sup_{x,y} E_t^{\rm far}(J_\beta;x,y)\le J_\beta^{4+o(1)}
 \quad\Longrightarrow\quad (0,\beta)\subseteq\mathfrak R .
\]
In particular for \(\delta=1/10\) it suffices to prove the signed far-pair bound \(N^{20/13+o(1)}\) at \(J=N^{5/13}\).

*Proof.* Both equivalences of residual one-sided tests allow the additional deletions at the strict power margins of the nonexceptional packet estimate and (F), respectively. The G5 deletions of (4) of \(\mathtt{packets.md}\) cost \(N^{10/13-1/156+o(1)}\). The G3 Fourier reduction and the Fejér inequality yield the cap bound \(N^{5/13+o(1)}\) on the required centres. At the other centres use C1 and L1. For R6 apply (3), then R1 and the compact-kernel lower bound for the degree square function. On \(X_t\) the cap majorant gives
\(O(NJ^{-2}+J^{-1}N^{8/11+o(1)})=N^{4/11+o(1)}\).
Use R4, C1 and L1 on the complement. In both cases the depth-\(t\) cap bound \(N^{s+o(1)}\) yields the Gibbs sum \(\sum_t 2^{-(1/\alpha-s)t+o(t)}<\infty\) for \(\alpha<1/s\). For (7) the absolute difference on the specified window is \(\le J N^{203/180+o(1)}\) by the integral packet estimate and the cap bound (12) of \(\mathtt{packets.md}\). Indeed for \(r_p\asymp v\) the off-diagonal shell is bounded by
\[
 N^{o(1)}(J/v)\min(N^{19/20},N^{73/60}v^{3/2})
 \le JN^{(19/20)/3+(73/60)2/3+o(1)},
\]
and the diagonal by \(JN^{1+o(1)}\). Since \((1/3)(1/2-\delta)>23/180\), the error is \(O(NJ^{3/2-\delta})\) with a strict power margin, so the polynomial logarithmic allowance in SF is preserved in both directions. At \(J_\beta\) this gives \(E_t\le J_\beta^{4+o(1)}\) from the far-pair hypothesis, since \(NJ_\beta^{3/2-\delta}=J_\beta^4\). The even Legendre cap majorant A2.2, at dyadic degree \(D\asymp J_\beta\), \(D\le J_\beta/2\), gives \(O(NJ_\beta^{-2})+J_\beta^{-1}\sqrt{E_t}\,O(1)\le J_\beta^{1+o(1)}\) uniformly in both endpoints. Fixed radius multiples use a bounded cap cover. Include the opposite-parity ball at \(t-1\), then apply the same Gibbs sum with \(s=1/\beta\) in every round. \(\square\)

[OPEN] For \(J=N^{5/13}\), on the complete unweighted orbit,
\[
 \max_j (P_j^{\rm far}-B_j^2/H)_+\le N^{10/13+o(1)} .
\]
Under \(\mathcal T_t\le N^{1/2+o(1)}\), only \(N^{4/13+\eta+o(1)}\) exceptional bands from (2) of \(\mathtt{bands.md}\) remain to be tested, for any fixed \(0<\eta<1/156\).

[OPEN] For \(J=N^{4/11}\), on the complete unweighted orbit,
\[
 \sup_{x\in X_t}\big(T_{N^{-37/132}}(x)\big)_+\le N^{16/11+o(1)} .
\]
For the original R6 domain take \(S^2\setminus\mathcal M_t\) in place of \(X_t\). Without the rotation cut or an operator-norm hypothesis, the original R6 inequality is equivalent by (14) of \(\mathtt{packets.md}\) to
\[
 \sup_{x\notin\mathcal M_t}\left(\tfrac1{36}
 \sum_{\substack{(p,p')\in\mathcal A_x\\d_t^\uparrow(p,p')>N^{-37/100}}}
 H^{S^1}_{J,x}(p,p')-q^2\right)_+\le N^{16/11+o(1)} .
\]

[OPEN] For the signed far-pair sum (7) of the complete unweighted orbit,
\[
 \exists\,\delta\in(31/1808,7/60),\ B,C<\infty\quad
 \forall\,t\in\mathbb N_0,\ J\ge2,\ x,y\in S^2:\quad
 E_t^{\rm rem}(J;x,y)\le C(1+t+\log(2+J))^B(J^2+NJ^{3/2-\delta}) .
\]

[PROVED] For \(J=\lfloor N^{2/5}\rfloor\), the class of positive fixed-source measures of mass \(N\) satisfying
\[
 \mu(B)=(1+o(1))N\sigma(B)\quad\text{uniformly in caps } B,\qquad
 \sup_{m\ge1,y}|A_m(\mu;y)|\le\sqrt N
\]
has optimal uniform exponent \(2\) in \(\sup_yE(\mu;J,y)\ll NJ^\kappa\). For unweighted subsets of the genuine integral support with total mass \(|D_t|-o(N)\) and cap counts \(\ll Nr^2N^{o(1)}\) at \(e\le r\le1\), the optimal uniform upper exponent of the G5 excess with its own band-mass subtraction is \(11/13\), also after the deletion (4) of \(\mathtt{packets.md}\). With the single-degree bounds \(N^{1/2+o(1)}\) through any prescribed polynomial degree cutoff and the true-shell operator bound \(\mathcal T_t\le(t+1)\sqrt N\), positive weights \(1+o(1)\) on that same support permit \(E\gg NJ^{3/2}\) at the cubic minor centre. Thus an implication invariant under these weights has \(\delta\le0\) in \(E\le N^{o(1)}(J^2+NJ^{3/2-\delta})\).

*Proof.* Summing \((2m+1)N\) gives \(\kappa\le2\); (2) of \(\mathtt{obstructions.md}\) attains \(2\) at any prescribed centre. Its (1) supplies the unweighted G5 configuration, including volume-exponent occupancy at all radii \(\ge N^{-2/5}\). Conversely each accepted G5 row for such a subset has \(O(N^{3/13+o(1)})\) entries by the cap bound at radius \(O((\log N)/J_G)\), allowing eight rotations of the cap centre. Multiplying by \(N^{8/13+o(1)}\) rows and the bounded kernel gives the matching upper exponent for any pair deletion. Here \(J_G=N^{5/13}\). Its (3) supplies the weighted fixed-support configuration. The two obstructions are unchanged at their displayed lower exponents by the deletions (4) and (9) of \(\mathtt{packets.md}\): the absolute bounds pass to restrictions, or multiply by at most \((\sup_p w_p)^2\) at the fixed source for the lifted relation, and \(N^{13/12}J=o(NJ^{3/2})\) at this \(J\) (also \(N^{203/180}J=o(NJ^{3/2})\)). \(\square\)
