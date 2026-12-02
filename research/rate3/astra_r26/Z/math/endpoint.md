[PROVED] Let \(0<d\le1/10\), \(\beta=5/2+d\), \(N=2^t=J^\beta\), \(r=J^{-1}\), \(L=J^{d/4}\), \(z=e_3\). Use probability area \(\sigma\), chord distance, \(m_h=h^2/4\), the Clifford average \(\Pi_C\), and \(B_{y,h}=\Pi_C\mathbf1_{B(y,h)}\). Write \(S_k=24^{-1}\sum_{g\in G_k}g\) for the true parity ball, \(q_k=2^{k+1}-1\), \(A=\sum_{L\le\mathrm N\mathfrak l\le2L}H_{\mathfrak l}\) over odd prime ideals, \(p=\#\{\mathfrak l\}\), \(b=\sum_{\mathfrak l}(1+\mathrm N\mathfrak l)\). For a positive Clifford-invariant rotation sum \(S\) commuting with \(A\), set
\[
 K^{(a)}[S](x)=\frac{\langle B_{x,ar},A^2 S B_{z,r}\rangle}{b m_r},
 \qquad K_k=K^{(2)}[S_k].
\]
With \(\mathcal R=\{x:|R_wx-x|>4r\ (w\in\mathcal O\setminus\mathbb Q(\sqrt2),\ |\mathrm N\operatorname{nrd} w|\le4L^2)\}\), (24B L4–L5) gives
\[
 K_t(x)=q_t b m_{2r}+c_x\sqrt N\,a_t(x),\qquad
 c_x=1/6+o(1)\quad(x\in\mathcal R).
\]
Thus \(\mathrm{S2}(d)\iff\sup_{\mathcal R}K_t\le J^{1+o(1)}\), since \(q_t b m_{2r}\ll J^{1/2+3d/2}\). Here and below \(X\le YN^{o(1)}\) means \(X\ll_\eta YN^\eta\) for every fixed \(\eta>0\).

[PROVED] Put \(n=\lfloor(5/2)\log_2J\rfloor\), \(u=t-n\), \(C_k(h)=\sup_y\#(D_k\cap B(y,h))\). Then
\[
 0\le K_t(x)\le K^{(2)}[S_u S_n](x)\ll b\,2^u C_n(3r),
 \qquad
 \sup_{x\in\mathcal R}a_t(x)\le J^{-1/4+d+o(1)}.                  \tag{1}
\]
Indeed every vertex at distance \(\le t\) of parity \(t\) is reached by a walk of length \(t\). Cutting the walk after \(u\) steps gives an intermediate vertex. For each fixed \(g\in G_t\) there are at least 24 factorizations \(g=g_1g_2\), \(g_1\in G_u,\ g_2\in G_n\), by the 24 choices of a lift of that vertex. This proves the positive operator inequality on nonnegative functions. Move \(A^2 S_u\) to the target. Its rotation weights have sum \(b^2q_u\). An intersection with a source cap of radius \(r\) costs at most \(m_r\) and requires its centre within \(3r\). Each state has four lifts in \(G_n\). Finally \(2^n\asymp J^{5/2}\), \(C_n(3r)\le J^{1+o(1)}\) by (25D D2.5) and a bounded covering. Substitution gives
\[
 K_t\le J^{1+3d/2+o(1)},\qquad
 1+3d/2-\beta/2=-1/4+d,\qquad
 (-1/4+6d/5)-(-1/4+d)=d/5 .
\]

[PROVED] With \(F=\mathbb Q(\sqrt2)\), \(R=\mathbb Z[\sqrt2]\), \(H(a)=|a||a'|\), put
\[
 D_x(r)=\inf_{0\ne a\in R^3} H(a)(r+|a\times x|/|a|).
\]
For the uncentered amplified sum one has, uniformly on \(S^2\),
\[
 K_t(x)\ll N^{o(1)}(1+NL^2 rD_x(r)).
                                                                    \tag{2}
\]
In particular \(D_x(r)\le J^{-1/2-3d/2}\) implies \(K_t(x)\le J^{1+o(1)}\).

*Proof.* Use \(A^2=bI+\sum_{\mathfrak l}H_{\mathfrak l^2}+\sum_{\mathfrak l\ne\mathfrak q}H_{\mathfrak l\mathfrak q}\) (24B L3). In a single primitive term of odd norm ideal \((m)\), \(M=|\mathrm Nm|\le4L^2\). Take one totally positive generator, balanced by a square unit, and the common dyadic norm \(n_t\) of (24B B5), \(|\mathrm N n_t|=N\). A contributing pair of numerators gives \(v=w g\in\mathcal O\), \(\operatorname{nrd}w=m\), \(\operatorname{nrd}g=n_t\), and \(y=R_vz\in B(x,3r)\), up to the finite Clifford averages. They may be absorbed into the left and right rotation sums by their Clifford invariance. Each \(v\) has \(O(1)\) such factorizations. Indeed \(w^{-1}\widetilde w=g\widetilde g^{-1}\in m^{-1}\mathcal O\cap n_t^{-1}\mathcal O=\mathcal O\), and there are only 48 norm-one units. For fixed \(y\) and one \(v_0\) above it, the injective map \(v\mapsto\bar v_0v\) takes values in the integers of \(F(k)\), \(k=e_3\) as a pure quaternion, of relative norm \((n_tm)^2\). The number of ideals of this relative norm is bounded by \(\prod_{\mathfrak p^h\parallel(n_tm)^2}(1+h)\). Generators of a fixed ideal with fixed relative norm differ by a root of unity, since all conjugates of their quotient have modulus one. This bounds the multiplicity by \(N^{o(1)}\).

The vector \(Y=4v k\bar v\in R^3\) has lengths \(4\sigma_i(n_tm)\) in the two embeddings. For \(y\in B(x,3r)\), the interval of first values of \(a\cdot Y\) has length \(O(\sigma_1(n_tm)|a|r(r+|a\times x|/|a|))\) by resolving \(a\) into its components along and perpendicular to \(x\). The second values have absolute value \(\le4\sigma_2(n_tm)|a'|\). Integral norm separation gives at most \(O(1+NM r H(a)(r+|a\times x|/|a|))\) levels. Each level contributes \(N^{o(1)}\) vectors. Indeed three noncollinear vectors span its affine plane. Using their two integral differences as basis and clearing a nonzero minor gives a binary quadratic equation of height \(N^{O(1)}\) with totally positive quadratic part in both embeddings. Completing squares as in Appendix E, Lemma E5, gives \(V^2+D U^2=T\) with \(D\gg0\) in both embeddings and \(|\mathrm NT|\le N^{O(1)}\). For \(T\ne0\), counting ideals above \((T)\) in \(F(\sqrt{-D})\) and at most 12 generators of given norm per ideal gives \(N^{o(1)}\). For \(T=0\) there is at most one solution. A line meets the sphere in at most two points. All height bounds here involve the spanning points alone. Infimize in \(a\). The identity term uses \(M=1\); the other \(p^2\) terms have total coefficient \(p^2/b\ll1\) after normalization. This proves (2). \(\square\)

[PROVED] For fixed \(a\in[2,4]\), let \(S=S_k\ (k\le t)\) or \(S=S_u S_n\), and write \(S1=q(S)1\). Then
\[
 \left\|K^{(a)}[S]-q(S)b m_{ar}\right\|_{L^2(\sigma)}
        \ll (1+t)^2\sqrt N\,r.                                    \tag{3}
\]
Indeed \(\|A^2B_{z,r}\|_2^2=\langle B_{z,r},A^4B_{z,r}\rangle\ll b^2m_r\). To see this, expand four prime steps into primitive rotation sums on the odd local trees. Without a decrease of distance the coefficient is one. A decrease matches a previously chosen prime and costs at most \(2L+1\); at most two decreases occur. The coefficient sum is \(O(p^4+p^3 L+p^2 L^2)=O(b^2)\). Every resulting odd ideal has at most four prime factors with multiplicity. Each corresponding matrix element is \(O(m_r)\): a return of \(z\) within \(2r\) has numerator commuting with \(k\) by (24B B1) since \(8r(2L)^2=o(1)\). The relative-norm ideal count in \(F(k)\) gives \(O(1)\) such numerators per norm. The identity term also costs at most \(m_r\). The centered operator norms on the Clifford invariant subspace are at most \((1+k)2^{k/2}\) for \(S_k\), and \((1+u)(1+n)\sqrt N\) for the product, by the parity-ball spectral estimate in (24B L5). Integration over a radius-\(ar\) cap has \(L^2\) operator norm at most \(m_{ar}\) by Cauchy–Schwarz and Fubini. Dividing the three bounds by \(b m_r\) proves (3).

[PROVED] Fix a maximal chord-\(r\)-separated set \(\mathcal Y\subset S^2\). With the two shorter depths of (1), put
\[
 \mathcal Y_* =\{y\in\mathcal Y:K^{(3)}[S_u S_n](y)>J\},\qquad
 \Omega_t=\bigcup_{y\in\mathcal Y_*} B(y,r).
\]
Then
\[
 |\mathcal Y_*|\ll(1+t)^4 J^{1/2+d},\quad
 \sigma(\Omega_t)\ll(1+t)^4 J^{-3/2+d},\quad
 \sup_{x\notin\Omega_t}K_t(x)\le J.                              \tag{4}
\]
Indeed the covering property and positivity give the third bound by (1). On each of the disjoint radius-\(r/3\) balls at \(y\in\mathcal Y_*\), \(K^{(4)}[S_u S_n]>J\), whereas \(q_u q_n b m_{4r}=o(J)\). Apply (3) and divide by \(J^2m_{r/3}\). In particular \(\dim_{\mathrm H}\limsup_t\Omega_t\le1/2+d\) by summing the powers of the covering diameters for \(J=2^{t/\beta}\).

[PROVED] Let \(\gamma=5/2-11d/12\), let \(v\le\gamma\log_2 J\) be the largest nonnegative integer of parity \(t\), and set \(Z_t=K_t-K_v\). Let \(\Pi_{\le h}\) denote orthogonal projection to spherical harmonic degrees at most \(h=\lfloor J^{3/4-d/2}\rfloor\). Then
\[
 Z_t\ge0,\qquad \|K_v\|_\infty+\|\Pi_{\le h} Z_t\|_\infty\le J^{1+o(1)}.      \tag{5}
\]
Indeed \(G_v\subset G_t\). At depth \(v\) take \(\mu=4/\gamma-8/5\in(0,1/10)\) in the tube inequality of Theorem rate52. A bounded covering absorbs the constant in radius \(3r\) and the Hopf tube comparison. This gives
\[
 C_v(3r)\le 2^{(2/5-\mu/11)v+o(v)}
 \le J^{(6\gamma-4)/11+o(1)}=J^{1-d/2+o(1)}.
\]
As in (1), \(K_v\ll b C_v(3r)\). The addition formula gives \(\|\Pi_{\le h} f\|_\infty\le(h+1)\|f\|_2\), since \(\sum_{j\le h}(2j+1)=(h+1)^2\). Apply (3) to the centered difference and use \((h+1)\sqrt N r\ll J\), \((q_t-q_v)b m_{2r}=o(J)\).

[OPEN] For some fixed \(0<d\le1/10\), with \(t\to\infty\) and the preceding definitions, is
\[
 \sup_{\substack{x\in\mathcal R\cap\Omega_t\\
         D_x(J^{-1})>J^{-1/2-3d/2}}}
       \big[(I-\Pi_{\le\lfloor J^{3/4-d/2}\rfloor})Z_t(x)\big]_+
       \le J^{1+o(1)}\ ?                                         \tag{6}
\]
Here the supremum of the positive part on the empty set is zero.

[PROVED] At each fixed \(d\), (6) is equivalent to \(\mathrm{S2}(d)\). Equations (2), (4), (5) bound the other regions, the shorter lengths and the low degrees by \(J^{1+o(1)}\). Conversely \(Z_t\le K_t\) and (5) bound (6) under \(\mathrm{S2}(d)\). Consequently neither implication is strict on the specified orbit at the same parameters. By (24B P4) their common consequence is \((0,5/2+d)\subseteq\mathfrak R_2\). At \(d=1/10\), (1) leaves the factor \(J^{3/20}\) between its uniform bound \(a_t\le J^{-3/20+o(1)}\) and the target \(J^{-3/10+o(1)}\).

[PROVED] Write \(\mathsf C(\tau)\) for \(C_t(N^{-2/5})\le N^{2/5-\tau+o(1)}\). Then
\[
 \mathrm{S2}(d)\Longrightarrow \mathsf C(2/5-1/\beta),\qquad
 \mathsf C(\tau)\Longrightarrow \mathrm{S2}(d)
 \quad(0<d\le\min(1/10,5\tau/3)).
                                                                    \tag{7}
\]
The first implication follows by cap inclusion from (24B P4). For the second, the critical-depth factor in (1) is at most \(J^{1-5\tau/2+o(1)}\), and \(3d/2\le5\tau/2\). In particular \(\mathrm{S2}(1/10)\Rightarrow\mathrm{S2}(d)\) for \(0<d\le1/39\); (25D D0.6) implies \(\mathrm{S2}(d)\) for \(0<d\le1/60\). These implications compare different parameters. Within the true orbit (7) gives \((\exists d>0:\mathrm{S2}(d))\iff(\exists\tau>0:\mathsf C(\tau))\).

[PROVED] At \(d=1/10\), take \(8\mid t\) and the nonresonant \(x_t=R_w z\) of (24B P1) with \(M=|\mathrm N\operatorname{nrd}w|\le4L^2\). For the true ball,
\[
 D_{x_t}(r)\le16Mr,\quad K_t(x_t)\le J^{7/10+o(1)},\quad
 a_t(x_t)\le J^{-3/5+o(1)}.
\]
Indeed \(4wk\bar w\in R^3\) points along \(x_t\) and has height \(16M\); now use (2). In the two mixed-endpoint realizations of (24B P2), respectively,
\[
 \widetilde a_t(x_t)\gg J^{-1/20}\log J,\qquad
 a^{\rho}_t(x_t)\gg J^{-1/20}.
\]
Both violate the bound on the very centres removed by (2). The multiplicity and separation proof of (2) uses the mixed integral norm \(n_t m\).

[PROVED] For all fixed \(0<d\le1/10\), let the two compressions of (24B P2) be \(S^*=q_tP_0+\lambda_t(I-P_0)\) on the Clifford-invariant space for \(8\mid t\), with \(\lambda_t=\sqrt N\) or \(1+3a\sqrt N/(t+3)\), \(0<a<1\). Then
\[
 \frac{K^{(2)}[S^*](z)}{1+N L^2 rD_z(r)}
 \gg_a \frac{J^{3/4-d}}{1+t}.
\]
Indeed \(D_z(r)=r\), since \(H(v)\ge1\) and \(v=z\) attains equality. Both \(S^*=\lambda_t I+(q_t-\lambda_t)P_0\) and \(A^2-bI\) preserve positivity. The diagonal term contributes at least \(\lambda_t\langle B_{z,2r},B_{z,r}\rangle/m_r=\lambda_t/6\). Thus the mixed-norm estimate (2) fails for both controls throughout the weakened range.

[PROVED] Writing \(D_x>J^{-a}\), \(h=\lfloor J^b\rfloor\), \(v=\gamma\log_2J+O(1)\), \(|\mathcal Y_*|\le J^{c+o(1)}\) in (6), one has
\[
\begin{array}{c|c|c|c|c|c|c|c}
 d&J&a&b&\gamma&c&\log_J\sup_{\mathcal R}(a_t)_+\ \text{upper exponent in (1)}
 &1-\beta/2\\\hline
 1/100&N^{100/251}&103/200&149/200&2989/1200&51/100&-6/25&-51/200\\
 1/10&N^{5/13}&13/20&7/10&289/120&3/5&-3/20&-3/10
\end{array}
\]
All upper exponents allow \(o(1)\).

[OPEN] For the second row, with \(Z_t\) and \(\Omega_t\) from (4)–(5),
\[
 \sup_{x\in\mathcal R\cap\Omega_t,\ D_x(J^{-1})>J^{-13/20}}
       \big[(I-\Pi_{\le\lfloor J^{7/10}\rfloor})Z_t(x)\big]_+\le J^{1+o(1)} .
\]
