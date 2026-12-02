[PROVED] Let \(F=\mathbb Q(\sqrt2)\), \(R=\mathbb Z[\sqrt2]\), \(z=k\), \(E=F(k)\), \(C\) the rotational Clifford group, \(m_s=s^2/4\), \(N=2^t=J^\beta\), \(\beta=5/2+d\), \(0<d\le1/10\), \(r=J^{-1}\). Let \(A_0\) be the stated prime amplifier of length \(J^{d/4}\), \(b_0=A_0\mathbf1=J^{d/2+o(1)}\) (identifying constants with scalars), \(T=S_tA_0^2\), \(q_t=2N-1\). With \(dT(u)\) its bi-\(C\)-invariant rotation measure, put
\[
 K_a(x)=\frac1{b_0m_r}\int
 \sigma(B(x,ar)\cap B(uz,r))\,dT(u),\qquad
 \mu_a=\int K_a\,d\sigma=q_t b_0m_{ar}.
\]
Indeed integrating in \(x\) gives \(m_{ar}m_r\) per rotation, and \(T\mathbf1=q_tb_0^2\).

[PROVED] Let \(\mathcal I\) be a nonempty finite set of distinct odd integral ideals of norms \(M_{\mathfrak m}=\mathrm N\mathfrak m\le H\). For each \(\mathfrak m=(m)\) choose one totally positive generator and put
\[
 X_m^*=\{w\in\mathcal O:\operatorname{nrd}w=m,\ 
 w\notin\mathfrak p\mathcal O\ (\mathfrak p\mid\mathfrak m)\},\qquad
 D_{\mathfrak m}=M_{\mathfrak m}\prod_{\mathfrak p\mid\mathfrak m}
 (1+(\mathrm N\mathfrak p)^{-1}).
\]
For \(B=\sum_{\mathfrak m}\lambda_{\mathfrak m}H_{\mathfrak m}\), \(\lambda_{\mathfrak m}\ge0\), set
\[
 W=\sum_{\mathfrak m}D_{\mathfrak m}\lambda_{\mathfrak m},\quad
 V=\sum_{\mathfrak m}D_{\mathfrak m}\lambda_{\mathfrak m}^2,\qquad
 s_h=\sum_{\mathfrak m}\frac{\lambda_{\mathfrak m}}{48}
 \#\{w\in X_m^*:\operatorname{dist}(R_w z,Cz)\le h\}.
\]
The rotation count per primitive sphere is \(24D_{\mathfrak m}\), with coefficient \(1/24\) per rotation in \(H_{\mathfrak m}\). In fact \(X_m^*\) has \(48D_{\mathfrak m}\) numerators by 24B L3, the local distance-\(e\) sphere having \((q+1)q^{e-1}\) vertices for \(e\ge1\). Exactly the pair \(w,-w\) represents a given rotation at fixed \(m\). Conjugation preserves each sphere. Grouping by left \(C\)-cosets gives \(D_{\mathfrak m}\) evaluations, each with coefficient one, for \(H_{\mathfrak m}\) applied to a \(C\)-invariant function.

[PROVED] For \(0\le h\le r\), \(r\) sufficiently small,
\[
 s_h K_2(x)\ \le\ (B K_{2+h/r})(x).
 \tag{1}
\]
Indeed the cap-intersection kernel depends only on the distance between the two cap centres. Applying \(B\) in the target variable and commuting \(B\) through \(T\) replaces \(uz\) in the integral by \(ugz\), integrated first over \(u\) and then over \(g\) with the rotation measure of \(B\). This commutation holds on \(C\)-invariant functions by 24B L3–L5. The bi-invariant measures permit inserting \(\Pi_C\) on the source cap. If \(|gz-cz|\le h\), \(c\in C\), the shortest rotation from \(ucz\) to \(ugz\) moves every point by at most \(h\). Thus
\[
 \sigma(B(x,2r+h)\cap B(ugz,r))\ge
 \sigma(B(x,2r)\cap B(ucz,r)).
\]
Right \(C\)-invariance of \(T\) makes the integral of the right side equal to \(b_0m_rK_2(x)\). Positivity gives (1).

[PROVED] Write
\[
 n_{\mathfrak m}=\tfrac18\#(X_m^*\cap E).
\]
Then \(s_0=\sum_{\mathfrak m}\lambda_{\mathfrak m}n_{\mathfrak m}\). Indeed \(R_wz=z\) is \(wk=kw\), equivalently \(w\in E\). Left multiplication by norm-one Clifford lifts gives equal counts for each of the six points of \(Cz\), so the full coefficient is \(6/48=1/8\). More explicitly, if every \(\mathfrak p\mid\mathfrak m\) splits in \(E/F\), then \(n_{\mathfrak m}=2^{\omega(\mathfrak m)}\). If any such \(\mathfrak p\) is inert, \(n_{\mathfrak m}=0\), with \(n_{(1)}=1\).

Indeed \(E=\mathbb Q(\zeta_8)\), \(\zeta_8=(1+k)/\sqrt2\), and \(\mathcal O\cap E=\mathbb Z[\zeta_8]\) by 24B B6. This ring is norm Euclidean. For the error \(v=\sum_{j=0}^3 e_j\zeta_8^j\) after rounding four coefficients, \(|e_j|\le1/2\) and
\[
 \tfrac12(|v(\zeta_8)|^2+|v(\zeta_8^3)|^2)=\sum e_j^2\le1.
\]
Equality in the last inequality requires all \(|e_j|=1/2\), in which case \(e_0e_1+e_1e_2+e_2e_3-e_0e_3\ne0\) by \(e_2=\pm e_0\). The two squared moduli then differ. Thus \(|\mathrm N_{E/\mathbb Q}v|<1\). Each relative-norm ideal above \(\mathfrak m\) has a generator of relative norm \(m\), since the totally positive units of \(R\) are squares. Its generators of that norm form a coset of \(\mu_8\), by the norm-one unit computation of 24B B6. For split \(\mathfrak p^e\Vert\mathfrak m\), primitivity permits exactly the exponent pairs \((e,0),(0,e)\), and at an inert prime it permits only \(e=0\). Indeed \(\mathfrak p\mathcal O\cap E=\mathfrak p(\mathcal O\cap E)\) by principality. Only primes above \(2\) can ramify in \(E/F\).

[PROVED] For \(H\ge2\) the exact finite-support optimum is
\[
 \max_{\lambda\ge0,\ V=1}s_0
 =\left(\sum_{\mathfrak m\in\mathcal I}\frac{n_{\mathfrak m}^2}
 {D_{\mathfrak m}}\right)^{1/2}=:\mathcal Q.
 \tag{2}
\]
For \(\mathcal Q>0\) take \(\lambda_{\mathfrak m}=n_{\mathfrak m}/(D_{\mathfrak m}\mathcal Q)\). For \(\mathcal Q=0\) every admissible vector attains zero (for nonempty \(\mathcal I\)). This is Cauchy–Schwarz. In particular a split prime of norm \(q\) contributes \(4/(q+1)\) to \(\mathcal Q^2\), its square \(4/(q(q+1))\), and a product of distinct split prime powers contributes the product of the individual terms. Uniformly,
\[
 \mathcal Q^2\le\sum_{\mathrm N\mathfrak m\le H}
 \frac{\tau(\mathfrak m)^2}{\mathrm N\mathfrak m}\ll(\log(2H))^4.
 \tag{3}
\]
Indeed \((e+1)^2\le {e+3\choose3}\) for \(e\ge0\), so \(\tau^2\) is bounded by the fourfold ideal divisor function. Each ideal of norm \(\le U\) has an \(R\)-generator with both real embeddings of absolute value \(O(\sqrt U)\) by rescaling with \(1+\sqrt2\), and the lattice of the two real embeddings has \(O(U)\) elements in this box for \(U\ge1\). Dyadic summation gives \(\sum_{\mathrm N\mathfrak a\le H}1/\mathrm N\mathfrak a\ll\log(2H)\). Four independent such sums bound (3).

[PROVED] For the support of all odd ideals of norm \(\le H\), the optimal gain in (2) satisfies
\[
 \mathcal Q\asymp \log(2H).
\]
Indeed put \(a(\mathfrak m)=n_{\mathfrak m}^2 M_{\mathfrak m}/D_{\mathfrak m}\) and \(Z(s)=\sum_{\mathfrak m\ {\rm odd}}a(\mathfrak m)M_{\mathfrak m}^{-s}\). At a split odd prime of norm \(q\) its Euler factor is \(1+4q^{-s}/((1+1/q)(1-q^{-s}))\), and at an inert prime it is one. For \(1<s\le2\), comparison with the square of the ideal zeta function of \(E\) omitting primes above two gives
\[
 Z(s)\asymp \left(\sum_{\mathfrak b\subset\mathcal O_E,\ (\mathfrak b,2)=1}({\rm N}\mathfrak b)^{-s}\right)^2 .
\]
The local factors of the square are \((1-q^{-s})^{-4}\) and \((1-q^{-2s})^{-2}\), respectively. The ratios are positive and \(1+O(q^{-2})\) uniformly, and \(\sum_{\mathfrak p}q^{-2}<\infty\) by the ideal count used in (3).

The number of odd integral ideals of \(\mathcal O_E\) of norm \(\le X\) is \(\asymp X\) as \(X\to\infty\). Each is principal by the Euclidean calculation above. Balance the two complex absolute values of a generator using powers of \(1+\sqrt2\), so each is \(O(X^{1/4})\), and the rank-four lattice yields the upper bound. Conversely choose generators in \(1+2\mathcal O_E\) with both absolute values in \([X^{1/4}/2,X^{1/4}]\). This region contains \(\gg X\) points of the translated lattice, since it contains a four-dimensional box of side \(\gg X^{1/4}\). The possible ratios of generators for the same ideal lie in the finite set of units with both absolute values \(\le2\). Partial summation gives \(Z(1+u)\asymp u^{-2}\) for \(0<u\le1\). Thus
\[
 \mathcal Q^2\le e Z(1+1/\log H)\ll (\log H)^2.
\]
For the reverse inequality use \(u=C/\log H\). The part of \(Z(1+u)\) with \(M_{\mathfrak m}>H\) is at most \(e^{-C/2}Z(1+u/2)\le Z(1+u)/2\) for a sufficiently large fixed \(C\) and large \(H\). The other terms sum to at most \(\mathcal Q^2\).

[PROVED] Choose left \(C\)-coset representatives \(g_{\mathfrak m,j}\), \(1\le j\le D_{\mathfrak m}\), on each primitive sphere. At a centre \(x\) suppose the points \(y_{\mathfrak m,j}=g_{\mathfrak m,j}x\) with \(\lambda_{\mathfrak m}>0\) are pairwise chord-\(r\)-separated. For \(0\le h\le r\), letting \(v=2+h/r\),
\[
 s_h K_2(x)\le W\mu_{v+1/3}+
 \sqrt{V}\,m_{r/3}^{-1/2}\|K_{v+1/3}-\mu_{v+1/3}\|_2
 \le WJ^{1/2+3d/2+o(1)}+\sqrt V J^{5/4+d/2+o(1)} .
 \tag{4}
\]
Indeed (1) bounds the left side by \(\sum_{\mathfrak m,j}\lambda_{\mathfrak m}K_v(y_{\mathfrak m,j})\). On \(B(y,r/3)\), \(K_{v+1/3}\ge K_v(y)\). The balls are disjoint, so
\[
 \sum_y[K_v(y)-\mu_{v+1/3}]_+^2
 \le m_{r/3}^{-1}\|K_{v+1/3}-\mu_{v+1/3}\|_2^2 .
\]
Apply weighted Cauchy–Schwarz, then the supplied 26Z (3), since \(2\le v+1/3<4\).

[PROVED] For fixed \(\eta\ge0\), the two terms of the final power bound in (4), divided by \(s_h>0\), have respective exponents at most \(1+3d/2-\eta\) only if
\[
 W/s_h\le J^{1/2-\eta+o(1)},\qquad
 s_h/\sqrt V\ge J^{1/4-d+\eta-o(1)}.
 \tag{5}
\]
Indeed subtract \(1/2+3d/2\) and subtract from \(5/4+d/2\), respectively. The baseline is \(\eta=0\). The bound \(K_2\le J^{1+o(1)}\) requires \(\eta=3d/2\), giving exponents \(1/2-3d/2,\ 1/4+d/2\). At \(h=0\), (3) contradicts the second condition already for \(\eta=0\) and any \(H\le J^C\) with \(C\) fixed.

[PROVED] For \(0\le h\le r\) and fixed \(C>0\), \(2\le H\le J^C\),
\[
 4h\sqrt H<1\ \Longrightarrow\ s_h=s_0,\qquad
 s_h\le J^{o(1)}(\sqrt V+h^2W).
 \tag{6}
\]
Indeed after undoing a Clifford unit suppose \(|R_wz-z|\le h\). For \(w=a+bi+cj+ek\), \(b,c\in\tfrac12 R\), this gives
\[
 |b|,|c|\le h\sqrt{\sigma_1m}/2,\qquad
 |b^\bullet|,|c^\bullet|\le\sqrt{\sigma_2m}.
\]
A nonzero entry has absolute field norm at least \(1/4\), so \(4h\sqrt H<1\) forces \(b=c=0\). In general distinct possible first embeddings of either entry are separated by \(\ge1/(8\sqrt{\sigma_2m})\). There are \(O((1+h\sqrt{M_{\mathfrak m}})^2)\) pairs. For each, \(2a+2ek\) has relative norm \(4(m-b^2-c^2)\), whose absolute norm is \(O(M_{\mathfrak m})\). A nonzero relative norm admits \(O_\delta(M_{\mathfrak m}^{\delta})\) generators for each fixed \(\delta>0\) by the split-ideal divisor count and the eight norm-one units. Zero determines \(a=e=0\). The divisor bound follows by bounding \(e+1\) by \(q^{\delta e}\) for large \(q\) and by \(O_{q,\delta}(q^{\delta e})\) at the finitely many small primes. Hence \(s_h\ll_\delta H^\delta\sum_{\mathfrak m}\lambda_{\mathfrak m}(1+h^2 M_{\mathfrak m})\), including the six Clifford image choices. The term \(\sum\lambda_{\mathfrak m}\) is \(\ll\sqrt{V\log(2H)}\) by Cauchy–Schwarz and the ideal count in (3), and the other term is at most \(h^2W\).

[PROVED] For any fixed \(\epsilon>0\), \(2\le H\le J^C\) and \(s_h\ge J^\epsilon\sqrt V>0\),
\[
 W/s_h\ge J^{2-o(1)} \qquad(0\le h\le J^{-1}).
\]
Divide (6) by \(s_h\) and absorb \(J^{-\epsilon+o(1)}\). Consequently (5) is infeasible for every \(\eta\ge0\) throughout \(0<d\le1/10\). This infeasibility concerns the explicit bound (4).
