[PROVED] \(\displaystyle
N=2^t,\quad c=\frac25,\quad
K_t(r)=\sup_{x\in S^2}\#(D_t\cap B_r(x)),\quad
C_\kappa=\bigl[K_t(N^{-c})\le N^{c-\kappa+o(1)}\bigr],\quad
C_*=\exists\kappa>0\ C_\kappa .
\)
For \(0<d\le1/10\), put
\[
 \beta=5/2+d,\quad e=1/\beta,\quad J=N^e,\quad r=J^{-1},
 \quad L=J^{d/4},\quad
 B(d)=\left[\sup_{x\in\mathcal R}a_t(x)\le N^{e-1/2+o(1)}\right],
 \qquad N^{e-1/2}=J^{-1/4-d/2}.
\]
Here \(\mathcal R=\{x: |R_wx-x|>4r \ \forall w\in\mathcal O\setminus K,\ 
|\mathrm N_{K/\mathbb Q}\mathrm{nrd}(w)|\le4L^2\}\), and
\(a_t(x)=\langle u_x,U_t(H_{\mathfrak P}/\sqrt8)v_z\rangle\)
as in 24B L2–L5.

[PROVED] With \(A=\sum_{L\le \mathrm N\mathfrak l\le2L}H_{\mathfrak l}\) over odd primes,
\(A1=b1,\ b\ll J^{d/2}\), one has
\[
 \sup_{x\in\mathcal R}a_t(x)\ll {b\over\sqrt N}\,K_t(3r).
 \tag{1}
\]
Indeed put \(m_u=u^2/4,\ B_{y,u}=\Pi_C\mathbf1_{B_u(y)},\
q_t=2N-1,\ S_t=Q_t(H_{\mathfrak P})\). By 24B L4–L5,
\[
 c_x b m_r\sqrt N\,a_t(x)=
 \langle A^2 B_{x,2r}, S_t B_{z,r}\rangle-q_t b^2 m_{2r}m_r,\qquad
 c_x=\tfrac16+o(1)
\]
uniformly on \(\mathcal R\), since \(A^*=A,\ AS_t=S_t A\).
The expansion of \(A^2 B_{x,2r}\) is a positive sum of indicators
\(\mathbf1_{B_{2r}(y)}\) with total coefficient \(b^2\).
For every \(y\), Clifford bi-invariance and the four lifts per state give
\[
 \langle \mathbf1_{B_{2r}(y)}, S_t B_{z,r}\rangle
 =\frac1{24}\sum_{g\in\mathcal G_t}
      \sigma(B_{2r}(y)\cap B_r(gz))
 \le {m_r\over6}\#(D_t\cap B_{3r}(y)).
\]
Summation and \(q_t b^2 m_{2r}m_r\ge0\) give (1).

[PROVED] For \(0<d\le1/10\),
\[
 B(d)\ \Longrightarrow\ K_t(N^{-e})\le N^{e+o(1)}
 \ \Longrightarrow\ C_{c-e},\qquad
 B(d)\ \Longrightarrow\ (0,5/2+d)\subseteq\mathfrak R_2 .
 \tag{2}
\]
On \(\mathcal R\), 24B L5 bounds the cap count by
\(6q_tb m_{2r}+6 c_x\sqrt N\,a_t(x)\).
On \(\mathcal R^c\), L2 bounds it by \(J^{\beta-2+d/2+o(1)}\).
Since \(\beta-2+d/2=1/2+3d/2<1\), both bounds under \(B(d)\)
are \(J^{1+o(1)}\). Now \(e<c,\ N^{-c}<N^{-e}\).
For \(0<\alpha<\alpha'<1/e,\ t\le\alpha' L_0,\ L_0=\log_2(1/\varepsilon)\),
the accuracy radius \(O(2^{-L_0})\) is at most \(2^{-et}\) for large \(L_0\).
With at most eight words per state and the grid bound at larger depths,
the single-scale Gibbs sum of 24B is
\[
 O(1)+O\!\left(\sum_{t\ge1}2^{-(1/\alpha-e)t+o(t)}\right)
 +O\!\left(\sum_{t>\alpha'L_0}2^{L_0-t/\alpha}\right)=O_\alpha(1).
\]

[PROVED] For fixed \(0<d\le1/10,\ \kappa>0\),
\[
 \kappa\ge\tfrac{17}{10}ed\quad\Longrightarrow\quad
 (C_\kappa\Rightarrow B(d)),\qquad
 C_*\quad\Longleftrightarrow\quad\exists d\in(0,1/10]\ B(d).
 \tag{3}
\]
Indeed \(B_{3N^{-e}}(y)\) is covered by \(O(N^{2(c-e)})\) caps of radius
\(N^{-c}\), by packing disjoint caps of half that radius.
Consequently (1) and \(C_\kappa\) give
\[
 \sqrt N\,\sup_{x\in\mathcal R} a_t(x)
 \ll N^{ed/2+2(c-e)+c-\kappa+o(1)},\qquad
 3(c-e)+ed/2=\tfrac{17}{10}ed .
\]
Thus the exponent is \(\le e+o(1)\) under the displayed inequality.
Let \(d\downarrow0\) for existence, and apply (2) for the converse.

[PROVED] If \(0<s\le e\) and \(K_t(N^{-s})\le N^{s+o(1)}\), then
\[
 0<d\le\min\left\{\tfrac1{10},\frac{1-(5/2)s}{1/2+s}\right\}
 \quad\Longrightarrow\quad B(d).
 \tag{4}
\]
Indeed \(K_t(3N^{-e})\ll K_t(N^{-s})\) by a bounded cap covering.
The exponent of \(bK_t(3N^{-e})\) is at most \(s+ed/2+o(1)\);
\(s+ed/2\le e\iff d(1/2+s)\le1-(5/2)s\).

[PROVED] Write \(S_{7,\mathrm{cong}}\) for the \(31/22\) branch,
\(S_{7,\mathrm{gap}}\) for OPEN 7, and \(S_{5,\mathrm{unif}}\) for E11. Then
\[
\begin{aligned}
 S_3\ \lor\ S_{7,\mathrm{cong}}&\ \Longrightarrow\ B(1/10),\\
 S_1\ \lor\ S_{5,\mathrm{unif}}\ \lor\ S_6\ \lor\ S_{7,\mathrm{gap}}
 &\ \Longrightarrow\ B(d)\qquad(0<d\le1/23),\\
 S_4&\ \Longrightarrow\ B(d)\qquad(0<d\le5/338).
\end{aligned}
\tag{5}
\]
For the congruence branch,
\(0\le S(x)\le\ell(M_x(T)-C(T))/4\) (25G), with
\(\ell=N^{1/22+o(1)}\). Thus \(31/22+1/22=16/11\) on
\(S^2\setminus\mathcal M_t\). By 24C R1 and R4 the cap count is
\(\le N^{4/11+o(1)}\) on this set, and R4 supplies the same estimate on
\(\mathcal M_t\). Thus \(K_t(N^{-4/11})\le N^{4/11+o(1)}\).
The same cap bound follows from \(S_3\) by R4.
At \(d=1/10\), (4) has margin
\[
 e-(s+ed/2)=\frac5{13}-\frac4{11}-\frac1{52}=\frac1{572}.
\]
For the second line, 24A G3, 25E E10, 25F Corollary 6 and 25G (4)
give \(K_t(N^{-5/13})\le N^{5/13+o(1)}\) under the respective alternatives;
\[
 \frac{1-(5/2)(5/13)}{1/2+5/13}=\frac1{23}.
\]
For the third line, 25D (5)–(6) give \(C_{1/100}\), since
\((1/3+67/150)/2=39/100\) on \(\mathcal R_t\) and
\(N^{1-2/5-21/100}=N^{39/100}\) on its complement.
In (3), \((17/10)d/(5/2+d)\le1/100\iff d\le5/338\).

[PROVED] For \(8\mid t\), the two fixed-source control measures of 25D D0.4a are
\[
 \nu_{t,\lambda}=6(2N-1-\lambda)\sigma+6\lambda\,\omega_z,\qquad
 \omega_z=\tfrac16\sum_{y\in\{\pm i,\pm j,\pm k\}}\delta_y,\qquad
 \lambda=\sqrt N\ \text{or}\ 1+3a\sqrt N/(t+3),\quad0<a<1 .
\]
Both satisfy
\[
 \nu_{t,\lambda}(B_{N^{-c}}(z))\ge\lambda\ge N^{1/2-o(1)}.
\]
For the true orbit, 24B L1 with the pure quaternion \(w=k\) fixing \(z\),
\(M=1,\ h=0\), gives
\(\#(D_t\cap B_{N^{-c}}(z))\ll N^{o(1)}(1+N^{1-2c})=N^{1/5+o(1)}\).
Thus both controls violate this arithmetic cap bound and \(C_\kappa\) for all \(\kappa>0\).
At \(d=1/10\), 24B P1–P2 also give \(x_t\in\mathcal R\) and respective
control coefficients \(\gg J^{-1/20}\log J,\ \gg_a J^{-1/20}\);
both exceed \(J^{-3/10+o(1)}\).

[PROVED] For each fixed \(0<d\le1/10\), both control realizations of 24B P2 violate \(B(d)\). Indeed repeat the construction of 24B P1 at \(L=J^{d/4}\), using two distinct primes \(p_i\equiv7\bmod8\) in \([L,2L]\), the primitive \(w\) of product norm \(M=p_1p_2\), and \(x_t=R_w z\). Its nonresonance proof requires only
\[
 rL^3=J^{-1+3d/4}=o(1),\qquad M^2/16>4L^2 .
\]
For a putative return \(v\) of norm \(M_v\le4L^2\), 24B B1 forces \([\bar wvw,\mathbf k]=0\); primitivity of \(w\mathbf k\bar w\) at the two inert residue fields for \(X^2+1\) then forces \(M_v\ge M^2/16\) as in P1. Hence \(x_t\in\mathcal R\). The \(\pm w\) terms in the positive odd sum contribute \(\ge m_r/24\); \(b^2m_{2r}=o(1)\). The normalized inner product is \(\gg b^{-1}\). Along \(8\mid t\), with \(b\asymp J^{d/2}/\log J\), the two control coefficients are bounded below respectively by
\[
 b^{-1}\gg J^{-d/2}\log J,\qquad
 \big(N^{-1/2}+3a/(t+3)\big)b^{-1}\gg_a J^{-d/2}.
\]
Both lower exponents exceed \(1-\beta/2=-1/4-d/2\).

[PROVED] For \(e=(5/2+d)^{-1}\), \(0<d\le1/10\),
\[
 K_t(N^{-s})\le N^{v+o(1)},\qquad v+2(s-e)_++ed/2\le e
 \quad\Longrightarrow\quad B(d).
\]
Indeed \(K_t(3N^{-e})\ll N^{2(s-e)_+}K_t(N^{-s})\); apply (1).
In particular,
\[
 0<d\le\frac{2d_0}{9/2+d_0},\quad d_0\le1/10
 \quad\Longrightarrow\quad (B(d_0)\Rightarrow B(d)).
\]
In (2) take \(s=v=1/(5/2+d_0)\). Here \(e\ge s\) and \(s+ed/2\le e\) is \(d(9/2+d_0)\le2d_0\).
