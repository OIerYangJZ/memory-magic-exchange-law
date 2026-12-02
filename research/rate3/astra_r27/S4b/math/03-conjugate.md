[PROVED] Let \(N=2^t\), \(e=N^{-2/5}\), \(m=\lceil N^{1/3}\rceil\), \(K=\mathbb Q(\sqrt2)\), \(R=\mathbb Z[\sqrt2]\), \(E=K(i)\), \(O=\mathbb Z[\zeta_8]\). Let \(\bullet\) send \(\sqrt2\) to \(-\sqrt2\) and fix \(i\). For signed lifts \(q,v\) of 25D D0.3 write
\[
 \bar qv=u+b\mathbf k+c\mathbf i+d\mathbf j,\qquad
 Z(q,v)=u+ib\in E,\qquad Z'=Z(q,v)^\bullet .
\]
For \(x=\pi(g)\) let \(\mathcal H_t(x)\) consist of all ordered pairs in the cap \(|\pi(q)-x|,|\pi(v)-x|\le e\) whose D0.3 phases \(s(q),s(v)\) lie in one of the \(m\) common intervals. For these pairs and all sufficiently large \(t\),
\[
 |Z|\le1,\quad |Z'|\le1,\quad Z Z'\ne0,\qquad
 Z=e^{i(s(v)-s(q))}+O(e^2),\qquad
 1-|Z'|^2=\tfrac14|\pi(q')-\pi(v')|^2 .
\]
For the angular principal-ideal characters \(\chi_h((z))=(z/|z|)^{8h}\) of 24A F2 and every \(h\in\mathbb Z\),
\[
 \chi_h((Z))=e^{8ih(s(v)-s(q))}+O(|h|e^2),\qquad
 \chi_h^\bullet((Z)):=\chi_h((Z^\bullet))=e^{8ih\arg Z'} .
\]

*Proof.* In \(\mathbb H=\mathbb C_{\mathbf k}\oplus\mathbf i\mathbb C_{\mathbf k}\), identify \(\mathbf k\) with \(i\). Write \(g^{-1}q=a_q+\mathbf i f_q\), \(g^{-1}v=a_v+\mathbf i f_v\). The axial projection of \(\bar qv\) is \(\bar a_q a_v+\bar f_q f_v\). The Hopf identity gives \(2|f_q|=|\pi(q)-x|\) and \(a_q=e^{is(q)}\sqrt{1-|f_q|^2}\), with the same identities for \(v\). Also \(\bar qv\) is the product of the two integral numerator quaternions, the first conjugated, divided by their common reduced norm \(n_t\). Its second embedding is \(\overline{q'}v'\). Applying the Hopf identity to each quotient gives \(1-|Z|^2=|\pi(q)-\pi(v)|^2/4\) and its primed analogue. In particular \(|Z|^2\ge1-e^2>0\), whence \(Z'\ne0\). The angular character on fractional principal ideals is well defined since \(O^\times=\mu_8(1+\sqrt2)^{\mathbb Z}\) (24A F2). For \(|z|=|w|=1\), \(|z^k-w^k|\le |k|\,|z-w|\). \(\square\)

[PROVED] For every real \(u_0\), uniformly in \(x\), the number of pairs in \(\mathcal H_t(x)\) with \(u=u_0\) is at most \(N^{2/5+o(1)}\).

*Proof.* For \(|u_0|\le1\) put \(\theta_0=\arccos u_0\). The first identity for \(Z\) gives \(\cos(s(v)-s(q))=u_0+O(e^2)\). For \(a,b\in[0,\pi]\),
\[
 |\cos a-\cos b|=2\sin((a+b)/2)\sin(|a-b|/2)
 \ge 2\sin^2(|a-b|/2)\ge 2|a-b|^2/\pi^2 .
\]
Thus \(s(v)-s(q)\) is within \(O(e)\) of \(\theta_0\) or \(-\theta_0\) modulo \(2\pi\). Subdivide each coarse interval into equal fine cells of length \(\asymp e\) as in 26Y, \(\mathtt{phase.md}\) (1), with occupancies \(a_F\). Each \(F\) then has \(O(1)\) possible partner cells \(F'\) in either coordinate. Since \(2a_F a_{F'}\le a_F^2+a_{F'}^2\), the pair count is \(O(\sum_F a_F^2)\le O(\sum_F a_F^4)\le N^{2/5+o(1)}\) by the checked fourth moment. For \(|u_0|>1\) the count vanishes. \(\square\)

[PROVED] For measurable \(D\subseteq\{z\in\mathbb C:|z|\le1\}\) put \(\ell_D(y)=|\{b'\in\mathbb R:y+ib'\in D\}|\) and \(P_D(x)=\#\{(q,v)\in\mathcal H_t(x): Z'\in D\}\), where \(|\cdot|\) on sets denotes Lebesgue measure in their ambient dimension. Suppose the real projection of \(D\), every vertical slice, and every positive superlevel set of \(\ell_D\) are unions of at most \(J\) intervals, allowing point intervals. Uniformly in \(D\) for fixed \(J\),
\[
 \sup_{x\in S^2}P_D(x)\ \ll_J\ N^{o(1)}\big(N^{2/5}+N^{13/15}|D|\big).
 \tag{1}
\]
In particular (1) holds for every convex \(D\) with an absolute implied constant.

*Proof.* Decompose by right-quotient tree length \(2j\le 2t\) and dyadic \(B\) with \(B/2<\max(e,|q-v|)\le B\). The decomposition in the first proof gives \(|q-v|\ll e+1/m\), hence \(e\le B\ll N^{-1/3}\). Write \(S=2^j\), \(r=(\sqrt2)^j\). By the fixed-norm numerator identity of 25D D0.3a, \(2r(u,b,c,d)\in R^4\). We have
\[
 1-u=|q-v|^2/2\ll B^2,\qquad c^2+d^2=1-|Z|^2\le e^2 .
\]
Distinct traces \(u_1,u_2\) in the layer have \(|u_1^\bullet-u_2^\bullet|\gg (SB^2)^{-1}\) by the nonzero integral norm of \(2r(u_1-u_2)\). At fixed \(u\), \(b^2=1-u^2+O(e^2)\). When \(B\) exceeds a sufficiently large fixed multiple of \(e\), \(\sqrt{1-u^2}\asymp B\), so \(b\) lies in two intervals of length \(O(e^2/B)\). For \(B\asymp e\), \(|b|\ll B\) suffices.

At \(y=u^\bullet\) in the real projection, \(b^\bullet\) lies in at most \(J\) intervals of total length \(\ell_D(y)\). Applying the integral norm spacing to \(2rb\) on each physical interval gives
\[
 \#\{b\}\ll J+(S e^2/B)\ell_D(y).
\]
For fixed \(u,b\), the norm equation for \(2r(c+id)\in O\) has right side \(4S(1-u^2-b^2)\). A nonzero solution generates an ideal dividing the right-side ideal, of norm \(N^{O(1)}\). There are \(N^{o(1)}\) such ideal divisors by the integer divisor bound and \([E:\mathbb Q]=4\). At fixed ideal the quotients of solutions are units of modulus one at both complex places, a finite set by lattice discreteness. A zero right side gives \(c=d=0\).

Each signed quotient occurs in \(O(N/S)\) ordered lift pairs. Indeed let \(\gamma\) be its projective class, let \(o\) be the base vertex, and write the ordered projective factors as \(g,g\gamma\). The two parity-ball conditions give \(g^{-1}o\in B_{\mathcal T}(o,t)\cap B_{\mathcal T}(\gamma o,t)\) with \(d_{\mathcal T}(o,\gamma o)=2j\) (24A Q1). For a vertex \(w\) the larger distance to those centres equals \(j+d_{\mathcal T}(w,w_0)\), with \(w_0\) their midpoint. The radius-\((t-j)\) ball has \(O(2^{t-j})\) vertices in the trivalent tree. The Clifford stabilizer and the two signs have bounded multiplicity.

Put \(T=N^{2/5}\), \(I=\operatorname{proj}_{\mathbb R}D\), and
\[
 f(y)=\mathbf1_I(y)\min\!\left(T,\frac NS\left[1+\frac {Se^2}B\ell_D(y)\right]\right).
\]
By the fixed-trace bound and the preceding counts the layer contributes at most \(O_J(N^{o(1)}\sum_y f(y))\), with \(y\) running over distinct conjugate traces. Each \(\{f>h\}\), \(h\ge0\), is a union of at most \(J\) intervals (for the zero slice-length threshold use \(\{\ell_D>0\}=\bigcup_{n\ge1}\{\ell_D>1/n\}\)). Spacing and integration give
\[
 \sum_y f(y)
 \ll_J \int_0^T(1+SB^2|\{f>h\}|)\,dh
 \ll_J T+SB^2\int f
 \ll_J N^{2/5}+NB^2+NSBe^2 |D|.
\]
Here \(|I|\le2\), \(NB^2\ll N^{1/3}\), and \(NSBe^2\ll N^{13/15}\). Sum over \(O((1+t)^2)\) layers. For convex \(D\), the real projection and the vertical slices are intervals, and the lengths of the slices are concave on the projection by convexity. Thus \(J=1\). \(\square\)

[PROVED] For every conjugate angular interval \(U\) of length \(w\le\pi\),
\[
 \sup_x\#\{(q,v)\in\mathcal H_t(x):\arg Z'\in U\}
 \ll N^{o(1)}(N^{2/5}+N^{13/15}w).
\]
For \(0\le d_0\le1\),
\[
 \sup_x\#\{(q,v)\in\mathcal H_t(x):|\pi(q')-\pi(v')|\le2d_0\}
 \ll N^{o(1)}(N^{2/5}+N^{13/15}d_0^2).
\]
In particular each count is at most \(N^{67/150+o(1)}\) for \(w\le N^{-21/50}\) and \(d_0\le N^{-21/100}\), respectively.

*Proof.* Intersect the unit disk with the cone of argument \(U\). The resulting convex sector has area \(w/2\), and the origin can be included since \(Z'\ne0\). For the second bound take \(D=\{a_0\le|z|\le1\}\), \(a_0=\sqrt{1-d_0^2}\). Its area is \(\pi d_0^2\), its vertical slices consist of at most two intervals, and their lengths
\[
 \ell_D(y)=2\sqrt{1-y^2}-2\sqrt{[a_0^2-y^2]_+}\qquad (|y|\le1)
\]
are monotone on each interval cut at \(-a_0,0,a_0\). Apply (1), the primed Hopf identity, and \(13/15-21/50=67/150\). \(\square\)
