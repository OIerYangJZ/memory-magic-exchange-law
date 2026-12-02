[PROVED] **Lemma F.1.** Let \(R=\mathbb Z[\varpi]\), \(\varpi=\sqrt2\), \(\mathfrak p=(\varpi)\), \(s=\varpi^t\), \(N=s^2\), \(J=N^{5/13}\), \(M=\lfloor J\rfloor\), \(H=\lfloor M/16\rfloor\), \(L=N/M\). Write \({}^\bullet\) for the other real embedding. Put
\[
 j_*=\lfloor M(1/\sqrt3+J^{-1})\rfloor,\quad
 W_j=[j/M,(j+1)/M),\quad A_j=\{p\in D_t:p_3\in W_j\},\quad B_j=|A_j|,
\]
\[
 \mathcal Z_j=\{Z\in R: Z/s\in W_j,\ |Z^\bullet|\le s\},\qquad
 F_{j,Z}(\ell)=\sum_{\substack{p\in A_j\\sp_3=Z}}e^{i\ell\arg(p_1+ip_2)}
 \qquad(0\le j\le j_*).
\]
There exist absolute \(C,c>0\) such that, for \(t\) sufficiently large, \(0\le k\), \(2^k\le L/C\), \(\ell\in\mathbb Z\),
\[
 \inf_{\substack{a:R/\mathfrak p^k\to\mathbb C\\
                   u:\mathcal Z_j\to S^1}}
 \sum_{Z\in\mathcal Z_j}
   |F_{j,Z}(\ell)-a([Z])u(Z)|
 \ \ge\ c\sum_{Z\in\mathcal Z_j}|F_{j,Z}(\ell)|.
 \tag{1}
\]
For every \(k\) with \(2^k>L/C\),
\[
 \max_{j,r}\#\{Z\in\mathcal Z_j:Z\equiv r\pmod{\mathfrak p^k}\}\le1+2C .
 \tag{2}
\]

*Proof.* Put \(\mathfrak l=(3+\sqrt2)\), of norm \(7\), and \(Q=2^k\). For \(v_{\mathfrak l}(s-Z)=1\), \(v_{\mathfrak l}(s+Z)=0\). Since \(-1\) is a nonsquare in \(R/\mathfrak l=\mathbb F_7\), \(v_{\mathfrak l}(X^2+Y^2)\) is even whenever \(X^2+Y^2\ne0\). Thus \(X^2+Y^2=s^2-Z^2\) has no solution.

For \(\mathfrak d=(d)\in\{\mathfrak p^k,\mathfrak p^k\mathfrak l^2\}\), \(D=\mathrm N\mathfrak d\), and any residue \(r\),
\[
 \#\big(\mathcal Z_j\cap(r+\mathfrak d)\big)
 =\frac{2L}{\sqrt8\,D}+O(1+\sqrt{L/D}).                   \tag{3}
\]
Indeed the Minkowski rectangle has sides \(U=s/M,V=2s\) and the lattice \(dR\) has covolume \(\sqrt8\,D\). Multiply \(d\) by a power of \(1+\sqrt2\) to obtain a generator \(d'\) with
\(
 |d'|/|(d')^\bullet|\asymp U/V
\).
After scaling the coordinates by \(1/U,1/V\), the fundamental parallelogram with basis \(d',\varpi d'\) has diameter \(O(\sqrt{D/L})\) and area \(\asymp D/L\). Tiling the unit square up to its boundary strip proves (3).

In each residue modulo \(\mathfrak p^k\), six residues modulo \(\mathfrak p^k\mathfrak l^2\) have \(v_{\mathfrak l}(s-Z)=1\), by the Chinese remainder theorem. By (3), when \(L/Q\ge C\) at least an absolute fraction \(c_0>0\) of each class in \(\mathcal Z_j\) has \(F_{j,Z}(\ell)=0\). For a class of size \(n\), let \(T\) be the sum of \(|F_{j,Z}(\ell)|\) and \(E\) the corresponding error in (1). Then \(E\ge c_0n|a|\) and \(T\le E+n|a|\), proving (1). Distinct \(Z,Z'\) in one class satisfy
\(
 |Z-Z'|\ge Q/|Z^\bullet-(Z')^\bullet|\ge Q/(2s)
\).
The first coordinate interval has length \(s/M\), giving (2). \(\square\)

[PROVED] **F.2.** For sufficiently large \(t\), there are \(j\le j_*\) and \(1\le h\le H\) such that simultaneously for all \(2^k\le L/C\), writing \(E_{j,h,k}=\inf_{a,u}\sum_{Z\in\mathcal Z_j}|F_{j,Z}(8h)-a([Z])u(Z)|\),
\[
 B_j\gg L,\qquad
 E_{j,h,k}\gg N^{8/13-o(1)},\qquad
 H^{-1}\sum_{m=1}^H E_{j,m,k}\gg N^{8/13-o(1)}.             \tag{4}
\]

*Proof.* Clifford symmetry and \(\#D_t=12N-6\) give \(\sum_{j\le j_*}B_j\gg N\), since each state has a coordinate of absolute value \(\le1/\sqrt3\). Choose \(B_j\gg L\). The divisor bound for \(X^2+Y^2=s^2-Z^2\) (round 22, D1.1b–c) gives \(R_*=\max_Z F_{j,Z}(0)\le N^{o(1)}\). Positivity of the Fejér kernel gives
\[
 \sum_{|h|\le H}(1-|h|/(H+1))\sum_Z|F_{j,Z}(8h)|^2\ge(H+1)B_j.
\]
At \(h=0\) the contribution is at most \(R_* B_j\). Since \(|F_{j,Z}(8m)|\le R_*\), the average of \(\sum_Z|F_{j,Z}(8m)|\) over \(1\le m\le H\) is \(\gg B_j/R_*\). Choose \(h\) attaining the maximum, then apply (1) at every \(m\). \(\square\)

[PROVED] **F.3.** Let \(b\in R\setminus\mathfrak l\), \(u:R\to S^1\), \(g(Z)=F_{j,Z}(\ell)u(Z)\), taking empty fibres to have value zero throughout \(R\). Then
\[
 \frac1{14}\sum_Z |F_{j,Z}(\ell)|
 \le \sum_Z |g(Z+b)-g(Z)|
 \le 2\sum_Z |F_{j,Z}(\ell)| .                               \tag{5}
\]
In particular (5) holds for \(b=\epsilon\varpi^k\), \(k\ge0\), \(\epsilon\in R^\times\).

*Proof.* For each \(Z\), two integers \(1\le n,n+7\le14\) satisfy \(Z+nb\equiv Z+(n+7)b\equiv s\bmod\mathfrak l\). Since \(7=(3+\sqrt2)(3-\sqrt2)\) with distinct prime factors and \(v_{\mathfrak l}(b)=0\), at least one of those arguments has difference from \(s\) of valuation one. Thus \(g(Z+mb)=0\) for some \(1\le m\le14\). Telescoping,
\[
 |g(Z)|\le\sum_{a=0}^{13}|g(Z+(a+1)b)-g(Z+ab)|.
\]
Sum over \(Z\). The upper bound follows by the triangle inequality. \(\square\)

[PROVED] **F.4.** For \(k\ge0\), \(K:\mathbb R\to\mathbb C\), \(\|K\|_\infty\le C_1\), and \(\phi_p=\arg(p_1+ip_2)\),
\[
 \max_{0\le j\le j_*}
 \sum_{\substack{p,q\in A_j\\sp_3\equiv sq_3\pmod{\mathfrak p^k}}}
 |K(\phi_p-\phi_q)|
 \ll_{C_1} N^{o(1)}L(1+L/2^k).                               \tag{6}
\]
In round 24 A, G3, put \(k_0=\lceil49t/104\rceil\), and let
\(
 P_j^\dagger=\sum_{(p,q)\in\mathcal R_j,\ sp_3\not\equiv sq_3\ (\mathfrak p^{k_0})}
 K_H(\phi_p-\phi_q)
\).
Then
\[
 \max_j\left|\mathcal A_j-P_j^\dagger+B_j^2/H\right|\le N^{79/104+o(1)}.
 \tag{7}
\]

*Proof.* For each \(p\), the norm separation in F.1 gives at most \(1+2L/2^k\) possible \(sq_3\). Each fibre has size \(\le R_*\le N^{o(1)}\), and \(B_j\le L N^{o(1)}\) by the same separation at \(k=0\). This gives (6). For the G3 kernel, \(\|K_H\|_\infty\ll1\) and \(L^2/2^{k_0}\ll N^{79/104}\). Apply (6) and G3. \(\square\)

[PROVED] **F.5.** Let \(\widehat R_k=(R/\mathfrak p^k)^\wedge\) be the additive character group, \(0\le f\le 1\), \(\operatorname{supp}f\subset[-2,2]\), and set
\[
 \mathcal A_{j,\chi}=H^{-1}\sum_{h\ne0} f(h/H)
 \left|\sum_Z\chi([Z])F_{j,Z}(8h)\right|^2.
\]
Then
\[
 \begin{aligned}
 \max_j\frac1{2^k}\sum_{\chi\in\widehat R_k}\mathcal A_{j,\chi}
 &\ll N^{o(1)}L(1+L/2^k),\\
 \max_j\frac{\#\{\chi\in\widehat R_{k_0}:\mathcal A_{j,\chi}> N^{10/13}\}}{2^{k_0}}
 &\le N^{-1/104+o(1)} .
 \end{aligned}
\]
For the weight in round 24 A, F4, \(\mathcal A_{j,1}=\mathcal A_j\).

*Proof.* Additive character orthogonality leaves only \(sp_3\equiv sq_3\bmod\mathfrak p^k\) in each expanded square. The absolute value of the frequency weight summed over \(h\ne0\) and divided by \(H\) is at most \(4\). Apply (6) with \(K=1\) and Markov's inequality. \(\square\)

[PROVED] **F.6.** Put \(r_Z=F_{j,Z}(0)\), \(R_j=\max_Z r_Z\), \(B_j>0\), \(m=\lceil4\sqrt L\rceil\), \(r=\lfloor B_j/(2mR_j)\rfloor\), and \(Q_k=2^{\lceil k/2\rceil}\). For \(A\ge0\), \(\eta=A/B_j\), define
\[
 \mathcal C_{j,k}(A)=
 \left\{\chi\in\widehat R_k:\min_{c\in S^1}
     \sum_Z r_Z|\chi([Z])-c|\le A\right\}.
\]
Then
\[
 r>4m\eta+2,\qquad 2\eta Q_k<r-1
 \quad\Longrightarrow\quad
 \#\mathcal C_{j,k}(A)\le \left(\frac{m}{r-1}\right)^2.       \tag{8}
\]
In particular for any choice of mesh bands with \(B_j\gg L\),
\[
 \max_{0\le k\le t}\#\mathcal C_{j,k}\big(N^{5/13+o(1)}\big)
 \le N^{o(1)}.                                                \tag{9}
\]

*Proof.* Put \(U=s/M,V=2s\), and choose a power \(v\) of \(1+\sqrt2\) with
\(\sqrt{U/V}\le v<(1+\sqrt2)\sqrt{U/V}\).
The two embedding intervals for \(Z/v=a+b\sqrt2\) have lengths at most \(\sqrt{2L}\) and \((1+\sqrt2)\sqrt{2L}\). Hence \(a,b\) each lie in an interval containing at most \(m\) integers. The unit \(v\) preserves \(\mathfrak p^k\), and
\[
 \chi([v(a+b\sqrt2)])=e^{2\pi i(\theta_1 a+\theta_2 b)},\qquad
 Q_k\theta_i\equiv0\pmod1,
\]
since \(Q_kR\subset\mathfrak p^k\).

Take a minimizing \(c=e^{2\pi i\alpha}\) for \(\chi\in\mathcal C_{j,k}(A)\). At least \(B_j/2\) of the mass satisfies \(|\chi([Z])-c|\le2\eta\), including all the mass if \(A=0\). Thus at least \(B_j/(2R_j)\) distinct points satisfy \(\|\theta_1a+\theta_2b-\alpha\|_{\mathbb R/\mathbb Z}\le\eta\), by \(|e^{2\pi ix}-1|\ge4\|x\|_{\mathbb R/\mathbb Z}\). There is a row \(b=b_0\) with at least \(r\) such points, and a column with at least \(r\) such points.

For the row, lift each hit to \((a,n)\in\mathbb Z^2\) satisfying \(|a\theta_1+b_0\theta_2-\alpha-n|\le\eta\). Their convex hull has area at most \(2m\eta\). If they are noncollinear, Pick's theorem gives area at least \(r/2-1\). Hence they are collinear. Let \((d,e)\), \(d>0\), be the primitive direction of the line. The extreme points differ by \(h(d,e)\) with \(h\ge r-1\). Therefore
\[
 d\le m/(r-1),\qquad |d\theta_1-e|\le2\eta/(r-1)<1/Q_k.
\]
So \(d\theta_1=e\), and the order of \(\theta_1\bmod1\) is at most \(m/(r-1)\). The column gives the same bound for \(\theta_2\bmod1\). Dyadic rationals modulo one of order \(\le D\) form a group of size \(2^{\lfloor\log_2 D\rfloor}\le D\) for \(D\ge1\). The two phases determine \(\chi\), proving (8).

For (9), \(m\asymp N^{4/13}\), \(r\ge N^{4/13-o(1)}\) by the divisor bound in F.2, \(\eta\le N^{-3/13+o(1)}\), and \(Q_k\le\sqrt{2N}\). Then \(m\eta\le N^{1/13+o(1)}\) and \(2\eta Q_k\le N^{7/26+o(1)}\), whereas \(4/13=8/26\). Apply (8). \(\square\)

[PROVED] **F.7.** For \(J=N^{5/13}\), \(k_0=\lceil49t/104\rceil\) and the weight of round 24 A, F4,
\[
 \max_j\left(P_j^\dagger-B_j^2/H\right)\le N^{10/13+o(1)}
 \ \Longleftrightarrow\ \max_j\mathcal A_{j,1}\le N^{10/13+o(1)}
 \ \Longrightarrow\ \sup_{x\in S^2}\#(D_t\cap B(x,N^{-5/13}))\le N^{5/13+o(1)} .
\]
Apply (7), \(79/104<10/13\), and the Fejér bound of round 24 A, G3.

[OPEN] **F.8.** With \(P_j^\dagger\) of F.4, is
\[
 \limsup_{t\to\infty}
 \frac{\log\!\left(1+\max_{0\le j\le j_*}[P_j^\dagger-B_j^2/H]_+\right)}
 {\log N}\le \frac{10}{13}\ ?
\]
