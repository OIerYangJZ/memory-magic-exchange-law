[PROVED] Let \(N=2^t,\ k=\lfloor t/5\rfloor\ge3,\ Q=2^k,\ c=N^{2/5},\ q_t=2N-1\). On the Clifford-invariant sphere let \(P_0 f=\int f\,d\sigma\), let \(S_j\) be the dyadic parity ball of mass \(2^{j+1}-1\), and put
\[
 C_k=S_k-S_{k-2},\qquad D_k^*=3Q/2,\qquad
 S^\#=c C_k+(q_t-c D_k^*)P_0,\qquad E_k=D_k\setminus D_{k-2}.
\]
Then \(S^\#\ge0\) on nonnegative functions, \(S^\#1=q_t1\), \([S^\#,H_{\mathfrak a}]=0\) for every odd ideal \(\mathfrak a\), and
\[
 \|S^\#(I-P_0)\|_{2\to2}\ll(1+t)\sqrt N,\qquad
 \nu^\#:=S^\#\Pi_C\delta_z
    =\frac c6\sum_{p\in E_k}\delta_p+(q_t-cD_k^*)\sigma .
 \tag{1}
\]
For \(h_c=N^{-2/5}\),
\[
 \sup_y\nu^\#(B(y,h_c))\asymp N^{2/5}.
 \tag{2}
\]

*Proof.* The difference is the sum on the distance-\(k\) sphere, of mass \(3\cdot2^{k-1}\), with \(cD_k^*=O(N^{3/5})\). Commutation follows from coprime Hecke multiplication and constant preservation. The given parity-ball norm at \(k,k-2\) gives \(\|C_k(I-P_0)\|\ll (1+k)\sqrt Q\) and \(c\sqrt Q\le\sqrt N\). The pole identity (22 D1.1a) gives (1). Write \(s_j=(\sqrt2)^j\), \(R=\mathbb Z[\sqrt2]\), \(F=\mathbb Q(\sqrt2)\), and use a prime for the second embedding. For distinct \(p,\widetilde p\in E_k\), the vector \(s_k(p-\widetilde p)\in R^3\) has a nonzero coordinate of absolute norm at least one and conjugate size at most \(2|s_k'|\). Hence \(|p-\widetilde p|\ge1/(2Q)\). Since \(Q h_c=o(1)\) and \(q_t h_c^2=O(N^{1/5})\), (2) follows. \(\square\)

[PROVED] Fix \(0<d\le1/10\), \(N=J^{5/2+d}\), \(r=J^{-1}\), \(L=J^{d/4}\). For the prescribed prime sum \(A\), write \(A^2=bI+\sum_{i=1}^{p_L^2}H_{\mathfrak a_i}\), \(1\le M_i=\mathrm N\mathfrak a_i\le4L^2\), \(p_L=\#\{\mathfrak l:L\le\mathrm N\mathfrak l\le2L\}\), \(b=A1\). For \(a\in[2,4]\) put \(m_u=u^2/4,\ B_{x,u}=\Pi_C\mathbf1_{B(x,u)}\) and
\[
 K_a^\#(x)=\frac{\langle B_{x,ar},S^\# A^2 B_{z,r}\rangle}{b m_r},
 \qquad \mu_a=q_t b m_{ar}.
\]
Uniformly in \(x\),
\[
 \begin{aligned}
 \langle K_a^\#\rangle&=\mu_a,&
 \|K_a^\#-\mu_a\|_2&\ll(1+t)\sqrt N\,r,\\
 K_a^\#(x)&\ll c+\mu_a,&
 K_a^\#(x)&\ll 1+NL^2rD_x(r),
 \end{aligned}
 \tag{3}
\]
where \(D_x(r)=\inf_{0\ne v\in R^3}(|v|\,|v'|r+|v'|\,|v\times x|)\).
For every \(x_*\in E_k\) and every fixed \(\eta>0\),
\[
 \begin{aligned}
 K_2^\#(x_*)&\ge c/6,& D_{x_*}(r)&\gg Q^{-1}\gg J^{-1/2-3d/2},\\
 |R_w x_*-x_*|&>4r
 &\big(w&\in\mathcal O\setminus F,\quad
   |\mathrm N\operatorname{nrd}w|\le J^{1-2d/5-\eta}\big).
 \end{aligned}
 \tag{4}
\]
In the short-amplifier normalization of 24B L4–L5, \(a_t^\#=(K_2^\#-\mu_2)/(c_x\sqrt N)\), \(c_x\asymp1\) on the nonresonant set. There \(a_t^\#\ll J^{-1/4-d/10}\), and at every \(x_*\in E_k\), \(a_t^\#(x_*)\asymp J^{-1/4-d/10}\).

*Proof.* The mean is the constant component. Cap integration at radius \(ar\) has \(L^2\) norm at most \(m_{ar}\) by Fubini and Cauchy–Schwarz. The short-amplifier pole estimate in the proof of 26Z (3) gives \(\|A^2B_{z,r}\|_2\ll b\sqrt{m_r}\). Now use (1).

For each \(\mathfrak a=1\) or \(\mathfrak a_i\), fix a totally positive generator \(m\), \(M=|\mathrm Nm|\). The centres of \(H_{\mathfrak a} C_k\Pi_C\delta_z\) are \(y=R_w p\), \(p\in E_k\), with \(\operatorname{nrd}w=m\). The dyadic rotations have integral representatives \(u\) of a common norm \(n_k\), \(|\mathrm N n_k|=Q\) (25D D0.3). The product representatives \(v=wu\) have norm \(mn_k\). A fixed product determines its factors up to norm-one units, since \(w^{-1}\widetilde w=u\widetilde u^{-1}\in m^{-1}\mathcal O\cap n_k^{-1}\mathcal O=\mathcal O\). There are 48 such units.

Write \(e\) for the pure quaternion in the direction \(z\). For two representatives \(v_1,v_2\) at the same norm, with images in one \(O(r)\)-cap, \(\bar v_1v_2\) returns \(z\) within \(O(r)\) and has absolute norm of reduced norm \((QM)^2\). The pole gap (24B B1) implies \([\bar v_1v_2,e]=0\), since \(rQM\ll J^{-1/2+7d/10}=o(1)\). For fixed \(v_1\) these relative elements are distinct integers in \(F(e)=\mathbb Q(\zeta_8)\) of relative norm \((mn_k)^2\). The dyadic prime has a unique prime above it (22 D1.1b), hence contributes at most one local ideal choice. The at most two odd prime factors of \(m\), with multiplicity, give at most \(9\) local choices together. The generators of an ideal with fixed relative norm differ by a root of unity. Thus each mixed shell contributes \(O(1)\) rotations in the cap, including normalized Clifford multiplicities. Since \(p_L^2/b\ll1\), cap overlap divided by \(m_r\) is at most one, and \(A^2\) has positive coefficients, (1) gives \(K_a^\#\ll c+\mu_a\).

For \(p\in E_k\), let \(h\) be the least exponent with \(X=s_h p\in R^3\). By the integral-sphere description (22 D1.1a), \(k-1\le h\le k\), and some coordinate of \(X\) is a unit at \((\sqrt2)\). For \(y=R_w p\) put \(Y=4m s_h y\in R^3\). Then \(H(Y):=|Y|\,|Y'|=16M2^h\). If \(0\ne v\in R^3\) is parallel to \(y\), write \(v=\lambda y\) with \(\lambda\in F\). Since \(\lambda^2=v\cdot v\in R\), \(\lambda\in R\). Also \(4m R_{\bar w}v=4m\lambda p\in R^3\). The dyadic valuation of \(\lambda\) is at least \(h-4\), as \(m\) is odd. Hence \(H(v)=|\mathrm N\lambda|\gg Q\). If \(v\times y\ne0\), a nonzero integral coordinate of \(v\times Y\) gives \(|v'|\,|v\times y|\ge H(Y)^{-1}\). Consequently
\[
 D_y(r)\gg\min(Qr,(QM)^{-1}).
\]
If \(|x-y|\le(a+1)r\), the triangle inequality gives \(D_x(r)\ge D_y(r)/(a+2)\). At any such \(x\), \(D_x(r)\gg J^{-1/2-7d/10}\), so \(NL^2 rD_x(r)\gg J^{1+4d/5}\ge c\). Outside these caps only the constant background contributes. Everywhere \(D_x(r)\ge r\) by integral norm separation, hence \(\mu_a\ll NL^2rD_x(r)\).

For \(x_*=p\), take \(M=1\). Since \(Q^2 r\asymp J^{2d/5}\), \(D_{x_*}(r)\gg Q^{-1}\). A return by a noncentral \(w\) within \(4r\) gives \(D_{x_*}(r)\ll r\sqrt{|\mathrm N\operatorname{nrd}w|}\) using \(v=2\operatorname{Im}w\) and \(2|\operatorname{Im}w\times x_*|=\sqrt{\operatorname{nrd}w}\,|R_wx_*-x_*|\). This proves the exclusion in (4). The identity term of \(A^2/b\) contributes at least \(c/6\) since \(B(x_*,r)\subset B(x_*,2r)\) and (1) gives pole mass \(c/6\) there. Finally \(\mu_2\ll J^{1/2+3d/2}=o(c)\) and \(c/\sqrt N=J^{-1/4-d/10}\). \(\square\)

[PROVED] Fix \(x_*\in E_k\), an odd ideal \(\mathfrak b\) of norm \(P\), and a fixed \(\eta>0\) such that \(P\le J^{1-9d/10-\eta}\). Among the primitive correspondences of \(H_{\mathfrak b}\), at most \(J^{o(1)}\min(P,4L^2)\) left unit cosets have
\[
 K_a^\#(R_w x_*)>(q_t-cD_k^*)b m_{ar}.
 \tag{5}
\]
If \(\mathfrak b\) is coprime to every short-amplifier prime, at most \(2^{\omega(\mathfrak b)}\) have (5), and none does if \(-1\) is a nonsquare at any prime divisor. In particular, for a prime of norm \(P>2L\), at most two of the \(P+1\) cosets have (5).

*Proof.* Write \(x_*=R_u z\), \(\operatorname{nrd}u=n_k\). By positivity (5) requires a mixed centre \(R_vz\), \(\operatorname{nrd}v=mn_k\), \(M\le4L^2\), within \((a+1)r\) of \(R_wR_uz\). Since \(rQ\sqrt{MP}\ll J^{-\eta/2}\), the pole gap applied to \(\bar vwu\) gives \(R_w x_*=R_v z\). At odd places \(mR_v z\) is integral. Take \(h\) least with \(X=s_h x_*\in R^3\) and identify \(X\) with its pure integral quaternion. Put \(\mathfrak g=\gcd(\mathfrak b,(m))\), and \(j=v_{\mathfrak p}(\mathfrak b)>0\), \(e=v_{\mathfrak p}(\mathfrak g)\), \(q=\mathrm N\mathfrak p\). In the local split matrix order let \(W\) represent \(w\). Integrality gives \(WX\operatorname{adj}(W)\equiv0\bmod\mathfrak p^{j-e}\). Primitivity and the determinant valuation give elementary divisors \(1,\mathfrak p^j\). Thus for \(1\le l\le j\), the kernel of \(W\bmod\mathfrak p^l\) equals the image of its adjugate and is a rank-one direct summand. If \(j>e\), the kernel at \(l=j-e\) is \(X\)-invariant. Its eigenvalue solves \(T^2=-s_h^2\bmod\mathfrak p^l\). Each root modulo \(\mathfrak p\) lifts uniquely, by the unit derivative, and at each root the other eigenvalue differs by a unit. The corresponding eigenline is unique. Hence at most two lines occur, and zero in the nonsplit case. A line at level \(j-e>0\) has \(q^e\) lifts, by the two affine charts of the projective line over the local ring. For \(e=j\) all \((1+1/q)q^j\) lines are allowed.

The kernels at all full levels \(j\) determine at most one left unit coset. Indeed for two representatives of the same reduced norm and with the same kernels, \(w_2\bar w_1\equiv0\bmod\mathfrak b\), so \(w_2w_1^{-1}\) is a norm-one integral unit. For fixed \(\mathfrak g\), the number of cosets is at most \(2^{\omega(\mathfrak b)}\mathrm N\mathfrak g\). Sum over at most \(\tau(\mathfrak b)\) divisors with \(\mathrm N\mathfrak g\le\min(P,4L^2)\). In the coprime case \(\mathfrak g=1\). \(\square\)

[PROVED] Let \(U=\sum_{\mathrm N\mathfrak a\le J^{B}} u_{\mathfrak a} H_{\mathfrak a}\) on odd ideals with \(B\) fixed, \(u_{\mathfrak a}\ge0\), \(U\ne0\), \(d_{\mathfrak a}=H_{\mathfrak a}1\), \(D=\sum_{\mathfrak a}d_{\mathfrak a}u_{\mathfrak a}^2\), \(G=(U1)^2/D\). For \(S=S_t\) or \(S=S^\#\),
\[
 \begin{aligned}
 K_{a,U}[S](x)&=\frac{\langle B_{x,ar},S U^2 B_{z,r}\rangle}{D m_r},&
 \langle K_{a,U}[S]\rangle&=q_t G m_{ar},\\
 \|K_{a,U}[S]-q_t G m_{ar}\|_2
   &\ll J^{o(1)}\sqrt N\,r(1+rG).
 \end{aligned}
 \tag{6}
\]
In particular the exponent of the given centred variance holds whenever \(G\le J^{1+o(1)}\), including all weights with \(q_t G m_{ar}\le J^{1+o(1)}\) and all prime sums at length \(J^{3/8-d/2}\).

*Proof.* Write \(n(\mathfrak a)=\mathrm N\mathfrak a\), \(\|u\|_*^2=\sum_\mathfrak a n(\mathfrak a)|u_\mathfrak a|^2\). The degree of a local sphere of radius \(i>0\) at residue size \(q\) is \((q+1)q^{i-1}\), so \(n(\mathfrak a)\le d_\mathfrak a\le \tau(\mathfrak a)n(\mathfrak a)\). In the product of radii \(i,j\), the coefficient at \(i+j-2s\) counts intermediate vertices branching off the geodesic by distance \(s\), at its uniquely specified vertex. This count is at most \((1+1/q)q^s\), and equals one if \(s=0\). Taking products at all primes gives, for two coefficient lists of polynomially bounded norms,
\[
 |(uv)_\mathfrak n|\sqrt{n(\mathfrak n)}
 \le J^{o(1)}
 \sum_{\mathfrak i\mathfrak j=\mathfrak n}\sum_{\mathfrak e}
 \alpha_{\mathfrak e\mathfrak i}\beta_{\mathfrak e\mathfrak j},\qquad
 \alpha_\mathfrak a=|u_\mathfrak a|\sqrt{n(\mathfrak a)},\quad
 \beta_\mathfrak a=|v_\mathfrak a|\sqrt{n(\mathfrak a)}.
\]
Here \(\mathfrak e\) has the local exponents \(s\), and \(\prod_{\mathfrak p\mid\mathfrak e}(1+1/n(\mathfrak p))\le\tau(\mathfrak e)\le J^{o(1)}\). Apply Cauchy–Schwarz first in \(\mathfrak e\), then over the \(\le\tau(\mathfrak n)\) factorizations of \(\mathfrak n\). Summing gives \(\|uv\|_*^2\le J^{o(1)}\|u\|_*^2\|v\|_*^2\), since \(\sum_{\mathfrak e,\mathfrak i}\alpha_{\mathfrak e\mathfrak i}^2=\sum_{\mathfrak a}\tau(\mathfrak a)\alpha_\mathfrak a^2\). For the coefficients \(f_\mathfrak n\) of \(U^4\),
\[
 \sum f_\mathfrak n
 \le \|u^4\|_*\Big(\sum_{n(\mathfrak n)\le J^{4B}}1/n(\mathfrak n)\Big)^{1/2}
 \le J^{o(1)}D^2,\qquad
 \sum n(\mathfrak n) f_\mathfrak n\le (U1)^4 .
\]
The number of ideals of rational norm \(n\) is at most \(\tau(n)\), by splitting in the quadratic field. For a single odd ideal \(\mathfrak n\) the shell count in the proof of 26Z (2), applied at \(z\) with height-one direction \(e_3\), gives
\(\langle B_{z,r},H_{\mathfrak n}B_{z,r}\rangle\ll m_r J^{o(1)}(1+n(\mathfrak n)r^2)\).
Consequently \(\|U^2B_{z,r}\|_2^2\ll m_r J^{o(1)}(D^2+r^2(U1)^4)\). Apply cap integration as in (3) and \(\|S(I-P_0)\|\ll(1+t)\sqrt N\), given for \(S_t\) and proved in (1) for \(S^\#\). The mean condition implies \(G\le J^{1/2-d+o(1)}\). At prime length \(T=J^{3/8-d/2}\), Cauchy–Schwarz gives \(G\le\sum_{T\le n(\mathfrak l)\le2T}d_\mathfrak l\le J^{3/4-d+o(1)}\), also for unequal weights. \(\square\)

[PROVED] Set \(\rho=N^{-2/5}\), \((P_\rho f)(y)=m_\rho^{-1}\int_{B(y,\rho)}f\,d\sigma\), \(S^\flat=S^\# P_\rho\). Then (3)–(6) hold with \(S^\flat\) in place of \(S^\#\), including \(K_2[S^\flat](x_*)\ge N^{2/5}/6\) for \(x_*\in E_k\). Uniformly for \(0<v\le\rho\),
\[
 \sup_{x,y}\big(S^\flat\Pi_C\mathbf1_{B(x,v)}\big)(y)
 \ll(1+t)N^{2/5}(v/\rho)^2+Nv^2 .
 \tag{7}
\]
In particular at \(v=N^{-2/5-\mu/4}\), \(\mu\ge0\), this is \(\ll(1+t)N^{2/5-\mu/2}\).

*Proof.* The positive Markov operator \(P_\rho\) commutes with every rotation and has \(L^2\) norm at most one by Cauchy–Schwarz and Fubini. It replaces each atom at a centre \(u\) by the probability measure on \(B(u,\rho)\). Since \(\rho\le r\), each such centre contributing to (3) or (5) lies in the previous cap enlarged by \(\rho\), still of radius \(O(r)\). All gap and content inequalities in those proofs apply at the enlarged fixed constant. At \(x_*\), \(W_2(x_*,y)=1\) whenever \(|x_*-y|\le\rho\), where \(W_2\) is the normalized overlap of a \(2r\)-cap with an \(r\)-cap. This proves the lower bound. The variance estimates use only the centred operator norm.

For any source and any target, only rotations of \(C_k\) with the unsmoothed image in a cap of radius \(2\rho\) can contribute to (7). Cover this cap by a bounded number of caps of radius \(h=\rho/100\). In one such cap choose a numerator \(w_0\) among the arrivals if nonempty. Every \(\bar w_0 w\) returns the source within \(2h\) and has a common reduced norm \(n_k^2\) of absolute norm \(Q^2\). Since \(8hQ^2<1\), the commutator bound of 24B B1 makes all these elements commute. If one is noncentral, all belong to its totally imaginary quadratic centralizer over \(F\). For the ideal \((n_k^2)=\mathfrak P^{2k}\) at most \(2k+1\) ideals have this relative norm, with at most twelve norm-fixed generators per ideal by 24B B2. If all are central there are at most two elements. The map \(w\mapsto\bar w_0w\) is injective. Thus \(O(1+k)\) numerators arrive, up to the fixed Clifford factors. The measure on each \(\rho\)-cap assigns mass at most \(m_v/m_\rho\) to a \(v\)-cap, and the constant background contributes \(O(Nv^2)\). This gives (7). \(\square\)

[FALSE: \(S^\#\) of (1)] Positivity, mass \(q_t\), commutation with all odd Hecke operators, the centred spectral norm in (1), the critical cap bound (2), the short baseline \(\sup_{\mathcal R}a_t\le J^{-1/4+d+o(1)}\), and the global bounds (3), (6) imply \(\sup_{x\in\mathcal R,\ D_x(r)>J^{-1/2-3d/2}}K_2(x)\le J^{1+o(1)}\) for some fixed \(d\in(0,1/10]\).

*Proof.* Equations (3)–(4) give \(K_2^\#(x_*)\asymp N^{2/5}=J^{1+2d/5}\) for every such \(d\). \(\square\)
