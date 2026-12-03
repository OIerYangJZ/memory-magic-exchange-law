[PROVED] \(\mathbf{D1}.\)
Put
\[
 n_j=\begin{cases}2^{j/2},&2\mid j,\\ (2+\sqrt2)2^{(j-1)/2},&2\nmid j,\end{cases}\qquad
 \mathcal O=O+O(1+\mathbf i)/\sqrt2+O(1+\mathbf j)/\sqrt2+O(1+\mathbf i+\mathbf j+\mathbf k)/2,
 \qquad \mathcal S_j=\{2w:w\in\mathcal O,\ w\bar w=n_j\}.
\]
Let \(Q(z)=z\cdot z-4n_j,\ R_\pm=2\sqrt{n_j^\pm}\), and let \(Z\subset\mathcal S_j\) be the points in a tube of normalized radius \(O(e)\) and phase interval of length \(O(B)\). At full affine \(K\)-rank there exist \(z_0\in Z,\ A_0=(n_i)_{i=1}^4\in M_4(O)\cap\mathrm{GL}_4(K)\), with
\[
 x_i=n_i\cdot(z-z_0),\quad |x_i^\pm|\ll N^{t_i/2},\quad
 (t_i)=(t_1,u,v,w),\quad t_1\ge u\ge v\ge w\ge0,\quad \sum_i t_i=T+O(1/\log N).
\]
These exponents differ from those of P2 by \(O(1/\log N)\).

\(\mathit{Proof.}\)
At the midpoint frame, \(z^+/R_+=(1-U,X,Y_1,Y_2)\) with
\[
 |Y|\ll e,\quad |X|\ll B,\quad
 U=1-\sqrt{1-|Y|^2}\cos(\theta-\theta_J)=O(e^2+B^2)=O(B^2).
\]
Thus \(A_{\theta_J}^{-1}(z-z_0)^+=O(R_+)\), \((z-z_0)^-=O(R_-)\). Take four independent minimizing rows of P2, balanced as in P1, in reverse order. Pairing gives the stated widths. For each row some difference has nonzero integral pairing, so \(1\ll N^{t_i}\) before truncation at zero. The rows, the adjugate and \(\det A_0\) have polynomial height since the inverse weight radii are polynomial. Substitution \(z=z_0+A_0^{-1}x\) followed by multiplication by \((\det A_0)^2\) preserves nonsingularity and positive definiteness at infinity at both places. \(\square\)

[PROVED] \(\mathbf{D2}.\)
For \(W=K n_3+K n_4\), an affine \(K\)-hyperplane \(H\) of normal \(n_H\), a bounded-degree curve union \(C\subset H\cap\{Q=0\}\), and one original class \(A=z_*+p^\ell O^4,\ p^{2\ell}=N^{\kappa+o(1)}\),
\[
 \begin{aligned}
 n_H\notin W&\ \Longrightarrow\ |Z\cap C\cap A|\le N^{(v-\kappa)_+/4+o(1)},\\
 |Z\cap H|&\le N^{w+o(1)}\ (n_H\notin K n_4),\qquad
 |Z\cap H|\le N^{v+o(1)}\ (n_H\in K n_4),\\
 |Z|&\le N^{v+w+o(1)}.
 \end{aligned}
\]
\(\mathit{Proof.}\)
At most \(O(1+N^{t_i})\) values of \(x_i\) occur by (H3). Fix \(x_4\) on \(H\) if the normals are independent, and \(x_3\) otherwise. On \(Z\) fix both. Every fibre lies in a real affine two-plane, with \(N^{o(1)}\) points by E5 (three distinct points of the circle span the plane).

Inside \(A\) subtract the coordinates of a class member and divide by \(p^\ell\). The new coordinates belong to \(O\), with widths \(O(N^{t'_i/2+o(1)})\), \(t'_i=(t_i-\kappa)_+\). No invertibility modulo \(p\) is needed. If \(n_H\notin W\), in these coordinates the spatial coefficients \(h_1,h_2\) of \(H\) are not both zero. Its intersection with \(x_0=x_3=x_4=0\) is the real point \([0:-h_2:h_1:0:0]\), outside the quadric by definiteness. Distinct geometric curve components meet in boundedly many points by the checked curve intersection bound. A component with a distinct conjugate therefore contributes \(O(1)\) rational points. For an affine geometrically integral component defined over \(K\), the infinity hyperplane divisor has even degree \(m\) by complex conjugation at a real place. A degree-two component is planar (three independent points force every hyperplane through them to contain it). Planar components cost \(N^{o(1)}\).

For \(m\ge4\), each of the at most \(m\) infinity points forbids at most one \(c\) for \(L=x_3+cx_4\). Choose \(0\le c\le m\) integral avoiding all. The pencil \([x_0:L]\) has no base point, so its generic fibre has length \(m\) by the hyperplane degree, and is separable in characteristic zero. Choose an integral \(Y=x_1+dx_2+d^2x_3+d^3x_4\), \(0\le d\le3\binom m2\), separating the geometric generic affine fibre. The exceptional \(d\)'s are roots of nonzero polynomials of degree \(\le3\). Thus \([K(L,Y):K(L)]=m\).
\[
 \mathcal M_D=\{L^iY^s:0\le i\le D,\ 0\le s<4\},\quad
 n=4(D+1),\ I=2D(D+1),\ J=6(D+1),\ M=\binom n2.
\]
These columns are independent. Write \(H_L=N^{t'_3/2+o(1)},\ H_Y=N^{t'_1/2+o(1)}\) for enlarged bounds \(\ge2\). The checked F3.02 divided-difference estimate on normalized \(L,Y\) graph intervals of relative length \(\rho\) gives
\[
 |\mathrm N\Delta|\ll_{m,D} H_L^{2I}H_Y^{2J}\rho^M .
\]
In that estimate one cuts the bounded-degree plane image at critical abscissae and derivative zeros through order \(n\), then dyadically in distance to an endpoint. On each rescaled interval the first \(n-1\) derivatives are \(O_{m,D}(1)\). Endpoint pieces of normalized length \(H_L^{-3}\) cost \(O_m(1)\) by (H3) and the degree of each fibre. Thus there are \(O_{m,D}(1+\log N)\) initial intervals. Take \(\rho=c_{m,D}(H_L^{2I}H_Y^{2J})^{-1/M}\). Integrality forces rank deficiency, so a nonzero column combination cuts the component properly in \(O_{m,D}(1)\) points per interval. The exponent is \((It'_3+Jt'_1)/M+o_D(1)\). Now \(I/M\to1/4,\ J/M\to0\). With no restriction on \(n_H\), the same computation with a bounded linear combination of \(x_2,x_3,x_4\) gives \((u-\kappa)_+/4\) on every bounded-degree curve, since their common infinity base point is real and outside the quadric (F3.02). \(\square\)

[PROVED] \(\mathbf{D3}.\quad b_0=2a-3/4,\ k=2(b-b_0)_+/3.\)
For the monic full evaluation determinant of degree \(D\), with \(I=\binom{D+2}3,\ L=(D+1)I/2\),
\[
 |\mathrm N\Delta|\ll_D S^{3L+I}B^{2L+I}e^{2L},\qquad
 \log_N|\mathrm N\Delta|\le I\big[(D+2)b-(2D+3)a+(3D+5)/4\big]+O_D(1/\log N)
 \quad(\Delta\ne0). \tag{D3}
\]
For \(b<b_0\) at fixed slack a proper bounded-degree cut contains \(Z\).

\(\mathit{Proof.}\)
Use degree-\(\le D\) monomials with second index \(0,1\). Their number is \(H_D=\binom{D+3}3+\binom{D+2}3=\sum_{q=0}^D(q+1)^2\). Their index sums are \((L,I,L,L)\), with \(L=\binom{D+3}4+\binom{D+2}4\). They give a basis by monic division. At the plus place rotate, translate and normalize as in D1. Replace each \(X^2\) by \(2U-U^2-Y_1^2-Y_2^2\). Total degree does not increase and all change-of-basis entries are \(O_D(1)\). The chart basis contributes \(B^{2L+I}e^{2L}\). Removing scale \(R_\pm\) contributes \(R_\pm^{3L+I}\) at each place. Expanding the determinants proves the first estimate. Its exponent is
\[
 (3/2-4a+2b)L+(1/2-a+b)I
 =I\{(D+1)(b-b_0)+1/2-a+b\}
 =(b-b_0)D^4/6+O_{a,b}(D^3).
\]
For \(b<b_0\) choose fixed \(D\) making this negative. Every full minor is zero by integrality. The evaluation kernel gives a nonzero class modulo \(Q\), also if \(\# Z<H_D\). The checked quadric divisor lemma factors its homogenization into prime generators of total degree \(\le D\). Omit infinity components. \(\square\)

[PROVED] \(\mathbf{D4}.\)
At a full-rank node take any list of \(m_0\) geometric prime surface divisors of generator degree \(\le B_0\). For the three types
\[
 \begin{array}{c|ccc}
 i&H:\ n_H\notin W&L:\ n_H\in W&S:\ \deg G\ge2\\ \hline
 \tau_i&v&u&u\\
 \kappa_i&k+h&k+h&3k/4+h\\
 c_i&1&1&4/3
 \end{array}
\]
put \(d_i(x)=(\tau_i-x)_+/4,\ z_i=2\kappa_i+d_i(\kappa_i)+h,\ h>0\). In each type the divisors containing \(>N^{z_i}\) points of \(Z\) have bounded total generator degree, uniformly in \(m_0\).

\(\mathit{Proof.}\)
Non-\(K\)-stable hyperplanes have their rational points in the intersection with a distinct conjugate, of affine dimension at most two. For a nonstable nonlinear divisor, intersect with a distinct conjugate and apply D2's general curve bound. The costs are \(N^{o(1)},N^{u/4+o(1)}\), respectively. For a stable divisor every proper cut of fixed degree costs \(N^{d_i(0)+o(1)}\) globally, \(N^{d_i(\kappa_i)+o(1)}\) in a class with \(p^{2\ell}=N^{\kappa_i+o(1)}\), by D2 and the checked quadric intersection degree bound. Since \(d_i(0)-d_i(\kappa_i)\le\kappa_i/4\), a rich divisor's degree-\(s\) interpolation kernel in \(K[X]_s/(Q^h)_s\), \(s=\deg G\), has dimension one since any additional independent form cuts properly. Signed evaluation minors give \(G\) integral of height \(N^{O_{B_0}(1)}\) at both places. Some affine Jacobian minor cuts properly (F3 rich-surface lemma). Singular points cost \(N^{d_i(0)+o(1)}\).

Fix a type and \(D\). If the rich degree sum exceeds \(D\), take a shortest prefix with \(\sum s_j>D\). It has \(\le D+1\) members. In the degree-\(D\) quadric ring, the kernels after the preceding divisors are \(P_j A_{r_j}\), \(P_j=\prod_{l<j}G_l,\ r_j=D-\sum_{l<j}s_l\), by the principal prime divisor lemma. Lift monomial bases for the successive quotients, of sizes \(n_j=H_{r_j}-H_{r_j-s_j}\), with \(H_t=0\) for \(t<0\). Multiplied by \(P_j\), they form an integral column system with nonzero change determinant of polynomial height relative to the monic basis.

Exclude its norm's prime factors, \(2\), and, on linear sections, the prime factors of a nonzero elimination coefficient and the nonsingular quaternary section discriminant after clearing denominators. Positive section radius follows from two distinct real points. These exclusions cost \(O_{D,B_0}(\log N)\) primes. For each smooth row exclude the primes dividing the norm of one nonzero Jacobian minor, also \(O_{D,B_0}(\log N)\). The sum over primes of the sum of excluded row fractions of the \(\le D+1\) groups is \(O_{D,B_0}(\log N)\). By the prime count in the checked F3 rich-surface proof, some odd \(p\le(\log N)^4\) outside the common exclusions leaves at least half of every group good at every prime above \(p\), for large \(N\).

Set \(\ell=\lceil\kappa_i\log N/(2\log p)\rceil\). At most \(p^8\) initial affine tuples occur. Two free digits at each unramified place determine the two dependent digits of a good lift. Hence the number of classes is at most \(p^8p^{4(\ell-1)}=N^{2\kappa_i+o(1)}\). On each divisor choose a class with \(>N^{d_i(\kappa_i)+h/2}\) rows. No nonzero restriction of a degree-\(D\) form vanishes on that entire class. Select \(n_j\) rows there where the \(j\)-th quotient columns have independent evaluations since \(P_j\ne0\) in the integral restriction ring. Earlier rows vanish on later columns. The block triangular determinant is nonzero and equals a \(p\)-unit times the original \(\Delta\) at every \(\mathfrak p\mid p\).

For a linear block put \(r=r_j\). Over a valued extension the smooth quaternary form is a unit-equivalent split quadric (diagonalize at odd \(p\), adjoin square roots of the units). In a common unit chart its rows are projectively \((1,s,t,st)\), with \(s,t\) constant modulo \(p^\ell\) in the block. Translation of parameters and the \((r+1)^2\) columns indexed by \(0\le i',j'\le r\) give valuation at least \(\ell\sum(i'+j')=\ell r(r+1)^2\). The factors \(P_j\) in the evaluations are integral. For a nonlinear block the smooth local equations solve recursively for two dependent coordinates in power series in two free differences (unit Jacobian minor). Nonzero determinant terms require distinct parameter monomials within the block, so the valuation is \(\ge\ell E(n_j)\), \(E(n)\) the sum of the \(n\) least total degrees in two variables. Counting \(t+1\) monomials of degree \(t\) gives
\[
 E(n)=(2\sqrt2/3)n^{3/2}+O(n),\quad
 n_j=s_j r^2+O_{B_0}(r+1),\quad
 \sum_{q=\max(0,r-s_j+1)}^r q(q+1)^2=s_j r^3+O_{B_0}((r+1)^2).
\]
Since \((2\sqrt2/3)\sqrt{s_j}\ge4/3\) for \(s_j\ge2\), summing the blocks over their disjoint degree intervals, including \(r<s_j\), gives
\[
 \log_N|\mathrm N\Delta|\ge\kappa_i
 \left(c_i\sum_{q=0}^D q(q+1)^2-O_{B_0}(D^3+1)\right)
 =c_i\kappa_i D^4/4-O_{a,b,h,B_0}(D^3+1).
\]
Here \(\prod_{\mathfrak p\mid p}\mathrm N\mathfrak p=p^2\). Since \(c_i\kappa_i\ge k+h>2(b-b_0)/3\), this contradicts D3 for sufficiently large fixed \(D\) and then sufficiently large \(N\). The three pure lists therefore have bounded total degree. \(\square\)

[PROVED] \(\mathbf{D5}.\)
If the input list covers \(Z\) except for old discards, its retained sublist has newly discarded count
\[
 \ll_{a,B_0,h}(1+m_0)\,N^{\max(E_H,E_L,E_S)+4h+o(1)}
\]
where
\[
 \begin{aligned}
 E_H&=\min(w,2k+(v-k)_+/4),\\
 E_L&=\min(v,2k+(u-k)_+/4),\\
 E_S&=\min(v+w,3k/2+(u-3k/4)_+/4).
 \end{aligned}
\]
\(\mathit{Proof.}\)
For each unretained stable divisor use the smaller of \(N^{z_i}\) and the corresponding fibre bound \(N^{w+o(1)},N^{v+o(1)},N^{v+w+o(1)}\) of D2. For the nonstable divisors the conjugate cuts above give the same caps (the whole-node cap also applies). Replacing \(\kappa_i\) by \(\kappa_i-h\) loses at most \(3h\) in \(z_i\). Sum the bounds. Overlaps only decrease the new discard. For deficient nonempty \(Z\), all differences annihilate some nonzero \(K\)-normal, so replace the list by one containing hyperplane, with zero new discard. For two or more points its section has positive radius, and for one point choose a coordinate normal not parallel to that point. \(\square\)
