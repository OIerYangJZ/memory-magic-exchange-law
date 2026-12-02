[PROVED] Put \(F=\mathbb Q(\sqrt2),\ R=\mathbb Z[\sqrt2],\ R_2=R[1/2],\ k=e_3\), and identify \(S^2\) with the pure unit quaternions. Let \(Y\) be any nonempty finite multiset in \(S^2\cap R_2^3\), with weights \(m_y\ge0,\ \sum_Y m_y=1\). For a rotation \(g\), put
\[
 U_Y(g)=\sum_{y\in Y}m_y\mathbf1_{R_2^3}(gy).
\]
For an odd prime ideal \(\mathfrak l\), let \(q=\mathrm N\mathfrak l\), \(\chi_q\) be the quadratic character of \(\mathbb F_q\), and \(w\) be uniform on the primitive integral lifts of fixed totally positive reduced norm generating \(\mathfrak l\). Then
\[
 \mathbb E_{\mathfrak l}U_Y(R_w)=\frac{1+\chi_q(-1)}{q+1},
 \qquad
 \mathbb P_{\mathfrak l}\{U_Y(R_w)\ge u\}
 \le\frac{1+\chi_q(-1)}{(q+1)u}\quad(0<u\le1).
 \tag{1}
\]
Indeed, in \(\mathcal O/\mathfrak l\mathcal O=M_2(\mathbb F_q)\), the reduction \(X\) of \(y\) has trace zero and satisfies \(X^2=-I\). Its characteristic polynomial \(T^2+1\) is separable. The reduction \(W\) of \(w\) has rank one. By the primitive-ideal correspondence of 24B L3, the kernels are uniform on \(\mathbb P^1(\mathbb F_q)\) (conjugate the right ideals to left ideals, each with 48 norm-fixed generators). At all other odd primes \(w\) is invertible. At \(\mathfrak l\), the order is the full local matrix order and the quaternion coordinate basis is integral since 2 is a unit. Hence
\[
 R_wy\in R_2^3
 \iff WX\operatorname{adj}(W)=0
 \iff X\ker W\subseteq\ker W.
\]
Counting eigenlines gives (1) by linearity and Markov's inequality. In particular for the states \(Y\ne\varnothing\) of any dyadic packet in \(B(x,h)\), with uniform weights,
\[
 \mathbb P_{\mathfrak l}\{\#(R_wY\cap D_t)>q^{-1/2}\#Y\}
 \le\frac{2\sqrt q}{q+1},\qquad
 D_t\cap B(R_wx,h)=(D_t\cap R_wY)\ \sqcup\
 \big((D_t\setminus R_wY)\cap B(R_wx,h)\big).
\]

[PROVED] Let \(\mathcal P=\{\mathfrak l\nmid 2:L\le\mathrm N\mathfrak l\le2L\}\) consist of prime ideals, \(p=|\mathcal P|\), \(b=\sum_{\mathfrak l\in\mathcal P}(q_{\mathfrak l}+1)\). At each step independently choose \(\mathfrak l\) with probability \((q_{\mathfrak l}+1)/b\), then \(w\) as in (1). For \(g_j=R_{w_j}\cdots R_{w_1}\), every fixed \(s\ge1\), every \(u>0\), and \(Y\) as above,
\[
 \mathbb E U_Y(g_s)\ll_s b^{-s/2},\qquad
 \mathbb P\left\{\sum_{y\in Y}m_y\mathbf1_{D_t}(g_sy)\ge u\right\}
 \ll_s u^{-1}b^{-s/2}.
 \tag{2}
\]
Indeed fix \(y\). In the local tree at \(\mathfrak l\), let \(o_{\mathfrak l}\) be the standard lattice vertex and \(S_{\mathfrak l}(y)\) the vertices of \(y\)-stable lattices. These form a connected subtree containing \(o_{\mathfrak l}\): \(\det y=1\), so these are exactly the vertices fixed by \(y\), and every geodesic between fixed vertices is fixed pointwise. At any stable lattice \(\Lambda\), stable neighbors correspond to eigenlines of \(y\) on \(\Lambda/\mathfrak l\Lambda\), of which there are at most two by \(T^2+1\). Write \(v_{j,\mathfrak l}=g_j^{-1}o_{\mathfrak l}\) using the projective quaternion action. The primitive-ideal correspondence gives a walk on the product of the local trees: at each step each of the \(b\) neighbors is equiprobable, since \(g_j^{-1}o=g_{j-1}^{-1}R_{w_j}^{-1}o\). Then
\[
 H_j=\sum_{\mathfrak l\in\mathcal P} d(v_{j,\mathfrak l},S_{\mathfrak l}(y)),\qquad
 H_0=0,\qquad g_sy\in R_2^3\iff H_s=0 .
\]
There are at most \(b\) increasing neighbors, at most \(2p\) stationary neighbors, and at most \(s\) decreasing neighbors before time \(s\), since for each nonstable coordinate the edge toward its subtree is unique. For a path returning to zero, let \(j\) be the number of increasing steps, also the number of decreasing steps. Thus
\[
 \mathbb P\{H_s=0\}\le
 3^s b^{-s}\sum_{j=0}^{\lfloor s/2\rfloor} b^j s^j(2p)^{s-2j}\ll_s b^{-s/2},
\]
since \(p\ll L,\ b\ge Lp\) (24B L3). Average over \(Y\) and use \(D_t\subset R_2^3\). In particular for \(L=J^{d/4}\), \(b=J^{d/2+o(1)}\), the upper bound in (2) is \(u^{-1}J^{-sd/4+o(1)}\). It applies to the states of any dyadic phase packet, with their lift multiplicities.

[FALSE: \(F^*\)] For positive commuting fixed-pole kernels with the S2c covering and separation bounds,
\[
 \left[\ \inf_{x\in\mathcal U\cap\Omega_t,\ K(x)>J^{1+\xi}}
 P^s\mathbf1_{(C\Omega_t)^c}(x)\ge J^{-\delta_d/2}
 \quad(\forall\xi>0,\ t\gg_\xi1)\ \right]
 \ \Longrightarrow\ \sup_{x\in\mathcal U}K(x)\le J^{1+o(1)}
 \quad(\inf\varnothing=+\infty).
 \tag{3}
\]
Indeed, put \(N=2^t=J^{5/2+d},\ 0<d\le1/10,\ r=J^{-1},\ h=\lfloor t/5\rfloor,\ Q=2^h,\ q_t=2N-1\), \(s=\lceil2/d-6\rceil-1\), \(\delta_d=sd/4-1/4-d/2\ge1/40\). Write \(T_j\) for the dyadic exact sphere, \(e_j=3\cdot2^{j-1}\), \(P_0\) for the area mean. Use the kernel and covering of S2c, \(\mathtt{model.md}\):
\[
 V_t^*=N^{2/5}(T_h+T_{h+2}/2)
       +(q_t-N^{2/5}(e_h+e_{h+2}/2))P_0,\qquad
 F_v^*(x)=\frac{\langle B_{x,vr},V_t^* A^2 B_{k,r}\rangle}{b m_r},
 \quad F^*=F_2^*,\quad
 \Omega_t^*=\bigcup_{y\in\mathcal Y:\ F_3^*(y)>J} B(y,r)
 \quad(\mathcal Y\text{ maximal }r\text{-separated}).
\]
Here \(B_{x,v}\) is the Clifford-averaged cap indicator, \(m_v=v^2/4\), \(A=\sum_{\mathfrak l\in\mathcal P} H_{\mathfrak l}\), \(P=A/b\). The Haar coefficient is positive since \(N^{2/5}e_{h+2}\ll N^{3/5}\). The checked centered parity-ball norm and 26Z (3) give
\[
 \|V_t^*(I-P_0)\|\ll (1+t)N^{2/5}\sqrt Q,\quad
 \|A^2 B_{k,r}\|_2\ll b\sqrt{m_r},\quad
 \|F_4^*-q_tb m_{4r}\|_2\ll (1+t)\sqrt N\,r
\]
by the cap integration norm \(\le m_{4r}\). Since \(q_tb m_{4r}=o(J)\), cap inclusion on the disjoint \(B(y,r/3)\) gives
\[
 \{F^*>J\}\subseteq\Omega_t^*,\qquad
 \#\{y\in\mathcal Y:F_3^*(y)>J\}\ll(1+t)^2 N/J^2 .
\]
For \(x\in\mathcal U\) the distinct branches of \(P^s\) are \(4r\)-separated and their weights have squared sum \(\le(2s)!b^{-s}\) by S2c (1)–(3). Cauchy–Schwarz on the \(24(1+t)^{O(1)}N/J^2\) covering caps yields
\[
 P^s\mathbf1_{(C\Omega_t^*)^c}(x)\ge1-J^{-\delta_d+o(1)}.
\]
Take \(x_t=gk\) in the exact depth-\(h\) sphere with least \(\sqrt2\)-denominator exponent \(h\) (22, D1.1a). Then \(V_t^*\Pi_C\delta_k\) has an atom of mass \(\ge N^{2/5}/24\) at \(x_t\), and \(A^2\ge bI\) gives \(F^*(x_t)\ge N^{2/5}/24\). For \(0\ne a\in R^3\) parallel to \(x_t\), write \(a=cx_t\). Then \(c\in F\), \(c^2=a\cdot a\in R\), so \(c\in R\) and \((\sqrt2)^h\mid c\); hence \(|a||a'|\ge Q\). Otherwise \((\sqrt2)^h(a\times x_t)\) has a coordinate of nonzero integral norm, so \(|a\times x_t||a'|\ge Q^{-1}\). Consequently
\[
 D_{x_t}(r)\ge\min(rQ,Q^{-1})\gg J^{-1/2-d/5}.
\]
A noncentral \(4r\)-return with \(M_w\le4L^2\) would give \(D_{x_t}(r)\ll rL\) by S2c (1). Thus \(x_t\in\mathcal U\cap\Omega_t^*\), and
\[
 F^*(x_t)\ge J^{1+2d/5}/24>J^{1+\xi}\qquad (0<\xi<2d/5,\ t\gg_{d,\xi}1).
\]
For the true parity ball \(S_t=24^{-1}\sum_{g\in\mathcal G_t}g\), each \(y\in D_t\) has four lifts in \(\mathcal G_t\) (22, D1.1a). Right Clifford invariance gives
\[
 S_t\Pi_C\delta_k=\tfrac16\sum_{y\in D_t}\delta_y,\qquad
 (V_t^*\Pi_C\delta_k)(\{x_t\})\ge N^{2/5}/24>1/6 .
\]
More generally let \(\mathfrak P=(\sqrt2)\), let \((n_t)=\mathfrak P^t\), and fix one integral quaternion \(v_0\) of reduced norm \(n_t\) above \(y\). Each other \(v\) above \(y\) of this norm gives a distinct
\[
 u=\bar v_0 v\in\mathcal O\cap F(k)\subseteq\mathcal O_{F(k)},\qquad
 u\bar u=n_t^2 .
\]
Indeed \(v_0^{-1}v\) centralizes \(k\), and the centralizer is \(F(k)\) by quaternion multiplication. Only primes over \(\mathfrak P\) occur in \((u)\), with at most \(2t+1\) possibilities for this ideal: at a split prime the two exponents sum to \(2t\), and at a nonsplit prime there is at most one exponent. Generators of a fixed ideal and relative norm differ by a unit all of whose conjugates have modulus one. Such units are finite since the bounded Minkowski box contains finitely many algebraic integers. Thus even the full integral norm shell has \(O(1+t)\) distinct numerators above one state, whereas the model atom has mass \(\gg N^{2/5}\). Equation (2) bounds transported members of \(Y\); a translated cap counts all members of \(D_t\).

[PROVED] At \(8\mid t\), for the fixed-pole controls \(\widetilde A=2I\) and \(\rho_t\), the projected measures give pole atoms of masses \(\gg\lambda_t\), respectively
\[
 \lambda_t=\sqrt N,\qquad \lambda_t=1+3c\sqrt N/(t+3),\qquad 0<c<1 .
\]
Indeed their compressed operators are \(\lambda_t I+(q_t-\lambda_t)P_0\) (24B P2) and \((\Pi_C\delta_k)(\{k\})=1/6\). Thus both violate the true multiplicity \(1/6\) for large \(t\). At \(e=N^{-2/5}\), for every positive lift and a partition into \(O(e^{-1})\) fine phase intervals with masses \(a_F\) above \(B(k,e)\), Hölder gives
\[
 \sum_F a_F^4\ge\frac{(\sum_F a_F)^4}{(\#F)^3}
 \gg_c \frac{N^{4/5}}{(t+3)^4}>N^{2/5+o(1)}.
\]
