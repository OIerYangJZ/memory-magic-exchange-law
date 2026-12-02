[PROVED] For S4a put \(a=a_0=8/5,\ \xi=1/100,\ \delta=\xi/100,\ b=a-\xi,\ B\asymp R^{-b}\). In the R1 frame the doubled differences \(z-z_0\) fit the scaled unit cube with maps
\[
 T_1=\mathrm{diag}((RB^2)^{-1},(RB)^{-1},(Re)^{-1},(Re)^{-1})O^{\mathsf T},
 \qquad T_2=R^{-1}I .
\]
The cube norm of each difference is \(O(1)\). For \(\mathfrak o^4\) the covolume is \(\asymp(R^8 B^3e^2)^{-1}\asymp R^{-3\xi}\), since \(8-5a=0\). In affine dimension four its \(K\)-minima satisfy \(\mu_4\ll1\) and by (L), (L′),
\[
 z=z_0+\sum c_i v_i,\quad d_0 c_i\in\mathfrak o,\quad
 \max_\sigma|c_i^\sigma|\ll\mu_i^{-1},\quad
 t_i=\log_R\mu_i^{-2},\quad
 t_1\ge\cdots\ge t_4\ge-o(1),\quad \sum t_i=3\xi+o(1).
\]
Affine dimension \(\le3\) gives a \(K\)-hyperplane directly, using the integral difference matrix.

[PROVED] In the invertible coordinates \(c\) the shell equation \(F(c)\) has positive definite quadratic part at each place, and the second equation \(G_0\) from R1 is independent of \(F\). If for one occurring \(c_4=s\) the polynomials are proportional, comparing the \(c_1^2\) coefficients gives a scalar \(\lambda\in K\) independent of \(s\). Polynomial division gives \(G_0-\lambda F=(c_4-s)A\ne0\) with \(A\) affine of degree \(\le1\). Hence all points lie in at most two \(K\)-hyperplanes, also if \(A\) is constant. Otherwise apply S4a (C) after clearing the bounded denominator, with \(T\ll1+\mu_1^{-1}\), and E5 with \(U=R^{o(1)}\) on planes in each slice. There are \(O(1+\mu_4^{-2})\) values of \(d_0s\) by H3. Since \(13/25<53/100\) and \(t_4\le3\xi/4+o(1)\),
\[
 \begin{aligned}
 \log_R |J|
 &\le t_4+\tfrac{53}{200}t_1+o(1)
 \le \tfrac{159}{200}\xi+\tfrac{41}{200}t_4+o(1)\\
 &\le \tfrac{759}{800}\xi+o(1)<\tfrac{19}{20}\xi+o(1).
 \end{aligned}
\]
Here \(t_1\le3\xi-3t_4+o(1)\) and \(19\xi/20-759\xi/800=\xi/800\).

[PROVED] Let \(a_F\) denote the signed occupancies of the supplied 26Y fine intervals, of width \(\asymp R^{-a}\), with \(\sum a_F^4\le R^{a+o(1)}\) uniformly. In each of \(O(R^b)\) coarse intervals take at most \(C\) real affine subspaces of dimension at most three. The cells \(a_F\ge R^\delta\) carry altogether at most \(R^{a-3\delta+o(1)}\) points. Among the remaining points, subsets \(Z\) per subspace of size \(<R^{\xi-\delta}\) cost at most \(O_C(R^{b+\xi-\delta})\). A remaining rich \(Z\) meets at least \(R^{s_0}\) fine cells, \(s_0=\xi-2\delta\), and spans a hyperplane by E5. Its affine span is defined over \(K\) by three independent differences. For its primitive dual-order normal \(n\), \(1\le h(n)=R^y\ll R^6\). Indeed the star of a triple wedge of doubled differences is nonzero integral with both lengths \(O(R^3)\). Twice this vector is a dual-order multiple of \(n\), with integral multiplier of nonzero integer norm. Put
\[
 r=R^{1-g},\qquad L=R^{1-a+\xi},\qquad S=R^{1-a}.
\]
Here \(S\le L\), \(L^2/(RS)=R^{-a+2\xi}=o(1)\), and the arc and entire transverse disc give the line approximation of (V). When \(L=o(r)\), the F3(a) size conditions \(X_S\le X_L<1-g,\ 2X_L-1\le X_S\) hold with \(X_L=1-a+\xi,\ X_S=1-a\) when the exponent gap is fixed. The radial identity in (V) also applies at comparable radii. F2 on the rich subset gives
\[
 R^{\xi-\delta}\ll R^{o(1)}\left(1+R(L^3S/(r R^y))^{1/3}\right),\qquad
 3(\xi-\delta)\le6-4a+3\xi+g-y+o(1),
\]
hence \(y\le g-2/5+3\delta+o(1)\). If \(r>R/2\), then \(g=O(1/\log R)\) and \(L=o(r)\), contradicting \(y\ge0\).

[PROVED] For \(r\le R/2\) orient \(\nu\) so \(c=\sqrt{R^2-r^2}\ge0\). Write \(\Delta=R|P_\Pi\nu|-c,\ d'=C(Re^2+er)\). F4(i),(iii) concern the entire tube and primitive \(n\), independently of the phase partition. Their offset range is \(-d'\le\Delta\le r^2/R\). If \(g\ge a\), the section diameter is \(O(S)\), and normalizing \(P_\Pi q\) is Lipschitz in the cap since \(|P_\Pi q|\ge\sqrt{1-e^2/4}\). Such a section meets \(O(1)\) fine intervals. Otherwise \(d'\asymp R^{1-a-g}\), \(k_0=(a-g)/2\). At \(\Delta\le C'd'\) take \(w_*=k_0\), and at \(\Delta>C'd'\) put \(D=\log_R\Delta,\ w_*=(1-2g-D)/2\). The F4(i) phase widths are respectively
\[
 O(\sqrt{d'/R})=O(R^{-a+k_0}),\qquad
 O(d'/\sqrt{R\Delta})=O(R^{-a+w_*})
\]
in at most two intervals. Indeed with \(A=R|P_\Pi\nu|\), \(\theta\) measured from \(P_\Pi\nu\), the section equation has transverse term \(O(Re(e+r/R))\) by the F5 body calculation and core radial error \(O(Re^2)\), giving \(|A\cos\theta-c|\le d'\). Thus \(A\asymp R,\ \cos\theta\ge1/2\), \(\Delta\ge-d'\) and \(\Delta\le R-c=r^2/(R+c)\le r^2/R\). At tangency \(A(1-\cos\theta)\le(C'+1)d'\). At crossing \(A(1-\cos\theta)\ge\Delta-d'\ge\Delta/2\), so \(|A\sin\theta|\gg\sqrt{R\Delta}\) on each of the two monotone arcs. These inequalities give the displayed widths. The offset range gives \(0\le w_*\le k_0+o(1)\). Thus the number of fine intervals is \(O(1+R^{w_*})\), forcing
\[
 w_*\ge s_0-o(1),\quad g\le a-2s_0+o(1),\qquad
 L/r=R^{g-a+\xi}\le R^{-\xi+4\delta+o(1)}=o(1).
\]
This validates the strict F3(a) size condition for every remaining rich subset and hence \(y\le g-2/5+3\delta+o(1)\) throughout.

[PROVED] Layer \(g,y,w_*\) with width \((\log R)^{-1/2}\), and keep tangencies separate. The bounded exponent ranges give \(R^{o(1)}\) layers. For fixed \(n\), the offset interval length is \(\ll R^{1-2g-2w_*+o(1)}\), including tangency since \(1-2g-2k_0=1-a-g\), using the upper endpoint of the range of lengths. For F4(iii), H3 applies to \(m_H\in\mathfrak o\) with first interval length \(|n|\,|I_\Delta|\) and conjugate diameter \(O(|n^\bullet|R)\). The signs cost a factor at most two. Thus the number of fine cells met per normal has exponent at most
\[
 W_*=w_*+[y+2-2g-2w_*]_+
 =\max(w_*,y+2-2g-w_*)
 \le a-g-\xi+5\delta+o(1).
\]
Indeed \(w_*\le k_0\le 2k_0-s_0+o(1)\), and the other term is at most \(g-2/5+3\delta+2-2g-s_0+o(1)\).

[PROVED] In a rich layer \(g\ge2/5-3\delta-o(1)>0,\ \gamma=g<a\), so the F5 body is available with upper height and lower class endpoints. In rank four the exponent of the count is at most
\[
 [4y-2g]_+\le[2g-8/5+12\delta]_++o(1)\le g+12\delta+o(1).
\]
In rank two put \(H_V=R^X\). Apply (G) to the rich subset in its assigned hyperplane with \(D\ll L\) and conjugate diameter \(O(R)\). Thus
\[
 R^{\xi-\delta}\le R^{o(1)}(1+R^{2-a+\xi+X-y}),\qquad
 2y-X\le y+2-a+\delta+o(1)\le g+4\delta+o(1).
\]
Here (G) uses the projected line of this subset. At the coarse size \(2a+3b=8-3\xi<8\) the E1 determinant condition for a whole phase box fails. The hyperplane required in (F), (V), (G) and the F5 body inclusion is the affine span of \(Z\). Rank zero contains no chosen normal. Multiplying the per-normal fine-cell bound by the counts gives at most \(R^{a-\xi+17\delta+o(1)}\) distinct fine cells meeting the rich subsets. Their retained occupancies are \(<R^\delta\). Even at a coarse boundary, each point belongs to one coarse interval. Consequently the sum of the union occupancies in S4a sections (1) is
\[
 \ll_C R^{a-3\delta+o(1)}+R^{a-\delta}
       +R^{a-\xi+18\delta+o(1)}
 \ll_C R^{a-\delta+o(1)},\qquad 19\delta=19\xi/100\le\xi.
\]

[PROVED] There are \(O(R^{a-\xi})\) coarse intervals. Those with the small-cardinality alternative in S4a coarse contribute \(R^{a-\xi/20+o(1)}\). The others are covered by at most two \(K\)-hyperplanes per interval. Applying the preceding estimate with \(C=2\) and using \(\delta=\xi/100<\xi/20\) gives
\[
 \sup_x A_x\le R^{a-\delta+o(1)}
 = N^{2/5-\eta_a+o(1)},\qquad \eta_a=\delta/4=1/40000 .
\]
