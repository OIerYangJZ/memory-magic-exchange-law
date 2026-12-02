[PROVED] Let \(N=2^t\), \(a=2/5\), \(e=N^{-a}\), \(m=\lceil N^{1/3}\rceil\). Let \(D_t\) be the parity-ball states, \(A_x\) their signed lift count over \(B(x,e)\), \(n_I\) the signed counts in the \(m\) equal phase intervals, and \(P_t(x)\) the ordered far-conjugate common-interval count of D0.4. Put \(M_t=2(12N-6)e^2\). Uniformly on \(S^2\),
\[
 \sup_x\#(D_t\cap B(x,e))\le N^{31/80+o(1)},\qquad
 \sup_x\sum_I n_I^2\le N^{53/120+o(1)},\qquad
 \sup_x\left(P_t(x)-\frac{2M_t A_x-M_t^2}{m}\right)
 \le N^{7/15-1/40+o(1)} .
 \tag{1}
\]
In particular the D0.6 bound holds on \(D_x(e)>N^{-21/100}\), with
\[
 67/150-53/120=1/200 .
\]

*Proof.* Fix \(d\ge2\), \(0<\eta<(d-1)/(20(d+2))\). Group the critical phase cells inside each \(I\) into packets of \(\asymp N^\eta\) cells each. This is possible with comparable group sizes since \(\eta<1/20<1/15\). Use (2) of \(\texttt{packets.md}\) and (1) of \(\texttt{sections.md}\) with \(C=d\). For \(p=1,2\) the packet occupancies \(n_J\) satisfy
\[
 \sum_J n_J^p
 \ll_d N^{a-\eta+3p\eta/4+o(1)}
          +\sum_{J,i}|J\cap H_{J,i}|^p
 \le N^{a+(p-1)\eta-p\eta/4+o(1)} .
\]
For \(p=1\), \(A_x=\sum_J n_J\) and \(\#(D_t\cap B(x,e))=A_x/8\) by the Clifford stabilizer and the two signs. Each \(I\) contains \(O(N^{a-\eta-1/3})\) packets. Cauchy–Schwarz gives
\[
 \sum_I n_I^2\ll N^{a-\eta-1/3}\sum_J n_J^2
 \le N^{2a-1/3-\eta/2+o(1)} .
\]
Use \(P_t(x)\le\sum_I n_I^2\) and \(M_t^2/m=O(N^{1/15})\). Already \(d=14\), \(1/25<\eta<13/320\) give \(\eta/2>1/50\). Take the upper exponent as \(t\to\infty\) first, then \(d\to\infty,\ \eta\uparrow1/20\). \(\square\)

[PROVED] The quartic estimate (2) of \(\texttt{global.md}\) and the fixed-degree estimate (C) of \(\texttt{algebra.md}\) suffice for
\[
 \sup_x\sum_I n_I^2\le N^{67/150+o(1)}.
\]
*Proof.* In the decomposition of \(\texttt{packets.md}\), the quartic components have exponent at most \(3\eta/4\), and (C) with growth parameter \(N\) bounds the components of degree at least six by \(4\eta/5\). Thus the square sum outside the assigned hyperplanes is \(\le N^{a-\eta+8\eta/5+o(1)}\) over all packets. By \(\texttt{sections.md}\) the assigned hyperplanes cost \(N^{a+\eta/2+o(1)}\). Multiplying by the maximum number of packets per \(I\) gives \(N^{7/15-2\eta/5+o(1)}\). Take \(\eta\uparrow1/20\). \(\square\)

[PROVED] Let \(\mathfrak R_2\) denote the two-round rates. Then
\[
 (0,81/32)\subseteq\mathfrak R_2,\qquad 81/32>300/119 .
 \tag{2}
\]

*Proof.* Write \(C_t(r)=\sup_x\#(D_t\cap B(x,r))\), \(\tau=1/80\), \(\alpha_0=5/2+5\tau/2\). For integers \(j\le t\) with \(j\equiv t\bmod 2\), splitting a reduced word after its outer prefix gives
\[
 C_t(r)\ll 2^{t-j}C_j(r).
\]
Indeed, words of lengths at most \(j\) of the prescribed parity already belong to the parity ball at \(j\). For each length \(k>j\), the at most \(O(2^{k-j})\) prefixes of length \(k-j\) move the cap by a rotation, and the suffix of length \(j\) supplies a state of \(D_j\). The bounded Clifford frames are absorbed in the constant, by the three-regular word tree of the parity ball.

At resolution \(r=c\,2^{-L}\), with \(c>0\) fixed, let \(j\) be the largest integer of the parity of \(t\) with \(r\le2^{-2j/5}\). For \(t\le j\), (1) gives \(C_t(r)\le 2^{(2/5-\tau)t+o(t)}\). For \(t>j\),
\[
 \log_2 C_t(r)\le t-(3/5+\tau)j+o(j),\qquad j=5L/2+O_c(1).
\]
Fix \(0<\alpha<\alpha'<\alpha_0\). For \(t\le\alpha' L\) these two bounds are at most \(t/\alpha'+o(t)\): in the second range use
\(\alpha'-1<(3/5+\tau)5/2\); in the first use
\(1/\alpha_0>2/5-\tau\). The cap Gibbs sum of D0.4 for \(\alpha\) at these depths is bounded by a constant times
\(\sum_{t\ge1}2^{-(1/\alpha-1/\alpha')t+o(t)}<\infty\).
For \(t>\alpha'L\) the grid alphabet gives \(O(2^L\sum_{t>\alpha'L}2^{-t/\alpha})=o(1)\). This proves (2) by the two-round Gibbs reduction. \(\square\)

[PROVED] For the positive fixed-source controls \(\widetilde A=2I,\rho_t\) of D0.4a, their pole cap masses \(C_t^*(k,e)\) and their fine-cell lift masses \(a_F^*\) satisfy, for \(8\mid t\),
\[
 C_t^*(k,e)\gg_c\frac{\sqrt N}{t+3},\qquad
 \sum_F (a_F^*)^4\gg_c N^{4/5}(t+3)^{-4}.
\]
*Proof.* Their respective pole atoms are \(\sqrt N\) and \(1+3c\sqrt N/(t+3)\), \(0<c<1\). For any positive lift, Hölder gives \(\sum_F(a_F^*)^4\ge (\sum_Fa_F^*)^4/(\#F)^3\), with \(\#F\asymp N^{2/5}\). \(\square\)

[PROVED] For
\[
 \tau_*:=\frac25-\limsup_{t\to\infty}\log_N C_t(N^{-2/5})
\]
one has \(1/80\le\tau_*\le1/5\). For the literal bound without \(o(1)\), every \(\tau<1/80\) is admissible for sufficiently large \(t\).
*Proof.* The lower bound is (1). Integration over cap centres in probability area gives \(\int\#(D_t\cap B(x,e))\,dx=(12N-6)e^2/4\asymp N^{1/5}\). \(\square\)

[OPEN] Determine \(\tau_*\in[1/80,1/5]\) and the endpoint in the literal inequality. In particular determine the truth values of
\[
 \exists\epsilon>0:\quad C_t(N^{-2/5})\le N^{31/80-\epsilon+o(1)},
 \qquad
 \exists t_0\ \forall t\ge t_0:\quad C_t(N^{-2/5})\le N^{31/80}.
\]

[PROVED] The column-supremum full-basis norm estimate in (1) of \(\texttt{packets.md}\) gives \(\sup_d\eta_d=1/20\). The packet occupancy and fourth-moment inequalities used in (1), even imposed simultaneously at every \(0\le\eta\le1/20\), admit exponent savings of at most \(1/80\) for the total mass and \(1/40\) for the common-interval square sum.

*Proof.* For \(\eta>0\) take real unit first-place rows of the form
\[
 (1-U,Bx,ey,ez),\qquad
 U=1-\sqrt{1-B^2 x^2-e^2(y^2+z^2)} .
\]
Uniformly on a small fixed cube of \((x,y,z)\), \(U/B^2\to x^2/2\) for \(0<\eta<a\). After division by its column scale the chart monomial tends to \(2^{-l}x^{i+2l}y^jz^k\). These are distinct monomials since \(i\in\{0,1\}\). Select successively as many cube points as there are columns to obtain invertible evaluation: a deficient span throughout the cube would give a nonzero polynomial identically zero there. Independently choose full-rank conjugate unit-sphere rows in the unrotated basis, by the monic sphere relation (a reduced form vanishing on both real sheets has both coefficients zero). The two real determinants then attain the scale \((RR')^{3L+I}B^{2L+I}e^{2L}\) up to positive constants for fixed \(d\); these are real test configurations for the norm *upper estimate*. Its exponent is negative exactly at \(\eta<\eta_d\), and \(\eta_d\uparrow1/20\).

For the occupancy inequalities take \(\lfloor N^{31/80}\rfloor\) equally spaced unit masses on the phase circle. Each critical cell contains at most one mass for large \(N\), so \(\sum_F a_F^4\le N^{2/5}\). Every interval of length \(O(eN^\eta)\) contains
\[
 O(1+N^{\eta-1/80})=O(N^{3\eta/4})\qquad (0\le\eta\le1/20).
\]
Use empty hyperplane lists at every scale; their assigned mass is zero. The common-interval occupancies are \(N^{31/80-1/3+o(1)}\) and \(\sum_I n_I^2=N^{2(31/80)-1/3+o(1)}=N^{53/120+o(1)}\). \(\square\)
