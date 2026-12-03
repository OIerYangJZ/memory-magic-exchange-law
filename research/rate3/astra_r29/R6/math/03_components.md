[CONDITIONAL: S4al] Suppose the fixed-degree packet has an auxiliary polynomial outside \((Q)\) and, in full affine rank, integral coordinates of both-place widths \(H_i=R^{t_i/2}\ge2\), \(t_1\ge t_2\ge t_3\ge t_4\ge0\), \(\sum t_i\le s+o(1)\), and transformed equations of both-place height \(R^{O_D(1)}\) as in 01. Then
\[
 \exists H_1',\ldots,H_k',\quad k\le D,\qquad
 \#(Z_J\setminus\textstyle\bigcup_i H_i')\le R^{[s]_+/4+o(1)} .
\]
For affine rank at most three use one hyperplane. In full rank, \(s<0\) is impossible eventually, and \(s=0\) gives \(R^{o(1)}\) points by H3 in the four coordinates. For \(s>0\), put \(u=t_2,\ v=t_3,\ w=t_4,\ T=2u+v+w\le s+o(1)\). The homogeneous quadric is nonsingular and its leading affine form is positive definite. Plane occupancy on the counted subset is \(R^{o(1)}\) by E5.

Under S4al (A1), geometric surface components have ideals \((F^h,G_j)\), degrees \(m=2j\), with \(\sum j\le D\). Discard components with empty counted affine locus. Every subsequent application of (A2) to a component or curve containing a counted point has \([1:X]\in V\), hence \(V\not\subset\{x_0=0\}\). Each linear factor places its real affine points in one real hyperplane, using a real or imaginary part when necessary. Nonstable components meet a distinct conjugate in a proper section. On stable components the interpolation alternative gives a proper curve cut or an integral equation of degree \(j\) modulo \(F^h\) with both-place height \(R^{O_D(1)}\). In the curve alternative (A3) bounds a degree-\(d\) geometrically integral curve by \(R^{u/d+o(1)}\), with its finite parameter chosen among the three smaller coordinates by (A2). Planar curves cost \(R^{o(1)}\). Every stable nonplanar curve meeting the affine chart has even degree at least four by the conjugate pairs of points in its infinity section. Nonstable curves have boundedly many \(K\)-points by intersection. Thus (A4) costs \(R^{u/4+o(1)}\) on the bounded-degree curve unions.

For \(m=4\), (G2) gives \(R^{o(1)}H_2H_4\) with exponent \((u+w)/2\le T/4\) since \(w\le v\). For \(m\ge6\), the residue-class bound (R1) supplies the hypothesis of (G3). With \(W=(H_2H_3)^{1/\sqrt m}\), the latter gives \(R^{o(1)}(W^2+WH_2^{1/2})\) in exponent notation. Independently, every \(X_4=c\) cuts properly, since containment would give a linear form in \((F^h,G_j)\) with \(j\ge3\). By H3 there are \(O(H_4^2)\) values, each with the curve cost above. The resulting exponent is
\[
 E_m=\min\left(w+u/4,\ 
       \max\left((u+v)/\sqrt m,\ (u+v)/(2\sqrt m)+u/4\right)\right).
\]
Now \(u+2(u+v)/\sqrt m\le 2u+v\le T\). If \(4w+u>T\), then \(3w>u+v\) and
\[
 T>(7u+4v)/3\ge 11(u+v)/6\ge4(u+v)/\sqrt6\ge4(u+v)/\sqrt m
\]
by \(u\ge v\) and \(121\cdot6>24^2\). Hence \(E_m\le T/4\) in both branches. Boundedly many components, then arbitrarily small fixed determinant slack, give the claim. The width hypotheses here enter (A2)–(A4), (R1), (G2), (G3) through the two-place box, polynomial heights and plane occupancy.

[PROVED] For every \(s\ge0\),
\[
 \max_{\substack{t_1\ge t_2\ge t_3\ge t_4\ge0\\ \sum t_i\le s}}
       (t_2+t_4)/2=s/4 .
\]
Indeed \(2(t_2+t_4)\le\sum t_i\), with equality at \(t_i=s/4\).
