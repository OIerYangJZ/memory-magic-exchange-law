[PROVED] **Lemma Q1 (primitive quadratic multiplier).** Let \(R=\mathbb Z[\varpi],\ \varpi=\sqrt2,\ \mathfrak p=(\varpi),\ R_l=R/\mathfrak p^l,\ q_l=2^l,\ Q(Y)=Y_1^2+Y_2^2+Y_3^2,\ N=2^t\). For \(l\ge1\) put
\[
 \psi_l(a)=\exp\!\left(2\pi i\operatorname{Tr}_{\mathbb Q(\sqrt2)/\mathbb Q}
             \frac{a}{2\varpi^{l+1}}\right),\quad
 \mathcal K_l(\xi)=
 \sum_{u\in R_l^\times}\sum_{Y\in R_l^3}
    \psi_l\big(u(Q(Y)-N)+\xi\cdot Y\big),\qquad
 G_l(u)=\sum_{z\in R_l}\psi_l(uz^2).
\]
For \(5\le l\le2t+5\),
\[
 \begin{gathered}
 \operatorname{supp}\mathcal K_l\ \subseteq \left\{\xi=2y\in R_l^3:\ Q(y)\equiv0\pmod{\mathfrak p^{l-5}}\right\}
 =:\Xi_l,\qquad
 |\Xi_l|\ll q_l^2,\qquad q_l^{-3}\|\mathcal K_l\|_\infty\le4q_l^{-1/2},\\
 \mathcal K_l(2y)=\sum_{u\in R_l^\times}
            G_l(u)^3\psi_l(-Nu-u^{-1}Q(y)).
 \end{gathered}                                                        \tag{Q1}
\]
Here \(y\) has three coordinates modulo \(\mathfrak p^{l-2}\); the displayed phases are independent of its lifts.

*Proof.* The trace dual of \(R\) is \((2\varpi)^{-1}R\) by the trace pairing in the basis \(1,\varpi\). Thus \(a\mapsto(z\mapsto\psi_l(az))\) identifies \(R_l\) with its additive dual, and the annihilator of \(\mathfrak p^k/\mathfrak p^l\), \(0\le k\le l\), is \(\mathfrak p^{l-k}/\mathfrak p^l\). Translation in a single coordinate by \(b\in\mathfrak p^{l-2}/\mathfrak p^l\) preserves the quadratic part since \(2b=b^2=0\) in \(R_l\). A nonzero multiplier requires all \(\xi_i\in\mathfrak p^2/\mathfrak p^l\). Completing the three squares proves the formula at \(\xi=2y\). Replacing \(y_i\) by \(y_i+b\) changes \(Q(y)\) by zero modulo \(\mathfrak p^l\). Moreover for \(u\in R_l^\times\),
\[
 |G_l(u)|^2=\sum_{b\in R_l}\psi_l(ub^2)\sum_{z\in R_l}\psi_l(2ubz)
            =4q_l .
\]
If two units agree modulo \(\mathfrak p^5\), their quotient lifts to a square in \(\mathbb Z_2[\varpi]^\times\) by Hensel's lemma at \(1\), since \(5>2v_{\mathfrak p}(2)=4\). Thus \(G_l(u)^3\) is constant on each such class. The same holds for \(\psi_l(-Nu)\) since \(v_{\mathfrak p}(N)=2t\). Inversion maps each unit class modulo \(\mathfrak p^5\) bijectively to a unit class modulo \(\mathfrak p^5\); orthogonality within it requires \(Q(y)\in\mathfrak p^{l-5}\). The absolute bound follows from \(\#R_l^\times=q_l/2\).

For \(S=l-2,\ K=l-5\), count \(y\in R_S^3\) with \(Q(y)\equiv0\bmod\mathfrak p^K\). If \(2r<K\), \(r=\min_i v_{\mathfrak p}(y_i)\), write \(y=\varpi^r z\) and fix a unit coordinate of \(z\). For fixed other coordinates, its square is specified modulo \(\mathfrak p^{K-2r}\). A unit square has at most eight unit square roots modulo \(\mathfrak p^a\): for \(a\le4\) there are at most eight units; for \(a\ge5\), two roots \(x,x'\) satisfy \(v(x-x')+v(x+x')\ge a\), and the smaller valuation equals \(2\) since \(v(2x)=2\) and the larger is at least \(3\). Hence \(x'\equiv\pm x\pmod{\mathfrak p^{a-2}}\). The contribution at \(r\) is \(O(2^{3(S-r)-(K-2r)})\). All triples in \((\mathfrak p^{\lceil K/2\rceil}/\mathfrak p^S)^3\) contribute at most \(2^{3S-K}\). Summing gives \(|\Xi_l|\ll2^{3S-K}\ll q_l^2\). \(\square\)

[PROVED] **Q2 (one congruence on a tangent patch).** Let \(s=\varpi^t\), \({}^\bullet\) be the other real embedding, \(x\in S^2\), \(0<e<\pi/2\), \(\Pi_x=1-xx^\top\). Put
\[
 \mathcal P_{x,e}=\{Y\in R^3:\ |\Pi_xY|\le s\sin e,\quad
       s\cos e\le x\cdot Y\le s,\quad |Y^\bullet|\le s\},\qquad
 m=\max\left(1,1+\lfloor\log_2(N^2\sin^2e)\rfloor\right).
\]
Then
\[
 \{Y\in\mathcal P_{x,e}:Q(Y)\equiv N\pmod{\mathfrak p^m}\}
 =s(D_t\cap B(x,e)).
 \tag{Q2}
\]
Indeed \(N\cos^2e\le Q(Y)\le N(1+\sin^2 e)\), \(0\le Q(Y)^\bullet\le N\). A nonzero \(Q(Y)-N\) divisible by \(\mathfrak p^m\) would satisfy
\[
 2^m\le |\operatorname{Nm}(Q(Y)-N)|\le N^2\sin^2e<2^m .
\]
At equality \(Q(Y)=N\), the state identity D1.1a of round 22 and the dot product condition give (Q2), including its converse. For the global coordinate box \(\max_i\max(|Y_i|,|Y_i^\bullet|)\le s\), the same argument with \(|\operatorname{Nm}(Q(Y)-N)|\le 4N^2\) gives the equivalence of equality and congruence at \(m_0=2t+4\). For \(e=N^{-5/13}\) or \(N^{-2/5}\), respectively, the tangent patch has \(m=(16/13)t+O(1)\) or \(m=(6/5)t+O(1)\). Thus in both cases, for sufficiently large \(t\), \(N\equiv0\pmod{\mathfrak p^l}\) at every \(l\le m\).

[PROVED] **Q3 (centered dual formula).** Let \(e=N^{-5/13}\), \(t\) sufficiently large, and
\[
 \widehat W_{x,l}(\xi)=\sum_{Y\in\mathcal P_{x,e}}\psi_l(-\xi\cdot Y),\qquad
 \Xi_l=R_l^3\ (1\le l<5),\qquad
 a_e=\frac{1-\cos e}{2}.
\]
For every \(x\in S^2\), the finite real expression
\[
 \begin{aligned}
 \mathcal T_t(x)={}&2^{-m}\!\left(|\mathcal P_{x,e}|
        +\sum_{l=1}^m q_l^{-3}\!
            \sum_{\xi\in\Xi_l}\mathcal K_l(\xi)\widehat W_{x,l}(\xi)\right)
       -(12N-6)a_e \\
   ={}&\#(D_t\cap B(x,e))-(12N-6)a_e
 \end{aligned}                                                         \tag{Q3}
\]
satisfies
\[
 \sup_{x\in S^2}\mathcal T_t(x)\le N^{5/13+o(1)}
 \quad\Longleftrightarrow\quad
 \sup_{x\in S^2}\#(D_t\cap B(x,N^{-5/13}))\le N^{5/13+o(1)}
 \quad\Longrightarrow\quad (0,13/5)\subseteq\{r=2\text{ exchange rates}\}.
\]
Indeed primitive-level decomposition of additive orthogonality gives
\[
 2^m\mathbf1_{\mathfrak p^m\mid Q(Y)-N}
 =1+\sum_{l=1}^m\sum_{u\in R_l^\times}\psi_l(u(Q(Y)-N)).
\]
Invert the finite Fourier transform on \(R_l^3\), restrict by Q1 and sum on Q2. Uniform probability area of a spherical cap of radius \(e\) is \(a_e\), and \(\#D_t=12N-6\). The main term is \(O(N^{3/13})\). The last implication follows by the eightfold lift and Gibbs sum of round 24A, C3.

[PROVED] **Q4 (size of the homogeneous primitive multiplier).** For \(5\le l\le 2t\) write \(q=2^l\) and \(k_l(\xi)=q^{-3}\mathcal K_l(\xi)\). There is an absolute \(c>0\) such that
\[
 \sum_{\xi\in R_l^3}|k_l(\xi)|^2\asymp q,\qquad
 \#\{\xi: |k_l(\xi)|\ge c q^{-1/2}\}\asymp q^2,\qquad
 \sum_{\xi\in R_l^3}|k_l(\xi)|\asymp q^{3/2}.
 \tag{Q4}
\]
Indeed put \(R_l(a)^*=\sum_{u\in R_l^\times}\psi_l(ua)\). For \(y\equiv1,\ z\equiv2+\varpi\pmod{\mathfrak p^5}\),
\[
 1+y^2+z^2\equiv 1+1+(2+\varpi)^2=8+4\varpi\equiv0\pmod{\mathfrak p^5}.
\]
Thus \(-y^2-z^2\) lifts to a square in \(\mathbb Z_2[\varpi]^\times\) by Hensel's lemma. There are at least \((q/32)^2\) solutions of \(Q(Y)=0\) in \(R_l^3\). As \(N=0\) in \(R_l\), Parseval gives
\[
 \sum_\xi |k_l(\xi)|^2
 =q^{-3}\sum_{Y\in R_l^3}|R_l(Q(Y))^*|^2
 \ge q^{-3}(q/32)^2(q/2)^2 .
\]
By Q1 the left side is \(O(q)\); the sum over the support with \(|k_l(\xi)|<c q^{-1/2}\) is \(O(c^2q)\). Choosing \(c\) sufficiently small and using \(\|k_l\|_\infty\le4q^{-1/2}\) yields the cardinality lower bound. Q1 gives the cardinality upper bound and, together with the lower bound, both estimates for the absolute sum.

[OPEN] **Q5.** For \(e=N^{-5/13}\), \(m=1+\lfloor\log_2(N^2\sin^2e)\rfloor\), \(q_l=2^l\), and the actual patch transform of Q3, is
\[
 \limsup_{t\to\infty}\frac{1}{\log N}
 \log\!\left(1+\sup_{x\in S^2}\left[
 2^{-m}\!\left(|\mathcal P_{x,e}|+
  \sum_{l=1}^m q_l^{-3}\!\sum_{\xi\in\Xi_l}
  \mathcal K_l(\xi)\widehat W_{x,l}(\xi)\right)
  -(12N-6)\frac{1-\cos e}{2}
 \right]_+\right)\le\frac5{13}\ ?
\]
