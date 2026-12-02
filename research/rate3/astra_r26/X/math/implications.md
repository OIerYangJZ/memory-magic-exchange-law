[PROVED] **(1)** \(\displaystyle N=2^t,\quad c=\frac25,\quad a=\frac5{13},\quad b=\frac4{11},\quad l=\frac1{22},\quad u=(5/2+\varepsilon)^{-1}<c.\)
For \(s>0\) put
\[
 K_t(r)=\sup_x\#(D_t\cap B(x,r)),\qquad
 D_t=(\sqrt2)^{-t}\{X\in\mathbb Z[\sqrt2]^3:X\cdot X=2^t\},\qquad
 K(s,v):\quad K_t(N^{-s})\le N^{v+o(1)} .
\]
Write \(Z\preceq v\) for \(\limsup_t\log(1+[Z_t]_+)/\log N\le v\), and
\[
 C_\kappa=K(c,c-\kappa),\quad C_*=\exists\kappa\in(0,1/5)\ C_\kappa,\quad
 R(u):\quad (0,1/u)\subseteq\mathfrak R_2,\quad
 R_*=\exists u\in(0,c)\ R(u).
\]

[PROVED] **(2)** With the statistics and domains of 24A G3, 24B P4, 24C R6, 25D D0.6, 25E E2/E11, 25F (5), 25G (4)/(10), respectively, define
\[
\begin{array}{ll}
 G=\max_j(P_j^*-B_j^2/H), & A=\max_j\mathcal A_j,\quad V=\max_j V_j,\\
 B(d):\quad \sup_{x\in\mathcal R} a_t(x)\le J^{-1/4-d/2+o(1)},
     & J=N^{1/(5/2+d)},\quad L=J^{d/4},\\
 U_C=\sup_{x\notin\mathcal M_t}(R_t^*(x)-(2N-1)^2),
     & U_P=\sum_h(C_t(h)-L_t(h)),\\
 U_D=\sup_{x\in\mathcal R_t}\big(P_t(x)-(2M_t A_x-M_t^2)/m\big),
     & U_E=\max_j\mathcal T_j,\\
 U_F=\max_j(P_{j,k}-M_{j,k}),\quad k=\lfloor2t/13\rfloor,
     & U_X=\max_j X_j^*,\quad m_X=\lceil N^{3/8}\rceil,\\
 U_Q=\sup_{x\notin\mathcal M_t}(M_x(T)-C(T)),&
 \ell=N^{l+o(1)}\quad(25\mathrm G,\ (10)).
\end{array}
\]
Define \(P_i\) by the third column, \(S_i=P_i(u_i)\), \(W_i=\exists u\in[u_i,c)\ P_i(u)\), componentwise for rows 5 and 7. For \(i\ne2\) the meshes, deletions and left sides are fixed. \(P_2\) uses the varying mesh of P4. Write \(P(u)=(U_P\preceq2(b+u))\), \(E(u)=(U_E\preceq2u)\), \(Q(u)=(U_Q\preceq2(b+u)-l)\), \(X(u)=(U_X\preceq2u)\).

| \(i\) | \(u_i\) | \(P_i(u)\) | Exponents at \(u_i\) |
|---|---|---|---|
| 1 | \(a\) | \(G\preceq2u\) | \(2a=10/13\) |
| 2 | \(a\) | \(B(1/u-5/2)\) | \(-1/4-1/20=-3/10\) |
| 3 | \(b\) | \(U_C\preceq2(b+u)\) | \(4b=16/11\) |
| 4 | \(119/300\) | \(U_D\preceq6u-4c-1/3\) | \(67/150\) |
| 5 | \(b,a\) | \(P(u_P)\land E(u_E)\) | \(4b=16/11,\quad 2a=10/13\) |
| 6 | \(a\) | \(U_F\preceq2u-2/13\) | \(8/13\) |
| 7 | \(b,a\) | \(Q(u_Q)\lor X(u_X)\) | \(4b-l=31/22,\quad2a=10/13\) |

In row 5, \(S_5=P(b)\land E(a)\), \(W_5=(\exists u\in[b,c)\ P(u))\land(\exists u\in[a,c)\ E(u))\). In row 7 it is \(S_7=Q(b)\lor X(a)\), \(W_7=(\exists u\in[b,c)\ Q(u))\lor(\exists u\in[a,c)\ X(u))\).

[PROVED] **(3)** For \(u_i\le u<c\), with \(P_5,P_7\) taken branchwise,
\[
\begin{aligned}
 P_6(u)&\Longrightarrow E(u)\Longrightarrow P_1(u)\Longrightarrow X(u)\Longrightarrow K(a,u),\\
 Q(u)&\Longrightarrow P_3(u)\Longrightarrow K(b,u),\\
 P_4(u)&\Longrightarrow K(c,3u-2c)\Longrightarrow K(u,u),\\
 B(1/u-5/2)&\Longrightarrow K(u,u).
\end{aligned}
\]
Indeed, at \(e=a\), \(Q_F=2^{\lfloor2t/13\rfloor}\asymp N^{2/13}\) and \(D_j\le N^{8/13+o(1)}\) uniformly. By 25F (5) and 25E E9b,
\[
 V_j\le\sum_\chi V_{j,\chi}=Q_F(D_j+P_{j,k}-M_{j,k}),\qquad
 \left|\sqrt{V_j}-\sqrt{(\mathcal T_j)_+}\right|\le N^{79/208+o(1)}.
\]
Since \(79/208<a\), \(E(u)\iff V\preceq2u\). On the support of \(f(h/H)\), \(w_h\gg1/H\) by 25F Corollary 6. Consequently
\[
 A\ll V,\qquad |A-G|\le N^{79/104+o(1)},\qquad
 0\le U_X\le\max_j X_j\ll A
 \quad(24\mathrm A\ \mathrm{G3},\ 25\mathrm G\ (4)).
\]
By 25G (4),
\(K_t(N^{-a})\ll N^{3/8}+1+( [U_X]_++N^{79/104+o(1)})^{1/2}\).
For \(x\notin\mathcal M_t\), 25G's Gram inequality and 24C R1 give
\[
 R_t^*(x)-(2N-1)^2\le S(x)+N^{4b+o(1)}
 \le(\ell/4)(M_x(T)-C(T))+N^{4b+o(1)}.
\]
By 24C R1/R4,
\[
 K_t(x,N^{-b})\ll N^{1-2b}
   +N^{-b}\big([U_C]_+ + N^{4b+o(1)}\big)^{1/2},\qquad
 K_t(x,r):=\#(D_t\cap B(x,r)).
\]
On \(\mathcal M_t\) the bound is \(N^{b+o(1)}\). For row 4, 25D (5) gives on \(\mathcal R_t\)
\[
 A_x\le M_t+\sqrt{m\big([U_D]_++N^{c+o(1)}\big)}
 \le N^{3u-2c+o(1)}.
\]
Off \(\mathcal R_t\) the cap exponent is \(39/100\le3u-2c\). Cover a cap of radius \(N^{-u}\) by \(O(N^{2(c-u)})\) caps of radius \(N^{-c}\). Row 2 is 24B P4 with \(1-\beta/2=-1/4-d/2\).

[PROVED] **(4)** \(K(s,u)\Longrightarrow R(u)\land C_{c-u}\) for \(0<s\le u<c, 0<c-u<1/5\). Indeed \(N^{-c}\le N^{-u}\le N^{-s}\). For \(0<\alpha<\alpha'<1/u\), \(t\le\alpha' L\) gives \(O(2^{-L})\le N^{-s}\) for large \(L\). The two parts of the cap Gibbs sum in 24A C3 and 24B scale are bounded by
\[
 O(1)+8\sum_{t\ge1}2^{-(1/\alpha-u)t+o(t)},\qquad
 O\!\left(2^L\sum_{t>\alpha'L}2^{-t/\alpha}\right).
\]

[PROVED] **(5)** \(K(b,u)\Longrightarrow U_X=0\ (t\gg1)\) for \(u<3/8\). In one band a folded arc of length \(1/H\) lifts to at most eight sets of diameter \(O(N^{-a})\le N^{-b}\), since \(|p_3|\le1/\sqrt3+o(1)\). Their total count is \(O(N^{u+o(1)})<m_X\). Every positive summand of \(X_j\) would give an arc with more than \(m_X\) entries. In particular
\[
 Q(b)\Rightarrow S_3\Rightarrow X(a),\quad S_7\iff X(a),\quad
 S_3\Rightarrow S_2,\qquad S_i\Rightarrow B(5/338)\quad(1\le i\le7).
\]
For the last two implications use (3) and the exponent inequalities in \(\texttt{amplifier.md}\).

[PROVED] **(6)** \(z\in D_{\lfloor t/22\rfloor}\subset\mathcal M_t\). If \(F(x)=R_t^*(x)-(2N-1)^2\), then
\[
 U_C=\sup_{x\notin\mathcal M_t}F(x),\qquad
 P(u)\iff F(z)\preceq 2(b+u)
 \quad(24\mathrm C\ \mathrm{R1,R3};\ 25\mathrm E\ \mathrm{E1,E2}).
\]
Thus \(\sup_x F(x)\preceq2(b+u)\ \Rightarrow\ P_3(u)\land P(u)\). At \(z\), 24C R4 gives \(K_t(z,N^{-b})\le N^{b+o(1)}\).

[PROVED] **(7)** \(\displaystyle W_2\iff C_*,\qquad \bigvee_{i=1}^7(S_i\lor W_i)\iff W_2,\qquad W_2\Longrightarrow R_*.\)
Indeed (3)–(4) imply \(W_i\Rightarrow C_*\) for each \(i\), and \(\texttt{amplifier.md}\) gives \(C_*\Rightarrow W_2\).
For arbitrary sentences \(F_1,F_2,T\),
\[
 (F_1\Rightarrow T)\land(F_2\Rightarrow T)\iff((F_1\lor F_2)\Rightarrow T).
\]
If \(F_i\Rightarrow R_*\) for both \(i\), then \(R_*\) is a weakest common consequence among all sentences implying \(R_*\); \(F_1\lor F_2\) is a strongest common consequence. Restricted to the fourteen displayed vertices, \(W_2\) is a weakest vertex.

[PROVED] **(8)** Put \(s_i=S_i, w_i=W_i\). Let \(D(v)\) be the reflexive transitive closure of the immediate arrows in the middle column below, with \(v\) removed. Put \(h(v)=0\) at a sink, \(h(v)=1+\max_{v\to w}h(w)\) otherwise. The immediate arrows follow from (2)–(7) and \(u\le v\Rightarrow N^u\le N^v\).

| \(v\) | \(v\to w\) | \(h(v)\) | \(D(v)\) |
|---|---|---:|---|
| \(w_2\) | \(\varnothing\) | 0 | \(\varnothing\) |
| \(s_2\) | \(w_2\) | 1 | \(w_2\) |
| \(w_3\) | \(w_2\) | 1 | \(w_2\) |
| \(w_4\) | \(w_2\) | 1 | \(w_2\) |
| \(w_7\) | \(w_2\) | 1 | \(w_2\) |
| \(s_4\) | \(w_4\) | 2 | \(w_4,w_2\) |
| \(s_7\) | \(w_7\) | 2 | \(w_7,w_2\) |
| \(w_1\) | \(w_7\) | 2 | \(w_7,w_2\) |
| \(s_1\) | \(w_1,s_7\) | 3 | \(w_1,s_7,w_7,w_2\) |
| \(s_3\) | \(s_2,w_3,s_7\) | 3 | \(s_2,w_3,s_7,w_7,w_2\) |
| \(w_5\) | \(w_1\) | 3 | \(w_1,w_7,w_2\) |
| \(w_6\) | \(w_1\) | 3 | \(w_1,w_7,w_2\) |
| \(s_5\) | \(w_5,s_1\) | 4 | \(w_5,s_1,w_1,s_7,w_7,w_2\) |
| \(s_6\) | \(w_6,s_1\) | 4 | \(w_6,s_1,w_1,s_7,w_7,w_2\) |

For the separated uniform vertex, \(s_6\to E(a)\to s_1\), \(w_6\to(\exists u\ E(u))\to w_1\) on adjoining separate pole and uniform vertices. The additional arrows for the two branches of row 7 are \(Q(u)\to P_3(u)\), \(Q(u)\to W_7\), \(X(a)\leftrightarrow s_7\), \(X(u)\to W_7\); for \(u<3/8\), \(P_3(u)\to X(a)\). For \(a\le u<c\), \(P_6(u)\to E(u)\to P_1(u)\to X(u)\).

[FALSE: \(v_a(x)=\mathbf1_{x\in\{a\}\cup D(a)}\)] For \(b'\notin\{a'\}\cup D(a')\), the displayed arrow axioms on the fourteen propositional variables entail \(a'\to b'\). Indeed \(v_{a'}\) satisfies every arrow by transitivity and has \(v_{a'}(a')=1, v_{a'}(b')=0\).

[OPEN] For the specified unweighted dyadic arithmetic orbit, determine the truth of the residual implications
\[
 a'\Rightarrow b',\qquad b'\notin\{a'\}\cup D(a').
\]

[PROVED] **(18)** For \(a\le s<c\) there is also a moving-mesh family. Put \(J=N^s\), use the bands, \(H\), \(m\), \(\mathcal R_j\) and the four norm and distance cutoffs of 24A G3 at this \(J\), and put
\[
 k_s=\lfloor(3s-1)t\rfloor,\qquad
 m_X(s)=\left\lceil N^{\,c-(13/8)(c-s)}\right\rceil .
\]
Let \(G_s=\max_j(P^*_{j,s}-B_{j,s}^2/H)\) and let \(V_{j,s},\mathcal T_{j,s},P_{j,k_s},M_{j,k_s},X^*_{j,s}\) be the corresponding expressions, keeping the cutoffs \(X,Y,\lambda,D,P\) of 25E E9 fixed as powers of \(N\). Write
\[
 \begin{array}{ll}
 F_s:\ \max_j(P_{j,k_s}-M_{j,k_s})\preceq 1-s,
 & E_s:\ \max_j\mathcal T_{j,s}\preceq2s,\\
 A_s:\ G_s\preceq2s,& X_s:\ \max_j X^*_{j,s}\preceq2s .
 \end{array}
\]
Then
\[
 F_s\Rightarrow E_s\Rightarrow A_s\Rightarrow X_s\Rightarrow K(s,s)
 \Rightarrow R(s),\qquad
 (\exists a\le s<c\ X_s)\ \Longleftrightarrow\ C_* .
\]
At \(s=a\), \(k_s=\lfloor2t/13\rfloor\), \(c-(13/8)(c-a)=3/8\), and the four single-mesh predicates equal \(S_6,E(a),S_1,X(a)\), respectively.

*Proof.* By 25F (5) at depth \(k_s\), \(D_j\le N^{1-s+o(1)}\) and \(2^{k_s}N^{1-s}\asymp N^{2s}\). For E9b write \(L_0=N/J,\ \lambda=N^{-15/104},\ D=N^{79/208},\ P=N^{79/104},\ X=N^{15/104},\ Y=N^{49/104}\). Its proof gives the norm error
\[
 N^{o(1)}\left(\sqrt{N/(J\lambda)}+D+\sqrt{P+L_0+L_0^2/Y+L_0X}\right)
 \le N^{79/208+o(1)}.
\]
Indeed \(J\lambda\gg1,\ \lambda^{-1}\ll J\), (E9c) bounds each small divisor class by \(N^{o(1)}\), and the two support windows have total weighted latitude count \(O(L_0)\). All terms displayed are nonincreasing in \(J\). Thus \(E_s\iff\max_j V_{j,s}\preceq2s\). The low frequency weights in G3 are dominated by a constant times the Fejér weights, as in (3).

At \(S_0=N^{29/52},\ \lambda'=N^{-49/208}\) the absolute deletion error in the inner angular range is bounded by
\[
 N^{o(1)}\left[L_0(1+X)+L_0^2/Y+
 NS_0/J^3+\sqrt N S_0^{3/2}/J^{3/2}+N^2J^{-2}(\lambda')^2\right]
 \le N^{79/104+o(1)}
\]
by the band spacing, quotient and conjugate rectangle estimates of G1–G3. The Fourier tail in G3 is \(O(L_0^2N^{-3+o(1)})\). Also \(B_j/H\le N^{1-2s+o(1)}=o(m_X(s))\), since \(1-2s\le3/13<3/8\le c-(13/8)(c-s)\). Thus the same Fejér sampling and ordered-arc argument of 25G (4) gives
\[
 \max_j X^*_{j,s}\ll\max_j\mathcal A_{j,s},\qquad
 K_t(N^{-s})\ll m_X(s)+1+
          \big(\max_j X^*_{j,s}+N^{79/104+o(1)}\big)^{1/2}.
\]
Here \(m_X(s)\ll N^s\) and \(79/104<2a\). This proves the implication chain.

Conversely assume \(C_\kappa\). Each folded arc of length \(1/H\) in one band lifts to \(O(1)\) caps of radius \(O(N^{-s})\), hence contains at most \(N^{c-\kappa+2(c-s)+o(1)}\) states. Choose \(a\le s<c\) with \((29/8)(c-s)<\kappa\). The count is then \(<m_X(s)\), so every \(X^*_{j,s}=0\). The reverse implication is (4). \(\square\)

[PROVED] **(19)** Let \(\mathfrak A\) be the specified arithmetic structure and \(F,G\in\{S_i,W_i:1\le i\le7\}\). Then
\[
 \begin{gathered}
 \mathfrak A\models\neg(F\Rightarrow G)
 \quad\Longleftrightarrow\quad
 \mathfrak A\models F\land\neg G
 \quad\Longrightarrow\quad\mathfrak A\models R_* ,\\
 \models (F\Rightarrow G)\lor(G\Rightarrow F).
 \end{gathered}
\]
The first line uses (7). The second follows by cases on \(F\). Thus two opposite countermodels for an incomparable pair in a background theory must be different structures. For a theory \(T\), in contrast,
\[
 T\not\models F\Rightarrow G
 \quad\Longleftrightarrow\quad
 \exists\mathfrak B\models T\ :\ \mathfrak B\models F\land\neg G .
\]

[PROVED] **(20)** For every \(a\le u<c\), the positive latitude perturbations in 24A G4 and 25F Proposition 5a at \(\gamma=1/52\) satisfy respectively
\[
 \begin{aligned}
 G^{\mathrm{weighted}}&\ge N^{21/26-o(1)},&
 \tfrac{21}{26}-2u&>\tfrac{21}{26}-\tfrac45=\tfrac1{130},\\
 (U_F)^{\mathrm{weighted}}&\ge N^{17/26-o(1)},&
 \tfrac{17}{26}-(2u-\tfrac2{13})&>
 \tfrac{17}{26}-(\tfrac45-\tfrac2{13})=\tfrac1{130}.
 \end{aligned}
\]
The quotient norm \(D(k)\) and the count \(Z_t(p;\theta)\) in (10) use unweighted lifts of the single norm \(n_t\); M2 counts \(X+iY\) with its actual complementary norm \(S^2-Z^2\).

[PROVED] **(21)** For the displayed arrow relation, adjoining \(R_*\) with \(w_2\to R_*\) gives the following ranks from weakest to strongest. Restricting first to full statements uses transitive reachability before restricting the vertices.

| Rank | \(\{R_*,s_i,w_i:1\le i\le7\}\) | \(\{s_i:1\le i\le7\}\) |
|---:|---|---|
| 0 | \(R_*\) | \(s_2,s_4,s_7\) |
| 1 | \(w_2\equiv C_*\equiv(17)\) | \(s_1,s_3\) |
| 2 | \(s_2,w_3,w_4,w_7\) | \(s_5,s_6\) |
| 3 | \(s_4,s_7,w_1\) | \(\varnothing\) |
| 4 | \(s_1,s_3,w_5,w_6\) | \(\varnothing\) |
| 5 | \(s_5,s_6\) | \(\varnothing\) |

Indeed the full-only generating arrows are
\[
 s_3\to s_2,\quad s_3\to s_7,\quad s_5\to s_1,\quad
 s_6\to s_1,\quad s_1\to s_7 .
\]
The ranks are longest path lengths to sinks. Among the full statements the strongest common conclusion in their propositional language of disjunctions is
\(\bigvee_i s_i\ \equiv\ s_2\lor s_4\lor s_7\).
It implies \(B(5/338)\), hence \(R_*\), by (5).
