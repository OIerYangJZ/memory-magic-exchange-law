[PROVED] Let \(S\) consist of \(n>0\) nonzero points of a free abelian group of finite rank. Write \(J_h\) for the number of ordered solutions of \(\sum_{i=1}^{2h}e_i u_i=0\) in \(S\), where \(e_i=1\) for \(i\le h\) and \(e_i=-1\) otherwise, \(h\ge2\). For \(H\ge1\), let \(B_h(H)\) count solutions satisfying also \(\sum_i a_i u_i=0\) for some \(a\in\mathbb Z^{2h}\setminus\mathbb Q e\), \(\|a\|_\infty\le H\). Then
\[
 B_h(H)\ll_h H^{2h-1}J_h\left(\frac{n^h}{J_h}\right)^{1/(h-1)} .
 \tag{1}
\]
*Proof.* Subtract \(a_1e\) from \(a\). This leaves \(O_h(H^{2h-1})\) choices. On the dual torus with Haar probability put \(f(x)=\sum_{u\in S}\exp(2\pi i\langle u,x\rangle)\), so \(\int|f|^{2h}=J_h,\ \int|f|^2=n\). By orthogonality the solution count for fixed \(a\) is at most
\[
 \iint \prod_{i=1}^{2h}|f(x+b_i y)|\,dx\,dy,\qquad b_i=e_i a_i.
\]
For \(b\ne b'\), the map \((x,y)\mapsto(x+by,x+b'y)\) is a surjective homomorphism of tori, hence its pushforward is product Haar measure. If a slope occurs \(2h-1\) times, subtracting its multiple of the first relation gives a nonzero integer times a single \(u_i\) equal to zero, impossible. All slopes equal would give \(a\in\mathbb Q e\).

If a slope \(b\) has multiplicity \(2\le m\le2h-2\), apply Hölder to the \(2h-m\) remaining factors, distributing the factor \(|f(x+by)|^m\) equally. The integral is at most \(\int|f|^m\int|f|^{2h-m}\) by the two-slope identity. If all slopes are distinct, group the factors into \(h\) pairs. Hölder and the same identity give \((\int|f|^h)^2\). For \(2\le j\le2h-2\),
\[
 \int|f|^j\int|f|^{2h-j}
 \le J_h^{(h-2)/(h-1)} n^{h/(h-1)}
\]
by interpolation between powers \(2\) and \(2h\). Sum over \(a\). \(\square\)

[PROVED] Impose in the definition of \(\mathcal A_h(F)\) in \(03\) the additional condition
\[
  \{a\in\mathbb Z^{2h}:\|a\|_\infty\le H,\ \sum_i a_i u_i=0\}
       \subseteq \mathbb Z e .
\]
Denote the resulting count by \(\mathcal P_h(F,H)\). For fixed \(\eta\ge0,\ H=N^\eta\), \(r=N^{-3/8}\),
\[
\begin{split}
 M_{10}&\ll N^{13/4+(288/5)\eta+o(1)}+
                   N^{5/4}\mathcal P_5(F_=,H),\\
 M_{14}&\ll N^{5/4+12\max\{2/7,\ (5/4+78\eta)/7\}+o(1)}+
                   N^{5/4}\mathcal P_7(F_1,H).
\end{split} \tag{2}
\]
In particular,
\[
\begin{array}{c|c|c|c}
 k & H & \text{upper bound sufficient for the indicated moment gain}
    & \text{implied upper exponent for } M_k\\ \hline
10 & N^{1/192} & \mathcal P_5(F_=,H)\le N^{5/2-\delta+o(1)}
    &15/4-\min(\delta,1/5)\\
14 & N^{1/104} & \mathcal P_7(F_1,H)\le N^{4-\delta+o(1)}
    &21/4-\min(\delta,4/7)
\end{array}\qquad(\delta>0).
\tag{3}
\]
*Proof.* For a cap-arc piece \(S\) of \(03\), \(Q=C_h N^{5/4}\ge|hS|\), so \(J_h\ge n^{2h}/Q\). By (1), the fraction carrying a second relation is \(O_h((Q H^{(2h-1)(h-1)}/n^h)^{1/(h-1)})\). The forbidden pairs of maximum degree \(d\) cost a fraction \(O_h((Qd^{h-1}/n^h)^{1/(h-1)})\) by \(03\,(2)\). For \(n\) exceeding a sufficiently large constant times
\[
 \left(Q\max\{d^{h-1},H^{(2h-1)(h-1)}\}\right)^{1/h}
\]
at least half the additive tuples survive. Count these by the sums \(W\) of \(03\,(3)\), with bounded reuse. Below this threshold use \(M_2\ll N^{5/4+o(1)}\). For \(h=5\) one has \(d=1\), and for \(h=7\), \(d\le N^{1/8+o(1)}\). Substitution gives (2) and (3). \(\square\)

[PROVED] For all \(2h\) selected shell rows \(u_i\) of one cap, \(2h>9\), with \(\sum_i e_i u_i=0\), there exists a second integral relation \(a\notin\mathbb Q e\) with
\[
 0<\|a\|_\infty\ll_h N^{5/[4(2h-9)]}.
 \tag{4}
\]
At order \(14\), the exponents \(1/104\) in (3) and \(1/4\) in (4) leave the interval \((1/104,1/4+o(1)]\) for the exponent of the least independent relation on the surviving tuples.

*Proof.* The image of \(b\mapsto\sum_i b_i u_i\), \(b\in\{0,\ldots,L\}^{2h}\), has size at most \(C_h L^8N^{5/4}\) by the same two-place parallelepiped count as in \(03\,(1)\), with every width multiplied by \(L\). A fibre with all differences in \(\mathbb Q e\) has at most \(L+1\) elements by its first coordinate. Choose \(L\) a sufficiently large constant times \(N^{5/[4(2h-9)]}\), rounded up. Then \((L+1)^{2h}>C_h L^8N^{5/4}(L+1)\), so some fibre gives the required difference. \(\square\)

[PROVED] For \(h\ge5\), at \(n=N^{3/8+o(1)}\) the height up to which (1) and \(J_h\ge n^{2h}/(C_hN^{5/4})\) alone certify a power-saving exceptional fraction has supremum exponent
\[
 \eta_{\rm exc}(h)=\frac{3h-10}{8(2h-1)(h-1)}
 <\frac{5}{4(2h-9)}=\eta_{\rm box}(h),\qquad
 \lim_{h\to\infty}\frac{\eta_{\rm exc}(h)}{\eta_{\rm box}(h)}
 =\frac3{10}.
\]
Consequently the comparison of these two exponents with (4) gives no contradiction at \(3/8\) for any \(h\ge5\).

*Proof.* Substitution in (1) gives a negative relative exponent precisely for \((2h-1)(h-1)\eta<3h/8-5/4\). Cross multiplication gives \(10(2h-1)(h-1)-(3h-10)(2h-9)=14h^2+17h-80>0\). \(\square\)

[PROVED] Put \(A=\mathbb Z[\sqrt2]\), \(K=\mathbb Q(\sqrt2)\), \(\mathcal N=\mathrm N_{K/\mathbb Q}\), and
\[
 H(p)=\min\{|\mathcal N b|:0\ne b\in A,\ bp\in A^3\},\qquad p\in S^2(K).
\]
For \(D>0,\ \theta\ge0\) fixed, let \(\mathcal L_\theta(D)\) consist of the net caps of radius \(r=N^{-3/8}\) with centres at distance \(\le Dr\) from some \(p\in S^2(K)\) of \(H(p)\le N^\theta\). For fixed \(k\ge1\),
\[
 \sum_{c\in\mathcal L_\theta(D)}n_c^k
       \le N^{k/4+(k+2)\theta+o(1)}. \tag{L}
\]
In \(02\,(5)\) the two equivalences hold upon restricting \(T_7\) to \(c\notin\mathcal L_{1/12}(2)\). In (2) and (3) of this file the conclusions at \(h=5,\eta=1/192\) and \(h=7,\eta=1/104\) hold upon restricting \(\mathcal P_h\) to \(H(p(W))>N^{1/16}\).

*Proof.* Write \(p=B/b,\ B\cdot B=b^2\) with \(B\in A^3\). Multiplication by units arranges \(|b|,|b'|\ll N^{\theta/2}\), so there are \(O(N^\theta)\) possible nonzero \(b\), by lattice counting in a square. Both-place sizes of \(B_3\) obey the same bounds. At each \(B_3\), the binary norm equation \(B_1^2+B_2^2=b^2-B_3^2\) gives \(N^{o(1)}\) possibilities by the ideal count of \(02\,(2)\), also for zero right side. Thus \(O(N^{2\theta+o(1)})\) directions suffice, each meeting \(O_D(1)\) net centres.

For \(y\in c\), \(X=(\sqrt2)^t y\in A^3,\ |X|=|X'|=\sqrt N\). The latitude defect \(w=(\sqrt2)^t b-B\cdot X\in A\) satisfies \(|w|\ll_D\sqrt N |b|r^2\), \(|w'|\le2\sqrt N |b'|\). Nonzero integral differences have norm of absolute value at least one, so the number of defects is \(O_D(1+N|\mathcal N b|r^2)\). At fixed defect \(X\) lies in a plane on its sphere. Adjoining a zero fourth coordinate, the binary quadratic norm argument of E5 bounds the fibre by \(N^{o(1)}\) uniformly (if it spans a plane, use differences of its integral rows). This proves (L). At \(k=7,\theta=1/12\) its exponent is \(5/2\). In the arc-piece count giving (2), the centre is within \(2r\) of \(p(W)\) for every witness sum \(W\). First discard \(\mathcal L_{1/16}(2)\) using (L), at costs \(N^{13/4+o(1)}\) and \(N^{9/2+o(1)}\) for \(k=10,14\), respectively. The remaining witnesses have the indicated height. \(\square\)

[PROVED] For any witness sum \(W\) of \(03\,(3)\), set \(D_W=\operatorname{nrd}W\), \(L=K(\mathbf k)\), and write the two \(L\)-coordinates of \(\xi_i=\overline W u_i\) as \(\xi_i=\alpha_i+\beta_i\mathbf i\). With \(\mathcal O\) the quaternion order of the signed shell,
\[
\begin{gathered}
 \xi_i\in \overline W\mathcal O,\qquad
 [\mathcal O:\overline W\mathcal O]=|\mathcal N D_W|^2,\qquad
 H(p(W))\le16|\mathcal N D_W|,\\
 \alpha_i\overline{\alpha_i}+\beta_i\overline{\beta_i}=D_W n_t,\qquad
 |\beta_i|\le2r\sqrt{D_W n_t},\\
 \sum_{i\le h}\alpha_i=\sum_{i>h}\alpha_i=D_W,\qquad
 \sum_{i\le h}\beta_i=\sum_{i>h}\beta_i=0,\qquad
 \sum_i a_i\xi_i=0\ \Longleftrightarrow\ \sum_i a_i u_i=0\quad(a_i\in\mathbb Z).
\end{gathered} \tag{I}
\]
In the restricted sums after (L), \([\mathcal O:\overline W\mathcal O]>N^{1/8}/256\).

*Proof.* \(W\) is a sum of order elements, \(|W|\ge hR/2>0\). Left multiplication by \(\overline W\) on the order has real determinant \(D_W^2\) at the first place and \((D_W')^2\) at the second, by the quaternion norm identity. Since \(2W\in A^4\), \(4D_W\) clears the coordinates of \(p(W)\). Conjugation by \(W/|W|\) sends \(p(\xi_i)\) to \(p(u_i)\) and \(\mathbf k\) to \(p(W)\); the chord identity gives \(2|\beta_i|/\sqrt{D_W n_t}\le4r\). Multiply both sum equalities by \(\overline W\) on the left and use invertibility. \(\square\)
