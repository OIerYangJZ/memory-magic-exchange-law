[PROVED] Let \(N=2^t\), \(s_0=3/8\), \(r_s=N^{-s}\), \(D_t\) the Clifford+\(T\) parity-ball states, \(\mathcal C_s=\{B(x,r_s):x\in\mathcal X_s\}\), with \(\mathcal X_s\subset S^2\) maximal \(r_s/2\)-separated in chordal distance. Put
\[
n_c=|D_t\cap c|,\qquad M_k(s)=\sum_{c\in\mathcal C_s}n_c^k,\qquad
E_k(s)=\max\{1,k-2(k-1)s\}.
\]
For \(s\ge0\), \(k\in\mathbb Z_{\ge2}\),
\[
M_k(s)\gg_k N^{E_k(s)},\qquad E_k(s_0)=(k+3)/4 .
\]
*Proof.* Probability area of \(B(x,r)\) is \(r^2/4\) for \(r\le2\). Packing and covering give \(\#\mathcal C_s\asymp r_s^{-2}\), bounded multiplicity, \(\sum_c n_c\asymp |D_t|=12N-6\). Use \(n_c^k\ge n_c\) and \(\sum n_c^k\ge(\sum n_c)^k/(\#\mathcal C_s)^{k-1}\). \(\square\)

[PROVED] Write \(\mathfrak R_2\) for the two-round exchange rates. If \(M_k(s_0)\le N^{E_k(s_0)+\Delta+o(1)}\), let
\[
g=\frac{k+3+4\Delta}{4k},\qquad
\beta(g)=
\begin{cases}
1+(1-g)/s_0,&1/4\le g\le s_0,\\
1/g,&s_0\le g\le1 .
\end{cases}
\]
Then \((0,\beta(g))\subseteq\mathfrak R_2\) for \(1/4\le g\le1\). For \(k\ge7\) the admissible nonnegative losses for \(\beta(g)>8/3\) are exactly
\[
0\le\Delta<\frac{k-6}{8},
\qquad
\beta(g)=3-\frac{2}{k}-\frac{8\Delta}{3k}.
\tag{1}
\]
The uniform-loss criterion at variable scales \(M_k(s)\le N^{E_k(s)+\Delta+o(1)}\) also gives
\[
\left(0,\min\left\{\frac{k}{1+\Delta},\frac{3k-2}{k+\Delta}\right\}\right)\subseteq\mathfrak R_2
\tag{2}
\]
when the minimum exceeds one. Its strict \(8/3\) threshold is the same.

*Proof.* A fixed dilation of any \(r_s\)-cap is covered by \(O(1)\) net caps at scale \(r_s\), by maximality and packing. Thus \(C_t(A2^{-s_0t})\ll_A 2^{gt+o(t)}\) for fixed \(A>0\). For a radius \(2^{-L}\) and \(t>L/s_0\), take \(j\le L/s_0\) maximal of the parity of \(t\). The checked S4al prefix split gives \(C_t(2^{-L})\ll 2^{t-j}C_j(2^{-L})\), of exponent in base two at most \(t-(1-g)L/s_0+o(t)\). For \(t\le L/s_0\) use \(gt+o(t)\). If \(g\le s_0\), \(g\beta(g)\le1\) since \((s_0-g)(1-g)\ge0\). Hence both bounds are at most \(t/\beta(g)+o(t)\) on \(t\le\beta(g)L\). If \(g\ge s_0\), \(t\le L/g\) is in the first range. Fixed radius factors and the two cost parities change the bounds by \(2^{o(t)}O(1)\). For \(\alpha<\beta(g)\) and the grid size \(K_0\) of the Gibbs lemma, \(\lceil\alpha\log_2 K_0\rceil\le\alpha L+O_\alpha(1)\). The truncated cap sum is bounded by \(O(1)+\sum_{t\ge1}2^{-t(1/\alpha-1/\beta(g))+o(t)}\). The two-round cap reduction and the Gibbs lemma give the assertion. Now \(g<s_0\) is precisely \(8\Delta<k-6\). For (2) take the scale \(s=1/\beta\) with \(E_k(1/\beta)+\Delta\le k/\beta\), so \(C_t(2^{-t/\beta})\le2^{t/\beta+o(t)}\). The two required inequalities are \(\beta(1+\Delta)\le k\) and \(\beta(k+\Delta)\le3k-2\). At \(\beta=8/3\) the second is more restrictive for \(k\ge6\). \(\square\)

[PROVED] For every fixed \(\epsilon>0\), \(M_6(s_0)/N^{9/4-\epsilon}\to\infty\). At every \(s\in(0,1)\),
\[
\frac{E_6(s)}6=\max\{1/6,1-5s/3\}\ \ge\
\begin{cases}3/8,&s\le3/8,\\1-5s/3,&s>3/8.\end{cases}
\]
For \(A>0\) fixed,
\[
\sum_{c\in\mathcal C_{s_0}} (n_c-A N^{1/4})_+^6
     \le N^{9/4-\epsilon+o(1)}
\ \Longrightarrow\ 
(0,\beta(\max\{1/4,3/8-\epsilon/6\}))\subseteq\mathfrak R_2 .
\tag{3}
\]
*Proof.* Apply the lower bound above. In (3) each net cap has \(n_c\le A N^{1/4}+N^{3/8-\epsilon/6+o(1)}\). Use the cap implication in the proof of (1). \(\square\)
