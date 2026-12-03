[PROVED] Use \(Z_J,Q,e,N,u,v,s\) of \(\texttt{02_packets.md}\). Fix a full-rank packet, use its coordinates throughout, and let \(J'\subset J\) have length \(O(eN^b)\), \(0<b<2/5\). Put \(b_0=1/20\). For fixed \(B_0\ge1,\ \kappa>\frac23(b-b_0)_+\), and
\[
 z>2\kappa+\frac{(u-\kappa)_+}{4},                                  \tag{1}
\]
with fixed positive slack, the geometrically irreducible surface divisors \(S\subset Q^h\) of degree \(\le 2B_0\) with \(\#(S\cap Z_{J'})>N^z\) have total degree \(\le 2d\), for some fixed \(d=d(B_0,b,\kappa)\). Here \(Q^h\subset\mathbb P^4\) denotes the projective shell. The bound is uniform in the cap, interval, and divisors.

*Proof.* Write \(A=\bar K[X_0,\ldots,X_4]/(Q^h)\), \(h_r=\dim A_r=\sum_{a=0}^r(a+1)^2\), \(h_r=0\) for \(r<0\). The quadric divisor decomposition of S4ga gives \(I_A(S)=(g)\) with \(g\) homogeneous irreducible of degree \(j=\deg S/2\); intersections with a proper cut of fixed degree are curves of bounded total degree. In particular two distinct divisors of bounded degree meet in such curves. These assertions also follow by factoring in \(A[1/l]\) with the quadric written \(ll'=q_3\), where \(l\) is prime since \(q_3\) has rank three. The localization is a factorial Laurent polynomial ring and powers of \(l\) cancel in a factorization. Distinct prime generators consequently satisfy \(\bigcap_i (g_i)=(\prod_i g_i)\).

By (2) of \(\texttt{02_packets.md}\), (1) exceeds the exponent on a proper cut even before residue subdivision. Hence degree-\(j\) interpolation on the points of a rich \(S\), using the monic normal forms modulo \(Q^h\), has kernel exactly \(\bar K g\). Its rows lie in \(K\), so \(g\) has an integral representative \(G\) of both-place height \(N^{O_{B_0}(1)}\) by the maximal minors of independent rows with one free column. In particular \(S\) is defined over \(K\). The affine Jacobian of \(Q,G\) has rank two generically: the local ring of a prime complete intersection at its generic point is reduced, and in characteristic zero the dimension of the differentials of its function field is its transcendence degree, two. Equivalently, a derivation is determined by its values on a separating transcendence basis, and arbitrary such values extend uniquely by differentiation of separable minimal polynomials. A nonzero Jacobian minor thus gives a proper cut containing the singular points.

Suppose distinct rich surfaces can be chosen until the sum of their generator degrees first exceeds \(d\); at most \(d+1\) are needed. Use the original homogeneous coordinates of the shell. Before surface \(i\) let \(r=d-\sum_{l<i}j_l\). The space of forms vanishing on earlier surfaces in \(A_d\) is \((\prod_{l<i}G_l)A_r\). Select \(h_r-h_{r-j_i}\) ordinary degree-\(r\) monomials giving a basis on \(S_i\) in degree \(r\). Multiplying them by \(\prod_{l<i}G_l\), for all \(i\), gives a basis of \(A_d\). Its transition determinant in the degree-\(d\) monic normal basis is a nonzero algebraic integer of norm \(\le N^{O_{B_0,d}(1)}\): monic reduction and the indicated products preserve polynomial height for fixed degrees.

For \(j_i=1\), the hyperplane restricts the quadric to a nonsingular quadric surface. Indeed the restricted affine quadratic part is positive definite on three real directions, and a singular real sphere section has at most one real point; a positive-radius section has projective rank four. Exclude the norms of a nonzero spatial coefficient of this hyperplane and of the nonzero rank-four determinant after eliminating that coordinate and clearing denominators. Exclude also the norm of the basis determinant. There exists an odd rational prime \(p\le(\log N)^4\) avoiding these exclusions and, for each \(S_i\), leaving at least half its sampled points with some affine Jacobian minor invertible at all primes above \(p\). Indeed the singular points cost \(N^{u/4+o(1)}=o(N^z)\). At every other point choose one nonzero minor; its absolute norm \(\le N^{O_{B_0}(1)}\) has \(O_{B_0}(\log N)\) prime factors. Each common exclusion has the same bound with constants depending also on \(d\). Averaging the bad fractions summed over the at most \(d+1\) groups gives \(o(1)\), since \(\pi(X)\gg X/\log X\). For this last inequality, \({2n\choose n}\ge4^n/(2n+1)\) and each prime valuation is at most \(\lfloor\log(2n)/\log p\rfloor\) by the factorial formula.

Choose \(k\) least with \(p^{2k}\ge N^\kappa\), so \(p^{2k}=N^{\kappa+o(1)}\). In each group there are at most \(p^8(p^4)^{k-1}=N^{2\kappa+o(1)}\) residue classes of these points modulo \(p^kO\): at each prime above \(p\) the smooth affine equations leave two free residue coordinates per lift digit, and the product of the residue field sizes is \(p^2\). Select a class in each group containing \(\gg N^{z-2\kappa-o(1)}\) points. By (1) and the class assertion of (2) in \(\texttt{02_packets.md}\), no proper degree-\(d\) cut of \(S_i\) contains the selected points. Evaluation there has precisely the kernel of restriction to \(S_i\) through degree \(d\). Consequently one can choose \(n_i=h_r-h_{r-j_i}\) rows on which the \(i\)-th column block of the new basis has full rank. The product of the previous \(G_l\) is nonzero on the generic point of \(S_i\). Earlier row blocks vanish on later column blocks. The resulting \(h_d\)-row square determinant in the new basis is nonzero and is a product of its square diagonal blocks. Write \(\Delta\) for the determinant in the original monic basis, evaluated at \([1:w]\). At each \(\mathfrak p\mid p\) the basis change has unit determinant.

Put \(E(n)=\sum_{l=1}^n d_l\), where \(d_l\) are the total degrees of the monomials in two variables in nondecreasing order. Thus \(E(n)=\frac{2\sqrt2}{3}n^{3/2}+O(n)\). For \(j_i\ge2\), the diagonal block contributes valuation \(\ge kE(n_i)\). Indeed the equations solve the two dependent coordinates as integral power series in two centered free coordinates in the smooth residue class: solve degree by degree by the invertible minor, with uniqueness on that class by successive reduction modulo prime powers. The free differences lie in \(\mathfrak p^k\); determinant expansion of the columns modulo any fixed power requires distinct parameter monomials. Since \(n_i=j_i r^2+O_{B_0}(r+1)\) and \((2\sqrt2/3)\sqrt{j_i}\ge1\),
\[
 E(n_i)\ge\sum_{a=\max(0,r-j_i+1)}^r a(a+1)^2-O_{B_0}((r+1)^2).       \tag{2}
\]

For \(j_i=1\), \(n_i=(r+1)^2\), and the diagonal block contributes valuation at least \(k r(r+1)^2\). Factor off the evaluations of the previous \(G_l\) row by row; they are integral. Over a valued extension with algebraically closed residue field put the hyperplane quadric in the form \(AD=BC\) by an integral linear substitution with integral inverse. Indeed a unimodular symmetric matrix in odd residue characteristic diagonalizes with unit pivots, using a vector of unit quadratic value and its orthogonal complement successively. Square roots of the units and of \(-1\) give the stated split form with unit change of basis. At the sampled residue point at least one entry, say \(A\), is a unit. In that chart divide the four homogeneous coordinates by \(A\), obtaining \((1,U,V,UV)\). Both \(U,V\) are fixed modulo \(p^k\) within the group. After factoring unit row factors \(A^r\), every degree-\(r\) column is an integral combination of \(U^aV^b,\ 0\le a,b\le r\). Translating both parameters by their values at one row preserves this rectangular space integrally. Its evaluation determinant is divisible by \(p^{k\sum_{a,b}(a+b)}=p^{k r(r+1)^2}\). Normalize the extended valuation by \(v(p)=1\); the same bound holds for the original determinant.

Summation of (2) and the hyperplane blocks gives
\[
 \log_N|N_{K/\mathbb Q}\Delta|
 \ge (\kappa+o(1))\left(\sum_{a=0}^d a(a+1)^2-O_{B_0}(d^3)\right)
 = (\kappa+o(1))\big(d^4/4+O_{B_0}(d^3)\big).
\]
The two-place column calculation leading to (3) of \(\texttt{01_global_determinant.md}\), valid for every \(0<b<2/5\), gives
\[
 \log_N|N_{K/\mathbb Q}\Delta|\le (b-b_0)d^4/6+O(d^3)+o_d(1).
\]
Choose \(d\) sufficiently large in \(B_0,b,\kappa\) before taking \(N\) large. The two inequalities contradict \(\kappa>\tfrac23(b-b_0)_+\). \(\square\)

[PROVED] Let \(\eta_* =28/335\). For each fixed \(0\le\eta<\eta_*\), there is a constant \(C_\eta\) such that every critical cap and each phase packet \(|J|\ll N^{-2/5+\eta}\) admit affine real hyperplanes \(H_1,\ldots,H_m\) with
\[
 m\le C_\eta,\qquad
 \#\big(Z_J\setminus\textstyle\bigcup_{i=1}^m H_i\big)
 \le N^{3\eta/4+o(1)}.                                                \tag{3}
\]
For each fixed \(0<\eta_1<\eta_*\) the constants for \(0\le\eta\le\eta_1\) may be chosen bounded in terms of \(\eta_1\) alone.

*Proof.* Rank at most three gives one hyperplane. In full rank use (1) of \(\texttt{02_packets.md}\) once, on the entire packet. If \(v+s\ge3\eta/4\), then \(2u+v+s\le3\eta+O(1/\log N)\) gives \(u\le9\eta/8+O(1/\log N)\). If \(v+s<3\eta/4\), the two-coordinate bound already gives (3). For \(0\le\eta\le a_0<b_0\) with \(a_0\) fixed, the checked S4ga degree window puts the packet on a proper cut of the shell of bounded degree, uniformly up to \(a_0\). At \(\eta=0\) (1) suffices directly.

For \(a_0<\eta\), choose \(a_0=b_0-h\), with \(h>0\) a sufficiently small fixed mesh bound, and levels \(a_0<a_1<\cdots<a_L=\eta\) with increments \(\le h\) and \(L=O_h(1)\). Subdivide \(J\) in nested intervals at these levels of lengths \(O(eN^{a_l})\) with \(O_h(N^{\eta-a_l})\) intervals in total at level \(l\), and \(O_h(N^{a_l-a_{l-1}})\) children per parent. This follows by successive equal subdivisions with the corresponding ceiling of the ratio. At level zero the checked S4ga cut covers the points by at most \(B_0=O_h(1)\) geometric surface divisors of generator degrees at most \(B_0\). Discard a divisor at infinity if present.

At level \(l\ge1\) take all surviving surfaces from the children. Keep those containing more than \(N^{z_l}\) of the parent's points, where
\[
 \kappa_l=\tfrac23(a_l-b_0)_++h,\qquad
 z_l=\max\{2\kappa_l,\tfrac74\kappa_l+\tfrac14u\}+h .
\]
The preceding determinant bound leaves \(O_h(1)\) surfaces per parent, all still of generator degree \(\le B_0\). The degree \(d\) there can be chosen uniformly over the mesh, since the slope comparison has fixed slack \(h/4\). The number of points discarded from the covering across this level in the whole packet is
\[
 \ll_h N^{\eta-a_{l-1}+z_l}.
\]
On \([b_0,\eta]\) each affine entry of \(\max\{2\kappa_l,7\kappa_l/4+u/4\}\), as a function of \(a_l\), has slope \(4/3\) or \(7/6\). Below \(b_0\) the mesh begins within \(h\) of \(b_0\). Hence the exponent, on every level, is at most
\[
 \max\left\{\tfrac43(\eta-b_0)_+,\ \tfrac76(\eta-b_0)_++\tfrac{9}{32}\eta\right\}
       +O(h)+O(1/\log N).
\]
For \(\eta\ge b_0\), the first entry is strictly less than \(3\eta/4\) throughout \([b_0,\eta_*]\), and the second is strictly less exactly for \(\eta<\eta_*\), since \(\frac76(\eta-b_0)<15\eta/32\) is equivalent to \(67\eta<112 b_0\). For \(b_0-h<\eta<b_0\) there is fixed positive slack for small \(h\). Choose \(h\) from the slack at any prescribed upper endpoint below \(\eta_*\). The total discarded mass is \(O_h(N^{3\eta/4})\).

There remain boundedly many geometric divisors, also in the one-level case \(\eta\le a_0\). For a divisor of generator degree one, its affine real points are contained in a real hyperplane (or empty). For every other divisor of bounded degree, a proper bounded-degree cut costs \(N^{u/4+o(1)}\) by (2) of \(\texttt{02_packets.md}\). If it has more than this bound (with arbitrarily small fixed exponent slack), interpolation as above supplies its generator over \(O\) of polynomial height. The change to \(x\) in \(\texttt{02_packets.md}\) preserves this degree and polynomial height after clearing denominators. Apply (1) of \(\texttt{06_surfaces.md}\), with its good-reduction bound from \(\texttt{07_reduction.md}\), to obtain \(N^{3\eta/4+o(1)}\) on each nonlinear divisor. Here \(u\le3\eta/2+O(1/\log N)\), so the proper-cut alternative also suffices. Summing proves (3). \(\square\)
