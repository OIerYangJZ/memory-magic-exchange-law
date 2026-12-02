[PROVED] For \(1/3<a<1/2\), put
\[
 \begin{split}
 b_0&=65/226,\qquad b_1=1/4,\qquad g_b(a)=\frac{3-b}{4}-(1-b)a,\\
 F_b(a)&=\begin{cases}
  1-\dfrac{5-b}{3}a,&1/3<a<3/8,\\[2pt]
  g_b(a),&3/8\le a<1/2,
 \end{cases}\\
 \beta_{\mathrm{EG}}(a)&=
 \begin{cases}
  6/5-2a,&1/3<a\le2/5,\\
  2/5-\dfrac1{11}\min\{4a-8/5,\,1/10\},&2/5\le a<1/2,
 \end{cases}\\
 \beta_{\mathrm{split}}(a)&=
 \begin{cases}
  1-3a/2,&1/3<a\le2/5,\\
  \beta_{\mathrm{EG}}(a),&2/5\le a<1/2 .
 \end{cases}
 \end{split}
 \tag{1}
\]
For \(\beta\in\{\beta_{\mathrm{EG}},\beta_{\mathrm{split}}\}\), the explicit saving is
\[
 \tau_b(a)=\beta(a)-F_b(a)>0,\qquad
 C_t(N^{-a})\le N^{\,\beta(a)-\tau_{b_0}(a)+o_a(1)}.
 \tag{2}
\]
For fixed \(a\) and every \(0<\theta<1\), \(C_t(N^{-a})\le N^{\beta(a)-\theta\tau_{b_0}(a)}\) for all sufficiently large \(t\).

*Proof.* For \(0<\mu\le1/10\), Theorem \(\mathrm{rate52}\) bounds the number of words in a Hopf tube of radius \(\asymp N^{-2/5-\mu/4}\) by \(N^{2/5-\mu/11+o_\mu(1)}\). Constant radius factors cost \(O(1)\) caps. For \(a>2/5\) use \(\mu=\min(4a-8/5,1/10)\). For \(a\le2/5\), cover by \(O(N^{2(2/5+\mu/4-a)})\) caps at that scale, by the chord-cap area formula \(\sigma(B(y,h))=h^2/4\) for \(0\le h\le2\). Take \(\limsup_{t\to\infty}\) then \(\mu\downarrow0\). This gives \(\beta_{\mathrm{EG}}\). Splitting at \(j=(5a/2)t+O(1)\) of the same parity, with \(2j/5\le at\), gives \(C_t(N^{-a})\ll 2^{t-j}C_j(2^{-2j/5})\) for \(a\le2/5\), hence \(\beta_{\mathrm{split}}\).

For \(3/8<a<1/2\), put \(A=4a\). Choose fixed
\[
 \max(0,(5A-8)/3)<\xi<2A-3,\qquad
 D+2>\frac{A-1}{2A-3-\xi}.
\]
Such \(\xi\) exist since \(2A-3>0\) and \(8-5A+3(2A-3)=A-1>0\). The \(O(R^{A-\xi})\) packets of (1)–(4) in \(01\) cover the signed lifts, with eight lifts per state. Write \(s=8-5A+3\xi\). Double or halve the hyperplane equations to pass between \(2w\) and \(w\). Summing (4) of \(01\) outside the hyperplanes and the two section-radius estimates of \(02,02\mathrm b\) on the hyperplanes gives
\[
 8C_t(e)\ll R^{A-\xi+b_0s+o(1)}
             +R^{A-\xi+s/4+o(1)}
         \le R^{A-\xi+b_0s+o(1)} .
 \tag{3}
\]
The bounds and the \(o(1)\) are uniform in the cap centre for fixed \(A,\xi,D\). For \(b=b_0\), \(3b<1\). Take the upper limit in \(R\) at fixed parameters, then the infimum in \(\xi\) and \(D\). In \(R\)-units,
\[
 \inf_\xi\{A-\xi+b(8-5A+3\xi)\}=3-A+b(A-1).
\]
Division by four gives \(g_b(a)\). In \(N\)-units the limiting packet length is \(N^{-a+\eta}\), with \(\eta\uparrow 2a-3/4\) and nonhyperplane exponent \(b(2-5a+3\eta)\) per packet.

For \(a\le3/8<c<1/2\), use the largest integer \(j\equiv t\bmod2\) with \(j\le at/c\). The split at this depth gives
\[
 \limsup_{t\to\infty}\log_N C_t(N^{-a})
 \le 1-\frac{a}{c}(1-g_b(c)).
\]
Let \(c\downarrow3/8\) to obtain \(1-(5-b)a/3\), equal to \(g_b(3/8)\) at the endpoint. For either \(b\in\{b_0,b_1\}\) the gap \(\beta_{\mathrm{split}}-F_b\) is \(a(1-2b)/6>0\) for \(a\le3/8\). On \([3/8,2/5]\) it decreases linearly to \((1-3b)/20>0\). On \([2/5,17/40]\) its slope is \(1-b-4/11>0\), and on \([17/40,1/2)\) its slope is \(1-b>0\). Since \(\beta_{\mathrm{EG}}\ge\beta_{\mathrm{split}}\), (2) and the strict-slack estimate follow. \(\square\)

[CONDITIONAL: S4al] For \(1/3<a<1/2\) and either \(\beta\) in (1),
\[
 C_t(N^{-a})\le N^{F_{b_1}(a)+o_a(1)}
              =N^{\beta(a)-\tau_{b_1}(a)+o_a(1)}.
\]
For each fixed \(0<\theta<1\) the same bound holds with \(\theta\tau_{b_1}(a)\) and no \(o(1)\), for all sufficiently large \(t\).

*Proof.* Use \(03\) in (3), giving both exponents \(A-\xi+s/4\). The packet infimum, depth split and strict-slack argument of (2) apply with \(b=b_1\). \(\square\)

[PROVED] For \(\nu\) either positive fixed-source control \(\widetilde A=2I,\rho_t\) in state-count normalization, \(8\mid t\), and every \(1/3<a<1/2\),
\[
 C_t^\nu(N^{-a})\ge N^{1/2-o(1)}>N^{F_{b_0}(a)+o(1)} .
\]
*Proof.* The checked pole masses (S4ga, \(\mathbf F_{\rm controls}\), pole computation) are \(\sqrt N\) and \(1+3c\sqrt N/(t+3)\), \(0<c<1\), respectively. Every positive-radius cap centred at \(k\) contains its atom. The profile \(F_{b_0}\) is decreasing and \(F_{b_0}(1/3+)=(4+b_0)/9<1/2\). \(\square\)
