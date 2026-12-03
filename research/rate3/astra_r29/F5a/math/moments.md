[PROVED] Put \(N=2^t\), \(r=N^{-s}\), \(0<r\le1\). Take chordal caps of radius \(r\) with centres in a maximal \(r/2\)-separated subset of \(S^2\). For the parity-ball states \(D_t\), put
\[
 n_c=|D_t\cap c|,\quad M_k(s)=\sum_c n_c^k,\quad
 V=Nr^2,\quad E_k(s)=\max\{1,k-2(k-1)s\}.
\]
Then \(\#\{c\}\asymp r^{-2}\), \(\sum_c n_c\asymp N\),
\(\#\{c\}(V+V^k)\asymp N^{E_k(s)}\), and, for fixed integer \(k\ge2\),
\[
 M_k(s)\ge c_k N^{E_k(s)},\qquad M_2(s)\ll N^{E_2(s)+o(1)} .
 \tag{1}
\]
*Proof.* A chordal cap of radius \(r\le2\) has probability area \(r^2/4\). Disjoint \(r/4\)-caps and covering by \(r/2\)-caps give the cardinality and bounded multiplicity, also after a bounded dilation. Use \(|D_t|=12N-6\), \(n^k\ge n\) for integral \(n\ge0\), and convexity. In \(M_2\) the equal states cost \(O(N)\); distinct states within \(2r\) cost \(N^{2+o(1)}r^2\) by the latitude and tree-midpoint count of residues (3), with unrestricted second cap and the congruence omitted (spacing (1) there with modulus one). Each pair belongs to \(O(1)\) caps. \(\square\)

[PROVED] Let \(3/8\le s\le1/2\). Set
\[
 \eta_* =\min(2s-3/4,s/3),\qquad P=s-\eta_*,\qquad
 U=(2-5s+3\eta_*)/4,\qquad C=P+U.
\]
For \(m\ge2\), \(z=\log_N m\), let \(H(m)=\#\{c:m\le n_c<2m\}\). Uniformly on the nonempty dyadic layers, in the upper exponent,
\[
 z\le C+o(1),\qquad
 H(m)\le N^{2-2s+o(1)}m^{-2} N^{-(z-P)_+/2}.
 \tag{2}
\]
In particular, for every fixed integer \(k\ge3\),
\[
 M_k(s)\le N^{F_k(s)+o(1)},\qquad
 F_k(s)=2-2s+(k-2)C-U/2.
 \tag{3}
\]
*Proof.* First fix \(3/8<s<1/2\) and \(\eta\) as in packets (1); use \(P=s-\eta\), \(U=(2-5s+3\eta)/4\), \(B=N^{-P}\) until taking limits. Select one signed lift per state, independently of the caps. By packets (2) with \(p=1\), \(n_c\le N^{C+o(1)}\), including the assigned hyperplanes. Each of the \(O(N^P)\) packets in one cap has integral doubled rows on
\[
 Q=\sum_{i=1}^4 w_i^2-4n_t=0,\qquad G(w)=0,\qquad Q\nmid G,\qquad \deg G\le d .
\]
The full-minor construction of packets (2) gives \(G\) of coefficient height \(N^{O_d(1)}\) at both places by cofactors of a maximal nonsingular minor. On division by \(Q\) in \(w_4\) write its remainder as \(A+w_4D\). The polynomial
\[
 W=A^2-(4n_t-w_1^2-w_2^2-w_3^2)D^2
\]
is nonzero: the quadratic factor is irreducible (its homogenization has rank four) and is not a square in the rational function field. For \(M=N^\gamma,\ \gamma>0\) fixed, take the common pool of \(O_d(1+\log N)\) odd rational primes \(p\asymp\sqrt M\) of fine (F3), enlarged for the coefficient bound of \(W\). For every packet some pool prime avoids the norm of one nonzero coefficient of \(W\). Modulo a prime ideal over this \(p\), its residue field of size \(q\) gives \(O_d(q^2)\) zeros of \(W\) by induction on the number of variables and the univariate root bound. Over each zero there are at most two fourth coordinates by \(Q\). Multiplication over the residue fields of \(O/pO\) gives \(O_d(p^4)=O_d(M^2)\) occupied classes. This includes the rows on every hyperplane component.

In each cap bucket the rows by packet and by their class for its chosen prime. With bucket sizes \(b_i\) and \(J_0\ll_d N^P M^2\) buckets, the distinct ordered pairs in buckets number at least
\[
 \sum_i b_i(b_i-1)\ge n_c^2/J_0-n_c.
\]
Take a sequence of layers with \(z\to z_*\). If \(z_*>P\), choose \(0<\gamma<(z_*-P)/2\). Each such cap contributes \(\gg_d m^2/(N^PM^2)\) distinct pairs in a single packet congruent for one pool prime. Summing residues (4) over the pool counts all these pairs with bounded cap multiplicity, giving
\[
 H(m)m^2\ll N^{o(1)}\left(NB+N^2r^2/M\right).
\]
Here \(1-P<2-2s-\gamma\) since \(s\le1/2\), \(P>U/2\) and \(\gamma\le U/2+o(1)\). Send \(\gamma\uparrow(z_*-P)/2\). For \(z_*\le P\) the distinct-pair enumeration in (1) applies, since \(m(m-1)\gg m^2\). Let \(\eta\uparrow\eta_*\). The subsequence argument gives the uniform upper exponent. Equivalently, on a layer let \(W_c=\sum_i b_i(b_i-1)\), and attach an ordered congruent witness pair to each ordered \(k\)-tuple, allowing coincidences with its slots. For \(m\ge2J_0\) the number of marked configurations satisfies
\[
 \frac{m^2}{2J_0}\sum_{c\ {\rm in\ layer}}n_c^k
 \ \le\sum_{c\ {\rm in\ layer}}n_c^kW_c
 \ \le (2m)^k\sum_{c\ {\rm in\ layer}}W_c .
\]
The marking allows all allocations of the original slots to packets and hyperplanes. For \(k\ge3\) the layer exponent
\(2-2s+(k-2)z-(z-P)_+/2\) is increasing in \(z\). Sum the \(O(\log N)\) layers and the \(O(N)\) singletons.

At \(s=3/8\) or \(1/2\) the supremum and moment conclusions follow by radius comparison with interior exponents at distance \(\delta\), then \(\delta\downarrow0\). For (2) at the endpoints one can transfer layers as well: cover each tested cap by \(O(N^{2\delta})\) caps at the interior scale when that scale is finer, or by \(O(1)\) such caps otherwise. At least one covering cap has mass \(\gg m N^{-2\delta}\), and is chosen by \(O(N^{2\delta})\) tested caps. Sum the interior upper bounds over the larger mass layers, using (1) directly when \(z=o(1)\). All exponent errors are \(O_k(\delta)\). \(\square\)

[PROVED] For \(1/2\le s\le3/4\), set
\[
 b=(2/3-s)_+,\quad P'=2b,\quad U'=(3-4(s+b))/10,\quad C'=P'+U'.
\]
For nonempty dyadic layers \(m\ge2\),
\[
 z\le C'+o(1),\qquad
 H(m)\le N^{2-2s+o(1)}m^{-2}N^{-(z-P')_+}.
 \tag{4}
\]
Consequently
\[
 M_k(s)\le N^{G_k(s)+o(1)},\qquad
 G_k(s)=\max\{1,\ 2-2s+(k-2)P'+(k-3)U'\},\qquad k\ge3.
 \tag{5}
\]
For \(s\ge3/4\), \(M_k(s)\le N^{1+o(1)}\) for every fixed \(k\ge1\).

*Proof.* Cover the conjugate sphere by \(O(N^{2b_1})\) caps of radius \(r'=N^{-b_1}\), where \(b_1=b+\delta\), \(\delta>0\), and assign each conjugate to one such cap. Each joint patch lies on the curve in fine (F1), has at most \(N^{(3-4(s+b_1))_+/10+o(1)}\) points by (F2), and has \(O_d(M)\) classes at one prime of the common pool in (F3), \(p^2\asymp M=N^\gamma\). These bounds include its plane sections. For a layer with limiting exponent \(z_*>2b_1\), choose \(0<\gamma<z_*-2b_1\). At least \(\gg m^2/(N^{2b_1}M)\) distinct ordered pairs in each counted cap agree in conjugate patch and in its chosen congruence class. Residues (3) sums their total to at most \(N^{2+o(1)}(rr')^2/M^2\). Thus \(H(m)m^2\le N^{2-2s+o(1)}/M\). For \(z_*\le2b_1\) use the noncongruent distinct-pair count. Taking \(\gamma\uparrow z_*-2b_1\) in the first case, then \(\delta\downarrow0\), proves (4). At cap mass \(\asymp m\) there are at most \((2m)^k\) ordered tuples per cap, with unrestricted choices among its different patches. Maximizing the layer exponent of (4) and adding the singletons proves (5). For \(s\ge3/4\) cover the conjugate sphere by a constant number of radius-one caps and use (F2) at \(s=3/4,b=0\), cap monotonicity, and \(\sum_c n_c\ll N\). \(\square\)

[PROVED] For the Gibbs range \(s\ge3/8\), the largest order certified without loss by (1), (3), (5) and the bound for \(s\ge3/4\) is
\[
 K(s)=
 \begin{cases}
 2,&3/8\le s<1/2,\\
 \left\lfloor 2+\dfrac{2s-1+U'}{P'+U'}\right\rfloor,
     &1/2\le s<3/4,\\
 \infty,&s\ge3/4 .
 \end{cases}
 \tag{6}
\]
In particular
\[
 k=5:\ s\ge19/30,\qquad k=6:\ s\ge193/300,\qquad K(2/3)=13 .
\]
*Proof.* In the first range \(C-U/2=P+U/2>1-2s\); the difference between (3) and \(E_k(s)\) is positive for \(k\ge3\). In the second range \(E_k(s)=1\) and (5) is lossless precisely when \((k-2)(P'+U')\le2s-1+U'\). For \(1/2\le s\le2/3\), use \(P'=4/3-2s,\ U'=1/30\). \(\square\)

[PROVED] For \(s=2/5\),
\[
 M_5\le N^{75/32+o(1)},\qquad M_6\le N^{437/160+o(1)}.
 \tag{7}
\]
Fix \(\eta<1/20\) sufficiently close to \(1/20\), \(\eta>0\). Let \(T_k\) count ordered tuples in the cap sum whose chosen rows occupy \(k\) distinct phase packets. Then
\[
 0\le M_k-T_k\ll_k N^{(k+4)/5}+N^{-3/40+o(1)}M_k
 \quad(k\ge2).
 \tag{8}
\]
If \(S_{k,j}\) counts ordered tuples of \(k\) distinct states in exactly \(j<k\) packets, then
\[
 S_{k,j}\le N^{17/20+(j-1)31/80+(k-j-1)/8+o(1)}.
 \tag{9}
\]
In particular \(S_{5,j}\le N^{7/4+o(1)}\), \(S_{6,j}\le N^{15/8+o(1)}\) for \(1\le j\le3\).
*Proof.* Substitute \(P=7/20,\ U=3/80\) in (3). For the fixed packet partition, packets (2) with \(p=4\) gives \(\max_J n_J\le N^{1/10+\eta/2+o(1)}\le N^{1/8+o(1)}\), including the section points. In caps with \(n_c\le N^{1/5}\) sum \(n_c(N^{1/5})^{k-1}\). Otherwise two specified slots agree in packet in at most \(n_c^{k-2}\sum_J n_J^2\le n_c^{k-1}\max_J n_J\) tuples, using occupancies of the selected lifts. Sum over slot pairs. For (9) mark two distinct states in a repeated packet. Their total choices, including the cap, are \(\le N^{17/20+o(1)}\) by the proof of residues (4) with modulus one, \(B=N^{-2/5+\eta}\). Pick one state in each of the \(j-1\) other packets in at most \(N^{(j-1)31/80+o(1)}\) ways by packets (6); pick the remaining states from the specified packets in at most \(O_k(1)N^{(k-j-1)/8+o(1)}\) ways. These choices include tuples on the bounded-degree nonplanar components, on the assigned hyperplanes, and on both. \(\square\)

[PROVED] At \(s=2/5\) fix the packet partition of (8). In each packet use the assigned hyperplanes of packets (2). Let \(A_k^{\rm off}, A_k^{\rm hyp}, A_k^{\rm one}\) count ordered tuples in a single packet, respectively with every row off those hyperplanes, with every row on their union, and with arbitrary rows. Repetitions are allowed. Then
\[
 A_k^{\rm off}\ll N^{1+o(1)}+N^{17/20+(k-2)3/80+o(1)},\qquad
 A_k^{\rm hyp}\le A_k^{\rm one}\ll N^{1+o(1)}+N^{17/20+(k-2)/8+o(1)}
 \quad(k\ge2).
 \tag{10}
\]
In particular \(A_5^{\rm off}+A_6^{\rm off}\ll N^{1+o(1)}\). The contributions to \(M_5,M_6\) of at most three packets, with repetitions, are at most \(N^{7/4+o(1)},N^{15/8+o(1)}\), respectively.

*Proof.* The constant tuples cost \(O(N)\). Mark two distinct states in order in the common packet and count them by residues (4) with the modulus omitted, at cost \(N^{17/20+o(1)}\). For each remaining slot the chosen packet has at most \(N^{3\eta/4+o(1)}\) off-hyperplane choices by the two-place curve and surface counts in packets (2), and at most \(N^{1/8+o(1)}\) choices including the hyperplanes by its globally summed fourth power. For at most three packets, partition the slots by equal states. At most three distinct states cost \(O_k(M_1+M_2+M_3)\le N^{251/160+o(1)}\) by (1), (3). With four or more distinct states a packet contains a distinct pair, and (9) applies to the distinct states in each slot partition. \(\square\)
