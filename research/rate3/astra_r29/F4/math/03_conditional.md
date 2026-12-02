[CONDITIONAL: S4al] Let \(3/2<A<2\), \(e\asymp R^{-A}\), \(B=R^{-A+\xi}\), \(s=8-5A+3\xi\). Let \(J\) be a phase packet of length \(O(B)\) over a cap of radius \(e\), on the signed fixed-norm shell. Suppose \(J\) has an auxiliary polynomial of fixed degree \(D\) nonzero modulo the sphere equation. In affine rank four suppose an invertible affine change over \(K\) gives integral coordinates satisfying
\[
 |z_i|,|z_i^\bullet|\le H_i,\qquad H_i=R^{t_i/2}\ge2,\qquad
 t_1\ge t_2\ge t_3\ge t_4\ge0,\qquad \sum_i t_i\le s+o(1),
\]
with the transformed sphere and auxiliary polynomial of both-place coefficient height \(R^{O_D(1)}\). There are at most \(D\) affine hyperplanes \(H\) such that
\[
 \#\Big(J\setminus\bigcup H\Big)\le R^{[s]_+/4+o(1)}.
\]

*Proof.* In affine rank at most three take one containing hyperplane. Otherwise put \(u=t_2,\ v=t_3,\ w=t_4,\ T=2u+v+w\le s+o(1)\). The transformed quadric \(Q\) is nonsingular, with positive definite affine quadratic part at both real places. Its plane sections cost \(R^{o(1)}\) by pullback and E5.

By S4al, `algebra.md`, the geometric surface components have ideals \((Q,G_j)\), degrees \(m=2j\), and \(\sum j\le D\). The components with \(j=1\) give at most \(D\) hyperplanes, using the real span of their packet points. The points on nonstable components and on the proper sections of the interpolation alternative lie on bounded-degree curve unions. By S4al, `algebra.md` (B)–(C), their total exponent is at most \(u/4\). For each remaining component choose its integral generator modulo \(Q\) of degree \(j\) with both-place height \(R^{O_D(1)}\) by the same interpolation alternative.

For \(m=4\), S4al, `global.md` (2), gives exponent
\[
 \log_R(H_2H_4)=(u+w)/2\le T/4.
\]
For \(m\ge6\), S4al, `reduction.md` (1), supplies the residue bound in `global.md` (7). In (8) of that file substitute \(W=(H_2H_3)^{1/\sqrt m}\). Independently slice at \(z_4=c\), with \(O(H_4^2)\) choices by (H3). Each slice is proper since the integral surface has ideal \((Q,G_j)\) with \(j\ge3\). The slice costs \(R^{u/4+o(1)}\) by the curve estimate in `algebra.md` (B)–(C). Thus the exponent is at most
\[
 \min\left(w+\frac u4,\
   \max\left(\frac{u+v}{\sqrt m},
              \frac{u+v}{2\sqrt m}+\frac u4\right)\right).
\]
Since \(2/\sqrt m\le1\), \(2(u+v)/\sqrt m+u\le T\). If \(w+u/4>T/4\), then \(3w>u+v\) and
\[
 T>(7u+4v)/3\ge 11(u+v)/6\ge4(u+v)/\sqrt6 .
\]
Hence the minimum is at most \(T/4\). Summing over components, then removing every fixed positive exponent slack, proves the bound. \(\square\)

[PROVED] For every \(s\ge0\),
\[
 \max_{t_1\ge t_2\ge t_3\ge t_4\ge0,\ \sum_i t_i\le s}
        (t_2+t_4)/2=s/4 .
\]

*Proof.* \(2(t_2+t_4)\le\sum_i t_i\), with equality at \(t_i=s/4\). \(\square\)
