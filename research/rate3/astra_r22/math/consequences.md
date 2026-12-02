[PROVED] **D3.1a.** For \(J\ge4\) there exist absolute constants \(C_0,C_1,C_2>0\) such that
\[
 \frac{C_0}{J(1+t)^{C_1}}\le U_t(J)\le C_2(1+t)^2J .
\]
The evaluation-vector Ramanujan bound gives the upper estimate. In degree four \(A_4=1/2\) on the one-dimensional invariant space and \(\Pi_4^C(\hat z,\hat z)/9=(1+2P_4(0))/3=7/12\). Thus
\[
 JU_t(J)\ge \frac{49}{16}\frac{\sin^2((t+1)\theta)}{\sin^2\theta},
 \qquad \cos\theta=1/(4\sqrt2).
\]
For \(\beta=e^{2i\theta}\), \(\beta+\beta^{-1}=-15/8\) is not an algebraic integer. Hence \(\beta\) is algebraic and not a root of unity. The Baker–Wüstholz lower bound for nonzero linear forms in logarithms of fixed algebraic numbers applied to \((t+1)\log\beta-2k\log(-1)\), with the nearest \(2\pi k\), gives \(|\beta^{t+1}-1|\gg(1+t)^{-C}\). On each curve \(\limsup_{t\to\infty}J U_t(J)\ge49/(16\sin^2\theta)\) by irrational rotation. On the two curves D1.3 gives
\[
 \lim_{t\to\infty}\frac{\log(E^{\rm diag}/(NJ))}{\log t}=2,\qquad
 E^{\rm off}/(NJ)\ge-C(1+t)^2.
\]

[PROVED] **D3.1b.** For \(J=2^{\kappa t}\), fixed \(\kappa>0\),
\[
 U_t(J)\ll_\kappa J.
\]
For even \(j\ge2\), let \(d\nu_j=(2j+1)^{-1}\sum_b |F_{j,b}(\hat z)|^2\delta_{\theta_{j,b}}\), \(\lambda_{j,b}=\sqrt8\cos\theta_{j,b}\), and \(m_s(j)=\int U^{(2)}_s(\cos\theta)\,d\nu_j(\theta)\), with \(U^{(2)}_s(\cos\theta)=\sin((s+1)\theta)/\sin\theta\). The mass of \(\nu_j\) is at most one. By D1.1a,
\[
 m_s(j)=\frac{1}{6\sqrt{2^s}}\sum_{p\in D_s}P_j(p_3)
       =\frac{1}{3\sqrt{2^s}}+O(2^{3s/4}j^{-1/2}).
\]
Indeed the two poles contribute exactly the first term. For \(|p_3|<1\), integrality of the norm of \((\sqrt2)^s(1-|p_3|)\) and the conjugate bound give \(1-|p_3|\ge2^{-s-1}\). The Bernstein inequality for Legendre polynomials gives \(|P_j(p_3)|\ll j^{-1/2}(1-p_3^2)^{-1/4}\). Sum over \(6q_s\) states.

For \(0\le r\le L_j=\lfloor(\log_2 j)/6\rfloor\), Chebyshev fusion gives
\[
 \int (U^{(2)}_r)^2\,d\nu_j=\sum_{k=0}^r m_{2k}(j)\ll 1+j^{-1/2}2^{3r/2}\ll1.
\]
Write \(t+1=a(L_j+1)+b\), \(0\le b\le L_j\). The inequality \(|\sin(v+w)|\le|\sin v|+|\sin w|\) gives \(|U^{(2)}_t|\le a|U^{(2)}_{L_j}|+|U^{(2)}_{b-1}|\) with \(U^{(2)}_{-1}=0\), including endpoints by continuity. Hence \(|m_t(j)|\ll1+t/(1+\log j)\). In
\[
 JU_t(J)=\sum_{j\in I_J}(2j+1)|m_t(j)|^2
\]
split at \(\sqrt J\). The lower degrees give \(O(J(1+t)^2)\), the higher degrees \(O_\kappa(J^2)\), proving the bound.

[PROVED] **D3.1c.** For any \(J(t)\to\infty\),
\[
 \lim_{T\to\infty}\frac1T\sum_{t<T}J(t)U_t(J(t))=+\infty.
\]
At fixed even \(j\), combine the weights at equal angles in \(\nu_j\), writing \(W_\theta=\nu_j(\{\theta\})\). If the mass at \(0,\pi\) is zero, sine orthogonality in Cesàro mean gives
\[
 \lim_{T\to\infty}T^{-1}\sum_{t<T}|m_t(j)|^2
 =\tfrac12\sum_\theta W_\theta^2/\sin^2\theta
 \ge\frac{\|\nu_j\|^2}{2(2j+1)} .
\]
Otherwise the even times contain a term \((t+1)(W_0+W_\pi)\) plus a bounded remainder, so the mean diverges. For even \(j\to\infty\), \(\|\nu_j\|=(1+2P_j(0))/3\to1/3\). Retain all degrees up to an arbitrary fixed \(M\) for sufficiently large \(t\). The lower limit of the displayed mean is \(\gg M\); let \(M\to\infty\).

[NUMERICAL] **D3.1d.** For \(Y=U\), let \(\widehat U_{t\text{-model}},\widehat U_{J\text{-model}}\) denote the two D2.4a predictions at \(T\), with training depths \([t_0,t_1]\). Write \(R_t,R_J\) for their holdout log RMSE on \(t_1<t\le T\).
\[
\begin{array}{c|r|rr|rr|rr|r|rr}
\kappa&T&t_0&t_1& b&c&\widehat U_{t\text{-model}}&\widehat U_{J\text{-model}}&U_T&R_t&R_J\\\hline
1/3&48&12&30&2.26334&0.489592&28.37315&85.32170&27.31429&0.06496&0.68019\\
2/5&40&12&30&2.10859&0.384698&26.76847&48.35286&27.28371&0.02770&0.37185\\
1/3&48&24&47&2.11292&0.262716&27.54761&29.83400&27.31429&0.00851&0.08824\\
2/5&40&24&39&1.94496&0.226017&26.89829&28.18650&27.28371&0.01423&0.03255
\end{array}
\]
\[
\begin{array}{c|r|rr}
\kappa&T&\min_{30\le t\le T}U_t/t^2&\max_{30\le t\le T}U_t/t^2\\\hline
1/3&48&0.01116789&0.01356886\\
2/5&40&0.01638477&0.01722536
\end{array}
\]

[NUMERICAL] **D3.1e.** For \(S_l=\{(t,\kappa):t\in\mathcal T_\kappa,\ 2^l\le J=2^{\kappa t}\le2^{16}\}\) and \(X=U_t(J)/(\log_2 J)^2\),
\[
\begin{array}{c|r|rr}
l&|S_l|&\min_{S_l}X&\max_{S_l}X\\\hline
12&52&0.09660790&0.10772162\\
13&37&0.10051099&0.10772162\\
14&25&0.10436651&0.10772162\\
15&12&0.10551994&0.10772162
\end{array}
\]

[NUMERICAL] **D3.1f.** With the full spectral sum in every row, write \(D_*=D_{\rm latitude}\) for \(t\le40\), \(D_*=\widehat D\) from D2.3c for \(t>40\), and \(O_*=U-D_*\).
\[
\begin{array}{c|r|r|r|r|r|r}
\kappa&t&J& U&D_*&O_*&\mathrm{se}_{\rm sampling}(O_*)\\\hline
1/3&45&32768&24.141174417&142.426477&-118.285303&0.171594\\
1/3&48&65536&27.314292604&159.719019&-132.404727&0.182596\\
2/5&40&65536&27.283708742&114.889334&-87.605626&0
\end{array}
\]
\[
\begin{array}{c|r|r|r|r}
\#\{(t,\kappa)\}&\#\{t\le40\text{ rows}\}&\#\{t>40\text{ rows}\}
 &\max O_*&\min_{t>40}(-O_*)/\widehat{\mathrm{se}}(O_*)\\\hline
206&145&61&-11.318380&530.856777
\end{array}
\]

[OPEN] **D3.1g.** For \(\kappa=1/3,2/5\), determine
\[
 c_\kappa=\limsup_{t\to\infty}\frac{\log U_t(2^{\kappa t})}{\kappa t\log 2},\qquad
 b_\kappa=\limsup_{t\to\infty}\frac{\log U_t(2^{\kappa t})}{\log(2+t)} .
\]
In particular, \(c_\kappa=0\) alone permits \(b_\kappa=+\infty\).

[PROVED] **D3.2a.** For either \(\kappa\in\{1/3,2/5\}\) set \(J=N^\kappa\) and \(0<\delta\le1/2\). The pole test for \(\mathrm{SF}(\delta)\) restricted to this curve is exactly
\[
 U_t(J)\ll (1+t)^B J^{1/2-\delta}\qquad\text{for some }B.
\]
Indeed \(J/N\le1\), \(\log(2+J)\ll1+t\). For fixed finite \(h,K\), C2.2 gives \(\mathrm{SF}_{\rm minor}(h,K/J,\delta)\iff\mathrm{SF}(\delta)\). Consequently:
\[
\begin{array}{c|c|c}
\text{pole law on the curve}&\text{exponents passing this pole test}
 &\text{exponents ruled out globally and at radius }K/J\\ \hline
 U_t\ll(1+t)^{B_0}&(0,1/2]&\varnothing\\
 U_t\asymp J^c,\ 0<c<1/2 &(0,1/2-c]&(1/2-c,1/2]\\
 U_t\asymp J^c,\ c\ge1/2&\varnothing&(0,1/2]
\end{array}
\]
By D3.1a,b the actual pole exponents satisfy \(-1\le c_\kappa\le1\), with \(c_\kappa\) as in D3.1g. For \(U_t=J^{c+o(1)}\) the endpoint \(\delta=1/2-c>0\) requires \(U_t/J^c\ll(1+t)^B\). A lower bound \(U_t\ge J^{c-o(1)}\) along a subsequence suffices for all strict exclusions. Passing the pole test leaves the supremum over pairs and all other cutoffs to be bounded. Under \(0<c<1/2\),
\[
 \{5/2+\delta:\mathrm{SF}(\delta)\}\subset(5/2,3-c].
\]
On the \(2/5\) curve polylogarithmic growth implies \((\mathrm M_0)\), and under \(U_t\asymp J^c\),
\[
 E_t\asymp N^{7/5+(2/5)c},\qquad (\mathrm M_0)\iff c<1/2 .
\]

[PROVED] **D3.2b.** For fixed \(h\), let \(K_J=J\rho(J)\), \(K_J=o(J)\). If \(U_t(J)\ge J^{c-o(1)}\) on one curve and \(\xi=c-(1/2-\delta)>0\), then
\[
 \mathrm{SF}_{\rm minor}(h,\rho,\delta)
 \quad\Longrightarrow\quad
 K_J\ge C^{-1}(\xi-o(1))\log J
\]
along that sequence. Apply C2 at \(K=K_J\) and divide by \(NJ\). In particular, at \(\delta=1/4\), \(c>1/4\) forces the logarithmic lower scale; for \(c\le1/4\) with \(U_t\asymp J^c\), or for a polylogarithmic upper bound, this test imposes no positive power-saving requirement on the exclusion factor. For every one of the three pole outcomes, whether the minor estimate holds for radii in \([\log J/J,J^{-7/8}]\) remains a distinct bound on \(d_h>\rho(J)\). The constant in the logarithmic obstruction is quantitative.

[CONDITIONAL: SF_minor(h,ρ,δ)] **D3.2c.** For fixed \(h\), \(0<\delta\le1/2\), \(\rho(J)\le J^{-(3/4+\delta/2)+o(1)}\), every rate \(\alpha<5/2+\delta\) follows by A2.3, since \(\kappa_{\rm height}=0\), \(\lambda_*=1\), \(b_*=(3/2+\delta)/2\). In particular, throughout the indicated window the hypothesis at \(\delta=1/4\) gives every \(\alpha<11/4\). At \(\delta=1/2\) the endpoint scale of A2.3 is \(J^{-1+o(1)}\). Under global SF the corresponding implication holds by restriction. A restriction of SF to two pole curves supplies only the two bounds in D3.2a.
