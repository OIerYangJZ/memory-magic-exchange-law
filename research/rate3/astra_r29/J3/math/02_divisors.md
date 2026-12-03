[PROVED] Let \(K=\mathbb Q(\sqrt2)\), \(O=\mathbb Z[\sqrt2]\), \(N=2^j\), \(Q(z)=z\cdot z-4n_j\), \(R_\pm=2\sqrt{n_j^\pm}\asymp N^{1/4}\). Write \(Z\subset O^4\cap\{Q=0\}\) for the doubled signed shell points of a tube of normalized radius \(O(e)\) and a phase interval of length \(O(B)\), where
\[
 e=N^{-a},\quad B=N^{-a+b},\quad 0\le b<a,\quad
 b_0=2a-\tfrac34,\quad T_b=2-5a+3b,\quad k=k_b=\tfrac23(b-b_0)_+.
\]
In full affine rank take the integral two-place packet coordinates \(x_i=n_i\cdot(z-z_0)\), of both-place diameters \(O(N^{t_i/2})\), with \(t_1\ge t_2=u\ge t_3=v\ge t_4=w\ge0\), \(\sum t_i=T_b+O(1/\log N)\). Put \(W=K n_3+K n_4\). A hyperplane \(H\) below is affine over \(K\), with normal \(n_H\) in the original \(z\)-coordinates. For any bounded-degree curve union \(C\subset H\cap\{Q=0\}\), and one class \(A\) of the original integral rows \(z\bmod p^\ell O^4\), \(p^{2\ell}=N^{\kappa+o(1)}\),
\[
 \#(Z\cap C\cap A)\le N^{(v-\kappa)_+/4+o(1)}\qquad(n_H\notin W).
 \tag{1}
\]
Moreover
\[
 \#(Z\cap H)\le
 \begin{cases}N^{w+o(1)},& n_H\notin K n_4,\\
               N^{v+o(1)},& n_H\in K n_4,\end{cases}\qquad
 \#Z\le N^{v+w+o(1)}. \tag{2}
\]

*Proof.* Fixing \((x_3,x_4)\) leaves an affine two-plane, of occupancy \(N^{o(1)}\) by E5. The number of values of \(x_i\) is \(O(1+N^{t_i})\) by (H3). Fixing \(x_4\) on \(H\) leaves an affine two-plane if \(n_H\notin K n_4\); otherwise fixing \(x_3\) on \(H\) does so. This gives (2).

For (1) translate the transformed coordinates by a class member and divide by \(p^\ell\). The resulting coordinates are integral, with exponents \(t_i'=(t_i-\kappa)_++o(1)\). In these coordinates \(H\) has a nonzero linear coefficient among the first two. The common zero set of \(x_0,x_3,x_4\) in its projective closure is a single real projective point. The quadratic part at infinity is positive definite there, so this point lies outside the quadric. Distinct geometric components of bounded degree meet in \(O(1)\) points by S4al (A1); thus components not stable over \(K\) cost \(O(1)\) by conjugation. Planar components cost \(N^{o(1)}\). For each remaining affine component, let \(\overline C\) be its integral projective closure of degree \(m\). The infinity divisor consists of nonreal conjugate pairs of equal multiplicities, so \(m\) is even; a degree-two curve is planar, hence \(m\ge4\). Each infinity point excludes at most one coefficient \(c\) in \(L=x_3+cx_4\), because \(x_3,x_4\) never vanish together there. Some \(c\in\{0,\ldots,m\}\) makes \([x_0:L]\) base-point-free on \(\overline C\). Its geometric generic fibre has degree \(m\).

The projection determinant computation of checked F3, \(02\), (2), now uses this \(L\) of both-place diameter \(O_m(N^{(v-\kappa)_+/2+o(1)})\). Explicitly, choose a bounded integral linear form \(Y\) separating the \(m\) generic fibre points by avoiding the \(\binom m2\) pairwise equality hyperplanes on a bounded grid. The columns \(L^iY^s\), \(0\le i\le d,\ 0\le s<4\), are independent. Their index sums are \(I=2d(d+1), J=6(d+1)\); their first-place divided-difference exponent is \(M=\binom{4(d+1)}2\). On the bounded-degree graph intervals in that computation the number of subdivisions forcing zero integral norm is
\[
 N^{(I(v-\kappa)_++J(t_1-\kappa)_+)/M+o_d(1)}.
\]
Each resulting proper cut has \(O_{m,d}(1)\) points. Apply \(I/M\to1/4,\ J/M\to0\). \(\square\)

[PROVED] Fix \(h>0\) and a positive integer \(B_0\). Suppose \(Z\) is covered up to an already discarded subset by \(m_0\) geometric surface divisors of \(Q^h\) (the projective quadric), each of generator degree \(\le B_0\). There is a sublist of bounded total generator degree, depending only on \(a,b,B_0,h\) (uniform for bounded \(a,b\) with a fixed slack \(h\)), with newly discarded count at most
\[
 O_{a,B_0,h}(1+m_0)\,N^{\max(E_H,E_L,E_S)+4h+o(1)},
 \tag{3}
\]
where
\[
 \begin{aligned}
 E_H&=\min\{w,\ 2k+(v-k)_+/4\},\\
 E_L&=\min\{v,\ 2k+(u-k)_+/4\},\\
 E_S&=\min\{v+w,\ 3k/2+(u-3k/4)_+/4\}.
 \end{aligned}
 \tag{4}
\]
In deficient affine rank, a single \(K\)-hyperplane of positive section radius covers any nonempty node. If \(b<b_0\) with fixed slack, a bounded-degree proper cut on \(Q^h\) contains \(Z\).

*Proof.* Deficiency gives a \(K\)-linear equation on the translated rows. A hyperplane containing two distinct shell points has positive section radius. For a singleton one may choose a coordinate equation whose axis is not radial.

For a degree \(d\) evaluation determinant \(\Delta\) in the integral monic basis of \(Q\), let \(I=\binom{d+2}3,\ L=(d+1)I/2\). At the first place use orthonormal radial, tangent and two transverse coordinates \((1-U,X,Y_1,Y_2)\) normalized by \(R_+\). Then
\[
 |U|\ll B^2,\quad |X|\ll B,\quad |Y_i|\ll e,\quad
 X^2=2U-U^2-Y_1^2-Y_2^2 .
\]
The determinant bound of checked F3, \(01\), (3), by this monic substitution at the first place, and column heights at the second, gives
\[
 |\mathrm N\Delta|\ll_d (R_+R_-)^{3L+I}B^{2L+I}e^{2L},
 \qquad
 \log_N|\mathrm N\Delta|\le (b-b_0)d^4/6+O_{a,b}(d^3)+o_d(1)
 \quad(\Delta\ne0). \tag{5}
\]
Indeed the three unrestricted indices have sum \(L\) each, the index of \(X\) has sum \(I\), and both coordinate changes preserve the degree filtration. For \(b<b_0\) at fixed slack, (5) forces all full minors to vanish at sufficiently large fixed \(d\), giving the cut.

In full rank consider separately the three types \(n_H\notin W,\ n_H\in W,\ \deg G\ge2\), where \(G\) is a prime divisor generator; non-\(K\)-stable linear sections contribute only an affine space of dimension at most two on \(K\)-points. In the first two types put \(\kappa=k+h\); in the third put \(\kappa=3k/4+h\). For those types respectively write
\[
 d_\kappa=(v-\kappa)_+/4,\quad (u-\kappa)_+/4,\quad (u-\kappa)_+/4 .
\]
Every bounded-degree proper cut on such a surface has in each single \(p^\ell O^4\)-class at most \(N^{d_\kappa+o(1)}\) points, by (1) or checked F3, \(02\), (2). The unpartitioned bound is \(N^{d_0+o(1)}\). These assertions also hold for a non-\(K\)-stable nonlinear surface intersected with a distinct conjugate. For each type keep the surfaces with more than \(N^{2\kappa+d_\kappa+h}\) points.

To bound the total generator degree retained in each type, suppose distinct retained generators of degrees \(s_i\le B_0\) first have sum exceeding a large fixed \(d\). Since \(2\kappa+d_\kappa+h>d_0\), interpolation through degree \(s_i\) gives a \(K\)-defined generator of polynomial height and the singular rows cost \(N^{d_0+o(1)}\). Indeed any extra relation gives a proper cut, and interpolation coefficients are minors of integral evaluations at polynomial height. Apply the prime and basis choices of checked F3, \(08\), proof of (1)–(2), to these at most \(d+1\) groups. An odd rational prime \(p\le(\log N)^4\) avoids the finite basis determinants and leaves a positive smooth fraction of every group at all primes over \(p\): each nonzero Jacobian norm or excluded determinant of polynomial height has \(O_{d,B_0}(\log N)\) prime factors. For the least \(\ell\) with \(p^{2\ell}\ge N^\kappa\), smooth lifts occupy at most \(p^8p^{4(\ell-1)}=N^{2\kappa+o(1)}\) classes. In a selected class on each divisor, more than \(N^{d_\kappa+h/2}\) rows remain, hence no proper bounded-degree cut contains them. Successive restriction kernels generated by the preceding products give a nonzero full minor with diagonal restriction blocks in the associated integral basis, a unit basis change at \(p\), as in checked F3, \(08\).

At residual degree \(r=d-\sum_{j<i}s_j\), put \(H_r=\sum_{a'=0}^r(a'+1)^2\), zero for negative \(r\), and \(n_i=H_r-H_{r-s_i}\). At each prime above \(p\) the local valuation (normalized by \(v(p)=1\)) on a linear block is at least \(\ell r(r+1)^2\) by the checked quadric rectangle computation in F3, \(08\). On a nonlinear block it is at least \(\ell E(n_i)\) with \(E(n)=(2\sqrt2/3)n^{3/2}+O(n)\), by the smooth two-parameter determinant there. Since \(2\le s_i\le B_0\),
\[
 E(n_i)\ge \tfrac43\!\sum_{q=\max(0,r-s_i+1)}^r q(q+1)^2
              -O_{B_0}((r+1)^2),
 \qquad (2\sqrt2/3)\sqrt{s_i}\ge4/3 .
\]
The blocks partition \(0,\ldots,d\) by their degree intervals. Thus \(\log_N|\mathrm N\Delta|\ge\kappa(c d^4/4-O_{B_0}(d^3))\), with \(c=1\) for either pure linear list and \(c=4/3\) for the pure nonlinear list. Since \(c\kappa>2(b-b_0)/3\), this contradicts (5) at sufficiently large fixed \(d\). The union of the three retained lists has bounded degree.

For the discarded members of each type, \(2\kappa+d_\kappa+h\) exceeds the corresponding determinant entry in (4) by at most \(3h\). The two linear types satisfy the additional caps \(w,v\) by (2), and the entire node satisfies the cap \(v+w\). Summing over the \(m_0\) input divisors gives (3). \(\square\)
