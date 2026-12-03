[PROVED] \(\displaystyle K=\mathbb Q(\sqrt2),\ O=\mathbb Z[\sqrt2],\ N=2^t,\ a=2/5,\ e=N^{-a},\ B=eN^\eta,\ 0\le\eta<a.\)
Let \(Z_J\) be the doubled signed numerators over a chordal \(e\)-cap with phase in \(J,\ |J|\ll B\). Put
\[
 n_{2m}=2^m,\qquad n_{2m+1}=2^m(2+\sqrt2),\qquad
 Q(w)=w\cdot w-4n_t,\quad R_\sigma=2\sqrt{\sigma(n_t)},\quad R_+R_-=4\sqrt N .
\]
If \(\dim\operatorname{aff}_K Z_J=4\), then for some \(w_0\in Z_J,\ A\in M_4(O)\cap{\rm GL}_4(K)\), \(x=A(w-w_0)\) satisfies
\[
 |x_i^\sigma|\le H_i=N^{t_i/2},\quad t_1\ge t_2=u\ge t_3=v\ge t_4=s\ge0,\qquad
 \sum t_i\le3\eta+O(1/\log N),\qquad |Z_J|\le N^{v+s+o(1)}.                 \tag{1}
\]
The transformed shell has a nonsingular projective equation over \(O\) of both-place height \(N^{O(1)}\), with positive definite quadratic part at both places.

*Proof.* Write a unit lift in the orthogonal frame of the Hopf core at the midpoint as
\[
 (\sqrt{1-|y|^2}\cos\phi,\sqrt{1-|y|^2}\sin\phi,y_1,y_2),\qquad
 |\phi|\ll B,\quad |y|\le e/2.
\]
Indeed \(|q\mathbf k\bar q-x_{\rm cap}|=2|P_{\Pi^\perp}q|\), \(\Pi=q_0\langle1,\mathbf k\rangle\), \(q_0\mathbf k\bar q_0=x_{\rm cap}\). The first-place difference widths are \(O(R_+(B^2,B,e,e))\), the second-place diameter \(O(R_-)\). Multiply the two embedded copies of a form by these widths in the indicated frames, obtaining a real lattice \(\Lambda\) with
\[
 {\rm covol}\,\Lambda=(2\sqrt2)^4(R_+R_-)^4B^3e^2\asymp N^{3\eta}.
\]
For successive shortest real-independent vectors let \(b_1\le\cdots\le b_8\) be their lengths. In an orthonormal frame of their flag, scale coordinate \(j\) by \(1/b_j\). A vector with last nonzero coordinate \(j\) had length \(\ge b_j\) and therefore has scaled length \(\ge1\). The open half-unit ball injects into the quotient torus, hence \(\prod b_i\ll{\rm covol}\,\Lambda\). For successive shortest \(K\)-independent forms of lengths \(\lambda_i\),
\[
 \lambda_i\le b_{2i-1},\qquad \prod_{i=1}^4\lambda_i^2\le\prod_{j=1}^8b_j.
\]
A \(K\)-space of dimension \(i-1\) embeds in a real space of dimension \(2i-2\). Each selected form takes a nonzero value on some \(w-w_0\), bounded in each embedding by \(C\lambda_i\). Its nonzero integer norm gives \(\lambda_i\gg1\). Use the four forms in reverse order and \(H_i=C'\max(2,\lambda_{5-i})\). Inverting the width scaling gives \(N^{O(1)}\) for the entries at both places. The affine substitution with denominator \(\det A\), followed by multiplication by \((\det A)^2\), preserves projective rank five and gives the asserted heights and definiteness.

Three distinct points of a sphere span a plane, since a real line meets the sphere in at most two points. Hence E5 bounds every affine two-plane by \(N^{o(1)}\) points. Affine pullback preserves this bound. In \(|\xi^\pm|\le H\) first-place values of distinct integers of \(K\) are \(1/(2H)\)-separated by the norm. Thus \(O(H_3^2H_4^2)\) pairs \((x_3,x_4)\) suffice, each defining a plane. \(\square\)

[PROVED] Let \(P\subset O^4\) lie on an affine \(K\)-ellipsoid with positive definite quadratic part at both places, plane occupancy \(N^{o(1)}\), both-place diameters \(O(N^{t_i/2})\), \(O(1)\ge t_1\ge t_2=u\ge t_3=v\ge t_4=s\ge0\). For any union \(\mathcal C\) of curves on the ellipsoid of bounded total degree,
\[
 |P\cap\mathcal C|\le N^{u/4+o(1)}.
 \qquad
 \#\{w\in Z_J:A(w-w_0)\in\mathcal C,\ w\equiv w_*\bmod p^kO^4\}
 \le N^{(u-\kappa)_+/4+o(1)}
 \quad (p^{2k}=N^{\kappa+o(1)}).                                      \tag{2}
\]
In the second formula the congruence is in the original \(w\)-coordinates.

*Proof.* Translate by a sample point. For distinct geometrically irreducible curves of degrees \(m,n\), project generically to a plane, separating the finite intersection and taking a point of the first curve to a point outside the second image. A general codimension-two fibre through that point misses the second curve. The image degrees are \(\le m,n\) by hyperplane sections, so the plane resultant bounds the intersection by \(mn\). Thus a component moved by a conjugation over \(K\) contributes \(O(1)\). Discard components at infinity. For a stable component of degree \(m\), multiplication by \(x_0\) is injective on its homogeneous coordinate ring and the first difference of its Hilbert polynomial is \(m\). The infinity section therefore has length \(m\). Definiteness excludes real support, so complex conjugation pairs distinct points of equal local lengths. Hence \(m\) is even. A conic spans a plane by hyperplane intersection degree, so costs \(N^{o(1)}\).

For \(m\ge4\), choose an integral linear form \(L\) in the last three coordinates missing the at most \(m\) infinity points. Their common base point \([0:1:0:0:0]\) is outside the quadric. The excluded coefficient hyperplanes miss some point of \(\{0,\ldots,m\}^3\) by polynomial interpolation. Then \([x_0:L]\) has degree \(m\), by the length of its hyperplane fibre. Each fibre has at most \(m\) geometric points. Choose an integral linear form \(Y\) separating the \(m\) points of the separable generic fibre by avoiding \(\binom m2\) hyperplanes on a bounded grid. The plane image has degree \(\le m\) and \(Y\)-degree \(m\) over \(K(L)\).

Use \(L^iY^j,\ 0\le i\le d,\ 0\le j<4\), independent on the curve. Put
\[
 h=4(d+1),\quad M=\binom h2,\quad I=\sum i=2d(d+1),\quad J_1=\sum j=6(d+1).
\]
Scale the real plane coordinates by \(T_2\asymp_m\max(2,N^{u/2})\), \(T_1\asymp_m\max(2,N^{t_1/2})\) into the unit square. Cut the abscissa at the boundary intersections, singular and vertical critical values, and zeros of the nonidentically zero derivative numerators through order \(h\). Implicit differentiation and the resultant bound give \(O_{m,d}(1)\) cuts and branches. On each remaining graph \(f\), if \(r\) is the distance to the nearer endpoint, \(|f^{(j)}|\ll_j r^{-j}\) for \(1\le j<h\). Use a \(j\)-fold difference of step \(\pm r/(2j)\) in the direction of increasing \(|f^{(j)}|\). Constant signs of \(f^{(j)},f^{(j+1)}\) give the lower bound by its integral formula. Strips of normalized width \(T_2^{-3}\) at the endpoints have \(O_m(1)\) abscissae by norm spacing. Elsewhere take \(O(1+\log N)\) dyadic intervals of length comparable to their distance from the boundary. On rescaling each to unit length, the normalized columns have bounded derivatives through order \(h-1\).

For distinct rescaled abscissae \(s_i\), Newton interpolation and repeated Rolle give
\[
 \det(f_j(s_i))=\prod_{i<i'}(s_{i'}-s_i)\det([s_1,\ldots,s_i]f_j),\qquad
 |[s_1,\ldots,s_i]f_j|\le\|f_j^{(i-1)}\|_\infty/(i-1)! .
\]
On a relative interval of length \(\lambda\) this bounds the first determinant by \(O_{m,d}(T_2^I T_1^{J_1}\lambda^M)\). Repeated abscissae on a graph give equal rows. The second determinant costs \(O_{m,d}(T_2^I T_1^{J_1})\). For \(\lambda=c_{m,d}(T_2^{2I}T_1^{2J_1})^{-1/M}\) with \(c_{m,d}>0\) sufficiently small, a nonzero integer norm is impossible. A linear combination of the independent columns therefore gives a proper degree-\(\le d+3\) cut through all the interval's points. In the plane image its resultant with the irreducible curve equation bounds their number by \(O_{m,d}(1)\), using also the \(\le m\) points in each \(L\)-fibre. The number of intervals is \(O_{m,d}((1+\log N)/\lambda)\). Since \(I/M\to1/4,\ J_1/M\to0\), the first bound follows, with \(d\) fixed before \(N\to\infty\).

In an occupied class choose \(w_*\) in the class. Then \(A(w-w_*)/p^k\in O^4\), including when \(p\mid{\rm N}\det A\). This injective affine change preserves plane occupancy, degrees and definiteness. Its diameter exponents are at most \((t_i-\kappa)_++o(1)\). Apply the first bound. \(\square\)
