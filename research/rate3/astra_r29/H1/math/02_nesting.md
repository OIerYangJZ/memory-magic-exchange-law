[PROVED] With \(a>0,\ b_0=2a-3/4,\ 0\le\eta<a,\ T=2-5a+3\eta\), define
\[
 d(a)=\frac{149a-54}{67},\quad b(a)=7a-\frac{51}{20},\qquad
 \eta_*(a)=
 \begin{cases}
 0,&0<a\le51/140,\\
 \min\{b(a),d(a)\},&51/140<a\le3/8,\\
 \min\{a,d(a)\},&a>3/8 .
 \end{cases}                                                       \tag{4}
\]
For \(0\le\eta<\eta_*(a)\), every \(Z_J\) admits \(O_{a,\eta,C}(1)\) real affine hyperplanes such that
\[
 \#\{2w\in Z_J:w^+\notin\textstyle\bigcup H\}\le N^{[T]_+/4+o(1)}. \tag{5}
\]
The constants are uniform in \(\Pi,J\), and on compact \(\eta\)-intervals below \(\eta_*(a)\) at fixed \(a,C\). For \(T<0\) one hyperplane suffices at every \(\eta<a\). In particular
\[
 \eta_*(2/5)=28/335,\qquad \eta_*(3/8)=15/536,\qquad
 b(a)=d(a)\ \Longleftrightarrow\ a=2337/6400 .
\]

*Proof.* Use (1)–(3) of \(01\). Rank \(\le3\) gives one hyperplane. Full rank forces \(T\ge-O(1/\log N)\); \(T=0\) gives \(O(N^{o(1)})\) points. In full rank with \(T>0\) fix the coordinates of the final packet. If \(v+w_4\le T/4\), slice by the last two coordinates. Otherwise
\[
 u\le 3T/8+O(1/\log N).
\]
At length \(N^{-a+b}\) with \(b\ge0\), take
\[
 k_b=\tfrac23(b-b_0)_+,\qquad
 Z(b)=\max(2k_b,7k_b/4+u/4).
\]
At positive slack \(h\), use \(\kappa=k_b+h\) and a richness threshold \(Z(b)+4h\) in the last assertion of \(01\). Formula (3) verifies both cut hypotheses. At a node keep only the child divisors containing more than \(N^{Z(b)+4h}\) points of the node. Their number is bounded, and their individual generator degrees never increase. All other child divisors cost at most their number times this threshold. Previously discarded points need no further covering.

For \(a>3/8\), every \(0\le b<b_0\) has a fixed-degree shell cut by (1), since its leading coefficient is negative. Use the checked divisor decomposition (A1). For uniformity fix \(0<h<b_0\) and use this cut directly for \(\eta\le b_0-h\). Otherwise start at \(b_0-h\) and increase \(b\) in a fixed mesh of steps at most \(h\) up to \(\eta\). Nested equal subdivisions give \(O_h(N^{\eta-b+O(h)})\) children across each coarsening level in the final packet. On \([b_0,\eta]\) the two affine terms of \(Z(b)\) have slopes \(4/3,7/6\), both \(>1\). The initial strip has width \(h\). Thus the exponent discarded over all levels is at most \(Z(\eta)+O(h)\). For \(b_0-h<\eta<b_0\) this is \(u/4+O(h)<T/4\), since \(T(b_0)=a-1/4>0\). At \(\eta\ge b_0\),
\[
 \frac23(\eta-b_0)<\frac{5T}{56}
 \ \Longleftrightarrow\ 112(\eta-b_0)<15T
 \ \Longleftrightarrow\ \eta<d(a).
                                                                    \tag{6}
\]
This gives \(2k_\eta<T/4\) and \(7k_\eta/4+3T/32<T/4\). Choose \(h\) below the fixed slack. Among the final bounded list, the affine points of linear divisors are contained in real hyperplanes, using a nonzero real or imaginary part of the affine equation if necessary. The nonlinear divisors cost \(N^{T/4+o(1)}\) by \(01\). Doubling the rows only rescales the hyperplanes.

For \(a\le3/8\) start instead at radius \(N^{-3/8-h}\). In the coordinates
\[
 q=(\sqrt{1-|y|^2}\cos\theta,\sqrt{1-|y|^2}\sin\theta,y_1,y_2)
\]
subdivide the parent first into \(O(N^\eta)\) phase intervals of width \(O(e)\), then in all three variables to sides \(O(N^{-r})\) for \(a\le r\le3/8+h\). The parametrization has bounded derivative on the sample domain. Each cell lies in a spherical ball of radius \(O(N^{-r})\). Product interval meshes give \(O_h(N^{\eta+3(r-a)+O(h)})\) children across a level of parent exponent \(r\). The finest cells have bounded-degree cuts by (1) at \(r=3/8+h\).

Coarsen the cells through \(r=3/8\) down to \(a\). A node of deficient affine \(K\)-rank retains one containing \(K\)-hyperplane section, choosing a positive-radius section if the node is nonempty (a singleton also permits this choice). In full rank use the node's own (2), \(T_r=2-5r\), as well as the final packet's (2). By (C2) of \(01\mathrm b\), its positive proper-cut exponent \(X\) satisfies \(u_r\ge\kappa+4X,\ v_r\ge\kappa+2X\), so \(3\kappa+10X\le T_r+O(1/\log N)\).
Choose \(h\) small enough that \(3/8+h<2/5\). For \(k_r=\tfrac23(3/4-2r)_+\) the following exponents, each with \(O(h)\) positive slack, suffice for pruning:
\[
 Z_r=\min\{\max(2k_r,7k_r/4+u/4),\
                  \max(2k_r,T_r/10+17k_r/10)\}.
\]
Indeed \(\kappa=k_r+h\) works in \(01\) with either coordinate system, including its no-class cut hypothesis. In particular on \(a\le r\le3/8\), the two slopes in \(r\) of \(3r+\max(2k_r,T_r/10+17k_r/10)\) are \(1/3,7/30>0\). Those for \(3r+\max(2k_r,7k_r/4+u/4)\) are \(1/3,2/3>0\). The largest loss exponent is therefore at most
\[
 \eta+3(3/8-a)+\min(3T/32,1/80)+O(h)+o(1).                     \tag{7}
\]
At \(r=a\) take the transverse square of side \(O(e)\) containing the whole disk, so there is just one transverse root per phase cell (a bounded number gives the same estimate). Then coarsen in phase from \(b=0\) to \(\eta\). Since \(b_0\le0\), \(\eta-b+Z(b)\) increases on this interval. The terminal cost is \(Z(\eta)+O(h)\), covered by (6). Bound (7) is strictly below \(T/4\) when \(\eta<b(a)\), since \(\eta+3(3/8-a)+1/80<T/4\) is precisely this inequality. A sufficiently small fixed mesh works for all stages. The terminal divisor bounds are as before. The strict margins depend only on the compact upper endpoint below the window, with base cuts chosen uniformly on closed subintervals below \(b_0\). \(\square\)

[PROVED] A finer longitudinal scale alone supplies a base at \(a=3/8\), and also for \(38/103<a<3/8\) whenever
\[
 0\le\eta<\min\!\left(d(a),\frac{103a-38}{17}\right).
\]
The unrefined, nonnegative-\(b\) base cut from (1) has no strict determinant window at \(a\le3/8\). The F1 (8) affine-box sum cannot supply the initial allowance \(T/4\) there.

*Proof.* In (1), with \(0<a\le3/8,\ b\ge0\), both summands of the exponent are nonnegative and the \(I\) term is positive. For \(b<2b_0\le0\) the negative coefficient of \(L\) suffices at large fixed degree. Start at \(b=2b_0-h\). On \([2b_0,0]\) take \(k_b=\frac23(b/2-b_0)\). Now \(\eta-b+\max(2k_b,7k_b/4+u/4)\) decreases, so the largest negative-\(b\) loss exponent is at most \(\eta-2b_0+3T/32+O(h)+o(1)\). It is \(<T/4\) under the displayed second inequality. The positive-\(b\) end uses (6).

In the F1 affine boxes, phase and transverse widths in an \(e\)-cell are \(N^{-a-x},N^{-a-2x},N^{-a-2x}\); radial width is \(O(N^{-2a-2x})\). Four differences have norm determinant bound \(O(N^{2-5a-7x})\). For strict decay one needs \(7x>2-5a\), and the subdivision has exponent \(5x\) per \(e\)-cell. Its sum allowing even one per box in the parent has exponent at least \(\eta+5(2-5a)/7>T/4\). More generally in recentered tangent boxes of exponents \(\beta_i^\pm\ge0\) at the two places let \(B=\sum_{\pm,i}\beta_i^\pm,\ m=\sum_\pm\min_i\beta_i^\pm\). Radial exponents are twice the respective minima. The four-difference column test requires \(B+2m\ge2\), so \(B\ge6/5\). The two-place measure of a parent times the conjugate sphere is \(\asymp N^{\eta-3a}\) for a full tube packet of comparable lengths. Chart volumes of the boxes are \(O(N^{-B})\) on bounded-slope charts. Thus the minimum counting exponent from this allowance is \(\eta+6/5-3a\), exceeding \(T/4\) by \(7/10-7a/4+\eta/4>0\). \(\square\)
