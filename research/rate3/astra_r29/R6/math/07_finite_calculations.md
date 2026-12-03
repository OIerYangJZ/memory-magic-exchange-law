[PROVED] In the rational exponent computations, the closure of the admissible \((A,\xi)\)-region before the fixed-degree restriction is the polygon with vertices
\[
 (3/2,0),\ (8/5,0),\ (2,2/3),\ (2,1).
\]
Indeed its inequalities are \(3/2\le A\le2,\ \max(0,(5A-8)/3)\le\xi\le2A-3\). In the mass differences of 02 from \(A-\xi+P\), the \(p\)-coefficients after elimination are \(-3,-11\). Set \(p=P\). In \(g\le A\) the affine pieces in \(g\) have endpoints \(0,A-u-\xi,A-2u\), in order by \(u\le\xi\) and \(2\xi\le A\). At each such endpoint the differences are affine in \(u\in[0,\xi]\). In \(g\ge A\) take \(g=A,2\) in the limiting closed range. In \(r>R/2\) take \(m=0,u\), then \(u=0,\xi\). Each resulting difference is affine on the polygon, so its maximum there is the maximum over the four listed vertices. For the width grid, the weighted inequality with target \(B=b\sum t_i\) is equivalent to
\[
 B-t_1/4\ge0,\qquad (49/64)t_2t_4\le(B-t_1/4)^2 .
\]
The large-degree comparisons use \(4(u+v)^2\le m(T-u)^2\) and, on \(4w+u>T\), \(16(u+v)^2\le mT^2\).

[PROVED] For four copies of \(vi+wj\le B,\ i,j\ge0\) integral, let \(H,I,J\) count the columns and their two exponent sums. If \(H=k(k+1)/2+d,\ 0\le d\le k\), then \(E_2(H)=(k-1)k(k+1)/3+kd\) by summing \(l(l+1)\) over \(0\le l<k\). At \(\log_2 R=2^{24}\), first and second projection bounds \(R^{v/2},R^{w/2}\), and four multipliers of sizes \(\le R^{3w/2}\) at both places, the finite archimedean exponent divided by the local degree sum is at most
\[
 \frac{vI+wJ+3wH+2H\lceil\log_2 H\rceil/2^{24}}{E_2(H)} .
\]
Indeed the two determinant expansions contribute at most \((H!)^2\le 2^{2H\lceil\log_2H\rceil}\) times the column bounds.

[PROVED] Write \([a,b]=a+b\sqrt2\) and \(u^\bullet=[a,-b]\). For \(z=(z_0,z_1,z_2,z_3)=2w\) in quaternion order \(1,i,j,k\),
\[
 \begin{split}
 z\in2\mathcal O\ \Longleftrightarrow\ 
 &z\in O^4,\quad z_1-z_3,z_2-z_3\in\sqrt2 O,\quad z_0-z_1-z_2+z_3\in2O,\\
 n\in\mathcal O^*\ \Longleftrightarrow\
 &n\in O^4,\quad n_0+n_1,n_0+n_2\in\sqrt2 O,\quad \textstyle\sum n_i\in2O .
 \end{split}
\]
These follow by expansion in \(1,(1+i)/\sqrt2,(1+j)/\sqrt2,(1+i+j+k)/2\) and by the four dual pairings. For \(z_i=[a_i,b_i]\), \(4n_t=[A_0,B_0]\), summing the squares gives
\[
 \sum_i(a_i^2+2b_i^2)=A_0,\qquad 2\sum_i a_i b_i=B_0.
\]
Thus pairing all possible first two coordinates with complementary last two coordinates, then imposing the displayed congruences, enumerates the full fixed shell. On it the three Hopf coordinates have common denominator \(4n_t\) and numerators
\[
 2(z_1z_3+z_0z_2),\quad 2(z_2z_3-z_0z_1),\quad z_0^2+z_3^2-z_1^2-z_2^2.
\]
Independently the parity-ball states start at the six signed coordinate axes. One signed turn about cyclic axis \(i\) sends the numerator triple at denominator \((\sqrt2)^d\) to
\[
 (\sqrt2\,v_i,\ v_j-\epsilon v_k,\ v_k+\epsilon v_j)_{i,j,k},
 \qquad (i,j,k)\text{ cyclic},\quad \epsilon=\pm1,
\]
at denominator \((\sqrt2)^{d+1}\). Divide out common \(\sqrt2\)'s while \(d>0\). The word factorization of 04 gives all states. For rational centre \(c\) of unit length and \(a=p/q\), cap membership is the real-place inequality \(2^{2pt}[2(1-v\cdot c)]^q\le1\) for the normalized state \(v\).

For the packet counts at \(c=k\), subdivide each octant into \(m=\lceil N^{(A-\xi)/4}\rceil\) half-open bins by equal subdivisions of \(\tan(\theta\bmod(\pi/4))\in[0,1)\). The lengths are between \(1/(2m)\) and \(1/m\). In each packet and each radius class take the most populated section \(z_0=\mathrm{const}\). Writing \(r^2=R^2-(z_0^+/2)^2\), the class \(r\le R/2\) is \((z_0^+)^2\ge3n_t^+\). For the normal bodies take Euclidean discs on \(\langle1,k\rangle,\langle i,j\rangle\) at the first place, a ball at the second, and the dual congruences above.

[PROVED] For a finite set of distinct unit vectors and \(0<r<\sqrt2\), put \(h=1-r^2/2>0\). A cap of maximum occupancy greater than one can be centred at an intersection of two circles \(y\cdot u=y\cdot v=h,\ |y|=1\). Indeed the feasible closed centre set for an occupied subset has a boundary since it lies in a proper cap. At a boundary point some constraint is active. If no two are active, its feasible subset on that constraint circle is relatively open and closed and hence the full circle. The circle average is \(hu\), whose dot product with any distinct occupied point is \(<h\), a contradiction. For \(d=u\cdot v<1\) the circles can meet exactly when \(d\ge2h^2-1\), and the two candidate centres are
\[
 y_\pm=\frac{h(u+v)\pm \sqrt{(1+d-2h^2)/(1-d)}\,(u\times v)}{1+d}.
\]
This follows by solving both linear equations and \(|y|=1\). For \(r^2\in\mathbb Q,\ u,v,w\in K^3\) the predicate \(w\cdot y_\pm\ge h\) reduces, with
\(U=h(w\cdot(u+v)-1-d),\ V=w\cdot(u\times v)\), to the signs of \(U,\pm V\) and
\((1-d)U^2-(1+d-2h^2)V^2\). The case \(1+d-2h^2=0\) uses \(U\ge0\). A point common to the cap with \(u,v\) must have dot product at least \(2h^2-1\) with each, by the spherical triangle inequality. Thus neighbour-intersection counts also bound both candidate occupancies. Witness indices start at zero in lexicographic order of the normalized integer tuples \((d,a_1,b_1,a_2,b_2,a_3,b_3)\).

[PROVED] In the aligned packet lattice, a coordinate of first-place weight \(w\) contributes the two real dimensions with squared length form
\[
 B_w(a,b)=(w^2+R^2)(a^2+2b^2)+2(w^2-R^2)ab\sqrt2 .
\]
Let \(B_*=2\min_{0\le j<10}B_w(a_j,b_j)\), where \([a_j,b_j]=(1+\sqrt2)^j\). Multiplication by \(\sqrt2\) gives a second real-independent element at twice the squared length. Both minima are therefore found among
\[
 |a|\le\tfrac12\sqrt{B_*}(1/w+1/R),\qquad
 |b|\le\tfrac1{2\sqrt2}\sqrt{B_*}(1/w+1/R).
\]
These follow by addition and subtraction of the two embedding bounds. In the orthogonal sum of four blocks the span below any given length is the sum of the four spans below that length, by projecting to each block and by taking single-block vectors. Hence the eight sorted squared block minima are \(b_i^2\) of 01. Over \(K\) each occupied block spans one \(K\)-axis, giving the four sorted first block minima \(m_i^2\). The second covolume determinant uses the first-place rotation
\[
 U=\tfrac12\begin{pmatrix}1&1&1&1\\1&-1&1&-1\\1&1&-1&-1\\1&-1&-1&1\end{pmatrix},\qquad UU^\top=I .
\]

[PROVED] For \(t=4,\ R=2,\ e=1/3,\ \lambda=7/20,\ x=k\), take \(z_0^+>0,\ |z_3^+|\le\lambda z_0^+\). With \(v=\sqrt2-1,\ c=1+2\sqrt2\), the nine doubled numerators
\[
 (4,0,0,0),\qquad (c,\pm v,\pm v,\pm1)
\]
belong to the packet. For \(X=\cos(\pi/8)+i\sin(\pi/8),\ Y=\cos(\pi/8)+j\sin(\pi/8)\), quaternion multiplication gives \(4XYX^{-1}Y^{-1}=(c,v,-v,1)\). Clifford half-turns flip any pair of imaginary signs and inversion flips all three. These words have even cost at most four. Also \(c^2+2v^2+1=16\), the order congruences hold, \(2v^2/4\le1/9\), and \(1\le7c/20\). The cube spans \(z_0=c\) and \(c\ne4\), so the affine rank is four. The auxiliary polynomial \(z_1^2-z_2^2\) vanishes on these points. At \(D=4\) the determinant scale factor is \(2^{340}(7/20)^{120}3^{-100}<1\), equivalently \(2^{17}7^6<20^6 3^5\) after taking the twentieth root. Thus \(\xi=\log_2(21/20)<\xi_4(\log_2 3)\). For the sagitta calculations take \(R^2=c_H^2+r^2\), \(w_0=(r,0,0,c_H)\), and
\[
 w-w_0=\frac{r}{1+t^2+u^2}(-2(t^2+u^2),2t,2u,0).
\]
Then \(2r\langle(1,0,0,0),w-w_0\rangle=-|w-w_0|^2\), including \(|w-w_0|>r\).
