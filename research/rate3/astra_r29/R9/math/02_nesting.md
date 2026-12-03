[PROVED] With (1)–(4) of \(01\), let
\[
 b_0=2a-\tfrac34,\quad d(a)=(149a-54)/67,\quad b_f(a)=7a-51/20,\quad
 \eta_*(a)=
 \begin{cases}
 0&0<a\le51/140,\\
 \min(b_f(a),d(a))&51/140<a\le3/8,\\
 \min(a,d(a))&a>3/8 .
 \end{cases}
 \qquad T=2-5a+3\eta .
 \]
For \(0\le\eta<\eta_*(a)\),
\[
 \sup_{\Pi,J}\min_{\#\mathcal H\le C_{a,\eta}}
 \#\{z\in Z_J:w^+\notin\bigcup_{H\in\mathcal H}H\}
 \le N^{[T]_+/4+o(1)}.                                      \tag{5}
 \]
The constant and error are uniform for \(\eta\) in a compact subinterval of the window, with \(a,C\) fixed. For \(T<0,\ 0\le\eta<a\), one hyperplane contains the packet for all sufficiently large \(N\).

*Proof.* Deficient affine \(K\)-rank gives one real hyperplane. In full rank (2) implies \(T\ge-O(1/\log N)\). At \(T=0\) the slicing exponent is \(o(1)\). Fix final-packet coordinates. If \(v+w_4\le T/4\), slice. Otherwise
\[
 2u+v+w_4\le T+O(1/\log N),\qquad u\le 3T/8+O(1/\log N).
 \]
At longitudinal exponent \(b\ge0\) set
\[
 k_b=\tfrac23(b-b_0)_+,\quad
 Z_b=\max(2k_b,7k_b/4+u/4),\quad
 \kappa_b=k_b+h,\quad z_b=Z_b+4h .
 \]
Indeed \(D_0\le u/4\le Z_b\) and \(2\kappa_b+D_{\kappa_b}\le Z_b+2h\). The archimedean margin \(3\kappa_b/2-\delta_Y\ge3h/2\). If \(a>3/8\), start at \(b_s=b_0-h\), \(0<h<b_0\). At \(b\le b_s\), use (1) with \(b_s\) (or \(b\) if \(b_s>a\)). Its leading coefficient is at most \(-h\). A single fixed degree gives all the seed cuts. Factor modulo \(Q^h\) by (A1). The sum of generator degrees is at most the seed degree. If \(\eta\le b_s\), apply the terminal estimate below directly.

For \(b_s<\eta\) use levels \(b_s=b_1<\cdots<b_m=\eta\) of gap \(\le h\), \(m=O_{a,h}(1)\), with equal \(\lceil N^{b_i-b_{i-1}}\rceil\)-fold subdivisions. At level \(b_i\) the final packet has \(O_h(N^{\eta-b_i})\) nodes. At each parent retain distinct child divisors having \(>N^{z_{b_i}}\) rows in the whole parent. By (4) their total generator degree is at most \(D_*(h,a)\). Their individual degrees remain bounded by the seed degree. The uniform determinant gap above, the uniformly bounded subleading coefficient in (1), and the \(2h\) richness gap suffice for a single \(D_*\) and large-\(N\) threshold, even for varying \(u\). Charge each newly discarded row to one discarded child divisor. The charge exponent is at most
\[
 \eta-b_{i-1}+Z_{b_i}+4h\le Z_\eta+O(h).
 \]
Above \(b_0\) the slopes of \(Z_b-b\) are \(1/3,1/6\). Below \(b_0\) only a strip of width \(h\) is used. If \(b_s<\eta<b_0\), then \(Z_\eta=u/4\), and \(T=(a-1/4)+O(h)\) there. At \(\eta\ge b_0\),
\[
 k_\eta<5T/56\ \Longleftrightarrow\ 112(\eta-b_0)<15T
 \ \Longleftrightarrow\ 67\eta<149a-54 .                         \tag{6}
 \]
This gives \(2k_\eta<T/4\) and \(7k_\eta/4+3T/32<T/4\). Choose \(h\) smaller than a fixed multiple of the strict margins.

For \(51/140<a\le3/8\), write
\[
 q=(\sqrt{1-|y|^2}\cos\theta,\sqrt{1-|y|^2}\sin\theta,y),\qquad
 |y|\le Ce,\qquad 0<h<2/5-3/8 .
 \]
Take \(O(N^\eta)\) phase roots of length \(O(e)\), each with the full transverse square of side \(O(e)\). Subdivide the three parameters at \(a=r_1<\cdots<r_m=3/8+h\), including \(3/8\), mesh \(\le h,\ m=O_h(1)\). The map has bounded derivative, so at level \(r\) there are \(O_h(N^{\eta+3(r-a)})\) cells in balls of radius \(O(N^{-r})\). At \(3/8+h\), \(\delta_Y=-2h\), giving fixed-degree seed cuts. Replace any deficient node by one hyperplane section containing all its points. Two or more distinct points give positive radius. At a singleton choose a \(K\)-hyperplane through it not tangent to the sphere. Thus this replacement has generator degree one. In full rank use both the final-packet widths and the node widths. Let \(T_r=2-5r\). If \(X=D_\kappa>0\) for the node, then \(u_r\ge\kappa+4X,\ v_r\ge\kappa+2X\). Hence
\[
 3\kappa+10X\le2u_r+v_r+w_r\le T_r+O(1/\log N),\qquad
 D_\kappa\le (T_r-3\kappa)_+/10+O(1/\log N).
 \]
With \(k_r=\frac23(3/4-2r)_+\), \(\kappa=k_r+h\), use threshold \(Z_r+4h\), where
\[
 Z_r=\min\{\max(2k_r,7k_r/4+u/4),\
                 \max(2k_r,T_r/10+17k_r/10)\}.
 \]
Both choices control \(d_0\) and \(2\kappa+d_\kappa\) with uniform positive slack. Charge at a parent \(r\) using the number of children at the next finer exponent, incurring at most \(3h\) beyond \(\eta+3(r-a)\). On \([a,3/8]\), after adding \(3r\), the slopes of the first maximum are \(1/3,2/3\), and of the second \(1/3,7/30\). The minimum is increasing. The extra seed strip costs \(O(h)\). Consequently the spherical loss exponent is at most
\[
 \eta+3(3/8-a)+\min\{3T/32,1/80\}+O(h)+o(1).                       \tag{7}
 \]
The inequality with \(1/80\) and without the slack is strict precisely when \(\eta<7a-51/20\), since the difference of the target and this cost is \((7a-51/20-\eta)/4\). Coarsen the phase roots from \(b=0\) to \(\eta\) without transverse subdivision. Here \(b_0\le0\), so the longitudinal loss is again \(Z_\eta+O(h)\). Apply (6).

The number of levels and the degrees of the seeds, rich-divisor tests and retained divisors are independent of \(N,\Pi,J\). The same choices work on compact \(\eta\)-intervals by the strict endpoint margins. Packets strictly below \(b_s\), including \(T\) near zero, use only the seed cut. In the final list each linear divisor with nonempty real affine locus gives a real hyperplane (a nonconstant real or imaginary part of its equation). \(z^+=2w^+\) rescales it. Each nonlinear divisor costs \(N^{T/4+o(1)}\) by \(01\),(2). Adding the charged rows proves (5).
\[
 b_f(a)-d(a)=\frac{320}{67}\left(a-\frac{2337}{6400}\right),\qquad
 \eta_*(3/8)=15/536,\qquad \eta_*(2/5)=28/335 .
 \quad\square
 \]

[PROVED] The longitudinal seed alone works for \(38/103<a\le3/8\) and
\(\displaystyle 0\le\eta<\min\{d(a),(103a-38)/17\}\). No nonnegative-\(b\) seed has negative exponent in (1) at \(0<a\le3/8\). The F1 affine-box sum exceeds \(T/4\) there.

*Proof.* For \(b\ge0,\ a\le3/8\), \(3/2-4a+2b\ge0,\ 1/2-a+b>0\). For \(b<0\) the exact strict condition at degree \(D\ge1\) is
\[
 b<4a-3/2-(1-2a)/(D+1).
 \]
Use seed \(b=2b_0-h\). On \([2b_0,0]\) use \(k_b=\frac23(b/2-b_0)\). The slopes of \(Z_b-b\) are \(-1/3,-5/12\). Hence the negative-\(b\) charge is at most \(\eta-2b_0+3T/32+O(h)+o(1)\), strictly below \(T/4\) when \(17\eta<103a-38\). The positive-\(b\) charge is controlled by (6).

The F1 longitudinal and transverse refinements \(x,2x,2x\) have radial exponent \(2a+2x\). The four-difference norm exponent is \(2-5a-7x\). Even unit allowance per cell costs exponent \(\eta+5x\), and
\[
 \eta+5(2-5a)/7-T/4= \eta/4+13(2-5a)/28>0 .
 \]
For arbitrary recentered product boxes put \(B_s=\sum_{\pm,i}\beta_i^\pm,\ m_s=\sum_\pm\min_i\beta_i^\pm\). The four-difference column test needs \(B_s+2m_s\ge2\). Since \(3m_s\le B_s\), \(B_s\ge6/5\). A parent of comparable widths times the conjugate sphere has normalized measure \(\asymp N^{\eta-3a}\), a cell measure \(O(N^{-B_s})\). A unit allowance per cell therefore costs at least \(\eta+6/5-3a\), with excess \(7/10-7a/4+\eta/4>0\). \(\square\)
