[PROVED] Let \(K=\mathbb Q(\sqrt2),\ \mathfrak o=\mathbb Z[\sqrt2]\), with conjugation \(z\mapsto z'\). Let \(1\le H_1\le H_2\le H_3\le H_4\le N^C\), and let
\[
 Z\subset\{z\in\mathfrak o^4:|z_i|,|z_i'|\le H_i,\ Q(z)=G(z)=0\}.
\]
Suppose \(Q\in\mathfrak o[z]\) defines a nonsingular real ellipsoid and its coefficients at both places have absolute value \(\le N^C\). Let \(G\in K[z]\), \(\deg G\le d\), \(Q\nmid G\), \(d,C\) fixed. Suppose each real affine two-plane contains at most \(U=N^{o(1)}\) points of \(Z\), uniformly. Outside \(O_d(1)\) affine hyperplanes the number of points satisfies
\[
 |Z_{\rm rem}|\le N^{o(1)}
       \min\{H_1^2 H_4^{1/2},\ (H_2 H_3)^{7/8} H_4^{1/2}\}.
 \tag{1}
\]

*Proof.* The slices \(z_1=c\) give \(O(H_1^2)\) values by integral norm spacing. The slice quadrics are empty, singletons or nonsingular ellipsoids. The slice and curve bounds of \(\texttt{curves.md}\) give the first estimate outside at most \(d\) exceptional slices. In a nonexceptional slice its planar components contribute \(O_d(U)\).

Write \(T\) for the homogenizing variable and \(Q^h\) for the degree-two homogenization. The complex homogeneous coordinate ring \(A=\mathbb C[T,z_1,z_2,z_3,z_4]/(Q^h)\) is factorial. Indeed by an invertible complex linear transformation its equation is \(xy+uv=t^2\), where \(x\) is prime since \(uv-t^2\) is irreducible. The localization at \(x\) is \(\mathbb C[x^{\pm1},u,v,t]\). A nonunit irreducible of \(A\) not associated to \(x\) remains a nonunit irreducible upon localization by clearing powers of the prime \(x\) from any factorization. It is therefore prime in the localization and in \(A\) by clearing powers of \(x\) again. Factorization terminates by additivity of the highest degree in the grading, with degree-zero part \(\mathbb C\).

Factor \(G^h\) in \(A\). Its irreducible factors are homogeneous by additivity of the least and greatest degrees. For each factor \(P\) of degree \(j\) choose a homogeneous polynomial representative. Factors associated to \(T\) contribute nothing. Degree-one factors give at most \(d\) real hyperplanes by taking a nonzero real or imaginary part of their affine equations, discarding empty affine sections. Take \(j\ge2\) and the subset \(Z_P\) on \(P\). If some form of degree \(j\) outside \((Q^h,P)\) vanishes on \(Z_P\), the four-coordinate curve cut bound of \(\texttt{curves.md}\) gives \(O_{d,\epsilon}(U+H_4^{1/2+\epsilon})\). Otherwise the nullspace in degree \(j\) modulo \(Q^h\) on \(Z_P\) is precisely the line of \(P\). Use homogeneous monomials omitting multiples of \(z_4^2\) as a basis there before imposing \(P\), since the coefficient of \(z_4^2\) in \(Q^h\) is a nonzero constant. The evaluations at \((1,z)\) are integral. Maximal minors of independent evaluation rows now give a representative for \(P\) over \(\mathfrak o\) with coefficients of absolute value \(\le N^{O_{C,d}(1)}\) at both places. Write \(P_0(z)=P(1,z)\).

There is a two-column minor \(J\) of the affine Jacobian of \((Q,P_0)\) which is nonzero on the component as a polynomial function. Indeed on the projective chart \(x=1\) in the displayed split quadric, eliminating \(y\) identifies the chart with affine three-space. The factor gives a reduced irreducible polynomial there, since \(P\) is prime, not \(x\), and homogeneity recovers its localization by adjoining the invertible coordinate \(x\). Some partial derivative of that polynomial is nonzero modulo it by characteristic zero. This rank-two condition passes through the invertible changes of chart on \(T\ne0\) by the chain rule. The subset on \(J=0\) satisfies the same four-coordinate curve cut estimate.

Put \(D=2j\) and fix \(\epsilon>0\). Set \(H_*=(H_2H_3)^{1/2}\) for \(j\ge3\). For \(j=2\), put \(q_\infty=Q^h(0,z),\ f=P(0,z)\). If \(f\in(q_\infty,z_1)\), then \(P=c Q^h+z_1 l+T m\) with linear forms \(l,m\). In each \(z_1=c_0\) slice this gives an affine linear equation modulo \(Q\), hence at most \(U\) points outside the exceptional slices of (4) of \(\texttt{curves.md}\). These components cost \(O(H_1^2 U)\) outside \(O_d(1)\) hyperplanes. Otherwise take
\[
 H_*=
 \begin{cases}
 (H_1H_2)^{1/2},
 &q_\infty(0,0,z_3,z_4)=f(0,0,z_3,z_4)=0
   \text{ has no common projective point},\\
 (H_1H_3)^{1/2},&\text{otherwise}.
 \end{cases}
 \tag{4}
\]
In the first case the projective projection to \([T:z_1:z_2]\) has no base points. Set \(L=N^\epsilon H_*^{1/\sqrt D}\). Select \(O_{d,C,\epsilon}(1)\) distinct rational odd primes
\[
 L<p\le L(\log L)^2 .
\]
There are enough, since \(4^n/(2n+1)\le {2n\choose n}\le(2n)^{\pi(2n)}\), the exponent of each prime power in the factorial quotient being obtained from a sum of floor differences each at most one. Thus \(\pi(X)\gg X/\log X\). Each nonzero integer \(\operatorname N J(z)\) has absolute value at most \(N^{O_{d,C}(1)}\). With more than \(O_{d,C}(1)/\epsilon\) selected primes every point with \(J(z)\ne0\) has \(J(z)\) invertible modulo at least one \((p)\).

For such a prime, the number of residue classes of the points with \(J\) invertible is \(O_d(p^4)\). Indeed \(\mathfrak o/(p)\) is a field of size \(p^2\) or a product of two fields of size \(p\), by reduction of \(X^2-2\). Over a field of size \(q\), fix the two coordinates complementary to the columns of \(J\). The two remaining polynomial equations have \(O_d(1)\) solutions with nonzero Jacobian. After removing their gcd over the algebraic closure, the nonzero-Jacobian solutions persist, since the gradients are dependent at a common-factor zero. For coprime bivariate polynomials the resultant in one variable is nonzero of bounded degree if both have positive degree in that variable, and at most \(O_d(1)\) common zeros occur over each resultant root since there is no common vertical factor. Polynomials independent of one variable give the bound directly by substitution. This gives \(O_d(q^2)\) classes per field.

For a fixed residue class take \(z_0\) in the class. In each fixed degree \(k\) a homogeneous monomial basis on the component corresponds at \(T=1\) to affine monomials of degree \(\le k\). Their number is
\[
 h_k=[v^k]\frac{(1-v^2)(1-v^j)}{(1-v)^5}=\tfrac D2 k^2+O_d(k+1).
\]
Indeed multiplication by \(Q^h\) in the polynomial ring and multiplication by \(P\) in its quotient by \(Q^h\) are injective. Restriction to \(T=1\) introduces no relation by homogeneity and primality. Use homogeneous graded reverse lexicographic order with \(z_4>z_3>z_2>z_1>T\): at equal total degree, smaller exponent in the last differing variable comes first in descending order. Call monomials outside the leading ideal standard. These give a basis by leading terms and repeated leading term subtraction. The leading monomial of \(Q^h\) is \(z_4^2\). If the last variable \(v\) of such an order is a nonzero divisor in a homogeneous quotient, no minimal leading generator uses \(v\). Indeed leading monomial divisible by \(v\) implies that the entire homogeneous polynomial is divisible by \(v\); cancellation stays in the ideal. Moreover the leading ideal after setting \(v=0\) is the preceding leading ideal restricted to the other variables, since a homogeneous representative with nonzero reduction has the same leading monomial as its reduction. Apply this to \(T\) in the domain \(A/(P)\). The degree-\(k\) standard monomials dehomogenize to a nested basis of affine monomials of degrees \(\le k\), with globally free \(T\)-exponent before dehomogenization.

For \(j=2\) in (4), \(q_\infty|_{z_1=0}\) is a nondegenerate ternary quadratic by definiteness. Hence \(z_1\) is prime in \(\mathbb C[z]/(q_\infty)\), and \(f\) is not divisible by \(z_1\) there. In this domain \(z_1 u=fv\) implies \(z_1\mid v\), and cancellation gives \(f\mid u\). Thus \(z_1\) is a nonzero divisor modulo \((q_\infty,f)\). The same leading term argument after \(T=0\) shows that the standard monomials have a globally free \(z_1\)-exponent. For the first case of (4), in the quotient by \(q_\infty,z_1,z_2\) the two remaining variables satisfy a product of distinct linear forms. The image of \(f\) is divisible by neither form and therefore is a nonzero divisor. Reducing \(z_2u=fv\) modulo \(z_2\) in \(\mathbb C[z_2,z_3,z_4]/(q_\infty|_{z_1=0})\) gives \(z_2\mid v\), so \(z_2\) is also a nonzero divisor after quotient by \(f\). Now the \(z_2\)-exponent is globally free as well. For \(h=h_k\) the total affine degree of the basis is
\[
 A_k=k h_k-\sum_{l=0}^{k-1} h_l=\tfrac D3 k^3+O_d(k^2+1).
\]
For fixed \(j\) there are only finitely many monomial ideals with this cumulative Hilbert function \((h_k)_{k\ge0}\). Indeed from any sequence of distinct such ideals take a diagonal subsequence with eventual membership for each monomial. The limit set is a monomial ideal and has the same Hilbert function in every degree. A monomial ideal has finitely many minimal generators since every infinite sequence of indices in \(\mathbb Z_{\ge0}^4\) has a coordinatewise nondecreasing subsequence, by successive one-coordinate extraction. All limit generators are then in every sufficiently late ideal of the subsequence. Inclusion plus degreewise equality of Hilbert functions forces equality, a contradiction.

Let \(M=M_d>2\) exceed every generator exponent of these finitely many ideals for \(2\le j\le d\). In each coordinate split exponent values into the singletons \(0,\dots,M-1\) and the ray \([M,\infty)\). Each product of such pieces contains either only standard monomials or none, by divisibility by the generators. In a standard piece at most two indices are free, since three free indices give \(\gg k^3\) monomials in degrees \(\le k\). The fourth index is bounded. Each piece with two free indices contributes \(k^3/6+O_d(k^2+1)\) to the sum of each free exponent and \(O_d(k^2+1)\) to the sum of each fixed exponent, by summing over the translated triangle of indices of degree \(\le k\). The pieces with at most one free index contribute \(O_d(k^2+1)\) to every sum. Consequently the sum of logarithmic monomial heights \(\sum_\alpha\sum_i\alpha_i\log H_i\) over the standard basis is at most \(A_k\log H_*+O_d((k^2+1)\log H_4)\), since their pair contributes at most \(2\log H_*\). Indeed a globally free index must be one of the two free indices of every two-index piece: otherwise freeing it there would give at least three free indices, contradicting \(h_k=O_d(k^2)\). For any \(h\) rows in this class, their evaluation determinant \(\Delta\in\mathfrak o\) therefore has
\[
 |\operatorname N\Delta|\le (h!)^2 H_*^{2 A_k}H_4^{O_d(k^2+1)}.
 \tag{2}
\]

Let \(B_h\) be the sum of the \(h\) smallest total degrees of distinct monomials in two variables. There are \(r+1\) of degree \(r\), hence
\[
 B_h=\tfrac{2\sqrt2}{3}h^{3/2}+O(h),\qquad
 A_k/B_h=1/\sqrt D+O_d(1/k).
\]
Then \(\Delta\in p^{B_h}\mathfrak o[1/J(z_0)]\). To see this, use the two free coordinate increments \(X,Y\) about \(z_0\). Over \(\mathfrak o[1/J(z_0)]\) the dependent increments are formal series in \(X,Y\) with zero constant terms solving the two equations. In each successive positive degree the unknown coefficients solve a linear system with matrix the chosen two-column Jacobian at \(z_0\), hence with invertible determinant. Evaluated at increments in \(p\mathfrak o\) and truncated below any degree \(b\), these series give the actual dependent increments modulo \(p^b\) in the localized ring. Indeed they solve the equations modulo \(p^b\) and agree with the actual solution modulo \(p\). Agreement modulo \(p^l\) improves to agreement modulo \(p^{l+1}\), for \(1\le l<b\), by the invertible Jacobian modulo \(p\) and Taylor expansion of the difference. Thus each evaluation column is a linear combination of the two-variable monomial columns modulo \(p^b\), with the column of degree \(r\) divisible by \(p^r\). Expand the determinant with \(b>B_h\). Repeated monomial columns have zero determinant, and distinct choices have degree sum at least \(B_h\). Since \(J(z_0)\) is a unit modulo \((p)\), this gives \(\Delta\in p^{B_h}\mathfrak o\).

For \(k=k(d,C,\epsilon)\) large the right side of (2) is \(<p^{2B_h}\) for all sufficiently large \(N\), by \(\log p\ge\epsilon\log N+(\log H_*)/\sqrt D\). Consequently every such determinant vanishes. The monomial basis gives a polynomial of degree at most \(k\) outside \((Q^h,P)\) after homogenization, vanishing on the entire class. Write \(z=z_0+p u\) there. Both embeddings of the integral variable \(u\) have sup norm \(\le 2 H_4/p\). The affine map preserves the ellipsoid, the projective cut degrees and the two-plane occupancy bound in the transformed coordinates. The four-coordinate curve cut estimate thus gives
\[
 \#Z_P\ll_{d,C,\epsilon} U+H_4^{1/2+\epsilon}
 +\sum_{p}p^4\left(U+(2+2H_4/p)^{1/2+\epsilon}\right)
 \le N^{O_{C,d}(\epsilon)+o(1)} H_*^{7/(2\sqrt D)}H_4^{1/2}.
\]
Here \(H_4/H_*^{1/\sqrt D}\ge1\), \(D\ge4\). Sum over components and let \(\epsilon\downarrow0\) after taking upper logarithmic limits. The union of the two exceptional hyperplane collections yields (1). \(\square\)

[PROVED] If \(t_i=\log_N H_i^2\) satisfy \(\sum_i t_i\le 3\eta+o(1)\), (1) gives
\[
 |Z_{\rm rem}|\le N^{111\eta/128+o(1)} .
 \tag{3}
\]
Indeed the broken quadratic components cost exponent at most \(t_1+o(1)\). For \(D=4\) in (4), the slice and modular estimates give
\[
 \min\{t_1,7(t_1+t_3)/16\}+t_4/4
 \le 37t_1/64+21t_3/64+t_4/4
 \le \tfrac{37}{128}\textstyle\sum_i t_i .
\]
Use the convex weights \(1/4,3/4\), then \(t_1\le t_2,\ t_3\le t_4\). At \(t_1=t_2=21\eta/32,\ t_3=t_4=27\eta/32\) both are equalities. For \(D\ge6\), \(7/(4\sqrt D)\le3/4\), hence the exponent is at most
\[
 \min\{t_1,3(t_2+t_3)/8\}+t_4/4
 \le 4t_1/15+11(t_2+t_3)/40+t_4/4
 \le\tfrac4{15}\textstyle\sum_i t_i
\]
by weights \(4/15,11/15\) and \(t_2+t_3\le2t_4\). \(\square\)
