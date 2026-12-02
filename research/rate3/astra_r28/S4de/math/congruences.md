[PROVED] Let \(O=\mathbf Z[\sqrt2]\), \(K=\mathbf Q(\sqrt2)\), \(1\le H_1\le\cdots\le H_4\le N^C\), \(t_i=\log_N H_i^2\), and \(p\) an odd rational prime with \(b=\log_N p\). Let \(F,P\in O[z_1,\ldots,z_4]\) vanish on integral points with \(|\sigma_j z_i|\le H_i\) at both places. Restrict to one residue class \(z\equiv c\pmod {pO^4}\) on which a two-column minor of the gradients of \(F,P\) is a unit modulo \(pO\). Suppose that this subset lies on a cut of bounded degrees as in (5) of \(\texttt{curves.md}\), with a positive definite affine quadratic part and at most \(U=N^{o(1)}\) points per affine two-plane. Its size is at most
\[
 N^{o(1)}\left( U+\sum_{l\in\{3,4\}} N^{[S_l]_+/(2l+4)}\right),
 \qquad S_l=\sum_{i=5-l}^4t_i-(4l-4)b.                                 \tag{1}
\]
A component whose selected points span affine dimension \(l\ge3\) has \(S_l\ge-o(1)\). If the unit Jacobian minor uses columns \(3,4\) and \(l=3\), let \(n\) be the primitive normal to the difference space. In that component one may replace \(S_3\) by
\[
 \begin{cases}
 t_1+t_2+t_4-8b,&(n_3,n_4)\ne(0,0),\\
 t_2+t_3+t_4-10b,&(n_3,n_4)=(0,0).
 \end{cases}                                                               \tag{1a}
\]

*Proof.* The bounded component decomposition and finite-point bounds of (5) in \(\texttt{curves.md}\) reduce to an irreducible real component of bounded degree. On it take \(c\) to be a selected point and write \(z=c+pu\), \(u\in O^4\). Let \(W\subset K^4\) span the differences \(u\) and put \(l=\dim_K W\). If \(l\le2\), the plane bound suffices. Otherwise \(W_0=W\cap O^4\) is a direct summand, since it is saturated over the norm Euclidean ring \(O\). Taylor expansion modulo \(p^2\) gives
\[
 u\in L=\{v\in W_0:\nabla F(c)\cdot v\equiv\nabla P(c)\cdot v\equiv0\pmod{pO}\}.
\]
At each residue field factor of \(O/pO\) the four-column matrix has rank two. The direct summand \(W_0\) has rank \(l\) there, hence its restricted rank is at least \(l-2\). The residue field sizes have product \(p^2\), including the inert case. Consequently
\[
 [W_0:L]\ge p^{2(l-2)}.                                                    \tag{2}
\]

In both real spaces apply the diagonal map \(T=\operatorname{diag}(p/H_i)\) restricted to \(W\). For an \(O\)-basis of \(W_0\), at least one nonzero \(l\)-row minor has absolute field norm at least one. The two-place covolume of \(W_0\) in its span is \((\sqrt8)^l\) times the product of the two basis wedge lengths, hence \(\ge (\sqrt8)^l\). By expansion of an \(l\)-vector in coordinate wedges, \(T\) multiplies its length by at least \(\prod_{i=5-l}^4(p/H_i)\). Thus the transformed covolume \(\Delta\) for \(L\) satisfies
\[
 \Delta\gg_l p^{2(l-2)}\prod_{i=5-l}^4(p/H_i)^2=N^{-S_l}.                  \tag{3}
\]
For \(l=3\), the primitive wedge of a basis of \(W_0\) is proportional over \(K\) to \(\star n\). If \(n_j\ne0\) with \(j=3\) or \(4\), the wedge coefficient omitting \(j\) is integral with nonzero field norm; after applying \(T\) its two-place modulus product is at least \(\prod_{i\ne j}(p/H_i)^2\). Together with (2) this gives the first line of (1a). If \(n_3=n_4=0\), the vectors \(e_3,e_4\) belong to \(W_0\); the specified unit minor implies restricted rank two at each residue field, hence \([W_0:L]=p^4\). Equation (3) with this larger index gives the second line.
Give \(L\) the norm \(\max_j|T\sigma_j(v)|_\infty\) with ascending \(K\)-minima \(\mu_1,\ldots,\mu_l\). Actual spanning differences have norm \(\le2\), so \(\mu_l\le2\). There are independent \(v_i\in L\) at those minima with
\[
 \prod_i\mu_i^2\asymp_l\Delta,\quad
 v=\sum_i c_i v_i\in L,\quad \max_j|T\sigma_j(v)|_\infty\le2
 \quad\Longrightarrow\quad d_0c_i\in O,\quad
 |\sigma_j(d_0c_i)|\ll_l \mu_i^{-1},
 \qquad 1\le d_0\ll_l1.                                                    \tag{4}
\]
Indeed for the real lattice of rank \(2l\), write \(\ell_i\) for its successive Euclidean minima in orthonormal coordinates of its span. Choose a shortest-vector flag; dividing coordinate \(i\) adapted to this flag by \(\ell_i\) leaves minimum length at least one, by the last nonzero coordinate. Packing the ball of radius \(1/2\) in the transformed torus gives \(\prod_i\ell_i\ll_l\Delta\), and the reverse bound follows by a determinant of independent vectors at the minima. Real and sup norms are equivalent with constants depending on \(l\) only. Among \(2i-1\) real-independent lattice vectors at least \(i\) are \(K\)-independent; \(i\) such \(K\)-vectors and their \(\sqrt2\)-multiples give \(2i\) real-independent vectors. Hence \(\ell_{2i-1},\ell_{2i}\asymp_l\mu_i\). The sublattice generated over \(O\) by the \(v_i\) has covolume \(\ll_l\prod_i\mu_i^2\), so its index is bounded; its own covolume is at least \(\Delta\). Each embedding determinant in orthonormal coordinates has modulus \(\ll_l\prod_i\mu_i\); their product times \((\sqrt8)^l\) is this sublattice covolume, so each modulus is also \(\gg_l\prod_i\mu_i\). Cramer's rule gives the separate coordinate bounds and the lattice index gives \(d_0\). This proves (4).

Use \(d_0c_i\) as integral coordinates, ordering the size bounds increasingly as \(H'_i\asymp_l\max(1,\mu_{l+1-i}^{-1})\). With \(t'_i=\log_N (H'_i)^2\), (3), (4) imply
\[
 0\le t'_1\le\cdots\le t'_l,\qquad \sum_{i=1}^l t'_i\le S_l+o(1).
\]
The coordinate changes preserve bounded degree, compactness of the real ellipsoid and the two-plane bound. If the curve is not contained in \(c+W\), the points are bounded in number by the degree, by intersection with a hyperplane containing \(c+W\) but not the curve. Otherwise its affine span over the reals is \(c+W_1\). The first adapted coordinate is nonconstant and the corresponding map on the curve has degree at least two, since a generic real value beyond the compact real locus has only nonreal, conjugate-paired preimages. A bounded integral linear combination of the first \(l-1\) coordinates is nonzero at every projective point at infinity of the curve: the common projective kernel of these forms at infinity is one real point, excluded by positive definiteness, and the boundedly many projective points of the curve at infinity each exclude only boundedly many integers in the coefficient choice \((1,m,\ldots,m^{l-2})\). This map has degree equal to the curve degree, at least four by (5) of \(\texttt{curves.md}\). The anisotropic curve determinant (8) there gives the point exponent
\[
 u\le \min(t'_1/2,t'_{l-1}/4)+o(1),\qquad
 (2(l-2)+8)u\le\sum_i t'_i+o(1)\le S_l+o(1).
\]
Summing over the boundedly many components proves (1). \(\square\)

[PROVED] With \(D\ge4\) the component degree in the smooth residue class construction of \(\texttt{surfaces.md}\), let \(b=\log_N p=(\log_N H_*)/\sqrt D+O(\epsilon)+o(1)\), with \(H_*\) the corresponding monomial height bound. The contributions from classes containing curves of spanning dimension three and four have respective upper exponents
\[
  (t_2+t_3+t_4)/10+16b/5,\qquad (t_1+t_2+t_3+t_4)/12+3b
                                                                            \tag{5}
\]
up to \(o(1)\). For a unit minor in columns \(3,4\) the dimension-three exponent improves to
\[
 \begin{cases}
 (t_1+t_2+t_4)/10+16b/5,&(n_3,n_4)\ne(0,0),\\
 (t_2+t_3+t_4)/10+3b,&(n_3,n_4)=(0,0).
 \end{cases}
\]
Classes containing only boundedly many points or planar components contribute at most \(N^{4b+o(1)}U\).

*Proof.* The number of classes for a fixed prime is \(O_D(p^4)\) by the invertible minor and the two free residue coordinates in each residue field. The number of primes is bounded for fixed \(\epsilon\). For a nonempty class of the specified spanning dimension \(S_l\ge-o(1)\) by (3), (4), also with (1a) when applicable. Adding \(4b\) to the corresponding class exponent gives the bounds. \(\square\)
