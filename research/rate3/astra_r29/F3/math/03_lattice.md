[PROVED] Let \(K=\mathbb Q(\sqrt2)\), \(O=\mathbb Z[\sqrt2]\), \(N=2^t\), \(R\asymp R'\asymp N^{1/4}\), \(e=N^{-2/5}\), \(B=eN^\eta\), \(0<\eta\le1/5\). For a unit quaternion \(q\) use the first-place orthonormal frame \(q,q\mathbf k,q\mathbf i,q\mathbf j\). Write \(n'\) for the second real embedding of \(n\in O^4\). Define
\[
 T_q n=\big(RB^2\langle n,q\rangle,RB\langle n,q\mathbf k\rangle,
          Re\langle n,q\mathbf i\rangle,Re\langle n,q\mathbf j\rangle,R'n'\big)
          \in\mathbb R^8 ,
 \qquad
 \lambda_i(q)=\min\{L:\dim_K\langle n:\|T_qn\|_2\le L\rangle_K\ge i\}.
\]
With respect to Haar probability \(dq\) on \(S^3\), outside a set of measure \(O((\log N)^{-15})\),
\[
 N^{3\eta/8}(\log N)^{-2}\le\lambda_1(q)\le\lambda_4(q)
       \ll N^{3\eta/8}(\log N)^6 .
 \tag{1}
\]
In the decreasing ordering \(t_i=2\log_N\lambda_{5-i}\), \(\sup_q(t_3+t_4)=3\eta/2+o(1)\). For the doubled fixed-norm numerators in a length-\(O(B)\) phase packet over a radius-\(e\) Hopf cap, full affine rank and E5 give the two-coordinate counting exponent \(t_3+t_4+o(1)\).

*Proof.* Set \(L=N^{3\eta/8}(\log N)^{-2}\) and
\[
 A=L/(RB^2),\quad C=L/(Re),\quad D=L/(RB),\quad Q=L/R',\qquad A\ge C\ge D .
\]
A nonzero \(n\) with \(\|T_q n\|_2\le L\) satisfies \(\|n'\|\le Q\), \(\|n\|\le2A\), \(\|n\|Q\ge1\), by the integral norm of a nonzero coordinate. In a shell \(P\le\|n\|<2P\) with these bounds there are \(O((PQ)^4)\) candidates. Indeed, two distinct elements of \(O\) with conjugates bounded by \(Q\) have first-place separation at least \(1/(2Q)\).

For fixed \(n\) in the shell, \(q^{-1}n/\|n\|\) is uniform on \(S^3\). The probability that its three coordinates along \(\mathbf i,\mathbf j,\mathbf k\) satisfy the required bounds is
\[
 \ll \min(1,C/P)^2\min(1,D/P).
\]
Retain the bounds smaller than \(1/10\). Some complementary coordinate then has absolute value at least \(1/3\). The sphere patches defined by such a signed coordinate are graphs with bounded Jacobian, so surface measure projects with bounded density onto the retained coordinates. Discarding the other bounds costs a constant factor. Summing the expectations over \(O(1+\log N)\) dyadic shells gives
\[
 \int\#\{n\in O^4\setminus\{0\}:\|T_qn\|_2\le L\}\,dq
 \ll(1+\log N)Q^4 A C^2D
 = (1+\log N)O\!\left(\frac{L^8}{(RR')^4 B^3e^2}\right)
 \ll (\log N)^{-15}.
\]

The real lattice \(T_q O^4\) has covolume \((2\sqrt2)^4(RR')^4 B^3e^2\asymp N^{3\eta}\). Choose successively shortest vectors outside the real span of their predecessors, of lengths \(b_1\le\cdots\le b_8\). In orthonormal coordinates along their flag, divide coordinate \(j\) by \(b_j\). A vector with last nonzero coordinate \(j\) had norm at least \(b_j\), hence has new norm at least one. The new lattice quotient contains an injectively projected ball of radius \(1/2\), so \(\prod b_j\ll N^{3\eta}\). Any \(2i-1\) real independent lattice vectors have \(K\)-rank at least \(i\), whence
\[
 \prod_{i=1}^4\lambda_i^2\le\prod_{i=1}^4 b_{2i-1}^2\le\prod_{j=1}^8b_j\ll N^{3\eta}.
\]
This proves (1). For any frame, \(\lambda_1\lambda_2\ll N^{3\eta/4}\). For a packet of full affine rank, the integral pairings with packet differences give \(\lambda_1\gg1\). The first-place difference widths are \(O(RB^2,RB,Re,Re)\), the second-place width is \(O(R')\), and some pairing of each nonzero form has nonzero integral norm. Thus the two shortest independent forms have \(O((1+\lambda_1^2)(1+\lambda_2^2))\) joint values by the same norm spacing. Each joint fibre is a plane, to which E5 applies. On the frames in (1), \(t_3+t_4=3\eta/2+O(\log\log N/\log N)\), independently of the packet occupancy. \(\square\)

[PROVED] Let \(Z_J\subset O^4\) be the doubled signed fixed-norm numerators in a critical Hopf cap and a phase packet of length \(O(B)\) with midpoint frame \(q,q\mathbf k,q\mathbf i,q\mathbf j\), radii \(R,R'\), and \(0<\eta<2/5\). For \(0\ne n\in O^4\) put
\[
 h=\|n\|\,\|n'\|,\qquad
 u=|\langle n,q\mathbf k\rangle|/\|n\|,\qquad
 v=\|P_{\langle q\mathbf i,q\mathbf j\rangle}n\|/\|n\|.
\]
Then
\[
 hN^{1/2}(B^2+uB+ve)=o(1)
 \quad\Longrightarrow\quad
 Z_J\subseteq\{z:n\cdot z=c\}\quad(c\in O).
 \tag{2}
\]
For \(q\parallel n\), \(h\ll N^y\), (2) holds whenever \(\eta<3/20-y/2\). In particular a fixed integral radial direction gives one hyperplane throughout \(1/20<\eta<3/20\). For fixed height, the endpoint \(3/20\) is sharp for exclusion of nonzero scalars by the two width exponents in (2).

*Proof.* The transverse unit coordinates are \(O(e)\). The core projection has length \(1+O(e^2)\) and phase within \(O(B)\) of the midpoint. Its radial and tangential coordinates vary by \(O(B^2)\) and \(O(B)\). Thus for all \(z,\tilde z\in Z_J\),
\[
 |N_{K/\mathbb Q}(n\cdot(z-\tilde z))|
 \ll hRR'(B^2+uB+ve).
\]
An integer of absolute value below one vanishes, proving (2). For \(u=v=0\) the exponent is \(y-3/10+2\eta\). At \(\eta=3/20\) the widths for a fixed radial coordinate are \(RB^2\asymp N^{-1/4}\) and \(R'\asymp N^{1/4}\). With \(k=\lfloor\log_{1+\sqrt2}N^{1/4}\rfloor\), the units \(d=(1+\sqrt2)^{-k}\) satisfy
\[
 |d|\asymp N^{-1/4},\qquad |d'|\asymp N^{1/4},\qquad |N_{K/\mathbb Q}d|=1 .
\]
\(\square\)
