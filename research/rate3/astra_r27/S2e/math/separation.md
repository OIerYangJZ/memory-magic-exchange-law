[PROVED] Let \(R=\mathbb Z[\sqrt2]\), \(F=\mathbb Q(\sqrt2)\), and let \(v_i\) denote the two real embeddings of a quaternion or a vector \(v\). Use the order \(\mathcal O\) of 24B B1, with \(R+Ri+Rj+Rk\subset\mathcal O\subset\tfrac12(R+Ri+Rj+Rk)\). Put
\[
 M(w)=|w_1|^2|w_2|^2,\quad R_w x=w_1xw_1^{-1},\quad
 D_x(r)=\inf_{a\in R^3\setminus\{0\}}|a_2|\big(r|a_1|+|a_1\times x|\big),
 \qquad x\in S^2,\quad 0<r<1.
\]
For
\[
 E_x(r)=\inf_{\substack{w\in\mathcal O\setminus F\\ |R_wx-x|\le4r}} \sqrt{M(w)}
\]
one has \(D_x(r)/(12r)\le E_x(r)\ll D_x(r)/r\), with absolute constants.

Indeed, \(v=\operatorname{Im}w\) satisfies \(2v\in R^3\setminus\{0\}\) and \(2|v_1\times x|=|w_1|\,|R_wx-x|\). Thus
\[
 D_x(r)\le4|v_2|\,(r|v_1|+2r|w_1|)\le12r\sqrt{M(w)}.
\]
Conversely, given \(a\in R^3\setminus\{0\}\), set \(B^2=|a_2|(|a_1|+r^{-1}|a_1\times x|)\ge1\), by the nonzero integral norm of a coordinate of \(a\). Multiplication by a power of the central unit \(1+\sqrt2\) preserves \(B\) and gives
\[
 |a_2|\asymp B,\qquad |a_1|+r^{-1}|a_1\times x|\asymp B .
\]
Put \(s=\lceil |a_1|+r^{-1}|a_1\times x|\rceil\), \(w=s+a\), identifying \(a\) with a pure quaternion. Then \(w\in\mathcal O\setminus F\), \(M(w)\ll B^4\), and \(2|a_1\times x|/|w_1|\le2r\). Infimizing gives the assertion.

[PROVED] For probability area \(\sigma\), define the full return condition
\[
 \mathcal R_T(r)=\{x\in S^2: |R_wx-x|>4r\ \ (w\in\mathcal O\setminus F,\ M(w)\le4T^2)\},\qquad T\ge1.
\]
Then \(\sigma(\mathcal R_T(r)^c)\ll r^2T^3\). There is an absolute \(C>0\) such that \(r^2T^3>C\) implies \(\mathcal R_T(r)=\varnothing\).

For the first inequality multiply each \(w\) by a central unit so that \( |w_i|\ll B=\sqrt T\) for both \(i\). Write \(V=2\operatorname{Im}w\) and \(U\le |V_1|<2U\) dyadically. A nonzero coordinate of \(V\) gives \(U\gg B^{-1}\). The first embeddings of distinct coordinate values whose second embeddings are \(O(B)\) are \(\gg B^{-1}\) apart. Hence
\[
 \#\{V\in R^3: |V_1|<2U,\ |V_2|\ll B\}\ll (1+BU)^3\ll B^3U^3 .
\]
For each \(V\), all returning \(x\) satisfy \( |V_1\times x|/|V_1|\ll rB/U\), a set of area \(O((rB/U)^2)\). Summation over \(B^{-1}\ll U\ll B\) gives \(O(r^2 B^6)\).

For the second assertion let \(B=\sqrt T\), \(a=\lfloor B/2\rfloor\), and fix \(x\). In orthonormal coordinates along \(x,x^\perp\) in the first embedding, take the symmetric box \(Q\subset\mathbb R^6\) with half widths
\[
 B/20,\quad rB/20,\quad rB/20,\quad B/20,\quad B/20,\quad B/20.
\]
The embedding lattice \(\Lambda\) of \(R^3\) has constant covolume \((2\sqrt2)^3\). If \(r^2B^6>C\), then \(B\ge6\) and \(\operatorname{vol}(Q/2)>\operatorname{covol}(\Lambda)\). The average of \(\#((u+\Lambda)\cap Q/2)\) over a fundamental cell exceeds one. Two different points give \(0\ne (v_1,v_2)\in \Lambda\cap Q\) by subtraction. Thus \(w=a+v\in\mathcal O\setminus F\) satisfies
\[
 |w_i|^2\le B^2(1/4+3/400),\qquad M(w)\le4T^2,\qquad
 |R_wx-x|\le\frac{2\sqrt2\,rB}{20a}<4r .
\]
In particular, for \(r=J^{-1}\), \(T=J^\theta\), the complement has measure \(o(1)\) if \(0\le\theta<2/3\), and \(\mathcal R_T(r)=\varnothing\) eventually if \(\theta>2/3\).

[PROVED] Uniformly as \(T\to\infty\), \(0<r<1\),
\[
 \sigma(\mathcal R_T(r)^c)\asymp\min(1,r^2T^3).
\]
Consequently \(\sigma(\mathcal R_{T(J)}(J^{-1})^c)=o(1)\) for \(T(J)\to\infty\) if and only if \(T(J)=o(J^{2/3})\).

Take \(r_0=cT^{-3/2}\) with a fixed \(c>\sqrt C\) from the preceding box argument. At \(r_0\) the return sets cover the sphere. For each noncentral numerator of norm \(M(w)\le4T^2\), put \(s_w=|\operatorname{Im}w_1|/|w_1|\). A nonzero coordinate of \(2\operatorname{Im}w\) gives \(s_w\gg M(w)^{-1/2}\gg T^{-1}\). Thus at \(r_0\) the return set consists of two geodesic caps of angular radius \(\arcsin(2r_0/s_w)=O(T^{-1/2})\), by the displacement identity. There are finitely many rotations after balancing by units. Choose a disjoint subcollection of the covering caps by greedily taking the largest remaining radius and discarding its intersecting caps. The tripled selected caps cover the sphere, so the selected caps have total area \(\gg1\). For \(0<r\le r_0\) shrink each selected radius to \(\arcsin(2r/s_w)\). Its area is at least a constant times \((r/r_0)^2\) times its previous area, by \(1-\cos u\asymp u^2\) and \(\arcsin v\asymp v\) at these radii. Their union is disjoint and consists of returning centres. For \(r\ge r_0\) use the covering at \(r_0\).

[PROVED] For \(r\le\delta\le1\),
\[
 \sigma\{x:D_x(r)\le\delta\}\ll\delta^3/r .
\]
Indeed such an \(x\) admits \(a\ne0\) with \(H=|a_1||a_2|\in[1,2\delta/r]\) and \( |a_1\times x|/|a_1|\le2\delta/H\). For \(U\le H<2U\), balance \(a\) by a central unit to have \( |a_i|\ll\sqrt U\). Coordinate separation as above gives \(O(U^3)\) triples. Each contributes area \(O(\delta^2/U^2)\). Summation over dyadic \(U\le2\delta/r\) proves the bound.

[PROVED] If \(\delta/r\to\infty\), \(r\le\delta\le1\), then
\[
 \sigma\{x:D_x(r)\le\delta\}\asymp \min(1,\delta^3/r).
\]
For the lower bound put \(T=\delta/(24r)\). Each return in \(\mathcal R_T(r)^c\) gives \(D_x(r)\le24rT=\delta\). Apply the two-sided area estimate.

[PROVED] For one primitive odd sphere of ideal \(\mathfrak m=(m)\), \(M={\rm N}\mathfrak m\to\infty\), the set where two distinct representative rotations send \(x\) within \(4r\) of each other has area \(\ll_\epsilon r^2 M^{2+\epsilon}\) for each \(\epsilon>0\). In particular the separation of this single sphere of degree \(M^{1+o(1)}\) holds outside a set of area \(o(1)\) when \(M\le J^{1-\epsilon}\), \(r=J^{-1}\), for fixed \(\epsilon>0\).

Indeed for all integral numerators of one reduced norm \(n\) with \(V=|{\rm N}n|\), noncentrality gives \(s_w\gg V^{-1/2}\). For dyadic \(u/2<s_w\le u\) one has \(|R_wz-z|\le2u\). The pole coordinate count of 24B B7 (also the proof of transfer.md (6), before imposing primitivity) bounds their number by \(O_\eta(V^\eta(1+Vu^2))\). The area for each \(w\) is \(O(r^2/s_w^2)\), hence their total area over all dyadic \(u\) is \(O_\eta(r^2V^{1+2\eta})\). For any collision use \(w=\bar w_1 w_2\), \(n=m^2\), \(V=M^2\), where distinct rotations give a noncentral \(w\). This argument tests only quotients of the chosen representatives.

[PROVED] Let \(0<d\le1/10\), \(\beta=5/2+d\), \(N=2^t=J^\beta\), \(r=J^{-1}\), \(L_0=J^{d/4}\). For the S2 kernel \(K_t=K^{(2)}[S_t]\) of 26Z (2), define
\[
 T=J^{3/8-d/2},\qquad
 \mathcal B_t=\{x:D_x(r)>J^{-1/2-3d/2}\}.
\]
Then, for all large \(t\),
\[
 \mathcal B_t\subset\mathcal R_T(r),\qquad
 \sigma(\mathcal B_t^c)\asymp J^{-1/2-9d/2},\qquad
 \sup_{x\notin\mathcal R_T(r)} K_t(x)\le J^{7/8+d+o(1)}.
\]
Indeed a return of norm \(M(w)\le4T^2\) gives \(D_x(r)\le24rT\). Here
\[
 24rT/J^{-1/2-3d/2}=24J^{-1/8+d}=o(1),\qquad
 K_t(x)\ll N^{o(1)}(1+NL_0^2rD_x(r))
 \ll J^{\beta+d/2-2+3/8-d/2+o(1)}
\]
in the presence of a return, by the checked 26Z (2). The area estimate follows with \(\delta=J^{-1/2-3d/2}\).

[PROVED] For each \(T\to\infty\) there is a family \(\mathcal I_T\) of distinct odd ideals of \(R\) with norms \(M\in[T,2T]\) whose primitive Hecke spheres supply
\[
 b_T=\sum_{\mathfrak m\in\mathcal I_T}d_{\mathfrak m}=T^{2+o(1)},\qquad
 d_{\mathfrak m}=\prod_{\mathfrak p^e\parallel\mathfrak m}(1+1/\mathrm N\mathfrak p)(\mathrm N\mathfrak p)^e
\]
rotations, one representative of each left Clifford coset. Their images of any \(x\in\mathcal R_T(r)\) are pairwise at chord distance \(>4r\).

Take \(\mathcal I_T\) to be the principal ideals \( (m)\) of \(m\in1+2R\) with both embeddings in \( [\sqrt T,\sqrt{3T/2}]\). This square contains \(\asymp T\) points of the affine lattice, by tiling with bounded fundamental cells and bounding its boundary strip by \(O(\sqrt T)\) cells. Each ideal occurs \(O(1)\) times since ratios of two generators for it are units with both embeddings in a fixed bounded interval. The primitive sphere description of checked 24B L3 gives the displayed degrees by counting \( (q+1)q^{e-1}\) vertices at distance \(e\ge1\) in each local tree. Also \(M\le d_{\mathfrak m}\ll_\epsilon M^{1+\epsilon}\) since \(1+1/q\le q^\epsilon\) away from the finitely many primes of bounded norm. Distinct vertices give distinct projective rotations since primitive local distances label their norm ideal, and the left cosets for a fixed ideal are distinct by the primitive correspondence (24B L3, by quaternion conjugation for left cosets). For distinct representatives \(u,v\), the numerator \(\bar u v\in\mathcal O\setminus F\) has \(M(\bar u v)=M(u)M(v)\le4T^2\), hence \( |R_ux-R_vx|=|x-R_{\bar u v}x|>4r\).

[PROVED] Write \(K_t^{(a)}=K^{(a)}[S_t]\), \(q_t=2N-1\), \(b_0=\sum_{L_0\le\mathrm N\mathfrak p\le2L_0}(1+\mathrm N\mathfrak p)\) over the odd prime ideals, \(m_s=s^2/4\). For each \(4r\)-separated set \(Y\subset S^2\) and \(h\ge2q_t b_0m_{3r}\),
\[
 \#\{y\in Y:K_t^{(2)}(y)\ge h\}\ll (1+t)^4N/h^2 .
\]
Indeed for \(y'\in B_r(y)\), cap inclusion and the nonnegative rotation sums give \(K_t^{(3)}(y')\ge K_t^{(2)}(y)\). The \(B_r(y)\) are disjoint. By checked 26Z (3),
\[
 \#\{y\in Y:K_t^{(2)}(y)\ge h\}\,(h/2)^2m_r
 \le\|K_t^{(3)}-q_tb_0m_{3r}\|_2^2\ll (1+t)^4Nr^2 .
\]
For \(h=J^{1-o(1)}\), \(q_tb_0m_{3r}\le J^{1/2+3d/2+o(1)}=o(h)\). Thus with \(Y\) the preceding orbit of \(x\in\mathcal B_t\),
\[
 \#Y=J^{3/4-d+o(1)},\qquad
 \#\{y\in Y:K_t^{(2)}(y)\ge h\}\le J^{1/2+d+o(1)},\qquad
 \frac{\#\{y\in Y:K_t^{(2)}(y)\ge h\}}{\#Y}\le J^{-1/4+2d+o(1)} .
\]

[PROVED] Put \(\delta=J^{-1/2-3d/2}\), \(T_* = \delta/(48r)\), so \(T_*\asymp J^{1/2-3d/2}\). There is an absolute \(C_*>1\) such that for all sufficiently large \(t\),
\[
 \mathcal B_t\subseteq\mathcal R_{T_*}(r),\qquad
 \mathcal B_t\setminus\mathcal R_{C_*T_*}(r)\ne\varnothing.
\]
The first inclusion uses \(24rT_*<\delta\). Since \(\delta/r\to\infty\) and \(\delta^3/r\to0\), the two-sided area estimate for \(D_x\) gives
\[
 \sigma\{\delta<D_x(r)\le A\delta\}\gg\delta^3/r
\]
for a sufficiently large absolute \(A\), by subtracting the upper bound at \(\delta\) from the lower bound at \(A\delta\). At such points \(E_x(r)\ll A\delta/r\), so a noncentral return has \(\sqrt{M(w)}\le2C_*T_*\) for sufficiently large \(C_*\).

For \(Y_H(x)\) the representatives of \(\mathcal I_H\) applied to \(x\), uniformly for \(x\in\mathcal B_t\),
\[
 \#Y_{T_*}(x)=J^{1-3d+o(1)},\qquad
 \left(\frac{1}{\#Y_{T_*}(x)}\sum_{y\in Y_{T_*}(x)} K_t^{(2)}(y)^2\right)^{1/2}
 \le J^{3/4+2d+o(1)}.
\]
Indeed the disjoint balls and the centred estimate give a bound by \(q_t b_0m_{3r}+O((1+t)^2\sqrt{N/\#Y_{T_*}})\). The exponents are \(1/2+3d/2\) and \((\beta-1+3d)/2\). For \(H=J^{2/3}/\log J\), the same separated-set count at level \(J\) instead gives
\[
 \sigma(\mathcal R_H^c)\asymp(\log J)^{-3},\qquad
 \#Y_H(x)=J^{4/3+o(1)},\qquad
 \frac{\#\{y\in Y_H(x):K_t^{(2)}(y)\ge J\}}{\#Y_H(x)}
 \le J^{-5/6+d+o(1)}\quad(x\in\mathcal R_H).
\]
