[PROVED] Suppose \(\varnothing\ne I\subset(0,1)\) and, for each fixed \(c\in I\),
\[
 C_j(2^{-cj})\le2^{jf(c)+o_c(j)},\qquad 0\le f(c)\le1 .
\]
For \(d>0,\ n\ge1,\ L\ge0\), (1) of 04 gives, for each \(0\le j\le n\) of parity \(n\),
\[
 \log_2(1+C_n(d2^{-L}))
 \le n-j+jf(c)+2(cj-L)_++o_c(j)+O_d(1).                       \tag{1}
\]
Indeed the cover at depth \(j\) costs \(O_d(2^{2(cj-L)_+})\) after clipping the radii to two. Absorb \(j=0\) at constant cost. Choose \(j\) nearest to \(un\) among admissible depths (distance at most two). All linear terms change by \(O(1)\). For any remainder \(e_c(j)=o_c(j)\), \(\max_{0\le j\le n}|e_c(j)|=o_c(n)\) follows from the bound \(\max(C_{\eta,c},\eta n)\) for every \(\eta>0\). Consequently the minimum of the right sides in (1) is at most \(nH_c(L/n)+o_c(n)+O_d(1)\), uniformly in \(L\), where
\[
 H_c(a)=\min_{0\le u\le1}\{1-u+uf(c)+2(cu-a)_+\}.
\]

[PROVED] With \(f=f(c)\) inside the following formula,
\[
 \ell_c=\begin{cases}
 f,&f\ge c,\\
 \min\{c/(1+c-f),(f+2c)/3\},& f<c,
 \end{cases}
 \qquad
 \sup_{a>0}\min\{a,\inf_{c\in I}H_c(a)\}=\inf_{c\in I}\ell_c=:\Lambda .   \tag{2}
\]
Indeed on \(cu\le a\) the slope in \(u\) is \(f-1\le0\). On \(cu\ge a\) it is \(f-1+2c\). Hence
\[
 H_c(a)=\min\{1-(1-f)\min(1,a/c),\ f+2(c-a)_+\}.
\]
It is continuous nonincreasing, positive at zero, equal to \(f\) for \(a\ge c\). The function \(H_c(a)-a\) is strictly decreasing. For \(f\ge c\) its zero is \(f\). For \(f<c\) both lines on \([0,c]\) are above the diagonal at zero and below at \(c\). The first crossing is the smaller of their two roots in (2). For \(0<a<\Lambda\), \(H_c(a)\ge H_c(\ell_c)=\ell_c\ge\Lambda\) for all \(c\). For \(a>\Lambda\), choose \(c_i\) with \(\ell_{c_i}\to\Lambda,\ \ell_{c_i}<a\). Then \(H_{c_i}(a)\le\ell_{c_i}\). At \(a=\Lambda>0\) the minimum equals \(\Lambda\). If \(\Lambda=0\) the second bound and nonnegativity suffice.

[PROVED] In the coordinatewise streaming model of \(\mathrm{rate52}\), write \(K_0\) for its coordinate alphabet size, \(L=\log_2(1/\varepsilon)\), \(\delta<1/2\), \(m\) for the number of coordinates, and \(S\) for the expected snapshot bound. Put
\[
 B=(1-2\delta)m\log_2K_0-2m h_2(\delta)-S.
\]
For \(0<\alpha<1/\Lambda\) (\(1/0=\infty\)), the first round of every \(r\ge2\) satisfies
\[
 \bar T_1\ge\alpha(B-mA_\alpha),\qquad A_\alpha=O_\alpha(1),\qquad L\ge L_0(\alpha),       \tag{3}
\]
with the profile fixed.

Fix the future shares and tape \(Z\), the first cut snapshot \(\sigma\), and a coordinate \(i\). Restart determines its suffix \(U\), and its prefix before the first round is the identity. If the round-one word is \(W\), success implies \(WU\) is within \(\varepsilon\) in projective distance of a grid \(z\)-rotation. Therefore \(W^{-1}\) is within \(\varepsilon\) of \(U R_z(-\theta)\). For unit quaternions,
\[
 |\pi(v)-\pi(v')|\le2\min_{\pm}|v\mp v'|
\]
by adding and subtracting \(v'k\bar v\) after choosing the sign. Thus the inverse sends \(k\) into the chordal cap about \(UkU^{-1}\) of radius \(2\varepsilon\). Inversion preserves minimum cost by \(T^{-1}=TS^{-1}\) and involutivity of inversion. For each fixed context the cumulative number \(\mathcal N_n\) of successful projective words of cost \(\le n\) satisfies
\[
 \mathcal N_n\le 4(C_n(2\varepsilon)+C_{n-1}(2\varepsilon)),\qquad C_{-1}=0 .
\]
This uses the even stabilizer on each parity ball in 04. It counts the support of \(W\), including every possible successful aggregate.

Put \(\lambda=1/\alpha,\ n_*=\lceil\lambda^{-1}\log_2K_0\rceil\). Since \(K_0\le Q\) and \(\varepsilon<\sin(\pi/(2Q))\le\pi/(2Q)\), \(\log_2K_0\le L+O(1)\). Choose one \(c\in I\) and one \(\alpha_1>\alpha\) with \(\ell_c<1/\alpha_1<\lambda\). For large \(L\), \(n_*\le\alpha_1 L\). For \(1\le j\le n_*\), \(H_c(L/j)\le\ell_c\). By (1), including \(j=n-1\) separately, \(\mathcal N_n\le 2^{n\ell_c+o_c(n)+O(1)}\) throughout the cutoff. With \(b_n=\max(1,\mathcal N_n)\),
\[
 Z_\lambda=\sum_{0\le n\le n_*} b_n2^{-\lambda n}
 \ll 1+\sum_{n\ge1}2^{-(\lambda-\ell_c)n+o_c(n)}=O_\alpha(1).  \tag{4}
\]
The constants are uniform in the context, \(K_0\) and \(L\).

For a successful conditional law write \(A_i\) for the coordinate share and \(k(W)\) for minimum cost. Split on \(E=\mathbf1_{\{k(W)>n_*\}}\). Its entropy is at most one. On \(E=1\) the information is at most \(\log_2K_0\le\lambda n_*\). On \(E=0\), normalize \(2^{-\lambda k(w)}\) over its finite support. Its normalizer is at most \(Z_\lambda\) because shell counts are bounded by cumulative counts. For the conditional law \(p_w\), nonnegativity of \(\sum p_w\log_2(p_w/q_w)\) follows from \(\log x\le x-1\). Thus
\[
 H(W\mid E=0)\le\lambda\mathbb E[k(W)\mid E=0]+\log_2Z_\lambda.
\]
Combining the probabilities gives \(I(A_i;W\mid\mathrm{success}_i,\sigma,Z)
\le\lambda\mathbb E[k(W)\mid\mathrm{success}_i,\sigma,Z]+A_\alpha\) in each success context with \(A_\alpha=1+\sup\log_2 Z_\lambda\). The calculation holds for every \(\lambda>0\), including \(\alpha<1\).

Given \(Z\), the first shares are uniform on a product translate of \([K_0]^m\) since the other shares fix \(c_0\), and \(A+c_0\) has the uniform aggregate law by canonical sharing. The decoder given \((W_i,\sigma,Z)\) rounds the resulting coordinate to the nearest grid rotation, obtaining \(A_i\) on success by separation \(>2\varepsilon\). With error probability \(\le\delta\), splitting its conditional entropy by the error indicator gives
\(I(A_i;W_i,\sigma\mid Z)\ge(1-\delta)\log_2K_0-h_2(\delta)\).
Conditional independence and prefix-free serialization give
\[
 \sum_i I(A_i;\sigma\mid Z)\le I(A;\sigma\mid Z)\le H(\sigma)\le S .
\]
For \(d_i=\Pr(\mathrm{failure}_i\mid\sigma,Z)\), splitting conditional information by success costs \(h_2(d_i)+d_i\log_2K_0\) in addition to the success contribution weighted by \(1-d_i\). The weighted successful expected cost is at most the total conditional expected cost. Average, use concavity of \(h_2\), \(\mathbb E d_i\le\delta<1/2\), and \(\sum_i\mathbb E k(W_i)\le\bar T_1\). The chain rule gives
\[
 m[(1-\delta)\log_2K_0-h_2(\delta)]\le
 S+\lambda\bar T_1+mA_\alpha+m h_2(\delta)+m\delta\log_2K_0 .
\]
This proves (3). With \(a_0=8/5+\mu,\ \lambda_{52}=a_0/4,\ v_{52}=2/5-\mu/11\), the substitutions in the Gibbs lemma and the proof of \(\mathrm{rate52}\) are
\[
\begin{array}{c|c|c}
 &\mathrm{rate52}\ (0<\mu\le1/10)&(3)\\ \hline
 \text{success}& W\in T_\varepsilon(G_1R_zG_2)&\pi(W^{-1})\in B(\pi(U),2\varepsilon)\\
 \text{cutoff}&\lceil\lambda_{52}^{-1}\log_2K_0\rceil\le4(L+2)/a_0&
                 \lceil\lambda^{-1}\log_2K_0\rceil\le\alpha_1 L\\
 \log_2 b_n &\le n v_{52}+o(n)+O(1)&\le n\ell_c+o_c(n)+O(1)\\
 \text{series gap}&\lambda_{52}-v_{52}=15\mu/44&\lambda-\ell_c>0\\
 \text{tail}&\log_2 K_0\le\lambda_{52}n_*&\log_2 K_0\le\lambda n_*\\
 \text{success information}&\le\lambda_{52}\mathbb E[k\mid\mathrm{success},\sigma,Z]+1+\log_2 Z_{\lambda_{52}}
 &\le\lambda\mathbb E[k\mid\mathrm{success},\sigma,Z]+1+\log_2 Z_\lambda\\
 \text{round}&\bar T_i\ge\lambda_{52}^{-1}(B-mA_{1/\lambda_{52}})
 &\bar T_1\ge\lambda^{-1}(B-mA_{1/\lambda})
\end{array}
\]

[PROVED] For \(r=2,\ \bar T_{\rm pre}=\bar T_1\). For \(r\ge2,\ 0<\gamma<5/2\),
\[
 \bar T_{\rm pre}\ge\alpha(B-mA_\alpha)+(r-2)\gamma(B-mA_\gamma),
 \qquad A_\gamma=O_\gamma(1).
\]
For \(2\le i<r\), conditioning on the preceding and following shares, tape and snapshot fixes both exterior words. The supplied two-frame \(\mathrm{rate52}\) inequality gives \(\bar T_i\ge\gamma(B-mA_\gamma)\) at sufficiently large \(L\). Add to (3).
