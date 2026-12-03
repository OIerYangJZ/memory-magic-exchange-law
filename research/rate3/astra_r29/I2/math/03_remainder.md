[PROVED] Put
\[
 B=251/96=21/8-1/96,\qquad a_*=271/552,\qquad F_0=\{12,23,45,67\}.
\]
For \(0<\kappa<1/10\), define \(\mathcal Y_{j,t}(\kappa)\) to be the configurations counted by \(T^\circ_{7,j}\) satisfying
\[
\begin{array}{rl}
 S_{il}\ge N^{1-\kappa},\quad |y_i-y_l|>N^{-a_*} & (i\ne l),\\
 L_{ab,uv}>N^{B-B_j} & (\{a,b\}\cap\{u,v\}=\varnothing),\\
 \displaystyle\prod_{i\notin\{a,b,c\}}h_i>N^{B-A_k}
   & (\text{each triple of anchors in }k\text{ cells}),\\
 W_G>N^{B-E(j,v,k)} &(\text{each nonempty forest of (10)}),\\
 U_{(\log N)^2}(m_F)>N^{11/48+p(F)/20}
   &(\text{each forest of type }(3,2,2)).
\end{array}                                                         \tag{11}
\]
Here \(B_j,A_k,E(j,v,k)\) are given by (7), (8), (10). Define sets of **integers**
\[
 \mathcal I_{j,t}(\kappa)=
 \{H_{12}H_{23}H_{45}H_{67}:Y\in\mathcal Y_{j,t}(\kappa)\}.
\]
With \(\lambda=\limsup_t\log_N M_t\) and
\[
 \chi=\lim_{\kappa\downarrow0}\limsup_{t\to\infty}
  \log_N\big(1+|\mathcal I_{1,t}(\kappa)|+|\mathcal I_{7,t}(\kappa)|\big)
\]
one has
\[
                       \max(B,\lambda)=\max(B,\chi).                \tag{12}
\]

*Proof.* All nets below have bounded overlap after fixed dilation. The tuples excluded by any of the last four lines of (11) cost \(N^{B+o(1)}\) by (7), (8), (10), (2), respectively. In the last substitution,
\[
 5/2-p/40+\tfrac12(11/48+p/20)=B.
\]

For the restrictions defining \(T^\circ\), write \(D=a+b\sqrt2\). In \(0<D\ll Sr^2\) there are \(O(Sr^2 N^{1/3})\) values with \(|b|\le N^{1/3}\). When \(Sr^2\ge1\), enumerate \(b\) and then \(a\). Otherwise \(|D'|\ll N^{1/3}\) gives the spacing bound with comparison to zero. If \(|y_i'-y_l'|\le2N^{-1/3}\), the second-place width is \(O(SN^{-2/3})\), giving \(O(S^2r^2N^{-2/3})\) nonzero values. The quotient and midpoint count of (1) bounds either marked distinct-pair count by \(N^{7/12+o(1)}\) after summation over levels. Five free slots add \(5P\), and \(7/12+5P=B\).

For a denominator of norm at most \(N^{1/12}\), balance its two places by the unit \(1+\sqrt2\). There are \(O(N^{1/12})\) possible balanced denominators \(b\), and \(O(N^{1/12})\) possible values of the third numerator coordinate of \(p=A_0/b\). The other two coordinates satisfy a binary norm equation giving \(N^{o(1)}\) choices. For a cap near this direction the integral latitude defect
\[
 (\sqrt2)^t b - A_0\cdot ((\sqrt2)^t y)
\]
has absolute values \(O(\sqrt N |b|r^2)\) and \(O(\sqrt N |b'|)\). Spacing gives \(O(1+N|\mathcal N b|r^2)\) defects, each a plane fibre of size \(N^{o(1)}\) as in (8). There are \(O(1)\) parent caps per direction. Their total seventh moment is \(\le N^{1/6+7/3+o(1)}=N^{5/2+o(1)}\).

For the signed phase bins, each phase interval of length \(O(r)\) in one parent has \(\le N^{1/8+o(1)}\) lifts. Indeed the doubled quaternion rows have conjugate radius \(R'\asymp N^{1/4}\) and first-place widths \(O(Rr^2,Rr,Rr,Rr)\) about a core midpoint, \(R\asymp N^{1/4}\), by the sphere equation. In affine rank at most two use E5. In rank three the hull has three-volume \(O((Rr)^3)\). F1–F2 of Appendix F, with primitive normal height \(\gg1\), give \(N^{o(1)}(1+R'Rr)\). In rank four the two-place form lattice scaled by the widths has covolume \(O((RR')^4r^5)=O(N^{1/8})\). The four independent form lengths of S4al, packets (2), obey \(\prod \lambda_i^2\ll N^{1/8}\) and \(\lambda_i\gg1\) by the norm of a nonzero integral difference pairing. The two shortest forms together take \(O(N^{1/16})\) value pairs on the differences, with E5 fibres. Consequently a bin of length \(\asymp N^{-1/4}\) has \(\ll N^{1/4+o(1)}\) lifts. In parents of size \(n_c>N^{1/4+1/100}\) a bin coincidence costs a fraction \(O(N^{-1/100+o(1)})\) of tuples. All other parents together cost \(O(N^{5/2+6/100})\), using \(\sum n_c\ll N\). Repeated slots are included in the coincidence estimate.

Let \(b_{c,i}\) be the masses of any cell partition in a parent, \(m=n_c\). Two inequalities used below are
\[
 \sum_i b_{c,i}^2\le m^{5/6}(\sum_i b_{c,i}^7)^{1/6},\qquad
 \sum_c n_c^5\sum_i b_{c,i}^2
       \le M_t^{5/6}\big(\sum_{c,i}b_{c,i}^7\big)^{1/6}.            \tag{13}
\]
Both follow by Hölder. For the critical partition, either \(\max_i b_{c,i}\ge m/12\) or at each of seven successive draws there are at least \(m-6m/12\) choices outside the previous cells. Thus a fixed positive fraction of the *unrestricted* tuples in each parent has \(j=1\) or \(j=7\).

Now take Voronoi cells of radius scale \(l=N^{-a_*}\). A pair at distance \(\le l\) is in identical or neighbouring cells of bounded adjacency degree. By \(2ab\le a^2+b^2\), (13) bounds the corresponding tuples by \(O(M_t^{5/6}M_7(a_*)^{1/6})\), where \(M_7(a)\) uses net caps of radius \(N^{-a}\). Each fine cell meets \(O(1)\) parents. From the proof of (6) at radius \(N^{-a}\), and F4 with S4al, for \(3/8\le a<1/2\),
\[
 M_7(a)\le N^{2-2a+5(11/16-3a/4)+o(1)},\qquad
 2-2a_*+5(11/16-3a_*/4)=B .                                        \tag{14}
\]

Suppose \(\lambda>B\), and take a subsequence with \(M_t=N^{\lambda+o(1)}\). Set \(d=\lfloor\kappa t/3\rfloor\). The tuples using a word of depth \(\le t-d\) cost
\[
 O\big(M_t^{6/7}\,2^{(\lambda+o(1))(t-d)/7}\big)=o(M_t).
\]
Indeed the seventh moment of the shallow counts on the parent net is \(O(2^{(\lambda+o(1))(t-d)})\), using both parities. To compare nets, rotate if necessary and assign fine centres to nearest coarse centres at the shallower depth. For each such coarse centre, the sum of the fine seventh powers is at most a constant times the seventh power of the mass in its doubled cap, by bounding six factors by that mass and summing the seventh by bounded overlap. Doubled coarse caps are covered by boundedly many ordinary net caps with bounded reuse.

Partition the deeper vertices by the ancestor at depth \(d\). Two slots sharing this ancestor cost, by (13),
\[
 O\left(M_t^{5/6}\big(2^d\,2^{(\lambda+o(1))(t-d)}\big)^{1/6}\right)
 =o(M_t).
\]
There are \(O(2^d)\) ancestors. Removing a fixed ancestor by inverse left translation sends its descendants into a parity ball of depth \(t-d\), with a rotated parent net. The same net comparison applies. Equivalently one cuts the left word prefix, with bounded Clifford frames. On the remaining tuples both endpoint depths exceed \(t-d\) and their last common ancestor has depth less than \(d\). Thus \(s_{il}>t-2d\) for every pair. This proves the first condition of (11) along the subsequence after an \(o(M_t)\) deletion. By (14) the same holds for its metric separation condition. The preceding estimates and the critical partition dichotomy give, on this subsequence,
\[
 |\mathcal Y_{1,t}(\kappa)|+|\mathcal Y_{7,t}(\kappa)|\gg M_t .
\]
For each integer in \(\mathcal I_{j,t}(\kappa)\), (3) for \(F_0\), summed over the dyadic levels, gives at most \(N^{3\kappa+o(1)}\) preimages. Hence \(\lambda\le3\kappa+\limsup_t\log_N(1+|\mathcal I_{1,t}|+|\mathcal I_{7,t}|)\). The reverse bound on the integer-set exponent by \(\lambda\) holds for every \(\kappa\). The sets are nested in \(\kappa\), so the limit exists, giving (12). \(\square\)

[PROVED] If \(\chi\le21/8-\delta\) for fixed \(\delta>0\), then with \(\Delta=\min(\delta,1/96)\),
\[
 \max_{1\le j\le7}T^\circ_{7,j}\le M_t\le N^{21/8-\Delta+o(1)},\qquad
 \left(0,\frac83+\frac8{21}\Delta\right)\subseteq\mathfrak R_2.       \tag{15}
\]
Conversely, a strict power saving for all seven \(T^\circ_{7,j}\) implies \(\chi<21/8\).

*Proof.* Apply (12) and \(T^\circ_{7,j}\le M_t\). The cap exponent is \(g=3/8-\Delta/7\) by the seventh root and bounded-dilation covering. For grid scale \(2^{-L}\), depths \(t\le L/(3/8)\) have cap exponent at most \(gt+o(t)\) in base two. For larger depths cut a left prefix leaving suffix depth \(L/(3/8)+O(1)\) and the required parity. The bound is \(2^{t-(1-g)L/(3/8)+o(t)}\). With \(\beta=1+(1-g)/(3/8)\) one has \(g\beta\le1\), and both bounds are at most \(2^{t/\beta+o(t)}\) for \(t\le\beta L+O(1)\). For \(\alpha<\beta\) the Gibbs sum truncated at \(\lceil\alpha\log_2 K_{\rm grid}\rceil\le\alpha L+O(1)\) converges uniformly by the geometric exponent gap. The checked two-round Gibbs lemma gives (15). For the converse use inclusion of \(\mathcal I_{j,t}\) in the image of \(T^\circ_{7,j}\). \(\square\)

[PROVED] For a fixed shell root \(y\) and either \(\rho=e\) or \(\rho=r\),
\[
 1+\#\{v\ne y: |y-v|\le 2\rho,\ y\cdot v\in\mathbb Q\}
 \le 1+N^{1+o(1)}\rho^2 .                                            \tag{16}
\]
For the F5a rational-quaternion configuration, the left side at a root in its cluster and \(\rho=e\) is \(\gg N^{31/80}\). The same holds after common left translation. For \(8\mid t\) the two pole controls, with multiplicities including the diagonal, have rational-neighbour mass \(\ge N^{1/2-o(1)}\) at the pole.

*Proof.* Rationality forces the nonzero integral \(D\) in (1) to be a positive ordinary integer at most \(2S\rho^2\). Its number of relative words is \(N^{o(1)}\). Each yields at most one neighbour of a prescribed root. Sum over \(S\le N\). The F5a unit quaternions have rational coordinates and distinct images in one \(e\)-cap, so all their mutual inner products are rational. A common rotation preserves those products. For the controls the pole masses are \(\sqrt N\) and \(1+3c\sqrt N/(t+3)\), \(0<c<1\), by the checked pole computation. \(\square\)

[PROVED] The two endpoint patterns of (12) have seven distinct states with mutual distances \(>N^{-271/552}\), in one critical cell for \(j=1\) and seven critical cells for \(j=7\). In either case \(m_{F_0}\) uses four edge norms from the same seven shell words. The unconditional rate bounds are \(\sup\mathfrak R_2\ge171/67\) and \(\sup\mathfrak R_{\rm all}\ge28/11\) by checked F3 and G1 with S4al.

[OPEN] For the sets in (11),
\[
 \exists\delta>0:\qquad\lim_{\kappa\downarrow0}\limsup_{t\to\infty}\log_N
 \big(1+|\mathcal I_{1,t}(\kappa)|+|\mathcal I_{7,t}(\kappa)|\big)
 \ \le\ \frac{21}{8}-\delta .                                       \tag{17}
\]

[PROVED] On an abstract complete graph, individual admissibility of all the edge labels on the integral shell, together with the divisor and bounded-fibre counts for products of four such labels, permits \(N^{21/8-o(1)}\) different products in either endpoint cell pattern. The edge labels can satisfy the separation, \(L_{ab,uv}\), \(W_G\) and \(U_Z\) inequalities of (11) on all the counted septuples.

*Proof.* At radius \(e/4\), covering, bounded overlap, \(|D_t|\asymp N\), and Cauchy–Schwarz give \(\gg N^{6/5}\) distinct ordered pairs at distance \(\le e\), subtracting \(O(N)\) diagonals. By (6), those with \(S<N^{1-\epsilon}\) cost \(N^{6/5-\epsilon+o(1)}\) for each fixed \(\epsilon>0\). Choose \(\epsilon=\epsilon_t\downarrow0\) sufficiently slowly. From (1), fixed \(H\) then costs at most \(N^{o(1)}\) pairs over all levels. This gives a pool of \(N^{6/5+o(1)}\) distinct integers \(H\ll N^{6/5}\), each with an actual relative word and \(S\ge N^{1-o(1)}\). Keep one witness per label.

Discard labels \(H\le N^{11/10}\) and witnesses with distance \(\le N^{-a_*}\). The losses are at most \(N^{11/10}\) labels and \(N^{2-2a_*+o(1)}\) pairs by (6)'s spacing proof. For any remaining edge, \(0<D\ll Ne^2\), \(D'=H/D\gg N^{9/10}\). In particular its individual witness also passes both H4 latitude and conjugate-distance tests.

Take an abstract bin of \(m=\lfloor N^{3/8}\rfloor\) vertices, either monochromatic or divided equally up to rounding into seven colours. Assign distinct labels from the pool uniformly without replacement to its unordered pairs, using their individual witnesses. There are \(\asymp m^7\) ordered septuples of distinct vertices in the monochromatic case or with all colours distinct in the seven-colour case. A forest with \(\ell\) edges has \(W_G\ge N^{11\ell/10}\), since all levels are \(\le N\). The inequality \(11\ell/10>B-E(j,v,k)\) follows from \(E(j,v,k)\ge (7-v)Q\), \(v\le2\ell\) for \(\ell=1,2\), and \(11\ell/10>B\) for \(\ell\ge3\). The probability of a disjoint-pair failure is \(o(1)\). Indeed, order its two levels and fix the first witness. By the \(\lambda\)-spacing calculation of (7), \(S_2/S_1\le N^{o(1)}\) leaves at most \(N^{B-B_j+o(1)}\) second labels over all levels. Here \(B-B_j<3/10<6/5\).

For any forest \(F\) of type \((3,2,2)\), its four labels form a uniform ordered sample of four distinct pool labels. Their product is \(O(N^{24/5})\). The integer count in (2)'s proof bounds the number of products with
\[
 U_Z(m_F)\le N^{11/48+4/20}
\]
by \(N^{12/5+11/96+1/10+o(1)}\). Each has \(N^{o(1)}\) ordered factorizations. The number of samples is \(N^{24/5+o(1)}\). The exceptional probability is \(o(1)\), even summed over the boundedly many forests. Some assignment retains \(\gg m^7\) septuples. On these the fixed product \(m_{F_0}\) determines four edge labels up to \(N^{o(1)}\) choices. Each label was assigned to a unique unordered pair. The four edges cover all slots. Thus each product has \(N^{o(1)}\) preimages and there are \(N^{21/8-o(1)}\) products. The construction imposes individual shell witnesses \(\gamma_{il}\) only. The identities \(\gamma_{il}\gamma_{lk}=\gamma_{ik}\) and a common realization \(\gamma_{il}=g_i^{-1}g_l\) are additional constraints in (17). \(\square\)
