[PROVED] \(0<d\le 1/10,\quad \beta=5/2+d,\quad N=2^t=J^\beta,\quad r=J^{-1},\quad L=J^{d/4}.\)
Put \(n=\lfloor(5/2)\log_2 J\rfloor,\ u=t-n,\ q_k=2^{k+1}-1,\ e_k=2^{-2k/5}\).
Write \(z=\mathbf k\in S^2\) for the quaternion axis, \(\pi(q)=qz\bar q\) on \(S^3\), \(m_s=\sigma(B_s)=s^2/4\) for probability area and chord distance, and
\[
 f_r(y,p)=m_r^{-1}\sigma(B(y,2r)\cap B(p,r)),\qquad
 C_n(y,s)=\#(D_n\cap B(y,s)).
\]
Let \(S_k=24^{-1}\sum_{g\in G_k}R_g\) be the dyadic parity ball, \(A=\sum_{L\le {\rm N}\mathfrak l\le2L}H_{\mathfrak l}\) the odd prime sum, and write its square as a Clifford bi-invariant rotation measure \(\sum_{h\in H}c_h\delta_h\), with \(c_h>0\). Identify rotations with their actions on points. Then
\[
 \sum_h c_h=b^2,\qquad A\mathbf1=b\mathbf1,\qquad b=J^{d/2+o(1)},\qquad
 \#H\ll b^2,\qquad |G_u|=24q_u\asymp J^d,\qquad
 V=\{(hj)^{-1}:h\in H,\ j\in G_u\},\quad |V|\ll J^{2d}.
 \tag{1}
\]
For \(F=\mathbb Q(\sqrt2),\ R=\mathbb Z[\sqrt2]\), write
\[
 H(a)=|a||a^\bullet|,\quad d_y(a)=|a\times y|/|a|,\quad
 D_y(s)=\inf_{0\ne a\in R^3}H(a)(s+d_y(a)),\quad M(w)=|{\rm N}_{F/\mathbb Q}{\rm nrd}(w)|.
\]
Use \(\mathcal R=\{x:|R_wx-x|>4r\ (w\in\mathcal O\setminus F,\ M(w)\le4L^2)\}\) and \(\mathcal U=\mathcal R\cap\{D_x(r)>J^{-1/2-3d/2}\}\).
By 24B L3–L5 and 26Z (1)–(2),
\[
 \begin{split}
 K_t(x)&=\frac1{24b}\sum_{h\in H}c_h\sum_{g\in G_t}f_r(x,hgz),\qquad
 K_t(x)=q_tb m_{2r}+c_x\sqrt N\,a_t(x)\quad(x\in\mathcal R),\\
 c_x&=1/6+o(1),\qquad q_tb m_{2r}=J^{1/2+3d/2+o(1)},\qquad
 K_t(x)\le J^{o(1)}(1+NL^2rD_x(r)).
 \end{split}                                                       \tag{2}
\]
Indeed \(A^2=bI+\sum_{\mathfrak l}H_{\mathfrak l^2}+\sum_{\mathfrak l\ne\mathfrak q}H_{\mathfrak l\mathfrak q}\) on Clifford invariants. The rotation weights of each nonidentity summand are multiples of \(1/48\), and the identity can be averaged over the 24 Cliffords. This gives the support bound in (1). Commutation with \(S_t\), Clifford bi-invariance and integration of the two indicators give the first equality of (2).

[PROVED] There are subsets \(E_j\subset G_n\) with \(G_t=\bigsqcup_{j\in G_u}j E_j\). For each \(h,j,x\) put \(y=(hj)^{-1}x\). Cover \(B(y,3r)\) by \(O(1)\) caps of radius \(e_n\asymp r\), ordered arbitrarily. For \(g\in E_j\) with \(gz\in B(y,3r)\), assign \(g\) to the first covering cap containing \(gz\), and assign one of its two quaternion signs once and for all. In each covering cap take the phase intervals of 26Y, phase (1), at depth \(n\). Denote the cells, indexed also by covering cap, by \(F'\). Let \(a_{hjF'}(x)\) count the assigned signs, and put
\[
 k_{hjF'}(x)=\sum_{g\ {\rm assigned\ to}\ F'} f_r(y,gz),\qquad
 0\le k_{hjF'}\le a_{hjF'},\qquad
 K_t(x)=\frac1{24b}\sum_{h,j,F'}c_h k_{hjF'}(x).
 \tag{3}
\]
Uniformly in the rows \((h,j,x)\),
\[
 \#\{F'\}\ll J,\qquad \sum_{F'}a_{hjF'}^4\le J^{1+o(1)},\qquad
 \sum_{F':\ a_{hjF'}\ge J^s} k_{hjF'}\le J^{1-3s+o(1)}\quad(s\ge0).
 \tag{4}
\]
Indeed each endpoint of tree distance \(\le t\) and parity \(t\) admits a walk of length \(t\). Cutting it after \(u\) steps and lifting the intermediate vertex gives a factorization in \(G_uG_n\), including the choices in the Clifford stabilizer. Choose one factorization per rotation and set \(E_j=\{j^{-1}g:g\text{ chooses }j\}\). The weight vanishes for \(|gz-y|>3r\). Each assigned set in any covering cap is a subset of the actual signed depth-\(n\) shell in that cap. Its fourth moment is bounded by \(2^{2n/5+o(n)}\) by 26Y, phase (1). Now \(a\mathbf1_{a\ge J^s}\le J^{-3s}a^4\).

[PROVED] Uniformly for \(0<r\le T\le1\),
\[
 \sigma\{y:D_y(r)\le T\}\ll T^3/r,\qquad
 D_{y'}(r)\le (1+|y-y'|/r)D_y(r).                                    \tag{5}
\]
For any integral quaternion \(w\ne0\),
\[
 (16M(w))^{-1}D_x(r)\le D_{R_wx}(r)\le16M(w)D_x(r).
 \tag{6}
\]
If \(w\notin F\), then
\[
 D_y(r)\ll\sqrt{M(w)}(r+|R_w y-y|).                                   \tag{7}
\]
Indeed \(H(a)\ge1\) by a nonzero integral coordinate. Multiplication by powers of \(1+\sqrt2\) balances the two lengths within a fixed ratio. For \(Q\le H(a)\le2Q\) the resulting representatives lie in a ball of radius \(O(\sqrt Q)\) in the rank-six embedding lattice, giving \(O(Q^3)\) representatives. For \(D_y(r)\le T\) use \(H(a)(r+d_y(a))\le2T\). Then \(Q\le2T/r\) and the area for each direction is \(O((T/Q)^2)\), including its opposite. Summation over dyadic \(Q\) gives (5). The second inequality in (5) follows from \(|d_y(a)-d_{y'}(a)|\le |y-y'|\). For (6), \(4wa\bar w\in R^3\) has height \(16M(w)H(a)\) and rotated direction. Apply the upper bound also to \(\bar w\). For (7) take \(a=2\operatorname{Im}w\) and use \(2|\operatorname{Im}w\times y|=\sqrt{\operatorname{nrd}w}\,|R_wy-y|\) as in 24B L1.

[PROVED] Let \(b_0\) be the real root of \(X^3-X-1\) and \(x_*=(b_0^2-1,b_0,1)/|(b_0^2-1,b_0,1)|\). At this fixed centre,
\[
 x_*\in\mathcal U,\qquad
 \min_{v\in V}D_{vx_*}(r)\gg J^{-1/3-3d/2},\qquad
 \min_{v\in V}2^n rD_{vx_*}(r)\gg J^{1+1/6-3d/2}\ge J^{1+1/60}
 \quad(t\gg1).                                                        \tag{8}
\]
Moreover
\[
 \sigma\{x:\min_{v\in V}D_{vx}(r)\le J^{-1/2-3d/2}\}
 \ll J^{-1/2-5d/2}.                                                     \tag{9}
\]
The inequality \(H(a)^3d_{x_*}(a)^2\gg1\) of 24C C1 follows since the norm of \(a_0+a_1b_0+a_2b_0^2\) is a nonzero integer, and the two nonreal factors over the first place vanish on the line of \(x_*\) as linear functionals in \(a\). Thus \(D_{x_*}(r)\gg\inf_H(Hr+H^{-1/2})\gg r^{1/3}\). By (7) an excluded rotation would give \(D_{x_*}(r)\ll Lr\). Each \(v\in V\) has an integral representative of \(M\ll 2^u L^2\ll J^{3d/2}\), by multiplying the norm representatives in 25D D0.3 and 24B L3, using conjugation for inversion. Apply (6). Equation (9) follows by rotation invariance, (1) and (5).

[PROVED] Write
\[
 \mathcal B=\big\{x:\inf_{0\ne a\in R^3} H(a)^{3/2}d_x(a)>0\big\}.
 \qquad \dim_{\rm H}\mathcal B=2.                                       \tag{10}
\]
In a fixed compact projective chart \((s_1,s_2)\mapsto(s_1,s_2,1)/|(s_1,s_2,1)|\), all projective directions of height \(\le Q\) in twice a square of side \(\ell\) lie on a line if \(Q=c\ell^{-2/3}\) for sufficiently small absolute \(c>0\). Indeed three independent vectors there have
\[
 1\le|{\rm N}\det(a_1,a_2,a_3)|\ll Q^3\ell^2<1.
\]
The first determinant uses two transverse differences of unit directions, the second the product of the conjugate lengths. Subdivide each retained square into \(B^2\) equal squares for a fixed large integer \(B\). Delete children at distance \(\le 2\ell/B\) from the line, at most \(CB\) children. Retain exactly \(m=B^2-\lceil CB\rceil\) of the others. Directions outside the doubled parent have projective distance \(\gg\ell\) from its children. Thus every point retained indefinitely has \(d_x(a)\gg_B H(a)^{-3/2}\), by taking the first level with \(c\ell^{-2/3}\ge H(a)\). A ball of radius at most \(B^{-j}\) meets \(O(1)\) level-\(j\) squares, so equal mass subdivision bounds the mass of every radius-\(s\) ball by \(O_B(s^{\log m/\log B})\). Summing over covers and letting \(B\to\infty\) proves (10).

[PROVED] For \(0\le\alpha<1/4-d\) there is a set \(X_{d,\alpha}\subset S^2\) with
\[
 \begin{split}
 \dim_{\rm H}(S^2\setminus X_{d,\alpha})&\le
 2-\frac{1/2-2d-2\alpha}{1+\alpha},\qquad \dim_{\rm H}(X_{d,\alpha}\cap\mathcal B)=2,\\
 \max_{v\in V}\big|C_n(vx,3r)-6q_n m_{3r}\big|&\ll J^{1/2-\alpha}
 \qquad (x\in X_{d,\alpha},\ t\ge t_0(x)).
 \end{split}
 \tag{11}
\]
Put \(X_d=X_{d,0}\). For fixed \(x\in X_d\cap\mathcal B\), eventually \(x\in\mathcal U\) and
\[
 K_t(x)\le J^{1/2+3d/2+o_x(1)},\qquad
 a_t(x)\le J^{-3/4+d+o_x(1)}.                                          \tag{12}
\]
Let \(B_{z,s}\) be the Clifford average of \(\mathbf1_{B(z,s)}\). The four rotations over each state and the supplied dyadic operator estimate of 24B L5 used in 26Z (3) give
\[
 C_n(\cdot,s)=6S_n B_{z,s},\qquad
 \|C_n(\cdot,s)-6q_n m_s\|_2
 \le 6(1+n)2^{n/2}\|B_{z,s}-m_s\|_2
 \le 6(1+n)2^{n/2}\sqrt{m_s}.
\]
Take \(s_0=rJ^{-\alpha}\) and let \(E_t\) be the set where the maximum in (11) exceeds \(B J^{1/2-\alpha}\) for a sufficiently large absolute \(B\). For \(|y-x|\le s_0\),
\[
 C_n(vy,3r-s_0)\le C_n(vx,3r)\le C_n(vy,3r+s_0),\qquad
 6q_n|m_{3r\pm s_0}-m_{3r}|\ll J^{1/2-\alpha}.
\]
Chebyshev at both radii, rotation invariance and (1) bound the area of the \(s_0\)-neighbourhood of \(E_t\) by \(O((1+n)^2J^{-1/2+2d+2\alpha})\). A maximal disjoint packing at radius \(s_0/3\) thus gives a cover by \(O((1+n)^2s_0^{-2}J^{-1/2+2d+2\alpha})\) balls of radius \(s_0\). Sum their Hausdorff contents using \(J=2^{t/\beta}\) and take \(X_{d,\alpha}=S^2\setminus\limsup_t E_t\). Equation (10) gives the intersection dimension. For \(x\in\mathcal B\), \(D_x(r)\gg_x r^{1/3}\) implies \(x\in\mathcal U\) eventually by (7). Equations (1)–(3) and the four rotations over each state give (12).

[PROVED] For the two pole controls at \(8\mid k\), let \(Q=2^k,\ e=Q^{-2/5}\), and fix \(0<c<1\) in \(\rho_k\). Their respective pole masses in state normalization are at least \(\lambda=\sqrt Q\) and \(\lambda=1+3c\sqrt Q/(k+3)\) by 25D D0.4a. For every positive lift and its phase masses \(a^*_{F'}\) above the pole cap,
\[
 \sum_{F'}(a^*_{F'})^4
 \ge \lambda^4/(\#\{F'\})^3\gg_c Q^{4/5}/(k+3)^4,\qquad
 1+QeD_z(e)=1+Qe^2=1+Q^{1/5}.
 \tag{13}
\]
Indeed \(\#\{F'\}\asymp Q^{2/5}\), \(D_z(e)=e\), and Hölder applies to the pole atom. Both the critical fourth moment and the cap bound from L1 with \(w=z\) fail.

[PROVED] Put \(V_\Delta=G_u^{-1},\ V_{\mathrm o}=V\setminus V_\Delta\), and
\[
 \omega(v)=\frac1{24b}\sum_{h,j:\,(hj)^{-1}=v}c_h .
\]
Uniformly for \(x\in\mathcal U\),
\[
 \min_{v\ne v'\in V}|vx-v'x|\gg J^{-1/2-3d},\qquad
 \omega(v)=1/24\ (v\in V_\Delta),\qquad
 \omega(v)\ll b^{-1}\ (v\in V_{\mathrm o}).                              \tag{13a}
\]
In particular any subset \(P\subset D_n\) contributes to (3) at most
\[
 O\!\left(
 \#\{p\in P:\operatorname{dist}(p,V_\Delta x)\le3r\}
 +b^{-1}\#\{p\in P:\operatorname{dist}(p,V_{\mathrm o}x)\le3r\}
 \right).
\]
Indeed a quotient of distinct rotations in \(V\) has \(M\ll J^{3d}\). Apply (7) with \(D_x(r)>J^{-1/2-3d/2}\) and \(r=o(J^{-1/2-3d})\). At each odd prime, \(j\in G_u\) fixes the local base vertex. Hence \(hj\) determines the local distances of \(h\), thus the primitive odd ideal \(\mathfrak a\) in 24B L3. For \(\mathfrak a=(1)\), the only term is \(bI\), with \(c_h=b/24\) for \(h\) Clifford. Each \(v\in V_\Delta\) has exactly 24 such pairs. Otherwise \(\mathfrak a\) occurs at most twice in \(A^2\), and two numerators of a fixed norm \(m\) giving the same rotation differ by sign. Hence \(c_h\le 1/12\). In two factorizations of the same rotation choose representatives \(wj,w'j'\) of common norm \(mn_u\), with \((m)\) odd, \(n_u\) the common dyadic norm and signs chosen to give equality. Then \(w^{-1}w'=jj'^{-1}\in m^{-1}\mathcal O\cap n_u^{-1}\mathcal O=\mathcal O\) has norm one, giving at most 24 projective factorizations. This proves the weight bounds. The incidence bound follows since the \(3r\)-caps about distinct \(vx\) are disjoint for large \(t\) and at most four suffix rotations have a given pole image.

[PROVED] \(\mathrm{(i)}\quad\) For a row \((h,j,x)\) of (3), put
\[
 \begin{split}
 y&=(hj)^{-1}x,\qquad o_{hj}=\#\{F':a_{hjF'}>0\},\qquad T=J^{1-3d/2},\\
 B_y(w)&=r^2|v_1||v_2|+|R_wy-y|^2 n_1|v_2|/|v_1|,\qquad
 v_i=\sigma_i(\operatorname{Im}w),\quad n_1=\sigma_1(\operatorname{nrd}w),\\
 U_{hj}(x)&=\min\{C_n(y,3r),\ 1+2^n rD_y(r),    1+2^n\inf_{w\in\mathcal O\setminus F} B_y(w),\ J^{1/4}o_{hj}^{3/4}\},\\
 W_t(x)&=\frac1{24b}\sum_{\substack{h,j:\ U_{hj}(x)>T}} c_h
       \sum_{F':\ 0<a_{hjF'}(x)<J^{d/2}} k_{hjF'}(x).
 \end{split}
 \tag{14}
\]
Then
\[
 \boxed{\quad 0\le K_t(x)-W_t(x)\le J^{1+o(1)}\quad(x\in S^2).\quad}
 \tag{15}
\]
Every retained row has \(C_n((hj)^{-1}x,3r)>J^{1-3d/2}\) and \(o_{hj}>J^{1-2d}\). Uniformly,
\[
 K_t(x)\le J^{1+3d/2+o(1)},\qquad
 \sup_{\mathcal R}a_t\le J^{-1/4+d+o(1)},\qquad
 \sup_{\mathcal R\setminus\mathcal U} K_t\le J^{1+o(1)}.
 \tag{16}
\]
Indeed 24C C1 with \(D_y(3r)\le3D_y(r)\), 24B L1 with displacement \(|R_wy-y|\), the four lifts over each state, and Hölder in (4) give
\[
 \sum_{F'}k_{hjF'}\le J^{o(1)}U_{hj}(x).
\]
The removed rows cost \(O(bq_u)J^{o(1)}T\). In the retained rows the removed cells cost \(O(bq_u)J^{1-3d/2+o(1)}\) by (4). Both are \(J^{1+o(1)}\). For (16) use (4) with \(s=0\), (1) and (2). By (2), (15), (16) and 24B P4, at each fixed \(d\),
\[
 \sup_{\mathcal U}W_t\le J^{1+o(1)}
 \ \Longleftrightarrow\ \sup_{\mathcal R}a_t\le J^{-1/4-d/2+o(1)}
 \ \Longrightarrow\ (0,5/2+d)\subseteq\mathfrak R_2,\qquad
 (-1/4+d)-(-1/4-d/2)=3d/2 .
\]

[OPEN] \(\mathrm{(ii)}\quad\)
\[
 \exists\, d\in(0,1/10]\qquad \sup_{x\in\mathcal U}W_t(x)\le J^{1+o(1)} .
 \tag{17}
\]

[PROVED] \(\mathrm{(iii)}\quad\)
For the positive rotation expansion after Hecke commutation at the two depths \(n,t\), the two critical fourth moments, the cap and return inequalities at fixed multiples of \(r\), the positive row decomposition, and amplified C1 admit the following simultaneous bounds. For each fixed \(0<d\le1/10\) there is \(x_0\in\mathcal B\cap X_d\), with \(X_d\) for the true dyadic shell in (11), such that for every sufficiently large \(t\) there are measures \(\mu_{n;t},\mu_{t;t}\) with
\[
 x_0\in\mathcal U,\qquad
 \min_{v\in V}\mu_{n;t}\big(\pi^{-1}B(vx_0,r)\big)\gg J,\qquad
 K_t^*(x_0)\asymp bq_u J=J^{1+3d/2+o(1)} .
 \tag{18}
\]
Here \(K_t^*=\mathcal K[\mu_{t;t}]\) uses the rotations of \(A^2,S_u\), their weights, the Hopf map and the overlap \(f_r\) of (1)–(3). Equations (19)–(26) of \(\texttt{model.md}\) give (18). Thus these two-depth inequalities alone admit no uniform saving \(J^{-\kappa}\), \(\kappa>0\), over (16).
