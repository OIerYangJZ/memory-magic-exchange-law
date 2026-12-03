[PROVED] Let \(N=2^n\), \(\delta=N^{-3/8}\), \(A\subseteq\mathcal W_s\), \(B\subseteq\mathcal W_t\), \(A,B\ne\varnothing\). Let \(\mathcal N_\delta\) denote covering number by projective \(\delta\)-balls, \(\mu_A,\mu_B\) uniform probability measures, \(\check\mu_A(g)=\mu_A(g^{-1})\), and \(K_\delta={\bf1}_{B_\delta(1)}/m(B_\delta(1))\) for Haar probability \(m\). If \(s+t\le 3n/4-6\), then
\[
 \mathcal N_\delta(A^{-1}B)=|A^{-1}B|
 \ge \frac{|A||B|}{24(1+\min(s,t))},\qquad
 \|\check\mu_A*\mu_B*K_\delta\|_2^2
 \le\frac{24(1+\min(s,t))}{m(B_\delta(1))|A||B|}.                     \tag{0}
\]
In particular, for \(2s\le3n/4-6\),
\[
 \mathcal N_\delta(A^{-1}A)\le K\mathcal N_\delta(A)
 \quad\Longrightarrow\quad |A|\le24(s+1)K.
\]

*Proof.* For distinct \(q,q'\in A^{-1}B\), \(q^{-1}q'\) has even depth at most \(2(s+t)\), so (5) of \(01\_\mathrm{products}\) and its proof give
\[
 d(q,q')\ge\tfrac12 2^{-(s+t)/2}\ge4\delta .
\]
For \(p={\bf1}_{A^{-1}}*{\bf1}_B\), summing the convolution estimate of \(01\_\mathrm{products}\) over its \(1+\min(s,t)\) cancellation classes gives \(\sum p^2\le24(1+\min(s,t))|A||B|\). Apply \((\sum p)^2\le |A^{-1}B|\sum p^2\). The \(\delta\)-balls centered on the support of \(p\) are disjoint, so the squared norm in (0) equals \(\sum p^2/(m(B_\delta(1))|A|^2|B|^2)\). \(\square\)

[PROVED] Let \(N=2^n\), \(\delta=N^{-3/8}\), \(0<\eta<1/8\), \(M=\lceil N^{3/8-\eta}\rceil\). For \(A\subseteq\mathcal W_n\) and \(p_A(q)=\#\{(a,b)\in A^2:a^{-1}b=q\}\), put
\[
 d_*(u)=\min_{v\in\Gamma}|v^{-1}uv|,\qquad
 L_n(A)=\sum_{\substack{q,q'\in A^{-1}A,\ 0<d(q,q')\le6\delta\\
             3n/2-16\le d_*(q^{-1}q')\le4n}}p_A(q)p_A(q').
\]
There is an absolute \(b>0\) such that, for all sufficiently large \(n\),
\[
 \left.
 \begin{gathered}
 A\subseteq\mathcal W_n\cap T_\delta(C),\quad |A|=M,\\
 C\in\{gHh:g,h\in G\}
 \end{gathered}\right\}
 \quad\Longrightarrow\quad
 L_n(A)\ge b\delta M^4\ge b N^{9/8-4\eta}.                       \tag{1}
\]
In particular
\[
 \limsup_{n\to\infty}
 \frac{1}{n}\log_2\!\left(1+\max_{\substack{A\subseteq\mathcal W_n\\ |A|=M}}L_n(A)\right)
 <\frac98-4\eta
 \quad\Longrightarrow\quad
 U_n(\delta)<M\quad(n\gg_\eta1).
 \tag{2}
\]
The strict inequality in (2) is equivalent to the restricted two-fold flattening estimate
\[
 \limsup_{n\to\infty}\frac1n\log_2
 \max_{\substack{A\subseteq\mathcal W_n\\|A|=M}}
 \|\check\mu_A*\mu_A*K_{12\delta}\|_2<\frac38 ,
 \qquad
 \|\mu_A*K_{12\delta}\|_2\gg N^{3/8+\eta/2}.
 \tag{2a}
\]

*Proof.* If \(C=gHh\), each quotient of two elements of \(T_\delta(C)\) is within \(2\delta\) of \(h^{-1}Hh\). Partition that circle into \(J\le 1+\pi/\delta\) arcs of length at most \(\delta\). Assign the ordered pairs to arcs by a nearest circle point of their quotient. Two quotients assigned to the same arc have distance at most \(5\delta\). With multiplicities \(m_j\), Cauchy–Schwarz gives
\[
 \sum_{d(q,q')\le6\delta}p_A(q)p_A(q')
 \ge\sum_{j=1}^J m_j^2\ge M^4/J.
\]
The diagonal contributes at most \(24(n+1)M^2=o(\delta M^4)\) by (7) of \(01\_\mathrm{products}\). For \(u=q^{-1}q'\ne1\), parity gives even depth and \(|u|\le4n\). The proof of (5) there gives \(d(1,u)\ge2^{-1-d_*(u)/4}\). Thus \(d(1,u)\le6\delta\) implies \(d_*(u)\ge3n/2-4\log_2 12>3n/2-16\). This proves (1). Choosing an \(M\)-element subset of a tube proves (2).

Write \(E_r=\sum_{d(q,q')\le r}p_A(q)p_A(q')\). Then \(E_{6\delta}=E_0+L_n(A)\). A maximal \(\delta\)-separated subset of \(A^{-1}A\) partitions the quotients into nearest-center cells of diameter \(\le2\delta\). Each center has \(O(1)\) centers within \(26\delta\), by disjoint \(\delta/2\)-balls and \(m(B_h)\asymp h^3\). For cell masses \(w_i\), use \(2w_iw_j\le w_i^2+w_j^2\) to get \(E_{24\delta}\ll\sum_i w_i^2\le E_{6\delta}\). Two \(12\delta\)-balls with centers at distance at most \(6\delta\) contain a common \(6\delta\)-ball. Hence
\[
 \|\check\mu_A*\mu_A*K_{12\delta}\|_2^2
 \asymp \frac{E_0+L_n(A)}{M^4\delta^3},\qquad
 \|\mu_A*K_{12\delta}\|_2^2\ge\frac1{M\,m(B_{12\delta})}.
\]
Now \(M^4\delta^3=N^{3/8-4\eta+o(1)}\) and \(E_0\le N^{3/4-2\eta+o(1)}\), with \(3/4-2\eta<9/8-4\eta\). This gives (2a). \(\square\)

[PROVED] For \(\mathcal V=\{k\}\) or \(S^2\), put
\[
 U^{\mathcal V}_n(r)=\sup_{v\in\mathcal V,\ x\in S^2}
           |\mathcal W_n\cap T_r(C_{v,x})|,\qquad
 \mathfrak R(\{k\})=\mathfrak R_2,\qquad \mathfrak R(S^2)=\mathfrak R_{\rm all}.
\]
Here \(\mathfrak R_2,\mathfrak R_{\rm all}\) are the rates in the model of
\(\mathrm{thm{:}rate52}\), for two rounds and for all rounds, respectively. For \(c=3/8\), \(f=c-\eta\), \(0<\eta\le1/8\),
\[
 U^{\mathcal V}_n(2^{-cn})\le2^{fn+o(n)}
 \quad\Longrightarrow\quad
 \left(0,\frac{8(1+\eta)}{3}\right)\subseteq\mathfrak R(\mathcal V).
 \tag{3}
\]
At the displayed endpoint the additive loss in the information bound is \(o(mL)\) for \(m\) coordinates and \(L=\log_2(1/\varepsilon)\).

*Proof.* Left translation sends \(C_{v,x}\) to \(C_{v,x'}\). By (1) of \(01\_\mathrm{products}\), at \(\varepsilon=2^{-L}\), \(j=\min(t,\lfloor L/c\rfloor)\),
\[
 \log_2\max(1,U^{\mathcal V}_t(\varepsilon))
 \le t-(1-f)j+o(j)+O(1).
\]
Set \(\beta=(1+c-f)/c\). Since \(f\beta\le1\), for \(t\le\beta L+O(1)\) the right side is \(\le t/\beta+o(t)+O(1)\): for \(t>L/c\) use \((1-f)/c=\beta-1\). For \(0<\alpha\le\beta\), split at \(t_*=\lceil\alpha\log_2(Q-1)\rceil\le\beta L+O(1)\). The short-word Gibbs sum at price \(1/\alpha\) is bounded by
\[
 O(1)\sum_{t=0}^{t_*}2^{-(1/\alpha-1/\beta)t+o(t)}
 =
 \begin{cases} O_\alpha(1)&\alpha<\beta,\\2^{o(L)}&\alpha=\beta.\end{cases}
\]
On the tail, \(\log_2(Q-1)\le t/\alpha\). Apply the given truncated Gibbs and conditional decoding inequalities of \(\mathrm{thm{:}rate52}\). \(\square\)

[PROVED] For \(H=C_{k,k}\) and \(\delta=N^{-3/8}\),
\[
 \#\left(T_\delta(H)\cap\bigcup_{j\le n}\mathcal W_j\right)\le N^{1/4+o(1)}.
 \tag{4}
\]
For the \(b=0\) sets of G1, \(06\_\mathrm{joint}\), and the positive fixed-source controls of S4be, respectively,
\[
 |X_n\cap T_\delta(H)|\gg N^{3/8},\qquad
 \min\big\{\mu_{2I}(H),\mu_{\rho_n}(H)\big\}\gg N^{1/2}/(n+3)\quad(8\mid n).
 \tag{5}
\]
The G1 random sets can satisfy \(X_{2j}\not\subset X_jX_j\) for every sufficiently large \(j\) simultaneously with the defining sampling bounds.
For \(h=N^{-1/3}\), \(16<p\le\infty\), let \(D_{X,h}\) and \(D_{*,h}\) be the convolutions with \(K_h\) of the probability normalizations of \(X_n\) and either control lift. Then
\[
 \|D_{X,h}\|_p\gg N^{1/24-2/(3p)},\qquad
 \|D_{*,h}\|_p\gg N^{1/6-2/(3p)}/(n+3)\quad(8\mid n).
\]

*Proof.* Take \(a=b=k\) in (1) of \(02\_\mathrm{axes}\) at depth \(j\). Summing gives \(2^{O(n/\log(n+2))}O(n+1+N\delta^2)\). In the G1 construction the \(\lfloor\kappa N^{3/8}\rfloor\) disjoint grid balls about \(H\) each contribute a point at distance at most \(\delta/2\) from \(H\), for a fixed \(\kappa>0\). There are also \(\min(2^n,D(n+1))\) deterministic points on \(H\). At large \(2j\) at least one sample has a Haar density. Conditional on the earlier shells, \(X_jX_j\) is finite and this sample avoids it almost surely, also on any positive-probability event imposing the sampling bounds at \(2j\). Indeed for each mesh Bernoulli sum \(Y\) of mean \(m_0\), \(\mathbb E e^{\pm Y}\le\exp((e^{\pm1}-1)m_0)\). Thus \(\Pr(Y>2m_0+u\ \text{or}\ Y<m_0/2-u)\le2e^{-u}\). The two frame nets, pairs of sets, radii and arc nets at precision \(\ge c_1 2^{-n}\) in fixed dimension give at most \(e^{D_0(n+1)}\) mesh sums, by cubical packing. Take \(u=(D_0+3)(n+1)\) and choose the shells successively on the positive-probability simultaneous event. For either control any positive lift under \(q\mapsto qk\bar q\) gives its pole atom to \(H\). The given S4be pole masses at \(8\mid n\) are \(\sqrt N\) and \(1+3a\sqrt N/(n+3)\), \(0<a<1\). All three total masses are \(\asymp N\), by the G1 sample sizes and the control mass \(6(2N-1)\). Divide (5) by the total mass and by \(m(T_{h+\delta}(H))^{1-1/p}\asymp N^{-(2/3)(1-1/p)}\) using Hölder as in \(03\_\mathrm{flattening}\). \(\square\)

[PROVED] \(\mathrm{(i)}\) In the unrestricted model,
\[
 (0,81/32)\subseteq\mathfrak R_2,\qquad (0,2001/800)\subseteq\mathfrak R_{\rm all}.
\]
For the restricted model let \(\mathcal F_n\subseteq\mathcal V\times S^2\). In each conditional decoding context, at each cost \(n\) with nonempty success support, require that support to lie in a single \(\varepsilon\)-tube with frame in \(\mathcal F_n\). Suppose \(0\le\kappa<1/8\), \(s=(1+\kappa)/3\), and, for a fixed \(B\), every \((v,x)\in\mathcal F_n\) admits \(a,b\in\mathbb Z[\sqrt2]^3\setminus\{0\}\) such that
\[
 D_aD_b\le 2^{\kappa n},\qquad s_a(x)+s_b(v)\le B\,2^{-sn}.
\]
Then the exchange inequality on these allowed frames holds at every rate
\[
 0<\alpha<\frac{3}{1+\kappa},\qquad \frac{3}{1+\kappa}>\frac83 .
 \tag{6}
\]
In particular all fixed pairs of \(\mathbb Q(\sqrt2)\)-rational axis lines have restricted rate supremum at least \(3\).

*Proof.* The two-round inclusion is the given S4al bound. For all frames the given S4be bound at \(c_0=2/5\) is \(U_n(2^{-c_0 n})\le 2^{f_0n+o(n)}\) with \(f_0=(8/5-1/500)/4=2/5-1/2000\). The depth cut and Gibbs sum in the proof of (3) apply with \((c,f)=(c_0,f_0)\), since \(f_0(1+c_0-f_0)/c_0<1\), giving \((1+c_0-f_0)/c_0=2001/800\).

At radius \(2^{-sn}\), (1) of \(02\_\mathrm{axes}\) gives \(2^{(1+\kappa-2s)n+o(n)}=2^{sn+o(n)}\). For \(n\le \lceil\alpha\log_2(Q-1)\rceil\) and large \(L\), \(sn\le L\). The Gibbs sum is bounded by \(O(1)+\sum_{n\ge1}2^{-(1/\alpha-s)n+o(n)}\). The tail and decoding follow as in (3). For fixed rational axes clear their denominators, choose \(a,b\) on the axes and use (1) with the constant \(D_aD_b\), giving \(2^{n/3+o(n)}\) at \(s=1/3\). \(\square\)

[OPEN] \(\mathrm{(ii)}\) For \(\mathcal V=\{k\}\), then for \(\mathcal V=S^2\), determine whether some \(0<\eta<1/8\) satisfies
\[
 \limsup_{n\to\infty}\frac1n\log_2\!
 \max\!\left(1,
 \sup_{(v,x)\in(\mathcal V\times S^2)\setminus\mathcal E_N(\eta)}
 \#(\mathcal W_n\cap T_{N^{-3/8}}(C_{v,x}))\right)
 \le 3/8-\eta ,
 \tag{7}
\]
where \(\mathcal E_N(\eta)\) is (4) of \(02\_\mathrm{axes}\). A sufficient product estimate for both is the strict inequality in (2).

[PROVED] \(\mathrm{(iii)}\) For \(0<\eta<1/8\), (7) is equivalent to \(U_n^{\mathcal V}(N^{-3/8})\le N^{3/8-\eta+o(1)}\). Moreover
\[
 (\exists\eta\in(0,1/8):\ (7))
 \quad\Longleftrightarrow\quad
 \left(\exists c\in(5/16,3/8],\ \epsilon>0:\quad
 U_n^{\mathcal V}(N^{-c})\le N^{3/8-\epsilon}\quad(n\gg1)\right).
\]
Neither optimization over all integral axes in the sufficient inequality defining \(\mathcal E_N(\eta)\), nor isotropic smoothing followed by a single Hölder inequality of order \(p\le16\), gives this uniform saving.

*Proof.* On \(\mathcal E_N(\eta)\) apply (4) of \(02\_\mathrm{axes}\). The converse follows by inclusion. For the second equivalence use \(T_{N^{-3/8}}(C)\subseteq T_{N^{-c}}(C)\) when \(c\le3/8\), and take \(c=3/8,\ \epsilon=\eta/2\) in the other direction. Haar averaging over \(x\) at fixed \(v\) gives \(U_n^{\mathcal V}(N^{-c})\ge |\mathcal W_n|\,m(T_{N^{-c}}(H))\asymp N^{1-2c}\), so \(\epsilon\le 2c-5/8\le1/8\). The normalized frame measure of \(\mathcal E_N(\eta)\) tends to zero both on \(\{k\}\times S^2\) and on \(S^2\times S^2\) by (4) of \(02\_\mathrm{axes}\). For the Hölder bound (2) of \(03\_\mathrm{flattening}\) gives exponent at least \(1/3+2/(3p)\ge3/8\) on every scale \(5/16<c\le3/8\). \(\square\)
