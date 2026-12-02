[PROVED] Let \(N=2^t=J^\beta,\ \beta=5/2+d,\ 0<d\le1/10,\ r=J^{-1},\ \theta=d/4,\ L=J^\theta\). Use chord distance, probability area \(\sigma\), \(z=e_3\), and \(m_u=u^2/4\). With the notation of 24B L2–L5, set
\[
 K_v(x)=\frac{\langle B_{x,vr},S_t A^2 B_{z,r}\rangle}{b m_r},\qquad \mu_v=q_t b m_{vr},\qquad q_t=2N-1,
 \qquad a_t(x)=\langle u_x,U_t(H_{\mathfrak P}/\sqrt8)v_z\rangle .
\]
For \(t\) sufficiently large, \(K_2(x)=\mu_2+c_x\sqrt N\,a_t(x)\) on \(\mathcal R\), \(c_x\asymp1\), and \(\mu_v=J^{\beta-2+2\theta+o(1)}=o(J)\) for fixed \(v>0\). Thus S2 is \(\sup_{\mathcal R} K_2\le J^{1+o(1)}\). These identities follow from L3–L5 and \(b=J^{2\theta+o(1)}\).

[PROVED] For fixed \(c>0\), writing \(G_t\) for the parity ball of 24A Q1,
\[
 \sup_{y,y'}\#\{g\in G_t: |gy-y'|\le cr\}\ll J^{1+d+o(1)},\qquad
 \sup_{x\in\mathcal R}a_t(x)\le J^{-1/4+d+o(1)}.                 \tag{1}
\]
*Proof.* Put \(u=\lfloor(5/2)\log_2 J\rfloor,\ h=t-u\). In the trivalent tree \(G_t\subset G_hG_u\): for an endpoint of distance \(j\le t\) of parity \(t\), take a walk of length \(t\) to it by inserting backtracks, and split at step \(h\). Use transitivity on vertices and the Clifford stabilizer. There are \(O(2^h)\) possible left factors. At depth \(u\), 24B L6's critical-scale covering argument gives \(O(J^{1+o(1)})\) per left factor uniformly in both endpoints: cover the cap by \(O(2^{u\delta/2})\) caps of radius \(c'2^{-u(2/5+\delta/4)}\), apply the supplied tube bound \(2^{u(2/5-\delta/11+o_\delta(1))}\), then send \(\delta\downarrow0\). Since \(2^h\asymp J^d\), this proves the first bound. In the positive rotation expansion of \(A^2\), of mass \(b^2\), each overlap is \(\le m_r\) and vanishes outside chord distance \((v+1)r\). Hence \(K_v\ll bJ^{1+d+o(1)}\). Dividing by \(c_x\sqrt N\) gives (1). \(\square\)

[PROVED] Put \(F=\mathbb Q(\sqrt2),\ R=\mathbb Z[\sqrt2]\), and \(D_x(r)=\inf_{0\ne a\in R^3}|a||a^\bullet|(r+|a\times x|/|a|)\). Uniformly in \(x\), for each fixed \(v>0\),
\[
 K_v(x)\ll N^{o(1)}\big(1+Nr L^2 D_x(r)\big).                     \tag{2}
\]
*Proof.* For totally positive \(n\in R\), \(V=|\operatorname N n|\le N^{O(1)}\), consider \(w\in\mathcal O\) with \(w\bar w=n\). Put \(p=wz\bar w/n\), \(X=4np\in R^3\). Then \(X\cdot X=16n^2\) at both embeddings. For any given image \(p\), fix a lift \(w_0\). The distinct \(\bar w_0w\in\mathcal O\cap F(z)\) have relative norm \(n^2\), hence there are at most \(12\tau_R((n)^2)\) of them by the ideal count of 24B B2.

Choose \(a\) within a factor two of the infimum and write \(H=|a||a^\bullet|\), \(D=|a\times x|/|a|\). Since \(D_x(r)\le1+r\), \(H\ll r^{-1}\). For \(|p-x|\le(v+1)r\) the first coordinates of \(\lambda=a\cdot X\in R\) occupy an interval of length \(O_v(n|a|r(r+D))\), by tangential projection and \(x\cdot(p-x)=-|p-x|^2/2\). The conjugate coordinates have absolute value at most \(4n^\bullet |a^\bullet|\). Norm separation gives \(O_v(1+VrD_x(r))\) choices.

At fixed \(\lambda\) choose \(u=a\times e_i\ne0\), put \(A_0=a\cdot a,\ B_0=u\cdot u,\ U=u\cdot X,\ W=(a\times u)\cdot X\). The orthogonal basis \((a,u,a\times u)\) gives an injection into
\[
 W^2+A_0 U^2=B_0(16A_0 n^2-\lambda^2)=k_0.
\]
For \(k_0=0\) there is at most one solution. Otherwise \(W+U\sqrt{-A_0}\) is an algebraic integer in a totally imaginary quadratic extension of \(F\), of relative norm \(k_0\), with \(|\operatorname N k_0|\ll H^4 V^2\). At most \(\tau_R((k_0))\) ideals have this relative norm, and at most twelve generators per ideal have this element norm, as in B2. The divisor bound is uniform since the base field is fixed. The resulting bound for the quaternion count is \(N^{o(1)}(1+VrD_x(r))\).

In \(A^2=bI+\sum_{\mathfrak a}H_{\mathfrak a}\) (24B L3), the sum has \(p_L^2\) terms counted with multiplicity, \(p_L=\#\mathcal P\), \(\mathrm N\mathfrak a\le4L^2\). Each \(S_tH_{\mathfrak a}\) is majorized by the single shell of norm \(n_t m\), with \((m)=\mathfrak a\), \(|\operatorname N n_t|=N\), up to an absolute normalization. Indeed the signed dyadic numerators at norm \(n_t\) cover the parity ball once per sign (25D D0.3). If \(uw=u'w'\) with the two factor norms \(n_t,m\), then \(u^{-1}u'=ww'^{-1}\) is integral off the dyadic prime by the first expression and at that prime by the second. It belongs to the 48 norm-one units. Thus each product occurs with bounded multiplicity. Bound each overlap by \(m_r\) on the cap of radius \((v+1)r\), using the bi-invariant rotation sums of L3, L5. The identity contribution divided by \(b\) costs \(N^{o(1)}(1+N r D_x(r))\), and the others cost \(N^{o(1)}(p_L^2/b)(1+4N L^2rD_x(r))\). Use \(p_L^2/b\ll1\). \(\square\)

[PROVED] For fixed \(v>0\),
\[
 \int K_v\,d\sigma=\mu_v,\qquad \int|K_v-\mu_v|^2\,d\sigma\ll_v(1+t)^2Nr^2,
 \qquad \sigma\{K_v>J\}\ll_v(1+t)^2J^{\beta-4}.                \tag{3}
\]
*Proof.* In \(A^4\), a contraction at an odd prime of norm \(q\) removes a pair of equal prime indices and costs at most \(q+1\): multiply the distance-\(i\) sphere by the adjacency operator in the \((q+1)\)-regular tree. For \(k=0,1,2\) disjoint contractions, the sum of coefficients is \(O(L^k p_L^{4-k})\). Hence the total coefficient of the resulting primitive sphere operators, including the identity, is \(O(b^2)\) since \(p_L\ll L,\ b\asymp Lp_L\). Every resulting ideal has norm \(\le (2L)^4\) and at most 16 divisors. Since \(8r(2L)^2=o(1)\), the fixed-pole return bound 24B B2 gives \(\langle B_{z,r},H_{\mathfrak a} B_{z,r}\rangle\ll m_r\) for every term, via the rotation expansion L4. Thus \(\|A^2 B_{z,r}\|_2^2\ll b^2m_r\). Integration on a moving cap of radius \(vr\) has \(L^2\)-operator norm \(\le m_{vr}\) by Cauchy–Schwarz and Fubini. Apply this operator to \(S_t(I-P_0)A^2 B_{z,r}/(bm_r)\), using the supplied \(\|S_t(I-P_0)\|\le(1+t)\sqrt N\). The constant part is \(\mu_v\). Chebyshev gives (3). \(\square\)

[PROVED] Let \(\mathcal U_t=\mathcal R\cap\{D_x(r)>J^{2-\beta-2\theta}\}\). Then
\[
 \sup_{\mathcal R\setminus\mathcal U_t}K_2\le J^{1+o(1)},\quad
 \sup_{\mathcal R}K_2\le J^{1+o(1)}\ \Longleftrightarrow\ \sup_{\mathcal U_t}K_2\le J^{1+o(1)},\quad
 2-\beta-2\theta=-1/2-3d/2 .                                      \tag{4}
\]
Equation (2) gives the equivalence. The domain inclusion is proper for all large \(t\): in 24B P1 take two primes \(p_i\equiv7\pmod 8\) in \([L,2L]\) and \(x_t=R_w z\) as there. Its primitivity argument uses \(rL^3=o(1)\) and \(L\to\infty\), hence gives \(x_t\in\mathcal R\) throughout this range of \(d\). Taking \(a=4wz\bar w\) gives \(D_{x_t}(r)\ll L^2r=o(J^{2-\beta-2\theta})\). Along \(8\mid t\), the two controls of P2 have coefficients at these centres \(\gg J^{-2\theta-o(1)}\) for \(2I\) and \(\gg_c J^{-2\theta-o(1)}\) for \(\rho_t\), by \(\langle u_{x_t},v_z\rangle\gg b^{-1}\) and the multipliers \(1,\ N^{-1/2}+3c/(t+3)\). Both exceed \(J^{1-\beta/2+o(1)}\). Identity (2) uses the actual dyadic norm shell. Conversely, if \(|R_w x-x|\le4r\) for one of the excluded \(w\), take \(a=2\operatorname{Im}w\). The displacement formula in 24B L1 gives \(|a||a^\bullet|r+|a^\bullet||a\times x|\ll r\sqrt{\operatorname N\operatorname{nrd}w}\ll rL\). The cubic axis \(x_*\) of 24C C1 satisfies \(D_{x_*}(r)\gg r^{1/3}\), so \(x_*\in\mathcal U_t\) for large \(t\).

[OPEN] For \(0<d\le1/10\), with the unweighted odd prime operators of 24B L3,
\[
 \sup_{x\in\mathcal U_t}a_t(x)\ \le\ J^{-1/4-d/2+o(1)} .           \tag{5}
\]

[PROVED] For \(\xi\ge0\), let \(E_t(\xi)=\{x\in\mathcal R:a_t(x)>J^{1-\beta/2+\xi}\}\). Its chord-\(r\) covering number satisfies
\[
 \mathcal N_r(E_t(\xi))\ll (1+t)^2 J^{\beta-2-2\xi},\qquad
 \dim_{\rm H}\limsup_{t\to\infty} E_t(\xi)\le\max(0,\beta-2-2\xi).
\]
*Proof.* Select a maximal \(r\)-separated subset. On every ball of radius \(r/3\) about it, \(K_3(y)\ge K_2(x)\gg J^{1+\xi}\) by positivity, cap inclusion and L4. These balls are disjoint. Apply (3) with threshold \(\gg J^{1+\xi}\) and divide by \(m_{r/3}\). For \(s>\max(0,\beta-2-2\xi)\), the sum of the \(s\)-contents of the covers converges since \(J=2^{t/\beta}\). \(\square\)

[PROVED] For every \(p\in D_t\) fix one \(g_p\in G_t\) with \(g_p z=p\), as in 24A Q1. For \(h\in G_t\) write \(k=g_p^{-1}h\), \(S(k)=2^{\ell(k)/2}\), \(d_2(k)=|z-(kz)^\bullet|\). Put
\[
 Y_t(p)=\frac14\#\{h\in G_t:|p-hz|\le2r,\ S(k)d_2(k)>J^{3/2}\},\qquad
 \mathcal D_t=\{p\in D_t:D_p(r)>J^{2-\beta}\}.
\]
Writing \(C_t(v)=\sup_x\#(D_t\cap B_v(x))\), one has
\[
 \sup_{\mathcal R} K_2\le J^{1+o(1)}\ \Longrightarrow\
 C_t(r)\le J^{1+o(1)}\ \Longleftrightarrow\
 \max_{p\in\mathcal D_t}Y_t(p)\le J^{1+o(1)}\ \Longrightarrow\ (0,\beta)\subseteq\mathfrak R_2 .  \tag{6}
\]
*Proof.* The first implication is L2, L5. At \(\ell(k)=2j\), \(S=2^j\), write \(kz=(X,Y,Z)/S\), \(X,Y,Z\in R\), as in 24A Q3. If \(kz\ne z\), then for a deleted pair
\[
 0<S-Z\le 2Sr^2,\qquad 0<(S-Z)^\bullet\le S\min(2,J^3/(2S^2)).
\]
By integral norm separation, including zero, this gives \(O(S^2r^2\min(1,J^3/S^2))=O(J)\) choices up to an absolute factor. Each level has \(N^{o(1)}\) points by the binary norm equation at depth \(2j\le2t\) and at most eight rotations per point. Sum over \(j\le t\). The stabilizer of \(z\) has order eight. Thus
\[
 0\le\#(D_t\cap B_{2r}(p))-Y_t(p)\le J^{1+o(1)}
\]
by the exact fourfold identity of 24A F1. For \(D_p(r)\le J^{2-\beta}\), 24C C1 and \(D_p(2r)\le2D_p(r)\) give the same upper bound for the full count. Every nonempty \(B_r(x)\cap D_t\) is contained in \(B_{2r}(p)\) for any of its points \(p\). Conversely \(B_{2r}(p)\) is covered by \(O(1)\) chord-\(r\) caps. Apply the Gibbs implication 24A C3. For either scalar control at \(8\mid t\), the pole mass in state normalization is \(\gg_c \sqrt N/(1+t)\gg J\); the fourfold lift and the level count used in (6) fail. \(\square\)

[OPEN] For at least one fixed \(0<d\le1/10\),
\[
 \limsup_{t\to\infty}\frac{\log(1+\max_{p\in\mathcal D_t}Y_t(p))}{\log N}\le\frac1{5/2+d},\qquad \max\varnothing=0.                   \tag{7}
\]

[PROVED] In (7) the upper exponent supplied by (1) is \((1+d)/\beta\), with gap \(d/\beta\). The gap in (5) is \(3d/(2\beta)\). The equivalence in (4) precludes strict logical weakening there for the given orbit. The first implication in (6) is strict on the class of positive Clifford-invariant measures of mass \(q_t\) satisfying \(\sup_{x\notin\mathcal R}\nu(B_r(x))\le J^{1+o(1)}\).

*Proof.* Write the bi-invariant positive rotation measure for \(A^2\) as \(\sum_v c_v\delta_v\), \(c_v>0\), \(\sum c_v=b^2\), with distinct rotations. On invariant functions insert the Clifford projection for \(I\). Its support is stable under Clifford multiplication on either side, has size \(O(b^2)\), and has quaternion representatives of absolute norm of reduced norm \(\ll L^2\), by L3. For a positive measure \(\nu\) of mass \(q_t\) put
\[
 K_{2,\nu}(x)=\frac1b\sum_v c_v\int\frac{\sigma(B_{2r}(vx)\cap B_r(y))}{m_r}\,d\nu(y),\qquad \nu_t=\tfrac16\sum_{y\in D_t}\delta_y.
\]
The \(bI\) term gives \(K_{2,\nu}(x)\ge\nu(B_r(x))\) since \(B_r(y)\subseteq B_{2r}(x)\) for \(y\in B_r(x)\). Thus the nonresonant amplified bound implies the global cap bound on the stated class. The overlap identity of L5 and commutation at distinct primes give \(K_{2,\nu_t}=K_2\). For noncentral integral \(u\) of absolute norm of reduced norm \(M\), the rotation angle \(\alpha_u\) satisfies \(|\sin(\alpha_u/2)|\gg M^{-1/2}\), using a nonzero coordinate of \(2\operatorname{Im}u\in R^3\) and \(|\operatorname{Im}u^\bullet|\le\sqrt{\operatorname{nrd}(u)^\bullet}\). Hence \(\sigma\{x:|R_ux-x|\le4r\}\ll r^2 M\) by rotation about the axis. For two different \(v,v'\) their quotient has an integral representative of norm \(M\ll L^4\). The bad area for any collision is \(O(b^4 r^2 L^4)=o(1)\). For the exclusions defining \(\mathcal R\), there are \(O(L^4)\) rotations of norm \(M\le4L^2\): rescale by real units so both quaternion sizes are \(O(L^{1/2})\), then use the rank-eight embedding lattice. Their total bad area is \(O(r^2L^6)=o(1)\).

Choose \(x\in\mathcal R\) outside the collision set, let \(Z_x=\{vx:c_v>0\}\), and put
\[
 \nu=J\sum_{y\in Z_x}\delta_y+(q_t-J|Z_x|)\sigma.
\]
Since \(Jb^2\ll J^{1+4\theta}=o(q_t)\), this measure is positive and Clifford-invariant. Separation gives \(\sup_y\nu(B_r(y))\le J+q_tm_r\ll J\). But \(K_{2,\nu}(x)\ge bJ=J^{1+2\theta+o(1)}\). Thus the cap inequality permits failure of the amplified inequality by a power on this class. For the actual \(D_t\), (6) asserts the forward implication and the equivalence to the cap inequality. \(\square\)

[PROVED] The unconditional cap exponent \((1+d)/(5/2+d)\) in (1) satisfies
\[
 \frac{1+d}{5/2+d}-\frac25=\frac{3d}{5(5/2+d)}>0,\qquad
 \sup_{0<d\le1/10}\frac{5/2+d}{1+d}=\frac52.
\]
Thus (1) alone gives no \(\alpha>5/2\) in the single-scale Gibbs implication.
