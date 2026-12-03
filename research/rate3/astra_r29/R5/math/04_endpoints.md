[PROVED] For a positive lift \(\nu_t\) of either pole control and \(8\mid t,\ t\to\infty\),
\[
 \sup_{\Pi}\nu_t(T_e(\Pi\cap S^3))\ge N^{1/2-o(1)},\qquad
 \sup_{\Pi}\sum_F a_F(\nu_t,\Pi)^4\gg_c N^{4/5}/(t+3)^4 . \tag{E1'}
\]

*Proof.* The pole masses of R3 \((\mathbf F_{\rm controls})\) are \(b_t=\sqrt N\) for \(2I\) and \(b_t=1+3c\sqrt N/(t+3)\) for \(\rho_t,\ 0<c<1\). For the Hopf map \(\pi(q)=qkq^{-1}\), the fibre over \(k\) is \(\{\exp(k\theta)\}\), since commuting with \(k\) is equivalent to vanishing \(i,j\) coordinates. Thus \(\nu_t(\pi^{-1}\{k\})=b_t\) for every lift. Positivity gives \(\sum_F a_F\ge b_t\) on its tube, \(\#F\asymp N^{2/5}\). Hence \(\sum_F a_F^4\ge b_t^4/(\#F)^3\), giving the two bounds. Both lower exponents exceed \(2/5\). \(\square\)

[PROVED] Put \(\tau_g=31/4520,\ \tau_p=1/80,\ P(C,\tau)\equiv
 [\,\exists t_0\ \forall t\ge t_0:\ A_t(C)\le 2^{(2/5-\tau)t}\,]\).
For every \(C>0\),
\[
 \tau<\tau_g\ \Longrightarrow\ P(C,\tau),\qquad
 \mathsf{S4al}\ \Longrightarrow\
 \bigl(P(C,\tau_g)\ \land\ [\,\forall\tau<\tau_p:\ P(C,\tau)\,]\bigr).
\]

*Proof.* A limsup bound \(b\) gives \(t^{-1}\log_2 A_t(C)\le b+\delta\) eventually for every fixed \(\delta>0\). Use (T3)–(T5), and \(\tau_p-\tau_g=51/9040>0\). \(\square\)

[OPEN] \(\displaystyle \forall C>0:\ P(C,\tau_g)\qquad\text{from the S4ga inputs alone}.\)

[OPEN] \(\displaystyle \forall C>0:\ P(C,\tau_p)\qquad\text{under the S4al inputs}.\)

[PROVED] For \(\vartheta\in\{195/226,3/4\},\ \tau=(1-\vartheta)/20\), the abstract phase and list inequalities admit \(M>N^{2/5-\tau}\) with \(\log_N M\to2/5-\tau\).

*Proof.* On the unit phase circle take \(M=\lfloor N^{2/5-\tau}\log N\rfloor\) equally spaced unit masses and empty hyperplane lists. Since \(N^{-2/5}M=o(1)\), each fine cell contains at most one unit, and \(\sum_F a_F^4=M\le N^{2/5}\) eventually. At every \(0\le\eta\le1/20\), each interval of length \(O(N^{-2/5+\eta})\) contains at most
\[
 1+O(N^{\eta-\tau}\log N)\le N^{\vartheta\eta+o(1)}
\]
since \((1-\vartheta)\eta\le\tau\). Every assigned-list moment is zero. The floor preserves \(M>N^{2/5-\tau}\) eventually. \(\square\)
