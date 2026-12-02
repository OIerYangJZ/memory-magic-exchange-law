[PROVED] **S1.** Let \(R=\mathbb Z[\sqrt2]\), \(K=\mathbb Q(\sqrt2)\), \(z=(0,0,1)\), \(C=\mathrm{Cliff}_1/\mathrm U(1)\), \(V_j=\mathcal H_j^C\), \(d_j=2j+1\), \(e_{j,x}=\Pi_{V_j}\delta_x\), \(N=2^t\), \(q_t=2N-1\). For even \(j\ge2\), the arithmetic identification at \(\mathfrak P^t\), \(\mathfrak P=(\sqrt2)\), is
\[
 f_{j,t}=\Pi_j(\mu_t-q_t\sigma)=\Pi_j\mu_t
     =Q_t(A_j)e_{j,z},\qquad
 A_j=3\Pi_C\pi_j(T)\Pi_C,\qquad
 Q_t(X)=2^{t/2}U_t(X/\sqrt8).
\]
Indeed the parity-ball word identity and the orbit multiplicity four give
\[
 Q_t(A_j)e_{j,z}=\frac1{24}\sum_{g\in\mathcal G_t}\Pi_j\delta_{gz}
 =\frac16\sum_{p\in D_t}\Pi_j\delta_p,\qquad
 \Pi_j\sigma=0
\]
by A1.2 and D1.1a. For the odd unnormalized degree-ten Hecke operator \(H=T_{(3)}\),
\[
 H\mu_t\notin\mathbb C\mu_t,\qquad
 \forall t\ \exists j_0(t)\ \forall j\in2\mathbb N,\ j\ge j_0(t):
 \quad H f_{j,t}\notin\mathbb C f_{j,t}.
\]
In fact \(X^2-2\) is irreducible modulo \(3\), and \(w=1+i+k\in\mathcal O\) has reduced norm \(3\). Its elementary divisors at \((3)\) have valuations \(0,1\), and \(w\) is a local unit at every other finite prime. The positive double coset therefore sends an atom of \(\mu_t\) at \(z\) to an atom at
\[
 R_wz=(2,-2,1)/3\notin R[1/2]^3,\qquad
 D_t\subset R[1/2]^3 .
\]
For the adjoint convention the same double coset contains \(\bar w\). Choose one representative \(u\) of each antipodal class in \(\operatorname{supp}(H\mu_t)\cup D_t\). The normalized degree-\(j\) Gram matrix of these evaluations has entries \(P_j(u\cdot v)\). For even \(j\to\infty\) it tends to the identity, since \(P_j(a)\to0\) for \(|a|<1\). The two antipodally combined coefficient vectors are linearly independent by the extra atom. Projection preserves their linear independence for sufficiently large even \(j\), and \(H\Pi_j=\Pi_j H\).

[PROVED] **S2.** Choose a joint orthonormal eigenbasis \(F_{j,b}\) of \(A_j\) and the self-adjoint odd Hecke operators on \(V_j\), with \(A_jF_{j,b}=\sqrt8\,u_{j,b}F_{j,b}\), \(|u_{j,b}|\le1\). Let \(B\) be any odd Hecke polynomial with eigenvalues \(b_{j,h}\ne0\) on \(V_j\). Its coefficients may depend on \(t,j,x\). Write \(I_J=2\mathbb N\cap[2,J]\). The amplified Cauchy bound for \(E_t(J;z,x)/N\) is
\[
 \mathcal M_t(J;x,B)=\sum_{j\in I_J}\frac1{d_j}
 \left(\sum_h\frac{|U_t(u_{j,h})F_{j,h}(z)|^2}{|b_{j,h}|^2}\right)
 \left(\sum_h |b_{j,h}F_{j,h}(x)|^2\right).
\]
The second factor equals \((B^*B\Pi_{V_j})(x,x)\). For \(B=\sum_\gamma c_\gamma\pi_j(\gamma)\) on \(V_j\), it equals \(\|B e_{j,x}\|^2\). Expansion gives sums of the degree-\(j\) kernel at pairs of translates of \(x\). For every such \(B\),
\[
 \frac{E_t(J;z,x)}{N}
 \ \le\ 
 L_t(J;x):=\sum_{j\in I_J}\frac1{d_j}
 \left(\sum_h |U_t(u_{j,h})F_{j,h}(z)F_{j,h}(x)|\right)^2
 \ \le\ \mathcal M_t(J;x,B).
\]
Indeed the first inequality is the triangle inequality in S1, and the second is Cauchy–Schwarz with the two factors above. Over all invertible diagonal matrices in this basis the infimum of \(\mathcal M_t\) equals \(L_t\): take \(|b_{j,h}|^2=(|U_t(u_{j,h})F_{j,h}(z)|+\epsilon)/(|F_{j,h}(x)|+\epsilon)\) and let \(\epsilon\downarrow0\).

[PROVED] **S3.** For any fixed \(\beta>0\), \(J_s=2^{s/\beta}\), and all sufficiently large \(t\),
\[
 \max_{s=t-1,t}\frac{L_s(J_s;z)}{J_s^2}\gg_\beta 1.
\]
Indeed for \(|u|\le1\),
\[
 U_t(u)^2+U_{t-1}(u)^2-2uU_t(u)U_{t-1}(u)=1,
 \qquad |U_t(u)|+|U_{t-1}(u)|\ge1 ,
\]
by the recurrence and \(U_0=1,\ U_{-1}=0\). Set
\[
 a_{j,s}=\sum_h |U_s(u_{j,h})|\,|F_{j,h}(z)|^2,\qquad
 w_j=\|e_{j,z}\|^2=d_j(1+2P_j(0))/3 .
\]
Then \(a_{j,t}^2+a_{j,t-1}^2\ge w_j^2/2\) and \(w_j\asymp d_j\) for large even \(j\). Summing through \(J_{t-1}\) yields
\[
 L_t(J_t;z)+L_{t-1}(J_{t-1};z)
 \ \ge\ \frac12\sum_{j\in I_{J_{t-1}}}\frac{w_j^2}{d_j}
 \ \gg J_{t-1}^2 .
\]
In particular for \(\beta>5/2,\ 0<\delta\le1/2\), on at least one \(s\in\{t-1,t\}\), uniformly in the odd amplifier,
\[
 \frac{2^s \mathcal M_s(J_s;z,B)}
 {J_s^2+2^s J_s^{3/2-\delta}}
 \gg_{\beta} J_s^{1/2+\delta}.
\]

[PROVED] **S4.** Put \(x_*=(1,\sqrt3,0)/2\), \(H_*=\{I,R_z(\pi)\}\subset C\). For \(w\in\mathcal O\setminus\{0\}\) with \(n=\operatorname{nrd}(w)\), \(m=N_{K/\mathbb Q}(n)\), its rotation \(R_w\) satisfies
\[
 R_w x_*=\pm x_*\quad\Longleftrightarrow\quad R_w\in H_*,
 \qquad
 R_w\notin H_*\quad\Longrightarrow\quad\sin d(x_*,R_w x_*)\gg m^{-1}.
\]
For noncentral \(w\) the equality \(R_w x_*=x_*\) would give \(\operatorname{Im}(w)\parallel x_*\), impossible since \(\sqrt3\notin K\). The equality \(R_w x_*=-x_*\) requires a half-turn with \(\operatorname{Im}(w)\perp x_*\), whence \(\operatorname{Im}(w)_1+\sqrt3\operatorname{Im}(w)_2=0\), so the rotation is \(R_z(\pi)\). Conversely these two rotations preserve the line. Set \(F=K(\sqrt3)\), \([F:\mathbb Q]=4\), \(d=x_*\cdot R_w x_*\). The coordinates of \(w\) belong to \(\frac12R\), so \(4nR_w\in M_3(R)\) and \(16n(1\pm d)\in\mathcal O_F\). Every conjugate of \(d\) lies in \([-1,1]\), since conjugation preserves both the unit length of \(x_*\) and the orthogonality of \(R_w\). Thus for \(R_w\notin H_*\),
\[
 1\le|\mathrm N_{F/\mathbb Q}(16n(1\pm d))|
 \le 16^4m^2 2^3 |1\pm d|,\qquad 1-d^2\ge1-|d|.
\]

[PROVED] **S5.** Let \(\mathscr R_L\) be one representative per coset \(gH_*\) in \(C\) and the odd prime correspondences of ideal norm \(q\le L\), \(L\ge2\). Take their integral quaternion representatives with reduced norm generating the respective prime ideal, and unit representatives for \(C\). With \(h_{j,y}=\Pi_j\delta_y/\sqrt{d_j}\) and even \(j\ge2\), the Gram matrix
\[
 G_{g,h}=\langle h_{j,gx_*},h_{j,hx_*}\rangle
 \quad(g,h\in\mathscr R_L)
 \qquad\text{satisfies}\qquad
 \|G-I\|_{\rm op}\ll L^3 j^{-1/2}.
\]
Indeed each prime correspondence has \(q+1\) right cosets modulo \(C\), and at most two prime ideals lie above any rational prime, so \(\#\mathscr R_L\ll L^2\). For distinct \(g,h\), \(g^{-1}h\notin H_*\) and its numerator \(\bar w_g w_h\) has reduced norm of absolute norm at most \(L^2\). By S4 and the Legendre Bernstein bound \((\sin\theta)^{1/2}|P_j(\cos\theta)|\ll j^{-1/2}\),
\[
 |G_{g,h}|\ll L j^{-1/2}.
\]
The absolute row-sum bound gives the assertion.
For \(0<\eta<1/6,\ L\le j^{1/6-\eta}\), let
\[
 W=\operatorname{span}\{h_{j,gx_*}:g\in\mathscr R_L\setminus C\}.
\]
Then
\[
 \inf_{v\in W}\frac{\|e_{j,x_*}-v\|_2^2}{\|e_{j,x_*}\|_2^2}
 \ \ge\ 1-O(j^{-3\eta}).
\]
Indeed \(h_{j,-y}=h_{j,y}\) and \(e_{j,x_*}=(\sqrt{d_j}/12)\sum_{c\in\mathscr R_L\cap C}h_{j,cx_*}\). The coefficient supports of \(v\) and \(e_{j,x_*}\) are disjoint. Squared norms of all linear combinations lie between \(1\pm\|G-I\|_{\rm op}\) times the squared Euclidean coefficient norm. This includes \(v=\sum_{\mathrm N\mathfrak l\le L}c_{\mathfrak l}T_{\mathfrak l}e_{j,x_*}\) over odd primes, since a projective unit has even reduced-norm valuation at \(\mathfrak l\) in every integral representative, whereas the prime correspondence has valuation one in its primitive representative.

[PROVED] **S5.1.** For even \(j\to\infty\) and \(2\le L\le j^{1/6-\eta}\) with fixed \(\eta>0\), there exists a unit vector \(p_j\in V_j\) with
\[
 |p_j(x_*)|^2\ge(1-O(j^{-3\eta}))\,d_j/12,\qquad
 (T_{\mathfrak l}p_j)(x_*)=0
 \quad(\mathfrak l\nmid 2,\ N\mathfrak l\le L).
\]
Indeed, for \(W_0=\operatorname{span}\{T_{\mathfrak l}e_{j,x_*}:\mathfrak l\nmid2,\ N\mathfrak l\le L\}\subset W\cap V_j\), take
\[
 p_j=\frac{(I-\Pi_{W_0})e_{j,x_*}}{\|(I-\Pi_{W_0})e_{j,x_*}\|}.
\]
Self-adjointness gives the vanishing. Moreover \(|p_j(x_*)|^2=\|(I-\Pi_{W_0})e_{j,x_*}\|^2\), and S5 gives \(\|e_{j,x_*}\|^2\ge(1-O(j^{-3\eta}))d_j/12\).

[PROVED] **S6.** For the scalar control \(\widetilde A_j=2I\), the arithmetic identification S1 fails already at \((t,j)=(1,4)\), where \(A_4=1/2\) on \(V_4\) by application to \(x_1^4+x_2^4+x_3^4-3/5\). All genuine odd operators still commute with \(\widetilde A_j\). For \(4\mid t\), \(U_t(2/\sqrt8)=\pm1\), so that \(\widetilde E_t(J;z,z)=N\sum_{j\in I_J}w_j^2/d_j\asymp NJ^2\). For the tilted control of C4.1, \(d\rho_t=(1+b B_t/\|B_t\|_\infty)d\nu,\ 0<b<1,\ \nu=(1+\lambda/3)\mu_{\rm KM}\), with \(B_t\) the shell polynomial, S1 requires the finite atomic evaluation measure \(\sum_h |F_{j,h}(z)|^2\delta_{\sqrt8 u_{j,h}}\), whereas \(w_j\rho_t\) is absolutely continuous. Its modeled pole energy obeys
\[
 \sum_{j\in I_J}\frac{w_j^2}{d_j}
 \left|\int Q_t\,d\rho_t\right|^2
 =\left(1+\frac{3b\sqrt N}{t+3}\right)^2\sum_{j\in I_J}\frac{w_j^2}{d_j}
 \gg_b \frac{NJ^2}{(t+3)^2}\qquad(t\ge2,\ J\to\infty)
\]
by shell orthogonality. Both controls exceed \(N^{o(1)}(J^2+NJ^{3/2-\delta})\) at \(J=N^{1/\beta}\), \(\beta>5/2,\ 0<\delta\le1/2\), along \(4\mid t\).
