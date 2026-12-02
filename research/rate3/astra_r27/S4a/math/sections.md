[PROVED] Let \(R=\sqrt{\sigma_1(n_t)}\asymp N^{1/4}\), \(a=8/5\), \(\xi=1/100\), \(c=1/100\), \(\delta=c\xi\), \(b=a-\xi\). Put \(\mathscr W_x=R\mathscr S_x\), \(s(w)=s(w/R)\) for the D0.3 phases. Let \(F\) be the phase intervals of length \(\asymp R^{-a}\) in 26Y, and let \(B\) partition the circle into intervals of length \(\asymp R^{-b}\). For each \(B\) let \(\mathcal H_B\) consist of at most \(C\) affine subspaces of \(\mathbb R^4\) of dimension at most three. Uniformly in \(x\), the partition \((B)\) and \((\mathcal H_B)_B\),
\[
 \sum_B\#\{w\in\mathscr W_x:s(w)\in B,\ w\in\textstyle\bigcup_{H\in\mathcal H_B}H\}
 \ll_C R^{a-\delta+o(1)}.
 \tag{1}
\]

*Proof.* Write \(a_F=\#\{w:s(w)\in F\}\). By the checked fourth moment of 26Y,
\[
 \sum_{a_F\ge R^\delta} a_F\le R^{-3\delta}\sum_F a_F^4
 \le R^{a-3\delta+o(1)}.
\]
Delete these cells. For each \((B,H)\) put \(Z=\{w:s(w)\in B,\ w\in H\}\) among the remaining numerators. Groups with \(|Z|<R^{\xi-\delta}\) contribute \(O_C(R^{b+\xi-\delta})\). Otherwise \(Z\) meets \(\ge R^s\) original fine cells, \(s=\xi-2\delta\). By E5 its affine span has dimension three. Replace \(H\) by this span, write \(n\) for its primitive dual-order normal, and put
\[
 r=R^{1-g}=\operatorname{rad}(H\cap S^3_R),\qquad
 R^y=h(n)=|n|\,|n^\bullet|,\qquad
 L=R^{1-a+\xi},\qquad S=R^{1-a}.
\]
Here \(y\ge-o(1)\) and \(y\le6+o(1)\) by the integral triple wedge. Whenever \(L=o(r)\), F3(a) gives \(V=\operatorname{vol}_3(\operatorname{conv} Z)\ll L^3 S/r\), since \(L^2/R\ll S\). Indeed the differences lie within \(O(S)\) of a line, have length \(O(L)\), and have height \(O(L^2/r)\) from the section's tangent plane. F2 then gives
\[
 R^{\xi-\delta}\le |Z|\ll R^{o(1)}(1+R(V/R^y)^{1/3})
 \quad\Longrightarrow\quad y\le g-2/5+3\delta+o(1).
 \tag{2}
\]
For \(r>R/2\), (2) applies with \(g=o(1)\), a contradiction. For \(r\le R/2\), let \(\Delta\) denote the crossing offset of F4, and let \(\delta'\asymp R^{1-2a}+R^{1-a-g}\) be its tangency uncertainty. If \(g\ge a\), the section has diameter \(O(S)\) and meets \(O(1)\) fine cells in the tube, a contradiction. Otherwise put \(k=(a-g)/2\). At \(\Delta\le C'\delta'\) set \(w_*=k\). At \(\Delta>C'\delta'\) put \(w_*=(1-2g-\log_R\Delta)/2\). F4(i) covers the section's tube phases by at most two intervals of total length \(O(R^{-a+w_*})\). Thus
\[
 s-o(1)\le w_*\le k+o(1),\qquad
 g\le a-2s+o(1),\qquad L/r\le R^{-\xi+4\delta+o(1)}.
\]
In particular (2) holds in every remaining group.

Group \((g,y,w_*)\) in intervals of width \((\log R)^{-1/2}\), with the tangency case separate, absorbing endpoint errors in \(o(1)\) in exponents. There are \(R^{o(1)}\) layers. For each normal in a layer, F4(iii) and (H3) give \(O(R^{[y+2-2g-2w_*]_++o(1)})\) offsets, where \([t]_+=\max(t,0)\). For tangencies this uses the single interval \([-\delta',C'\delta']\) of width \(O(R^{1-a-g})\). The exponent for the union of fine cells met per normal is at most
\[
 \max\{w_*,y+2-2g-w_*\}+o(1)
 \le a-g-\xi+5\delta+o(1).
 \tag{3}
\]
Indeed \(w_*\le k+o(1)\le 2k-s+o(1)\) and the second term uses (2).

The balanced representatives of the layer's normals lie in the F5 body with height \(R^{y+o(1)}\) and transverse factor \(R^{-g+o(1)}\). Its \(K\)-span is invariant under right multiplication by \(k_{\mathbb H}\), the quaternion Hopf axis, and has rank two or four on a nonempty layer. In rank four the normal count has exponent at most \([4y-2g]_++o(1)\) by the body-volume bound of 26Y. By (2) and \(g\le a\), this is at most \(g+12\delta+o(1)\). In rank two let \(R^X\) be the saturated plane height. The normal count has exponent at most \([2y-X]_++o(1)\) by the sectional volume bound of 26Y. The projection in G3(b) restricts the points of \(Z\) to fibres of a line in the projected lattice, of generator height \(\asymp R^{y-X}\). The physical diameter of the projected patch is \(O(L)\), and the conjugate diameter is \(O(R)\). Thus (H3) and E5 give
\[
 R^{\xi-\delta}\le |Z|
 \le R^{o(1)}(1+R^{2-a+\xi+X-y}),
 \qquad 2y-X\le y+2-a+\delta+o(1)\le g+4\delta+o(1).
\]
Consequently (3) bounds the number of fine cells met by all rich groups by \(R^{a-\xi+17\delta+o(1)}\). Each retained fine cell contributes fewer than \(R^\delta\) numerators. Since \(18\delta\le\xi-\delta\), adding the deleted cells and the small groups proves (1). \(\square\)
