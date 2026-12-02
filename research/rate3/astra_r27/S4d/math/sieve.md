[PROVED] Put \(e=N^{-2/5}\), \(m=\lceil N^{1/3}\rceil\), \(X_q=2w_q\in R^4\), \(R=\mathbb Z[\sqrt2]\). Let \(\lambda>0\), \(\gamma\ge0\), \(0\le\eta<1/15\) be fixed. Define
\[
 \mathcal L=\{n\in\mathbb Z:N^\lambda\le n\le2N^\lambda,\ n\equiv1\pmod{170}\},
 \qquad L=|\mathcal L|\asymp N^\lambda .
\]
For every centre \(x\), phase interval \(I_i\), and \(n\in\mathcal L\), choose any \(E_{i,n}\subset(R/nR)^4\) with \(|E_{i,n}|\le N^\gamma\). Write
\[
 T_i=\left\{q\in\mathscr S_x:s(q)\in I_i,\
     \sum_{n\in\mathcal L}\mathbf1_{X_q\bmod nR\in E_{i,n}}\ge L/2\right\},
 \qquad T_i^{<}=\{q\in T_i:a_{F(q)}<N^\eta\},
\]
where \(a_{F(q)}\) is the occupancy of the phase cell of width \(\asymp e\) containing \(q\), with the subdivisions of 26Y, phase (1). Uniformly in \(x\) and all selections,
\[
 \begin{aligned}
 \sum_i |T_i^{<}|^2
 &\ll N^{\gamma+o(1)}\left[A_x+
 N^{-\lambda}\big(A_x+N^{8/15+\eta-6\lambda}+N^{2/5}\big)\right],\\
 \sum_i |T_i|^2
 &\ll N^{o(1)}\left(N^{7/15-2\eta}
       +N^{2/5+\gamma}+N^{8/15+\eta+\gamma-7\lambda}\right).
 \end{aligned}                                                     \tag{1}
\]
In particular, for \((\lambda,\gamma,\eta)=(1/50,1/25,1/100)\),
\[
 \sum_i |T_i^{<}|^2\le N^{133/300+o(1)},\qquad
 \sum_i |T_i|^2\le N^{67/150+o(1)} .                              \tag{2}
\]

*Proof.* Let \(b_{i,n,r}\) count the light endpoints \(q\in\mathscr S_x\) in \(I_i\) with residue \(r\) modulo \(nR\), where light means \(a_{F(q)}<N^\eta\). Cauchy–Schwarz on \(\mathcal L\) and on \(E_{i,n}\) gives
\[
 |T_i^{<}|^2\le
 \left(\frac2L\sum_{n\in\mathcal L}\sum_{r\in E_{i,n}} b_{i,n,r}\right)^2
 \le \frac{4N^\gamma}{L}\sum_{n\in\mathcal L}\sum_r b_{i,n,r}^2 .
\]
The diagonal in the sum over \(i,n,r\) is at most \(LA_x\). A distinct pair in this sum has \(nR\mid\mathfrak c_{qv}\), so \(n^2\mid c_{qv}\), with the integral content and absolute norm of repulsion (1). Also \(c_{qv}\ll N^{1/2}\), by the norm of a nonzero coordinate of \(X_q-X_v\). Thus the pair occurs for \(N^{o(1)}\) possible \(n\). Indeed for \(k=\prod_p p^{a_p}\) and any \(\epsilon>0\), the factors \(a_p+1\) of \(\tau(k)\) satisfy \(a_p+1\le p^{\epsilon a_p}\) for \(p\ge2^{1/\epsilon}\). For each of the finitely many smaller primes, \(\sup_{a\ge0}(a+1)p^{-\epsilon a}<\infty\), proving \(\tau(k)\ll_\epsilon k^\epsilon\).

All distinct pairs occurring have \(c_{qv}\ge N^{2\lambda}\) and both endpoints light. The light-endpoint and short-phase bounds in the proof of repulsion (4), with \(D=N^{2\lambda}\), give at most
\[
 N^{o(1)}\big(A_x+N^{2/5}+N^{8/15+\eta-6\lambda}\big)
\]
such pairs. This proves the first inequality. There are \(O(N^{1/15})\) fine cells per phase interval, so the checked fourth moment gives
\[
 \sum_i |T_i\setminus T_i^{<}|^2
 \ll N^{1/15}\sum_F a_F^2\mathbf1_{a_F\ge N^\eta}
 \le N^{7/15-2\eta+o(1)}.
\]
Use \((a+b)^2\le2a^2+2b^2\) and \(A_x\le N^{2/5+o(1)}\). At the indicated parameters the light exponents are \(2/5+1/25=11/25\) and \(8/15+1/100+1/25-7/50=133/300\). The heavy exponent is \(7/15-2/100=67/150\). \(\square\)

[PROVED] For the parameters of (2), write \(u_i=n_i-|T_i|\). Let \(P^{\circ}_t(x)\) count the D0.4 retained ordered pairs with both endpoints outside \(\bigcup_iT_i\), and put \(p=67/150\). For arbitrary selections as above,
\[
 \sup_{x\in\mathcal R_t}\left(P_t(x)-\frac{2M_tA_x-M_t^2}{m}\right)
 \le N^{p+o(1)}
 \quad\Longleftrightarrow\quad
 \sup_{x\in\mathcal R_t} P_t^{\circ}(x)\le N^{p+o(1)} .             \tag{3}
\]

*Proof.* On \(\mathcal R_t\), D0.3 bounds the number of omitted ordered pairs by \(A_xN^{o(1)}\). Hence
\[
 0\le\sum_i u_i^2-P_t^{\circ}(x)\le N^{2/5+o(1)},\qquad
 P_t^{\circ}(x)\le P_t(x)\le\sum_i n_i^2
 \le2\sum_i u_i^2+2\sum_i |T_i|^2.
\]
Also \(|2M_t A_x-M_t^2|/m\le N^{4/15+o(1)}\) since \(M_t\asymp N^{1/5}\). Apply (2) and \(2/5<p\). \(\square\)

[PROVED] Fix \(d_0,C\ge1\). In each phase bin \(I_i\) choose \(B_i\subseteq\{q\in\mathscr S_x:s(q)\in I_i\}\). Suppose that after an invertible \(R\)-linear coordinate change \(Y=U_iX,\ U_i\in\mathrm{GL}_4(R)\), every \(q\in B_i\) satisfies
\[
 f_{ij}(Y_1,Y_j)=0\quad(j=2,3,4),\qquad
 f_{ij}(a,b)=h_{ij}b^{d_{ij}}+\sum_{k<d_{ij}}f_{ijk}(a)b^k\in R[a,b],
\]
where \(1\le d_{ij}\le d_0,\ h_{ij}\in R\setminus\{0\},\
 |\mathrm N_{K/\mathbb Q}h_{ij}|\le N^C\). Then, uniformly in all these choices,
\[
 \sum_i |B_i|^2\le N^{53/120+o(1)},\qquad
 \frac{67}{150}-\frac{53}{120}=\frac1{200}.
 \tag{4}
\]

*Proof.* Set \(\lambda=1/48,\ X_0=N^\lambda,\ \gamma=2\lambda,\ \eta=1/80\). Write \(H_i=|\mathrm N \prod_j h_{ij}|\) and remove from \(H_i\) its prime factors dividing \(170\), with multiplicities, to obtain \(H'_i\). Uniformly in \(i\), there are \(X_0N^{-o(1)}\) squarefree \(n\in\mathcal L\) coprime to \(H_i\). Indeed \(\mu^2(n)=\sum_{b^2\mid n}\mu(b)\) and inclusion-exclusion over \(a\mid H'_i\) give their count as
\[
 \frac{X_0}{170}\frac{\varphi(H'_i)}{H'_i}
 \prod_{p\nmid 170H'_i}(1-p^{-2})
 +O\big(\sqrt{X_0}(1+\tau(H'_i))\big).
\]
Here one first restricts to \((b,170H'_i)=1\); multiples of \(a b^2\) in the progression have count \(X_0/(170a b^2)+O(1)\). The tail \(b>\sqrt{2X_0}\) in the main term costs \(O(\sqrt{X_0})\). The infinite product is bounded below by \(\prod_{k\ge2}(1-k^{-2})=1/2\), while \(\varphi(H'_i)/H'_i\ge2^{-\omega(H'_i)}\ge1/\tau(H'_i)=N^{-o(1)}\) by the divisor bound above.

For each such \(n\), \(R/nR\) is a product of at most \(2\omega(n)\) finite fields, since \(n\) is odd, squarefree and \(Z^2-2\) has no repeated root at any odd prime. In each field, after fixing \(Y_1\), there are at most \(d_0\) possible values of each \(Y_j,\ j\ge2\), since \(h_{ij}\) is a unit. Thus the residues attained by \(B_i\) number at most
\[
 n^2 d_0^{6\omega(n)}\le N^{\gamma+o(1)} .
\]
Here \(\omega(n)!\le n\) gives \(\omega(n)=o(\log n)\). Choose \(E_{i,n}\) equal to these residues for good \(n\) and empty otherwise. Each \(q\in B_i\) belongs to the selections for at least \(L N^{-o(1)}\) moduli. The Cauchy–Schwarz proof of (1) with this threshold in place of \(L/2\) costs only \(N^{o(1)}\). The three exponents in its last bound are equal:
\[
 \frac7{15}-\frac2{80}=\frac25+\frac2{48}
 =\frac8{15}+\frac1{80}+\frac2{48}-\frac7{48}
 =\frac{53}{120}.\qquad\square
\]
