[PROVED] **L1.** Let \(R=\mathbb Z[\sqrt2]\), \(K=\mathbb Q(\sqrt2)\), \(z=k\in\operatorname{Im}\mathbb H\), \(s=(\sqrt2)^t\), \(N=2^t\). Use chord balls \(B_r(x)\) and the two real embeddings indexed by \(1,2\). For \(w\in\mathcal O\setminus K\), set \(v=\operatorname{Im}w\), \(n=\operatorname{nrd}w\), \(n_i=\sigma_i(n)\), \(v_i=\sigma_i(v)\), \(M=n_1 n_2\). If \(|R_wx-x|\le h\), then for every \(\eta>0\),
\[
 \#(D_t\cap B_r(x))
 \ll_\eta N^\eta
 \left[1+N\left(r^2|v_1||v_2|+h^2 n_1\frac{|v_2|}{|v_1|}\right)\right]
 \ll_\eta N^\eta[1+N(r^2\sqrt M+h^2M)] .
\]
Choose \(u=\pm v_1/|v_1|\) with \(u\cdot x\ge0\). The identity \(2|v_1\times x|=\sqrt{n_1}|R_wx-x|\) gives \(|u-x|\le h\sqrt{n_1}/(\sqrt2|v_1|)\). For \(p=X/s\in D_t\cap B_r(x)\), D1.1a gives \(X\in R^3\), \(|\sigma_1 X|=|\sigma_2 X|=s\). The value \(b=\pm 2v\cdot X\in R\) has first embedding in an interval of length
\[
 \ll s |v_1|\big(r^2+h^2 n_1/|v_1|^2\big)
\]
by \(1-u\cdot p=|u-p|^2/2\). The second embedding has absolute value at most \(2s|v_2|\). Two distinct values therefore have first embeddings separated by at least \(1/(4s|v_2|)\), by the nonzero integral norm of their difference. For each \(b\) the latitude \(u\cdot p\) is fixed. The exact-fibre bound (Theorem 1 of \(\texttt{astra\_longpair.md}\), source \(z\)) gives \(O_\eta(N^\eta)\) states on this latitude. Finally \(1/4\le |v_1||v_2|\le\sqrt M\) by taking a nonzero coordinate of \(2v\in R^3\) for the lower bound, and \(|v_i|\le\sqrt{n_i}\) for the upper bound. In particular \(n_1 |v_2|/|v_1|\le4M\).

[PROVED] **L2.** Fix \(5/2<\beta<3\), \(0<\theta<(3-\beta)/2\), and put
\[
 J=N^{1/\beta},\qquad r=1/J,\qquad L=J^\theta,\qquad
 \mathcal R=\{x\in S^2:\ |R_wx-x|>4r\quad
    (w\in\mathcal O\setminus K,\ N_{K/\mathbb Q}\operatorname{nrd}w\le4L^2)\}.
\]
Then
\[
 \sup_{x\notin\mathcal R}\#(D_t\cap B_r(x))
 \ll J^{\beta-2+2\theta+o(1)} .
\]
This follows from L1 with \(h=4r\), \(M\le4L^2\). The arithmetic input at \(\mathfrak P^t\) is the identity \(D_t=s^{-1}\{X\in R^3:X\cdot X=N\}\) and the uniform bound for its exact latitude fibres.

[PROVED] **L3.** On \(L^2(S^2,\sigma)^C\), write \(H_{\mathfrak a}\) for the unnormalized primitive spherical Hecke operator at an odd ideal \(\mathfrak a\), of distance \(v_{\mathfrak l}(\mathfrak a)\) at each prime. Write \(C\) for the rotational Clifford group. For \(\mathcal P=\{\mathfrak l\text{ prime}:L\le N\mathfrak l\le2L,\ \mathfrak l\nmid2\}\), put
\[
 p=|\mathcal P|,\quad d_{\mathfrak l}=1+N\mathfrak l,\quad
 b=\sum_{\mathfrak l\in\mathcal P}d_{\mathfrak l},\quad A=\sum_{\mathfrak l\in\mathcal P} H_{\mathfrak l}.
\]
Then
\[
 A\mathbf1=b\mathbf1,\qquad A^2=bI+R_A,\qquad
 R_A=\sum_{\mathfrak l\in\mathcal P}H_{\mathfrak l^2}
     +\sum_{\substack{\mathfrak l,\mathfrak q\in\mathcal P\\\mathfrak q\ne\mathfrak l}} H_{\mathfrak l\mathfrak q},
 \qquad R_A\mathbf1=(b^2-b)\mathbf1 .
\]
Indeed a length-two walk in the \((N\mathfrak l+1)\)-regular tree either returns by its first edge or reaches a vertex of distance two by a unique path. At distinct primes the correspondences multiply. Each summand of \(R_A\) is a positive sum of rotations and contains no central rotation: central elements have distance zero in every local tree. The prime ideal theorem gives \(p\asymp L/\log L\), \(b\asymp L^2/\log L\) as \(L\to\infty\).

For a totally positive generator \(m\) of \(\mathfrak a\), the rotation sum for \(H_{\mathfrak a}\) is \(48^{-1}\sum_w\pi(R_w)\), over the primitive integral numerators of reduced norm \(m\). Indeed the quaternion algebra is unramified at finite primes, and Eichler's mass formula gives
\[
 \sum_{[I]}[\mathcal O_l(I)^\times:R^\times]^{-1}
 =2^{-1}h_K |\zeta_K(-1)|=1/24
 =[\mathcal O^\times:R^\times]^{-1}.
\]
Here \(I\) ranges over right ideal classes, \(h_K=1\) by norm-Euclidean division, and \(\zeta_K(-1)=\zeta(-1)L(-1,\chi_8)=1/12\) by the quadratic Bernoulli formula. Hence there is one class. Primitive local right ideals of norm \(\mathfrak a\) specify precisely the vertices of these distances. Each has a generator of reduced norm \(m\) since all totally positive units of \(R\) are squares. Its generators of that norm are a coset of the 48 norm-one units. Conjugation gives self-adjointness. The multisets of rotations are bi-invariant under \(C\).

[PROVED] **L4.** Let \(m_s=s^2/4\) for \(0\le s\le2\), \(B_{y,s}=\Pi_C\mathbf1_{B_s(y)}\), \(P_0 f=(\int f\,d\sigma)\mathbf1\), and write \(A^\circ B=(I-P_0)AB\). Uniformly for \(x\in\mathcal R\) and \(J\to\infty\),
\[
 \begin{aligned}
 \|A^\circ B_{x,2r}\|_2^2
     &= b m_{2r}/24 - b^2m_{2r}^2,\\
 \|A^\circ B_{z,r}\|_2^2
     &= b m_r/6 + O(p^2m_r) - b^2m_r^2,\\
 c_x:=\frac{\|A^\circ B_{x,2r}\|_2\|A^\circ B_{z,r}\|_2}{b m_r}
     &=1/6+O(1/\log L+b r^2).
 \end{aligned}
\]
Indeed for any one of the primitive norm sums in L3,
\[
 \langle B_{y,s},H_{\mathfrak a}B_{y,s}\rangle
 =\frac1{48}\sum_w \sigma(B_s(y)\cap B_s(R_w y))
 \le \frac{m_s}{48}\#\{w\in X_m:|R_w y-y|\le2s\}
\]
by bi-invariance, with \(X_m=\{w\in\mathcal O:\operatorname{nrd}w=m\}\). For \(y=x\in\mathcal R,\ s=2r\) the primitive sums in \(R_A\) vanish and the 24 unit translates of the cap are disjoint. For \(y=z,\ s=r\), its Clifford orbit gives six disjoint caps of equal weight. For every norm in \(R_A\), \(N\mathfrak a\le4L^2\) and \(d_K(\mathfrak a)\le4\). The fixed-source estimate B2 in \(\texttt{count.md}\) bounds the full return count by \(48\) since \(8r\sqrt{4L^2}<1\) eventually. Sum the \(p^2\) terms, subtract \(b^2m_s^2\), and use \(m_{2r}=4m_r\), \(p^2/b\ll1/\log L\).

[PROVED] **L5.** Let \(S_t=Q_t(H_{\mathfrak P})\), \(q_t=2N-1\), \(A_{\mathfrak P}=H_{\mathfrak P}/\sqrt8\), \(Q_t(H_{\mathfrak P})=\sqrt N\,U_t(A_{\mathfrak P})\). For \(x\in\mathcal R\), set
\[
 u_x=\frac{A^\circ B_{x,2r}}{\|A^\circ B_{x,2r}\|_2},\qquad
 v_z=\frac{A^\circ B_{z,r}}{\|A^\circ B_{z,r}\|_2}.
\]
For all sufficiently large \(t\),
\[
 \frac{\#(D_t\cap B_r(x))}{6}
 \le q_t b m_{2r}
      +c_x\sqrt N\,\langle u_x,U_t(A_{\mathfrak P})v_z\rangle .
\]
Indeed the actual \(\mathfrak P^t\) parity-ball identity gives the nonnegative kernel
\[
 \langle B_{x,2r},S_t B_{z,r}\rangle
 =\frac1{24}\sum_{g\in\mathcal G_t}\sigma(B_{2r}(x)\cap B_r(gz))
 \ge \frac{m_r}{6}\#(D_t\cap B_r(x)).
\]
Commutation at distinct primes and L3 give
\[
 \langle AB_{x,2r},S_t AB_{z,r}\rangle
 = b\langle B_{x,2r},S_t B_{z,r}\rangle
   +\langle B_{x,2r},S_t R_A B_{z,r}\rangle ,
 \qquad \langle B_{x,2r},S_t R_A B_{z,r}\rangle\ge0 .
\]
Removal of the constant eigenfunction is exact:
\[
 \frac{\langle AB_{x,2r},S_t AB_{z,r}\rangle
       -q_t b^2 m_{2r} m_r}{b m_r}
  =c_x\sqrt N\,\langle u_x,U_t(A_{\mathfrak P})v_z\rangle .
\]
In particular \(q_t b m_{2r}\ll J^{\beta-2+2\theta}/\log L=o(J)\). Ramanujan bounds the last matrix coefficient by \(t+1\) in absolute value. Its two vector norms are one at every \(x\in\mathcal R\).

[PROVED] **L6.** For fixed \(5/2<\beta<3\) and \(r=J^{-1}\) as in L2,
\[
 \sup_{y,y'\in S^2}\frac1{24}\#\{g\in\mathcal G_t:|gy-y'|\le3r\}
 \ll J^{6\beta/5-2+o(1)}.
\]
Indeed for fixed \(0<\mu\le1/10\), a chord cap of radius \(3r\) can be covered by \(O((r/a)^2)\) caps of radius \(a=cN^{-2/5-\mu/4}\) for a sufficiently small absolute \(c>0\). For each small cap A1.1 identifies the word tube. Theorem \(\mathrm{rate52}\) bounds its count by \(N^{2/5-\mu/11+o_\mu(1)}\), uniformly in both centres. Multiplication gives \(r^2 N^{6/5+9\mu/22+o_\mu(1)}\). Let \(\mu\downarrow0\) after the limsup in \(t\).

Consequently, for the localized matrix coefficient of L5, uniformly in \(x\in\mathcal R\),
\[
 -O\!\left(J^{\beta/2-2+2\theta}/\log L\right)
 \le \langle u_x,U_t(A_{\mathfrak P})v_z\rangle
 \le J^{7\beta/10-2+2\theta+o(1)} .
\]
The lower bound is positivity of the uncentered amplified kernel in L5. For the upper bound, expand each \(A\) into rotations of total weight \(b\). For a pair of translated caps the integral of their two indicators vanishes unless their centres are within \(3r\), and it is at most \(m_r\). The same expansion applies to the Clifford projections, each of total weight one. The uncentered kernel is therefore at most \(b^2 m_r J^{6\beta/5-2+o(1)}\). Subtract its nonnegative constant component and divide by \(c_x b m_r\sqrt N\) using L4.
