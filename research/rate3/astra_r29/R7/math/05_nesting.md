[PROVED] Write \(\eta_*=28/335\). For each \(0<\eta_1<\eta_*\), \(0\le\eta\le\eta_1\),
\[
 |J|\ll eN^\eta\quad\Longrightarrow\quad
 \exists\,\mathcal H_J,\quad \#\mathcal H_J\le C_{\eta_1},\qquad
 \left|Z_J\setminus\bigcup_{H\in\mathcal H_J}H\right|
      \le N^{3\eta/4+o(1)},                                         \tag{11}
\]
where the \(H\) are real affine hyperplanes.

*Proof.* Rank at most three costs one hyperplane. In full rank keep one system (1) throughout all subintervals. If \(v+s<3\eta/4\), (1) suffices. Otherwise
\[
 2u+v+s\le3\eta+O(1/\log N),\qquad u\le9\eta/8+O(1/\log N).
\]
Choose \(0<h<b_0/2\), \(a_0=b_0-h\). For \(b\le a_0\) use (3) with \(b=a_0\) and \(D\) so large that \((D+2)a_0<(D-1)b_0\). Every such packet lies in a proper cut of fixed degree \(D=D(h)\) by full-minor vanishing, including at \(\eta=0\). The factorial decomposition in (5) covers the affine points by \(\le D\) surfaces of generator degrees \(\le D\), omitting infinity. Set \(B_0=D\).

For \(\eta>a_0\), use \(L=\lceil(\eta-a_0)/h\rceil,\ a_\ell=a_0+\ell(\eta-a_0)/L\). Divide intervals from the root \(\ell=L\) into \(\lceil N^{a_\ell-a_{\ell-1}}\rceil\) equal children. The number at level \(\ell\) is at most \(2^L N^{\eta-a_\ell}\) and their lengths are \(O(eN^{a_\ell})\). Cover the leaves by the degree-\(D\) cuts. For each parent keep exactly the distinct child surfaces with \(>N^{z_\ell}\) points of the *whole parent*, where
\[
 \kappa_\ell=\tfrac23(a_\ell-b_0)_++h,\qquad
 z_\ell=\max\{2\kappa_\ell,\ 7\kappa_\ell/4+u/4\}+h .
\]
These choices give the two strict margins in (5). One \(d=d(h,\eta_1)\) suffices because
\[
 3\kappa_\ell/2-(a_\ell-b_0)\ge3h/2,\qquad
 2(a_\ell-b_0)+3b_0-5\kappa_\ell/2=O(1).
\]
Consequently each parent retains at most \(d\) surfaces of generator degree \(\le B_0\), including when its children had overlapping covers. Charge newly uncovered points to discarded child surfaces. There are \(O_h(N^{\eta-a_{\ell-1}})\) child-surface incidences in the full packet and each discarded surface contains at most \(N^{z_\ell}\) parent points. The charge is \(O_h(N^{\eta-a_{\ell-1}+z_\ell})\).

For \(a_\ell\ge b_0\), replacing \(a_{\ell-1}\) by \(a_\ell\) costs at most \(h\), and the two slopes of the exponent after subtracting \(a_\ell\) are \(1/3,1/6\). For \(a_\ell<b_0\), \(a_\ell\ge b_0-h\). In both cases
\[
 \eta-a_{\ell-1}+z_\ell\le
 \max\left\{\tfrac43(\eta-b_0)_+,\ \tfrac76(\eta-b_0)_++\tfrac9{32}\eta\right\}
 +5h+O(1/\log N).                                                   \tag{12}
\]
For instance below \(b_0\) use \(\eta-a_{\ell-1}\le(\eta-b_0)_++h\). For \(\eta\ge b_0\) the two gaps from \(3\eta/4\) are respectively \((16b_0-7\eta)/12\) and \((112b_0-67\eta)/96\). Both are positive up to every fixed \(\eta_1<\eta_*\). The second vanishes at \(\eta_*=112b_0/67\). On \(b_0-h<\eta<b_0\) the smaller gap is \(15\eta/32>15b_0/64\). Choose \(5h\) smaller than these uniform positive margins for the levels used. Summation over \(O_h(1)\) levels costs \(O_h(N^{3\eta/4})\).

There are \(O_h(1)\) final surfaces, including when \(\eta\le a_0\) and only the initial cut is used. For degree one generators, the nonempty real affine locus lies in a real hyperplane by taking a nonconstant real or imaginary part. For every other generator of degree \(j\le B_0\), evaluation in \(A_j\) either has an extra kernel relation, costing \(N^{u/4+o(1)}\) by (2), or recovers the generator by minors of polynomial height as in (5). The latter defines a geometrically integral complete intersection of degree \(2j\). Substitution of the single coordinate change of (1) and clearing powers of \(\det A\) preserve degrees and polynomial height. Apply (8). Since \(u/4\le3\eta/8+O(1/\log N)\), either alternative costs \(N^{3\eta/4+o(1)}\). All degrees and numbers of pieces were fixed using \(\eta_1\), and the diameter and plane estimates are uniform. \(\square\)
