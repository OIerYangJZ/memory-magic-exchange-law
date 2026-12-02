[PROVED] Let \(N=2^t,\ e=N^{-2/5},\ m=\lceil N^{1/3}\rceil\). For the signed single-norm lifts and the far-conjugate ordered pairs of D0.3–D0.4 put
\[
 A_x=|\mathscr S_x|,\qquad M_t=2(12N-6)e^2,\qquad
 \mathcal R_t=\{x:D_x(e)>N^{-21/100}\},\qquad \eta=1/40000 .
\]
Then
\[
 \begin{aligned}
 \sup_{x\in S^2} A_x&\le N^{2/5-\eta+o(1)},\\
 \sup_{x\in\mathcal R_t}\sum_F a_F^4&\le N^{2/5-\eta/31+o(1)},\\
 \sup_{x\in\mathcal R_t}
 \left(P_t(x)-\frac{2M_t A_x-M_t^2}{m}\right)
 &\le N^{7/15-21\eta/31+o(1)}
 \le N^{7/15-1/60000+o(1)}.
 \end{aligned} \tag{1}
\]
In particular every \(0<\alpha<5/2+1/48000\) is a two-round exchange rate by the S4 reduction. The uniform cap bound in (1) also gives every \(0<\alpha<120000/47999\).

*Proof.* Write \(R=\sqrt{\sigma_1(n_t)}\asymp N^{1/4}\), \(a=8/5,\ \xi=1/100,\ \delta=\xi/100\). Partition the phase circle into \(\asymp R^{a-\xi}\) equal intervals of length \(\asymp R^{-a+\xi}\). Apply the last statement of \(\texttt{coarse.md}\) to all signed numerators in each interval. Those intervals with at most \(R^{19\xi/20+o(1)}\) numerators contribute
\[
 R^{a-\xi+19\xi/20+o(1)}=R^{a-\xi/20+o(1)}.
\]
In every other interval the numerators lie in at most two affine hyperplanes. Equation (1) of \(\texttt{sections.md}\) with \(C=2\) gives total mass \(R^{a-\delta+o(1)}\) there. Since \(\delta/4=\eta\), their sum gives the first bound.

For \(x\in\mathcal R_t\), write \(p=41/10\). Equation (1) of \(\texttt{moment.md}\) and Hölder's inequality give, for \(1\le j\le p\),
\[
 \sum_F a_F^j\le
 A_x^{(p-j)/(p-1)}
 \left(\sum_F a_F^p\right)^{(j-1)/(p-1)}
 \le N^{2/5-\eta(p-j)/(p-1)+o(1)} .
\]
At \(j=4\) the saving is \(\eta/31\). Each \(I_i\) of D0.3 contains \(\ell=\lceil 2\pi/(me)\rceil\asymp N^{1/15}\) critical intervals \(F\). With \(n_i=\sum_{F\subset I_i}a_F\),
\[
 P_t(x)-\frac{2M_tA_x-M_t^2}{m}
 \le \sum_i n_i^2+\frac{M_t^2}{m}
 \le \ell\sum_F a_F^2+O(N^{1/15}).
\]
At \(j=2\) the saving is \(21\eta/31>1/60000\). The checked S4 implication of 26Y, with \(4\varepsilon/5=1/60000\), gives the first rate interval. Independently, the checked fourth moment of 26Y on all \(S^2\) gives \(\sum_F a_F^2\le A_x^{2/3}(\sum_F a_F^4)^{1/3}\le N^{2/5-1/60000+o(1)}\) there.

For the second rate interval put \(s=2/5-\eta/3=47999/120000\). A cap of radius \(N^{-s}\) is covered by \(O(N^{2(2/5-s)})\) caps of radius \(e\), by packing disjoint caps of radius \(e/2\). As \(8\#(D_t\cap B(x,e))=A_x\), the uniform cap exponent at radius \(N^{-s}\) is at most
\[
 2/5-\eta+2(2/5-s)=s .
\]
The single-scale Gibbs reduction of D0.4 applies since \(\sum_{t\ge1}2^{-(1/\alpha-s)t+o(t)}<\infty\) for \(0<\alpha<1/s\). \(\square\)

[PROVED] For the positive fixed-source controls \(\widetilde A=2I\) and \(\rho_t\) of D0.4a and \(8\mid t\), the uniform cap bound in (1) and the all-centre fourth moment used in \(\texttt{sections.md}\) fail at the pole \(k\).

*Proof.* Their pole atoms have masses \(b_t=\sqrt N\) and \(b_t=1+3c\sqrt N/(t+3)\), \(0<c<1\), respectively. Thus their cap masses there are \(\ge b_t\). For any positive lift, write \(a_F^*\) for its critical phase-cell masses over the cap. Then
\[
 \sum_F(a_F^*)^4\ge\frac{b_t^4}{(\#F)^3}
 \gg_c \frac{N^{4/5}}{(t+3)^4},\qquad
 b_t\gg_c\frac{\sqrt N}{t+3}.
\]
These exponents exceed \(2/5\). \(\square\)
