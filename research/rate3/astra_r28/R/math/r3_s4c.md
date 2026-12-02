[PROVED] For S4c use \(N\)-exponents \(a=2/5,\ \eta=3/250,\ s=a-\eta=97/250,\ e=N^{-a},\ B=N^{-s},\ \epsilon_0=1/10000\). Write \(w\) for the doubled numerator, \(R,R'\asymp N^{1/4}\) for the doubled radii. Thus \(4a=a_0=8/5,\ B^2/e=N^{-47/125}\), and \(B\gg e\). In the R1 frame, packet differences have widths \(O(RB^2,RB,Re,Re)\) and conjugate size \(O(R')\). For integral forms use these lengths as the diagonal scale factors, with conjugate scale \(R'\). The transformed dual-coordinate lattice has covolume
\[
 (\sqrt8)^4 R^4(R')^4 B^3e^2\asymp N^{2-3s-2a}=N^{3\eta}.
\]
Equation (L) proves packets (2) for these maps and for any rank \(d\) as stated there. In a full affine-rank packet choose independent forms \(u_j\) at nondecreasing \(\lambda_j\) and set \(z_j=\langle u_j,w-w_0\rangle\in\mathfrak o\). The scale choice gives
\[
 |z_j|+|z_j^\bullet|\ll\lambda_j,\qquad
 \prod_{j=1}^4\lambda_j^2\ll N^{3\eta}.
 \tag{3}
\]
Some difference pairs nontrivially with \(u_1\), hence \(1\le|\mathrm Nz_1|\ll\lambda_1^2\) for one point. Thus \(h_j=\max(1,\lambda_j)^2\) satisfy \(1\le h_1\le\cdots\le h_4\) and \(P=\prod h_j\ll N^{3\eta}\).

[PROVED] By H3 there are \(O(h_1)\) slices \(z_1=c\). The affine coordinate map is invertible over \(K\), so the sphere equation has the same positive definite ternary quadratic part in every slice at each embedding. A nonsingular real section is an ellipsoid. In unit coordinates, evaluation of a vanishing quadratic at \(\pm e_i\) kills the linear part and equates the diagonal coefficients to minus the constant, and evaluation at \((e_i+e_j)/\sqrt2\) kills the cross coefficients. Thus a quadratic vanishing on the ellipsoid is proportional to its defining equation. Proportional slices \(G_c=\beta S_c\) have common \(\beta\in K\) fixed by a diagonal coefficient. Each \(z_1-c\) divides \(0\ne G-\beta S\), of degree \(\le2\), so there are at most two such slices. Each remaining nonsingular slice has \(O_\epsilon(H^{1/2+\epsilon})\) points off two planes by S4c (C), \(H\asymp\max(2,\lambda_4)\). Each plane contributes \(U_t\) by E5 after the inverse affine map and division by two. Empty and singleton sections satisfy the same bound. With \(\epsilon=1/50,\ v=(1/2+1/50)/2=13/50\), the total outside the exceptional hyperplanes is
\[
 \ll N^{o(1)} h_1 h_4^v
 \le N^{o(1)}P^{(1+v)/4}
 \le N^{189\eta/200+o(1)} .
\]
Indeed \(P\ge h_1^3h_4,\ (h_4/h_1)^{(1-3v)/4}\ge1\). A packet of affine dimension \(\le3\) needs just one hyperplane. For the whole packet the E1 exponent sum in \(R\)-units is \(2a_0+3(4s)=8-12\eta=7.856<8\). The decomposition follows from the fourteen-column minors and the slices in (3).

[PROVED] Suppose \(E\) spans \(\langle n,w\rangle=m_H\) with \(n\in\mathfrak o^4\) primitive, \(h=|n|\,|n^\bullet|\). Write \(r\in(0,1]\) for its section radius divided by \(R\). In (V) use \(L\asymp RB,\ S\asymp Re\), physical section radius \(Rr\). Here \(L^2/R\ll S\). The pair-area, triple-volume and radial-coordinate bounds give
\[
 V_*\ll R^3\min(Be^2,B^3e/r).
\]
The maximal-triple argument proving (F) for doubled points gives
\[
 |E|\ll N^{o(1)}\left(1+
 \left\{\frac{N^{3/2}}{h}\min(Be^2,B^3e/r)\right\}^{1/3}\right),
 \tag{4}
\]
since \(R^3(R')^3\asymp N^{3/2}\). Its transformed projected covolume is \(\asymp V_*(R')^3/h\), so no assumption \(B=o(r)\) is required. If \(r=0\) the section is a singleton.

[PROVED] Put \(m=\lceil N^{1/3}\rceil\). Each equal half-open \(I\) contains \(\ell=\lceil2\pi/(me)\rceil\asymp N^{1/15}\) equal fine cells \(F\). Since \(0<\eta<1/15\), splitting these into \(\asymp\ell/N^\eta\) consecutive groups of cardinalities differing by at most one gives \(N^\eta\) cells per group up to constants, packet width \(\asymp B\), and \(O(N^{s-1/3})\) packets per \(I\). The supplied fourth moment (5), \(a_F\in\mathbb N_0\), and Hölder give (7):
\[
 n_J=\sum_{F\subset J}a_F,\qquad
 \sum_J n_J\le\sum_F a_F^4\le N^{a+o(1)},\qquad
 \sum_J n_J^4\ll N^{3\eta}\sum_F a_F^4\le N^{a+3\eta+o(1)}.
\]
For at most two selected subsets per packet those of size \(\le N^{\eta-\epsilon_0}\) contribute \(O(N^{\eta-\epsilon_0}\sum_J n_J)\) to the sum of squares. Dimension \(\le2\) is included for large \(t\) by E5.

[PROVED] For a larger subset write \(h=N^y,\ r=N^{-g},\ \gamma=\min(g,a)\). H2 gives \(y\ge0\). Equation (4) and \(\eta-\epsilon_0>0\) force
\[
 \begin{aligned}
 y&\le\min(3/2-s-2a-3\eta,\ 3/2-3s-a+g-3\eta)+3\epsilon_0+o(1)\\
 &=\min(0.276,g-0.1)+3\epsilon_0+o(1)
 =T(\gamma)+3\epsilon_0+o(1),\\
 T(\gamma)&=\min(0.276,\gamma-0.1),\quad
 \gamma\ge0.1-3\epsilon_0-o(1),\qquad v_0=a-2\eta=0.376.
 \end{aligned}
 \tag{8}
\]
The replacement for \(g\ge a\) holds because \(a-0.1=0.3>0.276\). In particular \(r+e=o(1)\).

[PROVED] With \(\nu=n/|n|\) oriented so \(c=\sqrt{1-r^2}\ge0\), one has \(|\nu-q|\le\sqrt2\,r,\ |P_{\Pi^\perp}\nu|\ll r+e,\ \alpha=|P_\Pi\nu|=1-o(1)\). Write \(s_\nu=\arg_\Pi P_\Pi\nu\),
\[
 q=\sqrt{1-|z|^2}\,g_0\exp(k\theta)+z,\quad z\perp\Pi,\quad |z|\le e/2 .
\]
The section equation implies
\[
 |\alpha\cos(\theta-s_\nu)-c|
 \le 1-\sqrt{1-|z|^2}+|P_{\Pi^\perp}\nu|\,|z|
 \ll e(r+e).
 \tag{9}
\]
Within \(J\) this band has \(O(1)\) intervals after cutting at the cosine extrema. If all their lengths are \(<BN^{-\epsilon_0}\), the number of fine cells is \(O(1+BN^{-\epsilon_0}/e)=O(N^{\eta-\epsilon_0})\). By Cauchy–Schwarz and the two-subset multiplicity their squares sum to \(O(N^{\eta-\epsilon_0}\sum_F a_F^2)\).

[PROVED] Otherwise an interval of length \(\ge BN^{-\epsilon_0}\) has a point with \(\alpha|\sin(\theta-s_\nu)|\ll e(r+e)N^{\epsilon_0}/B\) by the mean value theorem. Throughout the band \(\cos(\theta-s_\nu)\ge1/2\) for large \(N\). The point is within \(O(e(r+e)N^{\epsilon_0}/B)\) in circular distance of the oriented phase. For fixed unoriented direction and a dyadic layer of \(\max(r,e)\), packets are disjoint, of comparable widths, and meet the neighborhoods of at most the two signed phases. Allowing all offsets, their number is
\[
 \ll 1+e\max(r,e)N^{\epsilon_0}/B^2
 \ll N^{[v_0-\gamma]_++\epsilon_0+o(1)}.
 \tag{10}
\]
This estimate uses the whole band even when the subset only occupies part of it.

[PROVED] Layer \(h,\max(r,e)\) dyadically in their polynomial ranges from (8), giving \(O((1+\log N)^2)\) pairs of layers. The F5 body at their outer widths has \(\psi\asymp N^{-\gamma}\) and its rank-four normal count is \(\ll N^{[4y-2\gamma]_++o(1)}\). In rank two (H) holds equally for \(\mathfrak o^4\). An actual section normal in the layer yields \(N^{-21/100}<D_x(e)\ll H_V N^{-\gamma}\), and \(H_V\ge1\). Hence the count is \(\ll N^{[2y-(\gamma-0.21)_+]_++o(1)}\).

[PROVED] Put \(W_0=[v_0-\gamma]_+\). Substitution of \(T\) in the packet count gives the following entries before the error terms in (8),(10):
\[
 \begin{array}{c|c|c|c}
 &\gamma\le v_0&\gamma\ge v_0&\text{upper bound}\\ \hline
 W_0+[2T-(\gamma-.21)_+]_+
 &\max(v_0-\gamma,\ v_0+\gamma-.2-(\gamma-.21)_+)
 &[.552-(\gamma-.21)]_+\le[.552-v_0+.21]_+
 &.386+o(1)\\
 W_0+[4T-2\gamma]_+
 &\max(v_0-\gamma,\ v_0+\gamma-.4)
 &[1.104-2\gamma]_+\le[1.104-2v_0]_+
 &.352+o(1).
 \end{array}
\]
Indeed \(v_0-\gamma\le.276+3\epsilon_0+o(1)\), with \(\gamma-(\gamma-.21)_+\le.21\) in the first row and \(2v_0-.4=.352\) in the second. Right endpoints give \(.552-.376+.21=.386\), \(1.104-2(.376)=.352\). By the unit Lipschitz bound for \([\,\cdot\,]_+\), the corrections are at most \(7\epsilon_0\) and \(13\epsilon_0\) respectively, including (10). Thus the exponent is at most \(\max(.3867,.3533)+o(1)=.3867+o(1)\). For packets bearing a remaining subset, Cauchy–Schwarz using (7) gives
\[
 \sum_{J\ {\rm remaining}}\sum_E |E|^2
 \le2\,(\#J)^{1/2}\Big(\sum_J n_J^4\Big)^{1/2}
 \le N^{(.3867+.4+.036)/2+o(1)}
 =N^{.41135+o(1)}.
\]
Since \(.41135<.4119=a+\eta-\epsilon_0\), adding the short bands and small subsets proves sections (6) on \(D_x(e)>N^{-21/100}\).
