[PROVED] Let \(F=\mathbb Q(\sqrt2)\), \(R=\mathbb Z[\sqrt2]\), \(\mathcal O\) be the Clifford quaternion order, \(C\) the rotational Clifford group, \(z=e_3\), and \(\sigma(S^2)=1\). Put
\[
 0<d\le 1/10,\quad \beta=5/2+d,\quad 2^t=N=J^\beta,\quad
 r=J^{-1},\quad L=J^{d/4},\quad q_j=2^{j+1}-1,\quad m_h=\sigma B(x,h)=h^2/4 .
\]
Use chord distance. Let \(S_j\) be the unnormalized dyadic parity ball on \(L^2(S^2)^C\), \(P_0 f=\int f\,d\sigma\), \(\Pi_C\) the Clifford average, and
\[
 \nu_j=S_j\Pi_C\delta_z=\tfrac16\sum_{p\in D_j}\delta_p,\qquad
 D_j=(\sqrt2)^{-j}\{X\in R^3:X\cdot X=2^j\},\qquad
 C_j(h)=\sup_y\#(D_j\cap B(y,h)).
\]
Let \(H_{\mathfrak a}\) denote the primitive odd Hecke sphere, \(A=\sum_{L\le\mathrm N\mathfrak l\le2L}H_{\mathfrak l}\) over odd primes, and \(b=A1=\sum_{\mathfrak l}(1+\mathrm N\mathfrak l)\). Write
\[
 W_a(x,y)=\frac{\sigma(B(x,ar)\cap B(y,r))}{m_r},\qquad
 K_a=b^{-1}A^2W_a\nu_t,\quad \mu_a=q_tb m_{ar}\quad(2\le a\le4).
\]
With \(M(w)=|\mathrm N_{F/\mathbb Q}\operatorname{nrd} w|\), define
\[
 \begin{split}
 D_x(r)&=\inf_{0\ne v\in R^3}|v'|\,(r|v|+|v\times x|),\\
 \mathcal R_H&=\{x:|R_wx-x|>4r\quad(w\in\mathcal O\setminus F,\ M(w)\le4H^2)\},\\
 \mathcal B&=\{x:D_x(r)>J^{-1/2-3d/2}\},\qquad
 T=J^{1/2-3d/2}/48 .
 \end{split}
\]
Then \(\mathcal B\subseteq\mathcal R_T\subseteq\mathcal R_L\) for large \(J\), and, in the normalization of 24B L4–L5,
\[
 K_2(x)=\mu_2+c_x\sqrt N\,a_t(x),\qquad c_x=1/6+o(1)\quad(x\in\mathcal R_L).
 \tag{1}
\]
Indeed a return gives \(D_x(r)\le12r\sqrt{M(w)}\) by taking \(v=2\operatorname{Im}w\) and using \(2|\operatorname{Im}w\times x|=|w|\,|R_wx-x|\). For (1), write \(B_{y,h}=\Pi_C\mathbf1_{B(y,h)}\). Rotation invariance identifies \(K_2\) with \(\langle AB_{x,2r},S_t AB_{z,r}\rangle/(b m_r)\). Removing the constants gives (1) with \(c_x=\|(I-P_0)AB_{x,2r}\|_2\|(I-P_0)AB_{z,r}\|_2/(b m_r)\). The two squared norms are \((1+o(1))b m_{2r}/24\) and \((1+o(1))b m_r/6\) by the short-return counts of L4. In particular \(\mu_2\le J^{1/2+3d/2+o(1)}=o(J)\).

[PROVED] Define \(\mathsf C(\tau)\) by \(C_j(2^{-2j/5})\le2^{(2/5-\tau+o(1))j}\) as \(j\to\infty\). For \(0\le\tau\le1/5\),
\[
 \mathsf C(\tau)\quad\Longrightarrow\quad
 \sup_x K_a(x)\le J^{1+3d/2-5\tau/2+o(1)},\qquad
 \sup_{\mathcal R_L}a_t\le J^{-1/4+d-5\tau/2+o(1)} .
 \tag{2}
\]
Indeed \(S_t\le S_{t-j}S_j\) on nonnegative functions by cutting a length-\(t\) walk. The mass of \(A^2 S_{t-j}\) is \(b^2q_{t-j}\), and \(W_a(x,y)\le\mathbf1_{B(x,(a+1)r)}(y)\). Hence
\[
 K_a(x)\le\tfrac16 b q_{t-j} C_j((a+1)r).
\]
A cap of radius \((a+1)r\) is covered by \(O(1+(r/h)^2)\) caps of radius \(h\), by packing caps of radius \(h/2\) when \(h\le(a+1)r\). With \(\gamma=j/\log_2 J\), the exponent before the factor \(b\) is
\[
 E(\gamma)=\beta-\gamma+(2/5-\tau)\gamma+(4\gamma/5-2)_+ ,
 \qquad \min_{0\le\gamma\le\beta}E(\gamma)=1+d-5\tau/2 .
\]
The two slopes are \(-3/5-\tau\) and \(1/5-\tau\). Take \(n=\lfloor(5/2)\log_2 J\rfloor\) and use \(b\ll L^2\) and (1). Integration of the critical cap count gives \(6q_jm_{2^{-2j/5}}\asymp 2^{j/5}\), so \(\mathsf C(\tau)\) requires \(\tau\le1/5\).

[PROVED] If \(C_j(2^{-2j/5})\ll 2^{(2/5-\tau)j}\) with a constant independent of \(j\), then even at \(3d=5\tau\), \(\sup_{\mathcal R_L}a_t=o(J^{-1/4-d/2})\). Indeed the cut at \(n\) gives \(K_2\ll bJ^{1+d-5\tau/2}\). Each rational prime supports at most two prime ideals and degree-two norms in \([L,2L]\) have underlying prime \(\le\sqrt{2L}\). The product of rational primes in \((\lceil L\rceil,2\lceil L\rceil]\) divides \(\binom{2\lceil L\rceil}{\lceil L\rceil}\le4^{\lceil L\rceil}\). Hence the number of prime ideals is \(O(L/\log L+\sqrt L)\), giving \(b=o(J^{d/2})\) in (1).

[PROVED] For each \(x\in\mathcal B\), let \(Y_T(x)\) be the primitive odd translates of S2e separation.md, one per left Clifford coset for its ideals of norm in \([T,2T]\). Put \(V(x)^2=|Y_T(x)|^{-1}\sum_{y\in Y_T(x)}K_2(y)^2\). Then
\[
 \begin{split}
 |Y_T(x)|&=J^{1-3d+o(1)},\\
 \#\{y\in Y_T(x):K_2(y)\ge H\}&\ll (1+t)^4N/H^2\qquad (H\ge2\mu_3),\\
 V(x)&\le J^{3/4+2d+o(1)} .
 \end{split}                                                    \tag{3}
\]
Indeed a box of totally positive odd generators with both embeddings between \(\sqrt T\) and \(\sqrt{3T/2}\) supplies \(\asymp T\) distinct ideals by lattice counting and bounded unit multiplicity. Their degrees are \(T^{1+o(1)}\). Distinct representatives have a noncentral relative numerator of norm \(\le4T^2\), so their images are \(4r\)-separated. For any such separated set \(Y\), cap inclusion gives
\[
 m_r\sum_{y\in Y}(K_2(y)-\mu_3)_+^2
 \le\|K_3-\mu_3\|_2^2\ll(1+t)^4Nr^2 .
\]
The variance bound of 26Z (3) follows by cap integration of norm \(\le m_{3r}\) from \(\|S_t(I-P_0)\|\ll(1+t)\sqrt N\) and \(\|A^2 B_{z,r}\|_2\ll b\sqrt{m_r}\). Thus \(V\le\mu_3+O((1+t)^2\sqrt{N/|Y|})\) at \(Y=Y_T(x)\).

[PROVED] With \(g=3d/2-5\tau/2>0\), under \(\mathsf C(\tau)\) the only possible excesses \(K_2(x)\ge J^{1+\xi}\) have \(\xi\le g+o(1)\). On every orbit in (3),
\[
 \frac{\#\{y\in Y_T(x):K_2(y)\ge J^{1+\xi}\}}{|Y_T(x)|}
 \le J^{-1/2+4d-2\xi+o(1)}\qquad(\xi\ge0).
 \tag{4}
\]
Uniformly on \(\mathcal B\), (3) gives the equivalence
\[
 \begin{split}
 &\sup_{\mathcal B}K_2\le J^{1+o(1)},\\
 &\forall\epsilon>0\quad\forall t\gg_\epsilon1\quad\forall x\in\mathcal B\quad
 K_2(x)>J^{1+\epsilon}\ \Longrightarrow\ V(x)\ge J^{-1/4+2d-\epsilon/2}K_2(x).
 \end{split}                                                     \tag{5}
\]
The first assertion makes each premise empty eventually. The second and (3) give \(J^{3/4+2d+\epsilon/2}<V(x)\le J^{3/4+2d+o(1)}\) at any such excess. Equation (4) follows from (3), and the restriction on \(\xi\) from (2).

[PROVED] For a flat positive amplifier with \(h\) representatives, full-height separated propagation at height \(J\) and the S2e centred variance comparison require, at the level of powers,
\[
 h\lesssim J^{1/2-d+o(1)}\quad\text{(mean)},\qquad
 h\gtrsim J^{1/2+d-o(1)}\quad\text{(packing)}.
\]
Indeed the diagonal-normalized mean is \(\asymp Nr^2h\), and the packing upper bound at height \(J\) is \(J^{o(1)}N/J^2\). Even with \(h\) separated full-height values the comparison has envelope
\[
 \inf_{h>0}\max\{J^{1/2+d}h,\sqrt{N/h}\}=J^{1+2d/3},
 \qquad h=J^{1/2-d/3}.
\]
