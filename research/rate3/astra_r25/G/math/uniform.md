[PROVED] **U1.** Let \(J=N^{4/11}\), \(\mu=\frac16\sum_{p\in D_t}\delta_p\), \(q=\mu(S^2)=2N-1\). For the compact kernel and the deletions in round 24C, K1, R1, put
\[
 K_J(u)=\sum_{j\ge0,\ 2\mid j}(2j+1)b_j^{16}P_j(u)^2,\qquad
 D_0^H(x)=\tfrac13\int K_J(x\cdot p)\,d\mu(p).
\]
Uniformly for all centers,
\[
 R_t(x)-q^2\le R_t^*(x)-q^2\le S(x)-D_0^H(x),\qquad
 \sup_x\left|D_0^H(x)-\frac q3\sum_{j\ge0,\ 2\mid j} b_j^{16}\right|
       \ll(1+t)\sqrt N J^2 .
\]
In particular
\[
 \lim_{t\to\infty}\sup_x
 \left|\frac{D_0^H(x)}{NJ}-\frac13\int_0^\infty
    \left(2\int_0^1 v J_0(yv)\,dv\right)^{16}\,dy\right|=0.
                                                                    \tag{U1}
\]
*Proof.* Each occupied folded latitude has mass \(b(u)\ge1/3\) by antipodal symmetry. Its contribution to the equal-folded-latitude part of the full positive kernel sum is \(b(u)^2 K_J(u)\), including the equator. R1 deletes the entire part. Thus its mass is at least \(\sum_u b(u)K_J(u)/3=D_0^H(x)\), with equality if each folded fibre is an antipodal pair. The expansion of \(P_j^2\) in repulsion.md, 1, and \(\sum_j(2j+1)|b_j|^{16}\ll J^2\) give the error bound. For \(j/J\to y\ge0\),
\[
 P_j(\cos(v/J))=\pi^{-1}\int_0^\pi
 (\cos(v/J)+i\sin(v/J)\cos\theta)^j\,d\theta\longrightarrow J_0(yv).
\]
Cap integration with weight \(\sin(v/J)/(J(1-\cos(1/J)))\to2v\) on \(0\le v\le1\) gives the limit of \(b_j\). Dominated convergence for the step functions with step \(2/J\) follows from \(|b_j|\le\min(1,2J/(j+1))\). The integral is positive by continuity at zero. Since \((1+t)J/\sqrt N=o(1)\), (U1) follows. \(\square\)

[PROVED] **U2.** For \(3\le t\le8\), the full continuum satisfies
\[
 \sup_{x\in S^2}\big(R_t(x)-(2N-1)^2\big)
 \le\sup_{x\in S^2}\big(R_t^*(x)-(2N-1)^2\big)<0 .
\]
*Proof.* For unit zonal vectors \(e_{j,p}\) with Gram matrix \(P_j(p\cdot p')\), Cauchy–Schwarz gives
\[
  A_j(x)^2\le G_j:=\left\|\int e_{j,p}\,d\mu(p)\right\|^2
   =\frac1{36}\sum_{p,p'\in D_t}P_j(p\cdot p').
\]
In degree four, the invariant space is one dimensional since symmetric quadratics in \(x_1^2,x_2^2,x_3^2\) modulo \((x_1^2+x_2^2+x_3^2)\) have dimension one. For Clifford averaging \(\Pi\),
\[
 I(x)=\langle e_{4,x},\Pi e_{4,e_3}\rangle
 =\tfrac13\sum_iP_4(x_i)=(35\textstyle\sum_i x_i^4-21)/24,\qquad
 |I(x)|\le I(e_3)=7/12 .
\]
Thus \(\|\Pi e_{4,x}\|^2=I(x)^2/I(e_3)\le7/12\). Since \(\mu\) is invariant, set \(f_4=7/12,\ f_{j\ne4}=1\) to obtain \(A_j(x)^2\le f_jG_j\).
Put \(p_{jl}=(2l+1)\int_{-1}^1 P_j^2P_l\,du/2\), and let \(g_l\ge\sqrt{G_l}\). The product expansion of repulsion.md, 1, gives
\[
 D_0^H(x)\ge D_*:=\frac q3+\frac13\sum_{j=2,4,6}
    (2j+1)b_j^{16}\left(\frac q{2j+1}-
         \sum_{2\le l\le2j,\ 2\mid l}p_{jl} g_l\right)_+ .
\]
Indeed the positive part bounds \(\int P_j(x\cdot p)^2\,d\mu(p)\) from below, by \(p_{jl}\ge0\), \(p_{j0}=1/(2j+1)\), and \(|A_l(x)|\le g_l\). With \(d=64\), U1 and the Ramanujan tail give
\[
 \sup_x(R_t^*(x)-q^2)\le
 \sum_{2\le j\le d,\ 2\mid j}(2j+1)b_j^{16} f_jG_j
 +\frac{(1+t)^2 N(2J)^{16}}{7d^{14}}-D_* .                      \tag{U2}
\]
For the rational evaluation, let \(s=(\sqrt2)^t\), \(z_{pp'}=(sp)\cdot(sp')=a+b\sqrt2\).
Write \(c_{ab}\) for the multiplicity after replacing \(a,b\) by \(|a|,|b|\). Galois conjugation preserves \(D_t\) by its two sphere equations. Since all exponents are even, set
\[
 m_i=\frac{1}{36N^{2i}}\sum_{a,b}c_{ab}
       \frac{(a+b\sqrt2)^{2i}+(a-b\sqrt2)^{2i}}2,\qquad
 G_j=2^{-j}\sum_{i=0}^{j/2}(-1)^{j/2-i}
               \binom{j}{j/2-i}\binom{j+2i}{j}m_i.
\]
Rodrigues' formula gives the last equality. In each signed-permutation orbit of the first index it suffices to use one representative times the orbit size, since the second index traverses \(D_t\). The representatives are the binary recursion of round 24A, numerics; the integer computation in \(\mathtt{uniform.py}\) also checks disjointness and the cardinality \(6q\).

Let \(a_0\le J^{-1}\le a_1\) be successive \(2^{-80}\)-grid points enclosing the root of \(a^{11}=2^{-4t}\), with equality allowed at \(a_0\). Put \(T_k(a)=\sum_{r=0}^k(-1)^r a^{2r}/(2r)!\),
\[
 c=2^{-80}\lfloor 2^{80}T_{13}(a_1)\rfloor,\quad
 E=T_{14}(a_0)-c,\quad
 |b_j|\le\min\left(1,\left|\frac{P_{j-1}(c)-P_{j+1}(c)}{(2j+1)(1-c)}\right|+j^2 E/2\right).
\]
The alternating series encloses \(\cos(1/J)\) in \([c,c+E]\). The mean of \(P_j(1-(1-c)y)\) on \(0\le y\le1\) has derivative in \(c\) bounded by \(j^2/2\) by Markov. The same derivative bound gives the lower multiplier \((|b_j(c)|-j^2E/2)_+\), where \(b_j(c)=(P_{j-1}(c)-P_{j+1}(c))/((2j+1)(1-c))\).
Take \(g_l=0\) for \(G_l=0\) and \(g_l=2^{-20}(1+\lfloor\sqrt{2^{40}G_l}\rfloor)\) otherwise. With common denominator \(D=3\cdot2^{30}\), the rational bounds are
\[
\begin{array}{r|r|r|r|r}
t & D\,S_{\le d}\ {\rm (upper)} & D\,S_{>d}\ {\rm (upper)} & D D_*\ {\rm (lower)} & D\sup_x(R_t^*-q^2)\ {\rm (upper)}\\\hline
3&1890727&1&16905685102&-16903794374\\
4&225958507&1&38854836256&-38628877748\\
5&9066252417&2&90475371578&-81409119159\\
6&23551216914&158&223276423492&-199725206420\\
7&525480018709&23249&533743116638&-8263074680\\
8&310615150147&3320369&1347149620048&-1036531149532
\end{array}
\]
Each first-sum term is initially rounded upward to a multiple of \(2^{-50}\). The tail uses \(J\le1/a_0\). \(\square\)
