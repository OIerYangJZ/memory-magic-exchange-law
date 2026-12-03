[PROVED] In the state selection of \(01\), let \(\mathcal A_h\) count the tuples of \(02\) at \(v=k\) with pairwise distinct states. Write \(p=p(W)\). For its chosen primitive \(w=(a,b)\), put
\[
 \alpha_i+\mathbf i\beta_i=\bar w z_i,\qquad
 \mathfrak a=(\beta_1,\ldots,\beta_{2h})E,\qquad q(\mathbf z)=|E/\mathfrak a|.
\]
Here \(\beta_i=0\) is equivalent to \(p(z_i)=p\), so at most one \(\beta_i\) is zero. Right multiplication of the primitive representative by a unit preserves \(\mathfrak a\). For \(1\le B\ll N\), \(1\le Q\ll N^{1/4}B\), let \(S_h(B,Q)\) be the count restricted to \(B/2<H(p)\le B\), \(q(\mathbf z)\ge Q\). With
\[
 d_h=2h-3,\qquad T=1+N^{1/4}B/Q,\qquad A_0=N^{1/8},\qquad U=N^{1/4}B^2 ,
\]
one has
\[
 S_h(B,Q)\ll N^{o(1)} U T^{d_h-1}
 \left[1+\min\!\left\{T,\ B^{1/6}\min\{1,(A_0/T)^{1/3}\}\right\}\right].       \tag{9}
\]
The height and ideal norm of every tuple are \(\ll N\) and \(\ll N^{1/4}H(p)\), respectively.

*Proof.* Since \(W\) has integral quaternion coordinates, \(\operatorname{nrd} W\) clears \(p(W)\). Its two-place norm is \(O((RR')^2)=O(N)\). For a nonzero \(\beta_i\), \(q(\mathbf z)\mid |N_{L/\mathbb Q}\beta_i|\ll N^{1/4}B\) by the disks of \(01\). On replacing \(w\) by \(w\epsilon\), \(\beta_i\) is multiplied by \(\epsilon\). Moreover
\[
 \sum_{i\le h}\beta_i=\sum_{i>h}\beta_i=0,\qquad
 \sum_{i\le h}\alpha_i=\sum_{i>h}\alpha_i,                                \tag{10}
\]
because \(W\in wL\). A specified \(\beta_i\) determines at most \(N^{o(1)}\) rows by (2) and the divisor estimate.

Let \(\lambda\) be the largest projective distance between two slots in the same half, and set \(x=\max(1,\lambda/r)\). Group \(x\) dyadically. If \(\lambda\ge C_5r\), use a maximizing same-half pair and put \(S=z_i+z_j\), \(a_*=|z_i-z_j|/R,\ b_*=|S|/R\). Then \(\min(a_*,b_*)=\lambda\), \(a_*b_*\gg\lambda\). Otherwise use a pair with \(b_*\gg1\). Such a pair exists in either half, since \(W\) is the sum of all its pair sums divided by \(h-1\) and \(|W|\ge hR/2\).

Fix the pair indices. Choose all \(h-2\) other slots of its half and \(h-1\) of the opposite half. Among these \(d_h\) free slots choose a nonzero \(\beta\) first. The number of choices of \((p,z)\) for this slot is \(\ll N^{o(1)}U\) by (3). The principal ideal of its \(\beta\) has \(N^{o(1)}\) possible ideal divisors, including \(\mathfrak a\). For fixed \(\mathfrak a\), (4) bounds the number of choices for any additional free slot by \(N^{o(1)}T\). Each free slot also costs \(O(N^{o(1)} A_0 x)\) by (5): when \(\lambda\) is small, each half is within \(O(\lambda)\) of its first slot modulo sign. Its sum \(W\) is at distance \(O(hR\lambda)\) from the line through this slot. Since \(|W|\ge hR/2\), both projective clusters lie in the \(O(\lambda+r)\)-ball about the chosen row. For \(\lambda\gg1\) an interval of bounded length suffices.

By (10) the missing row in the opposite half costs \(N^{o(1)}\). This fixes \(W\) and \(S\). Suppose first that \(p(S)\ne p\). For distinct rational sphere points \(p_1,p_2\),
\[
 |p_1-p_2|\gg(H(p_1)H(p_2))^{-1/2}.                                       \tag{11}
\]
Indeed, for minimizing denominators \(d_1,d_2\), the nonzero integer norm of \(d_1d_2(1-p_1\cdot p_2)\) and \(|1-p_1'\cdot p_2'|\le2\) give (11). For the primitive normal \(s\) on \(KS\), \(H(p(S))\le |\mathcal N(\operatorname{nrd}s)|=h_S^2\). Also \(|p(S)-p|\ll r/b_*\) by the projection identity. Thus \(h_S\gg b_* /(r\sqrt B)\). At \(\lambda\ge C_5r\), equation (6) bounds the pair count by
\[
 N^{o(1)}[1+B^{1/6}x^{-1/3}].
\]
At \(\lambda<C_5r\) the two signs of the pair section in (6) have diameter \(O(Rr)\): for \(a_*\gg r\) use the axis calculation in (6), and otherwise the whole section has radius \(O(Rr)\). F2 on three-volume \(O((Rr)^3)\) gives \(N^{o(1)}[1+N^{1/8}h_S^{-1/3}]\ll N^{o(1)}(1+B^{1/6})\). In either case (4) also bounds the pair count by \(N^{o(1)}T\) since choosing one row fixes the other. With \(m_0=d_h-1\ge1\),
\[
 \min(T,A_0x)^{m_0}x^{-1/3}
 \le T^{m_0}\min\{1,(A_0/T)^{1/3}\}\qquad(x\ge1).
\]
This proves (9) on this part.

If \(p(S)=p\), the \(h-2\) slots outside the pair on its side have \(\beta\)-sum zero. Choose just \(h-3\) of them and \(h-1\) slots of the opposite half. These \(d_h-1\) slots include a nonzero \(\beta\). Each omitted singleton costs \(N^{o(1)}\) by (10), and one final pair member costs \(N^{o(1)}T\), fixing the other. The bound here is \(N^{o(1)}U T^{d_h-1}\). Sum over the bounded choices of slots and logarithmically many scales. \(\square\)

[PROVED] With the notation of H4, 04–05, let \((F_5,H_5)=(F_=,N^{1/192})\), \((F_7,H_7)=(F_1,N^{1/104})\), and write \(P_h=\mathcal P_h^\circ(F_h,H_h)\). Thus the tuple obeys (10), the word-sum and cap conditions of \(02\), \(H(p(W))>N^{1/16}\), and
\[
 \{a\in\mathbb Z^{2h}:\sum a_i z_i=0,\ \|a\|_\infty\le H_h\}\subseteq\mathbb Ze .
\]
The forbidden pairs are equal states for \(h=5\), and pairs with \(|q_i-q_j|\le4r\) or \(|p(z_i)'-p(z_j)'|\le4r\) for \(h=7\). Put
\[
 (E_5^*,E_7^*)=(5/2,4),\qquad (\theta_5,\theta_7)=(3/32,5/48),\qquad
 (s_5,s_7)=(1/28,7/44).
\]
For fixed \(0<\varepsilon<1/40\), each \(P_h\) satisfies
\[
 \begin{split}
 P_h[H(p(W))\le N^{\theta_h-\varepsilon}]
    &\ll N^{E_h^*-(2h-2)\varepsilon+o(1)},\\
 P_h[q(\mathbf z)\ge H(p(W))N^{1/4-s_h+\varepsilon}]
    &\ll N^{E_h^*-(2h-3)\varepsilon+o(1)} .                               \tag{12}
 \end{split}
\]
*Proof.* Both are subsets of the count in (9). For \(Q=1\), \(B^{1/6}(A_0/T)^{1/3}\ll N^{-1/24}B^{-1/6}\). Thus (9) gives \(N^{d_h/4+o(1)}B^{d_h+1}\), where \(d_h/4+(d_h+1)\theta_h=E_h^*\). For the second assertion take \(Q\asymp BN^{1/4-s_h+\varepsilon}\) with the lower comparison constant \(1/2\), so \(T\ll N^{s_h-\varepsilon}\). Use the \(T\) entry of the minimum in (9) and \(B\ll N\). The exponent is \(9/4+d_h(s_h-\varepsilon)=E_h^*-d_h\varepsilon\). Sum over dyadic heights. \(\square\)

[PROVED] Outside the sector of (8), at \(v=k\), two final slots \(i\le h<j\) can be chosen so that the following test has \(\Delta\ne0\). Fix \(p,w\) and all slots except those two. In each half fix \(\beta_i,\beta_j\) by (10). Put \(l=\alpha_j-\alpha_i\) as determined by the other \(\alpha\)'s, \(t_f=dm-|\beta_f|^2\), \(c_1=t_j-t_i-|l|^2\). The possible completions in \(E^2\) with norm \(m\) and sums (10), for \(l\ne0\), are given exactly by
\[
 \begin{gathered}
 v_0\in K,\quad v_0^2=\Delta=4t_i|l|^2-c_1^2,\qquad
 \alpha_i=(c_1+k v_0)/(2\bar l),\quad \alpha_j=\alpha_i+l,\\
 \alpha_f\in E,\quad \alpha_f\equiv c\beta_f\pmod{dE}\quad(f=i,j),         \tag{13}
 \end{gathered}
\]
where \(c\) is from (2). Restricting the reconstructed rows by the selected shell, cap, witness and forbidden-relation conditions gives the completions for \(P_h\).

*Proof.* All longitudinal components have magnitudes \(R\sqrt d(1+O(r^2))\) and all transverse components have magnitudes \(O(R\sqrt d\,r)\). If every opposite-half pair of longitudinal components is real-collinear, all are on one real line. The projective rows then belong to one \(O(r)\)-ball, an instance of (8) with a sufficiently large fixed radius constant. Otherwise choose a noncollinear pair. The norm differences give \(2\operatorname{Re}(\alpha_i\bar l)=c_1\) and \(4\operatorname{Im}(\alpha_i\bar l)^2=\Delta\ne0\). Conversely (13) gives both norms, and (2) gives both integral spinors. \(\square\)
