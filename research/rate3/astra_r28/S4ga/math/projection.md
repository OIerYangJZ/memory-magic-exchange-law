[PROVED] In the surface determinant with at most \(O(p^4)\) occupied smooth residue classes modulo each rational prime \(p\) as in \(\texttt{surface.md}\), let \(X\) be the geometrically integral surface, \(T_i=R^{t_i/2}\), \(t_1\ge t_2\ge t_3\ge t_4\ge0\), \(\sum t_i\le3\xi+o(1)\), \(0<\xi\le1/5\). Let \(l=x_4,\ m=x_2+kx_3\) with \(k\) a bounded integer. Suppose \(l,m\) are algebraically independent and \([K(X):K(l,m)]\ge4\). With the same hypotheses on heights, plane counts and bounded degrees as in the surface determinant, the points assigned to smooth residue classes satisfy
\[
 \log_R(1+\#Z_{\rm sm})\le
 E_{\rm w}+o(1),\qquad E_{\rm w}=\frac{t_1}{4}+\frac78\sqrt{t_2t_4}
 \le \kappa\,\xi+o(1),\qquad \kappa=\frac{3(2+\sqrt{53})}{32}.
\]
The last constant is the least possible from \(E_{\rm w}\) and the displayed width constraints.

*Proof.* Over \(K(l,m)\) choose four linearly independent coordinate monomials \(b_j\) of degree at most three. Indeed the spans of monomials of degrees \(\le h\), starting from \(h=0\), grow strictly until they span the function field: equality at consecutive degrees makes the span stable under all coordinates, and a finite-dimensional domain over a field is a field. The coordinates generate \(K(X)\) over \(K(l,m)\). In particular the \(b_j l^i m^h\) are linearly independent over \(K\).

Fix \(0<\epsilon<1\), \(v=t_4+\epsilon,\ w=t_2+\epsilon\). Take columns \(b_jl^im^h\) for \(i,h\ge0,\ vi+wh\le D\), with \(D\) fixed sufficiently large in terms of \(\epsilon\) and the original degree bounds. The number \(H\) and sums over the columns are
\[
 H=\frac{2D^2}{vw}+O_\epsilon(D),\qquad
 \sum i=\frac{2D^3}{3v^2w}+O_\epsilon(D^2),\qquad
 \sum h=\frac{2D^3}{3vw^2}+O_\epsilon(D^2).
\]
These follow by integrating \(1,i,h\) over the triangle, replacing each lattice point by a unit square. The boundary strip and its integrals cost \(O_\epsilon(D)\) and \(O_\epsilon(D^2)\), respectively. At both real places \(|l|\ll T_4,\ |m|\ll T_2,\ |b_j|\ll(1+T_1)^3\). Hence the exponent in \(R\) of the determinant norm is at most
\[
 t_4\sum i+t_2\sum h+O_\epsilon(D^2)+o_{D,\epsilon}(1)
 \le\frac{4D^3}{3vw}+O_\epsilon(D^2)+o_{D,\epsilon}(1).
\]
In one smooth class the divisibility is \(p^{2M_H}\mid|\mathrm N\Delta|\) with
\[
 M_H=\frac{2\sqrt2}{3}H^{3/2}+O(H)
     =\frac{8D^3}{3(vw)^{3/2}}+O_\epsilon(D^2),
\]
by the two-parameter power-series determinant in \(\texttt{surface.md}\). Put \(z=\sqrt{vw}/2+\epsilon\) and use the good primes \(p\asymp R^{z/2}\) there. The exponent \(zM_H\) exceeds the archimedean exponent for \(D\) sufficiently large, then \(R\) sufficiently large. Thus every such class has a vanishing polynomial whose restriction to \(X\) is nonzero by independence, of degree \(O_\epsilon(D)\). The same fixed-degree hyperplane-section Hilbert polynomial computation bounds the total degrees of the resulting curves. Translating by a class representative and dividing by \(p\) gives two-place size \(O(1+T_1/p)\). By \(\texttt{curves.md}\), on the transformed ellipsoid the bounded-degree nonplanar components cost \(O_\epsilon((1+T_1/p)^{1/2+\epsilon})\); the planar components cost \(R^{o(1)}\).

The bounded prime list and \(O(p^4)\) classes per prime thus give exponent at most \(2z+[t_1-z]_+/4+O(\epsilon)+o(1)\). Since \(\sqrt{t_2t_4}/2\le t_1\) and \(z=\sqrt{t_2t_4}/2+O(\sqrt\epsilon)\) uniformly, letting \(\epsilon\downarrow0\) yields \(E_{\rm w}\).

Write \(\Lambda=(2+\sqrt{53})/32>1/4\). The largest eigenvalue of \(\left(\begin{smallmatrix}1/4&7/16\\7/16&0\end{smallmatrix}\right)\) is \(2\Lambda\). Applying its quadratic-form bound to \((\sqrt{t_2},\sqrt{t_4})\) gives
\[
 E_{\rm w}\le \tfrac14(t_1-t_2)+2\Lambda(t_2+t_4)
 \le \Lambda\sum_i t_i .
\]
For \(q=(2+\sqrt{53})/7\), choose
\[
 (t_1,t_2,t_3,t_4)=\frac{3\xi}{2(1+q^2)}(q^2,q^2,1,1).
\]
Then \((q,1)\) is a top eigenvector and both inequalities are equalities. \(\square\)
