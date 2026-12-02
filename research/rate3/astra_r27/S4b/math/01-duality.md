[PROVED] Put \(N=2^t, e=N^{-2/5}, m=\lceil N^{1/3}\rceil, R=\mathbb Z[\sqrt2], O=\mathbb Z[\zeta_8]\). Set \(D_x(e)=\inf_{0\ne a\in R^3}|a||a^\bullet|(e+|a\times x|/|a|)\), with \((\sqrt2)^\bullet=-\sqrt2\) and \(i^\bullet=i\). Let \(\mathscr Q_t\) be the signed lifts of 25D D0.3. Use complex numerator coordinates \(u,v\in R[i]\subset O\), multiplying the four quaternion numerator coordinates by \(2\), with
\[
 |u|^2+|v|^2=r_1^2=4n_t,\qquad |u^\bullet|^2+|v^\bullet|^2=r_2^2=4n_t^\bullet,
 \qquad r_1,r_2\asymp N^{1/4}.
\]
Write \(y=2|u|^2/r_1^2-1, \theta=\arg u, \phi=\arg v-\arg u\), with oriented Bloch coordinates \(p=(\sqrt{1-y^2}\cos\phi,\sqrt{1-y^2}\sin\phi,y)\). Put
\[
 \chi_h((z))=(z/|z|)^{8h}\quad(0\ne z\in O,\ h\in\mathbb Z).
\]
These are multiplicative principal-ideal characters, since \(O^\times=\mu_8(1+\sqrt2)^{\mathbb Z}\) (24A F2). Write \(I_i\) for the equal \(m\)-partition of the phase circle and \(F\) for the equal subdivisions of each \(I_i\) into \(\lceil |I_i|/e\rceil\) cells.

[PROVED] There is no \(N^{-\kappa}\) improvement, for any \(\kappa>0\), of the exponent \(7/15\) uniformly in \(0,1\) coefficients replacing the longitude selector in the latitude band, even with coefficients constant on each complementary norm pair, the fourth-moment constraint, and the close-conjugate deletion. There exist a bulk band \(I\subset[-2/3,2/3]\) of width at most \(e\) and \(\asymp e\), a centre \(x\) with \(x_3\in I, D_x(e)>N^{-21/100}\), and \(b_d\in\{0,1\}\) such that, on the genuine shell,
\[
 \mathscr B=\{q:y(q)\in I\},\qquad w_q=b_{|u(q)|^2},\qquad
 a_F=\sum_{\mathscr B}w_q\mathbf1_{\theta(q)\in F},\qquad
 n_i=\sum_{F\subset I_i}a_F,\qquad A=\sum_i n_i,
\]
\[
 A=N^{2/5+o(1)},\qquad \sum_F a_F^4=N^{2/5+o(1)},\qquad
 \sum_i(n_i-A/m)^2=N^{7/15+o(1)}.                                      \tag{1}
\]
If \(P_b\) counts the selected ordered same-interval pairs satisfying
\[
 |q'-v'|\max(e,|\theta(q)-\theta(v)|_{2\pi})^{2/3}>c_0N^{-67/200},
\]
where \(q',v'\) are the normalized conjugate lifts, then, for \(M=|\mathscr Q_t|e^2/4\),
\[
 P_b-(2MA-M^2)/m=N^{7/15+o(1)}.                                          \tag{2}
\]

*Proof.* Each \(u\) occurs \(N^{o(1)}\) times. Indeed \(v\bar v=r_1^2-u\bar u\) fixes a relative norm of polynomial height. The principal ideal of \(v\ne0\) divides its relative norm ideal, with \(N^{o(1)}\) ideal divisors by the integer divisor bound in degree four. Generators of a fixed relative norm differ by a unit of absolute value one at both complex places, of which there are finitely many by lattice discreteness. The same argument for \(u\) gives
\[
 B_d=\#\{q\in\mathscr B:|u|^2=d\}\le b_*=N^{o(1)}.
\]
For \(a\in R\) in intervals of widths \(D,D'\) at its two embeddings, the norm of a nonzero difference gives \(O(1+DD')\) choices. A fine \(\theta\)-cell in a single band restricts each physical coordinate of \(u\) to width \(O(r_1e)\). Thus its mass is at most \(N^{o(1)}(1+r_1r_2 e)^2=N^{1/5+o(1)}\), and a whole band has at most \(N^{3/5+o(1)}\) lifts.

By signed coordinate permutation symmetry, \(\gg N\) lifts have \( |y|\le1/\sqrt3\). Partition this latitude range into \(\lceil 2/(\sqrt3 e)\rceil\) equal bands. To bound the area of the excluded centres, put \(V=N^{-21/100}\). For \(D_x(e)\le V\) some \(0\ne a\in R^3\) has \(H=|a||a^\bullet|\le V/e\) and \( |a\times x|/|a|\le V/H\). Multiplication by a power of \(1+\sqrt2\) balances the embeddings. Thus \(H\ge1\), there are \(O(T^3)\) representatives of heights \(T\le H<2T\), and the two direction caps for each have total area \(O((V/T)^2)\). Summation gives \(O(V^3/e)=O(N^{-23/100})\). Bands containing only excluded centres have total mass \(O(N^{-23/100}e^{-1}N^{3/5+o(1)})=o(N)\). Some remaining band has \(B=|\mathscr B|=N^{3/5+o(1)}\).

Set \(L=\lfloor N^{1/4}\rfloor, f_d(h)=\sum_{q\in\mathscr B:|u|^2=d}\chi_h((u))\). Positivity of \( (L+1)^{-1}|\sum_{j=0}^L e^{ijz}|^2\), keeping its diagonal pairs, gives
\[
 \sum_{0<|h|\le L}(1-|h|/(L+1))\sum_d|f_d(h)|^2\ge(L+1)B-\sum_d B_d^2 .
\]
For some \(1\le h\le L\), \(\sum_d|f_d(h)|\gg B/b_*\). Among four sectors of angle \(\pi/2\), some sector of central angle \(\alpha\) contains a family of blocks with
\(\sum_d\Re(e^{-i\alpha} f_d(h))\gg B/b_*\). Retain each such block independently with probability \(p=N^{-1/5}\). The selected projection has mean \(\gg pB/b_*\) and variance \(\le p b_*B\), hence it is \(\gg pB/b_*\) with probability \(1-o(1)\).

For any test set of raw mass \(W\), its retained mass \(X\) satisfies
\[
 \mathbb E\exp(X/b_*)\le\exp((\exp(1)-1)pW/b_*).
\]
This follows by multiplying the Bernoulli expectations and using convexity on \([0,1]\). Simultaneously for \(O(N^2)\) prescribed tests, \(X\ll pW+b_*\log N\) with probability \(1-o(1)\). Test all fine cells, the whole band, and for every \(q\in\mathscr B\) the neighbours with \( |\theta(v)-\theta(q)|_{2\pi}\le 2\pi/m, |v'-q'|\le c_0N^{-41/600}\). For the last tests there are \(O(N^{1/15})\) fine cells. Within each one the two conjugate coordinates of \(u(v)\) lie in intervals of width \(O(r_2 N^{-41/600})\). Therefore
\[
 W\ll N^{1/15+o(1)}(1+r_1r_2 e N^{-41/600})^2
 \le N^{13/100+o(1)} .
\]
Choose a simultaneous realization. Every fine mass and every tested neighbour count is \(N^{o(1)}\) or less. The whole-band upper bound and the selected projection give \(A=N^{2/5+o(1)}\). At the coarse interval midpoints \(c_i\),
\[
 \left|\sum_i e^{8ihc_i} n_i-\sum_d b_d f_d(h)\right|\ll (h/m)A=o(pB/b_*),\qquad
 \sum_i e^{8ihc_i}=0.
\]
Cauchy gives the lower bound in (1), and \(n_i\ll N^{1/15+o(1)}\) gives the upper bound. A failed conjugate test in the definition of \(P_b\) requires \( |v'-q'|\le c_0N^{-41/600}\), thus \(0\le\sum n_i^2-P_b\le A N^{o(1)}\). Since \(M\asymp N^{1/5}\), (2) follows. \(\square\)

[PROVED] If instead coefficients \(0\le b_q\le1\) multiply the indicator of the *specified cap*, the S4 upper bound, at any exponent \(p\ge67/150\), is equivalent to its version uniform in these coefficients. Indeed the weighted retained pair count is at most the original one, and the change in its centering term has absolute value at most \(2MA_x/m\le N^{4/15+o(1)}\) by 25D D0.4 and 26Y (1). The converse takes \(b_q=1\).
