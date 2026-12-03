[PROVED] Put \(c=3/8,\ \eta=37/160,\ (d,m)=(67,34)\). For a based plane \(\Pi\), transverse width \(CN^{-c}\) with \(C>0\) fixed, and phase intervals of lengths \(\asymp N^{-23/160}\), put
\[
 B_t(\Pi)=\sum_{J\in\mathcal P_{\eta,d,m}(t,\Pi)}|Z_J|,\qquad
 S_t(\Pi)=\sum_J |Z_J|.
\]
Use disjoint phase intervals and a fixed partition of the based phase circle at each \(t\). For Haar based planes in \(\mathbb R^4\), and also for Haar left translates of the based pole-fibre plane,
\[
 \mathbb E_\Pi B_t(\Pi)\asymp_C N^{1/4},\qquad
 \Pr_\Pi\{B_t(\Pi)>N^{3/8-\epsilon}\}
 \ll_C N^{-1/8+\epsilon}\quad(0<\epsilon<1/8).
 \tag{1}
\]
For either distribution, almost every fixed frame satisfies \(B_t(\Pi)\ll_{\Pi,C}(t+1)^2N^{1/4}\) for all \(t\).

*Proof.* Round 28 R4 (K1) on the constant function gives \(48(2N-1)\) signed norm-\(n_t\) shell points. For each such point with normalized first embedding \(q\), the squared transverse projection \(|P_{\Pi^\perp}q|^2\) is uniform on \([0,1]\) under either frame law. Indeed the inverse-rotated \(q\) is uniform on \(S^3\), with coordinates \((\sqrt{1-u}\exp(i\theta),\sqrt u\exp(i\phi))\) and volume element \(\tfrac12\,du\,d\theta\,d\phi\). Hence
\[
 \mathbb E_\Pi B_t(\Pi)\le\mathbb E_\Pi S_t(\Pi)
 =48(2N-1)\min(1,C^2N^{-3/4}).
\]
The two lower bounds follow from \(04\_\mathrm{sixteen\_sites}\) (2): injectivity on sixteen sites implies injectivity on their packet, and a containing hyperplane \(L=0\) would give the nonzero kernel element \(L^{34}\). Markov's inequality gives (1), and the measures of the events \(B_t>(t+1)^2N^{1/4}\) have a summable upper bound. \(\square\)

[PROVED] Define \(\mathfrak R_2,\mathfrak R_{\rm all}\) as in F3 and G1. The checked bounds give
\[
 (0,171/67)\subseteq\mathfrak R_2,\qquad
 (0,28/11)\subseteq\mathfrak R_{\rm all}.
\]
For the I6 weak-form reduction, let \(0<\epsilon\le1/8,\ \delta=\min(\epsilon,5/128)\). Then
\[
 \left.
 \begin{aligned}
 \sup_\Pi B_t(\Pi)&\le N^{3/8-\epsilon+o(1)},\\
 \sup_\Pi (S_t(\Pi)-B_t(\Pi))&\le N^{43/128+o(1)}
 \end{aligned}\right\}
 \Longrightarrow\quad
 \left(0,\frac83(1+\delta)\right)\subseteq\mathfrak R_{\rm all}.
 \tag{2}
\]
For the two-round implication it suffices to restrict both suprema to Hopf cap planes. At \(\delta=5/128\) the right endpoint is \(133/48\).

*Proof.* The first two inclusions are F3, with the truncated Gibbs sum of R7, and G1 with the checked S4al bound. In (2), the second exponent is the complementary-packet exponent in I6 system (3), \(43/128=3/8-5/128\). Adding the two bounds gives the uniform shell exponent \(f(c)=c-\delta\), since Appendix E lifts each exact-depth word to its integral numerator. G1 gives
\[
 \ell_c=\min\left(\frac{c}{1+\delta},\,c-\frac{\delta}{3}\right)
       =\frac{c}{1+\delta},
 \qquad 1+\delta\le3c .
\]
Its truncated Gibbs criterion gives every \(\alpha<1/\ell_c\), with the same cap cover and depth split for the fixed-source two-round statement. Fixed multiples of the radius cost \(O_C(1)\) cap centres by the two-dimensional cover of G1. \(\square\)

[PROVED] For either family of planes and fixed \(\epsilon>0\), put
\[
 B_t^{>}(\Pi;\epsilon)=
 \sum_{\substack{J\in\mathcal P_{37/160,67,34}(t,\Pi)\\
                   |Z_J|>N^{37/160-\epsilon}}}|Z_J|.
\]
Then \(0\le B_t(\Pi)-B_t^{>}(\Pi;\epsilon)\ll N^{3/8-\epsilon}\).
For either family the estimate \(\sup_\Pi B_t(\Pi)\le N^{3/8-\epsilon+o(1)}\) requires \(\epsilon\le1/8\).

*Proof.* The omitted packets contribute \(O(N^{23/160}N^{37/160-\epsilon})\). By (1) the supremum is \(\gg N^{1/4}\). \(\square\)

[OPEN] With \(\eta=37/160,\ (d,m)=(67,34)\), determine whether, for some \(0<\epsilon\le1/8\),
\[
 \limsup_{t\to\infty}\frac1t\log_2
 \max\left(1,\sup_\Pi B_t^{>}(\Pi;\epsilon)\right)
 \le\frac38-\epsilon .
\]
Here \(\Pi\) ranges over the Hopf cap planes for \(r=2\), or over all based planes for all rounds.
