[PROVED] **K1.** For arbitrary \(J\ge2,\ a=1/J\), write \(C_a\) for averaging against the probability density of a geodesic \(a\)-cap on \((S^2,\sigma)\), and \(k_{16}(d(z,v))\) for the integral kernel of \(C_a^{16}\). For \(u,v\in[-1,1]\), choose \(z_1,z_2\) with \(x\cdot z_1=u,\ x\cdot z_2=v\). Put
\[
 H_J(u,v)=\int_0^{2\pi} k_{16}(d(z_1,R_x(\phi)z_2))\,\frac{d\phi}{2\pi},
 \qquad H_J^+(u,v)=\tfrac12[H_J(u,v)+H_J(-u,v)].
\]
With \(r=e^{-1/J}\) and \(F_J\) as in M3,
\[
 \begin{gathered}
 0\le H_J(u,v)\ll F_J(u,v),\qquad
 H_J(u,v)=0\quad\text{if } |\arccos u-\arccos v|>16/J,\\
 \tfrac12\int_{-1}^1H_J(u,v)\,dv=1,\qquad
 H_J(u,v)=\sum_{j\ge0}(2j+1)b_j^{16}P_j(u)P_j(v),\quad
 b_j=\frac{\int_{\cos a}^1 P_j(z)\,dz}{1-\cos a}.
 \end{gathered}
\]
Indeed the spherical cap probability density has supremum \(2/(1-\cos a)\ll J^2\). Each further averaging is a contraction on \(L^\infty\), and the support is contained in \(d\le16a\) by the triangle inequality. On this support the spherical Poisson density \((1-r^2)/[(1-r)^2+2r(1-\cos d)]^{3/2}\gg J^2\). Rotation averaging and positivity bound \(H_J\) by a constant times the even Poisson kernel. The marginal is preserved by rotations and composition. Funk–Hecke and the Legendre product identity give the series, absolutely convergent by \(|b_j|\le\min(1,2J/(j+1))\) in computation.md.

[PROVED] **K2.** Set \(N=2^t,\ q=2N-1,\ J=N^{4/11}\ge2,\ W=NJ^{5/4}=N^{16/11}=J^4\). For \(u_p=x\cdot p\), write
\[
 A_j(x)=\tfrac16\sum_{p\in D_t}P_j(u_p),\quad
 S(x)=\tfrac1{36}\sum_{p,p'\in D_t}H_J(u_p,u_{p'})-q^2 .
\]
Then, uniformly in \(x\),
\[
 2^{-16} E_t(J;\hat z,x)\le S(x)
 =\sum_{j\ge2,\ 2\mid j}(2j+1)b_j^{16}A_j(x)^2
 \ll (1+t)^2NJ^2 .
\]
At the prime power \(\mathfrak p^t\), D1.1a and A1.2 identify the spectral coefficient with \(K_{j,t}(x,\hat z)=(2j+1)A_j(x)\), with exactly four \(g\in\mathcal G_t\) over each \(p\in D_t\). Thus \(A_0=q\); the odd coefficients vanish by \(-D_t=D_t\). This also gives the same \(S\) with \(H_J^+\) and folded latitudes. For \(j\le J\) one has \(b_j\ge1/2\); for \(j>0\), Ramanujan gives \(|A_j(x)|\le(1+t)\sqrt N\). Now \(\sum_{j\ge1}(2j+1)\min(1,(2J/(j+1))^{16})\ll J^2\).

[PROVED] **K3.** The identification in K2 fails at the pole for each of \(\widetilde A_j=2I\) and \(\rho_t\) of minor.md C4.1. In fact for each fixed \(t\) the degree limit at the actual pole is
\[
 \lim_{m\to\infty}A_{2m}(\hat z)=\tfrac13 .
\]
Only the two poles contribute, since \(P_{2m}(u)\to0\) for each \(-1<u<1\). Write \(w_j=\Pi_j^C(\hat z,\hat z)\). For even \(j\), \(w_j/(2j+1)=1/3+(2/3)P_j(0)\). For the two modeled moments the limits are, respectively,
\[
 \frac{Q_t(2)}3,\qquad \frac13\int Q_t\,d\rho_t
 =\frac13\left(1+\frac{3b\sqrt N}{t+3}\right)\quad(0<b<1,\ t\ge2).
\]
Here \(|Q_t(2)|=\sqrt N\) for \(4\mid t\); the second equality is the shell orthogonality identity of C4.1. Along \(4\mid t\), the modeled energies at \(J=N^{4/11}\) are \(\gg NJ^2\) and \(\gg_b NJ^2/(t+3)^2\), by summing \(w_j^2/(2j+1)\asymp j\) times the squared modeled multiplier. Dividing by \(W\) gives \(\gg_b J^{3/4}/(t+3)^2\) for both. The simultaneous lattice realization M2a and the midpoint identity \(\{g\in\mathcal G_t:kg\in\mathcal G_t\}=a_k\mathcal G_{t-m}\) for \(\ell(k)=2m\le2t\) apply to the actual word action.

[PROVED] **K4.** Put \(s_0=\lfloor3t/11\rfloor\), \(p_g=g\hat z\), and \(u_g=x\cdot p_g\). Uniformly in \(x\),
\[
 \frac1{24^2}\sum_{g,h\in\mathcal G_t\,:\,\ell(hg^{-1})\le2s_0}
 H_J(u_g,u_h)\ll (1+t)^{O(1)}W .
\]
Indeed K1 and the midpoint estimate (astra_offdiag.md (14)) bound the left side by \((1+t)^{O(1)}\) times
\[
 N2^{s_0}+NJ+\sqrt N J^{3/2}2^{3s_0/2}+\sqrt N J^2 2^{s_0/2}
 \le J^{7/2}+J^{15/4}+J^4+J^{15/4},
\]
since \(2^{s_0}\le J^{3/4}\) and \(N=J^{11/4}\).

[PROVED] **K5.** Put \(w_0=N^{-21/11}\). Uniformly in \(x\), for all large \(t\),
\[
 \#\{(g,h)\in\mathcal G_t^2:\ell(hg^{-1})>2s_0,\ 
      w_0<\min(|u_g-u_h|,|u_g+u_h|),\ |u_g-u_h|\le J^{-1}\}\gg N^2/J=N^{18/11}.
\]
Indeed partition \([-1,1]\) into \(\lceil2J\rceil\) equal intervals with occupancies \(n_i\). Then \(\sum n_i^2\ge (24q)^2/\lceil2J\rceil\). M2e at \(w_0\) for both signs, using \(-D_t=D_t\), removes \(O(N^{12/11+o(1)})\) ordered pairs by the fourfold multiplicity. At length \(2m\), each of \(O(4^m)\) quotients has \(24(2^{t-m+1}-1)\) word pairs by the midpoint identity. Summing \(m\le s_0\) removes \(O(N2^{s_0})=O(N^{14/11})\) more. In particular this lower bound holds at the badly approximable axis \(x_*\) of C1–C2, where the ambient slab with \(b_0=2,\ w=J^{-1}\) contains \(\asymp N^{29/11}\) lattice points by C2.

[PROVED] **K6.** For fixed \(0<\epsilon<6/11\), let \(h=N^{-10/11+\epsilon}=N^{-1}J^{1/4}N^\epsilon\). Uniformly in \(x\), for all sufficiently large \(t\),
\[
 \frac1{24^2}\!
 \sum_{\substack{g,h'\in\mathcal G_t:\ \ell(h'g^{-1})>2s_0,\ |u_g-u_{h'}|\le h\\
                    \min(|u_g-u_{h'}|,|u_g+u_{h'}|)>w_0}}
 H_J(u_g,u_{h'})\gg N^2Jh=N^{16/11+\epsilon}.
\]
Indeed Clifford invariance gives \(\sum_{p\in D_t}pp^\top=|D_t|I/3\), by sign changes, coordinate permutations and trace. At least \((1-1/(3(9/10)^2))|D_t|\) states have \(|u_p|\le9/10\). Partition this interval into \(O(1/h)\) intervals of length at most \(h\); Cauchy–Schwarz yields \(\gg N^2h\) ordered pairs in common intervals.

For \(d(z,v)\le a/4\) one has \(k_{16}(d(z,v))\gg J^2\). In its integral restrict each of the fifteen intermediate sphere points to \(B(z,a/4)\). Every step has length at most \(a\) and the lower bound is \(\sigma(B(z,a/4))^{15}/\sigma(B(z,a))^{16}\gg J^2\). For \(|u|,|u'|\le9/10\) in the same interval, \(|\arccos u-\arccos u'|\ll h=o(a)\). Place their azimuths equal initially. Rotating through \(|\phi|\le a/8\) keeps distance at most \(a/4\) for large \(t\). Thus \(H_J(u,u')\gg J\) there. Convert the resulting state sum to the word sum by M2a. Removing the short quotients and folded gaps at most \(w_0\) costs \(N^{16/11+o(1)}\) by K4 and M3. In particular the signed strip width \(N^{-10/11}\) in V3 at fixed projective \(K\)-axes cannot be increased by a fixed power of \(N\) in a positive deletion of cost \(N^{16/11+o(1)}\). \(\square\)
