[PROVED] Let \(N=2^t,\ 3/8\le a\le2/5,\ A_0=a-1/4\), and put
\[
 0<w<15A_0/67,\qquad b=3/4-a-w,\qquad S=A_0+3w,\qquad P=S/4 .
\]
Use the doubled norm-shell numerators \(Z_J\), real plane \(\Pi\), projected phase \(\theta\), and transverse coordinate \(Y\) of \(\mathrm{transverse.md}\), with \(|Y|\le C N^{-a}\) and \(|J|\le C N^{-b}\). Uniformly in \(\Pi,J\), there are \(O_{a,w,C}(1)\) surface divisors of bounded degree and polynomial two-place coefficient height on the shell missing \(\le N^{P+o(1)}\) points of \(Z_J\). The mass in \(Z_J\) outside \(O_{a,w,C}(1)\) affine hyperplanes is also \(\le N^{P+o(1)}\). In particular the same lists apply to the restrictions of \(Z_J\) to all its critical subcaps.

*Proof.* Take nested rectangles in \((Y_1,Y_2,\theta)\). At level \(s\) their three sides are comparable to
\[
 N^{-a-s},\qquad N^{-a-s},\qquad N^{-b-2s}.
\]
Use a fixed mesh of maximum step \(h>0\) from zero to \(w/3+h\), with \(h\) sufficiently small in \(a,w\). Use successive equal subdivisions in each direction with the ceilings of the side ratios and assign shared boundaries to one child. One may first enlarge \(J\) to length comparable to \(N^{-b}\). The number of nodes is \(O_h(N^{4s})\). Among the \(N^{4\Delta s+o(1)}\) children of an interior node, the factors from the transverse squares and the phase intervals are each \(N^{2\Delta s+o(1)}\).

In the first-place frame at the node midpoint the difference widths divided by the shell radius are
\[
 O(B_s^2),\quad O(B_s),\quad O(e_s),\quad O(e_s),\qquad
 B_s=N^{-b-2s},\quad e_s=N^{-a-s}.
\]
Indeed \(b+2s\le a+s\) and \(N^{-a}B_s^2\ll e_s\); the radial displacement and the change of transverse frame are bounded as in the first chart calculation of \(\mathrm{transverse.md}\). At the conjugate embedding use the full sphere. For a degree-\(D\) full monomial determinant \(\Delta\) as in (2) there, and a full-rank node's decreasing squared-width exponents \(t_i\) in the integral coordinates, one obtains
\[
 \log_N|\mathrm N\Delta|\le (w-3s)D^4/6+O(D^3)+o_D(1)\quad(\Delta\ne0),
 \qquad \sum t_i\le S_s+o(1),\quad S_s=S-8s.                         \tag{1}
\]
In the monomial upper bound replace \((b,a+y)\) by \((b+2s,a+s)\); in the covolume use \(2-3(b+2s)-2(a+s)\). The lower norm of a nonzero integral element is one. Thus a fixed sufficiently large degree gives a complete surface cover at the leaves. At every node, affine rank at most three permits replacement by one hyperplane section as in the same proof.

Write \(Q_s=P-4s\). In a full-rank node, fixing the last two integral coordinates cuts out a real affine two-plane. By (H3) and E5 the entire node has at most \(N^{t_3+t_4+o(1)}\) points. If \(t_3+t_4\le Q_s\), charge the whole node to the uncovered points and use an empty list. Such charges sum to \(N^{P+o(1)}\) over all levels. Otherwise
\[
 t_2\le (S_s-Q_s)/2+o(1)=(S-P-4s)/2+o(1).
\]
Apply the prime-flag determinant proved in \(\mathrm{transverse.md}\), (2)–(4), using (1) for its archimedean estimate. Explicitly, in that proof choose
\[
 \kappa=\tfrac23(w-3s)_++h,\qquad
 z=2\kappa+(t_2-\kappa)_+/4+h .
\]
The argument only needs \(\kappa>2(w-3s)_+/3\) and a bound for proper sections in one smooth residue class strictly below \(N^{z-2\kappa}\). The latter follows from the first entry in \(\mathrm{transverse.md}\), (3), also at \(\kappa=0\) before choosing the prime. Hence the divisors of bounded leaf generator degree with more than \(N^z\) points in the parent have bounded total degree. Retain these among the children's lists. The discarded mass from all other entries is \(O_h(N^{4s+4h+z})\) on this level. For \(0\le s\le w/3+h\),
\[
 4s+4h+z\le \max\left\{\tfrac43 w,\ \tfrac76 w+\tfrac{S-P}{8}\right\}+O(h)+o(1).
\]
Indeed \(4s+2\kappa=4w/3+O(h)\) and \(4s+7\kappa/4+(S-P-4s)/8=7w/6+(S-P)/8+O(h)\). Both entries are strictly less than \(P\): the second inequality is \(112w<15S\), equivalent to \(67w<15A_0\), and the first is \(7w<3A_0\). This also gives \(Q_s>0\) for small \(h\). The finite number of levels and the checked S4al bound \(N^{S/4+o(1)}\) per surviving nonlinear divisor in the root coordinates give the assertions. \(\square\)

[PROVED] The first assertion also holds with all transverse gluings performed at fixed phase intervals of length \(\asymp N^{-b-2w/3}\), before gluing those intervals.

*Proof.* Write the node side lengths as \((N^{-a-y},N^{-a-y},N^{-b-\phi})\). From the root to the leaves first increase \(\phi\) from zero to \(2w/3\) at \(y=0\), then increase \(y\) from zero to \(w/3+h\) at \(\phi=2w/3\), in steps \(\le h\). In reverse order, each fixed phase interval first joins \(N^{2w/3+O(h)}\) transverse squares. Through the forest the number of nodes at \((y,\phi)\) is \(O_h(N^n)\), \(n=2y+\phi\). The determinant excess and width sum are \(w-y-\phi\) and \(S'=S-2y-3\phi\). Replace \(Q_s\) by \(P-n\), and \(\kappa\) by \(2(w-y-\phi)_+/3+h\). At a full-rank node with \(t_3+t_4>P-n\) one has \(t_2\le(S'-P+n)/2+o(1)\). For the class cutoff \(z=2\kappa+(t_2-\kappa)_+/4+h\), the strict inequality \(n+z<P\) with mesh slack follows from
\[
 n+2\kappa=\frac{4w}{3}+\frac{2y-\phi}{3}+O(h),\qquad
 n+\frac{S'+14\kappa}{9}=\frac{S+28w/3}{9}
                              +\frac{10(2y-\phi)}{27}+O(h).
\]
Indeed \(n+7\kappa/4+(S'-P+n)/8<P\) is equivalent to \(n+(S'+14\kappa)/9<P\), and \(2y-\phi\le2h\). The root inequalities are precisely those of the preceding proof. The leaf determinant and the two-coordinate alternative are unchanged with these width substitutions. \(\square\)

[PROVED] With \(J\) fixed at every level, the same surface and hyperplane bounds hold for \(0<w<3A_0/16\) using transverse squares and conjugate spherical caps.

*Proof.* Cover the second unit sphere by a fixed number of patches \(|q_i^-|\ge1/2\) of fixed coordinate sign. On each patch the other three coordinates parametrize a graph with bounded derivative. Subdivide their range by nested cubes of side \(N^{-z}\). Each occupied cube lies in a spherical ball of radius \(O(N^{-z})\), by the graph formula on the disk \(\sum_{k\ne i}(q_k^-)^2\le3/4\). Use tangent coordinates about an occupied point of the patch. The radial increment is \(O(N^{-2z})\) by the sphere equation. Simultaneously subdivide the first transverse square to side \(N^{-a-y}\), keeping the full interval \(J\). For the \(O_h(N^{2y+3z})\) nodes the two changes to the determinant and lattice comparisons are
\[
 \begin{aligned}
 \log_N|\mathrm N\Delta|&\le(w-y-2z)D^4/6+O(D^3)+o_D(1),\\
 S_{y,z}&=S-2y-5z .
 \end{aligned}
\]
In fact at the second place the column product acquires \(N^{-(4L+I)z}\) in the notation of \(\mathrm{transverse.md}\), (2), by rotation, translation and monic reduction in one tangent coordinate. The product of the four conjugate linear widths acquires \(N^{-5z}\). The affine substitutions and their inverses in unit coordinates have bounded coefficients at fixed degree at each place.

Fix a small constant \(0<\lambda<1\) and take \(y=\lambda v,\ z=(1-\lambda)v/2\) with \(v\) in a fixed mesh from \(0\) to \(w+h\). The terminal archimedean excess is negative. At a full-rank node use \(\kappa=2(w-v)_+/3+h\) and the class curve exponent \((S_{y,z}-3\kappa)_+/10+o(1)\) of \(\mathrm{transverse.md}\), (3). Equation (4) there, with the new archimedean excess and width sum, bounds the number of retained divisors. The level's discard exponent is at most
\[
 2y+3z+2\kappa+(S-2y-5z-3\kappa)_+/10+O(h).
\]
For \(0\le v\le w\) the argument of the positive part is \(S-2w-z+O(h)>0\). The resulting affine function, up to \(O(h)\), has endpoint values
\[
 S/10+17w/15,\qquad S/10+5w/4+11\lambda w/20 .
\]
The second is larger. Its limit at \(\lambda=0\) is less than \(S/4\) exactly for \(16w<3A_0\). Choose \(\lambda>0\) and then \(h>0\) from this slack. As in (1), take one hyperplane at deficient nodes, sum the charges, combine the bounded number of patch lists, and apply S4al to the full root coordinates for each remaining nonlinear divisor. \(\square\)

[PROVED] For the order-shell count \(U_t^*(a,C)\) of \(\mathrm{transverse.md}\) and the state count \(C_t\),
\[
 \begin{aligned}
 \limsup_{t\to\infty}\log_N U_t^*(a,C)&\le f(a)=(47-54a)/67
 &&(3/8\le a\le2/5),\\
 f(3/8)&=107/268,\qquad f(47/121)=47/121,\qquad
 C_t(CN^{-3/8})\le N^{107/268+o(1)} .
 \end{aligned}                                                        \tag{2}
\]
For \(a=3/8\) and \(0<\gamma<15/536\), the surface lists have the explicit bounds
\[
 |J|\ll N^{-93/268-\gamma},\qquad
 \#\mathcal V_J=O_\gamma(1),\qquad
 \#\bigl(Z_J\setminus{\textstyle\bigcup}\mathcal V_J\bigr)
       \le N^{7/134-3\gamma/4+o(1)}.
\]
The fixed-phase two-place subdivision alone gives \(f_0(a)=179/256-51a/64\), \(f_0(3/8)=205/512\), \(f_0(179/460)=179/460\). In the model of \(\mathrm{thm{:}rate52}\) all \(0<\alpha<121/47\) are rates in every round. The fixed-phase subdivision gives all \(0<\alpha<460/179\).

*Proof.* Sum \(N^{P+o(1)}\) over \(O(N^b)\) packets and use \(\mathrm{sections.md}\), (1), for their hyperplanes with \(\eta=a-b=2a-3/4+w<a/3\), \((2-5a+3\eta)/4=P\). Hence the exponent is
\[
 b+P=11/16-3a/4-w/4 .
\]
At \(a=3/8\) take \(w=15/536-\gamma\). To express the transverse squares in Hopf coordinates, use \(p_v(q)=qv\bar q\), \(v=\bar z_0z_1\) for any orthonormal basis \(z_0,z_1\) of \(\Pi\). Then \(\Pi=z_0\operatorname{span}(1,v)\), and \(p_v(q)\) is constant on its unit circle. In the smooth coordinates \((Y,\theta)\) near this circle the derivative in \(Y\) at \(Y=0\) is a similarity of ratio two onto the base tangent plane: at a unit \(q\), \(d p_v(q)(q u)=q[u,v]\bar q\) for imaginary \(u\), and \(|[u,v]|=2|u|\) for \(u\perp v\). The \(\theta\)-derivative is \(O(|Y|)\) by bounded mixed derivatives and its vanishing at \(Y=0\). Thus on each phase interval of length \(O(N^{-b})\) the motion in the base of a fixed \(Y\) is \(O(N^{-a-b})=o(N^{-2/5})\). At a fixed \(\theta\) the transverse chart and its inverse have bounded derivatives on a fixed small disk, uniformly in the frame. In particular at \(a=3/8\) the transverse forest merges subregions of the same projected cap, which admits a critical-radius cover of size \(O(N^{1/20})\) by area packing.
First take the uniform limsup at fixed \(w\), then \(w\uparrow15A_0/67\) or \(w\uparrow3A_0/16\), respectively. Each state lifts to the parity shell and each projective coset lifts to a great circle. For the Hopf map \(q\mapsto q\mathbf k\bar q\) the base chordal distance to \(x\) equals \(2|P_{\Pi_x^\perp}q|\) for a unit lift. For any fixed point \(a_*=f(a_*)\) in (2), every exact cost-\(j\) count in a coset tube of radius \(O(2^{-a_*j})\) is thus \(\le 2^{a_*j+o(j)}\), also with \(f_0\) in place of \(f\). At resolution \(2^{-L}\), \(\log_2(Q-1)\le L+O(1)\) by grid separation. For \(\alpha<1/a_*\), let \(j_* =\lceil\alpha\log_2(Q-1)\rceil\). Up to this depth, when bounding the cumulative count at \(j\), the terms of cost \(i\le j\) satisfy \(2^{-L}\ll 2^{-a_*i}\). Summing gives cumulative bound \(2^{a_*j+o(j)}\) uniformly in the coset. The cost-weighted sum to \(j_*\) is bounded by \(O(1)+\sum_{j\ge1}2^{-(1/\alpha-a_*)j+o(j)}<\infty\) for \(1\le\alpha<1/a_*\). The given Gibbs lemma and the conditioning and decoding inequalities of \(\mathrm{thm{:}rate52}\) give the rate. Monotonicity gives the smaller positive rates. \(\square\)

[OPEN] With \(U_t(e)\) the supremum of the exact-cost word counts in all radius-\(e\) coset tubes, determine whether
\[
 \exists\,5/16<c\le3/8,\ \epsilon>0:\quad
 C_t(N^{-c})\le N^{3/8-\epsilon}\quad(t\gg1);
 \qquad
 \exists\,5/16<c\le3/8,\ \epsilon>0:\quad
 U_t(N^{-c})\le N^{3/8-\epsilon}\quad(t\gg1).
\]
By radius monotonicity, each existence question is equivalent to its case \(c=3/8\). The missing exponent saving from (2) there is \(13/536+\epsilon\). Does each coarse cap, respectively coset tube, admit a covering up to \(N^{3/8-\delta}\) points by at most \(N^{7/160-\delta}\) hyperplane components and \(N^{1/16-\delta}\) nonlinear components of uniformly bounded degree, for some fixed \(\delta>0\)?

[PROVED] In the comparison by (1), two-coordinate slicing, the class curve estimate (3) in \(\mathrm{transverse.md}\), and root surface allowance \(P=S/4\), the optimized mixed-subdivision exponent at \(a=3/8\) is \(107/268\). The rate supremum from the scalar profile (2), prefix and codimension-two covering inequalities and the cost-weighted entropy comparison is \(121/47\). The two positive pole controls violate (2).

*Proof.* Write \(\kappa_0=2w/3\) at the root. For \(w\ge15A_0/67\) put
\[
 m=(S-4\kappa_0)/9,\quad
 (t_1,t_2,t_3,t_4)=(\kappa_0+4m,\kappa_0+4m,\kappa_0+2m,\kappa_0-m).
\]
Here \(m=(A_0+w/3)/9\le\kappa_0\), all entries are ordered, and their sum is \(S\). Then
\[
 t_3+t_4=2\kappa_0+m,qquad
 \min\{(t_2-\kappa_0)_+/4,(t_3-\kappa_0)_+/2\}=m .
\]
The scalar comparisons permit \(\lfloor N^{2\kappa_0}\rfloor\) classes of \(\lfloor N^m\rfloor\) points per candidate divisor. The class two-coordinate allowance has exponent \(2m\). At equality the width vector is \((42,42,26,2)A_0/67\). The rich-divisor threshold at the root must therefore allow at least \(2\kappa_0+m=(S+14\kappa_0)/9\) in these comparisons. Choosing larger \(\kappa\) cannot decrease \(2\kappa+\min((t_2-\kappa)_+/4,(t_3-\kappa)_+/2)\). Thus for any larger admissible window the resulting discard allowance plus the phase cost is at least
\[
 b+(S+14\kappa_0)/9=3/4-a+A_0/9+10w/27 .
\]
This increases with \(w\). For smaller \(w\) the surface allowance \(b+S/4\) decreases with \(w\). The two meet at \(w=15A_0/67\).

For integer \(j\ge0\) and \(L\ge0\) take the scalar count allowance
\[
 B(j,L)=\max\{1,\ 2^{j-2L},\ 2^{(47j-54L)/67}\}.
\]
Its three slopes in \(j\) lie in \([0,1]\) and its three slopes in \(L\) in \([-2,0]\) on the logarithmic scale. Thus \(B(j,L)\le2^{j-i}B(i,L)\) for \(0\le i\le j\), and \(B(j,L)\le2^{2(L'-L)_+}B(j,L')\). On \(3/8\le a\le2/5\), \(B(j,aj)=2^{jf(a)}\) since \(f(a)\ge\max(0,1-2a)\). Fix \(j\) and \(L=\lfloor47j/121\rfloor\). One symbol of cost zero and \(2^L-1\) symbols of cost \(j\) respect the cumulative allowances \(B(i,L)\) for every \(i\), since \(B(j,L)\ge2^L\). A uniform symbol copied to the output gives information \(L\) and expected cost \(j(1-2^{-L})\). Consequently \(I\le \alpha^{-1}\mathbb E k+O_\alpha(1)\) from these scalar constraints forces \(\alpha\le121/47\). This configuration concerns only the indicated inequalities.

For either pole control and \(8\mid t\), its mass at \(\mathbf k\) is at least \(N^{1/2-o(1)}\), by the given control formulas. Every positive lift counts this mass over the core \(\operatorname{span}(1,\mathbf k)\). Since \(f(3/8)<1/2\), (2) fails there. \(\square\)
