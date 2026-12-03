[PROVED] Let \(2\le W_4\le W_3\le W_2\le W_1\le N^{O(1)}\).
Let \(P\subset\mathbb Z^4,\ |x_i|\le W_i\), on a nonsingular affine ellipsoid \(F=0\) over \(\mathbb Q\) with positive definite quadratic part. Suppose every affine real two-plane contains \(N^{o(1)}\) points of \(P\). For every union \(C\) of curves on the ellipsoid of bounded total degree,
\[
                  |P\cap C|\le N^{o(1)}W_2^{1/4}.                     \tag{1}
\]
For \(G\) quadratic and \(F,G\) of rational coefficient height \(N^{O(1)}\), with geometrically integral projective complete intersection \(S=V(F^{\rm hom},G^{\rm hom})\),
\[
                  |P\cap S|\le N^{o(1)}(W_2W_4)^{1/2}.                \tag{2}
\]

*Proof.* For (1) discard planar components by hypothesis and non-\(\mathbb Q\)-stable components by intersecting with a distinct conjugate. A remaining degree-\(m\) curve has even degree because its infinity section consists of conjugate pairs with equal multiplicities. Degree two implies planarity, hence \(m\ge4\). By the finite projection construction of checked F3, 02_packets (2), choose bounded integral \(L\in\langle x_2,x_3,x_4\rangle\) avoiding all its infinity points and bounded integral \(Y\in\langle x_1,x_2,x_3,x_4\rangle\) separating the \(m\) generic points above \(L\). Each choice excludes boundedly many linear conditions on an integer coefficient grid. The plane image has degree \(\le m\) and \(Y\)-degree \(m\). The projection to \(L\) is finite with fibres of size \(\le m\).

Use columns \(L^iY^j,\ 0\le i\le d,\ 0\le j<4\), with \(h=4(d+1),\ M=\binom h2,\ I=2d(d+1),\ J=6(d+1)\) their count, Vandermonde degree and exponent sums. Scale \(L,Y\) by \(O_m(1)W_2,O_m(1)W_1\) to a unit square. The real graph subdivision of F3, 02_packets (2), gives \(O_{d,m}(\log N)\) intervals on which the scaled column functions after horizontal rescaling have bounded derivatives through order \(h-1\), apart from endpoint intervals of scaled length \(O(W_2^{-3})\), each supporting \(O_m(1)\) integral \(L\)'s. The cuts use vertical tangencies, implicit derivative numerators and dyadic distances to their endpoints, depending only on the real image curve. In a subinterval of relative length \(\lambda\), divided differences give the unscaled integer determinant bound
\[
              |\Delta|\ll_{d,m} W_2^I W_1^J\lambda^M .
\]
At \(\lambda=c_{d,m}(W_2^I W_1^J)^{-1/M}\) all full determinants vanish. A nonzero column relation cuts the curve properly by \(Y\)-degree in \(O_{d,m}(1)\) points. Since \(I/M\to1/4,\ J/M\to0\), summing gives (1).

For (2) put \(u=x_4\). If \(u\) vanishes on a component at infinity, that component is the conic \(x_0=x_4=F^{\rm hom}=0\), by positive definiteness of the ternary quadratic form there. Each section \(u=t\), being proper, has affine components of total degree at most two, hence planar. There are \(O(W_4)\) integer levels. Otherwise choose \(v=x_2+b x_3+b^2x_4\), bounded integer \(b\), missing the at most four points of \(S_\infty\cap V(u)\). The common base point is outside the positive quadric. As in F3, 06_surfaces (1), \([x_0:u:v]\) is finite of degree four, since a projective plane fibre has no common component of the two restricting quadrics and has length four by their Hilbert series. Some bounded integral linear \(y\) separates the four geometric generic points. The columns
\[
        u^i v^j y^\ell,\qquad i+j+\ell\le D,\quad 0\le\ell<4
\]
are independent. Put \(h=2D^2+O(D)\), \(E(k)=\sum_{i=1}^k e_i\), where \((e_i)\) lists the degrees of all monomials in two variables in increasing order. Then \(E(k)=2\sqrt2\,k^{3/2}/3+O(k)\), \(E(h)=8D^3/3+O(D^2)\). Each primary exponent sum is \(2D^3/3+O(D^2)\), and that of \(y\) is \(O(D^2)\). For \(U=(W_2 W_4)^{1/4}\) and nonzero \(\Delta\),
\[
 \log|\Delta|/E(h)\le\log U+O(1+D^{-1}\log N).                       \tag{3}
\]

Clear denominators. The finite-field quadric-pencil calculation of checked S4al, global (2), (5), gives an integer \(b_0\ne0\) of size \(N^{O(1)}\) such that \(\#S(\mathbb F_p)\le p^2+O(p)\) for \(p\nmid b_0\). Indeed the order-three minors of the pencil have no common zero in characteristic zero, since a rank-\(\le2\) member would force a hyperplane component. Two bounded linear combinations with nonzero resultant, together with \(2\det F^{\rm hom}\), exclude the bad primes. The remaining pencils have at most five singular members, all of rank \(\ge3\). Their projective quadric counts in five variables are \(1+p+p^2+p^3\) with error zero for odd ranks and \(O(p^2)\) for rank four. Summation over the pencil gives the estimate.

A Jacobian minor contains the singular locus in a proper curve section costing \(N^{o(1)}W_2^{1/4}\) by (1). For each remaining point choose a nonzero integer Jacobian minor \(b_x\) of absolute value \(N^{O(1)}\). The estimates
\[
 \sum_{p\le X}\frac{\log p}{p}=\log X+O(1),\qquad
 \sum_{p\mid n}\frac{\log p}{p}\le2\log\log N+O(1)
 \quad(0<|n|\le N^{O(1)})
\]
follow from \(\log(\lfloor X\rfloor!)=\sum_{p^k\le X}\lfloor X/p^k\rfloor\log p\), using \(\sum_{p^k\le X}\log p=O(X)\) by the dyadic central binomial coefficient bound, and splitting prime divisors at \((\log N)^2\). Assign to each point a prime \(l\le(\log N)^4\) prime to \(b_0 b_x\). Fix \(l\). In a smooth class modulo \(p^k\) every \(s\)-rowed polynomial evaluation minor has valuation \(\ge kE(s)\). The two dependent variables are convergent integral series in two free differences by recursion on degree with invertible Jacobian minor, and repeated parameter monomials give zero in the determinant. A smooth class modulo \(p\) has at most \(p^{2(k-1)}\) occupied lifts.

For \(h\) rows of one class modulo \(M=l^k\), including \(M=1\), put \(h_p=\#\{x:p\nmid b_x\}\). At \(p\nmid b_0 l\) block expansion and convexity give
\[
 v_p(\Delta)\ge \frac{2\sqrt2}{3}
       \frac{h_p^{3/2}}{p(1+O(1/p))}-O(h).
\]
Sum for \(p\le D\) using \((h_p/h)^{3/2}\ge1-3(1-h_p/h)/2\), the preceding prime sums row by row, and \(hD/E(h)=O(1)\). Adding the \(l\)-adic valuation gives
\[
 \log|\Delta|/E(h)\ge\log M+\log D-O(1+\log\log N).                   \tag{4}
\]
Fix \(\epsilon>0\) and use \(D=\max(D_0,\lceil U N^\epsilon/M\rceil)\), \(D_0\) sufficiently large. Equations (3),(4) force all full determinants to vanish. Each occupied class has a proper cutting divisor of total curve degree \(\le4D\). Choose successive \(l\)-power moduli from 1 up to the first power \(\ge U N^\epsilon\) in \(O_\epsilon(1)\) steps of ratio \(\le N^\epsilon\), by truncating the final step in the exponents. There are \(O(M^2)\) occupied nodes per level by the pencil and smooth lift estimates. At a child of a parent, intersections of distinct curves from their two cuts have cardinality \(O(D_{\rm par}D_{\rm child})\) by the degree product bound. Summed over levels this costs \(O_\epsilon(U^2 N^{3\epsilon+o(1)})\). Every remaining point lies on a common component from root through leaf because at each edge the two nonempty lists of components through the point must be the same singleton. There are \(O_\epsilon(U N^\epsilon)\) root components and every surviving component has bounded degree by the leaf cut. By (1) they cost \(U W_2^{1/4}N^{\epsilon+o(1)}\le U^2 N^{\epsilon+o(1)}\). Sum over the \(N^{o(1)}\) primes \(l\), then take arbitrarily small \(\epsilon\). \(\square\)

[PROVED] Write \(z^\pm=X\pm\sqrt2Y\), \((X,Y)\in\mathbb Z^8\), \(|z^\pm|^2=W^\pm\), \(R_\pm=\sqrt{W^\pm}\asymp R=N^{1/4}\). Let a rational affine \(r\)-flat have injective rational affine coordinates \(a_1,\ldots,a_r\) on it, integer on a finite point set \(P\) of this shell, with \(|a_i|\le W_i\), \(N^{O(1)}\ge W_1\ge\cdots\ge W_r\ge2\). Suppose the inverse chart has rational coefficients of height \(N^{O(1)}\). Assume the shell plane bound E5 in \(z^+\)-space. Put \(V_r=\prod_i W_i\). For \(r=4\), except on a flat satisfying (7) below,
\[
              |P|\le N^{o(1)}\max\bigl((W_2W_4)^{1/2},W_3\bigr).      \tag{5}
\]
For \(r=5\),
\[
 |P|\le N^{o(1)} V_5^{2/5} + |P_{\rm exc}|,\qquad
 |P_{\rm exc}|\le N^{o(1)}W_3 W_4 .                                   \tag{6}
\]
Here \(P_{\rm exc}\) lies in at most one slice \(a_5=\mathrm{const}\) with
\[
         z^-/R_-=O z^+/R_+,\qquad O\in{\rm O}(4),                     \tag{7}
\]
as an identity on that entire slice. Every four-flat on which the two real shell quadric polynomials are proportional satisfies (7). In a physical tube \(|P_{\Pi^\perp}z^+|\ll R_+N^{-3/8}\) every such four-flat contains \(O(R)\) shell points. In particular every affine rational four-flat in the tube contains \(N^{1/4+o(1)}\) points as an upper bound. For \(6\le r\le8\),
\[
                      |P|\le N^{o(1)} V_r^{(r-3)/r}.                   \tag{8}
\]

*Proof.* The two rational polynomials in the chart are
\[
 F=|X|^2+2|Y|^2-(W^++W^-)/2,\qquad
 G=2X\cdot Y-(W^+-W^-)/(2\sqrt2).
\]
The quadratic part of \(F\) is positive definite. On a four-slice with a zero-radius or empty real ellipsoid the count is at most one. Otherwise \(F^{\rm hom}=0\) there is a smooth projective quadric. A chart two-plane maps into an affine real plane of dimension \(\le2\) in \(z^+\)-space, injectively on rational points by linear independence of \(1,\sqrt2\). Thus its \(P\)-occupancy is \(N^{o(1)}\). If \(G\) is not a multiple of \(F\), its nonzero projective quadratic section either is a geometrically integral quartic as in (2) or has only hyperplane-section components, with possible repetition. Indeed the homogeneous coordinate ring over \(\overline{\mathbb Q}\) is factorial by the checked quadric lemma S4al, algebra (A2), and prime factors of a degree-two element have degrees adding to two. A complex hyperplane's real affine points lie in a real hyperplane. Each hyperplane costs \(O(W_3)N^{o(1)}\) by slicing with whichever of \(a_3,a_4\) is nonconstant on it. This proves (5).

On a four-flat the polynomial identity \(G=cF\) has \(c\in\mathbb Q\) by comparison of a nonzero square coefficient in the rational chart. Hence the shell quadrics \(F\pm\sqrt2G\) are nonzero proportional polynomials. The quadratic parts give equal kernels for the linear maps to the two embedding spaces, hence trivial kernels by injectivity of the combined map. Write \(z^-/R_-=A z^+/R_++d\). The identity \(|Au+d|^2-1=s(|u|^2-1)\) gives \(A^tA=sI,\ A^td=0,\ s=1\), proving (7). Such a four-flat is linear through the ambient origin. In the tube, distinct points of it have
\[
  1\le |z_1^+-z_2^+|\,|z_1^--z_2^-|
    =(R_-/R_+)|z_1^+-z_2^+|^2
\]
by a nonzero integral coordinate norm. Cover the physical tube by \(O(R)\) Euclidean balls of bounded radius by partitioning the core circle into arcs of unit unnormalized length. Each has bounded occupancy by separation. For an arbitrary rational four-flat choose four coordinates of \((X,Y)\) independent on its direction space. All have size \(O(R)\). For flats spanned by shell points, minors give inverse charts of polynomial height. If the points span dimension \(\le3\), fix at most one such coordinate and apply E5. Thus (5),(7) give the asserted four-flat estimate. Without the tube (5) still applies on all nonproportional four-flats.

On a five-flat slice by \(a_5\). At most one four-slice can satisfy (7) since the parallel slices are disjoint and (7) makes the four-flat the linear graph through zero. In every other slice use (5). Thus the nonexceptional count is bounded by \(N^{o(1)} W_5\max((W_2W_4)^{1/2},W_3)\le N^{o(1)}V_5^{2/5}\). For the last inequality write \(w_i=\log W_i\) as a nonnegative combination of the vectors \((1,\dots,1,0,\dots,0)\). Both linear exponent inequalities hold on each of the five vectors. On the exceptional slice fix \(a_3,a_4\) and apply E5. This proves (6).

For \(r\ge6\) fix \(a_6,\ldots,a_r\) and apply (6). The first exponent satisfies
\[
 \sum_{i=6}^r w_i+\tfrac25\sum_{i=1}^5 w_i
                   \le \tfrac{r-3}r\sum_{i=1}^r w_i .
\]
For \(w_3+w_4+\sum_{i=6}^r w_i\) the ratio to \(\sum_iw_i\) on the length-\(k\) prefix vectors is \(0,0,1/3,1/2,2/5\) for \(k\le5\) and \((k-3)/k\) for \(k\ge6\). This proves (8). \(\square\)
