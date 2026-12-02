[PROVED] **Lemma S1 (reciprocal odd divisors).**
Let \(R=\mathbb Z[\sqrt2],\ F=\mathbb Q(\sqrt2),\ \varpi=\sqrt2,\ s=\varpi^t,\ N=s^2,\ t\ge2\).
Write \(x'\) for conjugation in \(F\), \(Q(\mathfrak a)=|R/\mathfrak a|\), \(\chi(\mathfrak a)=\chi_{-4}(Q(\mathfrak a))\) for odd integral ideals, and \(\mathscr B_t=\{w\in R:|w|,|w'|\le s\}\).
Let \(f_t(w)=\#\{p\in D_t:sp_3=w\}\).
For \(w\in\mathscr B_t\setminus\{\pm s\}\) put
\[
 M_w=((s^2-w^2))_{\rm odd},\qquad c(w)=1-\tfrac12\mathbf1_{\varpi\nmid w},\qquad
 P_D(w)=8c(w)\sum_{\substack{\mathfrak a\mid M_w\\ Q(\mathfrak a)\le D}}\chi(\mathfrak a),\qquad D\ge1 .
\]
Put \(P_D=0\) elsewhere. Then \(\chi(M_w)=1\) and
\[
 \begin{aligned}
 T_D(w)&=f_t(w)-2P_D(w)\\
 &=8c(w)\sum_{\mathfrak a\mid M_w}\chi(\mathfrak a)
 \left(1-\mathbf1_{Q(\mathfrak a)\le D}
          -\mathbf1_{Q(M_w/\mathfrak a)\le D}\right).
 \end{aligned}                                                        \tag{S1}
\]
At \(w=\pm s\), \(T_D(w)=1\).
Indeed \(f_t(w)=8c(w)\sum_{\mathfrak a\mid M_w}\chi(\mathfrak a)\) by D1.1b,c.
If \(j=v_\varpi(w)<t\), write \(v=w/\varpi^j,\ e=t-j\). Then
\[
 Q(M_w)=\mathrm N_{F/\mathbb Q}(2^e-v^2)
 =2^{2e}-2^e\operatorname{Tr}(v^2)+(\mathrm N_{F/\mathbb Q}v)^2\equiv1\pmod4
\]
by total positivity, \(e\ge1\), even trace and odd \(\mathrm N v\).
Otherwise \(w/s\in R\) has both conjugates of absolute value at most one and \(|w/s|<1\), hence \(w=0,\ M_w=R\).
Thus \(\chi(\mathfrak a)=\chi(M_w/\mathfrak a)\). \(\square\)

[PROVED] **S2.** For every axis-parallel rectangle \(B\subset[-s,s]^2\) of Euclidean area \(V\), with any choices of endpoint inclusion, write \(w\in B\) for \((w,w')\in B\). Uniformly for \(1\le D\le N\),
\[
 \sum_{w\in B}2P_D(w)=\frac{12 C_D}{\sqrt8} V+
 O\!\left(D\log(2D)\log(2N)\right),\quad
 C_D=\sum_{\substack{Q(\mathfrak a)\le D\\(\mathfrak a,2)=1}}
       \frac{2^{\omega(\mathfrak a)}\chi(\mathfrak a)}{Q(\mathfrak a)}.
                                                                    \tag{S2}
\]
Indeed for each odd \(\mathfrak a\), \(\mathfrak a\mid M_w\) has exactly \(2^{\omega(\mathfrak a)}\) classes modulo \(\mathfrak a\): \(w\equiv\pm s\) independently at each prime power since \(2s\) is invertible. The mean of \(c\) modulo \(\varpi\) is \(3/4\).
For each ideal \(\mathfrak l\) and class the count in \(B\) is
\[
 V/(\sqrt8 Q(\mathfrak l))+O(\log(2+V/Q(\mathfrak l))).
\]
In fact \(R\) is norm-Euclidean. Divide by a generator of \(\mathfrak l\) and balance the side lengths by a power of \(1+\sqrt2\). For positive side lengths both become \(\asymp\sqrt{V/Q(\mathfrak l)}\). At each integer \(b\), the section in the coordinate \(a\) of \(a+b\sqrt2\) is the intersection of two intervals with endpoint slopes \(\pm\sqrt2\) in \(b\).
The continuous section length is compactly supported and piecewise affine with bounded slopes and boundedly many corners. Trapezoidal summation differs from its integral by \(O(1)\). The rounding errors on each linearity interval are differences of translates of \(\{\pm\sqrt2 b\}-1/2\). Their partial sums through \(K\) terms are \(O(\log(2+K))\), uniformly in the translate: on a convergent block of length \(q_i\) comparison with the \(1/q_i\) grid costs \(O(1)\), and the bounded partial quotients give \(O(\log(2+K))\) such blocks. A degenerate rectangle or a changed edge contains at most one point per edge by injectivity of each embedding. The two excluded polar points cost \(O(1)\) per class.
Finally \(\#\{\mathfrak b:Q(\mathfrak b)\le X\}\ll X\) by balanced generators and a lattice count in a square of side \(O(\sqrt X)\), whence \(\sum_{Q(\mathfrak a)\le D}2^{\omega(\mathfrak a)}\le\sum_{Q(\mathfrak b\mathfrak c)\le D}1\ll D\log(2D)\). \(\square\)

[PROVED] **S3.** For every \(\epsilon>0\),
\[
 C_D=\frac{L(1,\chi_{-4})^2 L(1,\chi_{-8})^2}{(1-2^{-2})\zeta(2)L(2,\chi_8)}
      +O_\epsilon(D^{-1/4+\epsilon})
 =\frac1{\sqrt2}+O_\epsilon(D^{-1/4+\epsilon}).
                                                                    \tag{S3}
\]
Indeed for \(\Re z>1\) the Dirichlet series of the numerators of \(C_D\) is
\[
 \frac{L_F(z,\chi)^2}{\zeta_F^{(2)}(2z)}
 =\frac{L(z,\chi_{-4})^2 L(z,\chi_{-8})^2}{\zeta_F^{(2)}(2z)}.
\]
The first equality of Euler products uses \(1+2\sum_{k\ge1}\chi(\mathfrak l)^k x^k=(1-x^2)/(1-\chi(\mathfrak l)x)^2\) at every odd prime, the second uses \(\chi_{-8}=\chi_8\chi_{-4}\) on odd integers and rational splitting in \(F\).
The product of two of the numerator characters has coefficient partial sums \(O(\sqrt X)\) by the hyperbola identity and bounded character sums (Dirichlet convolution). Group the four factors into two pairs and apply hyperbola again: the absolute coefficient sums weighted by \(n^{-1/2}\) through \(\sqrt X\) are \(O(X^{1/4}\log(2X))\) per pair by the divisor bound in mean. This gives \(O(X^{3/4}\log(2X))\) for the fourfold partial sums. The reciprocal zeta factor converges absolutely at \(\Re z=3/4\). Partial summation proves the error. The elementary evaluations are \(L(1,\chi_{-4})=\pi/4,\ L(1,\chi_{-8})=\pi/\sqrt8,\ L(2,\chi_8)=\pi^2/(8\sqrt2)\) (the cotangent partial fraction identity and its derivative over residues modulo eight).
In particular for \(D=N^{4/5}\),
\[
 \sum_{w\in\mathscr B_t}2P_D(w)=12N+O_\epsilon(N^{4/5+\epsilon}),
 \qquad \sum_w T_D(w)=O_\epsilon(N^{4/5+\epsilon}),
\]
by \(|D_t|=6(2N-1)\) and \(V=4N\). \(\square\)

[PROVED] **S4.** For an even real weight \(g\) on \(\mathscr B_t\) define
\[
 A_j(g)=\tfrac16\sum_w g(w)P_j(w/s),\quad
 E_K(g)=\sum_{2\le j\le K,\ 2\mid j}(2j+1)|A_j(g)|^2,\quad
 S_J(g)=\sum_{j\ge2,\ 2\mid j}(2j+1)b_j^{16}|A_j(g)|^2
\]
with \(b_j\) of K1. Uniformly for \(K,J\ge2,\ 1\le D\le N\), putting \(M=D\log(2D)\log(2N)\),
\[
 E_K(2P_D)\ll M^2 K^2\log(2K),\qquad S_J(2P_D)\ll M^2 J^2\log(2J).
                                                                  \tag{S4}
\]
Indeed \(\nu=\tfrac16\sum_w2P_D(w)\delta_{|w|/s}-(8NC_D/\sqrt8)\,du\) on \([0,1]\) has \(\sup_{I\ {\rm interval}}|\nu(I)|\ll M\) by S2 on both preimages, whose total area is \(4N|I|\); the point \(w=0\) costs \(O(1)\) since \(P_D(0)=8\). The nonconstant even Legendre moments annihilate \(du\). The signed-measure dual inequality D1.4c with \(\lceil K\rceil\) angular cells gives
\[
 E_K(2P_D)\ll M^2\sum_{0\le i<\lceil K\rceil}\frac{K^2}{i+1}\ll M^2 K^2\log(2K).
\]
For \(j>2J\) use \(|b_j|\le2J/(j+1)\) of K1 on dyadic \(j\)-blocks and sum \(\sum_{l\ge1}2^{-16(l-1)}E_{2^{l+1}J}(2P_D)\). In particular,
\[
 \begin{aligned}
 J=N^{4/11},\ D=J:\quad
 (\mathrm{R3})&\ \Longleftrightarrow\ S_J(T_D)\le N^{16/11+o(1)},\\
 J=N^\kappa,\ D=(N/J)^{1/2},\quad \kappa\in\{1/3,2/5\}:\quad
 \mathrm{PC}(\kappa)&\ \Longleftrightarrow\ \exists B:\ E_J(T_D)\ll NJ(1+t)^B .
 \end{aligned}
\]
For the first equivalence use R1, R3, K2 to compare the centered positive-kernel sum with \(S_J(f_t)\) up to \(O(N^{16/11+o(1)})\). For the second use D1.4d. Apply the triangle inequality in the two energy seminorms in both directions. \(\square\)

[PROVED] **S5 (complete inverse phases).** Let \(n=2s,\ \delta=2\sqrt2,\ e_c(v)=\exp(2\pi i\operatorname{Tr}_{F/\mathbb Q}(v/(\delta c)))\) for \(0\ne c\in R\). For \(x\bmod c\) a unit denote its inverse by \(x^*\). Set
\[
 K_c(a,b)=\sum_{x\bmod c}^{*}e_c(ax+bx^*),\quad Q=Q((c)).
\]
If \((d,c)=1\), \(d\mid m,\ c\mid n-m\), then \(m=dv,\ v\equiv nd^*\bmod c\).
Consequently the additive expansion of the congruence is
\[
 \mathbf1_{v\equiv nd^*\ (c)}=Q^{-1}\sum_{b\bmod c}e_c(bv-bnd^*),\quad
 \sum_{x\bmod c}^{*} U(x)e_c(-bnx^*)
   = Q^{-1}\sum_{a\bmod c}\widehat U(a)K_c(a,-bn),
 \quad \widehat U(a)=\sum_x U(x)e_c(-ax).
\]
This applies to the divisor pairs \((d)\mid(s-w),\ (c)\mid(s+w)\) of S1 away from \(2\), since \(\gcd(d,c)\mid 2s\). For any \(c\) one has
\[
 \frac1Q\sum_{h\bmod c}K_c(a,b+h)\overline{K_c(a',b'+h)}=K_c(a-a',b-b').
\]
Hence for \(a=a'\) this equals the Ramanujan sum \(\sum_{x\bmod c}^*e_c((b-b')x)\), and \(\sum_{b\bmod c}|K_c(a,b)|^2=Q\varphi((c))\).
All identities follow by orthogonality since \(\delta R\) is the different.
For an odd prime ideal \((c)\) and \(a\not\equiv0\), the finite-field Weil estimate \(|K_c(a,b)|\le2\sqrt Q\) gives
\[
 \frac{Q-1}{2\sqrt Q}\le \frac1Q\sum_{b\bmod c}|K_c(a,b)|\le\sqrt{Q-1}.
\]
The lower bound is the second moment divided by the supremum, the upper bound is Cauchy–Schwarz. \(\square\)

[PROVED] **S6 (short shift completion).** Take one generator per nonzero ideal of \(R\). For \(\psi\in C_c^\infty(\mathbb R^2),\ H_1,H_2>0,\ A=H_1H_2\ge1,\ u_1,u_2\in\mathbb R\) write \(W(h)=\psi((h-u_1)/H_1,(h'-u_2)/H_2)\).
Let \(c,d\) be chosen generators and \(L=Q(\operatorname{lcm}((c),(d)))\).
For all \(B>0\), uniformly in all additive arguments,
\[
 \sum_{h\in R}W(h) K_c(a,b+h)\overline{K_d(a',b'+h)}
 =\mathbf1_{c=d}\frac A{\sqrt8}\!\left(\int\psi\right) K_c(a-a',b-b')
 +O_{B,\psi}\!\left(A Q((c))Q((d))(1+A/L)^{-B}\right).
                                                                  \tag{S6}
\]
Indeed write each phase in \(h\) as \(\exp(2\pi i\operatorname{Tr}(h\xi))\), \(\xi=\delta^{-1}(x^*/c-y^*/d)\).
Each character \(h\mapsto e_c(hx^*)\) has conductor \((c)\), so the difference is trivial precisely for \(c=d,\ x=y\). Otherwise its conductor \(\mathfrak m\) divides the least common multiple, and every \(v\in\xi+\delta^{-1}R\) has \(|vv'|\ge1/(8Q(\mathfrak m))\).
In Poisson summation the scaled frequencies \((H_1v,H_2v')\) then have sup norm at least \(\sqrt{A/(8L)}\). Distinct such frequencies are separated in sup norm by at least \(\sqrt{A/8}\). Fourier decay and summation over separated points give the displayed error after at most \(Q((c))Q((d))\) inverse phases. For the trivial character omit its zero Fourier mode in the error. For coprime \((c),(d)\) every difference character has conductor exactly \((cd)\) by the Chinese remainder theorem. In particular
\[
 A=N^{3/5},\ L\le N^{1/2},\ Q((c)),Q((d))\le N^{1/2}
 \quad\Longrightarrow\quad \text{error in (S6)}\ll_{B,\psi} N^{-B};
 \qquad Q((c))\asymp Q((d))\asymp N^{1/2},\ (c,d)=1\ \Longrightarrow\ L\asymp N .
\]
\(\square\)

[PROVED] **S7 (round 11 exponent comparison).**
For \(\varepsilon=N^{-2/5},\ Y=N\varepsilon=N^{3/5},\ \theta\ge0\), the full-interval \(2/3\) and the short-smooth \(1/2+\theta\) error profiles satisfy
\[
 \frac{N^{2/3}}Y=N^{1/15},\qquad
 \frac{N^{1/2+\theta}(N/Y)^{1/2}}{Y}=N^{1/10+\theta}.
\]
The differencing implication for a summatory remainder \(G\) is
\[
 \sup_{N\le x\le 2N+Y}|G(x)|\le N^{2/3}
 \quad\Longrightarrow\quad
 \sup_{N\le x\le2N}|G(x+Y)-G(x)|\le2N^{2/3}.
\]
The profile alone permits equality, e.g. \(G(x)=N^{2/3}\cos(\pi(x-N)/Y)\).
For the dual-length profile \(Q^2/(\varepsilon N)\), \(Q\asymp\sqrt N\) gives \(Q^2/(\varepsilon N)\asymp N^{2/5}\).
Thus the rational sharp-cutoff \(2/3\) benchmark in round 11 would require an exponent gain of \(1/15+\eta\) to yield \(O(Y N^{-\eta})\) by differencing alone. The comparison is an implication about these error profiles. \(\square\)

[PROVED] **S7a (Hilbert Rankin–Cohen coefficient).**
Let \(t\ge2\) be even, \(r\ge1,\ \ell=8r,\ k=\ell+1,\ K=F(i),\ \mathcal O=\mathbb Z[e^{\pi i/4}],\ \mathfrak P=(1-e^{\pi i/4}),\ n=2s\).
Write \(a_1\) for the chosen complex embedding and \(e(x)=\exp(2\pi ix)\). On \(\mathbb H^2\), for \(\Lambda\in\{\mathcal O,\mathfrak P\}\), put
\[
 \theta_{\Lambda,r}(\tau)
 =\sum_{a\in\Lambda}a_1^\ell\,
    e\big((a\bar a)\tau_1+(a\bar a)'\tau_2\big),\quad
 D_1=(2\pi i)^{-1}\partial_{\tau_1},
\]
\[
 [f,g]_d=\sum_{a=0}^d(-1)^a
    {k+d-1\choose d-a}{k+d-1\choose a}\,(D_1^a f)(D_1^{d-a}g),
 \qquad
 H_{r,d}=[\theta_{\mathcal O,r},\theta_{\mathcal O,r}]_d+
         [\theta_{\mathfrak P,r},\theta_{\mathfrak P,r}]_d\quad(d\ge0).
\]
There is a fixed congruence subgroup \(\Gamma\subset\mathrm{SL}_2(R)\), independent of \(r,d,t\), on which \(\theta_{\Lambda,r}\) is cuspidal of weight \((k,1)\) and \(H_{r,d}\) is cuspidal of weight \((2k+2d,2)\). For the coefficient \(a_\infty(H;n)\) of \(e(n\tau_1+n'\tau_2)\) and the fibre sums \(F_z(\ell)=\sum_{p:\, sp_3=z}e^{i\ell\arg(p_1+ip_2)}\) of round 24A, F2, one has
\[
 \frac{a_\infty(H_{r,d};n)}{16 n^d s^\ell}
 =\sum_{z\in\mathscr B_t\setminus\{\pm s\}} F_z(\ell)
   (1-(z/s)^2)^{\ell/2}P_d^{(\ell,\ell)}(z/s).
                                                                  \tag{S7a}
\]
Here \(P_d^{(\ell,\ell)}\) is the Jacobi polynomial with \(P_d^{(\ell,\ell)}(1)=\binom{d+\ell}{d}\).

*Proof.* Apply the harmonic theta transformation law (Poisson summation) for the totally definite binary \(F\)-quadratic space \((K,a\mapsto a\bar a)\). Its Schwartz function has finite part \(\mathbf1_{\widehat\Lambda}\) and archimedean harmonic polynomials \((a_1^\ell,1)\) of degrees \((\ell,0)\). At each real place the Gaussian with a homogeneous harmonic polynomial of degree \(j\) has holomorphic weight \(1+j\) (Fourier transform of a harmonic polynomial times a Gaussian). At finite places the rank-two Weil representation acts through \(\mathrm{SL}_2\); its two fixed Schwartz functions have an open compact stabilizer containing a common principal congruence subgroup of sufficiently divisible level. Intersect that subgroup with \(\mathrm{SL}_2(R)\) to obtain \(\Gamma\). Under the slash operator of any \(\gamma\in\mathrm{SL}_2(F)\) the theta transformation replaces the finite Schwartz function by its Weil transform. The constant term is zero since \(a\bar a=0\) implies \(a=0\) and \(0^\ell=0\).
The first-place Rankin–Cohen covariance gives weight \(2k+2d\) there, and multiplication gives weight two at the second place. Explicitly, for the first-place weight-\(k\) slash action of \(\gamma=\left(\begin{smallmatrix}a&b\\c&e\end{smallmatrix}\right)\), set \(X=c/(2\pi i(c\tau_1+e))\). The product rule yields
\[
 (D_1^j f)|_{k+2j}\gamma=
 \sum_{v=0}^j {j\choose v}(k+v)_{j-v}
 X^{j-v}D_1^v(f|_k\gamma),
\]
where \((x)_u=x(x+1)\cdots(x+u-1)\). On substitution in the bracket the coefficient of \(X^{d-v-w}D_1^v(f|\gamma)D_1^w(g|\gamma)\) for \(v+w<d\) is proportional to
\(\sum_{i=0}^{d-v-w}(-1)^i\binom{d-v-w}{i}=0\).
Thus the same bracket formula holds in each cusp expansion. Positive-definiteness and the vanishing theta constants give cuspidality.

For \(m\gg0\) in \(R\), the \(m\)-coefficient of \(\theta_{\mathcal O,r}\) is \(8m^{\ell/2}A_\ell((m))\) by D1.1c and F2, using positive real \(m\) at the first place. For \(\theta_{\mathfrak P,r}\) multiply this by \(\mathbf1_{\varpi\mid m}\) since \(v_{\mathfrak P}(a)=v_{\varpi}(a\bar a)\).
Pair \(m=s-z\) with \(n-m=s+z\); both are totally positive exactly for \(z\in\mathscr B_t\setminus\{\pm s\}\). Their product is \(b_z=s^2-z^2\), and both are divisible by \(\varpi\) precisely if \(\varpi\mid z\). The sum of the two products of theta coefficients is therefore
\[
 64(1+\mathbf1_{\varpi\mid z})b_z^{\ell/2}
        A_\ell((s-z))A_\ell((s+z))=16 b_z^{\ell/2}F_z(\ell)
\]
by F2, including unrepresented latitudes. The bracket inserts
\[
 \sum_{a=0}^d(-1)^a {\ell+d\choose d-a}{\ell+d\choose a}
        m^a(n-m)^{d-a}=n^dP_d^{(\ell,\ell)}(1-2m/n).
\]
Use \(1-2m/n=z/s\) to obtain (S7a). \(\square\)

[PROVED] **S7b.** For any Petersson-orthonormal basis \(\mathcal F_{r,d}\) of \(S_{(2k+2d,2)}(\Gamma)\), let
\[
 c_{r,d}(n)=\sum_{f\in\mathcal F_{r,d}}\langle H_{r,d},f\rangle\,a_\infty(f;n).
\]
Take the inner product linear in its first argument. For \(G(u)=(1-u^2)^{\ell/2}\sum_{d=0}^q h_dP_d^{(\ell,\ell)}(u)\), the exact finite-degree test is
\[
 \sum_{z\ne\pm s}F_z(\ell)G(z/s)
 =\frac1{16s^\ell}\sum_{d=0}^q h_d n^{-d}c_{r,d}(n).
\]
Indeed expand \(H_{r,d}\) in the indicated space and apply (S7a). In particular the unnormalized spherical moment of degree \(j=\ell+d\) and order \(\ell\) is
\[
 \sum_{p\in D_t}P_j^\ell(p_3)e^{i\ell\phi_p}
 =\frac{(j+1)_\ell}{2^\ell}\,
      \frac{c_{r,d}(2s)}{16(2s)^d s^\ell}.
\]
The polar summands are zero, and
\(P_j^\ell(u)=(-1)^\ell (1-u^2)^{\ell/2}2^{-\ell}(j+1)_\ell P_d^{(\ell,\ell)}(u)\) by the Legendre differentiation formula. These expansions use the Fourier coefficient functional at the specified cusp and index for every basis vector. \(\square\)

[PROVED] **S7c.** For either parity let \(\epsilon=t\bmod2,\ h=\varpi^\epsilon s=2^{\lceil t/2\rceil}\) and put
\[
 H^{(\epsilon)}_{r,d}=
 [\theta_{\mathfrak P^\epsilon,r},\theta_{\mathfrak P^\epsilon,r}]_d+
 [\theta_{\mathfrak P^{\epsilon+1},r},\theta_{\mathfrak P^{\epsilon+1},r}]_d.
\]
On a common congruence subgroup for the three lattices \(\mathcal O,\mathfrak P,\mathfrak P^2\),
\[
 \frac{a_\infty(H^{(\epsilon)}_{r,d};2h)}{16(2h)^d h^\ell}
 =\sum_{z\in\mathscr B_t\setminus\{\pm s\}} F_z(\ell)
   (1-(z/s)^2)^{\ell/2}P_d^{(\ell,\ell)}(z/s).
\]
Indeed the \(m\)-coefficient of \(\theta_{\mathfrak P^v,r}\) acquires the multiplier \(\mathbf1_{\varpi^v\mid m}\). In the first bracket take \(m=h-\varpi^\epsilon z\); the divisibility condition is precisely \(z\in R\), and the additional divisibility in the second bracket is \(\varpi\mid z\). The totally positive summands \(m,2h-m\) correspond to \(|z|,|z'|<s\). At the dyadic prime the change in the product of the two ideal coefficients is the factor \(\chi_\ell(\mathfrak P)^{2\epsilon}=\chi_\ell(\varpi\mathcal O)^\epsilon=1\). Apply the Jacobi identity in S7a with \(1-2m/(2h)=z/s\). \(\square\)

[OPEN] **S8.**
\[
 \begin{gathered}
 J=D=N^{4/11},\quad T_D(\pm s)=1,\quad T_D(w)\ \text{as in (S1)},\\
 \forall\eta>0\quad S_J(T_D)\ll_\eta N^{16/11+\eta}.
 \end{gathered}
\]
