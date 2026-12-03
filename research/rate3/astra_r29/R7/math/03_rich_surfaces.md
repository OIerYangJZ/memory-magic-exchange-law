[PROVED] Fix the coordinates of (1) on the whole packet. Let \(Z'=Z_{J'}\), \(J'\subseteq J,\ |J'|\ll eN^b,\ 0<b<2/5\). For fixed \(B_0\ge1\) and fixed positive margins in
\[
 \kappa>\tfrac23(b-b_0)_+,\qquad z>2\kappa+\tfrac14(u-\kappa)_+ ,
\]
let \(\mathcal S=\{S\subset Q^h:\ S\ {\rm geometrically\ integral},\ \dim S=2,\ \deg S\le2B_0,\ |S\cap Z'|>N^z\}\). Any fixed integer \(d\ge1\) satisfying
\[
 \kappa(3d+5)/2>(d+2)(b-b_0)+3b_0                                  \tag{5}
\]
gives \(\sum_{S\in\mathcal S}\deg S\le2d\) for \(N\) sufficiently large, uniformly in the cap, packet and divisors.

*Proof.* Over \(k=\overline K\) write \(A=k[X_0,\ldots,X_4]/(Q^h)\) in coordinates \(ll'=f_3(y_1,y_2,y_3)\), with \(f_3\) a rank-three quadratic form. The rank precludes a factorization of \(f_3\) into linear forms. Thus \(l\) is prime and \(A[1/l]=k[l,l^{-1},y_1,y_2,y_3]\) is factorial. Represent each prime factor there by \(g/l^a\) with \(l\nmid g\) after removal of \(l\)-powers. If \(l^n x\in(g)\), primality gives \(x\in(g)\), so the localized prime contracts to \((g)\). The localized units are \(cl^n\). Comparison of \(l\)-orders factors every element in \(A\) into primes. Removal terminates since the top degree decreases. In a graded domain extreme degrees add, so factors of a homogeneous element are homogeneous. In particular the height-one prime of \(S\) is \((g)\), and distinct surface ideals intersect in their product. For \(j=\deg g\), multiplication by \(g\) gives
\[
 \dim(A/(g))_r=h_r-h_{r-j},\qquad
 {\rm Hilb}_{A/(g)}(T)=\frac{(1-T^2)(1-T^j)}{(1-T)^5},\qquad \deg S=2j .
\]
Here \(h_a=0\) for \(a<0\). A proper additional degree-\(D\) cut has curve degree sum \(\le2jD\) by multiplying the series by \(1-T^D\) and taking its leading Hilbert coefficient. In an affine chart of \(\mathbb P^4\), finite length \(B\) at an isolated point for the ideal \(I\) of three equations would imply
\[
 \binom{n+3}4\le {\rm length}(\mathcal O_{\mathbb A^4,x}/I^n)
 \le B\sum_{i=0}^{n-1}\binom{i+2}2=B\binom{n+2}3 .
\]
The last bound uses generators of \(I^i/I^{i+1}\) over \(\mathcal O_{\mathbb A^4,x}/I\), and contradicts growth of the left side as \(n\to\infty\).

Since \(2\kappa+(u-\kappa)_+/4>u/4\), (2) excludes any proper fixed-degree cut containing all of a rich surface's sampled points. In original homogeneous monic coordinates the evaluation kernel on \(S\cap Z'\) in \(A_j\) is exactly \(kg\). Its rows at \([1:w]\) are in \(O\) of both-place size \(N^{O_{B_0}(1)}\). Signed minors of \(h_j-1\) independent rows give an integral generator \(G\) of the same polynomial height. On the affine chart the quotient by \(Q,G\) is a domain. In its function field the space of \(K\)-derivations has dimension two by a separating transcendence basis. It is also the kernel of the two gradient rows on four variables, since the two equations generate the ideal. A nonzero two-column minor thus cuts a proper section containing all affine singular points.

Suppose distinct \(S_1,\ldots,S_m\) satisfy \(\sum_{i<m}j_i\le d<\sum_{i\le m}j_i\), where \(j_i=\deg G_i\) and \(m\le d+1\). Set \(r_i=d-\sum_{\ell<i}j_\ell\ge0,\ P_i=\prod_{\ell<i}G_\ell,\ n_i=h_{r_i}-h_{r_i-j_i}\). The successive spaces of forms vanishing on all earlier divisors are \(P_i A_{r_i}\), with terminal space zero. Lift an ordinary monomial basis \(M_{i,a}\) of \((A/(G_i))_{r_i}\) from degree \(r_i\) and multiply by \(P_i\). The lifted bases of the successive quotients give a basis of \(A_d\) with \(\sum n_i=h_d\). Write \((P_iM_{i,a})=(M_{\rm monic})C\) as row vectors of forms. By monic reduction \(C\) is integral with both-place entries \(N^{O_{B_0,d}(1)}\) and \(c=\det C\ne0\).

For \(j_i=1\) the real hyperplane has a nonzero spatial coefficient \(h_i\). Upon eliminating that coordinate, its intersection with the shell is a sphere in its real affine metric. Completing the square gives a positive radius from the presence of two distinct real points. Its projective form has rank four. Let \(D_i\ne0\) be the cleared rank-four determinant. Both \(h_i,D_i\) have polynomial height. Exclude rational primes dividing \(2|{\rm N}c|\prod_{j_i=1}|{\rm N}(h_iD_i)|\).

For each \(i\) the singular points cost \(N^{u/4+o(1)}=o(|S_i\cap Z'|)\). At each other point \(w\) choose one nonzero Jacobian minor \(b_w\), with at most \(O_{B_0}(\log N)\) rational primes dividing its absolute norm. With \(\mathcal P=\{p\le(\log N)^4:\ p\ {\rm prime}\}\),
\[
 |\mathcal P|\gg(\log N)^4/\log\log N,\qquad
 \sum_{p\in\mathcal P}\sum_i
 \frac{\#\{w\in(S_i\cap Z')_{\rm sm}:p\mid{\rm N}b_w\}}{|S_i\cap Z'|}
 \ll_{B_0,d}\log N.
\]
Indeed \(\binom{2n}n\ge4^n/(2n+1)\) and \(v_p\binom{2n}n\le\lfloor\log_p(2n)\rfloor\). The common exclusions remove \(O_{B_0,d}(\log N)\) primes. Some remaining \(p\) leaves at least half the points of each group good simultaneously. Each good minor is a unit at *every* \(\mathfrak p\mid p\).

Take \(k_p=\lceil\kappa\log N/(2\log p)\rceil\). Since \(p\ne2\), all local ramification indices are one and \(\prod_{\mathfrak p\mid p}q_{\mathfrak p}=p^2\). There are at most \(p^8\) initial affine tuples. A smooth tuple has at most \(q_{\mathfrak p}^2\) lifts per digit at \(\mathfrak p\), since two free digits determine the other two by the invertible minor. The number of occupied good classes modulo \(p^{k_p}O^4\) on each surface is therefore at most
\[
 p^8\,p^{4(k_p-1)}=N^{2\kappa+o(1)} .
\]
One class on each \(S_i\) has size \(\gg N^{z-2\kappa-o(1)}\). By (2) this exceeds the occupancy of every proper degree-\(\le d\) cut of \(S_i\). In particular the \(n_i\) columns \(P_iM_{i,a}\) evaluate independently there, since every nontrivial combination restricts to the nonzero product of \(P_i\) and a nonzero monomial-basis combination in the domain \(A/(G_i)\). Select \(n_i\) independent rows. Earlier rows vanish on all later columns. The full determinant is a product of nonsingular diagonal blocks, equal up to sign to \(c\Delta_d\). In particular \(\Delta_d\ne0\) and \(v_{\mathfrak p}(c)=0\).

Fix \(\mathfrak p\mid p\) with \(v_{\mathfrak p}(p)=1\). At a smooth base row, recursively solve \(Q=G_i=0\) in the completed integer ring as series in two free differences with zero constant term for both dependent differences. At each homogeneous degree the same unit matrix solves the two linear coefficient equations. On \(\mathfrak p\)-inputs the series converge. Two solutions with the same free coordinates in the class agree modulo every successive power by the invertible linearization. All free differences lie in \(\mathfrak p^{k_p}\). In the row expansion through any precision, repeated parameter monomials in the same block give proportional coefficient rows. Thus
\[
 v_{\mathfrak p}(\det_i)\ge k_p E_2(n_i).
\]
For \(j_i\ge2,\ r=r_i\ge1\), use \(n=n_i\ge r^2+(r+1)^2\) to obtain
\[
 E_2(n)\ge 2rn-\sum_{l<2r,\ l\ge0}(2r-l)(l+1)
 =2rn-\binom{2r+2}{3}\ge rn
 \ge\sum_{a=\max(0,r-j_i+1)}^{r}a(a+1)^2.                          \tag{6}
\]
Indeed \(3n-(2r+2)(2r+1)\ge2r^2+1\). For \(r=0\) both endpoint sums vanish.

For \(j_i=1,\ n_i=(r+1)^2\), factor the integral \(P_i(w)\) from each diagonal row. The eliminated homogeneous form is unimodular at \(\mathfrak p\). In odd residue characteristic split off a unit diagonal value and its unimodular orthogonal complement successively, since a form with no unit value has zero reduction by polarization. Adjoin square roots of the diagonal units and of \(-1\) in a valued extension, where they remain units. Pair the four squares into \(AD-BC=0\) by a linear change with unit determinant, using \(2\) invertible. Normalize the extension valuation by \(v(p)=1\). One common homogeneous entry, say \(A\), is a unit at all rows since \(X_0=1\) and the transformations have integral inverses. In that chart the rows are \(A(1,U,V,UV)\) in the four section coordinates, up to permutation. Both parameters agree modulo \(p^{k_p}\) throughout the block. After unit row scalings, degree-\(r\) restricted columns are integral combinations of the \((r+1)^2\) monomials \(U^\alpha V^\beta,\ 0\le\alpha,\beta\le r\). Translation by the base parameters is an integral basis change of determinant one. Column divisibility gives
\[
 v_{\mathfrak p}(\det_i)\ge k_p\sum_{\alpha,\beta=0}^r(\alpha+\beta)=k_p\,r(r+1)^2 .
\]
The intervals of indices in (6) and the singleton indices for the hyperplanes partition \(\{0,\ldots,d\}\). Thus
\[
 |{\rm N}\Delta_d|\ge\prod_{\mathfrak p\mid p}q_{\mathfrak p}^{\,k_p S_d}
 =p^{2k_pS_d}\ge N^{\kappa S_d}.
\]
Condition (5) contradicts (3) for all large \(N\). Its leading comparison is \(\kappa d^4/4>(b-b_0)d^4/6\) at fixed positive slope margin, so such \(d\) exists. \(\square\)
