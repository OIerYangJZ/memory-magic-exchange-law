[PROVED] Put
\[
 a=\frac25,\qquad A_0=\frac34,\qquad b=\frac{1}{144000},\qquad
 \boxed{\displaystyle c=\frac{A_0-b+\sqrt{A_0^2+2A_0b-b^2}}2}<\frac34 .
\]
Let \(N=2^t\), \(e=N^{-a}\), \(0<\eta<1/20\) fixed, \(B=eN^\eta\). In every critical cap and every phase packet \(J\) of length \(O(B)\), there are \(O_\eta(1)\) affine hyperplanes \(\mathcal H_J\) such that the signed fixed-norm numerators satisfy, uniformly,
\[
 \#\left(J\setminus\bigcup_{H\in\mathcal H_J} H\right)
 \le N^{c\eta+o(1)}.                                                   \tag{1}
\]

*Proof.* Double the fixed-norm quaternion numerators of the parity ball into \(A^4\), \(A=\mathbb Z[\sqrt2]\). Their two radii \(R_1,R_2\asymp N^{1/4}\) obey one equation over \(K=\mathbb Q(\sqrt2)\), \(w\cdot w=4n_t\). A packet of affine rank at most three needs one hyperplane. Otherwise choose \(d\) fixed with \(\eta<(d-1)/(20(d+2))\). The checked S4ga auxiliary-polynomial and coordinate lemmas with \(\xi=4\eta\) give a proper degree-\(\le d\) cut of the shell and integral coordinates
\[
 z=U(w-w_0),\quad U\in M_4(A),\quad |z_i^\sigma|\le H_i,\quad
 H_1\ge\cdots\ge H_4\ge1,\quad t_i=2\log_N H_i,\quad \prod H_i^2\ll N^{3\eta}.
\]
In the notation of \(\mathrm{infinity.md}\), the construction by short dual forms gives \(\|D_H^{-1}U^\sigma W_\sigma\|\ll1\): its rows have bounded Euclidean length after division by their respective width bounds. At the first place the axes are the core tangent, the two transverse axes, and the core radius. The transformed sphere at infinity has matrix proportional to \((\operatorname{adj}U)^T(\operatorname{adj}U)\). Every two-plane contains \(N^{o(1)}\) points by E5.

By the checked S4ga divisor decomposition, the linear factors give \(O_d(1)\) real hyperplanes. Each remaining component either contributes points on curves of bounded total degree, or is a geometrically integral complete intersection of the shell with an equation of degree \(j\ge2\), both equations of both-place coefficient height \(N^{O_d(1)}\), of degree \(m=2j\). Indeed a prime factor of the auxiliary form in the factorial homogeneous coordinate ring of the shell is interpolated in its degree modulo the shell equation. An additional independent kernel vector cuts the component properly; a one-dimensional kernel supplies the equation over \(K\) by bounded-size integral minors. The curve contribution is \(N^{t_2/4+o(1)}\le N^{3\eta/8+o(1)}\) by \(\mathrm{determinant.md}\). For \(m\ge6\), (1) of \(\mathrm{surfaces.md}\) gives exponent at most \(24\eta/(11\sqrt6+8)+o(1)\).

Consider \(m=4\); write \(u=t_2,v=t_3,s=t_4,T=\sum_i t_i\). If \(T\le(3-1/10)\eta\) or \(t_1-s\ge\eta/10\), the exponent is at most \((3/4-1/4800)\eta+o(1)\) by (2) of \(\mathrm{surfaces.md}\). Otherwise put \(x=t_1/\eta\); then
\[
 .725 <x\le .825+o(1),\qquad H_1/H_4\le N^{\eta/20},\qquad H_1\le N^{\eta/2},\qquad s>u/4 .
\]
The projection theorem of \(\mathrm{infinity.md}\) gives a bounded integral birational projection with primitive quartic image equation \(f\) and
\[
 \prod_\sigma\max_{|\alpha|=4}|f_\alpha^\sigma|
 \ \ge\ h(f_4)>N^{\eta/18000}.
\]
The first inequality uses integral content of the top coefficients. The full equation can be taken of polynomial height: eliminate the missing coordinate by the resultant of the two quadrics. Their quadratic restrictions along the projection direction include the nonzero constant leading coefficient of the definite form. The resultant is nonzero by generic finiteness onto a proper image, has degree at most four by homogenization, and vanishes on the quartic image. It is therefore proportional to its equation. Its bounded-size minors have polynomial height, and removing its content and balancing by a unit preserve polynomial height.

Apply (3) of \(\mathrm{surfaces.md}\) with box radius \(O(H_1)\). Dividing the resulting exponent by \(\eta\) gives at most
\[
 \max\{0,x/4,x-b,3x/4-b/2\}+o(1)=x-b+o(1).
\]
Independently the weighted two-parameter determinant there gives exponent \(\sqrt{us}+o(1)\) when \(s>u/4\), including the infinity-conic case by \(s\le\sqrt{us}\). Since \(2s\le3\eta-t_1-u+o(1)\),
\[
 \frac{us}{\eta^2}
 \le\frac{(u/\eta)(3-x-u/\eta)}2+o(1)\le x(3/2-x)+o(1).
\]
The last quadratic is increasing in \(u/\eta\) on \([0,x]\) for \(x\le1\). Thus the normalized exponent is at most \(\min(x-b,\sqrt{x(3/2-x)})+o(1)\). For \(x\le A_0\) use \(x-b\le A_0-b\). Above \(A_0\) the first function increases and the second decreases. Their intersection satisfies \(x=c+b\), \(c^2+(c+b-A_0)^2=A_0^2\), giving the stated maximum. In particular \(A_0-1/4800<A_0-b<c<A_0\), and \(24/(11\sqrt6+8)<A_0-b\). Summing the bounded number of components proves (1). \(\square\)

[PROVED] For \(C_t(r)=\sup_{x\in S^2}\#(D_t\cap B(x,r))\) and the two-round rate set \(\mathfrak R_2\),
\[
 \boxed{\tau=\frac{1-c}{20}=\frac1{80}+\frac{b^2}{20(A_0+b+\sqrt{A_0^2+2A_0b-b^2})}>\frac1{80}},\qquad
 C_t(N^{-2/5})\le N^{2/5-\tau+o(1)},\qquad
 (0,5/2+5\tau/2)\subseteq\mathfrak R_2 .
 \tag{2}
\]
For every fixed \(\tau'<\tau\), \(C_t(N^{-2/5})\le N^{2/5-\tau'}\) for all sufficiently large \(t\). In particular the literal bound holds with \(\tau'=1/80+1/625000000000\), since \(20(2A_0+2b)144000^2<625000000000\).

*Proof.* The cap lifts split into \(O(N^{a-\eta})\) packets of comparable lengths. By (1) their mass outside the chosen hyperplanes is \(\le N^{a-(1-c)\eta+o(1)}\); by \(\mathrm{sections.md}\) the total on those hyperplanes is \(\le N^{a-\eta/3+o(1)}\). Since \(c>2/3\), the former exponent bounds the sum. Each state has eight signed lifts. First take the limsup in \(t\), then \(\eta\uparrow1/20\). This proves the cap inequality. Rationalizing \(A_0-c\) gives the displayed increment. The checked two-round Gibbs implication from a critical cap exponent gives all rates strictly below \(5/2+5\tau/2\); equivalently use it at each \(\tau'<\tau\) and take the union. \(\square\)

[PROVED] For \(8\mid t\), the controls \(\widetilde A=2I,\rho_t\) obey
\[
 C_t^{*}(N^{-2/5})\ge N^{1/2-o(1)},\qquad
 \sum_F (a_F^*)^4\ge N^{4/5-o(1)} .
\]
The shell arithmetic used in (1) includes the primitive complementary-minor divisibility \(a^{\binom{D-1}{3}}\mid\Delta\) on a projected quartic with integral leading coefficient \(a\), and the bounded integer \(1\le|\mathrm N\det U|\ll1\) in the two-place width coordinates. The \(\lfloor N^{31/80}\rfloor\) equally spaced unit masses have no realization as distinct signed \(D_t\) lifts in a single critical cap for all sufficiently large \(t\). With empty assigned hyperplane lists they violate (1) for each fixed \(1/(80(1-c))<\eta<1/20\).

*Proof.* The checked control pole masses are respectively \(\sqrt N\) and \(1+3d\sqrt N/(t+3)\), \(0<d<1\). Hölder over \(O(N^{2/5})\) fine cells proves the second inequality. The divisibility and determinant norm bounds are proved in \(\mathrm{surfaces.md}\) and \(\mathrm{infinity.md}\). A critical cap has at most \(8N^{2/5-\tau+o(1)}=o(N^{31/80})\) signed lifts by (2). For the phase model choose any \(1/(80(1-c))<\eta<1/20\). A packet of length \(\asymp eN^\eta\) then has \(\asymp N^{\eta-1/80}\) masses, with \(\eta-1/80>c\eta\). \(\square\)
