[PROVED] \(\mathbf I_1.\) For \(m\in\mathbb Z_{>0}\) define \(\mathcal S_m=\{x\in O^4:\sum x_i^2=m\}\). Writing \(x_i=a_i+b_i\sqrt2\) gives the exact enumeration
\[
 \sum(a_i^2+2b_i^2)=m,\qquad \sum a_i b_i=0,\qquad
 \mathcal S_m=\bigsqcup_{v}\{(x_1,x_2):x_1^2+x_2^2=v\}
                     \times\{(x_3,x_4):x_3^2+x_4^2=m-v\},
\]
with each \(a_i^2+2b_i^2\le m\). For \(m=2^{t/2}\), the pole cap in the frame \((1,k,i,j)\) is selected by
\[
 2^{4t}\big(4\sigma_+(x_3^2+x_4^2)\big)^5\le m^5 .
\]

*Proof.* Equate the two coefficients in \(\sum x_i^2\). In normalized coordinates \(2|P_{\Pi^\perp}x|/\sqrt m\) is the chordal Hopf distance. Raise its squared bound \(2^{-4t/5}\) to the fifth power. \(\square\)

[PROVED] \(\mathbf I_2.\) For the orthogonal substitution in the basis test and the integral substitution in the quadric and cubic test, respectively, take
\[
 U=\frac12\begin{pmatrix}1&1&1&1\\1&-1&1&-1\\1&1&-1&-1\\1&-1&-1&1\end{pmatrix},\qquad
 V=\begin{pmatrix}2+\sqrt2&1&0&1\\0&1-\sqrt2&1&0\\0&0&3+\sqrt2&1\\0&0&0&2\end{pmatrix}.
\]
For \(x=V(z-z_0)\), \(z_0=(1+\sqrt2,2\sqrt2,-1,2-\sqrt2)\), \(d=\det V=-4-6\sqrt2,\ N(d)=-56\),
\[
 h=dz_0+{\rm adj}(V)x=dz,\quad h\cdot h-9d^2=d^2(z\cdot z-9),
 \qquad d^2h_1-h_3^3=d^3(z_1-z_3^3).
\]
For the archimedean sphere minors at \(m=9,16\), let \(r=\sqrt m\), let \(w_i\) bound the absolute first coordinates of \(z-re_1\) on the selected rows, and take \(h_0=14\). Then
\[
 |\sigma_+\Delta|\le14!\,w_1^6w_2^4w_3^6w_4^6,\quad
 |\sigma_-\Delta|\le14!\,r^{22},\quad
 \Delta=\det[(z-re_1)^\gamma]_{\gamma\in\mathcal M_2}.
\]

*Proof.* \(UU^{\mathsf T}=I\), and \({\rm adj}(V)V=dI\). Translation in the first coordinate is triangular with diagonal one on \(\mathcal M_2\) in degree order. Expand the translated determinant at \(+\) and the original at \(-\). The reported \(w_i\) are rounded upwards to multiples of \(1/8\). \(\square\)

[PROVED] \(\mathbf I_3.\) Put
\[
 X_{A,B}:x_1^2+x_2^2=A,\quad x_3^2+x_4^2=B,\qquad
 C_{A,B,c}=X_{A,B}\cap\{x_4=x_1+c\},\qquad A,B>0 .
\]
The map \(X_{A,B}\to\mathbb A^2\) given by \((x_2,x_4)\) has generic degree four. For \(A=B\ge1,\ c=1\), \(C_{A,B,c}\) is geometrically integral of degree four (degree of its closure). For \(A=B,\ c=0\), it is the union of two planar conics.

*Proof.* Over algebraically closed constants of characteristic zero, \(A-x_2^2\) and \(B-x_4^2\) have independent square classes in \(k(x_2,x_4)\), by the odd orders at their distinct linear factors. The two monic square equations give a free module on \(1,x_1,x_3,x_1x_3\) and its generic fibre is a field. In the slice with \(c=1\), the two radicands in \(s=x_1\) are \(A-s^2,\ A-(s+1)^2\). Their two pairs of simple roots are disjoint for \(A\ge1\), so their square classes are again independent. For example, if \(b=(f+g\sqrt a)^2\) with \(b\in k(s)\), then \(fg=0\), giving \(b\) or \(b/a\) a square. At infinity the two homogenized quadrics have only finitely many common points in the slice (\(x_2^2=x_3^2=-x_1^2\)). Equivalently the homogeneous ring is free over \(k[u,s]\) on \(1,x_2,x_3,x_2x_3\), of generic rank four, and a domain by localization. Its Hilbert function has slope four. For \(c=0\) the difference is \(x_3^2-x_2^2=0\), and either linear equation gives a plane conic. \(\square\)

[PROVED] \(\mathbf I_4.\) On \(F=x\cdot x-m=0\) consider
\[
 H_2=x_1^2+x_2^2-x_3^2,\qquad H_3=x_1-x_3^3,\qquad
 H_{\rm lin}=(x_4-1)(x_1-x_4x_2).
\]
For \(m>0\) the first two surfaces have generic projection degrees four and six onto \((x_2,x_4)\). For the minor in \((x_1,x_3)\),
\[
 J_2=-8x_1x_3,\qquad
 J_3=-6x_1x_3^2-2x_3,\qquad
 {\rm Sing}(F,H_2)_{\mathbb R}=\{(0,0,0,\pm\sqrt m)\}.
\]
On the real sextic \(J_3=0\) cuts out the conic \(x_1=x_3=0,\ x_2^2+x_4^2=m\). The slices of \(H_{\rm lin}\) are affine-linear for \(x_4\ne1\), with exceptional value \(x_4=1\).

*Proof.* For \(H_2\) the radicands are \(A=(m-x_4^2)/2,\ A-x_2^2\). The first has simple zeros and the second has simple zeros in \(x_2\) over \(\overline{k(x_4)}\), so their square classes are independent. The full gradient of \(H_2\) vanishes at the two displayed points. Dependence of the two gradients elsewhere would require \(x\) supported on one eigenspace of \({\rm diag}(1,1,-1,0)\). The equation \(H_2=0\) then forces that eigenvalue to be zero at a real sphere point. For \(H_3\), elimination gives \(x_3^6+x_3^2+x_2^2+x_4^2-m\), irreducible since over \(k(x_3)\) it is a rank-three affine conic after homogenization in \(x_2,x_4\), primitive over \(k[x_3]\). Its leading \(x_3\)-coefficient is one. Differentiation gives the minors, with \(1+3x_3^4>0\) on the real chart. The final slice equations follow by substitution. \(\square\)

[PROVED] \(\mathbf I_5.\) For \(p=3,7,\ t_i=p\,i(1+\sqrt2),\ 0\le i\le3\), put
\[
 D_p={\rm lcm}_{0\le i\le3}|N(1+t_i^2)|,\qquad
 (Y_i,M_i)=\frac{D_p}{1+t_i^2}(1-t_i^2,2t_i).
\]
The points \((Y_i,M_i,Y_j,M_j)\) belong to a single smooth \(pO\)-class on \(X_{D_p^2,D_p^2}\). The triangular six-row determinant in the columns \(M_i^uM_j^v,\ u+v\le2,\ i+j\le2\), has \(v_p(N\Delta)=2M_6=16\).

*Proof.* Each denominator divides its integer norm in \(O\), and \(p\nmid D_p\). Every pair is \((D_p,0)\bmod pO\). Its square norm as a two-vector is \(D_p^2\), and the two dependent-coordinate derivatives \(2Y_i,2Y_j\) are units modulo \(p\). For \(0\le i\le2\), \(M_i/p\equiv2D_p(1+\sqrt2)i\bmod pO\). The factor is a unit, and \(0,1,2\) are distinct in every residue field. Divide the columns by \(p^{u+v}\). On the triangular grid the polynomials \(\prod_{a<u}(X-M_a/p)\prod_{b<v}(Y-M_b/p)\) give a triangular evaluation matrix with unit diagonal entries modulo each prime over \(p\), with unitriangular monomial change. Thus \(\Delta/p^8\) has norm prime to \(p\). For the twelve-column family the columns are \(Y_i^aY_j^b M_i^uM_j^v,\ a,b\in\{0,1\},\ u+v\le1\), with \(M_{12}=28\). \(\square\)

[PROVED] \(\mathbf I_6.\) With \(\epsilon_k=(3-2\sqrt2)^k,\ s_i=2+i\epsilon_k,\ 0\le i\le4\), the points \((l,y)=(s_i^2,s_i)\) lie on \(y^2-l=0\). For the ordered columns \(1,l,l^2,y,ly\),
\[
 \Delta=-288\,\epsilon_k^{10},\qquad N\Delta=82944.
\]

*Proof.* Their powers in \(s_i\) are \(0,2,4,1,3\), an odd permutation of \(0,1,2,3,4\). The Vandermonde product is \(1!2!3!4!\,\epsilon_k^{10}\), and \(N\epsilon_k=1\). \(\square\)

[PROVED] \(\mathbf I_7.\) On \(X_{1,1}\) the two curves \(x_4=\pm\sqrt3\,x_1\) are conjugate integral quartics, each with precisely four affine \(K\)-points.

*Proof.* Their radicands in \(s=x_1\) are \(1-s^2,1-3s^2\), so apply the square-class and homogeneous free-module calculations of \(\mathbf I_3\). If \(\sqrt3=a+b\sqrt2\), \(a,b\in\mathbb Q\), squaring forces \(ab=0\) and either \(a^2=3\) or \(b^2=3/2\), impossible by the odd valuation at \(3\). A \(K\)-point must have \(x_1=x_4=0\), leaving \(x_2,x_3=\pm1\) independently. \(\square\)

[PROVED] \(\mathbf I_8.\) For \(R=2^{16000},\ v=1/16,\ w=1/4,\ \epsilon=1/100,\ t_1=t_2=w-\epsilon,\ t_3=t_4=v-\epsilon,\ z=29/400\), the finite determinant comparison with \(|m^\sigma|\le T_2,\ |l^\sigma|\le T_4,\ |b_j^\sigma|\le T_1^3\) is
\[
 M_H z> t_4 I+t_2 J+3t_1 H+
       \frac{2H\lceil\log_2 H\rceil}{16000}
 \quad\Longrightarrow\quad \Delta=0\quad(p\ge R^{z/2})
\]
in a single good class. Here \(H,I,J\) count four copies of \(i+4j\le16n\).

*Proof.* The product of the two Leibniz bounds costs a factor \((H!)^2\le2^{2H\lceil\log_2 H\rceil}\). Use \(\mathbf L_2\) and \(z=\sqrt{vw}/2+\epsilon\). \(\square\)
