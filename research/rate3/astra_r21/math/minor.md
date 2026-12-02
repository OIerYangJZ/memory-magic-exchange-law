[PROVED] **C1.** For distinct \(p,p'\in D_h\), \(h\in\mathbb N_0\),
\[
 d(p,p')\ge \tfrac12 2^{-h}.
\]
Indeed both \((\sqrt2)^hp,(\sqrt2)^hp'\in\mathbb Z[\sqrt2]^3\). Both embeddings of each gate are orthogonal. In a coordinate with nonzero numerator difference \(v\), \(|v^\bullet|\le2(\sqrt2)^h\) and \(|vv^\bullet|\ge1\). Divide \(|v|\) by \((\sqrt2)^h\).

[PROVED] **C2.** For the sharp cutoff, \(K\ge0\), and \(J\ge16(K+1)2^h\),
\[
 \sup_{x,y} E_t(J;x,y)\ \le\ \exp(C(K+1))\!
 \sup_{d_h(x,y)>K/J} E_t(J;x,y)
\]
with an absolute \(C\). More generally the inequality holds for the squared Euclidean norm of any finite vector of real spherical polynomials of degree \(\le J\) in \(x\), continuous in \((x,y)\).

*Proof.* Let \(v\) be the vector, \(M=\sup\|v\|>0\), attained at \((x_0,y_0)\). If the maximizer is major, choose \(a\in D_h\) with \(d(x_0,a)\le K/J\). Along a unit speed great circle \(x(s)\) through \(x_0\) at \(s=0\), put \(R=K+1\). For \(2R/J\le s\le4R/J\), \(d(x(s),a)\ge s-K/J>K/J\). For \(a'\in D_h\setminus\{a\}\), C1 gives \(d(x(s),a')\ge2^{-h-1}-K/J-4R/J>K/J\). Thus \((x(s),y_0)\) is minor throughout this interval, independently of \(y_0\).

The real trigonometric polynomial \(f(s)=\langle v(x(s),y_0),v(x_0,y_0)/M\rangle\) has degree \(\le\lfloor J\rfloor\), \(f(0)=M\), \(\|f\|_\infty\le M\). The maximum principle on the unit disk applied to the Laurent polynomial times \(w^{\lfloor J\rfloor}\), with \(w=e^{is}\) or \(e^{-is}\), gives \(|f(s+iu)|\le M e^{J|u|}\). Cauchy's inequality at radius \(n/J\) gives \(\|f^{(n)}\|_\infty/n!\le M(eJ/n)^n\). Interpolate at \(n=\lceil 8eR\rceil\) equally spaced nodes of \([2R/J,4R/J]\). The absolute Lagrange coefficients at zero sum to at most
\[
 [2(n-1)]^{n-1}\sum_{i=0}^{n-1}\frac{1}{i!(n-1-i)!}\le(4e)^{n-1}.
\]
The remainder at zero is bounded by \(M(4eR/n)^n\le M/2\). Hence \(M\le2(4e)^{n-1}\sup_{d_h>K/J}\|v\|\). For a minor maximizer the inequality is immediate. Take \(v_j=K_{j,t}/\sqrt{2j+1}\), and square. \(\square\)

[PROVED] **C2.1.** For vectors of spherical polynomials of degree at most \(J\) in each endpoint, including the vector defining \(E_t\), the same bound holds for
\[
 J\ge32(K+1)2^{\lfloor h/2\rfloor}.
\]
Indeed put \(b=\lfloor h/2\rfloor\). Each pair in \(A_h\) has at least one coordinate in \(D_b\). By C1 at most one point of \(D_b\) is within \(5R/J\) of \(x_0\), with \(R=K+1\). If such a point exists choose the great circle at \(x_0\) directed away from it, with any tangent at coincidence. For \(2R/J\le s\le4R/J\) its distance increases by \(s\), since the total distance is at most \(9R/J<\pi\). Every other point of \(D_b\) stays at distance greater than \(R/J\). If there is no such point, any great circle works. Independently choose the great circle through \(y_0\) by the same rule. Then \(d_h(x(s),y(s))>K/J\) throughout the interpolation interval. The restriction to these two circles with common parameter \(s\) is trigonometric of degree at most \(2J\). The proof of C2 with \(n=\lceil16eR\rceil\) yields the assertion.

[PROVED] **C2.2.** For fixed finite \(h,K\) one has the all-scale equivalence
\[
 \mathrm{SF}_{\rm minor}(h,K/J,\delta)\quad\Longleftrightarrow\quad\mathrm{SF}(\delta).
\]
In fact this holds also for \(h(t)=O(\log(2+t))\) and fixed \(K\), allowing a change of the polynomial exponent. For \(J\ge16(K+1)2^{h(t)}\) apply C2. For smaller \(J\), the evaluation-vector Ramanujan bound gives \(E_t\ll (t+1)^2 NJ^2\), and \(J^{1/2+\delta}\ll(2+t)^{O(1)}\). The reverse implication is restriction. More quantitatively, in the separated range of C2, if the global maximum exceeds a minor upper bound by a factor \(J^\xi\), then \(K+1\ge c\,\xi\log J\).

[PROVED] **C3.** Put \(r=e^{-1/J}\), \(u_g=x\cdot gy\), \(\mathfrak p=(\sqrt2)\), and
\[
 F(u,v)=\sum_{j\ge0,\ 2\mid j}(2j+1)r^j P_j(u)P_j(v),\qquad
 S=\sum_{j\ge2,\ 2\mid j}r^j |K_{j,t}|^2/(2j+1).
\]
Fix \(h=3,\ K=4,\ \delta=1/4\), and \(W=J^2+NJ^{5/4}\).
For the actual \(\mathfrak p^t\) operator the arithmetic step is
\[
 Q_t(A_j)=\left.\frac1{24}\sum_{g\in\mathcal G_t}\pi_j(g)\right|_{V_j},
 \quad A_j=3\Pi_C\pi_j(T)\Pi_C,\quad
 \{g\in\mathcal G_t:kg\in\mathcal G_t\}=a_k\mathcal G_{t-s}\quad(\ell(k)=2s\le2t),
\]
where \(a_k o\) is the midpoint of \([o,k^{-1}o]\) in the \(\mathfrak p\)-tree. Odd lengths give the empty set. Define
\[
 f_k(v)=F(x\cdot v,(k^{-1}x)\cdot v),\qquad
 m_k=\tfrac12\sum_{\pm}(1\pm2r\,x\cdot k^{-1}x+r^2)^{-1/2},
\]
\[
 L_s=24^{-2}\sum_{\ell(k)=2s}\sum_{g\in\mathcal G_{t-s}}[f_k(a_k g y)-m_k],\qquad
 M=24^{-1}\sum_{s=0}^t q_{t-s}\sum_{\ell(k)=2s}m_k.
\]
Then pointwise, with both endpoints fixed,
\[
 S=24^{-2}\sum_{g,g'\in\mathcal G_t}F(u_g,u_{g'})-q_t^2
   =\sum_{s=0}^t L_s+M-q_t^2,\qquad
 0\le M-q_t^2\ll (1+t)^2 NJ.
\]

*Proof.* The Legendre expansion removes precisely its \(j=0\) term \(q_t^2\). The midpoint identity enumerates all ordered pairs with quotient \(k=g'g^{-1}\). The product formula gives \(\int f_k\,d\sigma=m_k\), equivalently \(m_k=\sum_{2\mid j}r^jP_j(x\cdot k^{-1}x)\). Write \(B_0=1,B_1=X,B_n=Q_n-Q_{n-2}\) for \(n\ge2\), where \(Q_0=1,Q_1=X,Q_n=XQ_{n-1}-2Q_{n-2}\). Shell fusion gives \(\sum_{s=0}^t q_{t-s}B_{2s}(X)=Q_t(X)^2\), by \(U_t^2=\sum_{s=0}^tU_{2s}\) and telescoping. Apply the shell identity on **each** degree at \(x\). The constant term is \(Q_t(3)^2=q_t^2\), and the remainder is exactly
\[
 M-q_t^2=\sum_{j\ge2,\ 2\mid j}\frac{r^j}{2j+1}
       \sum_b |F_{j,b}(x)|^2 Q_t(\lambda_{j,b})^2.
\]
Use \(|Q_t|\le(t+1)\sqrt N\), \(\sum_b|F_{j,b}(x)|^2\le2j+1\), \(\sum r^j\ll J\). In particular at \(N=J^{5/2}\),
\[
 0\le (M-q_t^2)/q_t^2\ll (1+t)^2J^{-3/2}.
\]
The integration in \(m_k\) evaluates a fixed test function. The identity and bound for \(M\) hold before taking either endpoint supremum. \(\square\)

[PROVED] **C3.1.** Let \(s_0\) be the largest \(0\le s\le t\) for which
\[
 N2^s+\sqrt N\,J^{3/2}(2^{3s/2}+2^{s/2}\sqrt J)\le 4W
\]
and put \(s_0=-1\) if the set is empty. Then \(\big|\sum_{s\le s_0}L_s\big|\ll(1+t+\log(2+J))^{O(1)}W\). Indeed the raw short-quotient upper bound (Astra, midpoint Theorem 3) is
\[
 \ll N2^{s_0}+(s_0+1)^2NJ+
 (t+1)\sqrt{N\log(2J)}\,J^{3/2}
 [2^{3s_0/2}+(s_0+1)2^{s_0/2}\sqrt J].
\]
For the subtracted terms, \(\sum_{\ell(k)=2s}m_k\ll 4^s+(s+1)2^sJ\) by the shell estimate on the generating function for \(P_j\). Multiplication by \(q_{t-s}/24\) and summation give \(O(N2^{s_0}+(s_0+1)^2NJ)\). Both sums are nonnegative. For \(N=J^{5/2}\), \(s_0\ge\lfloor4t/15\rfloor\).

[OPEN] **Long-quotient shell discrepancy at \(\mathfrak p^t\).**
\[
 \exists B,C<\infty\quad\forall t\ge0,\ J\ge2,\ s_0<s\le t:\qquad
 \sup_{d_3(x,y)>4/J} L_s(t,J;x,y)
 \le C(1+t+\log(2+J))^B (J^2+2^tJ^{5/4}).
\]
Here \(s,t\) are integers. The subtraction in \(L_s\) is made separately for each quotient before the signed sum over that shell.

[CONDITIONAL: Long-quotient shell discrepancy] **C3.2.** The long-quotient shell discrepancy bound implies \(\mathrm{SF}_{\rm minor}(3,4/J,1/4)\) and every rate \(\alpha<11/4\). Indeed \(E_t\le eS\), and C3–C3.1 with the sum of at most \(t+1\) long-shell bounds give \(0\le S\ll(1+t+\log(2+J))^{B'}W\) on the minor arcs. Hence \(S/q_t^2\ll (1+t+\log(2+J))^{B'}(J^2/N^2+J^{5/4}/N)\). At \(J=2^{2t/5}\) this gives
\[
 0\le\frac{24^{-2}\sum_{g,g'}F(u_g,u_{g'})}{(2^{t+1}-1)^2}-1
 \ll (1+t)^{B'}J^{-5/4}
\]
uniformly for \(d_3>4/J\). For the rate use A2.3 with \(h(t)=3=o(t)\). At this same cutoff C2 shows that a superpolynomial violation in \(t\) at the pole entails a superpolynomial violation on the minor arcs, since \(J\ge16(4+1)2^3\) eventually.

[PROVED] **C3.3.** On the critical curve there is also the following pointwise reduction to unequal latitudes. Put \(a=J^{-1/2}\), \(w=2^{-10^{24}(t+1)}\), \(s_*=\lfloor4t/15\rfloor\), \(d\lambda=du/2\) on \([-1,1]\), and \(\zeta=24^{-1}\sum_g\delta_{u_g}\). Fix a smooth even \(0\le\chi\le1\) equal to zero on \([-1,1]\) and to one outside \([-2,2]\). Define
\[
 G=F\,[1-\chi((u-v)/a)\chi((u+v)/a)],\quad m(u)=\int G(u,v)\,d\lambda(v),\quad c=\int m\,d\lambda,
\]
\[
 R=24^{-2}\sum_{\substack{g,g'\in\mathcal G_t,\ \ell(g'g^{-1})>2s_*\\
                    w<\left||u_g|-|u_{g'}|\right|<2a}}G(u_g,u_{g'})
       -2q_t\int m\,d\zeta+q_t^2 c .
\]
For \(J=2^{2t/5}\ge2\),
\[
 |S-R|\ll (1+t)^{O(1)}W,\qquad
 \sup_{d_3>4/J} S\ll (1+t)^{O(1)} W
 \quad\Longleftrightarrow\quad
 \sup_{d_3>4/J} R\ll (1+t)^{O(1)} W .
\]
Indeed \(S=\langle(\zeta-q_t\lambda)^{\otimes2},F\rangle\), since both marginals of \(F\) are one. Astra's double-centering theorem bounds the pairing with \(F-G\) by \(O((1+t)^2 NJ^{13/16})\). For \(G\) retain both full compensators. The deleted nonnegative raw terms are bounded by the sum of the short-quotient bound at \(s_*\) and the microscopic-strip bound from the exact-fibre theorem and the positive-minimum estimate. For the latter take \(\xi=1/20\) in
\[
 N^\xi [NJ+(t+1)\sqrt N J^2]\ll N^{1+\xi}J=J^{29/8}\le J^{15/4}.
\]
The short-quotient bound is \((1+t)^{O(1)}W\) by C3.1 and positivity. Thus the displayed precision retains every one-variable subtraction even for the long quotients. \(\square\)

[PROVED] **C4.** For \(p=(1,2,3)/\sqrt{14}\), \(H(p)=\infty\), since \(p_1\notin\mathbb Q(\sqrt2)\). The only \(c\in C\) with \(cp=\pm p\) is \(I\). Thus for even \(j\to\infty\),
\[
 \Pi_j^C(p,p)=\frac{2j+1}{24}\sum_{c\in C}P_j(p\cdot cp)
       =\frac{2j+1}{24}(1+o(1))
\]
by \(P_j(u)\to0\) at fixed \(|u|<1\). In the first negative control \(\widetilde A_j=2I\), \(|Q_t(2)|=\sqrt N\) for \(4\mid t\), hence \(\widetilde E_t(J;p,p)\sim NJ^2/1152\) as \(J\to\infty\) along these times. For fixed \(h,K\), \(d_h(p,p)>0\). At \(t=20m,\ J=2^{8m}\), this violates minor SF for every \(\delta>0\). C1–C2, polynomial fusion and Ramanujan apply to this control. C3's word identification already fails in degree four at depth one, where \(A_4=1/2\) on \(V_4\) (apply \(3\Pi_C\pi_4(T)\) to \(x_1^4+x_2^4+x_3^4-3/5\) on the sphere). Thus the midpoint shell estimates for the actual words do not bound this artificial energy.

[PROVED] **C4.1.** In the second negative control let \(\nu=(1+\lambda/3)\mu_{\rm KM}\), \(0<b<1\),
\(d\rho_t=(1+b B_t/\|B_t\|_\infty)d\nu\), with the shell polynomials of C3. Then for \(t\ge2\)
\[
 \int f\,d\rho_t=\int f\,d\nu\quad(\deg f<t-1),\qquad
 \int Q_t\,d\rho_t=1+3b\sqrt N/(t+3).
\]
These follow by shell orthogonality, \(\int B_t^2d\nu=3\,2^{t-1}\) and \(\|B_t\|_\infty=\sqrt N(t+3)/2\). With pole mass \(w_j=\Pi_j^C(z,z)\asymp j\) for large even \(j\), the modeled pole energy \(\sum_{2\mid j,\,2\le j\le J}w_j^2|\int Q_t\,d\rho_t|^2/(2j+1)\gg_b NJ^2/(t+3)^2\). At \(J=N^{2/5}\) this exceeds the minor target by a power even after every fixed polylogarithmic loss. Any degree-\(J\) spherical-polynomial realization with those pole values would transfer this violation off the fixed arcs by C2. The measure itself specifies no mixed-endpoint realization. C3 requires the atomic degree-\(j\) Hecke evaluation measure \(\sum_a |F_{j,a}(z)|^2\delta_{\lambda_{j,a}}\) and the actual \(\mathfrak p^t\) word action. The absolutely continuous \(\rho_t\) fails this identification. The short-quotient step uses those actual words. The single-shell upper bound in C3.2 is open.

[FALSE: t=0, x=y=(1,2,3)/√14, J→∞] **C5.** The implication
\[
 E_t(J;x,y)\ge 2^t J^{3/2-\delta}(1+t)^B\quad\Longrightarrow\quad d_{h(t)}(x,y)\le K/J
\]
for all \(t,J\) fails for every finite \(h(0),K,B\) and \(\delta>0\). Indeed \(K_{j,0}=\Pi_j^C\) for the true parity ball \(\mathcal G_0=C\). C4 yields \(E_0(J;p,p)\sim J^2/1152\), whereas \(d_{h(0)}(p,p)>0\). The same obstruction holds at any fixed even positive depth, since \(I\in\mathcal G_t\), each word with \(gp=\pm p\) contributes \(1\) at even degrees, and the finitely many other Legendre terms tend to zero. Here \(S/q_0^2\ge e^{-1}E_0(J;p,p)\to\infty\). The \(J^2\) term in SF covers this obstruction.

[OPEN] \(\displaystyle \sup_{t\ge0,\ J\ge2}\ \sup_{d_3(x,y)>4/J}
 \frac{E_t(J;x,y)}{(1+t+\log(2+J))^{B}(J^2+2^tJ^{5/4})}<\infty\quad\text{for some fixed }B.\)
