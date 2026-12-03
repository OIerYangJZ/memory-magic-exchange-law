[PROVED] Put \(N=2^t\), \(C_t(r)=\sup_x\#(D_t\cap B(x,r))\), and let \(\mathfrak R_2\) denote the two-round rates. Then
\[
 \begin{gathered}
 0\le\eta\le 1/12\quad\Longrightarrow\quad
 \#\left(Z_J\setminus\bigcup_{i\le C}H_i\right)\le N^{3\eta/4+o(1)}
 \qquad (|J|\ll N^{-2/5+\eta}),\\
 \sup\{\eta_1:\ 0\le\eta\le\eta_1\text{ is obtained in (3) of }\texttt{08_long_packets.md}\}
 =\frac{28}{335},\qquad
 \tau=\frac7{335}>\frac1{80},\\
 \limsup_{t\to\infty}\frac{\log_2 C_t(2^{-2t/5})}{t}
 \le\frac{127}{335},\qquad
 \left(0,\frac{171}{67}\right)\subseteq\mathfrak R_2 .
 \end{gathered}                                                        \tag{1}
\]
Every fixed \(\tau'<7/335\) gives \(C_t(N^{-2/5})\le N^{2/5-\tau'}\) for sufficiently large \(t\).

*Proof.* Apply (3) of \(\texttt{08_long_packets.md}\) with any fixed \(0<\eta<28/335\). Sum over a partition into \(O(N^{2/5-\eta})\) intervals of comparable lengths. The exterior mass is \(\le N^{2/5-\eta+3\eta/4+o(1)}\); the listed hyperplanes cost \(N^{2/5-\eta/4+o(1)}\) by (1) of \(\texttt{05_sections.md}\), since \(28/335<2/15\). Doubling the numerators preserves the hyperplane count. Every cap state has a signed lift. Let \(t\to\infty\), then \(\eta\uparrow28/335\).

For \(\beta=5/2+5\tau/2=171/67\), let \(J_0=2^{t/\beta}\), and take \(j\le(5/2)\log_2 J_0\) maximal of the parity of \(t\). Splitting at the outer prefix of length \(t-j\) covers \(D_t\) by \(O(2^{t-j})\) rotated copies of \(D_j\) (use parity backtracks, or sum over shorter lengths of the same parity). Thus
\[
 C_t(J_0^{-1})\ll2^{t-j}2^{(2/5-\tau)j+o(t)}=J_0^{1+o(1)} .
\]
The same bound holds with a fixed constant multiplying \(J_0^{-1}\) by decreasing \(j\) by a bounded amount. For \(0<\alpha<\alpha'<\beta\), at grid scale \(2^{-L}\) and \(t\le\alpha'L\) use this bound in the two-round cap Gibbs sum, obtaining the convergent series \(\sum_t2^{-(1/\alpha-1/\beta)t+o(t)}\); for \(t>\alpha'L\) the alphabet tail is \(O(\sum_{t>\alpha'L}2^{L-t/\alpha})=o(1)\). The Gibbs lemma gives (1). \(\square\)

[PROVED] For the two positive controls \(\mu=\mu_{2I},\mu_{\rho_t}\), \(8\mid t\), and any positive phase lift at the pole \(k\),
\[
 C_t^\mu(k,e)\ge N^{1/2-o(1)},\qquad
 \sum_F(a_F^\mu)^4\ge N^{4/5-o(1)} .
\]

*Proof.* Their pole atoms are respectively \(\sqrt N\) and \(1+3c\sqrt N/(t+3)\), \(0<c<1\). The signed-lift normalization changes counts by a bounded factor. On \(O(N^{2/5})\) critical cells, Hölder gives \(\sum_F(a_F^\mu)^4\ge (\sum_F a_F^\mu)^4/(\# F)^3\). Both the cap exponent in (1) and the \(2/5\) fourth-moment exponent used for (1) fail. \(\square\)
