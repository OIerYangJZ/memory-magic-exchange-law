[PROVED] For \(\mathcal V=\{z\}\) or \(S^2\) and \(0<c<1/2\), put
\[
 A_t(\mathcal V,r)=\sup_{v\in\mathcal V}L_t(v,r),\qquad
 J_t(\mathcal V,r)=\max_{|p|=t}\ \sup_{v\in\mathcal V}
 \#\{b\in\mathcal W_{2t}:d_2(bv,v)\le r,\ [o,bo]\ni p\}.
\]
Here \(z\) is the pole, \(o\) the root of the word tree, and \(d_2\) chordal distance. With \(r_t=2^{-ct}\),
\[
 \begin{aligned}
 J_t(\mathcal V,r)&\le A_t(\mathcal V,r)\ll\sum_{s=0}^t J_s(\mathcal V,r),\\
 \limsup_t t^{-1}\log_2\max(1,J_t(\mathcal V,r_t))
 &=\limsup_t t^{-1}\log_2 A_t(\mathcal V,r_t)\\
 &=\limsup_t t^{-1}\log_2
 \left(1+\sup_{v\in\mathcal V,x\in S^2}
  [P_{\lfloor t/2\rfloor,\lceil t/2\rceil}(E)-
     2P_{\lfloor t/2\rfloor-1,\lceil t/2\rceil-1}(E)]\right),
 \quad E=\{g:d_2(gv,x)\le r_t\}.
 \end{aligned}                                                       \tag{1}
\]
For \(\mathcal V=\{z\}\) the same exponent equals
\(\limsup_t t^{-1}\log_2\sup_x\#(D_t\cap B(x,r_t))\).

*Proof.* Use (4) of \(05\_\mathrm{sectors}\). The \(s=t\) summand is exactly the midpoint count. For \(s<t\) every \(b\) counted passes through the depth-\(s\) ancestor of \(p\), giving an upper bound \(J_s(\mathcal V,r)\) at aperture \(r\). First cover each radius-\(r\) cap by \(O(1)\) caps of radius \(r/2\), so recentering at a word in each occupied cap costs at most aperture \(r\). The cover follows by disjoint \(r/4\)-cap packing and the area formula \(\sigma(B(x,h))=h^2/4\) for \(h\le2\). Since \(r_t\le r_s\) for \(s\le t\), the two bounds give the first exponent equality. Identity (1) of \(05\_\mathrm{sectors}\) evaluates the signed difference as the parity sum, with constant weight \(1/24\) per word. The depth-\(t\) count is bounded above by the parity sum times \(24\). In the reverse direction sum the bounds at \(r_s\) for the earlier shells. In the checked parity-ball parametrization used in S4al there are four projective lifts per state of \(D_t\). \(\square\)

[PROVED] Let \(\mathfrak R_2,\mathfrak R_{\rm all}\) be the sets of exchange rates in the checked Gibbs reduction. For \(a=2/5\), let \(g=\frac{31}{80}\) for \(\mathcal V=\{z\}\), \(g=\frac{799}{2000}\) for \(\mathcal V=S^2\). One has, for fixed \(D>0,\ 0<c\le a\),
\[
 A_t(\mathcal V,D2^{-ct})\le 2^{[1-(1-g)c/a]t+o(t)} .
 \tag{2}
\]
In particular the bounds at \(c=3/8\) and the corresponding unrestricted rate lower bounds are
\[
 \begin{array}{c|c|c}
 \mathcal V&\displaystyle\limsup_t t^{-1}\log_2 A_t(\mathcal V,2^{-3t/8})
 &\text{rates}\\ \hline
 \{z\}&\le109/256 &(0,81/32)\subseteq\mathfrak R_2\\
 S^2&\le2797/6400 &(0,2001/800)\subseteq\mathfrak R_{\rm all}.
 \end{array}
 \tag{3}
\]
For the restricted Gibbs alphabets with successful cost-\(t\) words in a tube about one arithmetic \(A H B\) of frame cost \(h\le\lambda t+O(1)\), one obtains every rate
\[
 0<\alpha<\frac{3}{1+\lambda}\qquad(0\le\lambda<1/8).
 \tag{4}
\]
More generally, if the cost-\(t\) core plane \(\Pi\) admits a \(K\)-plane \(V\) with \(H_V\ll 2^{\eta t}\), \(\|P_\Pi-P_{V_1}\|_{\rm op}\ll 2^{-dt}\), one obtains every rate
\[
 0<\alpha<
 \left[\max\left(\frac{1+\eta}{3},\frac{1+\eta-d}{2}\right)\right]^{-1}
 \quad\left(0\le\eta<\frac18,\ d>\frac14+\eta\right).
 \tag{5}
\]

*Proof.* At \(a=2/5\) the first cap estimate is the checked S4al bound, with the bounded multiplicity of \(01\_\mathrm{tree}\), (3). For the second, the checked S4be estimate is \(R^{8/5-1/500+o(1)}\) at every fixed multiple of \(R^{-8/5}\), \(R\asymp 2^{t/4}\), uniformly over all great circles. The inverse image of a cap \(B(x,r)\) under \(w\mapsto wv\) is a tube about \(C_{v,x}\) of radius comparable to \(r\), by the shortest rotation formula in \(05\_\mathrm{sectors}\). Thus its exponent is \((8/5-1/500)/4=799/2000\). At depth \(t\) prescribe the first \(t-j\) reduced axes, \(j=\lfloor ct/a\rfloor\). This gives \(O(2^{t-j})\) left translates of subsets of \(\mathcal W_j\). Pulling back a cap preserves its radius and the source \(v\). Apply the depth-\(j\) estimate and use boundedly many caps for the constant \(D\). This gives (2).

For \(0\le g\le a\), put \(\alpha_* =1+(1-g)/a\). Then \(1/\alpha_*\le a,\ 1-(1-g)/(a\alpha_*)=1/\alpha_*\) if \(a\alpha_*=a+1-g\ge1\). Thus (2) gives counts \(\le2^{t/\alpha_*+o(t)}\) at aperture \(2^{-t/\alpha_*}\). In (4) put \(s=(1+\lambda)/3\) and use \(04\_\mathrm{height}\), (1), giving \(1+\lambda-2s=s\). In (5) put \(s=\max((1+\eta)/3,(1+\eta-d)/2)\in[1/3,3/8)\) and use \(04\_\mathrm{height}\), (2), giving \(\max(1+\eta-2s,1+\eta-d-s)\le s\).

In each case let \(s\) denote the resulting diagonal exponent. At aperture \(2^{-L}\), for \(\alpha<1/s\) and \(t\le t_*=\lceil\alpha\log_2 K_0\rceil\), where \(K_0\) is the grid alphabet size, \(\log_2 K_0\le L+O(1)\) implies \(2^{-L}\ll 2^{-st}\). The preceding counts bound the cost partition function by
\[
 O(1)+\sum_{t\ge1}2^{-(1/\alpha-s)t+o(t)}<\infty .
\]
For \(t>t_*\), the alphabet entropy is at most \(\log_2 K_0\le t/\alpha\). The checked Gibbs lemma and its success-event reduction in \(\mathrm{thm{:}rate52}\) give (3)–(5), with the restriction on successful alphabets in (4)–(5). \(\square\)

[PROVED] For \(5/16<c\le3/8\) and \(0\le f<3/8\), the midpoint inequality \(J_t(\mathcal V,2^{-ct})\le 2^{ft+o(t)}\) gives every corresponding rate
\[
 0<\alpha<\min\left\{\frac1f,\,1+\frac{1-f}{c}\right\},\qquad 1/0=+\infty .
 \tag{6}
\]
In particular \(c=3/8,\ f=3/8-\epsilon\), \(0<\epsilon\le1/8\), gives every \(\alpha<\frac83(1+\epsilon)\).

*Proof.* Equation (1) transfers the bound to all cap centers and finite spherical covers allow every fixed aperture multiple. For \(f\le c\) apply the prefix split and Gibbs calculation of (2) with \((a,g)=(c,f)\). For \(f>c\), nesting immediately gives the bound \(2^{ft+o(t)}\) at aperture \(2^{-ft}\). \(\square\)

[OPEN] For \(\mathcal V=\{z\}\), and for \(\mathcal V=S^2\), determine whether
\[
 \exists\,c\in(5/16,3/8],\ \epsilon>0:\qquad
 \sup_{|p|=t,\ v\in\mathcal V}
 \#\{b\in\mathcal W_{2t}:[o,bo]\ni p,\ |bv-v|\le2^{-ct}\}
 \le 2^{(3/8-\epsilon)t}\quad(t\gg1).
 \tag{7}
\]
At \(c=3/8,\ v=z\), in the sum of \(05\_\mathrm{sectors}\), (4), the remaining ranges for \(0<\delta<3/256\) are
\[
 (243/256-\delta)t<s\le t,\qquad (p|bo)_o=s,\qquad
 b\in\mathcal W_{2s},\quad |bz-z|\le 2^{1-3t/8}.
\]

[PROVED] At \(c=3/8\) a positive balanced product majorant using all pairs has exponent at least \(1/2\) on the genuine words. The exact cardinalities, the frame and plane height inequalities (1)–(2) of \(04\_\mathrm{height}\), the exact-circle bound \(4\), the width-\(b_0 2^{-3t/2}\) bound \(4\), and
\[
 \sup_{\pi\ {\rm unitary}}
 \left\|\sum_{a\in S_t}\pi(a)-\sum_{a\in\mathcal W_t}\pi(a)\right\|_{\rm op}
 \ll 2^{3t/8}
\]
as simultaneous inequalities on finite cost alphabets \(S_t\), do not imply a uniform tube saving over \(3/8\) at any \(5/16<c\le3/8\). Every Ramanujan-order operator norm estimate \(O((t+1)2^{t/2})\) on \(\mathcal W_t\) transfers to these alphabets.

*Proof.* Apply (2) of \(02\_\mathrm{products}\) and take the grid replacement of \(04\_\mathrm{height}\), (9). The operator estimate transfers by the triangle inequality. The perturbed sets have \(\gg2^{3t/8}\) elements in \(T_{2^{-3t/8}}(g_0H)\), contained in each \(T_{2^{-ct}}(g_0H)\) in the given range. Their distinct shifted grid labels have entropy \((3/8)t+O(1)\) at cost \(t\). \(\square\)
