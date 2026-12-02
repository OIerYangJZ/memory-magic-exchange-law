[PROVED] Put \(s=5\tau/2\), \(0\le\tau\le1/5\), \(n=\lfloor(5/2)\log_2J\rfloor\), \(u=t-n\), and \(M=J^{1-s}\). There exist positive Clifford-invariant cap measures \(\eta_j\) of mass \(q_j\) for \(n\le j\le t\), and \(x_*\in\mathcal B\), such that, with \(F_{a,j}=b^{-1}A^2W_a\eta_j\),
\[
 \begin{aligned}
 \eta_j(B(y,2^{-2j/5}))&\ll 2^{(2/5-\tau)j},&
 \eta_j&\le S_{j-i}\eta_i &&(n\le i\le j),\\
 \int F_{a,j}\,d\sigma&=q_j b m_{ar},&
 \|F_{a,j}-q_j b m_{ar}\|_2&\ll J^{o(1)}2^{j/2}r,\\
 W_a\eta_j(y)&\ll J^{o(1)}(1+2^jrD_y(r)),&
 F_{a,j}(y)&\ll J^{o(1)}(1+2^j L^2 rD_y(r)).
 \end{aligned}                                                    \tag{6}
\]
Along an unbounded sequence of \(t\),
\[
 F_{2,t}(x_*)-\mu_2=J^{1+3d/2-s+o(1)},\qquad
 V_F(x_*)\le J^{1/2+3d/2+o(1)}+J^{1/2+4d-s+o(1)}.
 \tag{7}
\]
Here \(V_F\) is (3) for \(F_{2,t}\). Thus (2) is sharp in powers for the cap, short-cut, large-values and orbit square-mean inequalities.

*Proof.* Let \(P\) contain all evaluation rotations of \(S_v\) and \(S_vA^2\) for \(0\le v\le u\), and the identity. Include their left Clifford translates. Then \(|P|\ll(1+t)2^u(1+b^2)\le J^{2d+o(1)}\), by the rotation sums with fixed Clifford denominators. Choose \(x_*\) with
\[
 D_{p^{-1}p'x_*}(r)>J^{-1/2}\qquad(p,p'\in P).
 \tag{8}
\]
Indeed \(\sigma\{D_y(r)\le\delta\}\ll\delta^3/r\) for \(r\le\delta\le1\). For a witnessing vector of height \(H=|v||v'|\asymp U\le 2\delta/r\), multiply by a unit to make both lengths \(O(\sqrt U)\). There are \(O(U^3)\) such vectors by the two-embedding lattice count, and each covers two caps of area \(O((\delta/U)^2)\). Sum over dyadic \(U\ge1/2\). At \(\delta=J^{-1/2}\) the excluded area for (8) is \(O(J^{-1/2+4d+o(1)})=o(1)\).

Set \(f=\mathbf1_{\bigcup_{p\in P}B(px_*,r)}\), \(\bar f=\int f\,d\sigma\). Then \(\bar f\le |P|m_r\), \(\|f\|_2\le J^{d+o(1)}r\). Put
\[
 d\eta_n=\left(q_n+\frac{M}{m_r}(f-\bar f)\right)d\sigma,\qquad
 \eta_{n+v}=g_v S_v\eta_n,\qquad
 g_v=\frac{q_{n+v}}{q_nq_v}=\frac{2^n+(2^n-1)/q_v}{q_n}.
\]
Since \(M|P|=o(q_n)\), the density is positive. The \(g_v\) decrease from one and exceed \(1/2\), so the walk cut gives the measure inequality in (6). At \(j=n+v\), \(h=2^{-2j/5}\asymp r2^{-2v/5}\), the density bound gives
\[
 \eta_j(B(y,h))\ll 2^{j/5}+2^v M(h/r)^2
 \ll 2^{j/5}+J^{1-s}2^{v/5}\ll 2^{(2/5-\tau)j}.
\]
Here \(1/5\le2/5-\tau\). The two marginals of \(W_a\) equal \(m_{ar}\), hence its \(L^2\) norm is at most \(m_{ar}\) by Cauchy–Schwarz. Since \(\|S_v\|\le q_v\) and \(\|A^2\|\le b^2\), the centred norm is
\[
 \ll b2^v M\|f\|_2\le 2^v J^{3d/2-s+o(1)}
 \ll 2^{j/2}r J^{o(1)}
 \qquad(2^v\ll J^d,\ 2d\le1/4).
\]
The mean follows by integration. The excess over the constant background before amplification is \(O(2^vM)\), and after amplification \(O(b2^vM)\). At a contributing centre \(y\), \(|y-p^{-1}p'x_*|\le(a+2)r\) for some \(p,p'\in P\), so \(D_y(r)\ge D_{p^{-1}p'x_*}(r)/(a+3)\) by the triangle inequality. Then \(2^jrD_y(r)\gg2^vJ\). Everywhere \(D_y(r)\ge r\) by the nonzero integral norm of a coordinate. This also bounds the background in (6).

For each evaluation in \(S_u A^2\) at \(x_*\), \(W_2(f\sigma)(px_*)\ge m_r\) since \(W_2(px_*,y)=1\) on \(B(px_*,r)\). Consequently
\[
 (1-4\bar f)g_u q_u b M\le F_{2,t}(x_*)-\mu_2\le4g_u q_u b M .
\]
Use \(b=J^{d/2+o(1)}\) on the prime subsequence in operators.md. Finally integrate the centred norm squared on the disjoint orbit caps as in (3). This gives the bound for \(V_F\) in (7) and the separated large-values bound (3) on every orbit. \(\square\)
