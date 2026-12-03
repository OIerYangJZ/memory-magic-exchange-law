[PROVED] Let \(G=\mathrm{PU}(2)\), \(m(G)=1\) for Haar measure \(m\), \(N=2^n\), \(M=|\mathcal W_n|\asymp N\), \(B_h=B_h(1)\) for the projective chordal distance, and
\[
\mu_n=M^{-1}\sum_{a\in\mathcal W_n}\delta_a,\qquad
K_h=m(B_h)^{-1}{\bf1}_{B_h},\qquad D_{n,h}=\mu_n*K_h .
\]
Uniformly for \(0<h\le1/4\),
\[
\begin{aligned}
P_n(e)&=\#\{(a,b)\in\mathcal W_n^2:a^{-1}b\in B_e\}
       \ \ll\ N+N^{2+o(1)}e^3 \qquad(0<e\le1),\\
\max\{1,(Nh^3)^{-1/2}\}&\ll \|D_{n,h}\|_2
\ll (Nh^3)^{-1/2}+N^{o(1)}. \tag{1}
\end{aligned}
\]

*Proof.* In the tree of \(01\_\mathrm{products}\), let \(o\) be the Clifford vertex. For \(q=a^{-1}b\),
\[
d(o,a^{-1}o)=d(qo,a^{-1}o)=n .
\]
Thus \(d(o,qo)=2j\le2n\). The projection of \(a^{-1}o\) on \([o,qo]\) is its midpoint, at distance \(n-j\) from \(a^{-1}o\). The degree is three and the stabilizer has order \(24\), whence
\[
\#\{(a,b)\in\mathcal W_n^2:a^{-1}b=q\}\ll 2^{n-j}.
\]
For \(0<e\le1\), (6) of \(01\_\mathrm{products}\) and \(|\mathcal W_0|=24\) give
\[
P_n(e)
\ll 24N+e^3\sum_{j=1}^{n}2^{n-j}2^{2j+O(j/\log(j+2))}
\ll N+2^{O(n/\log(n+2))}N^2e^3.
\]
Since \(2h\le1\) and \(m(B_h)\asymp h^3\) by the spherical radial density \(\sin^2\theta\,d\theta\), intersections of two translated \(h\)-balls give
\[
\|D_{n,h}\|_2^2\le \frac{P_n(2h)}{M^2m(B_h)}.
\]
Also \(\int D_{n,h}\,dm=1\) and \(m(\operatorname{supp}D_{n,h})\le\min(1,Mm(B_h))\). Cauchy–Schwarz gives the lower bound. \(\square\)

[PROVED] Write \(\mathcal G=\{g_1Hg_2:g_i\in G\}\), \(U_n(r)=\sup_{C\in\mathcal G}\#(\mathcal W_n\cap T_r(C))\), \(1\le p\le\infty\), \(b=1-1/p\). For \(0<h,r\le1/4\),
\[
U_n(r)\ \le\ M\,m(T_{r+h}(H))^{b}\|D_{n,h}\|_p=:J_{p,n}(r,h).
\]
For fixed \(c>0\),
\[
\inf_{0<h\le1/4}J_{p,n}(N^{-c},h)
\ \gg\ N^{\,1-b\min(2c,2/3)}. \tag{2}
\]
In particular, for \(5/16<c\le3/8\), a bound \(J_{p,n}\le N^{3/8-\eta}\), \(\eta>0\), requires \(p>16\). At \(r=h=N^{-3/8}\) it fails for every \(p\).

*Proof.* Every \(h\)-ball about a point in \(T_r(C)\) lies in \(T_{r+h}(C)\). Integrate \(D_{n,h}\) there and apply Hölder. In unit coordinates \((z,w)\in\mathbb C^2\) with \(H=\{w=0\}/\{\pm1\}\), the squared distance is \(2-2|z|\) and \(|z|^2\) is uniform by the area element in coordinates \((\sqrt{v}e^{i\theta},\sqrt{1-v}e^{i\phi})\), proportional to \(dv\,d\theta\,d\phi\). Hence \(m(T_u(H))=u^2(1-u^2/4)\) for \(0<u\le1/2\).
The support estimate in (1) gives
\[
J_{p,n}(r,h)\gg N(r+h)^{2b}\max\{1,(Nh^3)^{-b}\}.
\]
Put \(s=-\log_N h\). The exponent on the right is at least \(1-b[2\min(c,s)-(3s-1)_+]\). For \(s\le1/3\) the bracket is at most \(\min(2c,2/3)\). For \(s>1/3\) it is at most \(\min(2c,1-s)\). At \(s=c=3/8\) it equals \(5/8\). Finally \(1-2b/3<3/8\) is equivalent to \(1/p<1/16\). \(\square\)

[PROVED] For \(16<p\le\infty\) and \(0<\eta\le 1/24-2/(3p)\), put \(f=3/8-\eta\). Then
\[
\|D_{n,N^{-1/3}}\|_p\le N^{\,1/24-2/(3p)-\eta+o(1)}
\ \Longrightarrow\
U_n(N^{-1/3})\le N^{\,f+o(1)}
\ \Longrightarrow\
(0,1/f)\subseteq\mathfrak R_{\rm all}. \tag{3}
\]

*Proof.* Use \(r=h=N^{-1/3}\), so that \(1-2(1-1/p)/3+1/24-2/(3p)-\eta=f\). For \(1<\alpha<1/f\), \(K=Q-1\), \(\varepsilon<\sin(\pi/(2Q))\), \(L=\log_2(1/\varepsilon)\), let \(t_*=\lceil\alpha\log_2K\rceil\). Since \(f\ge1/3\) and \(\log_2K\le L+O(1)\), \(t_*/3\le L\) for large \(L\). Thus uniformly in \(L\),
\[
\sum_{j\le t_*}\left(1+\sum_{i=0}^j U_i(\varepsilon)\right)2^{-j/\alpha}
\ \ll\ 1+\sum_{j\ge1}2^{-(1/\alpha-f)j+o(j)}<\infty .
\]
The checked Gibbs lemma and the conditional decoding inequalities of \(\mathrm{thm{:}rate52}\) give \(\alpha\in\mathfrak R_{\rm all}\). All smaller positive rates follow by nonnegativity of cost. \(\square\)

[OPEN] \(\displaystyle
\exists\,16<p\le\infty,\quad 0<\eta\le\frac1{24}-\frac{2}{3p}:
\qquad\limsup_{n\to\infty}\frac{\log_2\|D_{n,2^{-n/3}}\|_p}{n}
\le\frac1{24}-\frac{2}{3p}-\eta .
\)
