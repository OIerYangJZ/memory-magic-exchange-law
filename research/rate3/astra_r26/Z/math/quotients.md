[PROVED] \( N=2^t, e=N^{-2/5}, h=N^{-1/3}, m=\lceil h^{-1}\rceil, K=\mathbb Q(\sqrt2), R=\mathbb Z[\sqrt2], z=\mathbf k.\)
For the signed parity-ball lifts of 25D D0.3 put
\[
 \pi(q)=qz\bar q,\quad S_x=\{q:|\pi(q)-x|\le e\},\quad
 A_x=|S_x|,\quad M=|\mathscr Q_t|e^2/4.
\]
Let \(P(x)\) be the D0.4 retained ordered-pair count, \(U(x)=P(x)-(2MA_x-M^2)/m\).
For each retained pair \((q,v)\) put
\[
 g_R=\bar qv,\quad g_L=v\bar q,\quad
 2j=\ell(g_R),\quad 2l=\ell(g_L),\quad u=\operatorname{Re}(g_R)=\operatorname{Re}(g_L),
 \quad k=\min\{n\ge0:2(\sqrt2)^n(1-u)\in R,\ n\in\mathbb Z\}.
\]
Take dyadic upper endpoints \(B,C\) with \(B/2<\max(e,|q-v|)\le B\), \(C/2<|q'-v'|\le C\), where primes denote normalized second lifts. Then
\[
 B\ll h,\quad 0<C\le2,\quad k\le\min(j,l),\quad
 2^k B^2C^2\gg1,\quad \min(j,l)\ge 2t/3-O(1).
\]
Indeed the phase diameter is \(O(h)\), and the distance to the core is \(O(e)\). Both quotients have the same scalar in both embeddings since the lifts have one common numerator norm. Their numerators at distances \(2j,2l\) have norms \(2^j,2^l\) and half-integral coordinates. Thus \(k\le\min(j,l)\), and
\[
 1\le |N_{K/\mathbb Q}(2(\sqrt2)^k(1-u))|
 =2^k |q-v|^2|q'-v'|^2 .
\]

[PROVED] For fixed \((j,l,k,B,C)\), let \(V_R,V_L\) be the numbers of distinct signed right and left quotients in the layer. Uniformly in \(x\),
\[
 \begin{split}
 V_R&\le N^{o(1)}\big(2^k B^2C^2+2^{k+j} B e^2 C^3\big),\\
 V_L&\le N^{o(1)}\big(2^k B^2C^2+2^{k+l} B^{5/3}e^{4/3}C^3\big).
 \end{split}                                                     \tag{1}
\]
Indeed, values of \(2(\sqrt2)^k(1-u)\in R\) lie in embedding intervals of lengths \(O(2^{k/2}B^2),O(2^{k/2}C^2)\). The norm of a nonzero difference is at least one, giving \(O(2^kB^2C^2)\) choices.
Write the right numerator as \((a,bz+c\mathbf i+d\mathbf j)\), \(r=(\sqrt2)^j\), \(a=ru\). Since \(|\pi(v)-\pi(q)|\le2e\),
\[
 c^2+d^2\ll r^2 e^2,\qquad a^2+b^2+c^2+d^2=r^2,\qquad
 |b^\bullet|+|c^\bullet|+|d^\bullet|\ll rC.
\]
For \(B\gg e\) with a sufficiently large implied lower constant, \(|b|\asymp rB\); at fixed \(a\), \(b\) lies in two intervals of length \(O(re^2/B)\). For \(B\asymp e\) use \(|b|\ll re\). Thus there are \(O(1+2^j Ce^2/B)\) choices of \(b\), each with \(N^{o(1)}\) completions by the binary norm bound of Appendix E.

Write the left numerator as \((a,V)\), \(r=(\sqrt2)^l\), \(a=ru\). The rotation \(g_L\) sends \(\pi(q)\) to \(\pi(v)\), whence \(|V\times x|\ll re\) and \(|V^\bullet|\ll rC\).
For \(B\gg e\), \(|V|\asymp rB\) is fixed by \(a\). Put \(\gamma=e/B\) and choose \(w\in R^3\setminus\{0\}\) by 24C C1 with
\[
 H(w)(\gamma+d_x(w))\ll\gamma^{1/3},\qquad
 H(w)=|w||w^\bullet|,\quad d_x(w)=|w\times x|/|w|.
\]
The direction of \(V\) belongs to two caps of radius \(O(\gamma)\) about \(\pm x\).
Writing \(V/|V|=\pm x(1+O(\gamma^2))+v_\perp\), \(v_\perp\perp x,\ |v_\perp|\ll\gamma\), puts \(2w\cdot V\in R\) in two intervals of length \(O(re|w|(\gamma+d_x(w)))\); its conjugate has size \(O(r C|w^\bullet|)\). This gives \(O(1+2^l Ce^{4/3}B^{-1/3})\) values. For \(B\asymp e\) use any coordinate of \(2V\). Fixing \(a\) and one latitude restricts the numerator to an affine plane. Its fixed-norm count is \(N^{o(1)}\) by Appendix E, Lemma E5 (also 25D D0.3); the unit-balanced \(w\) has polynomial height since \(H(w)\ll\gamma^{-2/3}\). This gives (1).

[PROVED] Write \(s=t-j\). The multiplicities of a right and a left quotient in the layer are respectively
\[
 \ll N^{o(1)}(1+2^{3s/2}e),\qquad \ll1.                         \tag{2}
\]
Indeed the tree midpoint identity (24A Q1) puts the first lift for fixed right quotient in \(\mathcal G_s a_0^{-1}\) for a midpoint representative \(a_0\), up to signs. Thus it suffices to count elements of \(\mathcal G_s\) carrying a fixed source into a radius-\(e\) cap. Their unit quaternions are within \(O(e)\) of a real two-plane. Divide its core circle into intervals of width at most
\[
 b=c\min(1,2^{-3s/2}e^{-1}),\qquad e=o(b)
 \quad(s\le t/3+O(1)).
\]
For three lifts in one interval the wedge norm is \(O(be)\): wedge their projections to the plane and their perpendicular components. The all-projection term vanishes, each two-projection wedge is \(O(b)\), and every perpendicular component is \(O(e)\). For their fixed-norm numerators each triple minor has absolute field norm \(\ll2^{3s/2}be\), since both numerator radii are \(\asymp2^{s/4}\). Its coordinates belong to \(8^{-1}R\); choosing \(c\) sufficiently small forces every such minor to vanish. The numerators lie in a linear \(K\)-plane or a line, giving \(N^{o(1)}\) per interval by E5.

For a fixed left quotient the first lifts belong to \(a_1\mathcal G_{t-l}\). Their states lie in a rotate of \(D_{t-l}\). Distinct states in \(D_b\) are separated by \(\gg2^{-b}\): their coordinate numerators in \(R\) have denominator \((\sqrt2)^b\) and conjugate size \(O(2^{b/2})\). Since \(2^{t-l}e=o(1)\), the cap contains at most one such state, with at most eight signed lifts.

[PROVED] For \(0\le\delta\le1/300\), put
\[
 p=7/15-6\delta,\qquad
 P_*(x)=\#\left\{(q,v)\text{ retained in } P(x):
 \begin{array}{l}
     2^{k+j} B C^3>N^{p+4/5},\\
     2^{k+l} B^{5/3} C^3>N^{p+8/15}
 \end{array}\right\}.
\]
Then uniformly in \(x\),
\[
 0\le P(x)-P_*(x)\le N^{p+o(1)}.                                  \tag{3}
\]
Indeed there are \(O((1+t)^5)\) layers. For \(j\le11t/15+O(1)\) put \(v_0=j/t\in[2/3-O(1/t),11/15+O(1/t)]\). By (1)–(2) their exponents are at most
\[
 \max(v_0-2/3,2v_0-17/15)+\max(0,11/10-3v_0/2)
 \le 1/3+O(1/t).
\]
For \(j>11t/15\), the first bound of (2) is \(N^{o(1)}\). Since \(2^k B^2 C^2\ll N^{1/3}\), either failed inequality in the definition of \(P_*\) gives \(N^{p+o(1)}\) by (1)–(2).
In particular at \(p=67/150\),
\[
 (q,v)\text{ counted by }P_*(x)\ \Longrightarrow\quad j\ge79t/100-O(1),\qquad l\ge691t/900-O(1).
\]

[PROVED] Put \(\mathcal R_t=\{x:D_x(e)>N^{-21/100}\}\),
\(D_x(e)=\min_{0\ne w\in R^3}H(w)(e+d_x(w))\).
For \(67/150\le p\le7/15\), (3) gives
\[
 \sup_{x\in\mathcal R_t}U(x)\le N^{p+o(1)}
 \quad\Longleftrightarrow\quad
 \sup_{x\in\mathcal R_t}\left(P_*(x)-\frac{2MA_x-M^2}{m}\right)\le N^{p+o(1)} .       \tag{4}
\]
For \(p=7/15-6\delta\), either side of (4) implies
\[
 \sup_y\#(D_t\cap B(y,e))\le N^{2/5-3\delta+o(1)}.
\]
Indeed 25D D0.4 bounds \((A_x-M)^2\) by \(m(N^{p+o(1)}+N^{2/5+o(1)})\); off \(\mathcal R_t\), 24C C1 gives \(N^{39/100+o(1)}\). For \(\beta=5/2+d,\ J=N^{1/\beta},\ L=J^{d/4}\), covering a \(3/J\)-cap gives
\[
 C=\sup_y\#(D_t\cap B(y,3/J))\le J^{\beta(6/5-3\delta)-2+o(1)} .
\]
By commutation at distinct primes, the uncentered numerator of 24B L5 equals \(\langle B_{x,2/J},A^2 S_t B_{z,1/J}\rangle\). Each odd rotation sees at most \(O(C)\) fixed-source states and each overlap has area at most \(m_{1/J}\). The total rotation weight is \(b^2\), \(b\ll L^2\). Division by \(c_x b m_{1/J}\sqrt N\), \(c_x\asymp1\), gives
\[
 \sup_{x\in\mathcal R}a_t(x)\ll b C /\sqrt N\le J^{1-\beta/2+o(1)}
 \qquad\big((17/10-3\delta)d\le15\delta/2\big).
\]
In particular \(\mathrm{D0.6}\Rightarrow\mathrm{S2}_d\) for \(0<d\le5/338\).

[PROVED] Let \(\sigma\) be probability area. For any measurable choice of phase origins and \(p>1/15\),
\[
 \int_{S^2}U(x)_+\,d\sigma(x)\le N^{1/15+o(1)},\qquad
 \sigma\{U(x)>N^p\}\le N^{1/15-p+o(1)}.
\]
Indeed count all distinct signed pairs satisfying \(|q-v|\ll h\) and \(|\pi(q)-\pi(v)|\le2e\). For each right-quotient length \(2j\), the right bound of (1) applies using just these inequalities, \(k\le j\), \(C\le2\), with unrestricted midpoint multiplicity \(O(2^{t-j})\) by 24A Q1. Summation gives
\[
 N^{o(1)}\sum_{j\le t}2^{t-j}(2^jh^2+2^{2j}he^2)\le N^{13/15+o(1)} .
\]
Every pair is present on area at most \(e^2/4\), and \(M^2/m\ll N^{1/15}\).

[PROVED] For \(8\mid t\), the two pole measures in 25D D0.4a satisfy
\[
 \nu_{t,\lambda}(B(z,e))\ge\lambda,\qquad
 \lambda\in\{\sqrt N,\ 1+3a\sqrt N/(t+3)\},\qquad 0<a<1 .
\]
Since \(D_z(e)=e\), the ratio in 24C C1 satisfies
\[
 \lambda/(1+NeD_z(e))\gg_a N^{3/10}/(t+3).
\]

[OPEN] With the actual lifts above,
\[
 \sup_{x\in\mathcal R_t}\left(P_*(x)-\frac{2MA_x-M^2}{m}\right)\le N^{67/150+o(1)} .
\]
