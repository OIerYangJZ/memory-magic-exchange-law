[PROVED] For \(C>0,\ 3/8<a<1/2,\ N=2^t,\ A=4a,\ R=\sqrt{\sigma_1 n_t}\), put
\[
 \mathcal M_t(a,C)=
 \sup_{\Pi\in{\rm Gr}_2(\mathbb R^4)}
 \#\{w\in\mathcal S_t:|P_{\Pi^\perp}\sigma_1 w|\le C R^{1-A}\},
 \qquad g_b(a)=\frac{3-b}{4}-(1-b)a .
\]
For \(b=65/226\),
\[
 \mathcal M_t(a,C)\le R^{4g_b(a)+o_{a,C}(1)},\qquad
 U_t(d\,2^{-at})\le 2^{t g_b(a)+o_{a,d}(t)}\quad(d>0),             \tag{1}
\]
where \(U_t\) counts exact minimum-cost words in a projective coset tube as in \(04\).

*Proof.* Fix
\[
 \max\{0,(5A-8)/3\}<\xi<2A-3,\quad
 D\ge2,\quad D+2>\frac{A-1}{2A-3-\xi},\quad s=8-5A+3\xi .
\]
The interval is nonempty since \(2A-3>0\) and \(8-5A+3(2A-3)=A-1>0\).
Apply \(01\), (3), to \(O(R^{A-\xi})\) intervals. Apply \(02\), (2), with \(k=1\) to their exceptional hyperplanes. Both estimates are uniform in \(\Pi\). Since \(s>0,\ b\ge1/4\),
\[
 \mathcal M_t(a,C)
 \ll R^{A-\xi+bs+o(1)}+R^{A-\xi+s/4+o(1)}
 \ll R^{A+b(8-5A)-(1-3b)\xi+o(1)} .
\]
Take \(\limsup_{t\to\infty}\log_R\) at fixed \(\xi,D\), then \(\xi\uparrow 2A-3\). Since \(3b<1\), the exponent tends to
\[
 A-(2A-3)+b(A-1)=3-A+b(A-1)=4g_b(a).
\]
Appendix E represents each cost-\(t\) word by a signed \(q=w^+/R\), \(w\in\mathcal S_t\). The lifts of \(G_1R_zG_2\) form a great circle \(\Pi\cap S^3\); for a unit \(q\),
\[
 |P_{\Pi^\perp}q|\le {\rm dist}(q,\Pi\cap S^3)
   =\sqrt{2-2\sqrt{1-|P_{\Pi^\perp}q|^2}} .
\]
As \(R\asymp 2^{t/4}\), radius \(d2^{-at}\) imposes \(|P_{\Pi^\perp}q|\le C_{a,d}R^{-A}\). Distinct projective words have disjoint pairs of lifts. This proves (1). \(\square\)

[PROVED] For \(3/2<A<2,\ 0<\xi<2A-3,\ s=8-5A+3\xi\), the sections of \(02\) satisfy
\[
 \sum_J\sum_{H\in\mathcal H_J}|E_{J,H}|\le R^{A-\xi+s/4+o(1)}
 \qquad\big(\max_J|\mathcal H_J|\le R^{o(1)}\big).
\]

*Proof.* For \(s>0\) use \(02\), (2). For \(s\le0\) put \(\xi_0=(5A-8)/3\ge\xi\). The sum is at most \(R^{o(1)}\mathcal M_t(A/4,C)\) because the packets partition the phases. For \(b=65/226\),
\[
 A-\xi+s/4-\big[3-A+b(A-1)\big]
 =(A-1)(1/3-b)+(\xi_0-\xi)/4>0 .
\]
Apply (1). \(\square\)

[CONDITIONAL: S4al] Equation (1) holds for \(b=1/4\), i.e.
\[
 \mathcal M_t(a,C)\le R^{(11-3A)/4+o_{a,C}(1)},\qquad
 U_t(d\,2^{-at})\le 2^{(11/16-3a/4)t+o_{a,d}(t)} .
\]

*Proof.* Use \(01\), (4), on the complements of the hyperplanes and \(02\), (2), on their union. The exponent before the infimum is \(A-\xi+(8-5A+3\xi)/4\). Its infimum is \((11-3A)/4\). The same lift inequality gives the word estimate. \(\square\)

[PROVED] Let \(0\le b<1/3,\ d>0\). If \(U_t(d2^{-ct})\le 2^{t g_b(c)+o_{c,d}(t)}\) for every \(3/8<c<1/2\), then for \(0<a\le3/8\)
\[
 U_t(d2^{-at})\le 2^{t[1-(5-b)a/3]+o_{a,d}(t)}.                     \tag{2}
\]

*Proof.* For fixed \(c>3/8\) in the indicated interval, \(j=\lfloor at/c\rfloor\) gives \(d2^{-at}\le d2^{-cj}\). By \(04\), (2),
\[
 \limsup_{t\to\infty}t^{-1}\log_2\max(1,U_t(d2^{-at}))
 \le 1-\frac ac(1-g_b(c)).
\]
Let \(c\downarrow3/8\), using \(g_b(3/8)=(3+b)/8\). \(\square\)

[PROVED] For \(8\mid t\), let \(\nu_t\) be either positive control in state-count normalization, and \(\widetilde\nu_t\) any positive lift by \(p_k(q)=qk\bar q\). For every \(3/8\le a<1/2\), \(d>0\) and \(0\le b<1/3\),
\[
 \sup_{\Pi}\widetilde\nu_t\{q:|P_{\Pi^\perp}q|\le d2^{-at}\}
 \ \ge\ 2^{t/2-o(t)}\ >\ 2^{t g_b(a)+o(t)} .
\]

*Proof.* The pole \(k\) has masses \(\sqrt N\) for \(\widetilde A=2I\), and \(1+3c_0\sqrt N/(t+3)\) for \(\rho_t\), \(0<c_0<1\), by S4ga, \(\mathbf F_{\rm controls}\). Its inverse image is \(S^3\cap\operatorname{span}_{\mathbb R}(1,k)\). Use \(g_b(a)\le(3+b)/8<1/2\). \(\square\)
