[PROVED] Let \(K=\mathbb Q(\sqrt2)\), \(O=\mathbb Z[\sqrt2]\), \(N=2^t\), \(n=n_t\) be the parity-shell norm of Appendix E, \(R_j=2\sqrt{\sigma_jn}\asymp N^{1/4}\). Write \(z=2v\in O^4\) for doubled order numerators, \(Q=\sum z_i^2-4n\), \(q=z^+/R_1\). In orthonormal coordinates of \(\Pi\oplus\Pi^\perp\), \(\dim\Pi=2\), put
\[
 q=(\sqrt{1-|Y|^2}\,e_\theta,Y),\qquad e_\theta=(\cos\theta,\sin\theta).
\]
Fix
\[
 3/8\le a\le2/5,\quad 0<w<(a-1/4)/9,\quad
 b=3/4-a-w,\quad S=a-1/4+3w,\quad P=S/4.
\]
For fixed \(C>0\), \(|Y|\le C N^{-a}\), \(\theta\in J\) of length \(\ll_C N^{-b}\), write \(Z_J\) for these numerators. There are \(O_{a,w,C}(1)\) geometric surface divisors of \(Q^h\) of degree \(O_{a,w,C}(1)\) whose union misses at most \(N^{P+o(1)}\) points of \(Z_J\). They can be taken over \(K\) of both-place coefficient height \(N^{O_{a,w,C}(1)}\). There are also \(O_{a,w,C}(1)\) real affine hyperplanes \(\mathcal H_J\) with
\[
 \#(Z_J\setminus \bigcup_{H\in\mathcal H_J}H)\le N^{P+o(1)}. \tag{1}
\]

*Proof.* Choose \(h>0\) sufficiently small in \(a,w\). Tile the transverse square \([-CN^{-a},CN^{-a}]^2\) by nested squares at levels \(0=y_0<\cdots<y_k=w+h\), of mesh \(\le h\), using successive equal subdivisions by the ceilings of the side-length ratios. At level \(y\) the side is \(\asymp_{a,w,h,C}N^{-a-y}\), the number of nodes is \(O_{a,w,h,C}(N^{2y})\). Use disjoint boundaries and the same \(J\) throughout. At its midpoint \(\theta_0\) and the centre \(Y_0\) of a square, let \(q_0=(\sqrt{1-|Y_0|^2}e_{\theta_0},Y_0)\), \(T=(e'_{\theta_0},0)\). Put \(B=N^{-b}, e_y=N^{-a-y}\). In the orthonormal frame starting with \(q_0,T\), write \(q=(1+\rho,v_1,u_1,u_2)\). Since \(b\le a\),
\[
 |q-q_0|\ll B,\quad |\rho|=|q-q_0|^2/2\ll B^2,\quad |v_1|\ll B,\quad |u_i|\ll e_y .
\]
Indeed each unit vector perpendicular to \(q_0,T\) has \(\Pi\)-projection of length \(O(N^{-a})\) parallel to \(e_{\theta_0}\). Along that direction the change in the core coordinate is \(O(B^2+N^{-a}e_y)\); \(N^{-a}B^2\ll e_y\) since \(2b>w+h\).

Use the degree-\(\le D\) monomial basis of \(O[z]/(Q)\) through degree \(D\), truncating the second exponent at one. For \(I=\binom{D+2}3,\ L=(D+1)I/2,\ T_D=3L+I\), the four variable degree sums are \(L,I,L,L\) by summing the monomials with second exponent \(0,1\). At the first place the unit sphere relation \(v_1^2=-2\rho-\rho^2-u_1^2-u_2^2\) and bounded affine orthogonal substitution express the original normalized basis in the chart basis with \(v_1\)-degree at most one, with coefficients \(O_D(1)\). At the second place all unit coordinates have modulus at most one. Every nonzero full evaluation determinant on rows in this node satisfies
\[
 \log_N|\mathrm N\Delta|
 \le T_D/2-(2L+I)b-2L(a+y)+o_D(1)
 =(w-y)D^4/6+O(D^3)+o_D(1). \tag{2}
\]
The two radii supply \((R_1R_2)^{T_D}\). The constants at fixed degree are uniform in the frames. At \(y=w+h\), \(D\gg_h1\), the integral norm forces every full minor to vanish. Maximal minors therefore give a polynomial outside \((Q)\) on all rows with both-place integral coefficient height \(N^{O_D(1)}\). Factor its homogenization on \(Q^h\) by the checked S4al divisor lemma and omit components at infinity.

At any node of full affine \(K\)-rank, scale the two-place lattice of rows in \(O^4\) by the four first-place widths \(R_1(B^2,B,e_y,e_y)\) in the chart frame and by \(R_2\) at the second place. Its covolume is \(\asymp N^{S_y}\), \(S_y=2-3b-2(a+y)=S-2y\). For successive Euclidean minima \(m_1\le\cdots\le m_8\), \(\prod m_i\ll N^{S_y}\): divide each coordinate along a shortest independent flag by its minimum. A vector last supported in position \(i\) had length at least \(m_i\), so the new lattice packs balls of radius \(1/2\). The first \(2i-1\) independent vectors span \(K\)-rank at least \(i\). Choose four \(K\)-independent rows successively of lengths \(\le m_{2i-1}\). Their pairings with \(z-z_0\), for any fixed point \(z_0\) in the node, are at both places \(O(1)\) times the respective lengths. Full rank and integral norm imply each length is \(\gg1\). Thus invertible affine coordinates \(x=M(z-z_0)\), \(M\in O^{4\times4}\), satisfy
\[
 |x_i^\pm|\ll N^{t_i/2},\quad t_1\ge t_2\ge t_3\ge t_4\ge0,\qquad
 \sum t_i\le S_y+O(1/\log N).
\]
All entries of \(M\) and \(M^{-1}\) have polynomial height (use the integral norm of \(\det M\)). Clearing determinants gives a smooth projective ellipsoid with positive definite quadratic part at both places. E5 bounds each real two-plane by \(N^{o(1)}\). In one original class modulo \(p^lO^4\), \(p^{2l}=N^{\kappa+o(1)}\), translate by an integral point and divide the differences in \(x\) by \(p^l\), retaining integrality and the plane estimate. The bounded-degree curve estimate of the companion calculation gives exponent at most
\[
 m(\kappa)=\min\{(t_2-\kappa)_+/4,(t_3-\kappa)_+/2\}
 \le (S_y-3\kappa)_+/10+o(1). \tag{3}
\]
Indeed \(m(\kappa)>0\) implies \(t_1,t_2\ge\kappa+4m(\kappa)\), \(t_3\ge\kappa+2m(\kappa)\). For \(\kappa=0\) use all points. A proper bounded-degree cut of a bounded-degree divisor consists of curves of bounded total degree by S4al, so (3) applies.

Fix the maximal leaf generator degree \(B_0=O_h(1)\), increased to at least one. At a full-rank node, for fixed positive slack in
\[
 \kappa>\tfrac23(w-y)_+,\qquad z_*>2\kappa+(S_y-3\kappa)_+/10, \tag{4}
\]
the divisors of generator degree \(\le B_0\) carrying \(>N^{z_*}\) node points have bounded total degree. To prove this put \(A=\bar K[Z_0,\ldots,Z_4]/(Q^h)\), \(H_r=\dim A_r=\sum_{i=0}^r(i+1)^2\) for \(r\ge0\), \(H_r=0\) for \(r<0\). The divisor lemma gives a prime generator of degree \(j\) for each such divisor. Its degree-\(j\) evaluation kernel modulo \(Q^h\) has dimension one by (3) at \(\kappa=0\), since \(2\kappa+(S_y-3\kappa)_+/10\ge S_y/10\). The integral rows give an integral representative \(G\) of polynomial height by minors. A nonzero affine Jacobian minor of \(Q,G\) cuts out at most \(N^{S_y/10+o(1)}\) points there: some minor is nonzero generically since the prime complete intersection is reduced and its function field in characteristic zero has a separating transcendence basis of size two.

Suppose distinct rich divisors can first exceed \(D\) in summed generator degree, \(D\) a sufficiently large fixed integer. For successive \(G_i\) of degrees \(j_i\), put \(r_i=D-\sum_{l<i}j_l\), \(n_i=H_{r_i}-H_{r_i-j_i}\). In degree \(D\) take \(n_i\) monomials of degree \(r_i\) giving a basis on divisor \(i\), multiplied by \(\prod_{l<i}G_l\). The blocks give a basis by successive restriction since the common ideal of distinct prime generators is their product. Its determinant in the monic basis is integral, nonzero of norm \(N^{O_{B_0,D}(1)}\).

Exclude odd primes dividing this norm. For each linear generator exclude also the norms of a nonzero spatial coefficient and of the rank-four determinant of its quadric restriction after eliminating that coordinate and clearing denominators. This determinant is nonzero: the rich real affine section is a positive-radius two-sphere and its projective closure is nonsingular. The number of excluded primes is \(O_{B_0,D}(\log N)\). At each nonsingular point of each divisor choose a nonzero minor. Each minor's norm excludes \(O_{B_0,D}(\log N)\) primes. Averaging the sum over divisors of their fractions of bad points over odd \(p\le(\log N)^4\) leaves a common nonexcluded \(p\) with at least half the points on each divisor having a minor invertible at every \(\mathfrak p\mid p\). Indeed the singular fraction is \(o(1)\); the prime count is \(\gg X/\log X\) at \(X=(\log N)^4\) since \(\binom{2m}m\ge 4^m/(2m+1)\) and \(v_p\binom{2m}m\le\log(2m)/\log p\).

Choose \(l\) least with \(p^{2l}\ge N^\kappa\). At good points every lift digit at \(\mathfrak p\mid p\) has two free entries, the others determined by an invertible minor. There are at most \(p^8(p^4)^{l-1}=N^{2\kappa+o(1)}\) good classes modulo \(p^lO\). On each divisor take one such class of size \(\gg N^{z_*-2\kappa-o(1)}\); by (3) these points cannot lie on a proper cut through degree \(D\). Select \(n_i\) rows giving independent evaluations on the \(i\)-th multiplied block. The resulting full evaluation determinant is triangular by blocks and nonzero. The integral basis change is a unit at all \(\mathfrak p\mid p\).

For \(j_i\ge2\) the diagonal block has valuation at least \(lE(n_i)\), \(E(n)=2\sqrt2\,n^{3/2}/3+O(n)\), the degrees of the first \(n\) monomials in two variables summed by increasing total degree. At one chosen row the two dependent coordinates are power series with integral coefficients in the two free differences: solve by the invertible minor at each degree. The series converge on differences in \(\mathfrak p^l\), and uniqueness in that class follows by the invertible minor modulo \(\mathfrak p\) and successive reduction. In the determinant expansion equal parameter monomials yield proportional vectors. With \(r=r_i,\ j=j_i\), \(n_i=jr^2+O_{B_0}(r+1)\), hence
\[
 E(n_i)\ge \sum_{v=\max(0,r-j+1)}^r v(v+1)^2-O_{B_0}((r+1)^2)
\]
by \(2\sqrt{2j}/3\ge1\).

For \(j=1\), use the smooth projective quadric surface in its hyperplane after the integral elimination at \(\mathfrak p\). Over a valued extension it has a linear change with integral inverse to \(AD'=B'C'\): diagonalize its unimodular quadratic matrix with unit pivots in odd characteristic and adjoin square roots of units and of \(-1\). Some entry, say \(A\), is a unit on the entire class. After unit row scaling the restricted degree-\(r\) monomials are integral combinations of \(U^iV^j,\ 0\le i,j\le r\), since the chart has coordinates \((1,U,V,UV)\). Both parameters are constant modulo \(p^l\) in this class. Translate by their values at one row, preserving the rectangular space integrally. The earlier products factor integrally from the rows. Thus the block valuation is at least \(l\,r(r+1)^2\), normalized by \(v(p)=1\). Summing the blocks and both residue degrees (the odd prime is unramified) gives
\[
 \log_N|\mathrm N\Delta|\ge(\kappa+o(1))(D^4/4-O_{B_0}(D^3)),
\]
since \(\sum_{v\le D}v(v+1)^2=D^4/4+O(D^3)\). This contradicts (2) for large fixed \(D\) by (4), proving the bound on total degree, uniformly for a fixed mesh and fixed slacks.

At each parent take the union of the children's surviving lists, removing duplicates. Ignore empty nodes. If the parent has deficient affine rank, replace the list by one integral hyperplane containing the node, obtained by minors of affine rows. At two or more points its real section has positive radius. For a singleton fix any one coordinate which is not extreme on the sphere. These choices give a geometrically integral degree-two surface divisor of polynomial height. Otherwise retain only divisors containing \(>N^{z_*}\) node points with
\[
 \kappa=\tfrac23(w-y)_++h,\qquad z_*=2\kappa+(S_y-3\kappa)_+/10+h .
\]
By (4) these number \(O_h(1)\) and have polynomial height. Each child supplied \(O_h(1)\) divisors of generator degrees \(\le B_0\); the whole level therefore loses \(O_h(N^{2y+2h+z_*})\) previously covered points. For \(0\le y\le w+h\),
\[
 2y+2h+z_*
 \le \max_{0\le v\le w}\{2v+\tfrac43(w-v)+(S-2w)/10\}+O(h)
 =2w+(S-2w)/10+O(h).
\]
This is \(<P\) for sufficiently small \(h\), since \(9w<a-1/4\). Sum over the fixed number of levels. At the full-rank root each surviving nonlinear divisor contributes \(\le N^{S/4+o(1)}\) by the checked S4al two-place surface estimates in the coordinates \(x\) (squared-width exponent sum \(\le S+o(1)\), corresponding to parameter \(S/3\)). Linear divisors and deficient roots give the stated real affine hyperplanes. \(\square\)

[PROVED] Let
\[
 U_t^*(a,C)=\sup_{\Pi\in\mathrm{Gr}_2(\mathbb R^4)}
 \#\{v\in\mathcal O:v\cdot v=n_t,\ |P_{\Pi^\perp}v^+|\le C N^{-a}\sqrt{\sigma_1n_t}\}.
\]
Then
\[
 \limsup_{t\to\infty}\log_N U_t^*(a,C)
 \le f(a)=25/36-7a/9,\qquad f(3/8)=29/72,\quad f(25/64)=25/64 .
\]
Every \(\alpha<64/25\) is an exchange rate in every round.

*Proof.* There are \(O(N^b)\) phase packets. The mass outside (1)'s hyperplanes is \(N^{b+P+o(1)}\). The summed hyperplane estimate of the companion calculation applies with \(\eta=a-b=2a-3/4+w<a/3\), \(S=2-5a+3\eta\), and gives the same exponent on their union. Thus
\[
 b+P=11/16-3a/4-w/4
 \ \longrightarrow\ 25/36-7a/9\qquad(w\uparrow (a-1/4)/9).
\]
The shell contains signed representatives for the parity words of cost at most \(t\) by Appendix E (multiply length-\(j\) numerators by \((\sqrt2)^{(t-j)/2}\)). Every coset lift is a great circle, and a tube of projective radius \(dN^{-a}\) lies in a projected-width tube with a fixed multiple of \(d\). At \(a=25/64\), the conditional cumulative word count in each Gibbs context at resolution \(2^{-L}\), depth \(j\le\beta L\), \(\beta<64/25\), is \(\ll 1+2^{aj+o(j)}\), by inclusion into the two parity shells at radii \(O(2^{-aj})\). For \(\alpha<\beta\), the Gibbs cost sum below that depth is bounded by \(O_\alpha(1+\sum_j2^{-(1/\alpha-a)j+o(j)})\). Above depth \(\lfloor\beta L\rfloor\) the alphabet information \(\le L+O(1)\) is at most cost divided by \(\alpha\) plus \(O_\alpha(1)\). The Gibbs lemma in the proof of \(\mathrm{thm{:}rate52}\), with a one-bit indicator for this split, gives the assertion. \(\square\)

[PROVED] In the transverse level-by-level comparison using (2), (4), the proper-curve and two-coordinate allowances and the root allowance \(N^{S/4}\), the limiting exponent \(b+P\) at \(w=(a-1/4)/9\) is optimal among the fixed-phase windows \(b=3/4-a-w\) seeded at \(y=w+0^+\), \(w\ge0\), \(0<b\le a\), \(w<2b\).

*Proof.* At the limiting seed transition \(y=w\) set \(V_0=S-2w=a-1/4+w\) and
\[
 (t_1,t_2,t_3,t_4)=V_0(2/5,2/5,1/5,0).
\]
Then \(\sum t_i=V_0\), \(t_3+t_4=V_0/5\), \(t_2/4=t_3/2=V_0/10\). Even at the optimistic \(\kappa=0\), the proper-curve discard allowance has exponent \(V_0/10\), and two-coordinate slicing has a greater allowance. A configuration for these scalar estimates consists of \(\lfloor N^{2w}\rfloor\) transverse nodes of these widths, each with \(\lfloor N^{V_0/10}\rfloor\) units in one class at \(\kappa=0\) and on one proper curve; use different curve labels in different nodes. The root allowance and this level's discard allowance in the comparison charge at least
\[
 b+\max\{S/4,\ 2w+(S-2w)/10\}
 =\max\{11/16-3a/4-w/4,\quad 3/4-a+(a-1/4)/10+11w/10\}.
\]
The first entry decreases, the second increases, and equality is \(9w=a-1/4\). This configuration concerns the width and occupancy inequalities alone. \(\square\)
