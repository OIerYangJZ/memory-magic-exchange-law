[PROVED] \(\displaystyle K=\mathbb Q(\sqrt2),\ O=\mathbb Z[\sqrt2],\ z^\pm=\sigma_\pm z,\ N=2^t,\)
\[
n_{2j}=2^j,\qquad n_{2j+1}=(2+\sqrt2)2^j,\qquad
R=\sqrt{n_t^+}\asymp R_-=\sqrt{n_t^-}\asymp N^{1/4},\qquad
\mathcal S_t=\{w\in\mathcal O:w\cdot w=n_t\}.
\]
Here \(\mathcal O=O+O(1+i)/\sqrt2+O(1+j)/\sqrt2+O(1+i+j+k)/2\) and \(\mathcal O^*=\{n\in K^4:n\cdot\mathcal O\subset O\}\).
Fix the comparison constants in \(|J|\asymp\lambda\). Let \(3/2<A<2,\ e=R^{-A},\ \lambda=eR^\xi,\ h=8-5A,\ s=h+3\xi,\ 0<\xi<2A-3\).
For \(\Pi\in{\rm Gr}_2(\mathbb R^4)\), in a fixed orthonormal basis of \(\Pi\), put
\[
 Z_J=\{2w:w\in\mathcal S_t,\ |P_{\Pi^\perp}w^+|\le CRe,\
                 \arg P_\Pi w^+\in J\},\quad |J|\asymp\lambda,\quad Q=z\cdot z-4n_t.
\]
For \(D\ge2,\ \xi<\xi_D=2A-3-(A-1)/(D+2)\),
\[
 Z_J\subset V(Q,P),\quad P\in O[z]_{\le D}\setminus QK[z],\quad
 \max_{\pm,\alpha}|P_\alpha^\pm|\ll_{D,C}R^{O_D(1)}.                 \tag{1}
\]

\(\mathit{Proof.}\) In the radial, tangent and two normal coordinates at the midpoint of \(J\), write
\[
 z^+/(2R)=(1+r,v,y),\qquad
 (1+r,v)=\sqrt{1-|y|^2}(\cos\theta,\sin\theta),\qquad
 |r|\ll\lambda^2,\quad |v|\ll\lambda,\quad |y|\ll e .
\]
Modulo the monic relation \(v^2=-2r-r^2-|y|^2\), a filtered basis is \(r^iv^j y_1^k y_2^\ell\), \(i+j+k+\ell\le D,\ j\le1\). Splitting at \(j=0,1\) gives the four column sums \((L,I,L,L)\), where
\[
 I=\binom{D+2}{3},\qquad L=\binom{D+3}{4}+\binom{D+2}{4}
 =\tfrac{D+1}{2}I,\qquad S=3L+I .
\]
Use the same truncated multi-indices in the original integral coordinates. On the unit sphere the changes of basis in both directions have entries \(O_D(1)\) by orthogonal substitution, translation and monic reduction. For any full evaluation minor,
\[
 |\mathrm N\Delta|\ll (RR_-)^S\lambda^{2L+I}e^{2L},\qquad
 2S-(A-\xi)(2L+I)-2AL=I(D+2)(\xi-\xi_D)<0 .
\]
Thus \(\Delta=0\) since \(\Delta\in O\). To a maximal nonsingular minor adjoin a free column. Its signed maximal minors give a nonzero kernel vector on the selected rows, hence on every row. Its heights are polynomial in \(R\) at both places. Monic division in the original second coordinate gives independence modulo \(Q\). For \(Z_J=\varnothing\) take \(P=1\). \(\square\)

[PROVED] If \({\rm aff}_K Z_J=K^4\), there exist \(z_0\in Z_J,\ M\in{\rm Mat}_4(O)\cap{\rm GL}_4(K)\) such that
\[
 x=M(z-z_0),\quad |x_i^\pm|\le H_i=R^{t_i/2},\quad
 R^{O(1)}\ge H_1\ge H_2\ge H_3\ge H_4\ge2,\quad T=\sum_i t_i\le s+O(1/\log R). \tag{2}
\]
Consequently \(s<0\) excludes full rank for \(R\gg1\).

\(\mathit{Proof.}\) For \(l\in O^4\), scale its first-place coordinates in the packet frame by
\((R\lambda^2,R\lambda,Re,Re)\), its other coordinates by \(R_-\). The image lattice has determinant
\[
 (\sqrt8)^4R^4R_-^4\lambda^3e^2\asymp R^s .
\]
In dimension \(2d\) write \(\mu_j\) for the length of a shortest lattice vector outside the span of its \(j-1\) predecessors. In an orthonormal basis for this flag, a vector of last index \(j\) has length \(\ge\mu_j\). Scaling coordinate \(i\) by \(1/\mu_i\) gives minimum \(\ge1\). Packing a ball of radius \(1/2\) modulo the scaled lattice gives \(\prod_i\mu_i\ll_d{\rm covol}\,\Lambda\). A \(K\)-span of dimension \(j-1\) occupies at most \(2j-2\) real dimensions at the two places. Hence there are \(d\) independent integral rows of lengths \(m_i\le\mu_{2i-1}\), with \(\prod_i m_i^2\ll_d{\rm covol}\,\Lambda\). At full affine rank each row has some nonzero pairing \(l\cdot(z-z_0)\in O\), and both moduli of every pairing are \(\ll_C m_i\). Thus \(1\ll_C m_i^2\). Sort the widths \(\max(2,C'm_i)\) to obtain (2). The inverse scale factors and the entries of \(M^\pm\) are \(R^{O(1)}\).

With \(d_M=\det M\),
\[
 F=d_M^2 Q(z_0+M^{-1}x),\qquad G=d_M^D P(z_0+M^{-1}x)
\]
are integral of polynomial height by the adjugate formula. \(F^h\) is nonsingular by the invertible projective substitution, \(F_2^\pm>0\) as quadratic forms, and \(G\notin(F)K[x]\). Any real affine plane pulls back to an affine plane on the original sphere. Three distinct points there span it. In the binary reduction of Appendix E5 the two doubled difference vectors have both-place height \(O(R)\). Its zero right side costs at most one point, its nonzero right side \(M_0\) costs at most \(12\tau(|{\rm N}M_0|)^2=R^{o(1)}\), with \(0<|{\rm N}M_0|\le R^{O(1)}\). This applies to all of \(\mathcal S_t\). \(\square\)

[CONDITIONAL: F4] For the signed fixed-source Hopf packets of F4.01, \(\Pi=g\langle1,k\rangle,\ s>0,\ \xi<\xi_D\), F4.01(2)–(5) give (1), (2) and the complement exponent \((65/226)s\).

[PROVED] For every \(\Pi,\ 0<\xi<2A-3\), choose \(D+2>(A-1)/(2A-3-\xi)\), \(D\ge2\). There is a family of \(O_D(1)\) real affine hyperplanes with
\[
 \#\bigl(Z_J\setminus{\textstyle\bigcup} H\bigr)\le R^{bs+o(1)},\qquad b=65/226 . \tag{3}
\]

\(\mathit{Proof.}\) Rank at most three costs one hyperplane. At \(s=0\), (2) and (H3) give \(O(1)\) at full rank. At \(s>0\) apply the checked S4ga \(\mathbf D_1\)–\(\mathbf D_4,\mathbf C_3,\mathbf L_3\) to \(F,G,H_i\) of (2). The proper curves cost exponent \(t_1/4\), the linear slices outside exceptional hyperplanes cost \(t_4\), and the remaining smooth pieces cost \(t_1/4+7\sqrt{t_2t_4}/8\). These estimates use the two-place box, polynomial heights, definite quadratic part, nonsingular closure and plane count established above. Equivalently a width normalization \(\sum t_i'\le3/20+O(1/\log R')\) is obtained with \(R'=R^{20s/3},\ t_i'=3t_i/(20s)\).

Division of \(G\) by \(F\) in \(x_1\) yields a nonzero remainder of \(x_1\)-degree at most one and total degree \(\le D\), since the leading coefficient of \(F\) is constant. One nonzero coefficient in \(K[x_4]\) excludes at most \(D\) slices where the remainder vanishes identically. On every remaining slice with two or more points, the ternary ellipsoid has positive radius, its quadratic equation is irreducible and the cut is proper. The checked curve bound gives exponent \(t_1/4\) per slice. There are \(O(H_4^2)\) slices by (H3). For \(v=t_4/t_2,\ t_2>0\),
\[
 \frac{1/4+\min(v,7\sqrt v/8)}{2(1+v)}\le
 \frac{1/4+49/64}{2(1+49/64)}=b .
\]
The first branch increases. On \(49/64\le v\le1\) the derivative of the second has sign \(7(1-v)-4\sqrt v<0\). Hence the smaller smooth exponent is at most
\((t_1-t_2)/4+2b(t_2+t_4)\le bT\). At \(t_2=0\) it is \(t_1/4\). Also \(\max(t_1/4,t_4)\le T/4\). Equality of the two smooth exponents and of \(bT\) holds for \((t_i)=T(64,64,49,49)/226\). For a hyperplane in the transformed space take \(H^{(w)}=\{w^+:M^+(2w^+-z_0^+)\in H^{(x)}\}\). \(\square\)

[CONDITIONAL: S4al] Under (3)'s hypotheses at most \(D\) hyperplanes suffice with exponent \(s/4\).

\(\mathit{Proof.}\) Use (2) at full rank. S4al (A1)–(A4), restricted in (A2) to \(V\not\subset\{x_0=0\}\), give linear components with total multiplicity \(\le D\), proper curve cuts, and geometrically integral complete intersections of degree \(m=2j\ge4\) with polynomial-height equations. A component in \(x_0=0\) contributes zero. On real affine points of a complex linear component either a nonzero real or imaginary part of its equation gives a containing real hyperplane, or the affine locus is empty. Put \(u=t_2,\ v=t_3,\ w=t_4,\ T'=2u+v+w\le T\). The curve exponent is \(\le u/4\). At \(m=4\), (G2) gives \((u+w)/2\le T'/4\). At \(m\ge6\) each \(x_4\)-slice is proper, since a surface of degree \(>2\) in a hyperplane section of the smooth quadric is impossible. Slicing and (G3), respectively, give the minimum
\[
 \min\!\left(w+\tfrac u4,\ 
       \max\left(\tfrac{u+v}{\sqrt m},\tfrac{u+v}{2\sqrt m}+\tfrac u4\right)\right).
\]
Here \(u+2(u+v)/\sqrt m\le T'\). If \(w+u/4>T'/4\), then \(3w>u+v\), so \(T'>(7u+4v)/3\ge11(u+v)/6\ge4(u+v)/\sqrt6\). Thus the minimum is \(\le T'/4\). The lower affine ranks cost one hyperplane. \(\square\)
