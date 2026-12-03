[PROVED] Let \(N=2^j,\ K=\mathbb Q(\sqrt2),\ O=\mathbb Z[\sqrt2]\), and
\(\mathcal S_j=\{z=2w:w\in\mathcal O,\ w\bar w=n_j\}\subset O^4\).
Put \(R=\sqrt{n_j^+}\asymp\sqrt{n_j^-}\asymp N^{1/4}\). In a tube about any based two-plane \(\Pi\), let \(Z_J\subset\mathcal S_j\) have normalized first-place transverse radius \(O(N^{-a})\) and phase in \(J\). For \(0\le3\eta<a,\ T_\eta=2-5a+3\eta\ge0\), take a partition \(|J|\asymp N^{-a+\eta}\) and lists of affine hyperplanes \(\#\mathcal H_J\le N^{o(1)}\). Uniformly in \(\Pi\) and the lists,
\[
 \sum_J\sum_{H\in\mathcal H_J}|Z_J\cap H|
 \le N^{a-\eta+T_\eta/4+o(1)}.                                      \tag{1}
\]

*Proof.* Work on \(w=z/2\), scaling the hyperplanes accordingly. Write \(A=4a,\ \xi=4\eta,\ h_0=8-5A,\ P=(h_0+3\xi)/4\).
It suffices by Hölder to bound the fourth moment by \(R^{A+h_0+2\xi+o(1)}\).
Pieces of size at most \(R^{P+\epsilon}\) contribute at most \(R^{A-\xi+4P+4\epsilon+o(1)}\). Each larger piece spans its hyperplane by E5, with primitive integral-dual normal \(n\) of height \(|n^+||n^-|=R^y\), \(y\ge0\). Put \(r=R^{1-g}\) for its section radius. For \(r\le R^{-1}\) the coordinate norm spacing (H3) gives \(O(1)\) points. For \(r>0\) and a piece of phase diameter \(O(R^{-A+u})\), \(0\le u\le\xi\), put \(L=R^{1-A+u},S=R^{1-A}\). Since \(2\xi<A\), the differences lie within \(O(S)\) of a segment of length \(O(L)\); on the section their component in the radius direction at the reference point is \(O(L^2/r)\). The tangential two-fold wedges are \(O(LS)\). A maximum-determinant triple contains the differences in its symmetric parallelepiped. Thus the convex-hull volume is \(O(\min(L^3S/r,r^3))\). The fibration F2 and E5 give, for size \(R^p>R^{P+\epsilon}\),
\[
 y\le6-4A+3u+g-3p+o(1),\qquad y\le6-3g-3p+o(1).                    \tag{2}
\]
In particular, with \(u=\xi\), \(g\ge(A-3\xi)/4+3\epsilon-o(1)\). This excludes \(r>R/2\).

For \(r\le R/2\) take the bins of the checked G1 section proof (G1, \(02\), (3)–(7)). The inequalities used there in this radius range follow as follows. Orient the unit normal \(\nu\) toward the section, and put \(\theta_n=\arg P_\Pi\nu\), \(\gamma=\min(A,g)\). The section points \(q=w^+/R\) have \(|q-\nu|\ll R^{-g}\), hence \(|P_{\Pi^\perp}\nu|\ll R^{-\gamma}\). On splitting each interval at the extrema of the cosine, its variation on the sampled phases satisfies
\[
 \operatorname{osc}\cos(\theta-\theta_n)\ll R^{-A}(R^{-g}+R^{-A})
\]
by the section equation and \(|P_\Pi q|=1+O(R^{-2A})\), \(|P_\Pi\nu|\gg1\). For \(g\le A\), take \(u=(\log_R(\operatorname{diam}\theta)+A)_+\) with \(u=0\) on singletons. Monotonicity gives \(\operatorname{diam}\theta\ll R^{-(A+g)/2}\) if \(u>0\); the mean value theorem then gives \(\operatorname{dist}(\theta,\theta_n\bmod\pi)\ll R^{-g-u}\) (use \(|q-\nu|\) for \(u=0\)). One direction supplies at most \(R^{B+o(1)}\) pieces including all offsets, where \(B=(A-\xi-g-u)_+\). In limiting bin exponents,
\[
 g+B\le A-2u,\qquad 2g-A+B\le A-4u .
\]
For \(g>A\) take \(B=u=0\).

Balance the normals in each bin at mesh \((\log R)^{-1/2}\) by (H1). Their containing body has first-place widths \(R^{y/2+o(1)}\) on \(\Pi\), \(R^{y/2-\gamma+o(1)}\) on \(\Pi^\perp\), and second-place radius \(R^{y/2+o(1)}\). For \(s=1,2,3,4\) the \(K\)-rank of its integral-dual points, the respective direction exponents are
\[
 P_1=0,\quad P_2=2y-X,\quad P_3=3y-\gamma-X,\quad P_4=4y-2\gamma ,
\]
with \(R^X\) the saturated wedge height for \(s=2,3\). These are the primitive-line and sectional-volume bounds G1, \(02\), (6): the two-place saturated covolume is comparable to \(R^X\), and \(s\) independent points and their \(\sqrt2\)-multiples give a full sublattice with fundamental parallelepiped in a fixed dilate of the body. For \(s=2,3\) the projection estimates (7) there give
\[
 p\le1+\log_R L_0+X-y\quad(s=2),\qquad
 2p\le2+\log_R(L_0S_0)+X-y\quad(s=3),
\]
where \((L_0,S_0)=(L,S)\) for \(g\le A\) and \((r,r)\) otherwise. Indeed the first projection is a line of lattice-generator height \(\asymp R^{y-X}\) by G3(b); the second is contained in a rectangle of these side lengths in a two-plane with conjugate radius \(O(R)\) and projected difference-lattice covolume \(\asymp R^{y-X}\) by G3(a). The integral dual rectangle estimate of F1, \(01\), (1), applies in the latter case. Both projections use E5 on the two-plane fibres.

For \(g\le A\), (2) and these inequalities bound \(P_s+B+4p\), in order of rank, by
\[
 A+h_0+2u+(g-A)/3,\quad A+h_0+2u,\quad
 A+2h_0+5u-4p,\quad A+3h_0+8u-8p .
\]
For \(g>A\) the corresponding bounds are \(8-4g,8-4g,16-A-8g-4p,24-2A-12g-8p\).
All are \(\le A+h_0+2\xi\) since \(u\le\xi\) and \(4p\ge h_0+3\xi\). The splitting costs a bounded factor in the fourth powers; (2) and \(0\le g\le2\) bound the bin parameters. Sum the \(R^{o(1)}\) bins and let \(\epsilon\downarrow0\). Since \(P=T_\eta\) and \(\log_N R=1/4+O(1/\log N)\), Hölder gives (1). \(\square\)

[PROVED] Put \(d=1/2-a,\ b_0=2a-3/4,\ k=k_b=2(b-b_0)_+/3,\ T=T_b=2-5a+3b\).
Suppose \(t_1\ge u\ge v\ge w\ge0,\ t_1+u+v+w=T\le4d\), and put \(\delta=(\min(v,d)-w)_+\). For the three discard exponents of \(02\), (4),
\[
 \max(E_H,E_L,E_S)-\delta\le
 M_b:=\max\left\{2k,\ \frac{T}{16}+\frac{7k}{4},\
                  \frac{T}{10}+\frac{7k}{5},\ \frac{T}{9}+\frac{7k}{6}\right\}. \tag{3}
\]
On \(b\ge b_0\), \(a-b+M_b\) is increasing. For \(0\le k\le3T/28\), \(M_b\le T/4\).

*Proof.* Write \(\Delta=v-w\). If \(v>d\), \(3v+w\le4d\) gives \(w<d\) and \(v-d\le(d-w)/3\). Hence \(\Delta\le4\delta/3\) in all cases. From \(2u+2v\le T+\Delta\) we have \(v\le(T+\Delta)/4\) and \(u+v\le(T+\Delta)/2\). For \(E_H\) use \(2k\) if \(v\le k\), and otherwise \(7k/4+v/4\). For \(E_L\) use \(2k\) if \(u\le k\); otherwise
\[
 E_L\le\tfrac15v+\tfrac45(u+7k)/4\le(T+\Delta)/10+7k/5 .
\]
For \(E_S\) use \(3k/2\) if \(u\le3k/4\); otherwise
\[
 E_S\le\tfrac19(v+w)+\tfrac89(u/4+21k/16)
 \le T/9+7k/6.
\]
Subtract \(\delta\). For \(b\ge b_0\) the four slopes after subtracting \(b\) are \(1/3,17/48,7/30,1/9\). At \(k=3T/28\) the four entries in (3) are \(3T/14,T/4,T/4,17T/72\). \(\square\)

[PROVED] For fixed \(C>0\) put
\[
 X_j(a)=\sup_{\Pi\in{\rm Gr}_2(\mathbb R^4)}
 \#\{z\in\mathcal S_j: |P_{\Pi^\perp}z^+|\le C R_+\,2^{-aj}\},\qquad
 R_+=2\sqrt{n_j^+}.
\]
For \(3/8\le a<9/20\),
\[
 X_j(a)\le 2^{jf(a)+o_a(j)},\qquad
 f(a)=
 \begin{cases}
 (41-48a)/58,&3/8\le a\le18/43,\\
 1/2-a/3,&18/43\le a<9/20 .
 \end{cases}                                                        \tag{4}
\]

*Proof.* First take \(3/8<a<9/20\). Put
\[
 \eta_*=\min\{(67a-24)/29,\ a/3\},\qquad b_0<\eta<\eta_* .
\]
The interval is nonempty since \((67a-24)/29-b_0=9(a-1/4)/29>0\) and \(a/3>b_0\). At every \(b\in[b_0,\eta]\),
\[
 0<T_{b_0}=a-\tfrac14\le T_b<4d,\qquad
 k_b<3T_b/28\ \Longleftrightarrow\ 29b<67a-24 .
\]
Take a fixed mesh bound \(0<h<b_0/2\), small in terms of \(a,\eta\). Use levels \(b_0-h,b_0,\ldots,\eta\) at successive increments \(\le h\), numbering \(O_{a,h}(1)\). Starting with equal terminal intervals \(|J|\asymp N^{-a+\eta}\), subdivide each interval into equal children using the ceiling of the length ratio at the next finer level. The \(b\)-intervals have lengths \(\asymp_{a,h}N^{-a+b}\); each parent has \(O_{a,h}(N^h)\) children. The seed cut of \(02\), (5), and the checked quadric divisor decomposition give a bounded list at the finest level. Omit all components at infinity.

At each coarser node merge its children's lists, using \(02\), (3), with its own rows at its own phase and \(b\). A deficient node keeps one hyperplane. In full rank choose independent integral rows at the four product minima of \(01\), balancing by units so their squared Euclidean lengths are comparable to those minima. The difference widths at both places from \(02\), (5), give \(|(n_i\cdot(z-z_0))^\pm|\ll N^{t_i/2}\). Some difference has nonzero pairing with each row, hence \(t_i\ge-O(1/\log N)\) by the integral norm. Truncation to zero and constant width factors change all exponents by \(O(1/\log N)\). The rows and cleared inverse have polynomial height; the transformed quadric has positive definite quadratic part at each place after multiplication by \((\det(n_i))^2\).

The generator degrees never increase except for replacements by one linear form. Their total per retained list is bounded with \(a,h,\eta\) fixed, so each node receives \(O_{a,h,\eta}(N^h)\) entries. Bin its four widths with mesh \((\log N)^{-1/2}\), taking the bin anew on each level. Here \(2b<a\), so \(B^2\le e\). By \(01\) the number of nodes of each bin is at most \(N^{a-b-\delta_{\rm joint}+o(1)}\), where
\[
 \delta_{\rm joint}=\max\{\delta,(t_1-\max(u,d))_+,\delta_2\},\qquad
 \delta_2=\begin{cases}u-v,&\text{in the absence of a plane satisfying \(01\), (4)},\\
                        0,&\text{otherwise}.\end{cases}
\]
For Hopf planes one may also take the maximum with \(v-w,t_1-u\). Using \(\delta_{\rm joint}\ge\delta\), all Lipschitz comparisons in (3) allow an \(o(1)\) perturbation. Thus over the entire phase circle the number of points newly discarded at level \(b\) is
\[
 \le N^{a-b+M_b+O(h)+o(1)}
 \le N^{a-\eta+T_\eta/4+O(h)+o(1)} .                                \tag{5}
\]
Here \(O(h)\) has an absolute implied constant; fixed list sizes and the number of levels enter multiplicative constants. Summing uses only the separate frequency at each level.

At the terminal level the retained hyperplanes cost (1). On a retained nonlinear divisor the exponent is at most \(T_\eta/4+o(1)\) per full-rank packet by checked F3, \(06\), (1), with the interpolation alternative of F3, \(08\). Indeed a proper curve cut costs \(u/4\) by F3, \(02\), (2); otherwise interpolation gives a generator of polynomial height. For degree four the surface exponent is \((u+w)/2\le T_\eta/4+o(1)\); for higher degree the last width inequality in F3, \(06\), bounds it by \((2u+v+w)/4\). A non-\(K\)-stable component is cut by a distinct conjugate. The deficient packets carry only their containing hyperplanes. Summing the \(O(N^{a-\eta})\) terminal lists and (5), then taking \(\limsup_{j\to\infty}\) in \(\log_N\), \(h\downarrow0,\ \eta\uparrow\eta_*\), gives
\[
 a-\eta_*+T_{\eta_*}/4=1/2-a/4-\eta_*/4 .
\]
At \(a=3/8\), cover any tube by \(O_C(N^{2(a'-3/8)})\) tubes of normalized radius \(N^{-a'}\) for fixed \(a'>3/8\) sufficiently close. This is G1, \(04\), (1), on unit quaternions, since the transverse radius and projective distance to the great circle are comparable. Apply the preceding estimate and let \(a'\downarrow3/8\). Substitution of the two values of \(\eta_*\) gives (4). \(\square\)

[PROVED] Let \(C_j(e)=\sup_x\#(D_j\cap B(x,e))\) and \(U_j(e)=\sup_{G_1,G_2}\#\{W\in\mathcal W_j:d_{\rm proj}(W,G_1HG_2)\le e\}\). For every fixed \(C>0\), both counts at \(e=C2^{-aj}\) satisfy (4). In particular, for \(s=41/106\),
\[
 f(3/8)=\tfrac{23}{58}=\tfrac38+\tfrac5{232}
 =\tfrac{35}{88}-\tfrac3{2552},\qquad f(s)=s,\qquad
 f(2/5)=\tfrac{109}{290}=\tfrac25-\tfrac7{290}.
\]
In the canonical-sharing model of \(\mathrm{thm{:}rate52}\),
\[
 (0,106/41)\subset\mathfrak R_{\rm all}\subseteq\mathfrak R_2,\qquad
 \bar T_i\ge(106/41)\bigl(B_{\rm info}-m\,o(L)\bigr)\quad(1\le i<r),
 \qquad \tfrac{106}{41}-\tfrac{80}{31}=\tfrac6{1271},
\]
where \(B_{\rm info}=(1-2\delta)m\log_2(Q-1)-2m h_2(\delta)-S\).

*Proof.* Each state in the cap has a signed shell lift in its Hopf tube by Appendix E and F3, \(09\); distinct states have disjoint lifts. G1, \(04\), (1), gives a great-circle lift for every projective coset, and distinct exact-cost words have disjoint signed representatives. Apply (4) with adjusted constant. At \(s\), the resulting estimate on \(U_j\) is the hypothesis of the checked endpoint Gibbs implication in G1, \(04\), after (5). In particular the Gibbs sum for \(\alpha<1/s\) is truncated at \(\lceil\alpha\log_2(Q-1)\rceil\); above the cutoff the alphabet contributes at most \(j/\alpha\). This gives both rate assertions. \(\square\)

[PROVED] For \(8\mid j\), the pole masses of \(\widetilde A=2I\) and \(\rho_j\) violate (4) at \(a=3/8\) and at \(a=41/106\).

*Proof.* By checked F3, \(09\), the two masses are \(2^{j/2}\) and \(1+3c'2^{j/2}/(j+3)\), \(0<c'<1\). The mass over the pole in any positive lift lies on one great circle in a real two-plane. Both exceed \(2^{jf(a)+o(j)}\) at the stated \(a\) and violate the E5 fibre bound used in \(02\), (1)–(2). \(\square\)
