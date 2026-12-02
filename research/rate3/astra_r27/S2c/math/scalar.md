[PROVED] Fix \(0<d\le1/10\). For each integer \(t\ge1\) put
\[
 \beta=5/2+d,\quad N=2^t=J^\beta,\quad r=J^{-1},\quad L=J^{d/4},
 \quad W=J^{1+3d/2},\quad n=\lfloor(9/4)\log_2 J\rfloor.
\]
On the Clifford-invariant subspace of \(L^2(S^2,\sigma)\) with probability area, let \(A=\sum_{L\le N\mathfrak l\le2L}H_{\mathfrak l}\) be the odd prime sum, \(A1=b1\), \(b\asymp L^2/\log L\). Write \(T_j=H_{\mathfrak P^j}\), \(T_0=I\), \(e_0=1\), \(e_j=3\cdot2^{j-1}\) for \(j\ge1\), \(P_0 f=\int f\,d\sigma\). Define
\[
 D=\sum_{j=0}^n2^{-j/2}T_j,\quad D1=s1,\quad
 S^*=WD+(q_t-Ws)P_0,\quad q_t=2N-1 .
\]
For all sufficiently large \(t\), \(S^*\) is positive on nonnegative functions, self-adjoint, commutes with every spherical Hecke operator, and satisfies
\[
 S^*1=q_t1,\qquad \|S^*(I-P_0)\|_{2\to2}\ll W(1+n)^2=o(\sqrt N).
\]
Indeed \(s=\sum_{j=0}^n 2^{-j/2}e_j\asymp J^{9/8}\) and \(1+3d/2+9/8<\beta\). With \(S_j\) the true dyadic parity ball and \(S_{-1}=S_{-2}=0\), \(T_j=S_j-S_{j-2}\). The checked bound \(\|S_j(I-P_0)\|\le (j+1)2^{j/2}\) (24B L5) gives \(\|D(I-P_0)\|\ll(1+n)^2\). Here \(W/\sqrt N=J^{-1/4+d}\).

[PROVED] Put \(B_{y,h}=\Pi_C\mathbf1_{B(y,h)}\), \(m_h=h^2/4\), and for \(x,y\in S^2\) define
\[
 V_c(x,y)=\big[(DA^2/b)B_{y,cr}\big](x),\qquad
 U(x,y)=\frac{\langle B_{x,2r},DA^2 B_{y,r}\rangle}{b m_r},
\quad F(x,y)=\frac{\langle B_{x,2r},S^* A^2 B_{y,r}\rangle}{b m_r}.
\]
For all sufficiently large \(t\), uniformly in \(x,y\), and for \(c\in\{1,3,4\}\),
\[
 \begin{gathered}
 V_c(x,y)=V_c(y,x),\qquad
 \nu_c:=\int V_c(x,y)\,d\sigma(x)=sbm_{cr},\qquad
 \|V_c(\cdot,y)-\nu_c\|_2\ll(1+n)^2r,\\
 F=B+WU,\qquad B=(q_t-Ws)b m_{2r}\asymp J^{1/2+3d/2}/\log J,
 \qquad \mu:=\int F(x,y)\,d\sigma(x)=q_t b m_{2r},\\
 0\le U(x,y)\le V_3(x,y)\ll(1+n)^2,\qquad U(y,y)\ge1/24,\\
 \|F(\cdot,y)-\mu\|_2\ll W(1+n)^2 r .
 \end{gathered}                                                     \tag{1}
\]
Indeed in \(A^4\) a contraction on an odd local tree pairs two equal prime labels at cost at most \(2L+1\), with at most two contractions. With \(p\) prime labels, the sum of the coefficients of the primitive Hecke operators is \(O(p^4+p^3L+p^2L^2)=O(b^2)\) (26Z (3)). Each ideal has at most four prime factors with multiplicity and norm \(\le(2L)^4\). For all \(y\), all \(1\le c\le4\), \(8cr(2L)^4<1\) eventually. By the first alternative of 24B B2, the number of integral numerators of any one such norm returning \(y\) within \(2cr\) is \(O(1)\). Hence by the rotation formula of 24B L4,
\[
 \|(A^2/b)B_{y,cr}\|_2^2=b^{-2}\langle B_{y,cr},A^4 B_{y,cr}\rangle\ll r^2 .
\]
Self-adjointness and commutation with the rotation-invariant cap convolution give symmetry of its kernel \(V_c\). The norm bound for \(D(I-P_0)\) gives (1) for \(V_c\). The radius-\(2r\) cap convolution in \(U\) has norm at most \(m_{2r}=4m_r\). The positive rotation expansion gives
\[
 U(x,y)\le V_3(x,y)\le V_4(x',y)\qquad (|x-x'|\le r).
\]
Thus \((V_3(x,y)-\nu_4)_+\,\sqrt{m_r}\le\|V_4(\cdot,y)-\nu_4\|_2\), with \(\nu_4\ll J^{-7/8+d/2}\). Finally \(D\ge I\), \(A^2\ge bI\) on nonnegative functions and \(\langle B_{y,2r}, B_{y,r}\rangle\ge m_r/24\).

[PROVED] For every sufficiently large \(t\), every \(x,y\in S^2\) and every integer \(h\ge1\),
\[
 T_{2h}F(\cdot,y)(x)\ge2^h F(x,y),\qquad
 (A^2-bI)F(\cdot,y)(x)\ge(b-1)F(x,y).
                                                                    \tag{2}
\]
For \(4h\le n\) the trivalent-tree kernel of \(D\) relative to its root is \(f(j)=2^{-j/2}\mathbf1_{j\le n}\). At depth \(2h\le j\le n\) the ancestor \(2h\) edges inward contributes \(2^h f(j)\). At depth \(j<2h\) all \(e_{2h}\) endpoints have depth at most \(j+2h\le n\) and contribute at least \(2^{-h}f(j)\) each. Thus \(T_{2h}D\ge2^h D\) on nonnegative functions by the local Hecke multiplication, and \(e_{2h}\ge2^h\) for the constant term. For \(4h>n\), \(T_{2h}F\ge e_{2h}B\), and \(2^h B\gg J^{1/16}W/\log J\gg\sup F\) by (1). For the odd prime product of trees, \(A\) is the adjacency matrix of a simple \(b\)-regular graph. At \(u\ne v\), inserting a backtrack at either end of a length-two path gives disjoint families, hence \((A^4)_{uv}\ge2b(A^2)_{uv}\). At \(u=v\),
\[
 (A^4)_{uu}=b^2+\sum_{v\ne u}(A^2)_{uv}^2
 \ge b^2+\sum_{v\ne u}(A^2)_{uv}=2b^2-b.
\]
Thus \((A^2-bI)A^2\ge(b-1)A^2\) coefficientwise, giving (2) by commutation and positivity.

[PROVED] For each \(t\) sufficiently large, \(y\in S^2\), \(\xi\ge0\), the set \(\{x:F(x,y)>J^{1+\xi}\}\) has a cover by
\[
 O\big((1+n)^4 J^{3d-2\xi}\big)
\]
chord balls of radius \(r\). On the disjoint radius-\(r/3\) caps about any maximal \(r\)-separated subset, \(V_4(\cdot,y)-\nu_4\gg J^{1+\xi}/W\) by (1), since \(B=o(J)\), \(\nu_4=o(J/W)\). Integration gives the count. In particular for any sequence \((y_t)\), the measure at \(\xi=0\) is \(\ll(1+n)^4 J^{-2+3d}\), and the limsup at \(\xi=0\) has Hausdorff dimension at most \(3d\), since \(J=2^{t/\beta}\).

[PROVED] Write \(R=\mathbb Z[\sqrt2]\), \(v'\) for componentwise conjugation, \(H(v)=|v||v'|\), and
\[
 D_x(r)=\inf_{v\in R^3\setminus\{0\}} H(v)(r+|v\times x|/|v|).
\]
For every \(r\le T\le J^{-1/2}\), \(E(T)=\{x:D_x(r)\le T\}\) has an \(r\)-cover of cardinality \(O((JT)^3)\). Indeed \(H(v)\ge1\) by the norm of a nonzero coordinate. In \(H(v)\in[B_0,2B_0)\) rescale by a unit power of \(1+\sqrt2\) to make both lengths \(O(\sqrt{B_0})\). The rank-six embedding lattice then gives \(O(B_0^3)\) possible directions. For the infimum \(\le T\) take a vector giving value \(\le2T\). Its dyadic \(B_0\) satisfies \(B_0\le 2JT\), and \(x\) is in one of two caps of radius \(O(T/B_0)\) about the direction. Each cap is covered by \(O((1+JT/B_0)^2)\) radius-\(r\) caps by area packing. Summing \(B_0^3(1+JT/B_0)^2\) over dyadic \(B_0\le2JT\) proves the bound.

[PROVED] For each fixed \(0<d\le1/10\), for \(\sigma\)-almost every single marked source \(y\in S^2\), there exists an integer \(t_0(d,y)\) such that for all integers \(t\ge t_0(d,y)\)
\[
 \begin{gathered}
 \forall x\in S^2:\qquad F(x,y)\ll(1+n)^2\{1+NL^2rD_x(r)\},\\
 W/24\le F(y,y)\ll(1+n)^2W,\qquad
 y\in\mathcal R_t,\qquad D_y(r)>J^{-1/2-3d/2},
 \end{gathered}                                                     \tag{3}
\]
where \(\mathcal R_t\) is the nonresonant set of 24B L2.

Take \(T=2^{-k}J^{-1/2}\), \(k\ge0\) with \(T\ge r\), and fix the preceding \(r\)-cover of \(E(T)\). At each cover centre \(x_i\), by (1), symmetry, and \(\nu_4=o(J^{-1/2})\),
\[
 \sigma\{y:V_4(x_i,y)>\sqrt J\,T\}
 \ll(1+n)^4 J^{-3} T^{-2}.
\]
The union over these centres and thresholds has measure
\(\ll (1+n)^4\sum_k T\ll(1+n)^4 J^{-1/2}\), summable in \(t\). Off the union, for \(r\le D_x(r)\le J^{-1/2}\) choose \(D_x(r)\le T<2D_x(r)\) from the list. The cap inclusion gives \(U(x,y)\le V_4(x_i,y)\le2\sqrt J D_x(r)\). For \(D_x(r)>J^{-1/2}\) use (1). Since \(W\sqrt J=NL^2r\) and \(B\ll NL^2r^2\), the first bound of (3) follows eventually for almost every \(y\), by the tail union bound. In particular \(D_y(r)\gg J^{-1/2}/(1+n)^2\) by the diagonal lower bound. If \(|R_w y-y|\le4r\) for a noncentral \(w\) of norm \(M=|\mathrm N\operatorname{nrd}(w)|\le4L^2\), set \(a=2\operatorname{Im} w\in R^3\). Then \(|a||a'|\le4\sqrt M\) and \(|a\times y||a'|=\sqrt{\operatorname{nrd}(w)}|R_w y-y||a'|\le8r\sqrt M\). Thus \(D_y(r)\ll rL=o(J^{-1/2}/(1+n)^2)\), a contradiction.

[PROVED] For \(x\in\mathcal R_t\) write \(u_x=(I-P_0)AB_{x,2r}/\|(I-P_0)AB_{x,2r}\|_2\). Define \(v_y\) by the same normalization at radius \(r\). For the sources in (3), eventually
\[
 \frac{\langle u_y,S^* v_y\rangle}{\sqrt N}=J^{-1/4+d+o(1)} .
\]
Indeed \(\|(I-P_0)AB_{y,h}\|_2^2=bm_h/24-b^2m_h^2\) for \(h=r,2r\) by nonresonance and 24B L4. Thus \(F(y,y)-\mu=(1/12+o(1))\langle u_y,S^*v_y\rangle\). Equations (1)–(3), the genuine spherical correspondences on \(S^2\), their commutation, and the stated exceptional-cover bounds consequently admit this baseline exponent with the pair \((S^*,y)\) in place of \((S_t,z)\).
