[PROVED] Put \(a=A/4,\ g_b(a)=(3-b)/4-(1-b)a\),
\[
 \mathcal M_t(a,C)=\sup_\Pi\#\{w\in\mathcal S_t:|P_{\Pi^\perp}w^+|\le C R^{1-A}\}.
\]
Let \(U_t(r)\) be the maximum exact-minimum-cost shell count in the radius-\(r\) projective tube of a left-right rotation coset. For \(b=65/226,\ 3/8<a<1/2,\ d>0\),
\[
 \mathcal M_t(a,C)\le R^{4g_b(a)+o(1)},\qquad
 U_t(d2^{-at})\le 2^{t g_b(a)+o(t)}.                              \tag{1}
\]

\(\mathit{Proof.}\) Choose
\[
 \max(0,(5A-8)/3)<\xi<2A-3,\qquad D+2>(A-1)/(2A-3-\xi).
\]
The limiting \(s\) at the upper endpoint is \(A-1>0\). Sum 01(3) over \(O(R^{A-\xi})\) packets and 02(4) at \(k=1\) over their hyperplanes. For \(s>0,\ b\ge1/4\) the larger exponent is
\[
 A-\xi+bs=A+b(8-5A)-(1-3b)\xi .
\]
Take the upper limit in \(t\) for fixed \(\xi,D\), then let \(\xi\uparrow2A-3\). This gives \(3-A+b(A-1)=4g_b(a)\), uniformly in the plane. Appendix E represents each projective word by a signed lift \(q=w^+/R\), and distinct words have disjoint lifts. For a great circle \(C_\Pi\),
\[
 {\rm dist}(q,C_\Pi)^2=2-2\sqrt{1-|P_{\Pi^\perp}q|^2}\ge |P_{\Pi^\perp}q|^2 .
\]
The two sphere radii are comparable to \(2^{t/4}\). Thus a word tube of radius \(d2^{-at}\) imposes the condition in \(\mathcal M_t(a,C_{a,d})\). \(\square\)

[PROVED] For \(0<\xi<2A-3\), with either sign of \(s\),
\[
 \sum_{J,H}|E_{J,H}|\le R^{A-\xi+s/4+o(1)},\qquad
 \max_J|\mathcal H_J|\le R^{o(1)} .
\]

\(\mathit{Proof.}\) At \(s\ge0\) use 02(4). Otherwise \(\xi_0=(5A-8)/3>\xi\), and the sum is \(\le R^{o(1)}\mathcal M_t(a,C)\) by the partition. At \(b=65/226\),
\[
 A-\xi+s/4-4g_b(a)=(A-1)(1/3-b)+(\xi_0-\xi)/4>0 .
\]
\(\square\)

[CONDITIONAL: S4al] Equation (1) holds for \(b=1/4\).

\(\mathit{Proof.}\) Use the \(D\)-hyperplane bound of 01 and 02(4). The infimum of \(A-\xi+s/4\) is \((11-3A)/4\), giving \(g_{1/4}(a)=11/16-3a/4\). \(\square\)

[PROVED] For \(0\le b<1/3\), the word bound in (1) for all \(3/8<c<1/2\) implies
\[
 U_t(d2^{-at})\le 2^{[1-(5-b)a/3]t+o(t)},\qquad 0<a\le3/8 .
\]

\(\mathit{Proof.}\) With \(j=\lfloor at/c\rfloor\), nesting and 04(2) give exponent at most \(1-(a/c)(1-g_b(c))\). Let \(c\downarrow3/8\), using \(g_b(3/8)=(3+b)/8\). \(\square\)

[PROVED] For either checked positive control, \(8\mid t,\ 3/8\le a<1/2\), every positive Hopf lift \(\widetilde\nu_t\) satisfies
\[
 \sup_\Pi\widetilde\nu_t\{|P_{\Pi^\perp}q|\le d2^{-at}\}
 \ge 2^{t/2-o(t)}>2^{tg_b(a)+o(t)} .
\]

\(\mathit{Proof.}\) The two pole masses from S4ga \(\mathbf F_{\rm controls}\) are \(2^{t/2}\) and \(1+3c_0 2^{t/2}/(t+3)\), \(0<c_0<1\). Their fibre is \(S^3\cap\langle1,k\rangle\), and \((3+b)/8<1/2\). \(\square\)
