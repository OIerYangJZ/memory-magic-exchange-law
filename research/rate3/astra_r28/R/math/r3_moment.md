[PROVED] For S4a moment put \(a=8/5,\ v=(\log R)^{-1/2}\), with the 26Y boxes of normalized angular width \(\asymp R^{-a-v}\) and transverse side \(\asymp R^{-a-2v}\). A fine interval \(F\) has \(O(R^{5v})\) boxes, the total is \(O(R^{a+5v})\). E1 has \(2(a+2v)+3(a+v)=8+7v\), \(a+(a+2v)=2(a+v)\), \(a+2v\ge\max(a,a+v)\). Its norm bound \(O(R^{-7v})=o(1)\) is uniform also for this moving \(v\). Thus the affine rank of a box is at most three. Let \(b_B=R^{\tau+o(1)}\) on a layer of limiting occupancy exponent \(\tau\). Positive \(\tau\) forces affine rank three by E5. For \(g\ge2\), the section diameter is \(O(R^{-1})\), so H3 on each doubled coordinate with conjugate diameter \(O(R)\) gives \(O(1)\) points. Hence \(0\le g\le2,\ 0\le y\le6+o(1)\) suffice, with \(h(n)=R^y\). The number of layers of width \(v\) is \(R^{o(1)}\), since also \(b_B\le N^{O(1)}\). By boundedness, maximizing layers have a subsequence with convergent exponents. Take limits along such a subsequence. Width \(O(v)\) and absolute constants then give \(o(1)\) in the original exponents.

[PROVED] With \(\tau>0,\ r=R^{1-g}\), box diameter \(O(R^{1-a})\), (V) and (F) give \(\tau\le u\), where
\[
 3u=\begin{cases}g-2/5-y&g\le a,\\6-3g-y&g\ge a.\end{cases}
\]
For \(g<a\) the F3(a) isotropic lengths have \(X_L=X_S=1-a<1-g\), \(2X_L-1\le X_S\). Equivalently the tetrahedral bound is \(O(R^{4(1-a)}/r)\). At \(g=a\) the diameter and tangent-plane bounds agree, and for \(g\ge a\) the whole section gives \(O(r^3)\). The unit additive term in F2 is absorbed because \(\tau>0\).

[PROVED] For \(g\le a\), \(\tau>0\) implies \(g>2/5\), so \(r\le R/2\) for large \(R\). Use F4(i),(iii) in the full tube as in R3 S4a, \(w=(1-2g-\log_R\Delta)/2\) or \(w=k_0=(a-g)/2\) at tangency. Each offset meets at most \(O(R^{w+5v+o(1)})\) boxes by dividing its phase length by \(R^{-a-v}\) and using \(O(R^{4v})\) transverse squares. Summing the layered offset counts gives the exponent
\[
 W=\max_{0\le w\le k_0}\max(w,y+2-2g-w)
   =\max(k_0,a-g-3u)=a-g-\min(k_0,3u).
\]
For \(g\ge a\), all offsets have \(|\Delta|\ll R^{1-2a}\), so F4(iii) gives exponent \([y+2-2a]_+=0\), since \(y=6-3g-3u\le 6-3a=2a-2\). Each section diameter is \(O(R^{1-a})\) and the phase is Lipschitz on the tube, so the section meets \(R^{o(1)}\) boxes. Here \(W=0\). These bounds include \(g\to a\) from either side by the layer errors.

[PROVED] Write \(\gamma=\min(g,a)\), \(H_V=R^X\), \(p\in[4,12]\). The nonempty rank-four and rank-two spans have nonnegative limiting volume-ratio exponents \(4y-2\gamma,\ 2y-X\) by the independent tuple in the F5 body. Thus \(0\le X\le2y\) in rank two, so \(X\) also has a convergent subsequence. In rank two (G), with first diameter \(O(R^{1-\max(a,g)})\) and second diameter \(O(R)\), gives
\[
 \tau\le 2-\max(a,g)+X-y.
\]
For \(E_p\) the upper exponent of the layer sum of \(b_B^p\), substitution gives all four entries
\[
 \begin{array}{c|c|c}
 &d=2:\ E_p=2y-X+W+p\tau
 &d=4:\ E_p=4y-2\gamma+W+p\tau\\ \hline
 g\le a&
 \le a+(p-4)\tau-3(u-\tau)-\min((a-g)/2,3u)&
 \le g-(12-p)u\\
 g\ge a&
 \le a+(p-4)\tau-3(u-\tau)-4(g-a)&
 \le a-12(g-a)-(12-p)u
 \end{array}
\]
Indeed \(2y-X\le g-3u-\tau\) below \(a\), and \(\le8-4g-3u-\tau\) above. In rank four \(4y-2g=2g-a-12u\) below \(a\), so \(W\le a-g\) suffices. Above it \(4y-2a=a-12(g-a)-12u\). At \(p=4\) all entries are \(\le a\). The equality face of these inequalities for \(\tau>0\) requires \(d=2,\ g=a,\ u=\tau,\ y=6/5-3\tau,\ X=4/5-2\tau\). Conversely the parameters on it yield \(W=0,\ 2y-X=a-4\tau\) for \(0<\tau\le2/5\). The upper restriction follows from \(X\ge0\). Equality of actual counts would require \(R^{a-4\tau+o(1)}\) normal directions because boxes per direction are \(R^{o(1)}\). On \(D_x(e)>N^{-21/100}\), (H) requires \(X\ge\gamma-21/25\), so on this face \(X\ge19/25\) and \(\tau\le1/50\).

[PROVED] Set \(p=4+\epsilon,\ \epsilon=1/10\). For \(\tau>0\) the rank-four entries are strictly below \(a\). If a rank-two upper exponent is \(\ge a\), the table forces
\[
 u\le(1+\epsilon/3)\tau,\qquad (a-g)_+\le2\epsilon\tau,\qquad
 (g-a)_+\le\epsilon\tau/4
\]
because \(3u>\epsilon\tau\). On \(D_x(e)>N^{-21/100}\) insert \(X\ge\gamma-21/25\) into \(2y-X+W+p\tau\). For \(g\le a\) the bound is \(a+1/25-6u+p\tau\), and for \(g\ge a\) it is \(a+1/25-6(g-a)-6u+p\tau\). Thus
\[
 \tau\le\frac{1}{25(6-p)}=\frac2{95},\qquad
 y\ge\frac65-\frac{33}{10}\tau\ge\frac{537}{475}>\frac{113}{100}.
\]
The lower bound uses \(g\ge a-2\epsilon\tau\) below \(a\), \(3g\le3a+3\epsilon\tau/4\) above, and \(3u\le(3+\epsilon)\tau\). In particular
\[
 S=3(2-\max(a,g))-y=3u+(a-g)_+\le(3+3\epsilon)\tau.
\]

[PROVED] In such a box choose \(z_0=2w_0\), and let \(n_0\in\mathfrak o^4\) be a coordinate-primitive normal. If \(b\) is the coordinate gcd of the dual-order primitive \(n\), then \(2n/b\in2\mathfrak o^4\subset\mathcal O^*\), so \(2/b\in\mathfrak o\). Hence \(h(n_0)\asymp h(n)\). The module \(M=n_0^\perp\cap\mathfrak o^4\) is a direct summand since pairing with \(n_0\) is onto \(\mathfrak o\). Completing a basis of \(M\) by a vector pairing to one gives the primitive three-wedge \(\star n_0\) up to a unit. Scale the two spans of \(M\) by \(1/L_1,1/L_2\) with \(L_1\asymp R^{1-\max(a,g)}, L_2\asymp R\) (allow \(R^{o(1)}\) in layer exponents). The scaled differences are bounded, and
\[
 \operatorname{covol}(TM)=(\sqrt8)^3h(n_0)(L_1L_2)^{-3}=R^{-S+o(1)}.
\]
By (L),(L′) choose \(v_1,v_2,v_3\in M\), successive cube minima \(\mu_i\), and bounded \(d_0\) with \(d_0(z-z_0)=\sum s_i v_i,\ s_i\in\mathfrak o,\ |\sigma s_i|\ll\mu_i^{-1}\). For \(m=z-z_0\), \(\det_M(v_1,v_2,m)\in\mathfrak o\) in a basis of \(M\). Its two interval lengths have product \(\ll (L_1L_2)^3\mu_1^2\mu_2^2/h(n_0)\ll\mu_3^{-2}\) by the wedge formula. Each fibre lies in a two-plane. Hence H3 and E5 give
\[
 R^{\tau+o(1)}\ll R^{o(1)}(1+\mu_3^{-2}),\quad
 \mu_1^{-2}\ll R^{S-2\tau+o(1)},\quad
 \max_{i,\sigma}|\sigma s_i|\le T=R^{(1+3\epsilon)\tau/2+o(1)}.
\]
The middle inequality uses \(\mu_2^{-2}\ge\mu_3^{-2}\) and \(\prod\mu_i^{-2}=R^{S+o(1)}\).

[PROVED] Put \(B_{ij}=\langle v_i,v_j\rangle\) and
\[
 f(s)=|d_0 z_0+\textstyle\sum s_i v_i|^2-4d_0^2n_t
\]
with the squared bilinear norm. Modulo any prime, the direct summand reduces to a three-dimensional subspace in a nondegenerate four-dimensional bilinear space. It cannot be contained in its one-dimensional orthogonal complement, also in characteristic two. Thus the pairings on \(M\) generate the unit ideal. For a bounded nonzero integer \(d_1\) killing \(M/\sum\mathfrak o v_i\), the Gram entries therefore generate an ideal containing \(d_1^2\mathfrak o\), so the coefficients of \(f\) generate an ideal containing \(2d_1^2\mathfrak o\). The \(v_i\)-wedge is an integral nonzero multiple of a primitive wedge. Thus
\[
 |\mathrm N\det B|=h(v_1\wedge v_2\wedge v_3)^2\ge h(n_0)^2,\qquad
 \prod_{\sigma}\|\sigma f\|_{\mathrm{coeff},\infty}\gg R^{2y/3+o(1)}
\]
by expanding the two \(3\times3\) Gram determinants. Nine independent evaluation rows among the ten degree-\(\le2\) monomials would have integral signed minors equal to the coefficient vector of \(k f\), \(k\in K^\times\). Each minor has size \(O((1+T)^{18})\) at either place. Then \(2d_1^2k\in\mathfrak o\) implies \(|\mathrm Nk|\gg1\), giving
\[
 \frac{2y}{3}\le18(1+3\epsilon)\tau
 \le18\cdot\frac{13}{10}\cdot\frac2{95}
 =\frac{234}{475}<\frac12<\frac{2y}{3}.
\]
Thus the row rank is at most eight. Take a second kernel polynomial \(j\notin K\cdot f\). In S4a (C) use \(F(s,t')=f(s)+(t')^2,\ G(s,t')=j(s),\ t'=0\). The quadratic part of \(F\) is positive definite at both embeddings. Every plane maps injectively to a plane of doubled shell points and then to a plane of original numerators. This gives
\[
 R^{\tau+o(1)}\ll R^{o(1)}+(1+T)^{13/25}
 \le R^{(169/500)\tau+o(1)},
\]
a contradiction for \(\tau>0\).

[PROVED] Layers with limiting \(\tau=0\) have total \(p\)-moment at most \(R^{a+o(1)}\) by the box count. The positive-\(\tau\) calculation excludes a nonempty maximizing layer with limiting exponent \(>a\). Since each \(F\) has \(R^{o(1)}\) boxes, \(a_F^p\le R^{o(1)}\sum_{B\subset F} b_B^p\). Consequently
\[
 \sup_{D_x(e)>N^{-21/100}}\sum_F a_F^{41/10}\le R^{a+o(1)}.
\]
For any such layer of limiting \(\tau>0\), its fourth moment is at most \(R^{a-\tau/10+o(1)}\), by removing the factor \(b_B^{1/10}\).
