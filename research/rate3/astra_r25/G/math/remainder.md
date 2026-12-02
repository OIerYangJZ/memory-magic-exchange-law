[PROVED] **Lemma R25.1.** Let \(z=(0,0,1),\ N=2^t,\ q=2N-1,\ J=N^{4/11}\ge2,\ W=N^{16/11}\), and let \(R_t,S,H_J,b_j,L_x,\Phi_x\) be as in round 24C, R1, K1–K2 and V1–V3. Put
\[
 c_j=(2j+1)b_j^{16},\quad M_i=\sum_{j\ge1}j^i c_j,\quad
 B=\frac1{36}\#\{(p,p')\in D_t^2:|z\cdot p|=|z\cdot p'|\},
\quad D=\frac1{36}\!\sum_{|z\cdot p|=|z\cdot p'|} H_J(z\cdot p,z\cdot p').
\]
For \(0\le\rho\le N^{-10/11}/8\),
\[
 \sup_{d(x,z)\le\rho}(R_t(x)-q^2)\le
 \left(\sqrt{S(z)}+(t+1)\sqrt N\,\rho\sqrt{M_2}\right)^2
 -\frac D2+2\rho B M_1.                                                \tag{1}
\]
*Proof.* Let \(p\ne p'\), \(z\cdot(p-p')=0\), \(d=|p-p'|,\ d'=|(p-p')^\bullet|,\ \eta=|x\cdot(p-p')|\). Then \(\eta\le d\sin\rho\). Taking \(a=z\) in V3 gives \(\Phi_x(p,p')\le 2d'd\sin\rho\le8\rho\). Hence every equal signed polar pair is deleted, including \(p=p'\). At \(z\), its total mass is at least \(D/2\), since \(H_J(u,-u)\le H_J(u,u)\) by the nonnegative Legendre coefficients, and each fibre at \(u\ne0\) has the same size as its antipode. On a unit-speed great circle through \(x,z\), \(P_j(x\cdot p)\) has trigonometric degree at most \(j\) and sup norm at most one. Bernstein therefore bounds the change of each kernel entry by \(2\rho M_1\). The deleted mass at \(x\) is at least \(D/2-2\rho B M_1\).

For the unit degree-\(j\) zonal vectors \(e_j(x)\), the addition identity and \(\|P_j'\|_\infty\le j^2\) give \(\|e_j(x)-e_j(z)\|^2=2(1-P_j(x\cdot z))\le j^2\rho^2\). By the Hecke identity and Ramanujan, \(A_j(x)=\tfrac16\sum_pP_j(x\cdot p)\) satisfies \(|A_j(x)-A_j(z)|\le(t+1)\sqrt N j\rho\) for \(j>0\). Apply the triangle inequality with weights \(c_j\) to \(\sqrt{S(x)}\). Subtract the deleted mass. \(\square\)

[NUMERICAL] \(\texttt{remainder_polar.csv}\). With \(\rho=N^{-10/11}/16,\ d=2\lceil8J\rceil,\ G=2^{\lceil\log_2(12d)\rceil}\), the entries use \(B/W\) from the diagonal tail column of round 24C, \(\texttt{cap_slabs.csv}\). The diagonal lower estimate is \(\big(\widetilde D_d-B\sum_{2\mid j\le d}c_j(7!)^2(2j\pi/(2G))^{14}/14!\big)/W\). For \(m=\lceil40J\rceil\), the upper estimates of \(M_i\) use
\[
 \sum_{j=1}^m c_j j^i+\frac{2(2J)^{16}}{(14-i)m^{14-i}},\qquad i=1,2 .
\]
For \(t=(8,12,16,20,24,27,30)\) the values of the right side of (1) divided by \(W\), rounded to two decimals, are
\[
 (-1.80,-1.98,-2.02,-2.29,-2.32,-2.19,-2.05).
\]

[PROVED] **R25.2.** Let \(s=(\sqrt2)^t\), \(s(p-p')=(a_i+b_i\sqrt2)_{i=1}^3\ne0\). Let \(C\) have columns \((a_i,b_i)^T,(2b_i,a_i)^T\) for \(1\le i\le3\), and put \(n=\gcd_{i<j}|\det C_{ij}|\). Then
\[
 k=\min_i\{2v_2(a_i),1+2v_2(b_i)\},\qquad
 L_x=\frac{\eta d^2(d')^3}{\max(J^{-1},\sqrt{1-(x\cdot p)^2})\,2^k n^2}.
\]
Indeed \(C\mathbb Z^6\) is the content ideal in the basis \(1,\sqrt2\), its index is \(n\) by Smith normal form, and \(n=2^k\mathrm N\mathfrak b\) by V1. The two terms in each coordinate have distinct finite \((\sqrt2)\)-valuation parities, with \(v_2(0)=+\infty\). \(\square\)

[PROVED] **R25.3.** Write \(w=N^{-21/11},\ \zeta=N^{-10/11}\). After a signed permutation assume \(x_1=\max_i|x_i|>0\). For \(a\in\mathbb Z[\sqrt2]^3\) put
\[
 Q_x(a)=|a^\bullet|\,|a\cdot x|,\qquad U_x(a)=|a^\bullet|\,|a-(a\cdot x)x|.
\]
If \(\min(|x\cdot(p-p')|,|x\cdot(p+p')|)>w\), then
\[
 \Phi_x(p,p')\le\zeta\iff
 \exists a:\quad 1\le |a^\bullet|\le1+\sqrt2,\ a_1\ge0,\ 
 Q_x(a)\le 2N\zeta/w,\quad U_x(a)\le N\zeta,\quad
 d'(\eta Q_x(a)+d U_x(a))\le\zeta.                                    \tag{2}
\]
Indeed a nonzero coordinate of \(s(p-p')\) has nonzero integral norm, so \(dd'\ge N^{-1},\ d'\ge1/(2N)\). Multiplication by \(\pm(1+\sqrt2)^h\) preserves \(Q_x,U_x\) and gives the first two restrictions. A bounded sublevel set for \(d'(\eta Q_x+dU_x)\) on normalized vectors is finite by the two embeddings. In the search with \(Q_x\le A,\ U_x\le F=N\zeta\), one may use
\[
 0\le a_1\le A+F,\quad |a_i-(x_i/x_1)a_1|\le (1+|x_i/x_1|)F\quad(i=2,3).
\]
For \(a_i=c+b\sqrt2\in[l,h]\), \(|a_i^\bullet|\le V=1+\sqrt2\) gives \((l-V)/\sqrt8\le b\le(h+V)/\sqrt8\) and \(c\in[l-b\sqrt2,h-b\sqrt2]\cap[b\sqrt2-V,b\sqrt2+V]\). Discarding vectors dominated in both \((Q_x,U_x)\) preserves the existence test. If \(A<2N\zeta/w\), no omitted vector with \(Q_x>A\) can satisfy (2) when \(d'\eta A>\zeta\). Also \(\Phi_x\ge d'\eta\), since \(Q_x+U_x\ge |a^\bullet||a|\ge1\) and \(d\ge\eta\). \(\square\)

[PROVED] **R25.4.** For \(u_p=x\cdot p\) set \(H_{pp'}=H_J(u_p,u_{p'})\). On the signed angular support, delete successively the folded strip, \(L_x\le w\), \(\Phi_x\le\zeta\), then the word pairs with \(\ell(hg^{-1})\le2\lfloor3t/11\rfloor\). Write \(F,V,P,T\) for their respective disjoint masses, using word mass \(24^{-2}H_{p_g p_h}\). Then at each \(x\)
\[
 R_t(x)-q^2=S(x)-F-V-P-T,\qquad
 S(x)=\sum_{j\ge2,\,2\mid j} c_j A_j(x)^2 .
\]
Indeed the complement on the support is exactly R1, the zeroth spectral coefficient is \(q^2\), and all odd moments vanish. \(\square\)

[NUMERICAL] \(\texttt{remainder.csv}\). Write \(r(v)=(-\sin(.071)\sin v,\cos(.071)\sin v,\cos v)\), \(\nu(y)=y/|y|\), and set
\[
 (x_i)_{i=0}^6=\left(z,(1,\sqrt3,\sqrt5)/3,r(\zeta/16),r(1/(4J)),r(10^{-4}),
 (0,1,1)/\sqrt2,\nu(0.10338183182871541,-0.9244450297149812,-0.3670334915004445)\right).
\]
The round-21 axis indices of \(x_4,x_6\) are \(1,1595\). At \(t=30\) the round-21 slice maxima for curves 3 and 5 are at axis \(0\), with \(E/(NJ)=(11.2981729982,13.9590451093)\) on its two cutoffs. The round-23 family-0–2 slice scan at \((t,J)=(30,4096)\) has maximum \(15.2993797450\) at a coordinate pole. For \(t\in\{4,6,8\}\), \(i=0,\ldots,6\), the table evaluates R25.4 over all ordered states, with R25.2–3 and round 24C's exact short-word counts. For \(d_0=2\lceil8J\rceil\) the kernel series is cut after \(j=d_0\); the absolute truncation bound for each normalized mass is \(q^2(2J)^{16}/(7Wd_0^{14})\). In particular, at \(t=8\), the \(i=0,1,3,4\) values of \((R_t(x_i)-q^2)/W\) are \((-7.25311848,-4.48944494,-4.89513754,-6.86102245)\) to eight decimal places.

[PROVED] **R25.5.** For independent uniform words \(g_1,\ldots,g_n,h_1,\ldots,h_n\in\mathcal G_t\), any integrable word-pair statistic \(f\) satisfies
\[
 \mathbb E\!\left[\frac{q^2}{n^2}\sum_{i,j=1}^n f(g_i,h_j)\right]=\frac1{576}\sum_{g,h\in\mathcal G_t}f(g,h).
\]
Indeed \(|\mathcal G_t|=24q\). Draw shell \(h\equiv t\pmod2\) with mass \((24\mathbf1_{h=0}+36\,2^h\mathbf1_{h>0})/(24q)\). In shell \(h>0\) take a uniform right Clifford, \(h-1\) independent equiprobable inner factors \(HT,SHT\), and a uniform outer factor \(T,HT,SHT\). The normal form gives the uniform word. For a rotation in this normal form, its least \(\sqrt2\)-denominator exponent in \(\mathrm{SO}(3)\) equals its cost. Indeed modulo \((\sqrt2)\) the cleared factors are \(uv^T\), \(v=(1,1,0)^T\), with \(u=v,(0,1,1)^T,(1,0,1)^T\) respectively. Each inner factor has \(v^Tu=1\pmod2\), and the right Clifford is invertible. Thus the product of the cleared factors has a nonzero residue. Consequently \(\ell(hg^{-1})\le2s_0\) if and only if every coefficient of \((s h)(s g)^T\) in \(1,\sqrt2\) is divisible by \(2^{t-s_0}\). \(\square\)

[NUMERICAL] \(\texttt{remainder_modes.csv},\ \texttt{remainder_samples.csv},\ \texttt{remainder_estimates.csv}\). For \(3\le t\le30\), \(0\le i\le6\), let \(d_s=2\lceil1.65J\rceil,\ d_k=2\lceil4J\rceil\). The degree recurrence of rounds 21–22 gives \(S_{d_s}=\sum_{2\le j\le d_s,\,2\mid j}c_jA_j(x_i)^2\) at each fixed centre. For \(m>d\) put
\[
 B(d,m,I)=\sum_{d<j\le m,\ j\in I}c_j+\frac{(2J)^{16}}{7m^{14}},
 \quad e_S=N(1+t)^2 B(d_s,2\lceil12J\rceil,2\mathbb Z)/W,\quad
 e_H=q^2 B(d_k,2\lceil30J\rceil,\mathbb Z)/W.
\]
In batch \(b\in\{0,\ldots,23\}\), \(n=\max(512,\operatorname{round}(1.5\sqrt N))\), with two independent word clouds from PCG64 at seed \(202611300000+100t+b\). R25.5 applied to the truncated kernel on its angular support gives normalized masses \(F_b,V_b,P_b,T_b\) for the definite disjoint deletions and \(U_b\) for unresolved pairs. The search box in (2) uses \(A=512\). Pairs with no deletion witness, \(\ell(hg^{-1})>2s_0\) and \(A d'\eta\le\zeta\) remain unresolved when the lower bound \(d'\eta\) also fails. Put
\[
 Y_b^+=S_{d_s}/W+e_S+e_H-F_b-V_b-P_b-T_b,\qquad
 Y_b^-=S_{d_s}/W-e_H-F_b-V_b-P_b-T_b-U_b.
\]
The estimate columns are \(\overline{Y^\pm}\) and \(\big(\sum_{b=0}^{23}(Y_b^\pm-\overline{Y^\pm})^2/(24\cdot23)\big)^{1/2}\).
\[
 \max_{t,i}\overline{Y^+}=-0.72784859\ldots\quad ((t,i)=(29,6)),\qquad
 \max_{t,i}(\overline{Y^+}+3\operatorname{SE}(Y^+))=-0.43331437\ldots\quad ((t,i)=(29,1)).
\]
\[
 \big(\overline{Y^+},\operatorname{SE}(Y^+)\big)_{t=30,i=0,\ldots,6}\simeq
 \big((-7.1001,.2672),(-.7284,.0775),(-7.0081,.2691),(-.8428,.1300),
 (-.8823,.1288),(-4.7793,.2289),(-.8591,.0844)\big).
\]

[PROVED] For independent uniform words in R25.5 and exact arithmetic,
\[
 \mathbb E Y^-\ \le\ (R_t(x_i)-q^2)/W\ \le\ \mathbb E Y^+ .
\]
Indeed the definite deletions and their union with the unresolved pairs bound the deleted mass from below and above by \(H_J\ge0\). R25.5 evaluates both expectations. Each normalized kernel truncation costs at most \(e_H\) by \(|P_j|\le1\). Ramanujan gives \(0\le S/W-S_{d_s}/W\le e_S\).

[PROVED] **R25.6.** For \(t=(3,4,5,6)\), respectively,
\[
 3000\sup_{x\in S^2}\big(R_t(x)-q^2\big)\le(-14994,-30379,-37500,-5593).
\]
*Proof.* The disjoint ordered pairs \((p,p),(p,-p)\) are deleted. Their total mass is at least \(q/3\), since
\[
 H_J(u,u)+H_J(u,-u)=2\sum_{2\mid j}c_j P_j(u)^2\ge2 .
\]
Thus \(R_t(x)-q^2\le S(x)-q/3\). For even \(j<12\) the invariant spherical harmonic dimensions are the coefficients of \(((1-X^4)(1-X^6))^{-1}\), by the symmetric polynomials in the squared coordinates modulo the radial quadratic. For \(j=4,6,8,10\) the invariant space is spanned by the Clifford projection of the unit pole vector. Clifford averaging over the three unoriented coordinate axes and turning by \(\pi/4\) about the pole give its Hecke eigenvalue
\[
 \lambda_j=\frac{1+4P_j(0)+4P_j(1/\sqrt2)}{1+2P_j(0)},\qquad
 (\lambda_4,\lambda_6,\lambda_8,\lambda_{10})=\left(\tfrac12,-\tfrac94,\tfrac{17}{8},\tfrac{15}{16}\right).
\]
Hence \(|A_j(x)|^2\le V_{j,t}=Q_t(\lambda_j)^2\) at these four degrees, \(A_2=0\), and take \(V_{j,t}=N(t+1)^2\) for \(j\ge12\) by Ramanujan. With \(m=48\),
\[
 S(x)\le C_t:=\sum_{4\le j\le m,\,2\mid j}c_j V_{j,t}
       +\frac{N(t+1)^2(2J)^{16}}{7m^{14}},
 \qquad 1000(C_3,C_4,C_5,C_6)\le (2,207,8500,40469).
\]
For the rational inequalities, \(B=2^{160}\), \(l=\max\{k\in\mathbb Z_{\ge0}:k^{11}N^4\le B^{11}\}\), \(v=l/B,\ v'=(l+1)/B\). With \(C_n(y)=\sum_{k=0}^n(-1)^ky^{2k}/(2k)!\), enclose \(\cos(1/J)\) in \([C_{13}(v'),C_{14}(v)]\). Apply the Legendre three-term recurrence through degree 49 and \(b_j=(P_{j-1}-P_{j+1})/((2j+1)(1-\cos(1/J)))\), rounding interval endpoints outwards on \(B^{-1}\mathbb Z\). Use \(J\le1/v\) in the tail. The integer upper numerators are in \(\texttt{remainder_certificate.csv}\). \(\square\)

[NUMERICAL] For the batch means of R25.5,
\[
 \#\{(t,i):3\le t\le30,\ 0\le i\le6,\ \overline{Y^+}_{ti}<0\}=196,\qquad
 \max_{t,i}\overline{Y^+}_{ti}=-0.72784859\quad\big((t,i)=(29,6)\big).
\]
\[
 \begin{array}{c|rrr}
 t=30,\ i&\overline{Y^-}&\overline{Y^+}&\mathrm{se}(\overline{Y^+})\\\hline
0&-7.100142&-7.100140&0.267246\\
1&-0.732819&-0.728389&0.077453\\
2&-7.008088&-7.008085&0.269129\\
3&-0.842849&-0.842847&0.130009\\
4&-0.882334&-0.882331&0.128780\\
5&-4.779322&-4.779320&0.228949\\
6&-0.872421&-0.859098&0.084392
 \end{array}
\]
