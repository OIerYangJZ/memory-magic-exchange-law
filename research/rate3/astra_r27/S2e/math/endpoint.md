[PROVED] Let \(0<d\le1/10\), \(\beta=5/2+d\), \(N=2^t=J^\beta\), \(r=J^{-1}\), \(q_t=2N-1\). For an odd Hecke sum \(U=\sum u_{\mathfrak m}H_{\mathfrak m}\ne0\) of polynomial norm support, put
\[
 d_{\mathfrak m}=H_{\mathfrak m}1,\qquad D=\sum d_{\mathfrak m}|u_{\mathfrak m}|^2,\qquad
 G=\frac{|\sum d_{\mathfrak m}u_{\mathfrak m}|^2}{D},\qquad
 G_+=\frac{(\sum d_{\mathfrak m}|u_{\mathfrak m}|)^2}{D}.
\]
For the Clifford-projected pole cap \(B=B_{z,r}\) and \(m_r=r^2/4\),
\[
 u_{\mathfrak m}\ge0\quad\Longrightarrow\quad
 1+rG\ \ll\ \frac{\|U^2B\|_2}{D\sqrt{m_r}}\ \ll\ J^{o(1)}(1+rG).
 \tag{1}
\]
Indeed the upper bound is the coefficient estimate in commuting.md (6). The coefficient of \(I\) in \(U^2\) equals \(D\) by counting returns to the root in the product of local trees. All other coefficients are nonnegative. Therefore \(U^2B\ge DB\), with \(\|B\|_2^2=m_r/6\) for the six disjoint pole caps. Also \(\|U^2B\|_2\ge\int U^2B\,d\sigma=DGm_r\).

For complex \(u_{\mathfrak m}\), write \(K_{a,U}[S](x)=\langle B_{x,ar},S U^*U B\rangle/(Dm_r)\). For either the true \(S_t\) or \(S^\#\) of commuting.md (1),
\[
 \int K_{a,U}[S]\,d\sigma=q_tGm_{ar},\qquad
 \|K_{a,U}[S]-q_tGm_{ar}\|_2
 \ll (1+t)\sqrt N\frac{m_{ar}}{D m_r}\|(I-P_0)U^*U B\|_2
 \ll J^{o(1)}\sqrt N\,r(1+rG_+)\quad(2\le a\le4).
 \tag{2}
\]
Indeed \(\|S(I-P_0)\|\ll(1+t)\sqrt N\) in both cases. The moving-cap integral has operator norm \(\le m_{ar}\). Pointwise \(|U^*U B|\le(\sum |u_{\mathfrak m}|H_{\mathfrak m})^2 B\), so (1) applies.

[PROVED] For flat positive weights on \(n\) primitive representatives, the diagonal-normalized kernel has mean \(q_t n m_{2r}\asymp J^{\beta-2}n\). At height \(H\), the centred \(L^2\) estimate \(J^{o(1)}\sqrt N r\) permits \(J^{o(1)}N/H^2\) separated points when the mean at radius \(3r\) is at most \(H/2\). In particular the two power requirements for using \(n=J^{\gamma+o(1)}\) full-height translates of this kernel at \(H=J^{1+o(1)}\) are
\[
 \gamma\le3-\beta=1/2-d,\qquad \gamma\ge\beta-2=1/2+d .
 \tag{3}
\]
Here the second condition is necessary for exceeding the stated packing upper bound in a comparison of powers. The first follows from the mean, the second by integrating over disjoint radius-\(r/3\) caps. More generally,
\[
 \inf_{n>0}\max\{J^{\beta-2}n,\sqrt{N/n}\}
 =J^{1+2d/3},\qquad n_{\rm opt}=J^{1/2-d/3}.
\]
The first term increases and the second decreases, and equality gives the infimum. For positive unequal weights, put \(u_*=\max u_{\mathfrak m}\). Then
\[
 \sum d_{\mathfrak m}(u_{\mathfrak m}/u_*)^2\le G,\qquad
 \#\{(\mathfrak m,j):1\le j\le d_{\mathfrak m},\ u_{\mathfrak m}\ge s u_*\}\le G/s\quad(0<s\le1),
\]
since \(D\le u_*\sum d_{\mathfrak m}u_{\mathfrak m}\). Thus for \(s=J^{-o(1)}\) the mean restriction in (3) gives at most \(J^{1/2-d+o(1)}\) representatives of relative weight \(\ge s\).

[PROVED] For the original \(A_0\) of length \(L_0=J^{d/4}\), write \(b=A_0 1\) and \(K_a[S](x)=\langle B_{x,ar},S A_0^2B_{z,r}\rangle/(b m_r)\). Along \(8\mid t\), the two scalar compressions of 24B P2 have
\[
 S=\lambda I+(q_t-\lambda)P_0,\qquad
 \lambda\in\{\sqrt N,\ 1+3c\sqrt N/(t+3)\},\quad 0<c<1 .
\]
For both controls,
\[
 \frac{K_2[S](z)}{1+N L_0^2 rD_z(r)}\gg_c\frac{J^{3/4-d}}{1+t}.
\]
Indeed \(D_z(r)=r\), using the integral norm lower bound on height and the direction \(z\). The identity term of \(A_0^2\) has coefficient \(b\), and \(\langle B_{z,2r},B_{z,r}\rangle=m_r/6\). Positivity gives \(K_2[S](z)\ge\lambda/6\).

[PROVED] \(\mathrm{(i)}\) Put \(K_a=K_a[S_t]\), \(T=J^{1/2-3d/2}/48\), \(\mathcal B_t=\{x:D_x(r)>J^{-1/2-3d/2}\}\). Uniformly for \(x\in\mathcal B_t\) there exists a \(4r\)-separated set \(Y_T(x)\) of primitive odd translates with
\[
 \begin{aligned}
 \#Y_T(x)&=J^{1-3d+o(1)},&
 \#\{y\in Y_T(x):K_2(y)\ge J^{1+\xi}\}
   &\le J^{1/2+d-2\xi+o(1)}\quad (\xi\ge0),\\
 \sup_{y\notin\mathcal R_T(r)}K_2(y)&\le J^{1+o(1)},&
 \sup_{y\in S^2}K_2(y)&\le J^{1+3d/2+o(1)} .
 \end{aligned}
\]
Define the orbit root mean square
\[
 V_t(x)=\left(\frac1{\#Y_T(x)}\sum_{y\in Y_T(x)}K_2(y)^2\right)^{1/2}.
\]
Then \(\sup_{\mathcal B_t}V_t\le J^{3/4+2d+o(1)}\). Indeed, disjoint radius-\(r\) caps centred at \(Y_T(x)\), cap inclusion and 26Z (3) give
\[
 V_t(x)\le q_t b m_{3r}+
   \frac{\|K_3-q_t b m_{3r}\|_2}{\sqrt{m_r\#Y_T(x)}}
 \le J^{1/2+3d/2+o(1)}+J^{(\beta-1+3d)/2+o(1)} .
\]
The other inequalities follow from separation.md and the checked 26Z (1). The largest \(H\) for which \(\mathcal B_t\subseteq\mathcal R_H(r)\) has order \(J^{1/2-3d/2}\) (taking the supremum in \(H\)). The full return condition satisfies \(\sigma(\mathcal R_H(r)^c)=o(1)\) exactly for \(H=o(J^{2/3})\) as \(H\to\infty\). The exact optimal scalar gain \(s_0/\sqrt D\) for pole-preserving propagation on any finite ideal support is \((\sum n_{\mathfrak m}^2/d_{\mathfrak m})^{1/2}\), with the convention zero if every \(n_{\mathfrak m}=0\). On the full support of odd norms \(\le H\) it is \(\asymp\log(2H)\) by transfer.md. The gain required by the separated \(L^2\) comparison at height \(J\) is \(J^{1/4+d/2-o(1)}\) by transfer.md (4)–(5).

Writing \(C_t(r)=\sup_y\#(D_t\cap B(y,r))\), the checked implications give
\[
 \sup_{\mathcal B_t} K_2\le J^{1+o(1)}
 \ \Longrightarrow\ C_t(r)\le J^{1+o(1)}
 \ \Longrightarrow\ (0,5/2+d)\subseteq\mathfrak R_2 .
\]
Indeed 26Z (2) bounds \(K_2\) on \(\mathcal B_t^c\) by \(J^{1+o(1)}\), and the positive identity term of \(A_0^2\) bounds each cap count by \(6K_2\) as in 24B L5. The second implication is 24B P4.

[OPEN] \(\mathrm{(ii)}\) For the true parity ball \(S_t\), does there exist a fixed \(d\in(0,1/10]\) such that
\[
 \sup_{x\in\mathcal B_t}K_2[S_t](x)\le J^{1+o(1)},\qquad
 \sup_{x\in\mathcal B_t}a_t(x)\le J^{-1/4-d/2+o(1)}
 \qquad(t\longrightarrow\infty)\ ?
\]
Here the equivalent inequalities use \(K_2=q_t b m_{2r}+c_x\sqrt N\,a_t\), \(c_x=1/6+o(1)\), on \(\mathcal B_t\subset\mathcal R_{L_0}(r)\). Equivalently, for every fixed \(\epsilon>0\), must the following implication hold uniformly for \(x\in\mathcal B_t\) and all sufficiently large \(t\)?
\[
 K_2(x)>J^{1+\epsilon}
 \quad\Longrightarrow\quad V_t(x)\ge J^{-1/4+2d-\epsilon/2}K_2(x).
\]
Indeed the conclusion with its premise would exceed the proved upper bound for \(V_t\) by \(J^{\epsilon/2-o(1)}\). Conversely, the uniform S2 bound makes the premise empty. The factors between the checked uniform bounds and the two S2 inequalities are \(J^{3d/2+o(1)}\) in both normalizations.

[PROVED] \(\mathrm{(iii)}\) For every fixed \(0<d\le1/10\), \(P>0\), and \(\kappa>0\), there exists a positive spherical cap-kernel realization satisfying the original mass and mean, \(\|W_a\nu\|_\infty\ll J^{1+d}\), \(F_a=b^{-1}A_0^2W_a\nu\), both bounds involving \(D_y(r)\) in packing.md (1), the centred \(L^2\) estimate, cap inclusion, and all nonnegative weighted pole-return inequalities for odd norms \(\le J^P\) at every centre, with
\[
 \sup_{x\in\mathcal B_t}F_2(x)>J^{1+3d/2-\kappa}\qquad(t\ \text{sufficiently large}).
\]
Indeed packing.md (1)–(2) and its approximate-return estimate give them simultaneously with \(F_2(x)\ge bJ^{1+d}=J^{1+3d/2+o(1)}\) at \(D_x(r)\ge J^{-1/2}\).

With positive Hecke-commuting operators of mass \(q_t\), the centred spectral bound \(O((1+t)\sqrt N)\), the uniform short-amplifier bounds and the entire family (2), the critical cap exponent \(2/5\) is also attained. Indeed the single operator family \(S^\#\) in commuting.md (1)–(6) satisfies these inputs with
\[
 \sup_y\nu^\#(B(y,N^{-2/5}))\asymp N^{2/5},\qquad
 \sup_{x\in\mathcal B_t}K_2[S^\#](x)\asymp J^{1+2d/5},\qquad
 \frac{5/2+d}{1+2d/5}=\frac52 .
\]

For the explicit ideal family \(Y_T(x_*)\) of (i) and any \(x_*\in E_k\) of commuting.md (1), one has
\[
 \#\{y\in Y_T(x_*):K_2[S^\#](y)\ge J\}
 \le J^{1/2-d+o(1)}<J^{1/2+d},\qquad \#Y_T(x_*)=J^{1-3d+o(1)} .
\]
Indeed \(D_{x_*}(r)\gg J^{-1/2-d/5}\) gives separation. There are \(O(T)\) ideals, the bound in commuting.md (5) permits at most \(J^{o(1)}4L_0^2\) cosets per ideal, and the constant background is \(o(J)\).
