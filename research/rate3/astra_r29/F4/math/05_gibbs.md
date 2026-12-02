[PROVED] Let \(N_n=2^n\), \(C_n(r)=\sup_x\#(D_n\cap B(x,r))\),
\(L=\log_2(1/\varepsilon)\). Suppose that \(\varnothing\ne I\subset(0,1)\) and for each fixed \(c\in I\),
\[
 C_j(2^{-cj})\le 2^{jf(c)+o_c(j)},\qquad 0\le f(c)\le1 .
\]
For \(a>0\) put
\[
 H_c(a)=\min_{0\le u\le1}\{1-u+uf(c)+2(cu-a)_+\},\qquad
 \ell_c=\begin{cases}
 f(c),& f(c)\ge c,\\
 \displaystyle\min\!\left(\frac{c}{1+c-f(c)},\frac{f(c)+2c}{3}\right),&f(c)<c.
 \end{cases}
\]
Then
\[
 \sup_{a>0}\min\{a,\inf_{c\in I}H_c(a)\}
 =\inf_{c\in I}\ell_c=:\Lambda .
 \tag{1}
\]
Every \(0<\alpha<1/\Lambda\) (with \(1/0=+\infty\)) gives, for two rounds and \(L\) sufficiently large,
\[
 \bar T_{\rm pre}=\bar T_1\ge
 \alpha\big[(1-2\delta)m\log_2K-2m h_2(\delta)-S-m A_\alpha\big],
 \qquad A_\alpha=O_\alpha(1).
 \tag{2}
\]

*Proof.* For \(0\le j\le n\), \(j\equiv n\pmod2\), extend shorter parity words by backtracks and split off their outer \(n-j\) steps. There are \(O(2^{n-j})\) possible outer rotations, each sending a cap to a cap of the same radius. Hence \(C_n(r)\ll2^{n-j}C_j(r)\). A radius-\(r\) cap is covered by \(O(\max(1,(r/s)^2))\) radius-\(s\) caps, by packing disjoint radius-\(s/2\) caps. For any fixed \(d>0\) this gives
\[
 \log_2(1+C_n(d2^{-L}))\le n-j+jf(c)+2(cj-L)_++o_c(j)+O_d(1).
 \tag{3}
\]
Rounding \(j=un+O(1)\) to the parity of \(n\) costs \(O(1)\).
For fixed \(c\), \(\sup_{j\le n}|o_c(j)|=o_c(n)\). Thus (3) is at most
\(nH_c(L/n)+o_c(n)+O_d(1)\), uniformly in \(L\) and \(n\ge1\).
The slope in \(u\) changes only at \(a/c\), and the minimum gives
\[
 H_c(a)=\min\{1-(1-f(c))\min(1,a/c),\ f(c)+2(c-a)_+\}.
\]
This continuous nonincreasing function crosses \(a\mapsto a\) exactly at \(\ell_c\).
For \(a<\inf_c\ell_c\), \(H_c(a)\ge\ell_c>a\) for every \(c\).
For \(a>\inf_c\ell_c\), take \(c\)'s with \(\ell_c\downarrow\inf_c\ell_c\) and \(\ell_c<a\). Then \(H_c(a)\le\ell_c\). This proves (1).

Condition on the round-one snapshot, the side information and correctness on coordinate \(i\), as in the proof of \(\mathrm{thm{:}rate52}\). The preceding word is the identity. The conditional word or its inverse therefore lies within \(\varepsilon\) of \(G R_z\), for fixed \(G\) in this conditioning. Inversion preserves minimum cost. For \(q\) a signed lift, \(qk\bar q\) lies in a cap of radius \(d\varepsilon\) about \(GkG^{-1}\), with absolute \(d\), by the Lipschitz bound for quaternion multiplication on the unit sphere. The stabilizer gives at most eight signed lifts per parity-ball state. Summing the two parities bounds the cumulative conditional word count \(B_n\) by
\[
 B_n\ll 1+C_n(d2^{-L})+C_{n-1}(d2^{-L})\qquad(n\ge1).
\]
Choose \(c\) with \(\ell_c<1/\alpha\) and \(\ell_c<\alpha_1^{-1}<1/\alpha\). The grid size satisfies \(\log_2K\le L+O(1)\). For \(1\le n\le n_*:=\lceil\alpha\log_2K\rceil\), one has \(n\le\alpha_1 L\) for large \(L\), hence \(L/n\ge1/\alpha_1>\ell_c\). By monotonicity, \(H_c(L/n)\le\ell_c\). The cost-weighted sum is at most
\[
 \sum_{n=0}^{n_*} B_n2^{-n/\alpha}
 \ll 1+\sum_{n\ge1}2^{-(1/\alpha-\ell_c)n+o_c(n)}=O_\alpha(1).
\]
On \(n>n_*\) the coordinate information is at most \(\log_2K\le n_*/\alpha\). For every \(\lambda=1/\alpha>0\), the Gibbs proof on the complementary event uses the probability weights proportional to \(2^{-\lambda n(W)}\). The entropy of the event indicator is at most one. Thus on every positive-probability success context,
\(I(A_i;W_i\mid\mathrm{correct},s,z)\le\alpha^{-1}\mathbf E[n(W_i)\mid\mathrm{correct},s,z]+A_\alpha\).
Writing \(d_i=\Pr[\mathrm{incorrect}\mid s,z]\), splitting on correctness costs
\(h_2(d_i)+d_i\log_2K\). Averaging and summing in the round inequality yields
\[
 m[(1-\delta)\log_2 K-h_2(\delta)]
 \le S+\bar T_1/\alpha+m A_\alpha+m h_2(\delta)+\delta m\log_2 K .
\]
Rearrangement gives (2). \(\square\)

[PROVED] Under the cap hypotheses of (1), for \(r\ge2,\ 0<\alpha<1/\Lambda,\ 0<\gamma<5/2\), and \(L\) sufficiently large, put \(B=(1-2\delta)m\log_2K-2m h_2(\delta)-S\). Then
\[
 \bar T_{\rm pre}\ge\alpha(B-mA_\alpha)+(r-2)\gamma(B-mA_\gamma),
 \qquad A_\alpha=O_\alpha(1),\quad A_\gamma=O_\gamma(1).
\]
*Proof.* In round one the preceding word is the identity for every \(r\). Conditioning on the snapshot, future shares and random tape fixes the suffix, so the proof of (2) applies to \(\bar T_1\). For \(2\le i<r\) the preceding word supplies the second frame of \(G_1R_zG_2\); Theorem \(\mathrm{rate52}\) gives \(\bar T_i\ge\gamma(B-mA_\gamma)\) for these rounds. Sum over \(1\le i<r\). \(\square\)

[PROVED] Put
\[
 b\in\{65/226,1/4\},\quad P=(3-b)/4,\quad Q=1-b,\quad
 g_b(a)=P-Qa,\quad s_b=\frac{P}{1+Q}.
\]
Suppose the supplied cap-exponent profile \(f\) on \(1/3<a<1/2\) satisfies
\(f(s_b)=g_b(s_b)\), \(f(a)\ge g_b(a)\) throughout this interval.
Then the optimal two-round rate supremum from these scalar inequalities, cap nesting, spherical cap covers, parity depth splitting and the Gibbs bound is \(1/s_b\). In particular,
\[
 \begin{array}{c|c|c|c|c}
 b&s_b&1/s_b&\tfrac52+\tfrac52(\tfrac25-g_b(\tfrac25))&
 1/s_b-\big[\tfrac52+\tfrac52(\tfrac25-g_b(\tfrac25))\big]\\ \hline
 65/226&613/1548&1548/613&4551/1808&9021/1108304\\
 1/4&11/28&28/11&81/32&5/352
 \end{array}
 \tag{4}
\]

*Proof.* Both \(s_b\) lie strictly between \(3/8\) and \(2/5\). With \(c=s_b\), \(f(c)=g_b(c)=c\), so (1) and (2) give every \(\alpha<1/s_b\). For the converse in the scalar inequalities put, for all \(n\ge0,L\ge0\),
\[
 M(n,L)=\max\{1,2^{n-2L},2^{Pn-QL}\}.
\]
Then \(M(n,0)=2^n\), \(1\le M(n,L)\le2^n\). Each term is nondecreasing in depth and nonincreasing in \(L\). Its depth exponent is at most one and its aperture exponent is at most two, so
\[
 M(n,L)\le2^{n-j}M(j,L),\qquad
 M(n,L)\le2^{2(L'-L)_+}M(n,L')\qquad(0\le j\le n).
\]
For \(1/3<c<1/2\), \(g_b(c)>0\) and
\(g_b(c)-(1-2c)=(1+b)(c-1/4)>0\). Therefore \(M(n,cn)=2^{ng_b(c)}\le2^{nf(c)}\). The same array satisfies all iterated consequences of these scalar inequalities, including those at radii outside the supplied interval. At \(L=\lfloor ns_b\rfloor\),
\(M(n,L)\ge 2^L\). In the scalar Gibbs relaxation take one zero-cost symbol and \(2^L-1\) symbols of cost \(n\). The cumulative counts at this \(L\) are at most \(M(j,L)\) at every depth \(j\). Take \(A=W\) uniform on all \(K=2^L\) symbols. Then
\[
 I(A;W)=L=n s_b+O(1),\qquad \mathbf E[n(W)]=(1-2^{-L})n .
\]
Consequently an inequality \(I(A;W)\le \alpha^{-1}\mathbf E[n(W)]+O_\alpha(1)\) deduced solely from these scalar constraints requires \(1/\alpha\ge s_b\). Direct substitution gives (4). \(\square\)
