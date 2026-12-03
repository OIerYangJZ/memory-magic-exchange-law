[PROVED] Let \(k\ge2\), \(N=2^t\), \(r=N^{-s}\), \(E_k(s)=\max(1,k-2(k-1)s)\). Suppose that at \(s=1/\beta\), \(\beta>1\),
\[
 M_k(s)\le N^{E_k(s)+\Delta_k(s)+o(1)},\qquad
 E_k(1/\beta)+\Delta_k(1/\beta)\le k/\beta .
 \tag{1}
\]
Every \(0<\alpha<\beta\) is a two-round exchange rate. In particular a uniform loss \(N^\delta\), \(\delta\ge0\), in the raw moment criterion gives every rate below
\[
 \min\left(\frac{k}{1+\delta},\frac{3k-2}{k+\delta}\right)
 \tag{2}
\]
when the minimum exceeds one. For \(k\ge2\), loss zero gives \(3-2/k\).

*Proof.* Every cap of radius \(cN^{-1/\beta}\), for fixed \(c>0\), is covered by \(O_c(1)\) net caps at \(N^{-1/\beta}\) by the separated-net area bound. Thus its count is \(O_c(M_k(1/\beta)^{1/k})\le N^{1/\beta+o(1)}\). Put \(L=\log_2(1/\varepsilon)\). At cost \(t\ge1\) the radius in the two-round Gibbs reduction is \(O(2^{-L})\); the exponent it tests is \(s=L/t+O(1/t)\). The truncated Gibbs sum for \(\alpha\) uses all \(t\le\lceil\alpha\log_2 K_{\rm grid}\rceil=\alpha L+O_\alpha(1)\), hence all \(s\ge 1/\alpha-O_\alpha(1/t)\). For \(\alpha<\beta\) these radii are \(O_\alpha(2^{-t/\beta})\). The parity-ball counts for the two parities and the bounded stabilizer control the word counts of this reduction. The Gibbs partition sum is bounded by a constant times
\[
 1+\sum_{t\ge1}2^{-t(1/\alpha-1/\beta)+o(t)}<\infty .
\]
The Gibbs lemma gives the rate. For constant loss the two inequalities in (1) are \(\beta(1+\delta)\le k\) and \(\beta(k+\delta)\le3k-2\). \(\square\)

[PROVED] For \(k\ge4\) and
\[
 s_k=\frac{22k+21}{56k+20},\qquad \beta_k=1/s_k,
\]
the directly counted moments give \(M_k(s_k)\le N^{ks_k+o(1)}\). In particular, the fifth and sixth moment losses give, respectively,
\[
 \alpha<300/131,qquad \alpha<356/153 .
\]
For the whole sequence of lossy moments every \(\alpha<28/11\) is a two-round rate.
\[
 \beta_k>81/32\ \Longleftrightarrow\ k\ge107,\qquad
 \lim_{k\to\infty}\beta_k=28/11.
 \tag{3}
\]

*Proof.* For \(3/8\le s\le9/20\), the limiting parameters of moments (2) are
\[
 P=3/4-s,\quad U=s/4-1/16,\quad C=11/16-3s/4 .
\]
Thus moments (3) has exponent \((22k+21)/32-(6k+5)s/8\). At \(s=s_k\) it equals \(ks_k\); for \(k\ge4\) one has \(11/28<s_k<9/20\). Apply (1). Cross multiplication gives \(10k>1061\) for the strict comparison in (3). Taking fixed \(k\) first and then the supremum gives the limit. Equivalently packets (6) gives the same rate by a cap bound at \(s=11/28\). \(\square\)

[PROVED] A moment bound at one dense scale propagates to larger caps with the same loss relative to the volume term: for \(0\le s_1\le s_2\) and fixed \(k\ge1\),
\[
 M_k(s_1)\ll_k N^{2(k-1)(s_2-s_1)}M_k(s_2).
 \tag{4}
\]
*Proof.* Cover each coarse cap with \(O(N^{2(s_2-s_1)})\) fine net caps intersecting its bounded dilation; each fine cap is chosen by \(O(1)\) coarse caps. Raise the sum to the \(k\)-th power by convexity and sum over coarse caps. \(\square\)

[PROVED] For fixed \(k\ge3\), one all-scale loss in \(M_k(s)\le N^{E_k(s)+\Delta_k(s)+o(1)}\) is
\[
 \Delta_k(s)=
 \begin{cases}
 F_k(3/8)-E_k(3/8),&0\le s<3/8,\\
 F_k(s)-E_k(s),&3/8\le s\le1/2,\\
 G_k(s)-1,&1/2<s<3/4,\\
 0,&s\ge3/4 ,
 \end{cases}
 \tag{5}
\]
with \(F_k,G_k\) from moments (3), (5). The upper exponent holds along arbitrary sequences \(s=s_t\ge0\).

*Proof.* Apply (4) at \(s_2=3/8\) on the first range, and the corresponding tuple bounds on the other ranges. For variable scales in a bounded range, pass to a convergent subsequence \(s_t\to s_*\). A fixed-scale cover at \(s_*\) costs at most \(N^{O_k(|s_t-s_*|)}\) in the raw sum in either direction. Indeed a fine cap meets \(O(1)\) enlarged coarse caps, and a coarse cap meets \(O(N^{2|s_t-s_*|})\) caps on the fine mesh. This also works at the endpoints, with the smaller available upper bound at a shared endpoint. For unbounded \(s_t\ge3/4\), use cap monotonicity of the pointwise estimate in moments (5) and \(\sum_c n_c\ll N\). \(\square\)
