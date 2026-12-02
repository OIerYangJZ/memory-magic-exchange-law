[PROVED] Let \(K=\mathbb Q(\sqrt2)\), \(O=\mathbb Z[\sqrt2]\), \(N=2^t\), \(R_j=\sqrt{\sigma_j n_t}\asymp N^{1/4}\) with \(n_t\) as in Appendix E, \(R=R_1\), \(a=8/5\), \(e=R^{-a}\). For \(C>0\), \(\Pi\in\operatorname{Gr}_2(\mathbb R^4)\), put
\[
 X_t(\Pi,C)=\{w\in\mathcal O:w\cdot w=n_t,\ |P_{\Pi^\perp}\sigma_1w|\le CRe\},\qquad
 A_t(C)=\sup_\Pi\#X_t(\Pi,C).
\]
Then for every fixed \(C>0\),
\[
 \limsup_{t\to\infty}t^{-1}\log_2 A_t(C)
 \le \frac25-\frac{31}{4520}.
 \tag{1}
\]

*Proof.* Fix \(D\ge2\), \(0<\xi<(D-1)/(5(D+2))\), \(\lambda=R^{-a+\xi}\). Partition \(\arg P_\Pi\sigma_1w\) into intervals \(J\) of lengths \(\asymp\lambda\). Let \(Z_J\) consist of \(z=2w\in O^4\) in one such packet. In the orthonormal frame of the radius and tangent at its midpoint followed by an orthonormal basis of \(\Pi^\perp\), write \(\sigma_1 z/(2R)=(1+r,s,u,v)\). Then
\[
 |s|\ll\lambda,\qquad |u|+|v|\ll_C e,\qquad
 |r|\ll_C \lambda^2,qquad s^2=-2r-r^2-u^2-v^2 .
 \tag{2}
\]
Indeed \(1+r=\sqrt{1-u^2-v^2}\cos(\theta-\theta_J)\). At the other place \(|\sigma_2z|=2R_2\).

Put \(Q(z)=z\cdot z-4n_t\). Use the ordinary \(O\)-coordinate monomials of degree \(\le D\) with the exponent of the second coordinate at most one. For a full square evaluation minor \(\Delta\in O\), extract the radius factors at each embedding. In the first-place unit coordinates change basis to the monomials in (2) with exponent of \(s\) at most one. Both basis changes in the quotient have bounded coefficients by orthogonal substitution and monic reduction. With
\[
 B_D=\binom{D+2}3,\qquad A_D=\frac{D+1}{2}B_D,\qquad S_D=3A_D+B_D,
\]
the exponent sums for \(r,s,u,v\) are \(A_D,B_D,A_D,A_D\) by monomial counting. Hence
\[
 |\mathrm N\Delta|\ll_{D,C}(RR_2)^{S_D}\lambda^{2A_D+B_D}e^{2A_D}
 \ll_{D,C} R^{B_D((D+2)\xi-(D-1)/5)}<1 .
\]
The integral minors therefore vanish. A kernel vector of minors of maximal independent rows, in the original \(O\)-coordinates, yields \(P\in O[z]_{\le D}\setminus(Q)\) of both-place coefficient height \(R^{O_D(1)}\) vanishing on \(Z_J\). Independence modulo \(Q\) follows by monic reduction. An empty packet requires no estimate.

In affine \(K\)-rank at most three take one containing hyperplane. In rank four put \(z_0\in Z_J\). The physical widths of \(z-z_0\) are \(O_C(R\lambda^2),O_C(R\lambda),O_C(Re),O_C(Re)\) in the frame of (2), and \(O(R_2)\) in each conjugate coordinate. On the two-place lattice of forms \(O^4\) apply the orthonormal frame followed by multiplication by the corresponding widths, using fixed positive upper bounds of these orders. The covolume is
\[
 \asymp_C R^4 R_2^4\lambda^3 e^2\asymp_C R^{3\xi}.
\]
For the eight real successive minima \(b_1\le\cdots\le b_8\), the scaled-flag packing argument of S4ga, `coordinates.md`, gives \(\prod b_i\ll_C R^{3\xi}\). The first \(2j-1\) independent vectors have \(K\)-rank at least \(j\). Successively select four independent integral forms of lengths at most \(b_1,b_3,b_5,b_7\), respectively. Each has a nonzero integral pairing with some difference, of absolute norm at least one. Its length is thus \(\gg_C1\). Reorder the forms as rows of \(U\) by decreasing lengths \(L_i\). In the coordinates \(x=U(z-z_0)\),
\[
 x\in O^4,\quad |\sigma_jx_i|\ll_C R^{t_i/2},\qquad
 t_i=\log_R\max(1,L_i)^2,\qquad
 t_1\ge t_2\ge t_3\ge t_4\ge0,\quad \sum_i t_i\le3\xi+o(1).
 \tag{3}
\]
The widths and their reciprocals are \(R^{O(1)}\), so \(U\) has both-place coefficient height \(R^{O(1)}\). Substitute \(z=z_0+U^{-1}x\) in \(Q,P\), clearing denominators by \((\det U)^2,(\det U)^D\). The equations \(F,G\) have height \(R^{O_D(1)}\), \(G\notin(F)\), \(F^h\) nonsingular, and \(F_2\) positive definite at both places. Pulling an affine real two-plane back to the first-place numerators gives at most \(R^{o(1)}\) points by E5, since any three distinct points on the sphere span at least a plane.

Apply the S4ga divisor, curve, projection and slicing estimates from R3, `08_verdicts.md`, statements 2–3, to \(F,G\) with (3) and this two-plane bound. Their hypotheses involve only these integral equations, heights, widths and plane counts. Their bounded exceptional hyperplane families pull back under \(U\) to \(O_D(1)\) hyperplanes \(\mathcal H_J\) of the original \(w\)-space. The terms outside them have exponent at most
\[
 \max\left\{\frac{3\xi}{4},\,
 \frac{t_1}{4}+\min\left(t_4,\frac78\sqrt{t_2t_4}\right)\right\}+o(1)
 \le \frac{195}{226}\xi+o(1)
\]
by the width optimization in R3, statement 3. All integral pairings and minors above use \(z\in O^4\). Equation (2) is a change of real coordinates for bounds on their embeddings.

Using the uniform section bound of `01_sections.md` and \(\#\{J\}\ll R^{a-\xi}\) yields
\[
 A_t(C)\ll_{C,D,\xi}
 R^{a-\xi+(195/226)\xi+o(1)}+R^{a-\xi/4+o(1)} .
\]
For every fixed \(\xi<1/5\), \(\xi>0\), choose \(D\) with \(5(D+2)\xi<D-1\). Take \(t\to\infty\), then \(\xi\uparrow1/5\). Since \(\log_N R\to1/4\), the saving is \((1-195/226)/20=31/4520\). For \(q\in S^3\),
\[
 \operatorname{dist}(q,\Pi\cap S^3)^2
 =2-2\sqrt{1-|P_{\Pi^\perp}q|^2}.
\]
Every coset \(G_1R_zG_2\) is \(\Pi\cap S^3\) in the signed lift since left and right multiplication by unit quaternions are orthogonal. Conversely an oriented orthonormal basis \(b_1,b_2\) of \(\Pi\) gives \(b_1^{-1}b_2\) a pure unit quaternion, conjugate to the \(z\)-axis. Thus (1) applies uniformly at every fixed multiple of the critical tube radius \(N^{-2/5}\). \(\square\)

[CONDITIONAL: S4al] For each fixed \(C>0\),
\[
 \limsup_{t\to\infty} t^{-1}\log_2 A_t(C)\le\frac25-\frac1{80}.
 \tag{4}
\]

*Proof.* With \(D,\xi\) as above put \(\eta=\xi/4<(D-1)/(20(D+2))\). Equations (2)–(3) give S4al's integral packet hypotheses in \(N\)-units with exponents \(t_i\log_N R\) and sum at most \(3\eta+o(1)\). In particular the same \(F,G\) have both-place coefficient heights \(N^{O_D(1)}\), and every first-place affine two-plane meets the packet in \(N^{o(1)}\) points. Apply S4al, `packets.md` (2), through its divisor decomposition, reduction and global counting bounds in these integral coordinates. They give at most \(D\) affine hyperplanes and
\[
 \#\{w\text{ in }J:w\notin\textstyle\bigcup\mathcal H_J\}
 \le N^{3\eta/4+o(1)}=R^{3\xi/4+o(1)} .
\]
In affine rank at most three a single hyperplane suffices. Summing the packets and applying `01_sections.md` gives \(A_t(C)\le R^{a-\xi/4+o(1)}\). Take \(t\to\infty\) for fixed \(D,\xi\), then \(\xi\uparrow1/5\) as in (1), giving (4). Each limiting exponent bound implies the literal bound with any strictly smaller saving for all sufficiently large \(t\). \(\square\)

[PROVED] On \(8\mid t\), both positive controls \(\widetilde A=2I,\rho_t\) violate (1) for tube masses of every positive lift, and violate the corresponding fine-cell fourth-moment bound.

*Proof.* The pole atoms of D0.4a have masses \(b_t=\sqrt N\) and \(b_t=1+3c\sqrt N/(t+3)\), \(0<c<1\). Their full inverse image under the Hopf map is a great circle. For either positive lift its mass on this circle is at least \(b_t=N^{1/2-o(1)}\). Its fine phase-cell masses in the surrounding tube satisfy
\[
 \sum_F a_F^4\ge (\#F)^{-3}\left(\sum_F a_F\right)^4
 \gg_c N^{-6/5}N^2/(t+3)^4=N^{4/5-o(1)} .
 \qquad\square
\]

[OPEN] For each fixed \(C>0\), determine the literal endpoints
\[
 \exists\,t_0(C,\tau)\ \ \forall\,t\ge t_0(C,\tau):
 \quad A_t(C)\le 2^{(2/5-\tau)t},
 \qquad \tau\in\left\{\frac{31}{4520},\frac1{80}\right\}.
\]

[PROVED] For \(\vartheta\in\{195/226,3/4\}\), the phase occupancy inequalities
\[
 n_{J,\mathrm{off}}\le N^{\vartheta\eta+o(1)}
 \quad(|J|\asymp N^{-2/5+\eta},\ 0\le\eta\le1/20),\qquad
 \sum_F a_F^4\le N^{2/5+o(1)}
\]
and (2) of \(\texttt{01\_sections.md}\) for the assigned lists admit total mass \(>N^{2/5-(1-\vartheta)/20}\) with limiting exponent \(2/5-(1-\vartheta)/20\).

*Proof.* Write \(\tau=(1-\vartheta)/20\). Put \(M=\lfloor N^{2/5-\tau}\log N\rfloor\) unit masses at phases \(2\pi j/M\), \(0\le j<M\), with empty assigned lists. Each fine cell of length \(\asymp N^{-2/5}\) contains at most one mass for large \(t\), so \(\sum_F a_F^4=M\le N^{2/5}\). Every interval \(J\) of length \(O(N^{-2/5+\eta})\) contains
\[
 O(1+N^{\eta-\tau}\log N)\le N^{\vartheta\eta+o(1)}
 \qquad\big((1-\vartheta)\eta\le\tau\big).
\]
The assigned sums vanish. \(\square\)
