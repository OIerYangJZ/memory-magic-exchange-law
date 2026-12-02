[PROVED] Fix \(0<d\le 1/10\), \(N=2^t=J^{5/2+d}\), \(r=J^{-1}\), \(L_0=J^{d/4}\), and any fixed \(P>0\). Write \(C\) for the Clifford group, \(q_t=2N-1\), \(A_0=\sum_{L_0\le {\rm N}\mathfrak p\le2L_0} H_{\mathfrak p}\), \(b=A_0 1=J^{d/2+o(1)}\), \(m_s=s^2/4\). There exist positive \(C\)-invariant measures \(\nu\) on \(S^2\), \(\nu(S^2)=q_t\), and \(x=x_t\) with \(D_x(r)\ge J^{-1/2}\), with the following properties. Set
\[
 W_a(y,z)=\frac{\sigma(B(y,ar)\cap B(z,r))}{m_r},\quad
 (W_a\nu)(y)=\int W_a(y,z)\,d\nu(z),\quad
 F_a=b^{-1}A_0^2 W_a\nu,\quad \mu_a=q_t b m_{ar}.
\]
Uniformly for \(2\le a\le 4\),
\[
 \begin{aligned}
 \int F_a\,d\sigma&=\mu_a,&
 \|F_a-\mu_a\|_2&\le J^{2d+o(1)}=o(\sqrt N\,r),\\
 W_a\nu(y)&\ll J^{o(1)}(1+NrD_y(r)),&
 F_a(y)&\ll J^{o(1)}(1+NL_0^2rD_y(r)),\\
 \|W_a\nu\|_\infty&\ll J^{1+d},&
 b J^{1+d}\le F_2(x)&\le\|F_a\|_\infty\ll b J^{1+d}.
 \end{aligned}                                                     \tag{1}
\]
For every odd ideal \(\mathfrak m\) supported on primes of norm \(\le J^P\),
\[
 H_{\mathfrak m} F_a\ \ge\ 2^{\omega(\mathfrak m)}F_a,\qquad
 H_{\mathfrak m} W_a\nu\ \ge\ 2^{\omega(\mathfrak m)}W_a\nu,          \tag{2}
\]
where \(\omega\) counts distinct prime divisors. In particular (2) implies the exact pole-return inequalities for all nonnegative radial weights on these ideals.

*Proof.* Use the primitive odd spheres of 24B L3. For a prime of norm \(q\), write \(o\) for the root of its \((q+1)\)-regular tree and \(d_e=(q+1)q^{e-1}\) for the sphere size at distance \(e\ge1\). Put
\[
 h_q(o)=1,\qquad h_q(v)=2/d_e\quad (d(o,v)=e>0).
\]
Choose two distinct edges at \(o\) uniformly, and continue each by choosing uniformly among its \(q\) forward edges at each step. The probability that the resulting line contains \(v\) is \(h_q(v)\). For every line containing \(v\), the sphere of positive radius \(j\) about \(v\) contains two vertices on the line. Hence its sphere sum satisfies \(H_{q^j}h_q(v)\ge2 h_q(v)\). On the product of the trees at the odd primes \({\rm N}\mathfrak p\le J^P\) put \(h=\prod h_q\). Thus
\[
 H_{\mathfrak m}h\ge2^{\omega(\mathfrak m)}h,\qquad
 \sum_v h(v)^2=\prod_{\mathfrak p}\left(1+\frac{4q}{(q+1)(q-1)}\right)
 \ll (1+\log J)^{O(1)}.                                          \tag{3}
\]
By principality (24B L3), each ideal of \(R=\mathbb Z[\sqrt2]\) of norm \(\le X\) has a generator with both embeddings \(O(\sqrt X)\) after balancing by a unit. The fixed planar lattice gives \(O(X)\) such generators. For \(s=1+1/\log(2J^P)\), Euler multiplication and partial summation give
\[
 \sum_{q\le J^P}\frac1q\le e\sum_{\mathfrak p}q^{-s}
 \le e\log\sum_{\mathfrak a}({\rm N}\mathfrak a)^{-s}
 \le e\log\big(O((s-1)^{-1})\big),
\]
with prime ideals counted individually.

For a product vertex write \(g\) for a projective quaternion lift, \(\mathfrak m_g=\prod_{\mathfrak p}\mathfrak p^{d(o,v_{\mathfrak p})}\), and
\(M_g=\prod q^{d(o,v_{\mathfrak p})}\). Explicitly \(v_{\mathfrak p}=g_{\mathfrak p}^{-1}o\). At primes outside the product require the root. By the primitive ideal parametrization of 24B L3 the lifts in rotations form one left \(C\)-coset. Indeed the prescribed lattice classes give the primitive ideal with those local distances (using conjugation for left cosets). Its norm-fixed generators differ by the 48 units, with the two signs giving the same rotation. If \(w\) runs over representatives of the left cosets in \(H_{\mathfrak m}\), then \((wg)^{-1}o=g^{-1}w^{-1}o\) runs once through the product of spheres of radii \(v_{\mathfrak p}(\mathfrak m)\) about \(g^{-1}o\). Write \(h(g)=h(g^{-1}o)\).

Realize \(A_0^2 f(y)=\sum_{v\in V}c_v f(vy)\) by its bi-\(C\)-invariant rotation sum. Then \(c_v>0\), \(\sum c_v=b^2\), \(V=V^{-1}\), \(|V|\ll b^2\), by the norm-fixed numerator formula with denominator 48 for each prime step. Take \(V_1=V\cup\{1\}\). There exists \(x\) such that, simultaneously for all \(u,v\in V_1\) and all lifts \(g\),
\[
 D_{ugvx}(r)\ge J^{-1/2}/M_g.                                    \tag{4}
\]
For \(M_g>\sqrt J\) use \(D_y(r)\ge r\) from nonzero integral coordinate norm. For \(U\le M_g<2U\) the number of lifts is \(O(U^{2+1/2})\), since there are \(O(U)\) ideals with degrees \(\prod_{\mathfrak p^e\parallel\mathfrak m}(1+q^{-1})q^e\ll U^{1+1/2}\). The measure estimate \(\sigma\{D_y(r)\le s\}\ll s^3/r\) in separation.md and rotation invariance bound the exceptional area in (4) by
\[
 \ll |V_1|^2 J^{-1/2}\sum_{U=2^j,\ j\ge0} U^{-1/2}
 \le J^{-1/2+2d+o(1)}=o(1).
\]

Put
\[
 f(y)=\sup_{g,\ v\in V} h(g)\,\mathbf1_{B(gvx,r)}(y).
\]
All 24 lifts are included. Thus \(f\) is measurable, \(C\)-invariant, \(0\le f\le1\), and
\[
 \|f\|_2^2\le24|V|m_r\sum_{\rm vertices} h^2\le |V|r^2 J^{o(1)}.
\]
If \(y\in B(gvx,r)\), then \(wy\in B(wgvx,r)\). Summation over the representatives \(w\) and (3) give \(H_{\mathfrak m}f(y)\ge 2^{\omega(\mathfrak m)}h(g)\). Taking the supremum gives the same inequality with \(f(y)\) on the right. Write
\[
 M_0=J^{1+d},\qquad \lambda=M_0/m_r,\qquad
 d\nu=\left(\lambda f+q_t-\lambda\int f\,d\sigma\right)d\sigma.
\]
Here \(\lambda\int f\le J^{2+3d/2+o(1)}=o(q_t)\). The constant function has Hecke multiplier \(d_{\mathfrak m}\ge2^{\omega(\mathfrak m)}\). Rotation-equivariance of \(W_a\), positivity, and commutation of the radial Hecke operators prove (2). The pole-return coefficient in transfer.md is at most \(2^{\omega(\mathfrak m)}\).

The positive kernel \(W_a\) has both marginals \(m_{ar}\) against \(\sigma\), so integration and Cauchy–Schwarz give operator norm at most \(m_{ar}\). Thus
\[
 \|F_a-\mu_a\|_2\le b\lambda m_{ar}\|f\|_2
 \ll b M_0\sqrt{|V|}\,r J^{o(1)}\le J^{2d+o(1)}.
\]
The bounds with \(\|\cdot\|_\infty\) follow from \(f\le1\), and \(f=1\) throughout \(B(vx,r)\) for every \(v\in V\). Indeed \(W_2(vx,s)=1\) for \(s\in B(vx,r)\).

Finally, if \(W_a(wy,s)>0\), \(w\in V_1\), and \(s\in B(gvx,r)\), then \(|y-w^{-1}gvx|\le(a+2)r\). The triangle inequality in the definition of \(D\) gives \(D_{w^{-1}gvx}(r)\le(a+3)D_y(r)\). By (4),
\[
 h(g)\le\frac{2^{\omega(\mathfrak m_g)}}{M_g}\ll J^{1/2+o(1)}D_y(r).
\]
For \(M_g\le J^2\) use \(2^{\omega(\mathfrak m)}\ll_\epsilon ({\rm N}\mathfrak m)^\epsilon\), obtained by absorbing the factor 2 at each sufficiently large prime. For \(M_g>J^2\) use the same estimate with \(\epsilon=1/2\) and \(D_y(r)\ge r\). The constant background contributes at most \(q_t m_{ar}\) before amplification and \(q_t b m_{ar}\) afterward. The other contributions are bounded by \(O(M_0 J^{1/2+o(1)}D_y(r))\) and \(O(bM_0 J^{1/2+o(1)}D_y(r))\), respectively. This proves (1). \(\square\)

[PROVED] For the same \(\nu\), every odd ideal \(\mathfrak m\) of norm \(M\le J^P\) and every \(0\le h\le r\),
\[
 H_{\mathfrak m}F_{2+h/r}(y)\ge n_{\mathfrak m}(h)F_2(y),\qquad
 n_{\mathfrak m}(h)=48^{-1}\#\{w\in X^*_m:{\rm dist}(R_w z,Cz)\le h\}.
\]
If \(4r\sqrt M<1\), the exact-return formula in transfer.md gives \(n_{\mathfrak m}(h)=n_{\mathfrak m}(0)\le2^{\omega(\mathfrak m)}\), and (2) gives the inequality by cap inclusion. Otherwise \(M\ge J^2/16\), and the coordinate count in transfer.md gives \(n_{\mathfrak m}(h)\ll J^{o(1)}(1+Mr^2)\). The positive constant term of \(d\nu\) is at least \(q_t/2\) for all large \(t\). Thus
\[
 H_{\mathfrak m}F_{2+h/r}(y)\gg M q_t b r^2,\qquad
 n_{\mathfrak m}(h)F_2(y)\ll J^{o(1)} Mr^2 b J^{1+d}=o(Mq_t b r^2).
\]
