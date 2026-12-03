[PROVED] \(\mathrm{(i)}\) Put \(r=N^{-3/8}\), \(h=4r\), and let \(\mathcal V=\{k\}\) for two rounds or \(\mathcal V=S^2\) for all rounds, where \(k\) is the third Pauli axis. Define
\[
 H_v=\{\exp(tv):t\in\mathbb R\}/\{\pm1\},\qquad
 P_v f(g)=\int_{H_v} f(gu)\,du,\qquad
 A_q^{\mathcal V}(n)=\sup_{v\in\mathcal V}\|P_v(I-P)D_{n,h}\|_{L^q(G)} ,
\]
with probability Haar measure \(du\). Write \(U_n^{\mathcal V}(r)=\sup_{(g,v)\in G\times\mathcal V}|\mathcal W_n\cap T_r(gH_v)|\). For \(1\le q\le\infty\),
\[
 \sup_{v\in S^2}\|P_vPD_{n,h}\|_\infty\le N^{o(1)},\qquad
 U_n^{\mathcal V}(r)
 \ll N^{1/4+3/(4q)}(A_q^{\mathcal V}(n)+N^{o(1)}).
 \tag{1}
\]
For \(0<\epsilon\le1/8\),
\[
 U_n^{\mathcal V}(r)\le N^{3/8-\epsilon+o(1)}
 \quad\Longleftrightarrow\quad
 A_\infty^{\mathcal V}(n)\le N^{1/8-\epsilon+o(1)} .
 \tag{2}
\]
In particular \(A_8^{\mathcal V}(n)\le N^{1/32-\epsilon+o(1)}\), \(0<\epsilon\le1/32\), suffices for every rate
\[
 0<\alpha<\frac{8(1+\epsilon)}3
 \tag{3}
\]
in the indicated rounds. The unconditional inclusions are \((0,171/67)\subseteq\mathfrak R_2\) and \((0,28/11)\subseteq\mathfrak R_{\rm all}\).

*Proof.* For a probability \(\nu\) and \(C=gH_v\), integrating the ball kernel along \(C\) gives
\[
 c h^{-2}\nu(T_{h/2}(C))\le P_v(\nu*K_h)(g)
 \le C_0 h^{-2}\nu(T_h(C)).
\]
Indeed the arc fraction in an \(h\)-ball is \(O(h)\) by chordal distance on a great circle. It is \(\gg h\) for a center within \(h/2\) of the circle by the triangle inequality. Division by \(m(B_h)\asymp h^3\) gives the bounds. Taking \(\nu=P\mu_n\), \(07\,(1)\) proves the first assertion.

Fix \(C_0'=g_0H_v\) maximizing the count for this \(v\). For \(g\in T_r(C_0')\) there is \(u_0\in H_v\) with \(d(g,g_0u_0)\le r\). By right invariance \(gH_v\) and \(C_0'\) have Hausdorff distance at most \(r\). Thus \(P_vD_{n,4r}(g)\gg |\mathcal W_n\cap T_r(C_0')|/(Mr^2)\) on a set of Haar measure \(\asymp r^2\). Here \(M=|\mathcal W_n|\asymp N\), and the tube volume is \(r^2(1-r^2/4)\) by checked G1, \(04\,(1)\). Integration in \(L^q\) and subtraction of \(P_vPD\) give (1).

Conversely \(P_vD_{n,4r}(g)\ll U_n^{\mathcal V}(4r)/(M r^2)\) for \(v\in\mathcal V\). Each \(4r\)-tube admits a bounded cover by \(r\)-tubes at the same \(v\). In fact under \(g\mapsto gvg^{-1}\) these are inverse images of spherical caps of radii \(4\arcsin(2r)\) and \(4\arcsin(r/2)\), respectively, so a separated net gives the cover. This and the first bound of (1) prove (2). For \(q=8\) the exponents in (1) give \(1/4+3/32+1/32=3/8\). At \(c=3/8,\ f=c-\epsilon\), the checked G1 depth split and truncated Gibbs criterion give the reciprocal exponent
\[
 \max\!\left(\frac{1+\epsilon}{c},\frac{3}{3c-\epsilon}\right)
 =\frac{8(1+\epsilon)}3\qquad(0\le\epsilon\le1/8).
\]
Left multiplication in the depth split preserves the source \(v\). The last unconditional inclusions are the given F3 and G1 bounds. \(\square\)

[PROVED] For either fixed-source control \(\widetilde A=2I,\rho_n\), let \(\nu_*\) be any probability normalization of a positive lift and \(C=H_k\). Along \(8\mid n\), at the \(h\) of (1),
\[
 \max\!\left(\|P_k((P\nu_*)*K_h)\|_\infty,\ 
             \|P_k(((I-P)\nu_*)*K_h)\|_\infty\right)
 \gg \frac{N^{1/4}}{n+3}.
\]
At \(h_0=N^{-1/3}\) and \(1\le p\le\infty\),
\[
 \|\nu_* *K_{h_0}\|_p
 \gg \frac{N^{1/6-2/(3p)}}{n+3}.
\]

*Proof.* S4be gives pole mass \(\gg\sqrt N/(n+3)\) before division by total mass \(\asymp N\). Thus \(\nu_*(C)\gg N^{-1/2}/(n+3)\). Use the circle kernel lower bound at \(g=1\) and the triangle inequality for the first estimate (the same lower bound with an absolute constant holds on \(T_{h/4}(C)\)). At scale \(h_0\) the smoothed pole mass is in \(T_{h_0}(C)\), of Haar measure \(\asymp h_0^2\). Apply Hölder there. \(\square\)

[OPEN] \(\mathrm{(ii)}\) For \(\mathcal V=\{k\}\), respectively \(S^2\), is
\[
 \limsup_{n\to\infty}\frac1n\log_2(1+A_\infty^{\mathcal V}(n))<\frac18\,?
\]
An \(L^8\) sufficient inequality is
\[
 \limsup_{n\to\infty}\frac1n\log_2(1+A_8^{\mathcal V}(n))<\frac1{32}.
\]

[PROVED] \(\mathrm{(iii)}\) Let \(1\le p\le\infty,\ b=1-1/p\), \(C\in\mathcal C\). For the unprojected isotropic Hölder bound
\[
 J_{p,n}(r,h)=M\,m(T_{r+h}(C))^b\|D_{n,h}\|_p,\qquad
 U_n^{S^2}(r)\le J_{p,n}(r,h),
\]
one has
\[
 \liminf_{\substack{n\to\infty\\4\mid n}}
 \ \inf_{\substack{0<r,h\le1/4\\1\le p\le\infty}}
 \left(\log_N J_{p,n}(r,h)-\frac1{4p}\right)
 \ \ge\ \frac38 .
 \tag{4}
\]
Thus no choice of \(r,h,p\) in this estimate yields \(f(c)<F_{3/8}(c)\) for the checked G1 rate criterion.

*Proof.* The \(h\)-balls about words in a tube lie in its \((r+h)\)-tube, giving the upper estimate for \(U\). Take \(a<1/4\) positive, \(\theta=N^{-a}\) and \(\zeta>0\). Uniformly in \(p\), support of Haar mass \(\le M m(B_h)\) gives \(\|D_{n,h}\|_p\ge (M m(B_h))^{-b}\), and mass one gives \(\|D_{n,h}\|_p\ge1\). Since \(m(T_{r+h}(C))\gg h^2\), for \(h\le\theta\) the support bound and \(06\,(2)\) give respectively
\[
 J_{p,n}\gg N^{1-b} h^{-b},\qquad
 J_{p,n}\gg_{a,\zeta} N^{1/2-a-\zeta}(h/\theta^2)^b .
\]
Their geometric mean has exponent \((3/2-a-b+2ab-\zeta)/2\), tending uniformly in \(b\) to \(3/8+1/(4p)\) as \(a\uparrow1/4,\ \zeta\downarrow0\). For \(h>\theta\), \(J_{p,n}\gg Nh^{2b}\ge N^{1-2ab}\), which is at least \(N^{3/8+1/(4p)}\). The constants from Hölder and the ball and tube comparisons are uniform for \(0\le b\le1\). Finally \(F_{3/8}(c)\le3/8\) throughout its domain. \(\square\)
