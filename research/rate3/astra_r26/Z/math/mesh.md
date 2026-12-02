[PROVED] **M1.** Let \(5/13\le e\le2/5,\ N=2^t,\ s=(\sqrt2)^t,\ R=\mathbb Z[\sqrt2],\ \mathfrak p=(\sqrt2),\ J=N^e,\ M=\lfloor J\rfloor,\ L=N/M,\ m=1+\lfloor M/8\rfloor,\ H=\lfloor M/16\rfloor\). Put
\[
D_t=s^{-1}\{(X,Y,Z)\in R^3:X^2+Y^2+Z^2=N\},\quad
j_*=\lfloor M(3^{-1/2}+J^{-1})\rfloor,\quad I_j=[j/M,(j+1)/M),
\quad A_j=\{p\in D_t:p_3\in I_j\},\quad B_j=|A_j|.
\]
Write \(Z_p=sp_3,\ \phi_p=\arg(p_1+ip_2),\ y_p=4\phi_p/\pi\bmod1,\ e_1(v)=\exp(2\pi i v)\),
\[
w_h=m^{-1}(1-|h|/m)_+,\quad F_m(v)=\sum_hw_he^{ihv}
=m^{-2}\left|\sum_{a=0}^{m-1}e^{iav}\right|^2,\quad
V_j=\sum_{h\ne0}w_h\left|\sum_{p\in A_j} e_1(hy_p)\right|^2 .
\]
Let \(\sigma\) be probability area, \(\nu=\sum_{p\in D_t}\delta_p-|D_t|\sigma\), and \(P_K\) project to degrees \(K\le l<2K\) for \(K=2^a,\ a\ge0\). Then
\[
 \|P_K\nu\|_2\ll(1+t)\sqrt N\,K,\qquad
 \#\{p\in D_t:p_3\in I\}\ll (1+N|I|)N^{o(1)}
 \quad(I\subset[-9/10,9/10]).
\]
Indeed \(P_K\nu=6Q_t(H_{\mathfrak p})\Pi_C P_K\delta_{e_3}\) and
\(\|Q_t(H_{\mathfrak p})\Pi_C P_K\|\le(1+t)\sqrt N\) by the given Hecke bound (25E, A1). The addition theorem gives \(\|P_K\delta_{e_3}\|_2^2=\sum_{K\le l<2K}(2l+1)\). For distinct \(Z,Z'\) in the latitude window, \(|Z-Z'|\ge1/(2s)\) by the integral norm and the conjugate sphere equation. Each represented \(Z\) has \(N^{o(1)}\) states by the norm fibre formula (24A, F1).

[PROVED] **M2.** For any subset \(\mathcal E\subseteq[0,j_*]\cap\mathbb Z\) of cardinality \(b\ge1\),
\[
\sum_{j\in\mathcal E} V_j\ll N^{1+o(1)}\left(1+\frac{\sqrt{bL}}{J}\right),\qquad
\max_j V_j\ll N^{1+o(1)},\qquad
\#\{j:V_j>N^{2e}\}\ll N^{3-7e+o(1)}.
\tag{M2}
\]
Choose a smooth monotone step \(\vartheta\) equal to zero on \((-\infty,-1]\) and one on \([0,\infty)\). For \(I_j=[a_j,b_j)\), \(0<v\le v_0=1/M\), put
\(\Phi_{j,v}(u)=\vartheta((u-a_j)/v)\vartheta((b_j-u)/v)\).
Let \(\psi_{j,v_0}=\Phi_{j,v_0}\) and \(\psi_{j,v}=\Phi_{j,v}-\Phi_{j,2v}\) on dyadic subscales \(v=2^{-d}v_0,\ d\ge1\). For fixed \(v\) these functions have bounded overlap, support length \(O(v)\) and derivatives \(O_b(v^{-b})\) of order \(b\). Put \(g_{j,h}(p)=\psi_{j,v}(p_3)e^{8ih\phi_p}\), \(0<|h|<m\). For \(a=0,2\) and every \(f\in L^2(S^2)\),
\[
\sum_{j,h}|\langle f,(-\Delta)^a g_{j,h}\rangle|^2
\ll_a v^{1-4a}\|f\|_2^2 .
\]
Indeed \((-\Delta)^a\) preserves azimuthal order and latitude support, \(\|(-\Delta)^ag_{j,h}\|_2\ll_a v^{1/2-2a}\) since \(v|h|\ll1,\ |p_3|\le9/10\), and Cauchy–Schwarz on each support followed by Parseval in azimuth gives the inequality. Hence by M1 and \(\sup_h w_h=1/m\),
\[
\left(\sum_{j,h}w_h|\nu(g_{j,h})|^2\right)^{1/2}
\ll (1+t)\sqrt{N/m}\sum_{K=2^l,\ l\ge0}
 K v^{1/2}\min(1,(Kv)^{-4})
\ll(1+t)\sqrt{N/(mv)} .
\]
For \(Kv>1\) apply the preceding Bessel bound to \((-\Delta)^{-2}P_K\nu\). All test functions are smooth and their spherical expansions converge against \(\nu\). For \(0<w\le v_0\) choose a dyadic \(v\asymp w\) with \(v\le w\). Telescoping and the geometric series give
\[
\sum_{j,h\ne0}w_h\left|\sum_p\Phi_{j,v}(p_3)e^{8ih\phi_p}\right|^2
\ll (1+t)^2 N/(Jw),
\]
where \(p\in D_t\) and the zero-area moments vanish for \(h\ne0\). Put \(B_{j,v}=\sum_p\Phi_{j,v}(p_3)\). If \(Nw\ge1\), M1 gives \(0\le B_{j,v}-B_j\ll N^{1+o(1)}w,\ B_{j,v}\ll L N^{o(1)}\).
As \(F_m\ge0\) and \(\Phi_{j,v}\ge\mathbf1_{I_j}\),
\[
V_j\le \sum_{h\ne0}w_h\left|\sum_p\Phi_{j,v}(p_3)e^{8ih\phi_p}\right|^2
 +(B_{j,v}^2-B_j^2)/m .
\]
Thus \(\sum_{\mathcal E}V_j\ll N^{1+o(1)}(w^{-1}+bLw)/J\). Take \(w=\min(M^{-1},(bL)^{-1/2})\); then \(Nw\gg1\). At level \(N^{2e}\) this gives \(b\ll N^{1-2e+o(1)}+N^{3-7e+o(1)}\), with \(1-2e\le3-7e\).

[PROVED] **M3.** Order \(y_1\le\cdots\le y_{B_j}\) in \(A_j\), extend by \(y_{i+B_j}=y_i+1\), and put \(d_{ik}=y_{i+k}-y_i\). For any integer \(m_0\ge N^{1-2e+\xi}\) with fixed \(\xi>0\), let
\[
X_j=\sum_i\sum_{m_0<k<B_j}(1-Hd_{ik})_+,\qquad
0\le X_j^*\le X_j
\]
where \(X_j^*\) restricts the same sum to the pairs of 24A, G3. Then
\[
\sum_{j=0}^{j_*}X_j^*\le\sum_j X_j\ll (1+t)^2N,\qquad
\#\{j:X_j^*>N^{2e}\}\ll(1+t)^2N^{1-2e}.
\tag{M3}
\]
Partition folded azimuth into \(H\) half-open arcs \(I_b'=[b/H,(b+1)/H)\). Every positive summand starting in \(I_b'\) ends in the closed doubled arc \([b/H,(b+2)/H]\) modulo one, containing \(n_{jb}>m_0\) points of \(A_j\). Its total contribution for that starting arc is at most \(n_{jb}^2\), also with tied angles. Use smooth majorants \(0\le g_{jb}\le1\) equal to one on the corresponding doubled cells, supported on each coordinate interval enlarged by \(1/M\) in latitude and \(1/H\) in folded angle. Products of translated smooth steps as in M2 give bounded overlap, \(\|(-\Delta)^a g_{jb}\|_2\ll_a J^{2a-1}\), \(a=0,2\). Thus
\[
\sum_{jb}|\nu(g_{jb})|^2
\ll\left((1+t)\sqrt N\sum_{K=2^l,\ l\ge0}(K/J)\min(1,(J/K)^4)\right)^2
\ll(1+t)^2N
\]
by Cauchy–Schwarz on the supports and M1. Since \(|D_t|\int g_{jb}\,d\sigma\ll N/J^2=o(m_0)\), \(n_{jb}>m_0\) implies \(n_{jb}\le2\nu(g_{jb})\). Summing proves (M3), including \(m_0=\lceil N^{3/8}\rceil\).

[PROVED] **M4.** Put \(\kappa=1/208\). In 24A, G3, replace the four cutoffs \(U,Y,S_0,\lambda_2\) by
\[
U=N^{3e-1-2\kappa},\qquad Y=N^{2-4e+2\kappa},\qquad
S_0=N^{(7e-1-4\kappa)/3},\qquad\lambda_2=N^{2e-1-\kappa}.
\]
Keep \(f,K_H,\mathcal A_j,\mathcal R_j,P_j^*\) of 24A, F4 and G3 with the indicated \(J\). In 25E, E9a, keep \(\mathcal T_j\) with \(X=U,\ Y\) as above and
\[
D=N^{e-\kappa},\qquad P=N^{2e-2\kappa},\qquad \lambda=N^{1-3e+2\kappa}.
\]
For \(k=\lfloor(3e-1)t\rfloor,\ Q=2^k\), write \(P_{j,k},M_{j,k}\) for 25F, Proposition 3, explicitly
\[
P_{j,k}=\sum_{\substack{p,p'\in A_j\\0\ne Z_p-Z_{p'}\in\mathfrak p^k}}
 F_m(8(\phi_p-\phi_{p'})),\qquad
M_{j,k}=m^{-1}\left(\sum_{c\bmod\mathfrak p^k}B_{j,c}^2-\sum_z r_z^2\right)
\]
with \(r_z=\#\{p\in A_j:Z_p=z\}\) and \(B_{j,c}=\sum_{z\equiv c}r_z\). Then
\[
\begin{gathered}
|\mathcal A_j-P_j^*+B_j^2/H|\le N^{2e-2\kappa+o(1)},\qquad
|\sqrt{V_j}-\sqrt{(\mathcal T_j)_+}|\le N^{e-\kappa+o(1)},\qquad
0\le\mathcal A_j\ll V_j,\\
P_{j,k}-M_{j,k}\le P_{j,k}\le V_j+B_j^2/m\le N^{1+o(1)} .
\end{gathered}
\tag{M4}
\]
Indeed in G3,
\[
LU,\ L^2/Y,\ \sqrt N S_0^{3/2}/J^{3/2},\ N^2J^{-2}\lambda_2^2
\ \asymp\ N^{2e-2\kappa},\qquad NS_0/J^3\le N^{2e-2\kappa}.
\]
In E9 the wide test costs \((1+t)\sqrt{N/(J\lambda)}=(1+t)N^{e-\kappa}\), and the small-divisor norm costs \(D N^{o(1)}\) by the rectangle estimate E9c. The absolute deletions in the square cost \((P+LX+L^2/Y+L)N^{o(1)}\). Here \(M\lambda\gg1,\lambda=o(1)\), so the support and variation conditions of E9c hold. The weight \(0\le f(h/H)\le1\) vanishes for \(|h|>7H/4\); on its support \(w_h\ge1/(8m)\). The last bound follows by positivity of \(F_m\), M2 and \(B_j^2/m\ll N^{2-3e+o(1)}\).

[PROVED] **M5.** With \(\mathcal C(e)=\sup_x\#(D_t\cap B(x,N^{-e}))\), the implications are
\[
\begin{aligned}
\max_j(P_{j,k}-M_{j,k})\le N^{1-e+o(1)}
&\Longrightarrow \max_j V_j\le N^{2e+o(1)}
\ \Longleftrightarrow\ \max_j\mathcal T_j\le N^{2e+o(1)},\\
\max_j V_j\le N^{2e+o(1)}
&\Longrightarrow \max_j\mathcal A_j\le N^{2e+o(1)}
\ \Longleftrightarrow\ \max_j(P_j^*-B_j^2/H)\le N^{2e+o(1)}\\
&\Longrightarrow \mathcal C(e)\le N^{e+o(1)}
\ \Longrightarrow\ (0,1/e)\subseteq\mathfrak R_2 .
\end{aligned}
\]
Indeed additive orthogonality (25F, Proposition 3) gives
\[
V_j\le\sum_{\chi\bmod\mathfrak p^k}^{\rm additive}
\sum_{h\ne0}w_h\left|\sum_{p\in A_j}\chi(Z_p)e_1(hy_p)\right|^2
=Q(D_j+P_{j,k}-M_{j,k}),\qquad
0\le D_j\le(\max_z r_z)B_j.
\]
Apply M1, M4 and \(QL\asymp N^{2e}\). The last two implications follow from the Fejér cap inequality (24A, C2, F4) at \(H+1\) and the Gibbs series \(\sum_{t\ge1}2^{-t(1/\alpha-e)+o(t)}\) for \(\alpha<1/e\). For \(B_j\gg L\), norm spacing in each class gives
\[
 B_j^2/Q\le\sum_c B_{j,c}^2\ll B_j(1+L/Q)N^{o(1)},\qquad
 M_{j,k}=N^{3-6e+o(1)},\qquad
 \frac{N^{1-e}}{M_{j,k}}=N^{-(2-5e)+o(1)},\qquad
 \frac{N^{2e}}{B_j^2/H}=N^{-(2-5e)+o(1)} .
\]
For \(e=1/(5/2+\delta)\) the exponent \(2-5e=4\delta/(5+2\delta)\). At \(e=5/13\), 25F, Proposition 5a, gives mass-preserving weights within \(N^{-1/52}\) of one with \(P^{(c)}_{j,k}-M_{j,k}\ge N^{17/26-o(1)}>N^{8/13+o(1)}\). The two scalar pole measures have \(V_0=16(1-1/m)b_t^2\) along \(8\mid t\), \(b_t=\sqrt N\) or \(1+3c\sqrt N/(t+3)\), \(0<c<1\), by their four equatorial atoms (25F, Corollary 5). Each also assigns \(\ge4b_t\) to \(\{p:0\le p_3\le N^{-1}\}\), violating M1's latitude estimate.
