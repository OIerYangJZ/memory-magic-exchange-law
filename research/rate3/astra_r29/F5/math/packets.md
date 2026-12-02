[PROVED] \(\displaystyle
 K=\mathbb Q(\sqrt2),\quad \mathfrak o=\mathbb Z[\sqrt2],\quad
 N=2^t,\quad e=N^{-2/5},\quad W=N^{-7/20},\quad \pi(q)=qk\bar q .
\)
Let \(\mathscr Q_t\subset S^3\) be the signed lifts of the Clifford parity ball \(\mathcal G_t\), \(D_t=\pi(\mathscr Q_t)\). For \(y=\pi(g)\) put \(\Pi_y=g\,\mathrm{span}_{\mathbb R}(1,k)\), \(\theta_y(q)=\arg P_{\Pi_y}q\) in the frame \(g,gk\). For fixed \(C>0\) and phase intervals \(I\),
\[
 \sup_{\substack{y\in S^2\\ |I|\le CW}}
 \#\{q\in\mathscr Q_t:|\pi(q)-y|\le e,\ \theta_y(q)\in I\}
 \le N^{7/60+o(1)}.                                                \tag{1}
\]

*Proof.* Put \(R=\sqrt{\sigma_1(n_t)}\asymp N^{1/4}\), \(a=8/5\). Fix \(0<\xi<1/5\) and then \(D\) with \(\xi<(D-1)/(5(D+2))\). In a phase interval of length \(O(R^{-a+\xi})\), the two-place determinant and slicing bounds of S4ga (R3, verdicts 1–3) put all but \(R^{195\xi/226+o(1)}\) doubled integral numerators on \(O_D(1)\) affine hyperplanes. Bound one such section. Affine dimension \(\le2\) costs \(R^{o(1)}\) by E5. In dimension three take its primitive global normal \(n\), \(R^h=|n||n^\bullet|\gg1\), and its section radius \(R^{1-\gamma}\) in numerator coordinates. Split into \(O(1)\) phase arcs monotone for \(\cos(\theta-\theta_n)\), where \(\theta_n=\arg P_{\Pi_y}n\) if that projection is nonzero and \(\theta_n=0\) otherwise.

For a subset on one arc with phase diameter \(\ell\ll e\), the fine-cell fourth moment of 26Y gives cardinality \(\le R^{a/4+o(1)}\). Otherwise put \(\ell=R^{-a+u}\), \(u\le\xi+o(1)\), and let its cardinality be \(R^p\). It suffices to consider \(p\ge3\xi/4\). With \(L=R^{1-a+u}, S=R^{1-a}\), all differences in the section have length \(O(L)\), distance \(O(S)\) from the core tangent line and radial coordinate \(O(L^2/R^{1-\gamma})\) relative to the section through one chosen point. Indeed \(L^2/R\ll S\), and the radial coordinate equals the negative of the squared chord length divided by twice the section radius. The two-dimensional minors of differences are \(O(LS)\). Expansion along the radial coordinate bounds each tetrahedral determinant by \(O(L^3S/R^{1-\gamma})\). A maximal independent triple encloses all the differences in its centred parallelepiped, up to an absolute factor. For a spanning subset F2 thus gives
\[
 R^p\ll R^{o(1)}
 \left(1+R\left(\frac{L^3S}{R^{1-\gamma}R^{h}}\right)^{1/3}\right),
 \qquad 3p\le \gamma-\tfrac25+3u-h+o(1).                        \tag{2}
\]
A nonspanning subset costs \(R^{o(1)}\) by E5. In (2), \(\gamma\ge2/5-3\xi/4-o(1)>0\). Write the unit-coordinate hyperplane equation \(\langle\nu,q\rangle=c\ge0\), \(|\nu|=1\). Then \(1-c^2\asymp R^{-2\gamma}\), \(|q-\nu|\ll R^{-\gamma}\), \(|P_{\Pi_y^\perp}q|\ll e\). Hence \(\alpha=|P_{\Pi_y}\nu|\asymp1\) and
\[
 |\alpha\cos(\theta_y(q)-\theta_n)-c|\ll e(R^{-\gamma}+e).
\]
For \(\ell\) greater than a sufficiently large constant times \(e\), the section diameter and the Lipschitz bound for phase give \(\ell\ll R^{-\gamma}\). On a monotone cosine arc the endpoint values differ by at least \(1-\cos\ell\gg\ell^2\). Thus \(\ell^2\ll e R^{-\gamma}\), \(\gamma\le a-2u+o(1)\). Equation (2) implies \(p\le2/5+u/3+o(1)\). This also dominates \(3\xi/4\), \(195\xi/226\) and \(a/4\). The interval of length \(CW\) is covered by \(O_C(1+R^{1/5-\xi})\) admissible packets. First take \(\limsup_{t\to\infty}\), then \(\xi\uparrow1/5\); \((2/5+1/15)/4=7/60\). \(\square\)

[PROVED] For \(p,p'\in D_t\) put
\[
 d_t^\uparrow(p,p')=
 \min_{\substack{q,v\in\mathscr Q_t\\\pi(q)=p,\ \pi(v)=p'}}|q-v|.
\]
For \(C>0\) fixed and \(e\le b\le 2\),
\[
 \sup_{p\in D_t}\#\{p'\in D_t:|p-p'|\le b,\ d_t^\uparrow(p,p')\le CW\}
 \ll_C N^{7/60+o(1)}
       (1+\min(b,W)/e)^2.                                          \tag{3}
\]
For \(\mathcal R_j,i,H,K_H,P_j^*\) of G3–G5, \(J=N^{5/13}\), set \(u=t+1\) and
\[
 P_j^{\rm far}=
 \sum_{\substack{(p,p')\in\mathcal R_j\\
 d_u^\uparrow(p,T^{i(p,p')}p')>W}}
 K_H(\phi_p-\phi_{p'}).
 \qquad
 \max_j|P_j^*-P_j^{\rm far}|\le N^{119/156+o(1)}.                \tag{4}
\]
For each \(p\) let \(\Phi_p\subset\mathbb R/2\pi\mathbb Z\), \(|\Phi_p|\le M\). In (4) one may delete all pairs for which
\[
 \min_{\substack{\phi\in\Phi_p,\ v,w\in\mathscr Q_u\\
                  \pi(v)=p,\ \pi(w)=T^{i(p,p')}p'}}
        |v\exp(k\phi)-w|\le W .
\]
Their total absolute kernel mass is \(\le M N^{119/156+o(1)}\); \(M\le N^{1/156-\epsilon}\) gives \(\le N^{10/13-\epsilon+o(1)}\).
Put \(e_G=J^{-1}\) and
\[
 D_x(e_G)=\inf_{0\ne a_0\in\mathfrak o^3}
 |a_0||a_0^\bullet|\left(e_G+\frac{|a_0\times x|}{|a_0|}\right).
\]
Let \(T_j(\Phi)\) be the same absolute kernel mass restricted to rows \(p\) with \(|p-x|\le C e_G\log(2N)\) for some \(x\) satisfying \(D_x(e_G)>N^{-3/13}\). Then
\[
 \max_j T_j(\Phi)\le M N^{293/390+o(1)},
 \qquad M\le N^{7/390-\epsilon}
 \ \Longrightarrow\ \max_jT_j(\Phi)\le N^{10/13-\epsilon+o(1)}.    \tag{4a}
\]
A row with \(D_p(e_G)>N^{-3/13}\) qualifies by taking \(x=p\); \(D_x(e_G)\le N^{-3/13}\) gives the G5 target cap exponent \(5/13\) at \(x\) by C1.

*Proof.* The Hopf map is \(2\)-Lipschitz, so \(|p-p'|\le2CW\) in (3). Cover the projected cap by \(O_C((1+\min(b,W)/e)^2)\) chordal \(e\)-caps. Fix one of the eight signed lifts over \(p\). In each small cap the lifts within \(CW\) of it have pairwise distance \(\le2CW\); their core projections have lengths \(1-O(e^2)\), so their phases lie in an interval of length \(O_C(W)\). Apply (1) and sum. For (4), both states after the selected rotation belong to \(D_u\) by the parity-ball state identity and Q1. The spherical metric away from the poles on the G5 bands gives \(|p-T^ip'|\ll(\log N)/J\). Use (3) at depth \(u\), allowing fixed multiples in \(e,W\), and sum over eight rotations. There are at most \(N^{8/13+o(1)}\) first states per band: the distinct \(Z=(\sqrt2)^tp_3\) have spacing \(\ge1/(2\sqrt N)\) by the integral norm and conjugate sphere; each level has \(N^{o(1)}\) states by the binary norm equation. Now \(\|K_H\|_\infty\ll1\) and
\[
 \tfrac8{13}+2(\tfrac25-\tfrac5{13})+\tfrac7{60}
 =\tfrac{119}{156}=\tfrac{10}{13}-\tfrac1{156}.
\]
For each \(\phi\), the same covering and phase estimate hold with the fixed lift \(v\) replaced by \(v\exp(k\phi)\), since \(\pi(v\exp(k\phi))=p\). Sum over \(\Phi_p\) before summing over \(p\).

For (4a), each covering cap centre \(y\) has \(|y-x|\ll_C e_G\log(2N)\). In the proof of (1), \(y\) is this centre and \(h\) is the height exponent of the primitive normal \(n\). The fixed global dual order lies in \(c_1^{-1}\mathfrak o^4\) for a fixed positive integer \(c_1\). Thus \(a_0=c_1^2 n k\bar n\in\mathfrak o^3\setminus\{0\}\), since the Hamilton product is integral in the basis \(1,i,j,k\), and \(|a_0||a_0^\bullet|=c_1^4(|n||n^\bullet|)^2\). The Hopf image of either choice of \(\nu\) is \(a_0/|a_0|\). A point \(q\) of the section has \(|q-\nu|\ll R^{-\gamma}\), \(|\pi(q)-y|\le e\). Therefore
\[
 R^{-12/13+o(1)}=N^{-3/13}
 <D_x(e_G)\ll R^{2h}(R^{-\gamma}+e_G\log(2N)),\qquad
 h\ge\tfrac12(\min(\gamma,20/13)-12/13)-o(1).
\]
The depth change \(t\mapsto t+1\) in (4) changes \(R\) by a bounded factor. Write \(p_{\rm sec}\) for the cardinality exponent of a long monotone phase arc in (2); its phase-diameter parameter satisfies \(\gamma\le8/5-2u+o(1)\). If \(\gamma\le20/13\), then
\[
 p_{\rm sec}\le u+\tfrac13(\gamma/2+6/13-2/5)+o(1)
 \le \tfrac23u+\tfrac13(2/5+6/13)+o(1)
 \le 82/195+o(1).
\]
If \(\gamma>20/13\), then
\[
 p_{\rm sec}\le \tfrac13u+\tfrac13(6/5-4/13)+o(1)<82/195+o(1).
\]
Short arcs cost \(R^{2/5+o(1)}\); the small-section and nonhyperplane bounds in (1) are also \(\le R^{82/195+o(1)}\). Cover \(CW\) by the admissible packets of (1) and take \(\xi\uparrow1/5\), obtaining \(N^{41/390+o(1)}\) per translated interval and critical cap. Then \(8/13+2/65+41/390=293/390\). C1 gives \(1+Ne_G N^{-3/13}\ll N^{5/13}\).
\(\square\)

[PROVED] Let \(0<\eta<1/20\), \(c=195/226\), \(W_\eta=N^{-2/5+\eta}\), \(J=N^{5/13}\). Fix a G5 row \(p\), a rotation index \(i\), and a cover by critical caps of the \(O(J^{-1}\log N)\)-ball about \(p\) at depth \(t+1\). In each covering cap partition the Hopf phase into intervals of length \(\asymp W_\eta\). For each interval \(I\) there is a family \(\mathcal H_I\) of \(O_\eta(1)\) affine hyperplanes with the following bound. In each row, rotation and covering cap select at most \(M\) intervals, allowing selection after observing all pair data. Delete the G5 pairs having a witness \(w\) over \(T^ip'\) in a selected interval of the corresponding cap whose numerator lies outside \(\bigcup\mathcal H_I\). The total absolute kernel mass deleted in one band is
\[
 \ll M N^{42/65+c\eta+o(1)} .
\]
Thus \(M\le N^{8/65-c\eta-\varepsilon}\) costs \(N^{10/13-\varepsilon+o(1)}\). This deletion and (4), (4a) may be taken in union.

*Proof.* At \(\xi=4\eta\) choose fixed \(D\) in the determinant window. In four quaternion coordinates \(V(Q,P_D)\) is a proper intersection of dimension at most two; the proper two-equation slices in three coordinates are curves. The joint slicing and surface bound of S4ga, R3 verdict 3, counts \(N^{c\eta+o(1)}\) signed lifts off \(\mathcal H_I\). Sum over the selected intervals, \(N^{2/65+o(1)}\) covering caps per row, eight rotations, and \(N^{8/13+o(1)}\) rows. The sum counts every witness at least once; \(\|K_H\|_\infty\ll1\). Subadditivity applies to all three absolute masses. \(\square\)

[PROVED] For any fixed \(C>0\), put
\(\mathcal L_t=\{(p,p')\in D_t^2:p\ne p',\ d_t^\uparrow(p,p')\le CW\}\).
Then
\[
 |\mathcal L_t|\le N^{19/20+o(1)},\qquad
 \max_p\#\{p':(p,p')\in\mathcal L_t\}\le N^{13/60+o(1)}.          \tag{5}
\]

*Proof.* The row estimate is (3) with \(7/60+2(2/5-7/20)=13/60\). For the total, choose projective lifts \(g,h\in\mathcal G_t\), \(g\ne h\). Their quotient \(k=g^{-1}h\) has even tree length \(2s\). Put \(S=2^s\), \(r=(\sqrt2)^s\). Write its quaternion numerator as \(A+B_1i+B_2j+B_3k_0\) of norm \(S\), \(k_0=ij\), choosing the sign near \(1\) after division by \(r\). The coordinates belong to \(\tfrac12\mathfrak o\). For \(U=r-A\) the two sphere equations and the distance give
\[
 0<U\ll_C rW^2,\quad |U^\bullet|\ll r,\qquad
 |B_1|\ll_C rW,\quad |B_1^\bullet|\ll r .
\]
Distinct half-integral elements with conjugate bounded by \(O(r)\) have spacing \(\gg1/r\), including comparison with zero. Thus there are \(O_C(SW^2)\) nonzero \(U\), and a nonempty range has \(SW^2\gg_C1\), so \(B_1\) has \(O_C(SW)\) possibilities. For each choice of \(A,B_1\), E5 bounds the integral numerators of norm \(n_{2s}=S\) on the affine plane with those two coordinates by \(N^{o(1)}\). Every eligible \(k\) has \(O(N/S)\) lifts \(g,gk\) in the ball: \(g^{-1}v_0\) lies at distance \(\le t-s\) from the midpoint of \([v_0,kv_0]\) in the trivalent tree, and \(v_0\) has stabilizer of order 24. Sum \(N^{o(1)}(N/S)S^2W^3\) over dyadic \(S\le N\). Since \(N^2W^3=N^{19/20}\), (5) follows. \(\square\)

[PROVED] For the fixed-source orbit \(D_t\), \(2\le J\le\sqrt N\), let \(H_J\) be the longitude average about \(x\) of the kernel of sixteen successive probability averages over geodesic \(1/J\)-caps (K1). Put
\[
 u_p=x\cdot p,\quad q_t=2N-1,\quad
 K_{m,t}(x,y)=\frac{2m+1}{24}\sum_{g\in\mathcal G_t}P_m(x\cdot gy),\quad
 B_t=1+\sup_{\substack{x,y\in S^2\\ m\ge2,\ 2\mid m}}
                  \frac{|K_{m,t}(x,y)|}{2m+1}.
\]
Uniformly for \(x\in S^2\),
\[
\begin{aligned}
 0\le \sum_{(p,p')\in\mathcal L_t}H_J(u_p,u_{p'})
 &\ll N^{o(1)}(J N^{13/12}+J^2N^{13/60} B_t),\\
 0\le\sum_{p\in D_t}H_J(u_p,u_p)
 &\ll N^{o(1)}(NJ+B_t J^2).
\end{aligned}                                                       \tag{6}
\]
With \(R_t^*(x)\) as in R1, define \(R_t^{\rm far}(x)\) by deleting its terms in \(\mathcal L_t\). At \(J=N^{4/11}\),
\[
 B_t\le N^{1/2+o(1)}\quad\Longrightarrow\quad
 0\le R_t^*(x)-R_t^{\rm far}(x)
 \le N^{191/132+o(1)},\qquad 191/132=16/11-1/132.                \tag{7}
\]
For \(J=N^b,\ 0<b\le1/2\), define
\[
 S_{\rm far}(x)=
 \frac1{36}\!\!\sum_{\substack{p,p'\in D_t,\ p\ne p'\\
                              (p,p')\notin\mathcal L_t}}
 H_J(u_p,u_{p'})-q_t^2,\qquad
 d(b)=\min\{1/2-1/(12b),\ 17/(60b)-1/2\}.
\]
For \(0\le\delta\le d(b)\),
\[
 B_t\le N^{1/2+o(1)}\quad\Longrightarrow\quad 2^{-16} E_t(J;\hat z,x)\le
 S_{\rm far}(x)+N^{1+o(1)}J^{3/2-\delta},
 \qquad d(2/5)=5/24,\quad d(4/11)=13/48.                         \tag{8}
\]

*Proof.* With \(\theta=\arccos u_p\), \(\theta'=\arccos u_{p'}\), the unaveraged kernel is bounded by \(O(J^2)\) and supported on \(d\le16/J\). Thus \(|\theta-\theta'|\le16/J\) on its support. If \(\sin\theta\ge 40/J\), then \(\sin\theta'\asymp\sin\theta\) and the longitude integral is restricted by \(2\sin\theta\sin\theta'(1-\cos\phi)\ll J^{-2}\). Consequently \(0\le H_J\ll J/r_p\), \(r_p=\max(J^{-1},\sin\theta)\). For \(J^{-1}\le r\le1\),
\[
 \#\{p:\sin\theta\le r\}\ll Nr^2+B_t .
\]
Indeed for \(r\le1/2\), \(r^2\) times the sum of the north and south spherical Poisson kernels with parameter \(1-r\) majorizes the two caps up to an absolute constant. Its constant term costs \(O(Nr^2)\) and its positive even degrees cost \(O(B_t r^2\sum_{\ell\ge1}(2\ell+1)(1-r)^\ell)=O(B_t)\). Its odd degrees vanish. For \(r>1/2\) use \(|D_t|=6q_t\).

On a dyadic shell \(r_p\asymp r\), (5) bounds the pair count by \(N^{o(1)}\min(N^{19/20},\,N^{73/60}r^2+N^{13/60}B_t)\). Use \(\min(A,B+C)\le\sqrt{AB}+C\) and \(r^{-1}\le J\). The exponent \((19/20+73/60)/2=13/12\) yields the first part of (6) after summing \(O(\log N)\) shells. For the diagonal the shell cost is \(N^{o(1)}J(Nr+B_t/r)\). If \(B_t\le N^{1/2+o(1)}\), at \(J=N^{4/11}\) the two off-diagonal exponents are \(191/132\) and \(953/660<191/132\). The deletion for \(R_t^*\) is a sub-sum of this nonnegative kernel mass with the factor \(1/36\). Finally K2's compact-kernel identity gives \(2^{-16}E_t\le36^{-1}\sum H_J-q_t^2\): its spectral multipliers are sixteenth powers of the cap mean multipliers, each at least \(2^{-16}\) through degree \(J\). Removing the diagonal and \(\mathcal L_t\) costs (6). The inequalities \(J N^{13/12},J^2 N^{43/60}\le NJ^{3/2-\delta}\) give (8) under its premise. \(\square\)

[PROVED] For arbitrary \(x,y\in S^2\), \(J\ge2\), \(u_g=x\cdot gy\), define
\[
\begin{aligned}
 L_J(u,v)&=\sum_{\substack{2\le j\le J\\2\mid j}}(2j+1)P_j(u)P_j(v),\\
 d_{\rm proj}(g,h)&=\min_\pm|\widehat g\pm\widehat h|,\qquad
 \mathcal W_t(C)=\{(g,h)\in\mathcal G_t^2:0<d_{\rm proj}(g,h)\le CW\},\\
 E^{\rm far}_t(J;x,y)&=\frac{1}{24^2}\!
 \sum_{\substack{g,h\in\mathcal G_t\\d_{\rm proj}(g,h)>CW}}L_J(u_g,u_h).
\end{aligned}
\]
Here \(\widehat g,\widehat h\) are arbitrary unit quaternion representatives. Then
\[
\begin{aligned}
 \sum_g L_J(u_g,u_g)&\ll (1+\log J)N^{o(1)}(NJ+B_t J^2),\\
 \sum_{(g,h)\in\mathcal W_t(C)} |L_J(u_g,u_h)|
 &\ll (1+\log J)N^{o(1)}
 \min\{N^{19/20}J^2,\ N^{13/12}J+N^{13/60}B_tJ^2\},\\
 E_t(J;x,y)-E_t^{\rm far}(J;x,y)
 &=24^{-2}\left(\sum_g L_J(u_g,u_g)+\sum_{\mathcal W_t(C)}L_J(u_g,u_h)\right).
\end{aligned}                                                        \tag{9}
\]
For \(J=N^b,\ 0<b\le1/2,\ 0\le\delta\le d(b)\),
\[
 B_t\le N^{1/2+o(1)}\quad\Longrightarrow\quad
 \sup_{x,y}|E_t(J;x,y)-E_t^{\rm far}(J;x,y)|
 \le N^{1+o(1)}J^{3/2-\delta}.                                     \tag{10}
\]

*Proof.* The parity-ball Hecke identity gives
\(K_{j,t}(x,y)=(2j+1)24^{-1}\sum_gP_j(u_g)\). Expanding its squares over positive even degrees gives the equality of (9). For \(0\le d\le 1/J,\ j\le J\), the cap multiplier \(b_j\) of K1 satisfies \(b_j\ge1/2\) (K2); it is the mean of \(P_j(\cos d)\) on this cap. Positivity of every term on the diagonal of the smoothed Legendre expansion gives
\[
 0\le L_J(u,u)\le 2^{16}H_J(u,u)
 \ll \frac{J}{\max(J^{-1},\sqrt{1-u^2})}.
\]
Cauchy–Schwarz and the arithmetic-geometric mean bound \(|L_J(u,v)|\) by \((L_J(u,u)+L_J(v,v))/2\). The relation \(\mathcal W_t(C)\) is symmetric. Its total count is bounded by the quotient proof of (5) directly on words. Its row count is \(O(N^{13/60+o(1)})\) by (3) applied at the pole \(k\): for fixed \(g\), every admissible \(h\) projects into the \(O(W)\)-cap about \(gk\), with at most four words per pole image. These are bounds on \((g,h)\) independently of \(y\).

The two-cap Poisson estimate in the proof of (6) holds for the word count at arbitrary \(y\), with the same \(B_t\) and constant moment \(q_t\). Thus \(\#\{g:\sqrt{1-u_g^2}\le r\}\ll Nr^2+B_t\). Repeat the shell sums in (6), using the symmetric bound for \(|L_J|\) to place the weight on the first word. The additional bound \(N^{19/20+o(1)}J^2\) follows directly from the uniform kernel bound and the total word count. Under the premise of (10) the diagonal satisfies \(NJ+B_tJ^2\le N^{1+o(1)}J\), and (8) gives the two off-diagonal inequalities. \(\square\)

[PROVED] The bound \(B_t\le N^{1/2+o(1)}\) implies that, uniformly for \(2\le J\le N^{2/5}\), \(x,y\in S^2\),
\[
\begin{aligned}
 \sum_{\mathcal L_t}H_J(u_p,u_{p'})
 +\sum_{\mathcal W_t(C)}|L_J(u_g,u_h)|
 &\le JN^{13/12+o(1)},\\
 \sup_{x,y}|E_t(N^b;x,y)-E_t^{\rm far}(N^b;x,y)|
 &\le N^{1+o(1)}J^{3/2-\delta}
 \quad\left(J=N^b,\quad
 0\le\delta\le\frac12-\frac{1}{12b},\quad 0<b\le\frac25\right).
\end{aligned}                                                        \tag{11}
\]
In particular \(\delta=1/4\) is admissible in (11) on \(1/3\le b\le 2/5\), and \(\delta=7/24\) at \(b=2/5\).

*Proof.* For \(N^{-2/5}\le r\le1\),
\[
 \sup_{x,y}\#\{g\in\mathcal G_t:|gy-x|\le r\}
 \le N^{1+o(1)}r^{3/2}.                                            \tag{12}
\]
Indeed fix \(0<\mu\le1/10\), \(a_\mu=2/5+\mu/4,\ c_\mu=2/5-\mu/11\). Choose \(k\) within \(O(1)\) of \(a_\mu^{-1}\log_2(1/r)\), rounding down and decreasing by a constant for the chordal and tube radius conversion, with \(0\le k\le t\). For bounded \(k\) use \(|\mathcal G_t|\ll N\). For unbounded \(k\) the cap test on words of length \(\le k\) lies in a great-circle tube at the admissible radius in Theorem \(\mathrm{rate52}\); its uniform count is \(\le 2^{c_\mu k+o_\mu(k)}\). For words of length \(>k\), split each reduced word before its last \(k\) steps. The trivalent tree supplies \(O(2^{t-k})\) prefixes, including all prefix lengths and their bounded Clifford frames. Each prefix rotates the target cap. Including the shorter words, the count is at most \(N^{1+o_\mu(1)}r^{(1-c_\mu)/a_\mu}\). Since \((1-c_\mu)/a_\mu\to3/2\) and \(-\log_N r\le2/5\), the successive limits give (12).

Use the dyadic shells from (6) and (9). At \(r\ge N^{-1/3}\), the assumed bound on \(B_t\) gives polar error \(N^{43/60+o(1)}J/r\le N^{21/20+o(1)}J\). At \(J^{-1}\le r\le N^{-1/3}\), (12) at both poles and the row estimate \(N^{13/60+o(1)}\) give a shell cost
\[
 N^{73/60+o(1)}J r^{1/2}\le N^{21/20+o(1)}J .
\]
The other term in (6) and (9) is \(N^{13/12+o(1)}J\), and \(21/20<13/12\). The word diagonal costs \(N^{1+o(1)}J\) in this range. \(\square\)

[PROVED] For \(0\le\eta\le1/20\), put \(W_\eta=N^{-2/5+\eta}\). Write \(\mathcal L_{t,\eta},\mathcal W_{t,\eta}(C),E_{t,\eta}^{\rm far},R_{t,\eta}^{\rm far}\) for \(\mathcal L_t,\mathcal W_t(C),E_t^{\rm far},R_t^{\rm far}\) with \(W_\eta\) in place of \(W\). Uniformly for \(2\le J\le N^{2/5}\), \(x,y\in S^2\),
\[
\begin{aligned}
 \sum_{\mathcal L_{t,\eta}}H_J(u_p,u_{p'})
 +\sum_{\mathcal W_{t,\eta}(C)}|L_J(u_g,u_h)|
 &\le JN^{1+23\eta/9+o(1)},\\
 \sum_{p\in D_t} H_J(u_p,u_p)+\sum_{g\in\mathcal G_t} L_J(u_g,u_g)
 &\le JN^{1+o(1)},\\
 \sup_{x,y}|E_t(J;x,y)-E_{t,\eta}^{\rm far}(J;x,y)|
 &\le JN^{1+23\eta/9+o(1)} .
\end{aligned}                                                       \tag{13}
\]
Thus for \(J=N^b,\ 0<b\le2/5,\ 0\le\delta\le1/2-23\eta/(9b)\), the right side of (13) is \(\le N^{1+o(1)}J^{3/2-\delta}\).
For \(\eta=0\) this includes \(\delta=1/2\) throughout \(2\le J\le N^{2/5}\).
For \(\eta=1/20\), the bound in (13) is \(JN^{203/180+o(1)}\), admitting \(\delta=7/60\) throughout \(1/3\le b\le2/5\) and \(\delta=13/72\) at \(b=2/5\).
For \(J=N^{4/11}\) and \(\eta=3/100\),
\[
 W_\eta=N^{-37/100},\qquad 0\le R_t^*(x)-R_{t,\eta}^{\rm far}(x)
 \le JN^{323/300+o(1)}=N^{16/11-47/3300+o(1)}.                   \tag{14}
\]
The deletion in (14) costs \(\le N^{16/11+o(1)}\) for every \(\eta\le9/253\).

*Proof.* The proof of (12) uses only the all-source tube bound of \(\mathrm{rate52}\) and word prefix counting. With \(A=4/5+3\eta,\ B=1/10+7\eta/3\), the proof of (5) gives total and row counts \(N^{A+o(1)},N^{B+o(1)}\), for both the word and state relations. Indeed (1)'s proof at \(\xi=4\eta\) gives at most \(N^{1/10+\eta/3+o(1)}\) per critical cap and phase interval of length \(O(W_\eta)\), using \(\xi\uparrow1/5\) at the upper endpoint and the fine-cell fourth moment of 26Y at \(\eta=0\). Each row needs \(O(N^{2\eta})\) such caps. The quotient trace and binary norm estimate gives total \(\le N^{2+o(1)}W_\eta^3\).

Use the diagonal and symmetric kernel bounds preceding (9). Each shell \(r=\max(J^{-1},\sin\theta)\) with dyadically comparable values of \(r\) has \(\ll N^{1+o(1)}r^{3/2}\) first indices by (12) at both poles. For either relation its kernel mass on first-index shells, with the symmetric sharp-kernel weight placed on the first index, is bounded by
\[
 N^{o(1)}\frac Jr\min(N^A,N^{1+B}r^{3/2})
 \le J N^{(A+2(1+B))/3+o(1)}
 =J N^{1+23\eta/9+o(1)}.
\]
The diagonal costs \(N^{1+o(1)}Jr^{1/2}\) per shell. Sum the \(O(\log N)\) shells and apply the equality of (9) with \(W_\eta\). At \(\eta=3/100\) the total and row exponents are \(89/100,17/100\). Their shell exponent is \(323/300\), and \(16/11-4/11-323/300=47/3300\). The endpoint \(\eta=9/253\) solves \(4/11+1+23\eta/9=16/11\). \(\square\)

[PROVED] For \(8\mid t\) and either scalar pole control \(\mu\in\{\mu_{2I},\mu_{\rho_t}\}\) in the state-mass normalization,
\[
 \mu(\{\hat z\})\ge N^{1/2-o(1)}
 \quad\Longrightarrow\quad
 \sup_{|I|\le W}\widetilde\mu\{q:\pi(q)=\hat z,\ \theta_{\hat z}(q)\in I\}
 \ge N^{3/20-o(1)}> N^{7/60+o(1)}
\]
for every positive lift \(\pi_*\widetilde\mu=\mu\).

*Proof.* The pole atoms are proportional to \(\sqrt N\) and \(1+3c\sqrt N/(t+3)\), respectively, with fixed \(0<c<1\). Partition their phase circle into \(O(W^{-1})\) intervals and use \(1/2-7/20=3/20\). \(\square\)
