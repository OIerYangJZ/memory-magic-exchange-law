[PROVED] Let \(N=2^t,\ e=N^{-2/5},\ m=\lceil N^{1/3}\rceil,\ L=\max(1,\lfloor m/4\rfloor)\). Write \(S=\mathscr S_x,\ A=|S|,\ M=8(12N-6)e^2/4\), and \(n_i=|\{q\in S:s(q)\in I_i\}|\) as in D0.3–D0.4. Identify the unit quaternions with the unit sphere in the right complex vector space \(\mathbb H_{\mathbb C}\), with imaginary unit \(k\). Put
\[
 Z_{qv}=\operatorname{pr}_{\langle1,k\rangle}(\bar q v),\qquad
 H_{qv}=\mathbf1_{I(q)=I(v)},\qquad
 K_{qv}=\frac1L\left[1+
 2\sum_{r=1}^{L-1}(1-r/L)\operatorname{Re}(Z_{qv}^{\,r})\right].
\]
For \({\bf J}_{qv}=1\),
\[
 H-{\bf J}/m\succeq0,\qquad K-{\bf J}/L\succeq0,\qquad
 0\le K_{qv}\le1,\qquad Z_{qv}=\langle q,v\rangle_{\mathbb C}.
 \tag{1}
\]
If \(Y\succeq0,\ 0\le Y_{qv}\le1\), then, with absolute constants,
\[
 c\sum_{q,v} H_{qv}Y_{qv}-O(L e^2A^2)
 \ \le\ \sum_{q,v} K_{qv}Y_{qv}
 \ \le\ C\sum_{q,v} H_{qv}Y_{qv}+O(L e^2A^2).
 \tag{2}
\]
In particular (2) holds for every product of kernels of the forms
\[
 \mathbf1_{r(q)=r(v)},\qquad
 \left(\frac{1+\langle q',v'\rangle_{\mathbb R}}2\right)^s,\quad s\in\mathbb Z_{\ge0},
 \qquad
 \langle f(r(q)),f(r(v))\rangle,\quad f\ge0,\quad \|f\|\le1 ,
\]
where \(q'\) is the normalized second embedding and \(r\) may be any reduction of the lifts or their Hopf images.

*Proof.* Left multiplication by a unit quaternion preserves \(Z\); in the right basis \(1,i\), \(Z_{qv}=\bar q_1v_1+\bar q_2v_2\). Thus \(Z_{qv}^r\) is the Gram kernel of \(q^{\otimes r}\). The real part is a real Gram kernel. The vectors \({\bf e}_{I(q)}-m^{-1}{\bf1}\) give the first assertion of (1). The harmonic polynomial defining \(K\) on the closed unit disc has boundary values
\[
 F_L(\theta)=L^{-2}\left|\sum_{r=0}^{L-1}e^{ir\theta}\right|^2\in[0,1].
\]
The maximum and minimum principles give the entry bounds (equivalently, integrate \(F_L\) against the positive Poisson kernel). Write \(q=g(z_q+i u_q)\), \(\pi(g)=x\). Then \(|u_q|=|\pi(q)-x|/2\), \(z_q=\sqrt{1-|u_q|^2}\exp(ks(q))\), so
\[
 |Z_{qv}-\exp(k(s(v)-s(q)))|\ll e^2,\qquad
 |K_{qv}-F_L(s(v)-s(q))|\ll L e^2
\]
by \(|z^r-w^r|\le r|z-w|\) on the closed disc. On a common interval \(F_L\ge4/\pi^2\) by the sine formula; between bins at circular index distance \(b\), \(F_L\ll(1+b)^{-2}\). For Gram vectors \(Y_{qv}=\langle y_q,y_v\rangle\), set \(v_i=\sum_{I(q)=i} y_q\). Then
\[
 \sum_i\langle v_i,v_{i+b}\rangle\le\sum_i\|v_i\|^2
       =\sum_{q,v}H_{qv}Y_{qv}.
\]
Sum over \(b\), using \(Y_{qv}\ge0\) before grouping. Products of the displayed Gram kernels are Gram kernels of tensor products. \(\square\)

[PROVED] With the retained ordered count \(P_t(x)\) of D0.3 and \(\mathcal R_t=\{D_x(e)>N^{-21/100}\}\), set
\[
 U(x)=P_t(x)-(2MA-M^2)/m,\qquad
 E(x)=\frac{(A-M)^2}{L}
 +\frac2L\sum_{r=1}^{L-1}(1-r/L)
      \left\|\sum_{q\in S}q^{\otimes r}\right\|^2.
 \tag{3}
\]
For each \(2/5\le p\le7/15\),
\[
 \sup_{x\in\mathcal R_t} U(x)\le N^{p+o(1)}
 \quad\Longleftrightarrow\quad
 \sup_{x\in\mathcal R_t} E(x)\le N^{p+o(1)} .
 \tag{4}
\]
In particular the first term in (3) is independent of the origin of the phase intervals.

*Proof.* For fine bins \(F\) as in the supplied fourth-moment estimate, \(a_F=|S\cap s^{-1}F|\), \(h=\lceil 2\pi/(me)\rceil\), \(Q_4=\sum_F a_F^4\le N^{2/5+o(1)}\). Hence
\[
 A\le Q_4,\quad
 \sum_i n_i^2\le h\sum_F a_F^2\le h A^{2/3}Q_4^{1/3}
 \le N^{1/5+o(1)} A^{2/3},\qquad L e^2 A^2\le N^{1/3+o(1)}.
 \tag{5}
\]
D0.3 gives \(0\le\sum_i n_i^2-P_t(x)\le A N^{o(1)}\) on \(\mathcal R_t\). Both \(|2MA-M^2|/L\) and \(|2MA-M^2|/m\) are \(O(N^{4/15+o(1)})\). Expanding (1) gives \(E=\sum_{q,v}K_{qv}-(2MA-M^2)/L\). Apply (2) with \(Y={\bf J}\). \(\square\)

[PROVED] At a split prime \(\ell\equiv1\bmod8\), put \(r(q)=\pi(q)_3\bmod\mathfrak l\in\mathbb F_\ell\), \(\mathfrak l\mid\ell\), \(b=\mathbf1_{\{-1,1\}}\),
\[
 T(h)=\sum_c b(c)b(c+h),\qquad T^\circ=T-4/\ell,\qquad W=1-T/2 .
\]
For \(G\in\{H,K\}\), \(\gamma_H=1/m,\ \gamma_K=1/L\), every positive semidefinite real kernel \(Y\), and
\[
 S_G(F)=\sum_{q,v\in S}G_{qv}Y_{qv}F(r(q)-r(v)),
 \qquad S_{\bf J}(F)=\sum_{q,v\in S}Y_{qv}F(r(q)-r(v)),
\]
one has
\[
 S_G(W)-(1-2/\ell)S_G(1)
 =-\tfrac12 S_G(T^\circ)
 \le-\tfrac{\gamma_G}{2} S_{\bf J}(T^\circ)\le0 .
 \tag{6}
\]
For \(Y={\bf J}\), \(S_{\bf J}(T^\circ)=\sum_c(b_c^++b_c^--2A/\ell)^2\), \(b_c^\pm=\#\{q:r(q)=c\pm1\}\).
For independent uniform \(p,p'\in\{p\in\mathbb F_\ell^3:p\cdot p=1\}\),
\[
 \ell\,\Pr(p_3-p'_3=h)=1+\frac{\ell T(h)-4}{(\ell+1)^2}.
 \tag{7}
\]
At any product of such independent local spheres,
\[
 \prod_{\ell\mid d}\ell\,\Pr(p_{\ell,3}-p'_{\ell,3}=h_\ell)
 \ge \prod_{\ell\mid d}\left(1-\frac4{(\ell+1)^2}\right)\ge\frac3{10}.
 \tag{8}
\]

*Proof.* \(T^\circ(r(q)-r(v))\) is the inner product of the translates of \(b-2/\ell\) by \(r(q),r(v)\). Tensor their vectors with the Gram vectors of \(Y\) and of \(G-\gamma_G{\bf J}\); the squared norm of their sum is \(S_G(T^\circ)-\gamma_G S_{\bf J}(T^\circ)\). Omitting the last factor gives \(S_{\bf J}(T^\circ)\ge0\), proving (6). For \(c=p_3\), the split product equation \((p_1+i p_2)(p_1-i p_2)=1-c^2\) has \(\ell-1+\ell b(c)\) solutions. The law of \(c\) is \(1/\ell+(b(c)-2/\ell)/(\ell+1)\). Its autocorrelation gives (7); the lower bound in (8) follows from
\[
 \prod_{k=4}^u(1-4/k^2)
 =\frac{3(u+1)(u+2)}{10(u-1)u}.
 \qquad\square
\]

[PROVED] For each of the two supplied pole controls along \(8\mid t\), in state-count normalization let \(\nu_{t,\lambda}=6(2N-1-\lambda)\sigma+6\lambda\omega_z\), where
\[
 \lambda=\sqrt N\qquad\text{or}\qquad
 \lambda=1+3a\sqrt N/(t+3),\quad 0<a<1 .
\]
Every positive lift with Hopf marginal \(\nu_{t,\lambda}\) satisfies (1), (2) and (6) with pair integration whenever the marks are defined. For the fine and coarse phase masses over \(B(z,e)\),
\[
 \sum_F a_F^4\ \gg_a\ \frac{N^{4/5}}{(t+3)^4},
 \qquad
 \frac{(A-M)^2}{L}\ \gg_a\ \frac{N^{2/3}}{(t+3)^2},
 \qquad
 D_z(e)=e<N^{-21/100}.
 \tag{9}
\]
*Proof.* Finite-vector Gram norms and the bin inequalities integrate against positive measures. The mass of the pole alone is at least \(\lambda\). There are \(O(e^{-1})\) fine bins, so Hölder gives \(\sum_F a_F^4\gg e^3\lambda^4\). Since \(M\asymp N^{1/5}=o(\lambda)\), the second bound follows. For nonzero \(v\in\mathbb Z[\sqrt2]^3\), \(|v||v^\bullet|\ge1\) by a nonzero coordinate norm; \(v=z\) gives equality in \(D_z(e)=e\). \(\square\)
