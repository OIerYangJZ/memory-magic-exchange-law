[PROVED] Fix \(0<\varepsilon<1/40\) and a sufficiently large absolute constant \(C\). For a tuple write \(b(\mathbf z)\) for the minimum number of projective quaternion \(Cr\)-balls covering its rows normalized by \(R\). Use \(\theta_h,s_h,E_h^*,d_h\) of \(03\), \(b_5=4,b_7=7\), and put
\[
 \begin{aligned}
 \mathcal B_h={}&\{D_*>CN^{-5/16},\ b(\mathbf z)> b_h\},\\
 \mathcal D_h={}&\mathcal B_h\cap\{H(p(W))>N^{\theta_h-\varepsilon},
                  \ q(\mathbf z)<H(p(W))N^{1/4-s_h+\varepsilon}\},\\
 R_5={}&P_5[\mathcal D_5],\qquad
 R_7=P_7[\mathcal D_7,\ n_*(W)>N^{11/40-\varepsilon}],\qquad
 R_{5,v}=\mathcal A_{5,v}[\mathcal B_5].
 \end{aligned}
\]
Here \(P_5=\mathcal P_5^\circ(F_=,N^{1/192}),\ P_7=\mathcal P_7^\circ(F_1,N^{1/104})\), with \(\mathcal A_{5,v}\) taken over projective words. Then
\[
 \begin{aligned}
 0\le P_5-R_5 &\ll N^{5/2-\eta_5+o(1)}, &\eta_5&=\min(7\varepsilon,1/32),\\
 0\le P_7-R_7 &\ll N^{4-\eta_7+o(1)}, &\eta_7&=\min(10\varepsilon,3/16),\\
 0\le\sup_v(\mathcal A_{5,v}-R_{5,v}) &\ll N^{5/2-1/32+o(1)}. &&
 \end{aligned}                                                               \tag{14}
\]
*Proof.* Add (7), (8), (12) and, for \(h=7\), (8a) at \(\sigma=11/40-\varepsilon\). In (7) the gaps are \(3/16,15/16\), and in (8) they are \(1/32,3/16\). \(\square\)

[PROVED] Write \(s(X)=\limsup_{t\to\infty}\log_N(1+X)\). For \(\delta>0\), equation (14) and the H4 moment and Gibbs implications give
\[
 \begin{array}{c|c}
 \text{hypothesis}&\text{rate supremum lower bound}\\ \hline
 s(R_5)\le5/2-\delta &
 \sup\mathfrak R_2\ \ge\ 8/3+(4/15)\min(\delta,\eta_5)\\
 s(R_7)\le4-\delta &
 \sup\mathfrak R_2\ \ge\ 8/3+(4/21)\min(\delta,\eta_7)\\
 s(\sup_v R_{5,v})\le5/2-\delta &
 \sup\mathfrak R_{\rm all}\ \ge\ 8/3+(4/15)\min(\delta,1/32).
 \end{array}                                                                  \tag{15}
\]
The unconditional rate bounds from the checked inputs are \(\sup\mathfrak R_2\ge171/67\) (F3) and \(\sup\mathfrak R_{\rm all}\ge28/11\) (G1, S4al).

*Proof.* In the three implications substitute the gaps of (14); \(\eta_5<1/5,\ \eta_7<4/7,\ 1/32<1/2\). The moment gains divided by the moment orders \(10,14,10\) are the respective cap-exponent gains at \(3/8\). The rate gains are these quotients times \(8/3\), by the prefix split and truncated Gibbs sum. \(\square\)

[OPEN] For the integral shell and the sets in (14),
\[
 \big[s(R_5)<5/2\quad\lor\quad s(R_7)<4\big],\qquad s(\sup_v R_{5,v})<5/2 .
\]

[PROVED] For \(d=d_h\), \(1\le B\ll N\), the scalar optimization in the \(Q=1\) part of (9) satisfies
\[
 \sup_{\substack{m_j\in\mathbb Z_{\ge0},\ j\le\lceil B^2\rceil\\
                 \max m_j\le N^{1/4}B,\ \sum m_j\le N^{1/4}B^2}}
       \sum_j m_j^d\asymp N^{d/4}B^{d+1}.
\]
At \(B=N^{\theta_h}\) the right side equals \(N^{E_h^*}\). For the two-place body \(\mathcal K\) of widths \((R,R,Rr,Rr;R',R',R',R')\) in the frame of \(w\), left multiplication by \(\bar w\) preserves its volume divided by the covolume of its spinor lattice:
\[
 \frac{\operatorname{vol}_8(\bar w\mathcal K)}
      {\operatorname{covol}(\bar w E^2)}
 =\frac{\operatorname{vol}_8(\mathcal K)}{\operatorname{covol}(E^2)}
 \asymp (RR')^4 r^2\asymp N^{5/4}.
\]
Thus (3) with the scalar objective above exhausts its height range in (12), and the index in (2) alone gives no volume gain at larger height.

*Proof.* Bound the sum by \((\max m_j)^{d-1}\sum m_j\) and take \(\lfloor B\rfloor\) entries equal to \(\lfloor N^{1/4}B\rfloor\). The real determinant at each place is the fourth power of the stretching factor \(|w|\) there. Both numerator and denominator acquire the same factor \(|\mathcal N(\operatorname{nrd}w)|^2\). \(\square\)

[PROVED] The bounds \(\#\{(u,v)\in S^2:u-v=b\}\le1\) for \(b\ne0\), \(|hS|\ll_h N^{5/4}\), and the exclusion of all independent relations of height \(\le H_h\) do not imply either strict exponent for the additive energy of one set of size \(\asymp N^{3/8}\). More precisely, a single \(S\subset\mathbb Z_{>0}\) of that size can satisfy the two upper bounds and simultaneously
\[
 \#\left\{(u_i)\in S^{2h}:\ \sum e_i u_i=0,\
 \{a\in\mathbb Z^{2h}:\|a\|_\infty\le H_h,\ \sum a_i u_i=0\}\subseteq\mathbb Ze\right\}
 \gg_h N^{E_h^*},\qquad h=5,7 .                                              \tag{16}
\]
*Proof.* Set \(n=\lfloor N^{3/8}\rfloor,\ M=\lfloor N^{5/4}\rfloor\). Select a uniform \(2n\)-subset of \([M,2M)\cap\mathbb Z\). The expected number of nontrivial collisions of unordered pair sums, allowing repeated summands, is \(O(n^4/M+n^3/M)=o(n)\): four distinct entries have \(O(M^3)\) configurations and three distinct entries have \(O(M^2)\). Choose such a set with \(o(n)\) collisions and delete one point per collision. Keep \(n\) points. Nonzero ordered differences have multiplicity at most one by the pair-sum property. All \(h\)-sums occupy \(O_h(M)\) integers.

Put \(f(x)=\sum_{u\in S}\exp(2\pi iux)\) on the probability torus and \(J=\int|f|^{2h}\). Orthogonality and Cauchy give \(J\gg_h n^{2h}/M\). For a second coefficient vector \(a\), subtract \(a_1 e\), leaving \(O_h(H_h^{2h-1})\) choices. Put \(b_i=e_i a_i\) for the shifted vector. Its simultaneous count is bounded by \(\iint\prod_i|f(x+b_i y)|\,dx\,dy\). The \(b_i\) are not all equal, and multiplicity \(2h-1\) is impossible in a solution since every \(u_i\ne0\). A repeated slope of multiplicity \(2\le m\le2h-2\) gives an upper bound \(\int |f|^m\int|f|^{2h-m}\), by Hölder on the other factors and product Haar measure for any two distinct slopes. With no repeat, pair the factors and use Hölder to get \((\int|f|^h)^2\). Interpolation between powers 2 and \(2h\), using \(\int|f|^2=n\), bounds both by \(J^{(h-2)/(h-1)}n^{h/(h-1)}\). The excluded fraction is
\[
 \ll_h \left(\frac{M H_h^{(2h-1)(h-1)}}{n^h}\right)^{1/(h-1)}
 \ll_h
 \begin{cases}
 N^{-7/64},& h=5,\\
 N^{-5/48},& h=7 .
 \end{cases}
\]
Repeated slots themselves give an excluded relation. The remaining count is \(\gg_h n^{2h}/M\), proving (16). \(\square\)
