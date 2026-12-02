[PROVED] **(9)** \(N=2^t,\ c=2/5,\ r=N^{-c},\ z=(0,0,1),\ K=\mathbb Q(\sqrt2)\). Use \(G_t,v,\ell,H_b,D(k),a_k\) of M1–M3 in \(\texttt{midpoint.md}\). Put \(D_{-1}=\varnothing,\ \Sigma_t=D_t\setminus D_{t-1}\) and
\[
 A_t(x,s)=\#(\Sigma_t\cap B(x,s)),\qquad
 D_x(s)=\inf_{0\ne a\in\mathbb Z[\sqrt2]^3}
 |a|\,|a^\bullet|\left(s+\frac{|a\times x|}{|a|}\right).
\]
For \(0<\delta<c\),
\[
 C_\delta\ \Longleftrightarrow\
 \max_{p\in\Sigma_t} A_t(p,2r)\le N^{c-\delta+o(1)}.
 \tag{9}
\]
Indeed \(D_{i-1}\subset D_i\) by scaling numerators by \(\sqrt2\). A cap of radius \(2r\) has a bounded cover by caps of radius \(r\). Conversely, for each nonempty \(\Sigma_i\cap B(x,r)\), choose \(p_i\) therein. Then
\[
 \Sigma_i\cap B(x,r)\subseteq\Sigma_i\cap B(p_i,2\cdot2^{-ci}),\qquad
 \sum_{i=0}^t 2^{i(c-\delta)+o(i)}=2^{t(c-\delta)+o(t)} .
\]
The last equality follows by bounding the exponents by \(i(c-\delta+\eta)\) for each \(\eta>0\) and all sufficiently large \(i\).

[PROVED] **(10)** For \(0<\theta<1/30\) put
\[
 h=\lfloor\theta t\rfloor,\quad Y=N^{4/5-2\theta},\quad
 \mathcal P_t(\theta)=
 \{p\in\Sigma_t:D_p(2r)>N^{-1/5-\theta/2}\}.
\]
For \(p\in S^2\) define a count of distinct projective rotations
\[
 Z_t(p;\theta)=
 \#\left\{k\in\Gamma:
 \begin{array}{c}
 \ell(k)=2j,\quad 0\le j\le t-h,\qquad |z-kz|\le4r,\\
 D(k)>Y,\qquad
 \displaystyle\min_{w\in G_{t-j}}|w a_k^{-1}z-p|\le2r
 \end{array}\right\}.
 \tag{10}
\]
The midpoint representative may be changed by right multiplication by a Clifford, which is absorbed by \(G_{t-j}\). For \(p\in S^2\), writing \(A=A_t(p,2r)\),
\[
 \begin{aligned}
 Z_t(p;\theta)&\le 16 K_t(6r)^2,\\
 A^2&\ll N^\theta
 \left(A+N^{4/5-2\theta+o(1)}+(1+t)Z_t(p;\theta)\right),\\
 k\ \text{in (10)}&\Longrightarrow\
 (4/5-\theta)t-O(1)<j\le t-\lfloor\theta t\rfloor .
 \end{aligned} \tag{11}
\]

*Proof.* Choose \(w\) in (10), \(g=w a_k^{-1}\). By M2, \(g,gk\in G_t\). Since \(|gz-p|\le2r,\ |gkz-gz|\le4r\), both images lie in \(B(p,6r)\). The ordered pair \((g,gk)\) determines \(k\). By the parity-ball identity each state has four lifts in \(G_t\), giving the first bound.

For each \(q\in\Sigma_t\cap B(p,2r)\) select one \(g\in G_t\) with \(gz=q\). Partition the vertices \(gv\) at distance at least \(h\) from \(v\) by their ancestor at depth \(h\); partition the vertices at smaller distances by the vertex itself. The number of classes is at most \(1+3\sum_{n=0}^{h-1}2^n=O(2^h)\). Two vertices in one class have distance at most \(2(t-h)\). Thus, for class sizes \(n_i\),
\[
 A^2\le O(2^h)\sum_i n_i^2.
\]
Of these ordered pairs exactly \(A\) have the same state. For distinct states with lifts \(g,g'\), put \(k=g^{-1}g'\). Then \(D(k)>0\) since \(D(k)=0\) implies \(kz=z\). M2 with \(a_0=2\) bounds all terms with \(D(k)\le Y\) by
\[
 N^{o(1)}(Y+N^{1/3}Y^{1/2})\ll N^{4/5-2\theta+o(1)},
 \qquad (4/5-2\theta)-(1/3+2/5-\theta)=1/15-\theta>0 .
\]
Each remaining quotient satisfies (10), since \(|z-kz|=|gz-g'z|\le4r\). M3 bounds its multiplicity by \(O(1+t)\) and gives the last line of (11). \(\square\)

[PROVED] **(12)** Write
\[
 \mathcal Z(\theta):\quad
 \max_{p\in\mathcal P_t(\theta)} Z_t(p;\theta)
       \le N^{4/5-2\theta+o(1)},\qquad
 \max\varnothing:=0 .
\]
For fixed \(0<\theta<1/30\),
\[
 C_\theta\ \Longrightarrow\ \mathcal Z(\theta)\
 \Longrightarrow\ C_{\theta/2}\
 \Longrightarrow\ (0,(2/5-\theta/6)^{-1})\subseteq\mathfrak R_2.
 \tag{12}
\]
Indeed \(K_t(6r)\ll K_t(r)\) by a bounded cover. Under \(\mathcal Z(\theta)\), (11) gives
\[
 A^2\ll N^\theta A+N^{4/5-\theta+o(1)},\qquad
 A\ll N^\theta+N^{2/5-\theta/2+o(1)}
\]
on \(\mathcal P_t(\theta)\). For \(p\in\Sigma_t\setminus\mathcal P_t(\theta)\) use 24C C1,
\[
 A_t(p,2r)\le N^{o(1)}(1+2NrD_p(2r))
 \ll N^{2/5-\theta/2+o(1)} .
\]
Now apply (9). For \(s=c-\theta/6\), area covering gives
\(K_t(N^{-s})\ll N^{2(c-s)}K_t(r)\le N^{s+o(1)}\). Apply the convergent Gibbs sum of (4).

[OPEN] **(13)**
\[
 \exists\,0<\theta<1/30\quad
 \limsup_{t\to\infty}
 \frac{\log\!\left(1+\max_{p\in\mathcal P_t(\theta)}Z_t(p;\theta)\right)}
      {t\log 2}
 \le \frac45-2\theta .
\]

[PROVED] **(14)** In the implication preorder of the specified orbit,
\[
 (13)\ \Longleftrightarrow\ C_*\ \Longleftrightarrow\ W_2 .
\]
Indeed (12) gives the forward implication. For \(C_\delta\), choose \(0<\theta<\min(\delta,1/30)\) and apply \(C_\delta\Rightarrow C_\theta\Rightarrow\mathcal Z(\theta)\). The last equivalence is (3) of \(\texttt{amplifier.md}\). Thus (13) and the existentially weakened original have equal logical strength; \(S_2\Rightarrow(13)\) follows by taking \(d=1/10\).

[OPEN] \((13)\Longrightarrow B(1/10)\) for the specified arithmetic orbit.

[PROVED] **(15a)** For every fixed \(0<\theta<1/30\),
\[
 (0,5/2)\subseteq\mathfrak R_2,\qquad \sup_{x\in S^2} Z_t(x;\theta)\le N^{4/5-(2/5)\theta+o(1)} .
 \tag{15a}
\]
Put \(b_0=t-\lfloor\theta t\rfloor\) and \(V_d(x)=\{g\in G_t:\ell(g)=d,\ |gz-x|\le6r\}\). By (10), each quotient counted on the left has a witness \((g,g')\) with both images in \(B(x,6r)\) and \(d(gv,g'v)\le2b_0\). Order the vertices by depth, and fix the deeper one at depth \(d_2\). For a shallower depth \(d_1\le d_2\), put
\[
 i=\max\big(0,\lceil(d_1+d_2)/2-b_0\rceil\big).
\]
If \(i>d_1\) there are no such pairs. Otherwise the shallower vertex descends from the unique ancestor of the fixed vertex at depth \(i\). Indeed, if the two root paths coincide through depth \(m\), their endpoint distance is \(d_1+d_2-2m\). Choosing a representative \(\gamma\) of this ancestor, every admissible shallower lift is \(\gamma g_1\) with
\(\ell(g_1)=d_1-i\le b_0\) and \(|g_1z-\gamma^{-1}x|\le6r\).
Using both parities at \(b_0\), summing over \(d_1\) and the deeper lift, and allowing both orders gives
\[
 Z_t(x;\theta)\ll (t+1)K_t(6r)\,
             \max_{d\in\{b_0-1,b_0\}}K_d(6r).
\]
Here \(K_d\) is nondecreasing in \(d\), and the factors four from word lifts are absolute.

By 25D D2.5 and bounded covering, \(K_t(6r)\le N^{2/5+o(1)}\). The Gibbs sum of (4) with \(s=u=2/5\) converges for \(\alpha<5/2\).
Also \(6r\ll 2^{-2b_0/5}\), so the same checked cap bound at \(b_0\) gives \(K_{b_0}(6r)\le 2^{2b_0/5+o(b_0)}\). This proves (15a).

[CONDITIONAL: Yang, Luan, Li and Deng, A Memory–Magic Exchange Law in Streaming Clifford+T Compilation, Theorem 8] **(15b)** For fixed \(0<\theta<1/30\),
\[
 \sup_{x\in S^2} Z_t(x;\theta)\le N^{4/5-6\theta/11+o(1)}.
 \tag{15b}
\]
For the shorter depth in (15a), use the tube estimate \(\mathrm{rate52tube}\) of \(\mathrm{thm{:}rate52}\), equivalently the mixed-endpoint input to 24B L6. For each fixed
\[
 0<\mu<\frac{8\theta}{5(1-\theta)}<\frac1{10},
 \qquad
 (2/5+\mu/4)b_0<2t/5-O_\mu(1)\quad(t\gg1).
\]
The tube over a cap of radius \(6r\) has allowed radius \(O(r)\) by the Hopf identity of M1. Thus \(K_{b_0}(6r)\le 2^{(2/5-\mu/11)b_0+o_\mu(b_0)}\). Taking the limsup and then increasing \(\mu\) to \(8\theta/(5(1-\theta))\) gives
\[
 \limsup_{t\to\infty}\log_N K_{b_0}(6r)
 \le \tfrac25(1-\theta)-\tfrac8{55}\theta
 =\tfrac25-\tfrac6{11}\theta .
\]
This proves (15b).

[PROVED] **(16)** Write \(\mathcal Z(\theta,\eta)\) for
\(\max_{p\in\mathcal P_t(\theta)} Z_t(p;\theta)\preceq4/5-\theta-\eta\),
where \(0<\eta\le\theta<1/30\).
Then
\[
 \mathcal Z(\theta,\eta)\Rightarrow C_{\eta/2},\qquad
 W_2\iff\exists\,0<\eta\le\theta<1/30\ \mathcal Z(\theta,\eta).
\]
Indeed in (11) one obtains \(A^2\ll N^\theta A+N^{4/5-\eta+o(1)}\), and off \(\mathcal P_t(\theta)\) the exponent \(2/5-\theta/2\) suffices. Conversely (13) gives \(\eta=\theta\). The exponent differences from (15a) and (15b) are respectively \(3\theta/5+\eta\) and \(5\theta/11+\eta\). For instance,
\[
 (\theta,\eta)=(1/40,1/200):\qquad
 4/5-6\theta/11=173/220,\quad 4/5-\theta-\eta=77/100,\quad
 \mathcal Z(\theta,\eta)\Rightarrow(0,1200/479)\subseteq\mathfrak R_2 .
\]
Indeed \(c-\eta/6=479/1200\), by the covering in (12).

[OPEN] **(17)**
\[
 \exists\,0<\eta\le\theta<1/30:\quad
 \limsup_{t\to\infty}\log_N\big(1+\max_{p\in\mathcal P_t(\theta)}
                      Z_t(p;\theta)\big)
 \le \frac45-\theta-\eta .
\]
