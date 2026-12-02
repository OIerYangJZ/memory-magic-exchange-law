[PROVED] **D1.4a.** Put \(\xi_t=\sum_{u\in\mathcal U_t}w_u\delta_u\), \(q_t=2N-1\), \(\Delta_t=\xi_t-q_t\,du\) on \([0,1]\). For \(k=\lfloor t/2\rfloor+3,\ n=2^k\), let
\[
 h(A,B)=H\!\left(n^{-1}(2\Re(\bar A B),2\Im(\bar A B),2A\bar A-n)\right),\qquad A,B\in\mathbb Z[\omega].
\]
For a Borel set \(I\subset[0,1]\), define
\[
 B^*_{I,t}=\sum_{m:\ |2m/n-1|\in I}
       \sum_{A\bar A=m,\ B\bar B=n-m}\mathbf1_{h(A,B)\le t}.
 \qquad
 \xi_t(I)=B^*_{I,t}/48,\qquad \Delta_t(I)=B^*_{I,t}/48-q_t|I|.
\]
Indeed B3.1 covers every state at this denominator. The common phase orbit of each representing spinor has eight elements, including at the poles, and D1.1a assigns each state mass \(1/6\). Before height selection, a signed band \(W\) in the \(m\) coordinate counts \(B_W=\sum_{m\in W} r(m)r(n-m)\) as in Test E. In the bulk, dividing by \(8^2\) counts pairs of separate \(\mu_8\)-orbits, the normalization of Test E. Folding takes the union of the two signed preimages. For \(I_J,L_J\) of D1.2,
\[
 E_t=\iint L_J(u,v)\,d\Delta_t(u)d\Delta_t(v),\qquad
 E^{\rm off}=\iint_{u\ne v} L_J(u,v)\,d\Delta_t(u)d\Delta_t(v).
\]
Indeed \(\int_0^1 P_j(v)dv=0\) for \(j\in I_J\); the continuous terms give zero mass to the diagonal. Whole-band masses alone do not determine this pairing: for a partition of \([0,1]\) into intervals, replace \(q_t\,du\) on one nondegenerate cell \(I\) by \(q_t|I|\delta_v\), \(v\in I^\circ\), \(P_2(v)\ne |I|^{-1}\int_I P_2\). All cell totals agree with the uniform measure, while the energy in degree two becomes positive.

[PROVED] **D1.4b.** For \(J=N^{2/5}\), \(Z_j=\sum_{p\in D_t}\sqrt{2j+1}\,P_j(p_3)\), one has
\[
 \sum_{1\le j\le J}|Z_j|^2=36E_t,\qquad
 (\mathrm M_0)\quad\Longleftrightarrow\quad
 \exists\epsilon>0:\quad E^{\rm off}\ll N^{8/5-\epsilon}
 \quad\Longleftrightarrow\quad
 \exists\epsilon>0:\quad |E^{\rm off}|\ll N^{8/5-\epsilon}.
\]
Antipodal symmetry kills odd \(j\). By D1.3, \(0\le E^{\rm diag}\ll N^{7/5}(1+t)^2\) and \(E^{\rm off}\ge-E^{\rm diag}\); shrink \(\epsilon\) if necessary. For fixed \(0<\delta\le1/2\), the pole SF bound on this curve is equivalent to \(|E^{\rm off}|\ll (1+t)^B N^{8/5-2\delta/5}\) for some \(B\), since \(8/5-2\delta/5\ge7/5\). It gives any \(\epsilon<2\delta/5\).

[OPEN] **Band discrepancy hypothesis \(\mathrm{BD}(\kappa)\).** Set \(J=2^{\kappa t}\ge2,\ L=\lceil J\rceil,\ h=\pi/(2L)\). Partition \([0,\pi/2]\) into the successive cells \(I_i\) of length \(h\), disjoint by assigning internal endpoints to the cell on the right. Set
\[
 V_i=\int_{I_i}\sin\theta\,d\theta=2\sin((i+1/2)h)\sin(h/2)\asymp(i+1)/J^2,\qquad
 M_i=\sup_{I'\subset I_i\ {\rm interval}}|\Delta_t(\cos I')| .
\]
Allow open or closed ends and singletons. For \(\kappa\in\{1/3,2/5\}\), the hypothesis for that \(\kappa\) is
\[
 \exists B,C<\infty\quad\forall t\ (J\ge2):\qquad
 \sum_{i=0}^{L-1}M_i^2/V_i\le C NJ(1+t)^B .
\]

[CONDITIONAL: BD(κ)] **D1.4c.** For the specified curve,
\[
 E_t/(NJ)\ll (1+t)^B,\qquad |E^{\rm off}|/(NJ)\ll (1+t)^{\max(B,2)} .
\]
Indeed put \(F(\theta)=\sum_{j\in I_J}a_j\sqrt{2j+1}P_j(\cos\theta)\), \(\sum_j|a_j|^2=1\). Then \(\|F\|_{L^2(\sin\theta\,d\theta)}=1\) on the folded interval and the Legendre differential equation gives \(\int |F'|^2\sin\theta\,d\theta\le J(J+1)\). Integration by parts within each cell bounds its signed contribution by \(M_i(\sup_{I_i}|F|+\int_{I_i}|F'|)\). For \(i\ge1\),
\[
 V_i\left(\int_{I_i}|F'|\right)^2\ll h^2\int_{I_i}|F'|^2\sin\theta\,d\theta,\quad
 \sup_{I_i}|F|\le V_i^{-1/2}\|F\|_{L^2(I_i,\sin\theta\,d\theta)}+\int_{I_i}|F'|.
\]
For \(i=0\), \(V_0\ll J^{-2}\), \(\|F\|_\infty\le J+1\) by \(|P_j|\le1\) and orthonormal coefficients. Trigonometric Bernstein gives \(\int_{I_0}|F'|\le hJ\|F\|_\infty\). Hence \(\sum_i V_i(\sup_{I_i}|F|+\int_{I_i}|F'|)^2\ll1\). Duality in the coefficients and Cauchy–Schwarz on the cells give \(E_t\ll\sum_i M_i^2/V_i\). Apply D1.3c and D1.2.

[PROVED] **D1.4d.** For \(s=(\sqrt2)^t\), let \(r_t(w)\) be the signed fibre multiplicity of D1.3a, extended by zero off its support. The shifted correlation hypothesis \(\mathrm{PC}(\kappa)\) is the one-sided bound
\[
 \sum_{h\in\mathbb Z[\sqrt2]\setminus\{0\}}\ \sum_{w:\ 2w+h\ne0}
 r_t(w)r_t(w+h)L_J(w/s,(w+h)/s)\ll NJ(1+t)^B,\qquad J=2^{\kappa t},
\]
for some fixed \(B\). Both sums restrict to nonzero fibres. The four norm factors are those of \((s-w),(s+w),(s-w-h),(s+w+h)\) away from 2, with polar terms given by D1.1b. For either curve,
\[
 \begin{aligned}
  &\mathrm{PC}(\kappa)\iff\exists B:\quad\sup_t (1+t)^{-B}\left|E^{\rm off}\right|/(NJ)<\infty\\
 \iff{}&\exists B:\quad\sup_t (1+t)^{-B} E_t/(NJ)<\infty\\
 \iff{}&\exists B:\quad
 \sum_{i=1}^{n+1}\gamma_i
 \sum_{u\ne v} w_u w_v L_J(x_i,u)L_J(x_i,v)\ll NJ(1+t)^B.
 \end{aligned}
\]
Here \(n=2\lfloor J/2\rfloor\), \((x_i,\gamma_i)\) is Gauss–Legendre quadrature on \([0,1]\), and the last bound is one-sided. The shifted sum equals \(36E^{\rm off}\), since unequal folded latitudes exclude precisely \(h=0\) and \(2w+h=0\). The quadrature is exact through degree \(2n+1\), and \(\int_0^1 L_J(x,u)L_J(x,v)\,dx=L_J(u,v)\). Apply D1.2 and D1.3c.

[PROVED] **D1.4e.** Along either curve,
\[
 \begin{aligned}
 E^{\rm off}\le0\text{ eventually}&\ \Longrightarrow\ U_t(J)\ll (1+t)^2,\\
 U_t(J)/t^2\longrightarrow\infty&\ \Longrightarrow\ E^{\rm off}/E_t\longrightarrow1.
 \end{aligned}
\]
Indeed \(E^{\rm off}/(NJ)=U_t(J)-E^{\rm diag}/(NJ)\) and \(E^{\rm diag}/(NJ)\asymp t^2\). In particular \(U_t=J^{c+o(1)}\), \(c>0\), forces eventual positivity of the unequal-latitude sum.
