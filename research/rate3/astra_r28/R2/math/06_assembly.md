[PROVED] For \(a=2/5,\ e=N^{-a},\ m=\lceil N^{1/3}\rceil\), let \(n_I\) and \(n_J\) be the signed common-interval and packet counts, \(A_x=\sum_I n_I\), \(C_t(r)=\sup_x\#(D_t\cap B(x,r))\). With \(M_t=2(12N-6)e^2\) and \(P_t(x)\) of D0.4,
\[
 \begin{split}
 C_t(e)&\le N^{31/80+o(1)},\\
 \sup_x\sum_I n_I^2&\le N^{53/120+o(1)},\\
 \sup_x\left(P_t(x)-\frac{2M_tA_x-M_t^2}{m}\right)&\le N^{53/120+o(1)} .
 \end{split} \tag{T1}
\]

*Proof.* Fix \(d,\ 0<\eta<\eta_d\). Each \(I\) has \(\asymp N^{1/15}\) equal cells. Divide these into \(\asymp N^{1/15-\eta}\) groups of consecutive cells with group sizes differing by at most one, using \(\eta_d<1/20<1/15\). There are \(O(N^{a-\eta})\) packets. By (P3) and \((\sum_{i=0}^d b_i)^p\le(d+1)^{p-1}\sum b_i^p\) for \(b_i\ge0\), (S1) gives, for \(p=1,2\),
\[
 \sum_J n_J^p\ll_d N^{a-\eta+3p\eta/4+o(1)} .
\]
Thus \(\#(D_t\cap B(x,e))=A_x/8\le N^{a-\eta/4+o(1)}\) by the four Clifford lifts and two signs of D0.4. Cauchy–Schwarz gives
\[
 \sum_I n_I^2\le \max_I\#\{J\subset I\}\sum_J n_J^2
       \le N^{\,2a-1/3-\eta/2+o(1)} .
\]
Take the limsup in \(t\) of each uniform log exponent for fixed \(d,\eta\), then take \(\sup_d\eta_d=1/20\). This gives \(a-1/80=31/80,\ 2a-1/3-1/40=53/120\). Since \(P_t\le\sum_I n_I^2\), \(M_t A_x\ge0\) and \(M_t^2/m\ll N^{2/5-1/3}=N^{1/15}\), the centered bound follows on all cap centres. \(\square\)

[PROVED] The combination of (P1)–(P2), (A1)–(A4), (G2) and (S1) already gives
\[
 \sup_x\sum_I n_I^2\le N^{67/150+o(1)} .
 \tag{T2}
\]

*Proof.* Apply (A4) at cost \(N^{4\eta/5+o(1)}\) per packet on components of degree \(\ge6\) and (G2) at cost \(N^{3\eta/4+o(1)}\) on quartics. The nonhyperplane square contribution is \(\le N^{a-\eta+8\eta/5+o(1)}\). The hyperplanes cost \(\le N^{a+\eta/2+o(1)}\). Multiplying by \(O(N^{a-\eta-1/3})\) gives exponent \(7/15-2\eta/5\). Its infimum is \(67/150\). With (T1) the improvement over \(67/150\) is \(1/200\), and \(d=14\), \(1/25<\eta<13/320\) give \(\eta/2>1/50\). On \(D_x(e)>N^{-21/100}\) the D0.4 centered-to-cap implication at \(67/150\) gives exponent \((1/3+67/150)/2=39/100\), and on the complement C1 gives \(NeD_x(e)\le N^{39/100}\). \(\square\)

[PROVED] With \(\mathfrak R_2\) the two-round exchange rates of D0.4,
\[
 (0,\alpha_0)\subseteq\mathfrak R_2,\qquad
 \alpha_0=\frac{81}{32}=\frac52+\frac1{32},\qquad
 \alpha_0-\frac{300}{119}=\frac{39}{3808}.
 \tag{T3}
\]

*Proof.* Let \(v=31/80,\ \alpha_0=1+(1-v)/a\).
On the three-regular tree a vertex of distance \(\le t\) and parity \(t\) admits a length-\(t\) walk by backtracking. Cutting at time \(t-j\) gives \(O(2^{t-j})\) possible lifted intermediate vertices, including their bounded Clifford frames. The remaining \(j\) steps give a rotated copy of the depth-\(j\) parity orbit. Thus \(C_t(r)\ll2^{t-j}C_j(r)\) for \(0\le j\le t\), in particular for \(j\equiv t\bmod2\). For \(r=c2^{-L}\), choose \(j\) largest of parity \(t\) with \(r\le2^{-aj}\), so \(j=L/a+O_c(1)\). Monotonicity in radius and (T1) yield
\[
 \log_2 C_t(r)\le
 \begin{cases}
 vt+o(t),&t\le j,\\
 t-(1-v)j+o(j),&t>j .
 \end{cases}
\]
For \(1\le\alpha<\alpha'<\alpha_0\) and \(t\le\alpha' L\), this is \(\le t/\alpha'+o(t)+O_c(1)\) since \(1/\alpha_0-v=49/6480>0\) in the first case, and
\(t(1-1/\alpha')\le(\alpha'-1)L<(1-v)L/a\) in the second. Here \(j\asymp t\) in the second range, and bounded \(t\) cost a constant.

In round one of two, conditional on the cut snapshot and future/tape, let \(U\) be the fixed remaining segment on a coordinate. On success \(WU\) is within projective distance \(2^{-L}\) of a grid \(z\)-rotation. Hence the inverse word \(W^{-1}\) sends the pole \(k\) within chordal distance \(c2^{-L}\) of \(UkU^{-1}\), by the unit quaternion formula and the triangle inequality. Inversion preserves minimal \(T\)-count (\(T^{-1}=S^{-1}T\)). Thus the alphabet of successful projective words through cost \(t\) is bounded by a constant times \(1+C_t(r)+C_{t-1}(r)\), including both parities, by D0.4, with \(C_{-1}=0\). Write \(K_0\) for the grid alphabet size, \(k_0=\log_2K_0\le L+O(1)\). For \(\lambda=1/\alpha,\ t_*=\lceil\alpha k_0\rceil\le\alpha'L\), the truncated Gibbs sum is bounded uniformly by
\[
 O(1)+O\left(\sum_{t\ge1}2^{-(1/\alpha-1/\alpha')t+o(t)}\right)=O_{\alpha,c}(1).
\]
On costs \(>t_*\) the coordinate information is at most \(k_0\le t_*/\alpha\). Equivalently on success count decoded letters by their least realizing cost. There are at most \(K_0=O(2^L)\) such letters, so their tail above \(\alpha' L\) costs \(O(2^{(1-\alpha'/\alpha)L})\). The untruncated cap sum satisfies
\[
 \sum_{t>\alpha' L} C_t(r)2^{-t/\alpha}=\infty\quad(\alpha\ge1,\ 0<r\le2)
\]
by \(C_t(r)\ge(12\cdot2^t-6)r^2/4\), integrating over centres.

Let \(b\) be the number of coordinates, \(S_{\rm mem}\) the snapshot entropy bound, \(\delta\) the failure bound. Given the other shares and tape \(Z\), the coordinate letters are independent and uniform on a translated product. Coordinate decoding and the binary error indicator give information at least \((1-\delta)k_0-h_2(\delta)\) per coordinate given \(Z\). The sum of the snapshot informations is at most \(S_{\rm mem}\) by conditional independence and the chain rule. Condition also on the snapshot. Since \(t_{\min}(W_j)\le t_j\), on success the supplied Gibbs inequality gives information \(\le \lambda \mathbb E[t_j\mid\mathrm{success},\mathrm{context}]+O_\alpha(1)\), and on failure the bound is \(k_0\). Averaging the binary error entropies by concavity gives
\[
 \bar T_{\rm pre}\ \ge\
 \alpha\left[(1-2\delta)b\log_2K_0-2b h_2(\delta)-S_{\rm mem}-O_\alpha(b)\right].
\]
Positive \(\alpha<1\) follow by monotonicity and \(\bar T_{\rm pre}\ge0\). \(\square\)

[PROVED] At \(\alpha=\alpha_0\), the additive term per coordinate in the Gibbs argument is \(o(L)\).

*Proof.* Use \(t_*=\lceil\alpha_0 k_0\rceil\le\alpha_0 L+O(1)\). The two depth bounds in (T3) give \(vt<t/\alpha_0\) for \(t>0\) in the first range and \(t-(1-v)j\le t/\alpha_0+O(1)\) in the second. The maximum of the uniform \(o(t)\) error for \(t\le t_*\) is \(o(L)\). Thus \(1+\log_2 Z_{1/\alpha_0}\le O(\log(2+L))+o(L)\). \(\square\)

[PROVED] For the two positive pole controls of D0.4a, \(8\mid t,\ 0<c<1\),
\[
 C_t^*(k,e)\gg_c\sqrt N/(t+3),\qquad
 \sum_F(a_F^*)^4\gg_c N^{4/5}(t+3)^{-4}. \tag{T4}
\]

*Proof.* In their fixed-source measures \(6(2N-1-\lambda)\sigma+6\lambda\omega_k\), with \(\omega_k\) uniform on the six axes, the pole atom equals \(\lambda=\sqrt N\) or \(1+3c\sqrt N/(t+3)\). For a positive lift \(\sum_F a_F^*\ge\lambda\) and \(\#F\asymp N^a\), so Hölder gives \(\sum_F(a_F^*)^4\ge\lambda^4/(\#F)^3\). \(\square\)

[PROVED] Define \(\tau_* =a-\limsup_{t\to\infty}\log_N C_t(N^{-a})\). Then
\[
 1/80\le\tau_*\le1/5,\qquad
 \tau<1/80\ \Longrightarrow\ C_t(N^{-a})\le N^{a-\tau}\quad(t\gg_\tau1).
 \tag{T5}
\]

*Proof.* Use (T1) for the lower bound and every strict saving. The probability area of a chordal cap of radius \(e\) is \(e^2/4\) by integrating \(d(\cos\theta)/2\), hence the mean cap count is \((12N-6)e^2/4\asymp N^{1/5}\). \(\square\)

[PROVED] \(C_1(2^{-2/5})\ge2>2^{31/80}\) and \(\sup_x\sum_I n_I(x)^2\ge128>2^{53/120}\) at \(t=1\).

*Proof.* A pole-axis \(T\) fixes \(k\) and its Clifford conjugate \(T_x\) sends \(k\) to a point at angle \(\pi/4\) from \(k\). The geodesic midpoint \(x\) has chordal distance \(2\sin(\pi/16)<\pi/8<1/2<2^{-2/5}\) from both. Thus \(A_x\ge16,\ m=2\), giving \(\sum_I n_I^2\ge16^2/2\). \(\square\)

[PROVED] In the phase occupancy inequalities (P3), (S1) and \(\sum_F a_F^4\le N^{a+o(1)}\), imposed simultaneously at \(0\le\eta\le1/20\), the optimal total-mass and common-interval square exponents are respectively \(31/80\) and \(53/120\).
\(\mathrm{(T6)}\)

*Proof.* The upper bounds follow by the summation in (T1). In the unit phase circle place \(M=\lfloor N^{31/80}\rfloor\) equally spaced unit masses and choose empty hyperplane lists. Every critical cell has at most one mass for large \(t\), hence the fourth sum is \(M\). Every interval of length \(O(N^{-a+\eta})\) has mass
\[
 O(1+MN^{-a+\eta})=O(1+N^{\eta-1/80})=O(N^{3\eta/4}),
\]
since \(\eta\le1/20\). Writing \(M=km+b,\ 0\le b<m\), exactly \(b\) common intervals contain \(k+1\) and the others \(k\) masses. Thus \(\sum_I n_I^2=M^2/m+b(1-b/m)=N^{53/120+o(1)}\). Replacing \(M\) by \(\lfloor(\log N)N^{31/80}\rfloor\) still obeys all exponent bounds with \(o(1)\), and exceeds both literal endpoint powers (also after dividing the total mass by eight). These configurations are measures on the phase circle. \(\square\)
