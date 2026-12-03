[PROVED] Let \(Z_a(\Pi)\) be the doubled order numerators \(z=2w\) of norm \(\nu(z)=4n_j\) in \(X_{a,0}(\Pi)\) of \(\mathrm{joint}\), \(N=2^j\). Put
\[
 c=3/8,\qquad a_*=2/5,\qquad q_c=37/100,\qquad q_{a_*}=8/25 .
\]
Use the integers \(X,Y,d,e,u,V\) of \(\mathrm{descent}\), (1)–(2), and put \(k=4(V_1^2+V_2^2)\). For \(X,Y\ne0\) put \(h_X=h(X),h_Y=h(Y)\) as in (5) there. Define
\[
 \begin{split}
 R_a(\Pi)=\{z\in Z_a(\Pi):\ &X,Y\ne0,\quad
 \min(\operatorname{odd}(d),\operatorname{odd}(e))>N^{q_a/2},\\
 &\min(|h_X|,|h_Y|)>N^{(q_a-1/4)/3},\quad
 \min(k,8N-k)>N^{q_a}\},\qquad a\in\{c,a_*\}.
 \end{split}                                                        \tag{1}
\]
For \(r>0\) write \(T^-_r(\Lambda)=\{z:|P_{\Lambda^\perp}z^-|\le C R_-N^{-r}\}\), with \(C\ge1\) fixed. For a union \(S\) of surface divisors of bounded degree on the projective shell, let \(M_1,M_2\) be its hyperplane-section and nonlinear component counts. For every \(S\) and every list \(\mathcal L\) of real two-planes,
\[
 \begin{aligned}
 Z&=Z_a(\Pi),\qquad E=\#\bigl(R_a(\Pi)\setminus(S\cup\!\!\bigcup_{\Lambda\in\mathcal L}T^-_a(\Lambda))\bigr),\\
 \#(Z\setminus S)&\le E+N^{q_a+o(1)}+|\mathcal L|N^{b_a+o(1)},\\
 \#Z&\le \#(Z\setminus S)+M_1 N^{h_a+o(1)}+M_2N^{s_a+o(1)},\\
 \begin{array}{c|cccc}
  a&q_a&b_a&h_a&s_a\\ \hline
  3/8&37/100&13/80&53/160&5/16\\
  2/5&8/25&7/50&8/25&3/10
 \end{array}
 \end{aligned}                                                       \tag{2}
\]
In particular the points discarded from \(Z_c(\Pi)\) in (1) cost \(N^{37/100+o(1)}\) over all its critical subcaps together.

*Proof.* For \(\nu(X)\nu(Y)=0\) the cost is \(O(1)\) by the dyadic four-square reduction. For the two odd parts use (4) of \(\mathrm{descent}\); for the primitive vectors use (5) there. By (1) of \(\mathrm{galois}\), \(|x_+-x_-|^2=k/(2N)\), and the first or last \(1+\lfloor N^{q_a}\rfloor\) values of \(k\) together cost \(N^{q_a+o(1)}\) on the entire shell. This proves the discarded-point bound. Intersecting the two tubes and then summing (2) of \(\mathrm{sections}\) gives the \(\mathcal L\)-term. Summing (1) of \(\mathrm{sections}\) gives the last two terms. \(\square\)

[PROVED] The following two reductions hold, separately for Hopf planes \(\Pi=g\langle1,\mathbf k\rangle\) and for all \(\Pi\in\mathrm{Gr}_2(\mathbb R^4)\). All degree bounds are independent of \(j,\Pi\).

\[
\begin{array}{c|ccc}
 a& M_1+M_2&|\mathcal L|&E\\ \hline
 2/5 &N^{o(1)}&\le N^{9/50+o(1)}&\le N^{8/25+o(1)}
\end{array}                                                         \tag{3}
\]
Existence of lists as in (3) at every critical subcap implies a coarse count \(N^{37/100+o(1)}\). For \(0<\delta<1/200\),
\[
 \begin{array}{c|cccc}
 a&M_1&M_2&|\mathcal L|&E\\ \hline
 3/8 &\le N^{7/160-\delta}&\le N^{1/16-\delta}
     &\le N^{17/80-\delta}&\le N^{3/8-\delta}
 \end{array}                                                        \tag{4}
\]
implies a coarse count \(N^{3/8-\delta+o(1)}\). The existence assertions in (3), (4), with \(E\) defined on (1), are equivalent to the respective covering targets up to \(o(1)\) in exponents and, in (4), decreasing the positive saving. The resulting rate suprema are at least \(67/25\) and \(8(1+\delta)/3\), respectively, for \(r=2\) under the Hopf-plane assertions and for all rounds under the all-plane assertions.

*Proof.* In (2) use \(9/50+7/50=8/25\). The coarse cap in \(S^2\) has a critical cap cover of size \(O(N^{2(a_*-c)})=O(N^{1/20})\) by area packing. The same count covers a coset tube by critical tubes, by G1, 04, (1), or by applying the same cap cover to \(q\mapsto qv\bar q\) at its fixed source \(v\). Summing \(N^{8/25+o(1)}\) gives \(N^{37/100+o(1)}\). At \(c\), use
\[
 17/80+13/80=7/160+53/160=1/16+5/16=3/8 .
\]
For the converse reductions take \(\mathcal L=\varnothing\) and the original component lists; \(R_a\subset Z_a\). For the forward reductions keep \(S\) and use the first inequality of (2) to absorb the conjugate tubes into the off-component count.

If the uniform exact-cost count at \(c\) is \(2^{(c-\epsilon)j+o(j)}\) or smaller, \(0<\epsilon\le1/8\), put \(s=c/(1+\epsilon)\). Depth splitting at \(i=\lfloor sj/c\rfloor+O(1)\) at radius \(O(2^{-sj})\) gives exponent \(1-(1-c+\epsilon)s/c=s\) at depth \(j\). The bounded adjustment absorbs the radius constant and parity. The same calculation uses the parity-ball prefix inequality for the two-round state counts. The checked F4 Gibbs criterion with the short-cost sum truncated at \(\lceil\alpha\log_2(Q-1)\rceil\) gives every \(\alpha<1/s\) in the corresponding rounds. Take \(\epsilon=1/200\) or \(\epsilon=\delta\). \(\square\)

[PROVED] For unrestricted centres, let \(C_j\) be the state cap supremum, \(U_j\) the exact-cost coset tube supremum, and \(\mathfrak R_2,\mathfrak R_{\rm all}\) the rate sets. At each fixed \(D_0>0\),
\[
 \max(C_j(D_0N^{-c}),U_j(D_0N^{-c}))\le N^{13/32+o(1)},\qquad
 \sup\mathfrak R_2\ge171/67,\qquad
 \sup\mathfrak R_{\rm all}\ge28/11 .                                \tag{5}
\]
The unconditional parallel hyperplane covers with zero remainder in \(\mathrm{joint}\) have list exponents \(5/16\) at \(c\), \(3/10\) at \(a_*\).

*Proof.* For \(c<a<2/5\) the checked G1, 03 with S4al gives shell exponent \(11/16-3a/4\). A codimension-two cover from \(c\) to \(a\) costs \(N^{2(a-c)+o(1)}\); take the limsup in \(j\), then \(a\downarrow c\). The rate inequalities are checked F3, 09, (1) with the truncated Gibbs tail, and G1, 05 with S4al. The two lists follow from the shortest integral form in (3) of \(\mathrm{joint}\). \(\square\)

[CONDITIONAL: H1] Uniformly for fixed \(D_0>0\),
\[
 \max(C_j(D_0N^{-c}),U_j(D_0N^{-c}))\le N^{107/268+o(1)},\qquad
 \min(\sup\mathfrak R_2,\sup\mathfrak R_{\rm all})\ge121/47 .
\]

*Proof.* \(g(c)=(47-54c)/67=107/268,\quad g(47/121)=47/121\). Apply H1 at the two indicated exponents and the checked F4 criterion at the fixed point. \(\square\)

[OPEN] In the integer parametrization \(\mathrm{descent}\), (1)–(2), restricted to \(z\in 2\mathcal O\), do there exist a fixed degree bound and lists satisfying (3) uniformly in all critical subcaps, or a fixed degree bound and \(\delta>0\) satisfying (4) uniformly in all coarse caps, first for Hopf planes, then for all real two-planes? In (4) the remaining points satisfy simultaneously
\[
 \begin{gathered}
 d=(M+u)/2,\quad e=(M-u)/4,\quad
 \min(\operatorname{odd}(d),\operatorname{odd}(e))>N^{37/200},\\
 \min(|h_X|,|h_Y|)>N^{1/25},\quad
 N^{37/100}<4(V_1^2+V_2^2)<8N-N^{37/100},\qquad
 XP\equiv0\bmod d\mathbb H(\mathbb Z).
 \end{gathered}
\]
The count inequality for a strict rate gain at \(c\) is \(f(c)\le3/8-\epsilon\), \(\epsilon>0\). The exponent gaps in (5) and under H1 are \(1/32+\epsilon\) and \(13/536+\epsilon\), respectively.

[PROVED] The mixed archimedean test \(\mathrm{joint}\), (1), applied on phase intervals times full conjugate tubes, cannot by a unit allowance per product set give an exponent below \(3/8\) for an unrestricted conjugate sphere. The comparison of the F3 surface-flag determinant with the one-place cap determinant, charging every allowed smooth class separately, also gives an allowance exponent at least \(3/8\).

*Proof.* For the first comparison let \(p\in[0,c]\) be the plus phase exponent and \(v\ge0\) the conjugate tube exponent. For fixed maximal degree \(d\), (1) of \(\mathrm{joint}\) requires
\[
 p+v>c+(1/2-p)/(d+1),\qquad
 p+2v>c+\frac{1}{4(d+1)} .
\]
The second inequality follows by minimizing \(2c-p+2(1/2-p)/(d+1)\) at \(p=c\). On the product of the plus core circle and the minus unit sphere the normalized measure of such a tile is \(O(N^{-p-2v})\): the conjugate marginal of a tube is \(O(N^{-2v})\) by the spherical area formula for the Hopf image. Any cover of the product incurs at least \(N^{c+1/(4(d+1))+o(1)}\) unit allowances. This counts geometric tiles before any test for integral occupancy.

For the second comparison at \(v=0,\ a=c\), the norm upper exponent in \(\mathrm{joint}\), (1), is \((c-p)d^4/6+O(d^3)\). In the F3, 08 surface flag the smooth-class divisibility lower exponent at \(p_0^{2l}=N^{\kappa+o(1)}\) for a small odd prime \(p_0\) is \(\kappa d^4/4+O(\kappa d^3)\) to leading order in \(d\). Indeed the sum for the rectangular hyperplane blocks is \(\kappa\sum_{i=0}^d i(i+1)^2\); the general bounded-degree flag uses the same leading lower bound. The strict leading comparison requires \(\kappa>2(c-p)/3\). Charging the full \(N^{2\kappa+o(1)}\) smooth surface-class allowance once per phase interval gives exponent
\[
 p+2\kappa>p+4(c-p)/3=c+(c-p)/3\ge c .
\]
Retaining the exact one-point labels \(L\) gives the nonintegral configurations (4)–(7) of \(\mathrm{galois}\), even with the indicated packet and fourth-moment bounds. For \(\widetilde A=2I,\rho_j\), along \(8\mid j\), the pole masses are \(\sqrt N,\ 1+3b_0\sqrt N/(j+3)\), respectively, \(0<b_0<1\), by checked F3, 09. The pole fibre lies in the plane spanned by \(1,\mathbf k\). Every integral point in it also has both \(\mathbf i,\mathbf j\) coordinates zero at the conjugate embedding, hence \(k=0\) in (1). The mass of any positive lift there exceeds the E5 plane allowance, the \(N^{o(1)}\) multiplicity allowance at \(k=0\), and \(N^{3/8+o(1)}\). \(\square\)
