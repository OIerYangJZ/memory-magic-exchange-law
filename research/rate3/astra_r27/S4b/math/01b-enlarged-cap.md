[PROVED] Put \(N=2^t,\ e=N^{-2/5},\ R_0=N^{-3/10},\ m=\lceil N^{1/3}\rceil,\ M=|\mathscr Q_t|e^2/4\), with the signed shell \(\mathscr Q_t\), normalized conjugates \(q'\), Hopf map \(\pi\), and \(D_x\) of 25D D0.3. For \(x=\pi(g)\), use \(s_x(q)=\arg\langle g,q\rangle\), equal intervals \(I_i\) of length \(2\pi/m\), and their equal subdivisions \(F\) of length \(\asymp e\) from 26Y, phase (1). For every sufficiently large \(t\) there exist \(x\) and \(\mathscr A\subset\mathscr Q_t\) with
\[
 D_x(e)>N^{-21/100},\qquad \pi(\mathscr A)\subset B(x,R_0),\qquad
 A=|\mathscr A|=N^{2/5+o(1)},\qquad
 a_F=\#\{q\in\mathscr A:s_x(q)\in F\}\le1.
\]
For distinct \(q,v\in\mathscr A\) in a common \(I_i\), with \(\ell\) the projective tree length,
\[
 |q'-v'|>c_0N^{-41/600},\qquad
 \min(\ell(\bar qv),\ell(v\bar q))>8t/5.
\]
Put \(n_i=\sum_{F\subset I_i}a_F\), \(B(q,v)=\max(e,|s_x(q)-s_x(v)|_{2\pi})\). Let \(P_{\mathscr A}\) count ordered same-interval pairs of \(\mathscr A\) satisfying \(|q'-v'|B(q,v)^{2/3}>c_0N^{-67/200}\). Then
\[
 \sum_F a_F^4=A,\qquad P_{\mathscr A}-(2MA-M^2)/m=N^{7/15+o(1)}.       \tag{1b}
\]
For each \(q_0\in\mathscr A\), the principal-ideal characters of 01-duality satisfy
\[
 \chi_h\big((\overline{u(q_0)}u(q)+\overline{v(q_0)}v(q))\big)
 =e^{8ih(s_x(q)-s_x(q_0))}+O(|h|R_0^2)\qquad(q\in\mathscr A,\ h\in\mathbb Z).
\]
The angular error before multiplication by \(8h\) is \(O(R_0^2)=o(e)\).

*Proof.* Use probability area \(d\sigma(x)\) and choose a measurable unit lift \(g=g(x)\). Write \(n_F^*(x)\) for the fine occupancies of the full shell in \(B(x,R_0)\), and \(A^*(x)=\sum_F n_F^*(x)\). For \(q,v\) in this cap, decompose \(q=g\lambda_q+\xi_q\), \(\langle g,\xi_q\rangle=0\), with \(|\xi_q|=|\pi(q)-x|/2\), \(\lambda_q=e^{is_x(q)}\sqrt{1-|\xi_q|^2}\), and likewise for \(v\). The complex axial coordinate \(a+ib\) of \(h_0=\bar qv=a+b\mathbf k+c\mathbf i+d\mathbf j\) therefore satisfies
\[
 a+ib=\bar\lambda_q\lambda_v+\langle\xi_q,\xi_v\rangle
 =e^{i(s_x(v)-s_x(q))}+O(R_0^2).
\]
This proves the character assertion after multiplying the axial coordinate by the common positive squared spinor radius. If the circular phase gap is \(\le w\), with \(e\ll w\ll R_0\), then \(1-a\ll R_0^2,\ |b|\ll w\), since \(R_0^2=o(e)\). The same bounds hold for \(w\asymp e\).

At projective length \(\ell(h_0)=2j\), put \(S=2^j\), \(r_j=(\sqrt2)^j\). Then \(2r_j(a,b,c,d)\in\mathbb Z[\sqrt2]^4\), and \((a^\bullet,b^\bullet,c^\bullet,d^\bullet)\) are the coordinates of \(\overline{q'}v'\) by the common-norm representation of 25D D0.3a. Suppose \(|q'-v'|\le C\), where \(0<C\le2\), including \(C=2\) for all pairs. Then \(1-a^\bullet\le C^2/2,\ |b^\bullet|\le C\). Exclude \(q=v\). The nonzero element \(2r_j(1-a)\) has absolute field norm at least one, hence \(S R_0^2 C^2\gg1\). Spacing by the norm of a nonzero difference gives \(O(SR_0^2C^2)\) choices of \(a\) and \(O(1+SwC)\) choices of \(b\). For \(w\gg e\),
\[
 SwC\gg w/(R_0^2 C)\gg e/R_0^2\gg1.
\]
At fixed \(a,b\), \(2r_j(c+id)\) has fixed relative norm of polynomial height. For nonzero norm its principal ideal divides the norm ideal, with \(N^{o(1)}\) choices by the divisor bound in degree four. Generators of fixed relative norm differ by units of absolute value one at both complex places, a finite group by lattice discreteness. Zero norm gives \(c=d=0\). Thus there are at most \(N^{o(1)}S^2 R_0^2w C^3\) signed quotients in the layer.

Each such quotient has \(O(N/S)\) factorizations. For its projective class \(h\) the two factors are \(k,kh\), and \(k^{-1}o\) belongs to the intersection of the tree balls of radius \(t\) at \(o,ho\). This intersection lies in the ball of radius \(t-j\) at their midpoint, with \(O(2^{t-j})\) vertices and bounded Clifford stabilizer and sign multiplicities. For each factor pair the admissible \(x\)'s have area \(O(R_0^2)\). Consequently the expected number of distinct ordered pairs with gap \(\le w\) and conjugate distance \(\le C\) is
\[
 \ll N^{2+o(1)}R_0^4 w C^3.                                            \tag{2b}
\]
Taking \(w\asymp e\) large enough for one fine cell and \(C=2\), and including the diagonal, gives
\[
 \int A^*\,d\sigma=|\mathscr Q_t|R_0^2/4\asymp N^{2/5},\qquad
 \int\sum_F (n_F^*)^2\,d\sigma\le N^{2/5+o(1)},\qquad
 \int (A^*)^2\,d\sigma\le N^{4/5+o(1)},
\]
the last inequality by \(\#F\ll e^{-1}\). For \(w=2\pi/m,\ C=c_0N^{-41/600}\), (2b) is \(N^{157/600+o(1)}\).

For a distinct same-coarse-interval pair, both quotients have distance \(O(R_0)\) to \(1\), since \(|q-v|^2=2(1-a)\). For either quotient use its own length \(2j\), the trace width \(O(R_0^2)\), one vector coordinate of width \(O(R_0)\), unrestricted conjugates, and the same binary norm bound. There are \(O(N^{o(1)}S^2R_0^3)\) quotients. For the left quotient the factorization bound follows by inverting the factors. Summing only \(S\le N^{4/5}\), the expected count for either length cutoff is
\[
 \ll N^{1+o(1)}N^{4/5}R_0^5=N^{3/10+o(1)}.                            \tag{3b}
\]

By Cauchy the set \(A^*\ge\tfrac12\int A^*\,d\sigma\) has measure \(\ge N^{-o(1)}\). The excluded centres \(D_x(e)\le N^{-21/100}\) have measure \(O(N^{-23/100})\) by the direction count in 01-duality. By Markov, the set where the sum of the three deletion counts in (2b)–(3b) exceeds \(N^{7/20}\) has measure \(\le N^{-1/20+o(1)}\). The remaining set still has measure \(\ge N^{-o(1)}\), so some centre there has \(\sum_F(n_F^*)^2\le N^{2/5+o(1)}\) by integration. For this centre Cauchy gives \(\#\{F:n_F^*>0\}\ge (A^*)^2/\sum_F(n_F^*)^2\ge N^{2/5-o(1)}\). Choose one lift in each occupied fine cell and discard all endpoints of the three deletion counts. At most \(2N^{7/20}\) lifts are lost. The asserted separation and length bounds hold. Since \(41/600+(2/3)(2/5)=67/200\), all distinct same-interval pairs survive in \(P_{\mathscr A}\). Finally \(n_i\ll N^{1/15}\), \(A^2/m\le\sum_i n_i^2\le A\max_i n_i\), \(P_{\mathscr A}=\sum_i n_i^2-A\), and \(MA/m\ll N^{4/15+o(1)}\). This gives (1b). \(\square\)
