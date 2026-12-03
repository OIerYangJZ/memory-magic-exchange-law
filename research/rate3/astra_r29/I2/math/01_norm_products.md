[PROVED] Put \(N=2^t,\ r=N^{-3/8},\ e=N^{-2/5}\). At radius \(\rho\) use caps with maximal \(\rho/2\)-separated centres, and assign critical cells by the nearest \(e\)-net centre with fixed ties. Set \(n_c=|D_t\cap c|\), \(M_t=\sum_{c\in\mathcal C_r}n_c^7\). In \(T^\circ_{7,j}\) count ordered septuples in a parent \(c\in\mathcal C_r\), including the choice of \(c\), with \(j\) distinct critical cells. Require distinct signed Hopf phase bins of length \(\asymp N^{-1/4}\) in \(c\), \(|[\sqrt2]D_{il}|>N^{1/3}\) and \(|y_i'-y_l'|>2N^{-1/3}\) for \(i\ne l\), and \(\operatorname{dist}(\operatorname{centre}(c),p)>2r\) for every \(p\in S^2(K)\) of denominator height \(\min_{0\ne b\in A,\ bp\in A^3}|\mathcal N b|\le N^{1/12}\). Here \([\sqrt2](a+b\sqrt2)=b\) for \(a,b\in\mathbb Q\), with \(D_{il}\) from (1). In particular \(\sum_{j=1}^7 T^\circ_{7,j}\le M_t\).

[PROVED] Put \(A=\mathbb Z[\sqrt2]\), \(K=\mathbb Q(\sqrt2)\), \(L=K(i)\), \(z=\mathbf k\). Write \('\) for the second embedding of \(K\), \(\mathcal N=\mathrm N_{K/\mathbb Q}\). Choose one parity-ball word \(g_y\) per \(y=g_yz\in D_t\). For distinct \(y_i,y_l\) in a common \(r\)-cap define
\[
 2s_{il}=d(g_{y_i}o,g_{y_l}o),\quad S_{il}=2^{s_{il}},\quad
 d_{il}=1-y_i\cdot y_l,\quad D_{il}=S_{il}d_{il},\quad H_{il}=|\mathcal N D_{il}|.
\]
Here \(o\) is the root of the trivalent word tree. Then
\[
 D_{il}\in A,\qquad 1\le H_{il}\ll S_{il}^2 r^2 .
 \tag{1}
\]
Within one nearest-centre critical cell the last bound is \(O(S_{il}^2e^2)\). At fixed \(S,H\), the number of possible relative words is \(N^{o(1)}\). For each such word there are \(O(N/S)\) ordered pairs of starting and ending words. Every odd prime occurring exactly once in \(H\) is \(1\bmod 8\).

*Proof.* Put \(q=g_{y_i}^{-1}g_{y_l}\) projectively. For common-norm quaternion lifts \(w_i,w_l\) of norm \(n_t\), its unit lift is \(\bar w_iw_l/n_t\). By the even-level lift at cost \(2s\) (Appendix E), it is \(a/\sqrt S\) up to sign, \(2a\in A^4\), \(\|a\|^2=\|a'\|^2=S\). The Bloch matrices of the generators have their entries in \(A\) after clearing one \(\sqrt2\) per costly gate. Thus \(S qz\in A^3\). The Hopf identity gives
\[
 D=S-(Sqz)_3=2(a_1^2+a_2^2)>0,\qquad
 D'=S(1-y_i'\cdot y_l')\in(0,2S].
\]
The first inequality in (1) follows by integrality and the second by \(d_{il}=|y_i-y_l|^2/2\). For a fixed \(H\), \((D)\mid (H)\), so the ideal divisor bound of E5 gives \(N^{o(1)}\) ideals. For one such ideal the generators in \(0<D,D'\le 2N\) differ by units, with \(O(\log N)\) choices because the logarithms of the absolute first embeddings of units form a discrete subgroup of \(\mathbb R\), by both-place lattice discreteness. At fixed \(D\),
\[
 |2a_1+2ia_2|^2=2D,\qquad |2a_0+2ia_3|^2=4S-2D.
\]
For either nonzero right side the principal ideal in \(L\) divides the ideal of that side, of polynomial absolute norm. Generators with the prescribed relative norm differ, for a fixed ideal, by a unit of modulus one at both complex places, with finitely many choices. Zero gives one solution. This proves the fixed-\(S,H\) claim. With \(m\) the midpoint of \([o,qo]\), \(g_{y_i}^{-1}o\in B(m,t-s)\) by the tree distance formula. The vertex stabilizer has bounded order. Finally \(|\mathrm N_{L/\mathbb Q}(2a_1+2ia_2)|=4H\). An odd prime of valuation one must have a prime ideal of residue degree one in this factorization. In its residue field \(\mathbb F_p\) the reduction of \(\zeta_8\in\mathcal O_L\) has fourth power \(-1\), hence order eight. \(\square\)

[PROVED] A forest \(F\) on seven labelled slots with components of sizes \(3,2,2\) has four edges. For a tuple \(Y\) of distinct states put
\[
 m_F(Y)=\prod_{il\in F} H_{il},\qquad
 U_Z(m)=\prod_{p>Z,\ v_p(m)=1}p,\qquad Z=(\log N)^2.
\]
Let \(p(F)\) count edges within a critical cell. For fixed \(0\le p\le4\), \(h\ge0\), the contribution to any \(T^\circ_{7,j}\) from
\[
 \exists F:\quad p(F)\ge p,\quad U_Z(m_F)\le N^h
\]
is
\[
 \ll N^{5/2-p/40+h/2+o(1)}.                                      \tag{2}
\]
All the primes in \(U_Z(m_F)\) are \(1\bmod8\) for large \(N\). Each divides exactly one edge norm of \(F\), to exponent one.

*Proof.* Fix the forest, the internal edges and the four dyadic levels. Write \(S_C=\max_{il\in C}S_{il}\) in each component, taking the maximum over its forest edges. At fixed positive \(m_F\le N^{O(1)}\) there are \(N^{o(1)}\) ordered factorizations into four edge norms by the integer divisor bound. By (1) there are \(N^{o(1)}\) choices of the four relative words. In each component, fix the two absolute words on an edge of level \(S_C\) in \(O(N/S_C)\) ways. The other word, if present, is determined. A configuration lies in \(O(1)\) net caps by bounded overlap. Thus the fibre size at these levels is at most
\[
 N^{o(1)}\prod_C(N/S_C),\qquad
 m_F\le X\ll\prod_{il\in F}S_{il}^2\,r^{2(4-p(F))}e^{2p(F)}.        \tag{3}
\]

For \(1\le X\le N^{O(1)}\) and \(B\ge1\),
\[
 \#\{m\le X:U_Z(m)\le B\}\ll N^{o(1)}X^{1/2}B^{1/2}.
\]
Indeed write \(m=u v w\) with \(u=U_Z(m)\), \(v\) supported on primes \(\le Z\), and every prime dividing \(w\) of exponent at least two. For fixed \(1/2<\beta<1\), the sum of \(v^{-\beta}\) is \(\le\exp(O_\beta(Z^{1-\beta}))=N^{o(1)}\). The sum of \(w^{-\beta}\) converges since \(w=a^2b^3\) for some \(a,b\ge1\). Bounding \(1\) by \((X/(uvw))^\beta\) and summing over \(u\le B\) gives \(X^\beta B^{1-\beta}N^{o(1)}\). Take the upper logarithmic limit, then \(\beta\downarrow1/2\). In (3), \((\prod_{il\in F} S_{il})/(\prod_C S_C)\) equals the smaller of the two levels in the three-slot component and is at most \(N\). Hence the count is at most
\[
 N^{4+h/2+o(1)}r^{4-p(F)}e^{p(F)}
 =N^{5/2-p(F)/40+h/2+o(1)} .
\]
The number of forest, cell-equivalence and level choices is \(O((1+t)^4)\). The assertion on primes follows from (1). \(\square\)

[PROVED] For \(j\) occupied critical cells, let \(p_j\) be the minimum, over distributions of seven slots in those cells, of \(\max_F p(F)\). In (2) restrict to any tuple admitting a maximizing \(F\) with \(U_Z(m_F)\le N^h\). Its exponent is at most \(21/8-\delta_j(h)\), up to \(o(1)\), with
\[
\begin{array}{c|rrrrrrr}
j&1&2&3&4&5&6&7\\\hline
p_j&4&3&3&2&2&1&0\\
40\delta_j(h)+20h&9&8&8&7&7&6&5
\end{array}                                                        \tag{4}
\]
In particular \(h=1/5\) gives respective savings \((5,4,4,3,3,2,1)/40\) on these sectors.

*Proof.* For occupancies \(n_i\ge1\), \(\sum n_i=7\), the maximum is
\[
 \max_{0\le a_i\le n_i,\ \sum a_i=3}
 \left(3-\#\{i:a_i>0\}+\sum_i\left\lfloor\frac{n_i-a_i}{2}\right\rfloor\right).
\]
The three-slot component contributes the first two terms. Among the remaining four slots one pairs equal cell indices first. Minimization over the integer partitions of seven by length gives the first row. Substitution in (2) gives the second. \(\square\)
