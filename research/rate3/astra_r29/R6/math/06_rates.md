[PROVED] For \(b\in\{65/226,1/4\}\), let \(P_b=(3-b)/4,\ Q_b=1-b,\ s_b=P_b/(1+Q_b)\). Suppose \(f\ge g_b=P_b-Q_ba\) on \(I=(1/3,1/2)\), with \(f(s_b)=g_b(s_b)\). In the scalar relaxation consisting of the supplied scale bounds, nesting, depth splitting, cap covering and the cost-information inequality, the supremum of the rate coefficients is \(1/s_b\).
Indeed \(3/8<s_b<2/5\) for both \(b\), and \(g_b(s_b)=s_b\), so \(\ell_{s_b}=s_b\) in 05. For the reverse bound on scalar deductions put
\[
 M(n,L)=\max\{1,2^{n-2L},2^{P_bn-Q_bL}\},\quad n\in\mathbb Z_{\ge0},\ L\ge0 .
\]
Each exponent has depth slope in \([0,1]\) and \(L\)-slope in \([-2,0]\). Therefore \(M(n,0)=2^n,\ 1\le M(n,L)\le 2^n\), and
\[
 M(j,L)\le M(n,L)\le 2^{n-j}M(j,L)\ (j\le n),\qquad
 M(n,L)\le 2^{2(L'-L)_+}M(n,L') .
\]
On \(I\), \(g_b(c)>0\) and \(g_b(c)-(1-2c)=(1+b)(c-1/4)>0\). Hence \(M(n,cn)=2^{ng_b(c)}\le2^{nf(c)}\). The same array satisfies every iteration of the scalar constraints, including evaluations outside \(I\). Take \(L=ns_b\), split at \(un\) and cover at \(cun\) using the same formula for real depths. Since \(M(n,ns_b)=2^{ns_b}\), this gives \(s_b\le1-u+u f(c)+2(cu-s_b)_+\) for every \(c,u\). Thus \(H_c(s_b)\ge s_b,\ \ell_c\ge s_b\) and \(\Lambda=s_b\).

For the information bound fix \(n\), \(L=\lfloor ns_b\rfloor\), and \(K_0=2^L\). Give one symbol cost zero and \(K_0-1\) symbols cost \(n\). The cumulative count is 1 before \(n\), and \(2^L\le M(n,L)\le M(j,L)\) for \(j\ge n\), by \((1+Q_b)L\le P_bn\). For \(W=A\) uniform,
\[
 I(A;W)=L,\qquad \mathbb E k(W)=n(1-2^{-L}).
\]
An inequality \(I(A;W)\le\alpha^{-1}\mathbb E k(W)+O_\alpha(1)\) in this relaxation gives \(s_b\le1/\alpha\) upon division by \(n\). The same limit holds for \(K_0=\lfloor c_0 2^L\rfloor\) with any fixed \(0<c_0<1\).

[PROVED] Let \(\mathfrak R_2\) comprise the \(\alpha>0\) for which \(\bar T_{\rm pre}\ge\alpha(B-m A_\alpha)\) for two rounds and all \(L\ge L_0(\alpha)\) with \(A_\alpha=O_\alpha(1)\). Then
\[
 (0,1548/613)\subseteq\mathfrak R_2 .
\]
For \(f=F_b\), \(F_b=g_b\) on \([3/8,1/2)\). On \((1/3,3/8)\) their difference is \(((5-b)/3-(1-b))(3/8-a)>0\). Thus 04, 05 and the first assertion of 06 apply with \(b=65/226\). The exact substitutions, with \(\eta_\infty=\xi_\infty/4,\ \xi_\infty=2(4s_b)-3\), are
\[
\begin{array}{c|c|c|c|c|c|c}
 b&s_b&4s_b&\xi_\infty&\eta_\infty&1/s_b&
  1/s_b-\{5/2+(5/2)(2/5-g_b(2/5))\}\\ \hline
 65/226&613/1548&613/387&65/387&65/1548&1548/613&9021/1108304\\
 1/4&11/28&11/7&1/7&1/28&28/11&5/352
\end{array}
\]
The respective one-scale expressions inside braces are \(4551/1808,\ 81/32\), with savings at \(2/5\) equal to \(31/4520,\ 1/80\). In particular the scalar supremum for the first profile is \(1548/613\).

[CONDITIONAL: S4al] \((0,28/11)\subseteq\mathfrak R_2\), with scalar supremum \(28/11\) for \(F_{1/4}\). The component bound in 03 gives (2) of 04 for \(g_{1/4}(a)=11/16-3a/4\) on \([3/8,1/2)\). Take \(c=s_b=11/28\) in 05 and the \(b=1/4\) row above.

[PROVED] For either fixed-point profile, the assumption \(C_j(2^{-s_bj})\le2^{s_b j+o(j)}\) implies the endpoint inequality with an additive term \(A_{1/s_b}(L)=o(L)\). Indeed for \(n_*=\lceil s_b^{-1}\log_2 K_0\rceil\) and \(j\le n_*\) one has \(s_bj\le L+O(1)\). A constant number of \(2^{-s_bj}\)-caps covers the required cap of radius \(2\varepsilon\). With both parities, the cumulative good-word counts have majorants \(b_j\le 2^{s_bj+e(j)+O(1)}\), with \(e(j)=o(j)\) independent of \(L\) and the context. Hence
\[
 1+\log_2\sum_{0\le j\le n_*} b_j2^{-s_bj}
 \le O(1)+\log_2(n_*+1)+\max_{j\le n_*}|e(j)|=o(L).
\]
The tail and round inequalities in 05 then give the claim. For the strict intervals the independently bounded sum (4) of 05 uses \(1/\alpha-s_b>0\).

[PROVED] With remainders \(o_c(n)\) allowed in the scalar hypotheses, there exist admissible arrays and alphabets with \(I(A;W)-s_b\mathbb E k(W)\to\infty\) at \(\alpha=1/s_b\). Put \(u(n)=\sqrt{n+4}-2\) and
\[
 M_+(n,L)=\max\{1,2^{n-2L},2^{P_b n-Q_bL+u(n)}\}.
\]
Since \(0\le u'(n)\le1/4,\ P_b+1/4<1\), the same depth, nesting and cover inequalities hold, \(M_+(n,0)=2^n\), and \(M_+(n,cn)\le 2^{nF_b(c)+u(n)}\). Take \(L_n=\lfloor s_b n+u(n)/(1+Q_b)\rfloor\). Then \(M_+(n,L_n)\ge 2^{L_n}\). The equal-cost alphabet above gives
\[
 I(A;W)-s_b\mathbb E k(W)
 =L_n-s_bn+s_bn\,2^{-L_n}
 =u(n)/(1+Q_b)+O(1)\longrightarrow\infty .
\]
The cutoff \(\lceil L_n/s_b\rceil\) includes depth \(n\) for large \(n\), and this excess is \(o(L_n)\).

[PROVED] Add the single inequality \(C_n(2^{-2n/5})\le2^{31n/80+o(n)}\) to the scalar profile \(F_{65/226}\). The augmented scalar supremum is \(81/32\). At \(c=2/5,\ f=31/80\), the slope after the kink is \(f+2c-1=3/16>0\), so (1) of 05 after minimization gives exponent
\[
 h(n,L)=\max\{31n/80,\ n-49L/32\},\qquad \ell_c=32/81 .
\]
Thus every smaller positive rate follows. Conversely \(\min(M(n,L),2^{h(n,L)})\), using \(b=65/226\), obeys every scalar inequality because the monotonicity and multiplicative inequalities hold termwise for both arrays and pass to their minimum. At \(L=2n/5\), \(h=31n/80\). At \(L=\lfloor32n/81\rfloor\), \(n-49L/32\ge L\) and \(M(n,L)\ge2^L\) since \(32/81<613/1548\). The preceding alphabet forces \(1/\alpha\ge32/81\).
