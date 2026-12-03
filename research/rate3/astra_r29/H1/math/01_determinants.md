[PROVED] Let \(K=\mathbb Q(\sqrt2)\), \(O=\mathbb Z[\sqrt2]\), \(N=2^t\),
\[
 n_t=\begin{cases}2^{t/2}&2\mid t,\\(2+\sqrt2)2^{(t-1)/2}&2\nmid t,\end{cases}
 \qquad R=\sqrt{n_t^+}\asymp R_-=\sqrt{n_t^-}\asymp N^{1/4}.
\]
Write \(w\in\mathcal O,\ w\cdot w=n_t,\ z=2w\in O^4,\ q=w^+/R\), with the order of Appendix E. For a real two-plane \(\Pi\) with an orthonormal basis put
\[
 e=N^{-a},\quad Z_J=\{z:|P_{\Pi^\perp}q|\le Ce,\ \arg P_\Pi q\in J\},
 \quad |J|\ll N^{-a+b},\quad Q(z)=z\cdot z-4n_t .
\]
Put \(b_0=2a-3/4\). For degree \(D\), use all monomials of degree \(\le D\) with second exponent \(\le1\). The norm of any nonzero full evaluation minor satisfies
\[
 \log_N|\mathrm N\Delta|\le
 \begin{cases}
 (3/2-4a+2b)L+(1/2-a+b)I,&0\le b\le a,\\
 (3/2-4a+b)L+(1/2-a)I,&b\le0
 \end{cases}
 +o_D(1),\qquad I=\binom{D+2}3,\quad L=(D+1)I/2.                 \tag{1}
\]
In a spherical ball of radius \(O(N^{-r})\) the first line applies with \(a=r,\ b=0\). A negative right-hand exponent gives an integral polynomial of degree \(\le D\), of both-place height \(N^{O_D(1)}\), vanishing on the sample and nonzero modulo \(Q\).

*Proof.* At the midpoint of \(J\) use radial and tangent axes in \(\Pi\). On the unit sphere the coordinates are \((1+h,v,y_1,y_2)\) with \(|y_i|\ll e,\ |v|\ll N^{-a+b},\ |h|\ll e^2+N^{-2a+2b}\). The relation is \(2h+h^2+v^2+y_1^2+y_2^2=0\). Truncate the exponent of \(v\) at one for \(b\ge0\), and that of \(y_1\) for \(b<0\). Orthogonal substitution, translation and monic division give bounded changes of basis at fixed \(D\). The truncated exponent sums to \(I\), each other exponent to \(L\), by counting monomials. Extract \((4RR_-)^{3L+I}\) from the two-place bound. The remaining first-place factors are \(N^{(-a+b)(2L+I)-2aL}\) or \(N^{-2aL-a(I+L)+(-a+b)L}\), respectively. The same rotation at a ball centre gives radial width \(O(N^{-2r})\). The norm of a nonzero integral minor is at least one. Bordering a maximal independent minor by one column gives an integral relation by cofactors, including a constant relation for an empty sample. The monic basis is independent modulo \(Q\). \(\square\)

[PROVED] For a parent \(Z_J\) with \(b=\eta\ge0\) put \(T=2-5a+3\eta\). For a ball at radius \(O(N^{-r})\) put \(T=2-5r\). Either the sample lies in one affine \(K\)-hyperplane, or there are \(z_0\) in the sample, \(M\in O^{4\times4}\cap{\rm GL}_4(K)\) and coordinates \(x=M(z-z_0)\) with
\[
 |x_i^\pm|\ll N^{t_i/2},\qquad
 O(1)\ge t_1\ge t_2=u\ge t_3=v\ge t_4=w_4\ge0,\qquad
 \sum_i t_i\le T+O(1/\log N).                                      \tag{2}
\]
The sample size is \(\le N^{v+w_4+o(1)}\). In a single \(z\bmod p^k O^4\) class, \(p^{2k}=N^{\kappa+o(1)}\), every proper bounded-degree cut of a bounded-degree integral geometric surface divisor of \(Q^h\) contains at most \(N^{d_\kappa+o(1)}\) sample points, where
\[
 d_\kappa=\min\{(u-\kappa)_+/4,\ (v-\kappa)_++(w_4-\kappa)_+\}.    \tag{3}
\]
For each nonlinear integral geometric divisor of bounded generator degree (degree of its equation modulo \(Q^h\) at least two), the full sample on it has size \(\le N^{T/4+o(1)}\) in full affine rank.

*Proof.* For a parent put \(B=N^{-a+\eta}\). On the lattice of \(O\)-linear forms multiply the first-place coordinates by the widths \(RB^2,RB,Re,Re\) from (1), and all second-place coordinates by \(R_-\). Its covolume is \(\asymp (RR_-)^4 B^3e^2\asymp N^T\). Use \(B=e=N^{-r}\) for a ball. If \(m_i\) are the eight increasing successive Euclidean minima, scale the coordinates in a shortest independent orthogonal flag by \(1/m_i\). A vector whose last nonzero coordinate is \(j\) originally had length at least \(m_j\). The resulting minimum is at least one, so disjoint half-unit balls give \(\prod_i m_i\ll N^T\). Choose four \(K\)-independent rows of scaled lengths \(\le m_{2i-1}\) successively, since \(K\)-rank \(i-1\) has two-place real dimension at most \(2i-2\). Each row pairs nontrivially with some difference in full affine rank. Both embeddings of each pairing are bounded by a constant times its row length. Its integral norm gives a constant lower bound on that length. Ordering the rows by decreasing length proves (2). The entries of \(M\) have polynomial height by the inverse widths. Substitution by \(M^{-1}\) and clearing determinants preserves polynomial height, nonsingularity of the projective ellipsoid, and definite quadratic part at both places.

By E5 every affine real two-plane contains \(N^{o(1)}\) sample points, also in the transformed coordinates. H3 gives \(O(N^{v+w_4})\) possible pairs of last coordinates. In the residue class, translate and divide \(x\) by \(p^k\), which preserves integrality. Apply the same slicing bound and the checked S4al (A1), (A4) to the bounded-degree curves of the proper cut, with exponents \((t_i-\kappa)_++o(1)\). This proves (3), also with \(\kappa=0\) and no subdivision.

For the surface bound discard empty affine parts. By checked S4al (A1), either a bounded-degree proper cut contains the points, or the divisor has an integral generator of polynomial height. In the latter case use (A2) with the divisor meeting \(x_0\ne0\), and the checked S4al surface bounds (R2, (G2), (G3)). For surface degree four the exponent is \((u+w_4)/2\le T/4+o(1)\). For degree \(m\ge6\), putting \(T'=2u+v+w_4\), it is bounded by
\[
 \min\{w_4+u/4,\ \max((u+v)/\sqrt m,\ (u+v)/(2\sqrt m)+u/4)\}.
\]
Here \(u+2(u+v)/\sqrt m\le T'\). If \(w_4+u/4>T'/4\), then \(3w_4>u+v\) and \(T'>(7u+4v)/3\ge 11(u+v)/6>4(u+v)/\sqrt6\) for \(u+v>0\). All alternatives yield \(T/4+o(1)\). \(\square\)

[PROVED] Fix a bound \(B_0\) for generator degrees. For rows in a subpacket or ball \(Y\) write the degree-\(D\) upper bound (1) as
\[
 \log_N|\mathrm N\Delta|\le \delta_Y D^4/6+O(D^3)+o_D(1),
 \quad
 \delta_Y=
 \begin{cases}
 b-b_0 & b\ge0,\\
 b/2-b_0 & b<0,\\
 3/4-2r & Y\text{ a ball at exponent }r.
 \end{cases}
\]
Let \(\kappa>2(\delta_Y)_+/3\). Suppose that a proper bounded-degree cut costs \(\le N^{d_0+o(1)}\) in \(Y\), and \(\le N^{d_\kappa+o(1)}\) in a class modulo \(p^kO\), uniformly for odd \(p\le(\log N)^4,\ p^{2k}=N^{\kappa+o(1)}\). For fixed \(z_*>\max(d_0,2\kappa+d_\kappa)\), all geometric surface divisors of generator degree \(\le B_0\) containing \(>N^{z_*}\) rows of \(Y\) have total generator degree \(O_{B_0,\kappa,\delta_Y}(1)\).

*Proof.* In the quadric ring \(\bar K[X_0,\dots,X_4]/(Q^h)\) the degree-\(d\) dimension is \(h_d=\sum_{l=0}^d(l+1)^2\), zero for \(d<0\). Use checked (A1) for principality, products of distinct factors and proper cuts. Degree-\(j\) interpolation on a rich divisor of generator degree \(j\) has precisely its restriction kernel, since every extra relation costs \(N^{d_0+o(1)}\). Thus its generator in monic coordinates is defined over \(K\), with an integral representative \(G_i\) of polynomial height by cofactors. A Jacobian minor of \(Q,G_i\) is generically nonzero, since their prime complete intersection has function field separable of transcendence degree two in characteristic zero. Singular rows belong to a proper bounded-degree cut.

Choose distinct rich divisors until their generator degrees \(j_i\) first sum to more than \(D\), if possible. At step \(i\) put \(l=D-\sum_{h<i}j_h\), \(n_i=h_l-h_{l-j_i}\). Take a monomial basis of size \(n_i\) on the \(i\)-th divisor in degree \(l\); multiply by \(\prod_{h<i}G_h\). All blocks together form a basis in degree \(D\), by the successive restriction kernels. Its transition determinant in the monic basis is integral, nonzero and of polynomial height for fixed \(D,B_0\).

Exclude the prime divisors of the norm of this determinant. For \(j_i=1\) exclude also the norm divisors of a nonzero spatial coefficient of the hyperplane and of the rank-four determinant of its restricted quadratic form after eliminating that coordinate and clearing denominators. The real sphere section has positive radius by richness and hence rank four. For each nonsingular sample point choose a nonzero integral Jacobian minor. Each such norm and each common exclusion integer has \(O_{B_0,D}(\log N)\) prime factors. There are \(\gg X/\log X\) primes \(\le X=(\log N)^4\), by bounding \(\binom{2n}n\ge 4^n/(2n+1)\) and each prime-power contribution by \(2n\). Averaging the bad fractions over these primes in the at most \(D+1\) groups gives an odd \(p\) avoiding all common exclusions with at least half of each group's rows smooth at every place over \(p\). The singular fraction is \(o(1)\).

Take \(k\) least with \(p^{2k}\ge N^\kappa\). In each group there are \(\le p^8p^{4(k-1)}=N^{2\kappa+o(1)}\) occupied smooth classes modulo \(p^kO\), since two free coordinates determine each lift digit and \(|O/pO|=p^2\). Choose one class per group with \(>N^{d_\kappa+\epsilon}\) rows for some fixed \(\epsilon>0\). It is contained in no proper degree-\(O_{D,B_0}(1)\) cut. Thus the evaluations of its own column block have rank \(n_i\), including the previous factors, which are nonzero generically on this divisor. Choose \(n_i\) independent rows there. The square evaluation in the adapted basis is block triangular, hence nonzero, and its basis change is a unit at every \(\mathfrak p\mid p\).

For \(j_i\ge2\) each diagonal block has valuation at least \(kE(n_i)\) at each such prime, where \(E(n)=(2\sqrt2/3)n^{3/2}+O(n)\) sums the \(n\) smallest degrees of two-variable monomials. In fact the two dependent coordinates are integral power series in the free differences about one smooth row, by recursion with the invertible minor. Evaluation on congruent rows agrees modulo every power by uniqueness of the lifts with fixed free coordinates. Alternation in the row expansion requires distinct monomials, through any fixed precision. As \(n_i=j_i l^2+O_{B_0}(l+1)\) and \((2\sqrt2/3)\sqrt{j_i}>1\),
\[
 E(n_i)\ge\sum_{h=\max(0,l-j_i+1)}^l h(h+1)^2-O_{B_0}((l+1)^2).
\]
For \(j_i=1\), \(n_i=(l+1)^2\). Eliminate the chosen spatial coordinate integrally at \(\mathfrak p\). Over a valued extension the unimodular quaternary quadratic form is integrally equivalent up to a unit to \(AD-BC\): diagonalize by unit pivots in odd residue characteristic, then adjoin unit square roots and \(\sqrt{-1}\). Some matrix entry is a unit at the common residual point. With that entry first, division by it gives the Segre chart \((1,U,V,UV)\). The \(U,V\) are constant modulo \(p^k\) within the class. After removing the integral previous factors and the unit row scalings, the degree-\(l\) columns are integral combinations of \(U^iV^j\), \(0\le i,j\le l\). Translation in \(U,V\) preserves this rectangular basis integrally, giving valuation at least \(k\sum_{i,j}(i+j)=kl(l+1)^2\), normalized by \(v(p)=1\).

Since \(p\) is unramified in \(K\), its residue degrees sum to two. The original nonzero minor therefore satisfies
\[
 \log_N|\mathrm N\Delta|\ge(\kappa+o(1))
 \left(\sum_{h=0}^D h(h+1)^2-O_{B_0}(D^3)\right)
 =(\kappa+o(1))(D^4/4+O_{B_0}(D^3)).
\]
Fixing sufficiently large \(D\) before \(N\to\infty\) contradicts the archimedean bound. \(\square\)
