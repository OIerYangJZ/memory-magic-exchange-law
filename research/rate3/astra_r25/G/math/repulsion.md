[PROVED] **1.** Let \(K=\mathbb Q(\sqrt2),\ R=\mathbb Z[\sqrt2],\ s=(\sqrt2)^t,\ N=s^2,\ q=2N-1\). For \(J\ge2\) put
\[
 I=\{j\in2\mathbb Z:2\le j\le J\},\quad m=|I|,\quad
 L(u,v)=\sum_{j\in I}(2j+1)P_j(u)P_j(v),\quad h(u)=L(u,u).
\]
For \(x\in S^2\) put \(u_p=|x\cdot p|\),
\[
 b_x(u)=\tfrac16\#\{p\in D_t:u_p=u\},\quad
 D(x)=\sum_u b_x(u)^2 h(u),\quad
 D_0(x)=\tfrac1{18}\sum_{p\in D_t}h(u_p),\quad
 k(x)=\dim_K\langle x_1,x_2,x_3\rangle_K .
\]
Then
\[
 \sup_{x\in S^2}\left|D_0(x)-\frac{qm}{3}\right|
 \ll (t+1)\sqrt N J^2,\qquad D(x)\ge D_0(x).
 \tag{1}
\]
If \(k(x)=3\), then \(D(x)=D_0(x)\). If \(k(x)=2\), take a primitive generator \(d\in R^3\) of the \(K\)-line of relations \(x\cdot d=0\). With \(S_d=I_3-2dd^\top/(d\cdot d)\) and \(H(d)=|d|\,|d^\bullet|\),
\[
 \begin{split}
 D(x)-D_0(x)
 &=\frac1{18}\sum_{\substack{p\in D_t:\ S_dp\in D_t\\S_dp\ne\pm p}}h(u_p),\\
 0\le D(x)-D_0(x)&\le \min\{D_0(x),\ N^{1+o(1)}J/H(d)\}
 \qquad (2\le J\le\sqrt N).
 \end{split}                                                    \tag{2}
\]

*Proof.* Write \(n_u=3b_x(u)\), the number of antipodal pairs at \(u\). Then
\[
 D(x)-D_0(x)=\tfrac19\sum_u n_u(n_u-1)h(u).
\]
For each \(j\), \(P_j^2=\sum_{l=0}^{2j}c_{jl}P_l\), with \(c_{jl}\ge0\), \(\sum_lc_{jl}=1\), \(c_{j0}=1/(2j+1)\). Indeed \(P_j(y\cdot z)\) is a positive semidefinite zonal kernel by the addition theorem. Its square is positive semidefinite by the Schur product theorem, hence has nonnegative eigenvalues on each harmonic space. Evaluate at \(1\) and integrate on \([-1,1]\) with measure \(du/2\). Since
\[
 \tfrac16\sum_{p\in D_t}1=q,\qquad
 \sup_{x,\ l\ge1}\Big|\tfrac16\sum_{p\in D_t}P_l(x\cdot p)\Big|
 \le(t+1)\sqrt N
\]
by the Hecke evaluation estimate (round 24C, K2), summation of the expansion gives (1).

If \(u_p=u_{p'}\), then \(x\cdot(p\pm p')=0\) for some sign, with \(p\pm p'\in K^3\). For \(k(x)=3\) this forces \(p'=\pm p\). For \(k(x)=2\), the line through \(p\) parallel to \(d\) meets \(S^2\) only at \(p,S_dp\). Thus \(n_u\le2\), and each extra antipodal pair in the row of \(p\) occurs exactly when \(S_dp\in D_t\setminus\{\pm p\}\).

For such a row put \(w=sp\), \(y=d\cdot w\ne0\), \(a=d\cdot d\). Both \(w,S_dw\) lie in \(R^3\), so \(2y d_i/a\in R\) for all \(i\). Since \((d_1,d_2,d_3)=R\), one has \(y\in(a/2)R\). Primitivity is available since \(R\) is norm-Euclidean. For \(r_p=\sqrt{1-u_p^2}\le r\), orthogonality gives
\[
 |y|\le s|d|r,\qquad |y^\bullet|\le s|d^\bullet|.
\]
Distinct levels in \((a/2)R\) in this rectangle, including \(0\) for comparison, are separated by \(H(d)^2/(8s|d^\bullet|)\), by the integral norm. There are \(O(Nr/H(d))\) nonzero levels. Each plane section contains at most \(N^{o(1)}\) states uniformly (exact-fibre theorem). The even Legendre Christoffel estimate (round 22, D1.3a) gives \(h(u_p)\ll J/(r_p+J^{-1})\). Sum first over \(r_p\le J^{-1}\), then over dyadic \(J^{-1}<r_p\le1\). This proves (2). \(\square\)

[PROVED] **2.** Let \(E(x)=\sum_{u,v}b_x(u)b_x(v)L(u,v)\), \(O(x)=E(x)-D(x)\), and let
\[
 \mathcal C_t=\bigcup_{\substack{p,p'\in D_t\\p'\ne\pm p}}
 \{x\in S^2: x\cdot(p-p')=0\}.
\]
For every \(x_0\in S^2\),
\[
 \lim_{\substack{x\to x_0\\x\notin\mathcal C_t}}O(x)
 =O(x_0)+D(x_0)-D_0(x_0).                                     \tag{3}
\]
For \(x_0=\hat z\), \(J=N^\kappa\), \(\kappa=1/3,\ 2/5\),
\[
 D(\hat z)-D_0(\hat z)\asymp NJ(1+t)^2,\qquad
 D_0(x)= (1/3+o(1))NJ\quad(x\in S^2).
\]
Indeed \(\mathcal C_t\) is a finite union of great circles, and \(x\notin\mathcal C_t\) implies \(n_u=1\) for every occupied latitude by antipodal symmetry. Both \(E\) and \(D_0\) are continuous, giving (3). Apply (1) and round 22, D1.3d. \(\square\)

[PROVED] **3.** At \(x=\hat z\) put \(b=b_{\hat z}\), \(\delta=1/(2N)\), \(G=\{(u,v)\in[0,1]^2:|u-v|<\delta\}\). Then
\[
 \begin{aligned}
 O(\hat z)&=-C_\delta+
 \left[\sum_{(u,v)\notin G} b(u)b(v)L(u,v)
       -q^2\iint_{[0,1]^2\setminus G} L(u,v)\,du\,dv\right],\\
 C_\delta&=q^2\iint_G L(u,v)\,du\,dv
 =2\delta q^2m+O\!\left(q^2(\delta^2J^2+\delta^3J^4)\right).
 \end{aligned}                                                   \tag{4}
\]
In particular for \(J=N^{1/3},N^{2/5}\),
\[
 C_\delta=(2+o(1))NJ,\qquad C_\delta/D(\hat z)\asymp(1+t)^{-2}.
\]

*Proof.* Distinct folded latitudes correspond to distinct \(Z,Z'\in R\cap[0,s]\) with \(|Z^\bullet|,|(Z')^\bullet|\le s\). Thus \(|Z/s-Z'/s|\ge1/(2s^2)\). Also \(\int_0^1P_j(v)\,dv=0\) for \(j\in I\). This proves the first identity. Put \(f_j=\sqrt{2j+1}P_j\) on \([0,1]\), \(0\) outside. For \(0\le a\le1\),
\[
 \int_{\mathbb R}f_j(v+a)f_j(v)\,dv
 =1-\tfrac12\|f_j(\cdot+a)-f_j\|_2^2 .
\]
On the overlapping intervals Cauchy–Schwarz gives a squared difference integral \(\le a^2\int_0^1|f_j'|^2\). The two boundary intervals contribute \(\le2a(2j+1)\). By \(P_j'=\sum_{l=j-1,j-3,\dots\ge0}(2l+1)P_l\), orthogonality gives \(\int_0^1(P_j')^2=j(j+1)/2\). Hence the sum of the squared differences over \(j\in I\) is \(O(aJ^2+a^2J^4)\). Integrate over \(0\le a<\delta\) and double. D1.3d gives the last ratio. \(\square\)

[PROVED] **4.** Let \(d\) be a squarefree product of primes \(\ell\equiv1\pmod 8\) outside the fixed exceptional set of round 22, D1.3d. For each \(\ell\mid d\) choose \(\mathfrak l\mid\ell\) in \(R\), \(0\ne a_\ell\in\mathbb F_\ell^3\), and \(h_\ell\in\mathbb F_\ell\). Put
\[
 n_\ell=a_\ell\cdot a_\ell,\quad
 B_\ell=\{c\in\mathbb F_\ell:c^2=n_\ell\},\quad
 b_\ell=|B_\ell|,\quad
 T_\ell(h)=\#\{c\in B_\ell:c+h\in B_\ell\}.
\]
Write \(\bar v_\ell=v\bmod\mathfrak l\). For some absolute \(c_0>0\), uniformly in the choices,
\[
 \begin{aligned}
 &\frac{\#\{v,w\in D_t:\ a_\ell\cdot(\bar v_\ell-\bar w_\ell)=h_\ell\ (\ell\mid d)\}}{|D_t|^2}\\
 &\quad=\prod_{\ell\mid d}\left[
 \frac1\ell+\frac{T_\ell(h_\ell)-b_\ell^2/\ell}{(\ell+1)^2}
 \right]+O\!\left(e^{-c_0t}\prod_{\ell\mid d}\sqrt{\ell(\ell+1)}\right).
 \end{aligned}                                                   \tag{5}
\]
In particular for some \(\epsilon>0\), all sufficiently large \(t\), and every such \(d=\ell\le N^\epsilon\), \(a_\ell=(0,0,1)\), \(h\notin\{0,2,-2\}\),
\[
 |D_t|^{-2}\#\{v,w\in D_t:\bar v_{\ell,3}-\bar w_{\ell,3}=h\}
 \ \le\ \frac1\ell-\frac{2}{\ell(\ell+1)^2}.
 \tag{6}
\]
Here \(T_\ell(0)=2,\ T_\ell(\pm2)=1\), and \(\sum_{h\in\mathbb F_\ell}(T_\ell(h)-b_\ell^2/\ell)=0\).

*Proof.* Write \(\Omega_\ell=\{v\in\mathbb F_\ell^3:v\cdot v=1\}\), \(|\Omega_\ell|=\ell(\ell+1)\). For normalized counting measure on \(\Omega_\ell\), the law of \(a_\ell\cdot v=c\) is
\[
 P_\ell(c)=\frac1\ell+\frac{\mathbf1_{B_\ell}(c)-b_\ell/\ell}{\ell+1}.
\]
Indeed for \(n_\ell\ne0\) the section is the binary quadratic form on \(a_\ell^\perp\) at \(1-c^2/n_\ell\). Its determinant has square class \(n_\ell\). Since \(-1\) is a square, the split case \(b_\ell=2\) has \(\ell-1\) solutions at nonzero values and \(2\ell-1\) at zero, by the product form. The anisotropic case \(b_\ell=0\) has \(\ell+1\) solutions at every occurring value by the finite-field norm. For \(n_\ell=0\) Witt's theorem gives coordinates \(U,V,Z\) with \(U=a_\ell\cdot v\) and \(UV+Z^2=1\): for \(a_\ell=(1,i,0)\) take \(U=v_1+iv_2,\ V=v_1-iv_2,\ Z=v_3\), with \(i^2=-1\). Thus \(U=c\) has \(\ell\) solutions for \(c\ne0\) and \(2\ell\) at \(c=0\). In all cases,
\[
 \sum_c P_\ell(c+h)P_\ell(c)=\ell^{-1}+
 (T_\ell(h)-b_\ell^2/\ell)/(\ell+1)^2 .
\]
The total variation distance between the uniform state law reduced at all \(\mathfrak l\) and the uniform law on \(\prod_{\ell\mid d}\Omega_\ell\) is \(O(e^{-c_0t}\prod_{\ell\mid d}\sqrt{\ell(\ell+1)})\) by D1.3d. For two independent draws the distance increases by at most a factor of two, by telescoping the product measures. This proves (5). For (6) choose \(4\epsilon\log2<c_0\). \(\square\)

[PROVED] **5.** For one prime \(\ell\) of (5), let \(h_{vw}=\bar v_{\ell,3}-\bar w_{\ell,3}\), \(T(h)=2\mathbf1_{h=0}+\mathbf1_{h=2}+\mathbf1_{h=-2}\), \(W(h)=1-T(h)/2\). Set \(J=N^{4/11}\), \(K_{vw}=H_J(x\cdot v,x\cdot w)\) as in round 24C, K1, and
\[
 M_x(F)=\tfrac1{36}\sum_{v,w\in D_t}F(h_{vw})K_{vw},\qquad
 C(F)=\tfrac1{36}\sum_{v,w\in D_t}F(h_{vw}),\qquad S(x)=M_x(1)-q^2 .
\]
Then, uniformly in \(x\),
\[
 \begin{split}
 A(x)&=M_x(T-4/\ell)\ \ge\ C(T-4/\ell)
 =q^2\left(\frac{6-16/\ell}{(\ell+1)^2}+O(e^{-c_0t}\ell)\right),\\
 M_x(W)-(1-2/\ell)q^2&=(1-2/\ell)S(x)-A(x)/2,\\
 M_x(T/2)-(2/\ell)q^2&=(2/\ell)S(x)+A(x)/2 .
 \end{split}                                                      \tag{7}
\]
There exist \(\epsilon,c_1>0\) such that for all sufficiently large \(t\) and good \(\ell\le N^\epsilon\), both \(M_x\) and its restrictions \(M_x'\) to the sums \(R_t(x),R_t^*(x)\) of round 24C, R1, satisfy
\[
 \sup_x\big[M_x'(W)-(1-2/\ell)q^2\big]\le -c_1q^2/\ell^2,\qquad
 \inf_x\big[M_x'(T/2)-(2/\ell)q^2\big]\ge c_1q^2/\ell^2 .
 \tag{8}
\]

*Proof.* With \(B=\{1,-1\}\) put \(g(c)=\mathbf1_B(c)-2/\ell\). Then
\[
 T(h_{vw})-4/\ell=\sum_{c\in\mathbb F_\ell} g(c+\bar v_{\ell,3})g(c+\bar w_{\ell,3}).
\]
Expansion of \(K_{vw}-1\) as \(\sum_{j\ge1}(2j+1)b_j^{16}P_j(x\cdot v)P_j(x\cdot w)\) (K1) gives
\[
 A(x)-C(T-4/\ell)=
 \frac1{36}\sum_{j\ge1,c}(2j+1)b_j^{16}
 \left(\sum_v g(c+\bar v_{\ell,3})P_j(x\cdot v)\right)^2\ge0.
 \tag{9}
\]
Apply the total variation bound in (5) to \(T-4/\ell\), whose range has length 2, and use \(\sum_h(T(h)-4/\ell)^2=6-16/\ell\). Linearity gives (7). By K2 and R1,
\[
 0\le S(x)\ll (t+1)^2N^{19/11},\qquad
 0\le M_x(F)-M_x'(F)\le N^{16/11+o(1)}\qquad(0\le F\le1).
\]
Take \(0<\epsilon<\min\{3/22,c_0/(4\log 2)\}\). Then both error bounds are \(o(q^2/\ell^2)\), and (8) follows. \(\square\)

[PROVED] **6.** Let \(\ell_t\) be the least good prime \(\ell\equiv1\pmod8\) above \(N^{1/22}\), choose either reduction, and retain the definitions of **5**. Then
\[
 \begin{split}
 C(T)&=\tfrac1{36}\sum_{c\in\mathbb F_\ell}(n_{c-1}+n_{c+1})^2
      =N^{43/22+o(1)},\qquad
 n_c=\#\{v\in D_t:\bar v_{\ell,3}=c\},\\
 0\le S(x)&\le\frac{\ell_t}{4}\big[M_x(T)-C(T)\big],\\
 \sup_{x\in S^2\setminus\mathcal M_t}[M_x(T)-C(T)]\le N^{31/22+o(1)}
 &\quad\Longrightarrow\quad
 \sup_{x\in S^2\setminus\mathcal M_t}[R_t^*(x)-q^2]\le N^{16/11+o(1)}
 \quad\Longrightarrow\quad \{0<\alpha<11/4\}_{r=2}.
 \end{split}                                                     \tag{10}
\]
Here \(\mathcal M_t\) is the major set of round 24C, R4. Indeed \(\ell_t=N^{1/22+o(1)}\) by the prime number theorem in the fixed progression. Each residue of \(sv_3\) contains \(O(1+N/\ell_t)\) numerator levels: distinct levels with absolute values and conjugates at most \(s\) are separated by \(\ell_t/(2s)\) since their difference belongs to \(\mathfrak l\). Each level contains \(N^{o(1)}\) states. Therefore
\[
 4q^2/\ell_t\le C(T)\ll N^{o(1)}N(1+N/\ell_t)
\]
by Cauchy–Schwarz and the row count. Formula (9) gives the second inequality in (10), and \(R_t^*(x)\le M_x(1)\) by positivity. Apply R4. \(\square\)

[PROVED] **7.** For fixed \(t\ge2\), the actual signed pole moments satisfy
\[
 \lim_{n\to\infty}\tfrac16\sum_{p\in D_t}P_{2n}(p_3)=\tfrac13.
\]
For \(\widetilde A_j=2I\) and \(\rho_t\) the same limits are respectively \(Q_t(2)/3\) and \((1+3b\sqrt N/(t+3))/3\), \(0<b<1\) (round 24C, K3). Indeed \(P_{2n}(\pm1)=1\), \(P_{2n}(v)\to0\) for \(|v|<1\). Along \(4\mid t\), \(|Q_t(2)|=\sqrt N\), so neither pole sequence has the unit point weights of (1)–(4). \(\square\)

[OPEN] **8.** For \(N=2^t,\ J=N^{4/11},\ \ell=\ell_t=N^{1/22+o(1)}\),
\[
 \limsup_{t\to\infty}
 \frac{\log\big(1+\sup_{x\in S^2\setminus\mathcal M_t}
          [M_x(T)-C(T)]_+\big)}{\log N}\le\frac{31}{22}.
\]
