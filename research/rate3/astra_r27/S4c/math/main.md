[PROVED] Let \(N=2^t\), \(e=N^{-2/5}\), \(m=\lceil N^{1/3}\rceil\), \(\mathcal R_t=\{x\in S^2:D_x(e)>N^{-21/100}\}\). Use all signed lifts \(q\) of the parity ball, their normalized conjugates \(q'\), and the phase intervals \(I\) of D0.3–D0.4. Write \(n_I\) for the occupancy over the cap \(B(x,e)\), \(A_x=\sum_I n_I\), \(M_t=8(12N-6)e^2/4\), and \(P_t(x)\) for the number of ordered common-interval pairs with
\[
 |q'-v'|\max\{e,|\operatorname{phase}(q)-\operatorname{phase}(v)|_{\mathbb R/2\pi\mathbb Z}\}^{2/3}>c_0 N^{-67/200}.
\]
Then
\[
 \boxed{\quad
 \sup_{x\in\mathcal R_t}\sum_I n_I^2\le N^{7/15-1/10000+o(1)},\qquad
 \sup_{x\in\mathcal R_t}\left(P_t(x)-\frac{2M_t A_x-M_t^2}{m}\right)
 \le N^{7/15-1/10000+o(1)} .\quad}
\]
Consequently every \(0<\alpha<20001/8000\) is an \(r=2\) exchange rate.

*Proof.* Use (1)–(3) of `packets.md`, the quartic curve bound of `curves.md`, and (4)–(7) of `sections.md`. Put \(a=2/5\), \(\eta=3/250\), \(s=a-\eta\), \(\epsilon_0=1/10000\). For each packet \(J\), write \(b_J\) for its occupancy outside its at most two exceptional hyperplanes, and \(E\) for the subsets on those hyperplanes. In affine dimension \(\le3\) take \(b_J=0\). Uniformly
\[
 b_J\le N^{189\eta/200+o(1)},\qquad
 \sum_J b_J\le A_x\le\sum_F a_F^4\le N^{a+o(1)}.
\]
Here (5) is the supplied uniform fine-cell fourth moment of round 26 Y. Since \((11/200)\eta=33/50000>\epsilon_0\), (6) gives
\[
 \sum_J n_J^2\le3\sum_J\left(b_J^2+\sum_{E\text{ in }J}|E|^2\right)
 \le N^{a+\eta-\epsilon_0+o(1)}.
\]
There are \(O(N^{s-1/3})\) packets per \(I\). Cauchy–Schwarz within \(I\) gives exponent
\[
 s-1/3+a+\eta-\epsilon_0=2a-1/3-\epsilon_0=7/15-\epsilon_0 .
\]
Now \(P_t\le\sum_I n_I^2\), \(M_t^2/m\ll N^{1/15}\). On \(\mathcal R_t\), \(A_x^2\le m\sum_I n_I^2\) gives cap exponent \(2/5-\epsilon_0/2\). On its complement the supplied major-centre bound C1 gives \(A_x\ll N^{o(1)}(1+NeN^{-21/100})\le N^{39/100+o(1)}\). Thus the uniform cap exponent is \(2/5-\epsilon_0/2\). Apply the supplied S4 reduction in \(\varepsilon\)-form with
\[
 \varepsilon=1/8000<5/238,\qquad 4\varepsilon/5=\epsilon_0,\qquad
 5/2+\varepsilon=20001/8000 .
\]
\(\square\)

[PROVED] For \(8\mid t\), either pole control of D0.4a violates (5). Indeed at \(x=k\) its state mass in the cap is at least \(b_t\), where \(b_t=\sqrt N\) or \(b_t=1+3c\sqrt N/(t+3)\), \(0<c<1\). For any positive lift and the corresponding fine-cell masses,
\[
 \sum_F(a_F^*)^4\ge\frac{b_t^4}{(\#F)^3}\gg_c \frac{N^{4/5}}{(t+3)^4},\qquad \#F\asymp N^{2/5}.
\]
Moreover \(D_k(e)=e\), since \(H(v)\ge1\) for nonzero \(v\in\mathfrak o^3\) and \(v=k\) attains the minimum. The major-centre input of the S4 reduction bounds the state count there by \(N^{o(1)}(1+NeD_k(e))=N^{1/5+o(1)}\), whereas \(b_t\ge N^{1/2-o(1)}\). \(\square\)

[OPEN] With the same \(P_t,M_t,A_x,m,\mathcal R_t\),
\[
 \sup_{x\in\mathcal R_t}\left(P_t(x)-\frac{2M_t A_x-M_t^2}{m}\right)\le N^{67/150+o(1)} .
\]
