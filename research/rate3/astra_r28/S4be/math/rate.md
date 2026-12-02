[PROVED] Let \(n_t,\mathcal O,R\) be as in \(\texttt{moment.md}\). For \(\mathcal C=\Pi\cap S^3\), \(\dim_{\mathbb R}\Pi=2\), put
\[
 X_t(\mathcal C,e)=\{w\in\mathcal O:w\cdot w=n_t,\ 
           \operatorname{dist}(\sigma_1w/R,\mathcal C)\le e\}.
\]
For \(a=8/5,\ d=1/500\) and each fixed \(C>0\),
\[
 \sup_{\mathcal C}\#X_t(\mathcal C,CR^{-a})
 \le R^{a-d+o(1)},\qquad
 \sup_{\mathcal C}\#X_t(\mathcal C,CR^{-a})
 \le R^{8/5-1/1000}\quad(t\ge t_0(C)).
 \tag{1}
\]
In the setting of Theorem \(\mathrm{rate52}\), for \(r\ge2\), \(1\le i<r\), and \(0<\alpha<6000/2399\), there is \(A_\alpha=O_\alpha(1)\) such that
\[
 \bar T_i\ \ge\ \alpha\big[(1-2\delta)m\log_2 K_0-2m h_2(\delta)-S-m A_\alpha\big]
 \qquad (L\ge L_0(\alpha)).
 \tag{2}
\]
Here \(K_0=Q-1\) is the alphabet size, \(m\) the number of coordinates, \(S\) the snapshot budget, \(\delta<1/2\) the error probability, and \(L=\log_2(1/\varepsilon)\). In particular \(\alpha=2501/1000>5/2\) satisfies (2) in every round \(i<r\).

*Proof.* Partition the phase circle into \(\asymp R^{a-\xi}\) equal intervals of length \(\asymp R^{-a+\xi}\), with \(\xi=1/25\). Apply \(\texttt{coarse.md}\) on each interval. The intervals satisfying the cardinality bound contribute in total at most
\[
 R^{a-\xi+19\xi/20+o(1)}=R^{a-d+o(1)}.
\]
Assign the at most two hyperplanes of the other alternative to each remaining interval. Since \(|P_{\Pi^\perp}\sigma_1w|\le CR^{1-a}\) throughout the tube, \(\texttt{sections.md}\) with \(\xi/20=d\) gives the same total bound there. This proves (1).

For the width enlargement put \(s=a-d/3=2399/1500\). Choose orthonormal complex coordinates \((z_1,z_2)\in\mathbb C^2\) with \(\Pi=\{z_2=0\}\). In the tube of width \(CR^{-s}\), \(|z_2|\le CR^{-s}\), \(|z_1|\ge1/2\) for large \(R\). With \(\beta=z_2/z_1\) each such point belongs to the great circle
\[
 \mathcal C_\beta=\Big\{e^{i\theta}\frac{(1,\beta)}{\sqrt{1+|\beta|^2}}:\theta\in\mathbb R\Big\},\qquad |\beta|\le 2CR^{-s}.
\]
Normalization of \((1,\beta)\) is \(2\)-Lipschitz. A square mesh of spacing \(R^{-a}\) in this disk (including a mesh-width neighborhood of its boundary) therefore covers the tube by \(O_C(R^{2(a-s)})\) tubes of width \(3R^{-a}\) about great circles. By (1),
\[
 \sup_{\mathcal C}\# X_t(\mathcal C,CR^{-s})
 \le R^{a-d+2(a-s)+o(1)}=R^{s+o(1)} .
 \tag{3}
\]

Write \(k(W)=t_{\min}(W)\). By the Appendix E numerator representation, at \(k(W)=k\) the radius \(R_k\) is \(\asymp 2^{k/4}\), and the projective tube of radius \(\varepsilon\) lifts to the Euclidean tube of that radius about \(\mathcal C=G_1\{R_z\}G_2=-\mathcal C\). Hence (3) implies, for some \(\eta(k)=o(k)\) and for every such coset,
\[
 k\le 4(L+2)/s\quad\Longrightarrow\quad
 \#\{W:k(W)=k,\ W\in T_\varepsilon(\mathcal C)\}\le 2^{sk/4+\eta(k)} .
 \tag{4}
\]
Indeed \(2^{-L}\le4\,2^{-sk/4}\ll R_k^{-s}\). With \(\lambda=1/\alpha>s/4\), put
\[
 B_\alpha=1+\sum_{k\ge0}2^{(s/4-\lambda)k+\eta(k)}<\infty,\qquad
 k_*=\lceil\alpha\log_2 K_0\rceil\le4(L+2)/s .
\]
The last inequality holds for large \(L\) since \(\log_2K_0\le L+\log_2(\pi/2)\).
If \(W\) is supported in one tube and \(|\operatorname{supp} A|\le K_0\), then
\[
 I(A;W)\le \lambda\,\mathbb E k(W)+1+\log_2 B_\alpha .
 \tag{5}
\]
Indeed split at \(k(W)>k_*\), spending at most one bit. Conditional on \(k(W)\le k_*\), entropy is bounded by \(\lambda\,\mathbb E[k(W)\mid k(W)\le k_*]+\log_2 B_\alpha\), by comparison with the normalized weights \(2^{-\lambda k(W)}\) and (4). On the complementary event the conditional mutual information is at most \(\log_2K_0\le\lambda k_*\).

Fix round \(i<r\). Let \(Z\) denote the other shares and the random tape, \(M\) the restart snapshot, \(A_j\) the current share on coordinate \(j\), \(W_j\) its committed word. Under canonical sharing, the other \(r-1\) shares are jointly uniform given any aggregate, since fixing them determines the missing share. Thus, given \(Z\), \((A_j)_j\) is uniform on the product alphabet translated by minus the sum of the other shares. On coordinate success, \(A_j\) is recovered from \((M,Z,W_j)\) by nearest-grid decoding. Conditioning on the error indicator therefore gives
\[
 I(A_j;M,W_j\mid Z)\ge (1-\delta)\log_2K_0-h_2(\delta),\qquad
 \sum_j I(A_j;M\mid Z)\le I((A_j)_j;M\mid Z)\le H(M)\le S .
\]
For fixed \((M,Z)\), the words emitted before and after round \(i\) are fixed on each coordinate by the restart property. On success \(W_j\) is in the tube obtained by taking their inverses as the two frames. Apply (5) conditionally there. On failure, mutual information is at most \(\log_2 K_0\). Splitting on success at each \((M,Z)\) and averaging bounds the cost of the indicator by \(h_2(\delta)\), by concavity. Thus for \(A_\alpha=1+\log_2 B_\alpha\),
\[
 I(A_j;W_j\mid M,Z)
 \le\lambda\,\mathbb E k(W_j)+A_\alpha+h_2(\delta)+\delta\log_2K_0 .
\]
The chain rule, summation over \(j\), and \(\sum_j\mathbb E k(W_j)\le\bar T_i\) give (2). Finally \(2501\cdot2399=5999899<6000000\). \(\square\)

[PROVED] For \(8\mid t,\ N=2^t=R^4\), let \(\mu\) be any positive lift to \(S^3\) of the fixed-source state measure of \(\widetilde A=2I\) or \(\rho_t\) of D0.4a, under \(q\mapsto qk\bar q\). For \(\mathcal C=\{q:qk\bar q=k\}\), \(e=R^{-8/5}\), and a partition \(F\) as in \(\texttt{moment.md}\), write \(b_F=\mu\{q:\operatorname{dist}(q,\mathcal C)\le e,\ s(q)\in F\}\). Then
\[
 \mu(\mathcal C)\gg_c R^2/(t+3),\qquad
 \sum_F b_F^4\gg_c R^{16/5}/(t+3)^4.
\]

*Proof.* The respective masses at \(k\) are \(b_t=\sqrt N\) and \(b_t=1+3c\sqrt N/(t+3)\), \(0<c<1\), by D0.4a. The inverse image of \(k\) is precisely the great circle \(\operatorname{span}_{\mathbb R}(1,k)\cap S^3\). Hence \(\mu(\mathcal C)=b_t\), whereas E5 bounds the genuine shell mass on that circle by \(R^{o(1)}\). Since \(\#F\asymp R^{8/5}\),
\[
 \sum_F b_F^4\ge (\#F)^{-3}\Big(\sum_F b_F\Big)^4
 \ge (\#F)^{-3}b_t^4 \gg_c R^{8-24/5}/(t+3)^4 .\qquad\square
\]
