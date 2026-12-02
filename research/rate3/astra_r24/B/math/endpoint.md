[PROVED] **P1.** In L2–L6 take
\[
 \beta=13/5,\quad \theta=1/40,\quad N=2^t=J^{13/5},
 \quad r=J^{-1},\quad L=J^{1/40},\quad b\asymp J^{1/20}/\log J .
\]
For all sufficiently large \(t\), there exists \(x_t\in\mathcal R\) such that
\[
 \langle u_{x_t},v_z\rangle\gg b^{-1}.
\]
Choose distinct rational primes \(p_i\equiv7\pmod8\) in \([L,2L]\) by the prime number theorem in progressions, and a prime \(\mathfrak l_i\mid p_i\) in \(K=\mathbb Q(\sqrt2)\). Both have residue field \(\mathbb F_{p_i}\). Take any primitive numerator \(w\) for \(H_{\mathfrak l_1\mathfrak l_2}\) in L3, \(m=\operatorname{nrd}w\), \(M=N_{K/\mathbb Q}m=p_1p_2\), \(x_t=R_w z\).

Suppose \(v\in\mathcal O\setminus K\) has \(M_v=N_{K/\mathbb Q}\operatorname{nrd}v\le4L^2\) and \(|R_v x_t-x_t|\le4r\). The element \(\bar w v w\) returns \(z\) within \(4r\) and has absolute norm of its reduced norm \(M^2M_v\). Since \(16rM\sqrt{M_v}\le128r L^3=o(1)\), B1 applied with \(k\) gives \([\bar w v w,k]=0\). Thus \(\operatorname{Im}v=c w k\bar w\) for \(c\in K^\times\). The element \(w k\bar w\) is primitive at every prime. Outside \(\mathfrak l_1,\mathfrak l_2\) it is a local unit. At either of these primes write \(W\) for the rank-one reduction of \(w\) in the split matrix algebra. Then \(\operatorname{im}(\operatorname{adj}W)=\ker W\). If \(Wk\operatorname{adj}W=0\), the line \(\ker W\) would be stable under \(k\), whose polynomial \(X^2+1\) is irreducible modulo \(p_i\). This proves primitivity. Now \(2\operatorname{Im}v\in\mathcal O\) implies \(2c\in\mathcal O_K\). In both embeddings \(\operatorname{nrd}v=(\operatorname{trd}v/2)^2+c^2m^2\), hence \(M_v\ge M^2/16>4L^2\) eventually. This proves \(x_t\in\mathcal R\).

In \(\langle B_{x_t,2r},A^2B_{z,r}\rangle\) the pair \(\pm w\) alone contributes \(m_r/24\) by L3 and \(R_wz=x_t\). Thus
\[
 \langle A^\circ B_{x_t,2r}, A^\circ B_{z,r}\rangle
 \ge m_r/24-b^2m_{2r}m_r\gg m_r .
\]
Divide by \(c_{x_t} b m_r\) using L4.

[PROVED] **P2.** On the mean-zero subspace let \(\widetilde H_{\mathfrak P}=2I\) and retain all actual odd Hecke operators. For \(t\in8\mathbb N\),
\[
 \langle u_{x_t},U_t(\widetilde H_{\mathfrak P}/\sqrt8)v_z\rangle
 =\langle u_{x_t},v_z\rangle\gg J^{-1/20}\log J.
\]
For the pole control \(\rho_t\) from S6, one mixed-endpoint realization is
\[
 \mathcal H=L^2_0(S^2)^C\otimes L^2(\rho_t),\qquad
 f\mapsto f\otimes1,\quad H_{\mathfrak l}\mapsto H_{\mathfrak l}\otimes I
 \ (\mathfrak l\nmid2),\quad H_{\mathfrak P}\mapsto I\otimes M_\lambda ,
\]
where \(M_\lambda\) is multiplication by \(\lambda\). The compressed pole spectral measure on degree \(j\) is \(\|e_{j,z}\|^2\rho_t\). With the perturbation parameter \(a\in(0,1)\) of \(\rho_t\), S6 gives
\[
 \langle u_{x_t}\otimes1,U_t((I\otimes M_\lambda)/\sqrt8)(v_z\otimes1)\rangle
 =\left(N^{-1/2}+\frac{3a}{t+3}\right)\langle u_{x_t},v_z\rangle
 \gg_a J^{-1/20}.
\]
Both violate even the unconditional upper bound \(J^{-13/100+o(1)}\) of L6. The depth-dependent identification with the positive sum over \(\mathcal G_t\) in L5 and its determinant bound in L6 are the steps using the true \(\mathfrak P^t\) at these centres. S6 gives the pole obstruction without choosing a mixed-endpoint extension.

[PROVED] **P3.** With the parameters of P1, write \(a_t(x)=\langle u_x,U_t(A_{\mathfrak P})v_z\rangle\). Then
\[
 \begin{aligned}
 \sup_{x\notin\mathcal R}\#(D_t\cap B_r(x)) &\le J^{13/20+o(1)},\\
 -O\!\left(J^{-13/20}/\log J\right)\ \le\ a_t(x)&\le J^{-13/100+o(1)}
       \qquad (x\in\mathcal R),\\
 \frac16\sup_{x\in\mathcal R}\#(D_t\cap B_r(x))
 &\le O\!\left(J^{13/20}/\log J\right)
       +J^{13/10}\sup_{x\in\mathcal R}c_x a_t(x),\qquad c_x=1/6+o(1).
 \end{aligned}
\]
These follow from L2, L4–L6. In particular the following implication holds:
\[
 \sup_{x\in\mathcal R}a_t(x)\le J^{-3/10+o(1)}
 \ \Longrightarrow\ 
 \sup_{x\in S^2}\#(D_t\cap B_r(x))\le J^{1+o(1)}
 \ \Longrightarrow\ 
 \big\{\alpha:0<\alpha<13/5\big\}\subseteq
 \big\{\text{two-round exchange rates}\big\}.
\]
The last implication is the single-scale Gibbs bound in \(\texttt{scale.md}\) with \(e=5/13\). For the exact nonnegative amplified kernel divided by \(b m_r\), an upper bound \(J^{1+o(1)}\) is equivalent to the first inequality of the implication: its constant term is \(q_t b m_{2r}=O(J^{13/20}/\log J)\) and its remainder equals \(c_x J^{13/10}a_t(x)\) at each \(x\).

[PROVED] **P4.** For \(0<d\le1/10\), put \(\beta=5/2+d\), \(\theta=d/4\) in L2–L6. Then
\[
 \sup_{x\notin\mathcal R}\#(D_t\cap B_r(x))\le J^{1/2+3d/2+o(1)},\qquad
 \sup_{x\in\mathcal R}a_t(x)\le J^{-1/4+6d/5+o(1)}.
\]
A saving of \(J^{17d/10}\) in the latter upper bound gives all rates \(\alpha<5/2+d\). Indeed
\[
 -1/4+6d/5-17d/10=-1/4-d/2=1-\beta/2 ,
\]
so L5 gives a uniform cap bound \(J^{1+o(1)}\), and the Gibbs implication of P3 applies with \(e=1/\beta\).

[OPEN] For \(J=2^{5t/13}\), \(L=J^{1/40}\), \(r=J^{-1}\), the unit vectors in L5 and the odd Hecke sum over \(L\le N\mathfrak l\le2L\), does
\[
 \forall \eta>0\quad \exists C_\eta,t_\eta\quad\forall t\ge t_\eta:\qquad
 \sup_{\substack{x\in S^2:\ |R_wx-x|>4/J\ \text{for every }w\in\mathcal O\setminus K\\\text{with }
                 N_{K/\mathbb Q}\operatorname{nrd}w\le4J^{1/20}}}
 \langle u_x,U_t(H_{\mathfrak P}/\sqrt8)v_z\rangle
 \le C_\eta J^{-3/10+\eta}\ ?
\]
