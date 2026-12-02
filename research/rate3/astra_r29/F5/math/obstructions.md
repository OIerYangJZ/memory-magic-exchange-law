[PROVED] Let \(N=2^t,\ e=N^{-2/5},\ J_G=N^{5/13},\ b=(\log(2N))/J_G\), and let \(A_j,B_j,\mathcal R_j,H,K_H,f\) be the bands, counts, restricted pairs and Fourier kernel of G3–G5. There exist \(U_t\subset D_t\), \(|D_t\setminus U_t|=o(N)\), and a band \(j\) such that, with \(B'_j=|U_t\cap A_j|\),
\[
 \sup_y |U_t\cap B(y,v)|\le Nv^2 N^{o(1)}\quad(v=e,b),\qquad
 \sum_{(p,q)\in \mathcal R_j\cap U_t^2}K_H(\phi_p-\phi_q)
          -\frac{(B'_j)^2}{H}\ \ge N^{11/13-o(1)}.                         \tag{1}
\]
The same \(U_t\) may satisfy, at the cubic minor centre \(x_*\) of R4 and \(J_R=N^{4/11}\),
\[
 \max_{n\in\{2,4\}}\left|\sum_{p\in U_t}P_n(x_*\cdot p)\right|\gg N/\log(2N),\qquad
 \frac1{36}\sum_{(p,p')\in\mathcal A_{x_*}\cap U_t^2}H_{J_R}(x_*\cdot p,x_*\cdot p')-(|U_t|/6)^2
 \gg N^2/\log^2(2N).                                                     \tag{1a}
\]
Moreover \(\sup_y|U_t\cap B(y,r)|\ll Nr^2N^{o(1)}\) for all \(e\le r\le1\). The packet polynomials, covering hyperplanes and point-count upper bounds for the signed lifts of \(D_t\) apply to the lifts above \(U_t\) by inclusion. Thus G5 with exponent \(10/13\) is false under arbitrary unit-weight restriction satisfying these packet and cap bounds and \(|D_t\setminus U_t|=o(N)\).

*Proof.* For \(0<v\le1\),
\[
 M(v)=\#\{p,q\in D_t:d(p,q)\le 2v\}\ll N^{o(1)}(N+N^2v^2).
\]
Indeed, for lifts \(g,h\in\mathcal G_t\), put \(k=g^{-1}h,\ \ell(k)=2s,\ S=2^s\). The trivalent-tree midpoint at distance \(s\) from both endpoints gives \(O(2^{t-s})\) choices of \(g\) for fixed \(k\) (the inverse image of a parity ball of radius \(t-s\), stabilizer order 24). Write \(kz=(X,Y,Z)/S\), \(X,Y,Z\in\mathbb Z[\sqrt2]\), \(|Z^\bullet|\le S\). If \(kz\ne z\), then \(0<S-Z\ll Sv^2\). Nonzero differences of candidate ordinates including \(S\) have physical size \(\ge(2S)^{-1}\) by the integral norm, giving \(O(S^2v^2)\) nonpolar ordinates. Each ordinate has \(N^{o(1)}\) states by the relative norm equation \((X+iY)(X-iY)=S^2-Z^2\) and the divisor bound, and each state has at most eight lifts. The pole costs \(O(N)\). Summation of \((N/S)N^{o(1)}S^2v^2\) over dyadic \(S\le N\) gives the claim.

Put \(L_N=\log(2N)\max(1,\max_{v=e,b} M(v)/(N^2v^2))=N^{o(1)}\). From \(D_t\) discard all \(p\) such that \(|D_t\cap B(p,2v)|>L_N Nv^2\) for either \(v\). At most \(2N/\log(2N)\) points are discarded. Write \(S_t\) for the retained set. Each \(B(y,v)\) meeting \(S_t\) lies in \(B(p,2v)\) for some \(p\in S_t\). The complete norm sphere and the discard rule are invariant under signed coordinate permutations. Consequently \(\gg N\) retained points have \(0\le p_3\le1/\sqrt3\). Some mesh band \(A_j\) contains \(B\gg N/J_G\) such retained-band points, with \(B=|A_j\cap S_t|\ll N^{o(1)}N/J_G\) by the ordinate separation and divisor bound above at denominator \((\sqrt2)^t\).

For each ordinate \(Z\) in this retained band put \(r_Z=\#\{p: (\sqrt2)^t p_3=Z\}\), \(F_Z(h)=\sum_{p:(\sqrt2)^t p_3=Z} e^{8ih\phi_p}\), both sums restricted to \(A_j\cap S_t\). The reflection \(p_2\mapsto-p_2\) gives \(F_Z(h)\in\mathbb R\), and \(r_*:=\max_Z r_Z=N^{o(1)}\). Since \(\sum_{|h|\le H}(1-|h|/(H+1))e^{ihs}=(H+1)^{-1}|\sum_{k=0}^H e^{iks}|^2\ge0\),
\[
 \sum_{|h|\le H}(1-|h|/(H+1))\sum_Z |F_Z(h)|^2\ge(H+1)B,
 \qquad \sum_Z r_Z^2\le r_*B.
\]
There is \(1\le h_0\le H\) with \(\sum_Z |F_Z(h_0)|\gg B/r_*\). Inside \(A_j\), keep the sign class of \(F_Z(h_0)\) with larger absolute sum; retain all of \(S_t\setminus A_j\). The additional discard is \(O(B)=o(N)\). In the resulting band \(|\sum_{p\in U_t\cap A_j}e^{8ih_0\phi_p}|\gg B/r_*\). The Fourier identity, \(f\ge0\), and \(f(h_0/H)=1\) give the full centered kernel sum \(\ge H^{-1}(B/r_*)^2\gg N^{11/13-o(1)}\). The G3 Fourier tail, integral small-norm, gcd and small-conjugate-distance deletions bound absolute sums on any subset, respectively by \(O(B_j^2N^{-3})\), \(L(1+N^{15/104})N^{o(1)}\), \((L+L^2/N^{49/104})N^{o(1)}\), \(N^{2+o(1)}J_G^{-2}N^{-49/104}\), where \(L=N/J_G\). For the remaining short quotients use the preceding count of quotients with \(S\le S_0=N^{29/52}\) at radius \(O(b)\), over the eight rotations at depth \(t+1\). This costs \(N^{o(1)}(NS_0 b^2+B_j)=N^{41/52+o(1)}\); coincident rotated states give \(O(B_j)\) inside the band. All five exponents are strictly below \(11/13\), proving (1). For (1a) observe that \(P_2\) and \(P_4\) have no common zero: \(P_2(u)=0\) gives \(u^2=1/3\), \(P_4(u)=-7/18\). Thus \(\min_{[-1,1]}\max(|P_2|,|P_4|)>0\). For some \(n\in\{2,4\}\) and sign there are \(\gg N\) points outside \(A_j\) in the retained set with this signed value of \(P_n(x_*\cdot p)\) bounded below by a positive constant. Choose between keeping the set and deleting \(\lfloor N/\log(2N)\rfloor\) such points; the difference of the two sums gives the first lower bound in (1a) for one choice. These deletions preserve (1). The degree-\(n\) term in the positive expansion of the full centered K1 sum is \(\gg N^2/\log^2(2N)\), and the V2–V3 pure state deletion bound in the proof of (2) of \(\mathtt{remainder.md}\) is \(N^{16/11+o(1)}\), also on a subset. Covering a cap of radius \(r\ge e\) by \(O((r/e)^2)\) radius-\(e\) caps gives the last inequality. \(\square\)

[PROVED] Write \(\sigma\) for probability area, \(P_m(1)=1\) for the Legendre normalization, and set
\[
 A_m(\mu;y)=\int P_m(y\cdot p)\,d\mu(p),\qquad
 E(\mu;J,y)=\sum_{2\le m\le J,\,2\mid m}(2m+1)|A_m(\mu;y)|^2 .
\]
For any \(x_0\in S^2\) (in particular the cubic minor centre of R4), \(J=\lfloor N^{2/5}\rfloor\), there is a positive smooth measure \(\mu\) of mass \(N\) with
\[
 \left\|\frac{d\mu}{N\,d\sigma}-1\right\|_\infty\ll N^{-1/2}J\sqrt{\log(2N)}=o(1),\quad
 \sup_{m\ge1,\,y}|A_m(\mu;y)|\le \sqrt N,\quad E(\mu;J,x_0)\asymp NJ^2 .          \tag{2}
\]
Thus even \(\mu(B)=(1+o(1))N\sigma(B)\) uniformly over **all** caps and the indicated single-degree bounds do not imply \(E\ll N^{o(1)}(J^2+NJ^{3/2-\delta})\) for any \(\delta>-1/2\).

*Proof.* Let \(I=\{j\in4\mathbb Z:J/2\le j\le J-2\}\) and
\[
 G(u)=\sum_{j\in I}\epsilon_j j(P_j(u)-P_{j+2}(u)),\qquad \epsilon_j\in\{-1,1\}.
\]
The Legendre generating function gives \(P_j-P_{j+2}=(2j+3)(1-u^2)P'_{j+1}/((j+1)(j+2))\). In Laplace's integral \(P_n(\cos\theta)=\pi^{-1}\int_0^\pi (\cos\theta+i\sin\theta\cos v)^n\,dv\) (sum the geometric series and integrate to recover the generating function), the differentiated integrand has modulus at most \(n\exp(-(n-1)\sin^2\theta\sin^2v/2)\). Thus \(|\partial_\theta P_n(\cos\theta)|\ll n/(1+\sqrt n\sin\theta)\) by \(\sin v\ge 2v/\pi\) for \(0\le v\le\pi/2\). Hence \(\|P_j-P_{j+2}\|_\infty\ll j^{-1/2}\).

For independent uniform signs, \(\mathbb P(|\sum c_j\epsilon_j|>u)\le2\exp(-u^2/(2\sum c_j^2))\) by \(\cosh s\le e^{s^2/2}\) and exponential Markov. At each angle \(\sum_{j\in I}j^2(P_j-P_{j+2})^2\ll J^2\). A mesh of step \(N^{-4}\) in \([0,\pi]\) and the deterministic derivative bound \(\|\partial_\theta G(\cos\theta)\|_\infty\ll J^3\) give \(\|G\|_\infty\ll J\sqrt{\log(2N)}\) with probability \(1-o(1)\). Take such signs and \(d\mu=(N+\sqrt N G(x_0\cdot p))\,d\sigma\). The spherical addition formula and orthogonality give
\[
 \int P_n(y\cdot p)P_m(x_0\cdot p)d\sigma(p)=\mathbf1_{m=n}\frac{P_n(y\cdot x_0)}{2n+1}.
\]
For each \(j\in I\) the moments for \(n=j,j+2\) are \(\pm\epsilon_j\sqrt N j P_n(y\cdot x_0)/(2n+1)\), respectively. All other positive degrees vanish. Taking \(y=x_0\) gives (2). \(\square\)

[PROVED] Let \(\mu_0=6^{-1}\sum_{p\in D_t}\delta_p=24^{-1}\sum_{g\in\mathcal G_t}\delta_{gz}\), \(q=2N-1\), and for each irreducible degree \(m\ge1\) put
\[
 T_m=24^{-1}\sum_{g\in\mathcal G_t}\pi_m(g),\qquad R_t^{\mathrm{op}}=\sup_{m\ge1}\|T_m\|_{\mathrm{op}} .
\]
For every \(C>0,\ x_0\in S^2\), \(J=N^\gamma,\ \gamma\in\{2/5,4/11\}\), there exist positive weights \(w_p\), \(\mu_w=6^{-1}\sum_{p\in D_t}w_p\delta_p\), with
\[
 \sum_{p\in D_t}w_p=|D_t|,\quad
 \max_p |w_p-1|\ll J^{-1/2}\sqrt{\log(2N)},
\]
\[
 \begin{aligned}
 \sup_{1\le n\le N^C,\ y\in S^2}|A_n(\mu_w;y)|
 &\ll_C (1+R_t^{\mathrm{op}})\sqrt{\log(2N)}+\sqrt N,\\
 E(\mu_w;J,x_0)&\gg (N^2/J)\big(1-O(J R_t^{\mathrm{op}}/N)\big)_+^2.
 \end{aligned}                                                       \tag{3}
\]
In particular the hypothesis \(R_t^{\mathrm{op}}\le (t+1)\sqrt N\) implies both the single-degree bound \(N^{1/2+o(1)}\) and failure of \(E\le N^{o(1)}(J^2+NJ^{3/2-\delta})\) for every \(\delta>5/2-1/\gamma\) in this weighted model. For any subset \(A\subset D_t\), \(\mu_w(A)=(1+O(\max_p|w_p-1|))\mu_0(A)\); the support of every packet and every incidence of its points with an auxiliary polynomial is identical. Under the same operator bound there is also an unweighted \(V_t\subset D_t\) with \(|D_t\setminus V_t|=o(N)\) for which \(\mu_V=6^{-1}\sum_{p\in V_t}\delta_p\) satisfies \(E(\mu_V;J,x_0)\gg N^2/J\) and \(\sup_{1\le n\le N^C,\,y}|A_n(\mu_V;y)|\le N^{1/2+o(1)}\). At \(J=N^{4/11}\) and the cubic minor centre \(x_*\) of R4, one may take \(x_0=x_*\), and then
\[
 \frac1{36}\sum_{(p,p')\in\mathcal A_{x_*}\cap V_t^2}
 H_J(x_*\cdot p,x_*\cdot p')-(|V_t|/6)^2\gg N^{18/11} .                          \tag{3a}
\]
The genuine point diagonal satisfies, uniformly in \(y\),
\[
 \frac1{36}\sum_{2\le n\le J,\ 2\mid n}(2n+1)\sum_{p\in D_t}P_n(y\cdot p)^2
 =\frac{|D_t|}{36}\lfloor J/2\rfloor + O(R_t^{\mathrm{op}}J^2).                       \tag{4}
\]
In particular \(R_t^{\mathrm{op}}\le(t+1)\sqrt N\) gives diagonal exponent \(NJ\). An absolute treatment of that diagonal alone requires \(\delta\le1/2\) in \(NJ^{3/2-\delta}\).

*Proof.* For the unit zonal vector \(v_{n,y}\) in the degree-\(n\) representation the addition formula gives \(P_n(y\cdot gz)=\langle v_{n,y},\pi_n(g)v_{n,z}\rangle\). Use the tensor product for \(P_n(y\cdot gz)P_m(x_0\cdot gz)\); on the invariant subspace the group sum is \(q\) times the identity, and the Haar projection is the identity. On its orthogonal complement the sum has norm at most \(R_t^{\mathrm{op}}\), by orthogonal decomposition into irreducibles. Thus
\[
 \left|\int P_n(y\cdot p)P_m(x_0\cdot p)\,d(\mu_0-q\sigma)(p)\right|\le R_t^{\mathrm{op}}.       \tag{5}
\]
Taking \(y=x_0,\ n=m\) gives (4). Put \(a=J^{-3/2}\) and use the random \(G\) of (2) with provisional weights \(1+aG(x_0\cdot p)\). The perturbation of \(A_n\) from its \(a q\sigma\) integral is a sign sum whose individual coefficients have modulus at most \(2aj R_t^{\mathrm{op}}\) by (5). Its sum of squared coefficients is \(O(a^2J^3(R_t^{\mathrm{op}})^2)\), where \(aJ^{3/2}=1\). The area integral of the perturbation has modulus \(O(aq)=O(\sqrt N)\) by orthogonality and \(J\ge N^{1/3}\). Together with \(|A_n(\mu_0;y)|\le R_t^{\mathrm{op}}\), the sign bound of (2) gives the first inequality of (3) with probability \(1-o(1)\) simultaneously for \(n\le N^C\) and a spherical net of mesh \(N^{-C-4}\) and polynomial cardinality. The deterministic estimates \(\|G\|_\infty\ll J^2\), \(\|\partial_\theta P_n(\cos\theta)\|_\infty\le n\) extend the bound to the whole sphere at additive cost \(o(1)\).

At \(n=j\in I,y=x_0\), the coefficient of \(\epsilon_j\) in the provisional moment is \(aj(q/(2j+1)+O(R_t^{\mathrm{op}}))\) by (5). Write \(V\) for the provisional energy. Orthogonality of the signs yields
\[
 \mathbb E V\gg a^2q^2 J^2(1-O(J R_t^{\mathrm{op}}/N))_+^2.
\]
For any real affine sign sum \(X=b+\sum c_j\epsilon_j\), direct expansion gives \(\mathbb E X^4\le3(\mathbb E X^2)^2\). Cauchy–Schwarz for products of squared moments gives \(\mathbb E V^2\le3(\mathbb E V)^2\); Cauchy–Schwarz on \(\{V\ge\mathbb EV/2\}\) gives probability at least \(1/12\) if \(\mathbb EV>0\). If \(\mathbb EV=0\) the lower bound is trivial. Otherwise take signs in this event satisfying the two high-probability bounds on the moments and \(\|G\|_\infty\). Dividing all provisional weights by their mean multiplies them by \(1+O(aJ\sqrt{\log(2N)})\), proving (3). Under the indicated operator bound put \(h=\max_p|w_p-1|\) and retain the points independently with probabilities \(w_p/(1+h)\). The expected discard is \(O(hN)\); with probability \(1-o(1)\) the number discarded is \(o(N)\). By independence and (4),
\[
 \mathbb E\sum_{2\le n\le J,\,2\mid n}(2n+1)\big|A_n(\mu_V;x_0)-A_n(\mu_w;x_0)/(1+h)\big|^2\ll NJ .
\]
With probability \(1-o(1)\) this is at most \(NJ^{5/4}\); the triangle inequality gives the energy lower bound. For each fixed \(n,y\) the centered empirical moment has a tail \(\le2\exp(-c u^2/N)\): subtract an independent copy inside the exponential moment by Jensen, then exchange each Bernoulli pair with probability \(1/2\) and apply the sign bound. The same net gives a simultaneous sampling error \(O_C(\sqrt{N\log(2N)})\). For (3a), the expansion of K1 has coefficients \((2n+1)b_n^{16}\ge0\) and \(b_n\ge1/2\) for \(n\le J\). Hence the full centered \(H_J\) sum on \(V_t^2\) dominates \(2^{-16}E(\mu_V;J,x_*)\). By positivity of \(H_J\), the sum deleted on \(V_t^2\) is bounded by the V2–V3 pure state deletion on the full shell, namely \(N^{16/11+o(1)}\), and \(N^2/J=N^{18/11}\). The complete-shell identification in (5) uses every point with its common fourfold lift to \(\mathcal G_t\); the construction changes this identity when \(w_p\ne1\). \(\square\)
