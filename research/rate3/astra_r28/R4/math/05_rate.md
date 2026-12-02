[PROVED] For \(n_t=2^{t/2}\) if \(t\) is even and \(n_t=(2+\sqrt2)2^{(t-1)/2}\) otherwise, let \(R=\sqrt{\sigma_1 n_t}\), \(a=8/5\), \(d=1/500\), \(s=a-d/3=2399/1500\). Write \(X_t(\mathcal C,e)\) for the signed \(\mathcal O\)-numerators of norm \(n_t\) at normalized chord distance \(\le e\) from \(\mathcal C\). For each fixed \(C>0\),
\[
 \begin{split}
 \sup_{\mathcal C}|X_t(\mathcal C,CR^{-a})|
 &\le R^{a-d+o(1)}\le R^{8/5-1/1000}\quad(t\ge t_0(C)),\\
 \sup_{\mathcal C}|X_t(\mathcal C,CR^{-s})|&\le R^{s+o(1)} .
 \end{split}                                                        \tag{R1}
\]

*Proof.* Put \(\xi=1/25\), so \(\delta=\xi/20=d\). Since \(|P_{\Pi^\perp}q|\le\operatorname{dist}(q,\mathcal C)\), (P) applies on each of \(O(R^{a-\xi})\) packets. Those satisfying its cardinality alternative cost \(R^{a-\xi+19\xi/20+o(1)}=R^{a-d+o(1)}\). On the others assign their two hyperplanes. Equation (S) bounds their union by the same power. Uniformity in (Q),(C'),(P),(M),(S) gives the single \(t_0(C)\).

Identify \(\Pi\oplus\Pi^\perp\) orthonormally with \(\mathbb C\oplus\mathbb C\), with \(\Pi=\{z_2=0\}\). In the wider tube \(|z_2|\le CR^{-s}\), \(|z_1|\ge1/2\) eventually. Write \(\beta=z_2/z_1,\ |\beta|\le2CR^{-s}\). Then \(q=e^{i\theta}v(\beta)\), \(v(b)=(1,b)/(1+|b|^2)^{1/2}\). The real span of \(v(b),iv(b)\) cuts out a great circle. Normalization on vectors of norm \(\ge1\) gives \(|v(b)-v(b')|\le2|b-b'|\) by the triangle inequality. Retain square-grid points of spacing \(R^{-a}\) within \(R^{-a}\) of the disk. Their number is \(O_C((1+R^{a-s})^2)\). Nearest-grid error is at most \(R^{-a}/\sqrt2\). Use the same \(\theta\) on the mesh circle, so tube width \(3R^{-a}\) suffices at every phase. The total exponent is \(2(a-s)+a-d=s\). \(\square\)

[PROVED] With \(L=\log_2(1/\varepsilon)\), \(k(W)=t_{\min}(W)\), and \(\mathcal C=G_1\{R_z\}G_2\), there is a frame-independent \(\eta(k)=o(k)\) such that
\[
 k\le4(L+2)/s\quad\Longrightarrow\quad
 \#\{W:k(W)=k,\ d_{\rm proj}(W,\mathcal C)\le\varepsilon\}
 \le 2^{sk/4+\eta(k)} .                                            \tag{R2}
\]

*Proof.* Appendix E gives a numerator at norm \(n_k\) for every such projective unitary, with \(R_k\asymp2^{k/4}\). Distinct projective unitaries have disjoint numerator sets. The quaternion formula for the projective distance is \(\min_\pm|q\mp q'|\). The circle contains both signs. The cost range gives \(2^{-L}\le4\,2^{-sk/4}\le C R_k^{-s}\) with fixed \(C\). Apply (R1) and absorb the finitely many small shells into \(\eta\). For a cumulative profile at cost \(\le k\), summation costs at most \((k+1)2^{\max_{j\le k}|\eta(j)|}\) over \(2^{sk/4}\), also \(2^{o(k)}\). \(\square\)

[PROVED] In the setting of Theorem \(\mathrm{rate52}\), set \(K_0=Q-1\), \(0<\alpha<4/s\), \(\lambda=1/\alpha\), \(k_*=\lceil\alpha\log_2K_0\rceil\). For every law of \(W\) supported in a single such tube, \(|\operatorname{supp}A|\le K_0\), and \(L\ge L_0(\alpha)\),
\[
 I(A;W)\le \lambda\mathbb E k(W)+A_\alpha,\quad
 A_\alpha=1+\log_2\!\left(1+\sum_{k\ge0}2^{-(\lambda-s/4)k+\eta(k)}\right)<\infty .
 \tag{R3}
\]

*Proof.* The grid separation hypothesis \(\varepsilon<\sin(\pi/(2Q))\) gives \(\log_2K_0\le L+\log_2(\pi/2)\). Thus \(k_*\le4(L+2)/s\) for large \(L\). Split on \(k(W)>k_*\), with indicator entropy at most one bit. On the low branch, let \(q_w=2^{-\lambda k(w)}/Z_0\) over its word alphabet. Nonnegativity of \(\sum p_w\log_2(p_w/q_w)\) follows from \(\ln x\le x-1\). Hence conditional entropy of \(W\) is at most \(\lambda\mathbb E[k\mid\mathrm{low}]+\log_2 Z_0\). Equation (R2) bounds \(Z_0\) by the sum in (R3). On the high branch conditional mutual information is at most \(\log_2 K_0\le\lambda k_*\). Omit any branch of probability zero. Averaging gives (R3). Eventual geometric convergence follows from \(\lambda-s/4>0\). This proof also covers \(\lambda>1\), beyond the parameter interval in the printed Gibbs lemma. \(\square\)

[PROVED] For every \(r\ge2,\ 1\le i<r,\ 0<\alpha<6000/2399\) and every sufficiently large \(L\),
\[
 \bar T_i\ge\alpha\big[(1-2\delta)m\log_2K_0-2m h_2(\delta)-S-m A_\alpha\big] .
 \tag{R4}
\]

*Proof.* Let \(X\) be uniform on \([K_0]^m\), \(A\) the round-\(i\) share, \(Z\) the other shares and independent tape, \(c\) the sum of the other shares, and \(M\) the snapshot after round \(i\). Given any \(X\), each fixed tuple of the other shares has probability \(Q^{-m(r-1)}\), since it fixes the missing share. Thus \(A\mid Z\) is uniform on \([K_0]^m-c\), a product alphabet. Write \(W_j\) for the projective unitary of the committed segment, \(U_j^-\) for the segment before it, and \(U_j^+\) for the segment after it. The past and tape determine \(U_j^-\). The snapshot and future shares determine \(U_j^+\), hence both frames are fixed given \((M,Z)\).

On coordinate success, \(U_j^-W_jU_j^+\) lies within \(\varepsilon\) of the target grid rotation, so nearest-grid decoding and subtraction of \(c_j\) recover \(A_j\). Let \(d_j\le\delta\) denote the unconditional probability of coordinate failure. Conditional entropy of \(A_j\) given \((Z,M,W_j)\) is at most \(h_2(d_j)+d_j\log_2K_0\) by adjoining that indicator. Therefore
\[
 \sum_j I(A_j;M,W_j\mid Z)\ge m[(1-\delta)\log_2K_0-h_2(\delta)].
\]
Conditional independence and the chain rule give \(\sum_j I(A_j;M\mid Z)\le I(A;M\mid Z)\le H(M)\le S\). The prefix-free snapshot lengths \(l\) satisfy \(\sum2^{-l}\le1\) by disjoint binary cylinders, whence \(H(M)\le\mathbb E l(M)\le S\) by the same entropy inequality.

In a fixed context \((M,Z)\), let \(d_j(M,Z)\) be its failure probability. On success the single tube has frames \((U_j^-)^{-1},(U_j^+)^{-1}\). The conditional alphabet of \(A_j\) has at most \(K_0\) symbols even after restricting to success or failure. By (R3) on success and the alphabet bound on failure, averaging over contexts gives
\[
 I(A_j;W_j\mid M,Z)\le\lambda\mathbb E k(W_j)+A_\alpha+h_2(d_j)+d_j\log_2K_0 .
\]
Indeed \(\mathbb E h_2(d_j(M,Z))\le h_2(d_j)\) by concavity. Only the averaged \(d_j\) is replaced by \(\delta<1/2\). Subtract the snapshot term, sum over \(j\), and use \(\sum_j\mathbb E k(W_j)\le\bar T_i\). Finally \(4/s=6000/2399\) and \(2501\cdot2399=5999899<6000000\). \(\square\)

[CONDITIONAL: base quadric lemma] Let \(\mathsf C_K\) denote the nonproportional-slice bound of base (C). With the first-place frame substitution in (Q),
\[
 \mathsf C_K\ \Longrightarrow\ (\mathrm{R1}),(\mathrm{R2}),(\mathrm{R3}),(\mathrm{R4}).
\]

*Proof.* The determinant kernel construction at \(\xi=1/100\) uses the upper bound \((R_1R_2)^{22}\lambda^{16}e^{12}\). In the new frame of (Q) this is \(O(R^{-4/25})\) at \(\xi=1/25\). Hence the same kernel construction gives the independent quadric. Under \(\mathsf C_K\), (P) follows with \(b=53/200\), and (S) and the two-frame entropy inequalities give (R1)–(R4). \(\square\)

[CONDITIONAL: base (C)] Let \(\mathsf Q_*\) denote the existence of the independent auxiliary polynomial for all real \(\Pi\) at \(\xi=1/25\). Then
\[
 \mathsf Q_*\ \Longrightarrow\ (\mathrm{R1}),(\mathrm{R2}),(\mathrm{R3}),(\mathrm{R4}).
\]

*Proof.* The slice equations in (P) are over \(K\), with positive definite sphere quadratic part at both places. Base (C) on a nonproportional slice gives \(\ll R^{o(1)}+(1+T)^{13/25}\), while a proportional slice gives the two hyperplanes in (P). Apply (S) and \(19\xi/20=\xi-d\), followed by the mesh, exact-cost and entropy inequalities of (R1)–(R4). \(\square\)

[PROVED] For the uniform-aggregate expectation of (R4), if \(W_j\) is the complete last-round segment on coordinate \(j\), then
\[
 \bar T_r\ge\alpha\big[(1-2\delta)m\log_2K_0-2m h_2(\delta)-m A_\alpha\big].
\]

*Proof.* Take \(Z=(a^{(1)},\ldots,a^{(r-1)},\rho)\), \(M\) constant and \(U_j^+=I\). Given \(Z\), the final share is the translate of the independent uniform aggregate and \(U_j^-\) is fixed. The two conditional entropy estimates of (R4) apply with \(H(M)=0\). \(\square\)

[PROVED] For \(8\mid t\), \(R^4=N=2^t\), let \(\nu\) be any positive lift of either D0.4a state measure by \(q\mapsto qk\bar q\). For \(\mathcal C_0=\mathbb S^3\cap\operatorname{span}(1,k)\) and the corresponding tube masses \(b_F\),
\[
 \nu(\mathcal C_0)\gg_c R^2/(t+3),\qquad
 \sum_F b_F^4\gg_c R^{16/5}/(t+3)^4 .
 \tag{R5}
\]
*Proof.* The mass of \(\{k\}\) is respectively \(\sqrt N\) or \(1+3c\sqrt N/(t+3)\). Its full preimage is the set of unit quaternions commuting with \(k\), namely \(\mathcal C_0\). Apply \((\sum_F b_F)^4\le(\#F)^3\sum_F b_F^4\) and \(\#F\asymp R^{8/5}\). \(\square\)
