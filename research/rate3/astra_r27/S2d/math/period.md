[PROVED] \(F=\mathbb Q(\sqrt2),\ R=\mathbb Z[\sqrt2],\ D=(-1,-1)_F,\ z=k,\ E=F(k),\ \zeta=(1+k)/\sqrt2\). For the Clifford order \(\mathcal O=R+R(1+i)/\sqrt2+R(1+j)/\sqrt2+R(1+i+j+k)/2\),
\[
 E\cap\mathcal O=\mathcal O_E=\mathbb Z[\zeta],\qquad \operatorname{Cl}(\mathcal O_E)=1.
\]
Indeed \(\zeta=\sqrt2+\sqrt2(1+i+j+k)/2-(1+i)/\sqrt2-(1+j)/\sqrt2\). Rounding the four rational coordinates of any element of \(E\) modulo \(\mathbb Z\) leaves a remainder \(v=\sum_{i=0}^3 e_i\zeta^i\), \(|e_i|\le1/2\), satisfying
\[
 N_{E/\mathbb Q}v=\Big(\sum e_i^2\Big)^2
 -2(e_0e_1-e_0e_3+e_1e_2+e_2e_3)^2<1 .
\]
Here \(\sum e_i^2\le1\), with equality only at the corners where the second squared expression is \(1/4\). Thus \(\mathbb Z[\zeta]\) is norm-Euclidean in its fraction field \(E\), hence principal and integrally closed. Every element of the order \(\mathcal O\) is integral. \(\square\)

[PROVED] Put \(T(\mathbb A_F)=\mathbb A_E^\times/\mathbb A_F^\times\). Let \(\Phi_f\) be a left \(D^\times(F)\)-invariant automorphic function with trivial central character, right \(\widehat{\mathcal O}^{\times}\)-invariance and \(\Phi_f((g_1,g_2),1_f)=f(R_{g_1}z)\). Then, with probability measure,
\[
 \mathcal P_E(\Phi_f):=\int_{T(F)\backslash T(\mathbb A_F)}\Phi_f(t)\,dt=f(z).
\]
Indeed each finite idele \(t_f\) has the same valuations as a single \(e\in E^\times\) by principality. Now \(e^{-1}t_f\in\widehat{\mathcal O}_E^\times\), and the first real component of \(e^{-1}t\) centralizes \(k\). The quotient is compact since it is the continuous image of the product of the compact finite unit groups and the two real circles. With probability measure on the projective quaternionic automorphic quotient, the one finite ideal class in the S2 realization identifies the norm of the lift with \(\|\Phi_f\|_2^2=\int_{S^2}|f(y)|^2d\sigma(y)\) since integration reduces to Haar probability on the two compact real projective groups modulo the finite projective unit group. The function is independent of the second real factor, and \(g_1\mapsto R_{g_1}z\) carries Haar probability to area probability. \(\square\)

[PROVED] For a finite place \(v\) of \(F\), let \(q=Nv\), \(\chi_v\) be the quadratic character for \(E_v/F_v\) (trivial in the split case), and \(\lambda=\sqrt q(\alpha+\alpha^{-1})\), \(|\alpha|=1\). Write \(h_n\) for the spherical function on the \((q+1)\)-regular tree with adjacency eigenvalue \(\lambda\), \(h_0=1\). In the split local quaternion algebra of the S2 realization, let \(o\) be the tree vertex whose endomorphism order is \(\mathcal O_v\), and put \(d(g)=d(o,go)\). Give the image of \(\mathcal O_{E,v}^\times\) in \(T_v=E_v^\times/F_v^\times\) measure one. Then
\[
 I_v:=\int_{T_v}h_{d(g)}\,dg=
 \begin{cases}
  1,& E_v/F_v\text{ unramified quadratic},\\
  1+\lambda/(q+1),&v=(\sqrt2),\\
  \dfrac{q-1}{q+1}\dfrac{q+1+\lambda}{q+1-\lambda},& E_v=F_v\times F_v .
 \end{cases}
\]
Indeed the lattice at the base vertex is \(\mathcal O_{E,v}\)-stable by \(\mathcal O_E\subset\mathcal O\). Identifying the two-dimensional space with \(E_v\) makes this lattice a fractional \(\mathcal O_{E,v}\)-ideal, locally principal (componentwise in the split case). Units fix its vertex. For inert \(v\) all of \(T_v\) is represented by units. At odd \(v\) the polynomial \(X^2+1\) has unit discriminant. At \((\sqrt2)\), \(N_{E/\mathbb Q}(1-\zeta)=2\) and \(2=\prod_{a=1,3,5,7}(1-\zeta^a)\), each factor a unit multiple of \(1-\zeta\) by its norm and divisibility. Thus \(1-\zeta\) represents the second unit coset of \(T_v\) and has determinant \(2-\sqrt2\) of valuation one, hence distance one. At split \(v\), representatives \((\varpi^n,1)\), \(n\in\mathbb Z\), have distances \(|n|\). Now \(h_1=\lambda/(q+1)\) and \(q h_{n+1}=\lambda h_n-h_{n-1}\) for \(n\ge1\), by counting adjacent vertices. Thus
\[
 \sum_{n\ge0}h_n u^n=\frac{1+(h_1-\lambda/q)u}{1-(\lambda/q)u+u^2/q}.
\]
The denominator has roots of absolute value \(\sqrt q\). Evaluating twice the series at one and subtracting one gives the split integral. \(\square\)

[PROVED] Write \(L_v(s,\pi)=\prod_{a=\alpha,\alpha^{-1}}(1-aq^{-s})^{-1}\), \(L_v(s,\pi,\mathrm{Ad})=\prod_{a=1,\alpha^2,\alpha^{-2}}(1-aq^{-s})^{-1}\) (products with multiplicities), and \(\zeta_v(s)=(1-q^{-s})^{-1}\). For unramified \(\chi_v\), the twist replaces \(a\) by \(\chi_v(\varpi)a\) in the standard factor, and \(L_v(s,\chi)=(1-\chi_v(\varpi)q^{-s})^{-1}\). For ramified \(\chi_v\) both twisted standard and character factors equal one. Then
\[
 I_v\frac{L_v(1,\pi,\mathrm{Ad})L_v(1,\chi)}
 {\zeta_v(2)L_v(1/2,\pi)L_v(1/2,\pi\otimes\chi)}=1 .
\]
Indeed with \(D_\pm=1\pm\lambda/q+1/q\), one has \(D_+D_-=(1-\alpha^2/q)(1-\alpha^{-2}/q)\). The ratio inverse to the displayed local \(L\)-factor quotient is respectively \(1,\ D_+/(1+1/q),\ (1-1/q)D_+/((1+1/q)D_-)\) at the inert, ramified and split places. \(\square\)

[CONDITIONAL: global trivial-character Waldspurger test-vector formula] For \(j>0\) let \(\mathcal B_j\) be a real orthonormal joint Hecke basis of the Clifford-invariant degree-\(j\) harmonics (probability area). In the hypothesis let \(f\) transfer to its cuspidal Jacquet–Langlands representation \(\pi_f\), of weight \((2j+2,2)\), trivial central character and level one. The hypothesis used here is that the squared period of the unit automorphic vector equals a constant depending only on the global measures times
\[
 \frac{\Lambda(1/2,\pi_f)\Lambda(1/2,\pi_f\otimes\chi_{E/F})}
 {\Lambda(1,\pi_f,\mathrm{Ad})}
 \prod_v\left(
 \frac{L_v(1,\pi_f,\mathrm{Ad}) L_v(1,\chi_{E/F})}
 {\zeta_v(2) L_v(1/2,\pi_f) L_v(1/2,\pi_f\otimes\chi_{E/F})}
 \int_{T_v}\langle \pi^D_{f,v}(t)u_v,u_v\rangle\,dt\right).
\]
Here \(\Lambda\) includes the archimedean factors, \(u_v\) is the unit spherical vector at finite places, the unit weight-zero vector for the rotation torus in the degree-\(j\) representation at the first real place and the unit trivial vector at the second. The real torus measures are probabilities. Consequently, whenever \(s_j:=\sum_{g\in\mathcal B_j}|g(z)|^2>0\),
\[
 \frac{|f(z)|^2}{s_j}=\frac{W_f}{\sum_{g\in\mathcal B_j}W_g},\qquad
 W_f=\frac{L_{\rm fin}(1/2,\pi_f)L_{\rm fin}(1/2,\pi_f\otimes\chi_{E/F})}
 {L_{\rm fin}(1,\pi_f,\mathrm{Ad})}.
\]
In particular for \(p_{j,f}=W_f/\sum_{g\in\mathcal B_j}W_g\),
\[
 \sum_{f\in\mathcal B_j}p_{j,f}^2\le j^{-1/6+o(1)}
 \quad(2\mid j,\ j\to\infty),\qquad
 \frac1H\sum_{\substack{H\le j\le2H\\2\mid j}}\sum_{f\in\mathcal B_j}p_{j,f}^2
 \le H^{-1/3+o(1)} .
\]
Indeed the finite local normalized factors equal one, the two real test vectors are torus fixed, and all remaining archimedean factors depend only on \(j\). For even \(j\to\infty\), \(s_j\asymp j\) by the six-pole projector formula below. Dividing the fourth-moment bounds in \(\mathrm{pole.md}\) (3) by \(s_j^2\) gives the two inequalities. \(\square\)

[PROVED] Let \(0<d\le1/10,\ \beta=5/2+d,\ N=2^t=J^\beta,\ L=J^{d/4},\ r=1/J,\ m_h=h^2/4\). Write \(B_{y,h}=\Pi_C\mathbf1_{B_h(y)}\) for chord caps projected by the order-24 Clifford average. With the odd-prime amplifier \(A\mathbf1=b\mathbf1\) and dyadic parity ball \(S_t\) of S2 put
\[
 K_t(x)=\frac{\langle B_{x,2r},A^2S_t B_{z,r}\rangle}{b m_r},\qquad
 T_m U(x)=\int_0^{2\pi}e^{-im\phi}U(R_{z,\phi}x)\frac{d\phi}{2\pi}.
\]
Then, uniformly in \(x\in S^2,\ m\in\mathbb Z\),
\[
 |T_mK_t(x)|\le T_0K_t(x)\ll N^{o(1)}(1+N L^2r^2)
 =J^{1/2+3d/2+o(1)}. \tag{1}
\]
In fact \(A^2=bI+\sum_{\mathfrak l}H_{\mathfrak l^2}+\sum_{\mathfrak l\ne\mathfrak q}H_{\mathfrak l\mathfrak q}\) by tree multiplication. For each ordered odd norm term \((m_0)\), put \(M=|N_{F/\mathbb Q}m_0|\le4L^2\). The identity has \(M=1\). In the integral-numerator realization of S2 (24B L3–L5 and B5), a contributing rotation has numerator \(v=w g\in\mathcal O\) with \(\operatorname{nrd}(w)=m_0,\ \operatorname{nrd}(g)=n_t,\ (n_t)=(\sqrt2)^t\). Clifford averages are absorbed by bi-invariance. The multiplicity of such a product is bounded independently of \(M,t\) since, if \(wg=\widetilde w\widetilde g\), then \(w^{-1}\widetilde w=g\widetilde g^{-1}\in m_0^{-1}\mathcal O\cap n_t^{-1}\mathcal O=\mathcal O\) by coprimality. Its reduced norm is one. Such elements form a fixed finite set since \(\mathcal O\) embeds discretely in \(\mathbb H^2\) and both lengths equal one.

Put \(n=n_t m_0,\ y=R_vz,\ \rho=|z\times x|\). A cap intersection costs at most \(m_r\) and requires \(|y-R_{z,\phi}x|\le3r\). Then \(|z\cdot y-z\cdot x|\ll r(\rho+r)\) by resolving \(z\) along and perpendicular to \(R_{z,\phi}x\), using \(1-y\cdot R_{z,\phi}x\le9r^2/2\). The fraction of admissible angles for this \(y\) is \(\ll\min(1,r/\rho)\), interpreted as one at \(\rho=0\), since the chord between any two participating targets is \(2\rho|\sin((\phi-\phi')/2)|\le6r\).
For \(v=a+bi+cj+e k\), \(2a,2b,2c,2e\in R\), and
\[
 u=4(a^2+e^2-b^2-c^2)\in R,\qquad
 \sigma_1u=4\sigma_1 n\,z\cdot y,\qquad |\sigma_2u|\le4\sigma_2 n .
\]
Distinct \(u\) have first embeddings separated by \(1/(8\sigma_2 n)\) since their difference has nonzero integral norm. There are \(O(1+NM r(\rho+r))\) values. A fixed \(u\) determines both relative norms
\[
 N_{E/F}(2a+2e k)=(4n+u)/2,\qquad
 N_{E/F}(2b+2c k)=(4n-u)/2.
\]
Each has both embeddings between zero and \(4\sigma_i n\). For a nonzero relative norm \(s\), the corresponding ideal divides \((s)\) in \(\mathcal O_E\) since \(\xi\bar\xi=s\). The number of such ideals is at most \(\tau(|N_{E/\mathbb Q}s|)^4=N^{o(1)}\) since each rational prime has at most four prime ideals above it and each possible exponent is at most its exponent in \(|N_{E/\mathbb Q}s|\ll(NM)^2\). The divisor bound follows for each \(\epsilon>0\) by \(h+1\le 2^h\le p^{\epsilon h}\) at \(p\ge 2^{1/\epsilon}\) and \(\sup_h(h+1)p^{-\epsilon h}<\infty\) at the finitely many other primes. Generators differ by units of absolute value one at both complex places, a fixed finite set by discreteness. A zero norm forces \(\xi=0\). Thus each \(u\) contributes \(N^{o(1)}\) numerators. Finally
\[
 \min(1,r/\rho)(1+NM r(\rho+r))\ll 1+NM r^2 .
\]
For \(p\) amplifier primes, \(p\ll L\) since each rational prime below such an ideal is at most \(2L\) and has at most two primes above it. Hence \(p^2/b\ll1\) by \(b\ge Lp\). Summation of the normalized identity and the \(p^2\) other terms gives (1) by positivity. \(\square\)

[PROVED] Let \(\mathcal H_j\) be the degree-\(j\) spherical harmonics, \(\mathcal B_j\) a joint orthonormal Hecke basis of \(\mathcal H_j^C\), \(\mathcal B_0=\{1\}\), and
\[
 e_j(x)=\sum_{f\in\mathcal B_j} f(x)\overline{f(z)},\quad
 P=\bigoplus_{j\ge0}\operatorname{proj}_{\mathbb Ce_j},\quad
 \operatorname{proj}_{\{0\}}=0 .
\]
Then \(P\) applied to the amplified kernel satisfies
\[
 \|PK_t\|_\infty\ll\|\Pi_C T_0K_t\|_\infty\ll J^{1/2+3d/2+o(1)} .\tag{2}
\]
Indeed the reproducing kernel for \(\mathcal H_j\) is \((2j+1)P_j(x\cdot y)\), since rotation invariance and the zonal spherical harmonic equation give a multiple of the Legendre polynomial \(P_j\) with \(P_j(1)=1\), and the trace equals \(\dim\mathcal H_j=2j+1\). The Clifford orbit of \(z\) is the six coordinate poles. Hence
\[
 s_j=e_j(z)=(2j+1)\alpha_j,\qquad
 \alpha_j=(1+(-1)^j+4P_j(0))/6 .
\]
Averaging about \(z\) on \(\mathcal H_j\) is projection onto its zonal line, so \(\Pi_C T_0|_{\mathcal H_j^C}=\alpha_j\operatorname{proj}_{\mathbb Ce_j}\). For even \(j\ge4\), \(1/\alpha_j=3/(1+u_j)\), \(u_j=2P_j(0)\), \(|u_j|\le3/4\). In fact \(P_{2n}(0)=(-1)^n\prod_{k=1}^n(1-1/(2k))=O((n+1)^{-1/2})\) by the Legendre recurrence and \(1-a\le e^{-a}\). The great-circle averaging operator \(G\), integrating on \(\{y:y\cdot x=0\}\) with probability measure, acts on \(\mathcal H_j\) by \(P_j(0)\) by averaging first about the axis \(x\) and evaluating at the equator. Thus the polynomial \(3\sum_{k=0}^5(-2G)^k\) is bounded on \(L^\infty\). The remaining coefficients \(3u_j^6/(1+u_j)=O(j^{-3})\) define a bounded \(L^\infty\) multiplier supported on even \(j\ge4\), since each degree projector has norm at most \(2j+1\) by its kernel and Cauchy–Schwarz on the reproducing vectors. A finite-rank correction on \(j=0,2\) accounts for \(\alpha_0=1,\ e_2=0\), and the odd components of \(\Pi_C T_0\) vanish. This bounded inverse on the range gives (2) by (1). \(\square\)

[PROVED] Let \(h_{j,f}\) denote the eigenvalue of \(A^2S_t\) on \(f\in\mathcal B_j\), and put \(c_j(h)=\frac12\int_{1-h^2/2}^1 P_j(s)\,ds\). Define
\[
 \overline h_j=s_j^{-1}\sum_{f\in\mathcal B_j}h_{j,f}|f(z)|^2\quad(s_j>0),\qquad
 \overline h_j=0\quad(s_j=0).
\]
Then
\[
 (I-P)K_t(x)=\frac1{b m_r}
 \sum_{j\ge0}c_j(r)c_j(2r)\!
 \sum_{f\in\mathcal B_j}(h_{j,f}-\overline h_j)f(x)\overline{f(z)}.\tag{3}
\]
The coefficient of the cap at \(y\) against \(f\) is \(c_j(h)\overline{f(y)}\), by averaging about \(y\) and integrating in latitude. In each degree, projection of \(\sum_f h_{j,f}f\overline{f(z)}\) onto \(e_j\) is \(\overline h_j e_j\). Absolute convergence is uniform for fixed \(t\) since the \(h_{j,f}\) and their weighted means are bounded by the finite rotation mass, \(\sum_{j,f}|c_j(r)f(z)|^2\le m_r\), and \(\sum_{j,f}|c_j(2r)f(x)|^2\le m_{2r}\). Cauchy–Schwarz on the tails gives uniform convergence from the first series. \(\square\)

[PROVED] For \(8\mid t\), let \(S^*=q_tP_0+\lambda_t(I-P_0)\) on Clifford invariants, where \(P_0\) projects onto constants, \(q_t=2N-1\), and \(\lambda_t=\sqrt N\) or \(\lambda_t=1+3a\sqrt N/(t+3)\) with fixed \(0<a<1\). Replacing \(S_t\) by \(S^*\) gives
\[
 (PK^*)(z)=K^*(z)\ge\lambda_t/6,\qquad
 \frac{\|PK^*\|_\infty}{1+N L^2r^2}\gg_a\frac{J^{3/4-d}}{1+t}.
\]
For the first coefficient \(U_t(2/\sqrt8)=1\) at \(8\mid t\), giving the \(2I\) control. For the second, let \(\mu_{\rm KM}\) be the root spectral measure of adjacency on the trivalent tree, \(d\nu=(1+\lambda/3)d\mu_{\rm KM}\), \(Q_l(\lambda)=2^{l/2}U_l(\lambda/\sqrt8)\), \(B_0=1,B_1=\lambda,\ B_l=Q_l-Q_{l-2}\) for \(l\ge2\). The tilted control is \(d\rho_t=(1+a B_t/\|B_t\|_{\infty,[-\sqrt8,\sqrt8]})d\nu\). Acting on the root mass, \(B_l\) gives the indicator of the \(l\)-sphere by the walk recurrence. Thus the \(B_l\) are orthogonal for \(\mu_{\rm KM}\), \(\int B_t^2d\mu_{\rm KM}=3\cdot2^{t-1}\), and \(\int Q_t\,d\nu=1\) by telescoping at even \(t\). Bipartiteness gives \(\int \lambda Q_t B_t\,d\mu_{\rm KM}=0\). At \(\lambda=\sqrt8\cos\theta\), \(B_t/\sqrt N=U_t(\cos\theta)/2+\cos(t\theta)\), whose absolute maximum is \((t+3)/2\). Consequently \(\int Q_t\,d\rho_t=1+3a\sqrt N/(t+3)\).

The equality at \(z\) follows from reproduction in every degree and the convergence proof of (3). Both \(S^*-\lambda_t I\) and \(A^2-bI\) preserve positivity. For small \(r\) the six caps of radius \(2r\) at the signed coordinate axes are disjoint, whence \(\langle B_{z,2r},B_{z,r}\rangle=m_r/6\). The two lower bounds follow. \(\square\)
