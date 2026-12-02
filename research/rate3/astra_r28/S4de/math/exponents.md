[PROVED] Let \(t_1\le t_2\le t_3\le t_4\) be nonnegative, \(T=\sum_i t_i\), \(b=(t_1+t_3)/8\), \(L=t_1+t_3/4\). For \(\zeta\ge0\) write \(v_i=[t_i-2b-\zeta]_+\). Suppose
\[
 A\le L,\qquad A\le4b+\zeta/4,
 \qquad
 \zeta>t_4-4b\ \Longrightarrow \begin{cases}
 \zeta\le t_2-2b,\\
 A\le\zeta/4+\max(\sum v_i,2b+v_2+v_4).
 \end{cases}
 \tag{1}
\]
Then \(A\le17T/64\).

*Proof.* If \(\zeta\le t_4-4b\), put \(Y=3b+t_4/4\); then
\[
 17T/64-(L/4+3Y/4)
   =[17(t_2-t_1)+5(t_4-t_3)]/64\ge0.
\]
Otherwise set \(C=4b+\zeta/4\); then \(v_i=t_i-2b-\zeta\) for \(i=2,3,4\).
For the bound \(Y=\zeta/4+2b+v_2+v_4\),
\[
 (7C+Y)/8=13b/4+(t_2+t_4)/8\le17T/64
\]
by \(t_1+t_3\le T/2\). For \(Y=\zeta/4+\sum v_i\) and \(t_1\ge2b+\zeta\), one has
\[
 (15C+Y)/16=13b/4+T/16\le17T/64.
\]
For the same \(Y\) and \(t_1\le2b+\zeta\),
\[
 \frac{17T-47L-17Y}{64}
 =\frac{57}{256}(t_4-t_3)+\frac{57}{256}(\zeta-t_4+4b)
       +\frac{65}{128}(\zeta-t_1+2b)\ge0.
\]
Each convex combination bounds \(A\) above in its branch. \(\square\)

[PROVED] In (1)–(2) of \(\texttt{packets.md}\), for every fixed \(0<\eta<1/20\) each packet outside \(O_\eta(1)\) real affine hyperplanes has at most
\[
 N^{51\eta/64+o(1)}
 \tag{2}
\]
points, uniformly in the centre and packet.

*Proof.* Affine rank \(\le3\) costs one hyperplane. Otherwise use (1)–(2) of \(\texttt{packets.md}\) with fixed \(d\) and \(t_i=\log_N H_i^2\), \(T\le3\eta+o(1)\). By E5 of Appendix E, each two-plane has \(U=N^{o(1)}\) points. Use the homogeneous factors and slices of \(\texttt{surfaces.md}\); discard its boundedly many hyperplanes. In a nonexceptional slice of the first coordinate, a nonplanar invariant curve has degree at least four on the ternary ellipsoid. A bounded integral combination of the second and third coordinates misses its points at infinity: their simultaneous kernel there is a single real projective point, excluded by definiteness. The anisotropic bound (8) of \(\texttt{curves.md}\) thus gives \(N^{t_3/4+o(1)}\) points per such curve. Its planar and finite components cost \(N^{o(1)}\). The slice bound is therefore \(N^{L+o(1)}\). The components already cut to curves in \(\texttt{surfaces.md}\) also satisfy the separate bound \(N^{t_4/4+o(1)}\le N^{T/4+o(1)}\).

For an absolutely irreducible surface component of degree \(D\ge6\), take the rational primes of \(\texttt{surfaces.md}\) with exponent
\[
 b_6\le (t_2+t_3)/(4\sqrt6)+O(\epsilon)+o(1)\le5(t_2+t_3)/48+O(\epsilon)+o(1).
\]
By (5) of \(\texttt{congruences.md}\), the smooth classes in dimensions \(2\) or less, \(3\), and \(4\) contribute respective exponents at most the following \(Y\), up to \(O(\epsilon)+o(1)\). Put \(L_4=t_1+t_4/4\). In each row \(cT-\lambda L_4-(1-\lambda)Y=A_0(t_3-t_2)+B_0(t_4-t_3)\).
\[
\begin{array}{c|rrrr}
Y&\lambda&c&A_0&B_0\\ \hline
5(t_2+t_3)/12&10/43&10/43&15/172&15/86\\
(t_2+t_3+t_4)/10+(t_2+t_3)/3&58/223&58/223&27/446&27/223\\
T/12+5(t_2+t_3)/16&5/27&41/162&5/72&5/36
\end{array}
\]
Thus \(\min(L_4,Y)\le cT\), and every \(c<17/64\).

For \(D=4\) let \(P=0\) be the second quadratic and \(X=\{Q^h=P^h=0\}\) the irreducible projective component. A component with an affine linear equation modulo \(Q\) on each nonexceptional \(z_1\)-slice costs \(N^{t_1+o(1)}\). Otherwise the determinant of \(\texttt{surfaces.md}\) permits the monomial height \((H_1H_3)^{1/2}\). Consider the map to \((z_1,z_2)\). The affine coordinate field of \(X\) has transcendence degree two. Indeed on dehomogenizing the split quadric chart \(x=1\) in \(\texttt{surfaces.md}\) it is the field of one nonconstant irreducible equation in three variables; two variables are independent after choosing one occurring in the equation as the dependent variable. If \(z_1,z_2\) satisfy an irreducible relation of degree \(m\), a third affine coordinate is transcendental over their field. The restrictions of degree-\(k\) monomials in these three generate a space of dimension \((m/2)k^2+O_m(k)\), by counting modulo the one plane equation. Comparing with \(h_k=2k^2+O(k)\) gives \(m\le4\). Every \(z_1\)-slice then has at most four \(z_2\)-values unless the component lies on a single \(z_1\)-slice. Each such fibre is bounded by E5. If \(z_1,z_2\) are independent, the function field is a finite separable extension of \(\mathbb C(z_1,z_2)\). The minor \(J_{34}\) of the two gradients is nonzero as a function on \(X\). Otherwise a nonzero vector in the kernel of the last two columns defines on the affine coordinate ring a derivation to its fraction field, killing \(Q,P,z_1,z_2\) and nonzero on \(z_3\) or \(z_4\). Its extension to the field must vanish by differentiation of separable minimal polynomials. The part on \(J_{34}=0\) obeys the curve cut bound (5) of \(\texttt{curves.md}\).

For the remaining points choose prime ideals using (1) of \(\texttt{primes.md}\) with \(X_0=N^{2(b+\epsilon)}\), \(X_0<\operatorname N\mathfrak p\le X_0^{1+\epsilon}\). Exclude all characteristics dividing the fixed nonzero integer \(2|\operatorname N d_*|\), where \(d_*\) is the certificate for \(Q,P\) of \(\texttt{tangents.md}\). Its size is \(N^{O(1)}\). Choose a bounded number of distinct remaining prime ideals larger in number than the uniform bound for the divisors of \((\operatorname N J_{34}(z))\) in this interval at any point with \(J_{34}(z)\ne0\). Each such point then has at least one chosen prime at which its minor is a unit. In particular \(\log_N\sqrt{\operatorname N\mathfrak p}=b+O(\epsilon)+o(1)\) and \(\sqrt{\operatorname N\mathfrak p}>N^\epsilon(H_1H_3)^{1/4}\). The determinant argument of \(\texttt{surfaces.md}\) applies with a balanced generator in place of the rational prime: divisibility by \(\mathfrak p^{B_h}\) gives the lower bound \((\operatorname N\mathfrak p)^{B_h}\) for a nonzero determinant norm. The smooth class count is \(O((\operatorname N\mathfrak p)^2)\). Layering the shortest transformed tangent-congruence lattice vector as in \(\texttt{tangents.md}\) gives (1) for the class-sum exponent on each layer, with errors \(O(\epsilon)+o(1)\). A layer with bounded point count per class costs \(4b\le T/4\). The limits in (1) may be taken along any convergent sequence of exponents, first in \(N\) and then in \(\epsilon\downarrow0\); equality at \(\zeta=t_4-4b\) uses its first branch. There are \(N^{o(1)}\) layers for fixed \(\epsilon\). This proves (2). \(\square\)
