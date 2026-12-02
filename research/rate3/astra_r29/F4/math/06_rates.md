[PROVED] For two rounds let \(\mathfrak R_2\) be the set of coefficients \(\alpha\) in the exchange inequality
\[
 \bar T_{\rm pre}=\bar T_1\ge
 \alpha\big[(1-2\delta)m\log_2 K-2m h_2(\delta)-S-mA_\alpha\big],
 \qquad A_\alpha=O_\alpha(1),\qquad L\ge L_0(\alpha).
\]
Then
\[
 (0,1548/613)\subseteq\mathfrak R_2,\qquad
 \frac{1548}{613}-\left(\frac52+\frac52\,\frac{31}{4520}\right)
 =\frac{9021}{1108304}>0 .
\]
At \(\alpha=1548/613\) the inequality holds with \(A_\alpha=o(L)\).
The supremum of the coefficients obtained from the checked profile (2) of \(04\) by depth splitting, cap covers and the Gibbs inequality is \(1548/613\).

*Proof.* In \(05\) take \(b=65/226\). On \(a\le3/8\) the slope of \(F_b\) is \(-(5-b)/3<-(1-b)\), with \(F_b(3/8)=g_b(3/8)\); thus \(F_b\ge g_b\) on the supplied interval. For \(a_*=613/1548\), \(F_b(a_*)=a_*\). The limiting packet parameters are
\[
 A_*=613/387,\qquad \xi_\infty=65/387,\qquad \eta_\infty=\xi_\infty/4=65/1548 .
\]
Equations (1)–(4) of \(05\) yield the strict rates and the scalar optimality. At the endpoint let \(n_*=\lceil a_*^{-1}\log_2K\rceil\). For every \(j\le n_*\), the good-word cap radius is \(O(2^{-a_*j})\) since \(\log_2K\le L+O(1)\). With both parities included, its word count is \(O(2^{a_*j+o(j)})\). Consequently
\[
 1+\log_2\!\left(\sum_{0\le j\le n_*} B_j2^{-a_*j}\right)
 \le O(1)+\log_2(n_*+1)+\sup_{j\le n_*}o(j)=o(L).
\]
Use the cost-weighted Gibbs inequality and the same two-round conditioning. \(\square\)

[CONDITIONAL: S4al] For two rounds,
\[
 (0,28/11)\subseteq\mathfrak R_2,\qquad
 \frac{28}{11}-\left(\frac52+\frac52\,\frac1{80}\right)=\frac5{352}>0.
\]
At \(\alpha=28/11\) the inequality holds with \(A_\alpha=o(L)\).
The supremum of the coefficients obtained from the S4al component estimates assembled in \(03\)–\(04\) and the scalar inequalities of \(05\) is \(28/11\).

*Proof.* Use \(b=1/4\), \(g_b(a)=11/16-3a/4\). Its fixed point gives
\[
 a_*=11/28,\qquad A_*=11/7,\qquad \xi_\infty=1/7,\qquad \eta_\infty=1/28 .
\]
Apply \(04\)–\(05\) and the endpoint sum above. \(\square\)

[PROVED] Augmenting the checked scalar profile by the single hypothesis
\[
 C_n(2^{-2n/5})\le 2^{(31/80)n+o(n)}
 \tag{1}
\]
gives scalar rate supremum \(81/32\).

*Proof.* With \(c=2/5,\ f(c)=31/80\), equation (3) of \(05\) with optimal \(j\) gives the exponent
\[
 h(n,L)=\max\big\{\tfrac{31}{80}n,\ n-\tfrac{49}{32}L\big\}.
\]
The diagonal is \(L/n=32/81\). For the converse take the minimum of \(M(n,L)\) in \(05\), for \(b=65/226\), and \(2^{h(n,L)}\). The second term obeys the same scalar depth and cover inequalities because its two affine exponents have depth slopes in \([0,1]\) and aperture slopes in \([-2,0]\). Their minimum with \(M\) obeys all the inequalities including (1). Since \(32/81<613/1548\), at \(L=\lfloor 32n/81\rfloor\) the minimum is at least \(2^L\). The equal-cost alphabet in \(05\) forces \(1/\alpha\ge32/81\). \(\square\)
