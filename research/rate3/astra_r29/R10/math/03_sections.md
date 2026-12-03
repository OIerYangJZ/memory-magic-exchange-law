[PROVED] \(\mathbf{S1}\).
\[
 \mathcal S_j=\{w\in\mathcal O:w\cdot w=n_j\},\quad R=\sqrt{n_j^+}\asymp N^{1/4},\quad
 0\le3\xi<A,\quad h=8-5A,\quad P=(h+3\xi)/4\ge0,\quad
 e_R=R^{-A},\quad \lambda=R^{-A+\xi}.
\]
Let the phase intervals partition the circle with \(|J|\asymp\lambda\), let \(\#\mathcal H_J\le R^{o(1)}\), and put
\[
 E_{J,H}=\{w\in\mathcal S_j:w^+\in H,\ |P_{\Pi^\perp}w^+|\le CRe_R,\ \arg P_\Pi w^+\in J\}.
\]
Uniformly over real based two-planes \(\Pi\) and such real affine hyperplane families,
\[
 \sum_{J,H}|E_{J,H}|^k\le R^{A-\xi+kP+o(1)}\qquad(1\le k\le4).
\]

*Proof.* Fix \(\epsilon>0\). A bounded number of pieces per pair of size \(\le R^{P+\epsilon}\) cost at most \(R^{A-\xi+4P+4\epsilon+o(1)}\) in the fourth moment. Every larger piece spans its hyperplane by E5. Three independent doubled differences give a \(K\)-normal. Take its primitive generator \(n\in\mathcal O^*\), \(n\cdot w=b\in O\). Define
\[
 q=w^+/R,\quad \nu\cdot q=c\ge0,\quad |\nu|=1,\quad
 r=R\sqrt{1-c^2}=R^{1-g},\quad |n^+||n^-|=R^y,\quad \#\text{piece}=R^p .
\]
A tangent section has at most one point. For \(0<r\le R^{-1}\), each coordinate difference of doubled points has bounds \(O(R^{-1}),O(R)\), hence \(O(1)\) choices by (H3). Otherwise \(0\le g<2\). Twice the Hodge dual of three independent doubled differences belongs to \(On\) and has height \(O(R^6)\). (H2) gives \(0\le y\le6+o(1)\).

On a phase arc of span \(O(e_R R^u)\), \(0\le u\le\xi\), set \(L=R^{1-A+u},\ S=R^{1-A}\). The piece is in an \(O(S)\)-neighborhood of a tangent segment of length \(O(L)\), since \(L^2/R\ll S\). In the hyperplane, the section radial component of \(d=w^+-w_0^+\) at \(w_0^+\) equals \(-|d|^2/(2r)\). The section-tangential two-fold wedges have norms \(O(LS)\) by projecting the segment and neighborhood. Expansion along the radius bounds the three-fold determinants by \(O(L^3S/r)\), also by \(O(r^3)\). A maximum determinant triple contains all differences in its symmetric parallelepiped by Cramer's rule. F2, with first-place hull volume \(V_0\), gives \(R^p\ll R^{o(1)}(1+R(V_0/R^y)^{1/3})\). For large pieces,
\[
 y\le 6-4A+g+3u-3p+o(1),\qquad y\le6-3g-3p+o(1).                 \tag{S2}
\]
Using the whole interval first, \(u=\xi\), gives \(g\ge (A-3\xi)/4-o(1)>0\). Thus
\[
 |q-\nu|^2=2(1-c)\le2R^{-2g},\quad
 |P_{\Pi^\perp}\nu|\ll R^{-\gamma},\quad \gamma=\min(g,A),\quad
 \alpha=|P_\Pi\nu|\ge1/2.
\]
With \(\theta_n=\arg P_\Pi\nu\), the hyperplane equation gives
\[
 |\alpha\cos(\theta-\theta_n)-c|\ll e_R(R^{-g}+e_R),\qquad
 \operatorname{dist}(\theta,\theta_n)\ll R^{-g}.
\]
Split at the extrema of the cosine, with a constant fourth-moment factor. Apply the small-piece estimate again. For \(g\le A\) and piece phase diameter \(\ell>e_R\) take \(\ell=e_RR^u\). Otherwise take \(u=0\). On a monotone arc of length \(\ell\), the endpoint cosine change is \(\ge1-\cos\ell\gg\ell^2\). Thus for \(g\le A,\ell>e_R\), \(\ell^2\ll e_RR^{-g}\). The intermediate derivative and the Lipschitz bound for sine give \(|\sin(\theta-\theta_n)|\ll\ell+e_RR^{-g}/\ell\ll R^{-g-u}\). For \(\ell\le e_R\) use the distance bound. For \(g>A\), \(\ell\ll R^{-g}\ll e_R\).

Bin \(p,g,y,u\) at mesh \((\log R)^{-1/2}\), with \(p=O(1)\) by (H3). Suppress \(o(1)\) within bins. Counting intervals meeting these neighborhoods and multiplying by \(O(\max_J\#\mathcal H_J)\) bounds the number of pieces per normal direction, over all offsets, by \(R^{B_*+o(1)}\). Hence
\[
 \begin{array}{ll}
 g\le A:& B_*=(A-g-u-\xi)_+,\quad g\le A-2u,\quad
 g+B_*\le A-2u,\quad 2g-A+B_*\le A-4u,\\
 g>A:& B_*=u=0 .
 \end{array}                                                       \tag{S3}
\]
For \(B_*>0\) use \(u\le\xi\) in the first line. For \(B_*=0\) use \(g\le A-2u\).

Balance normals by (H1) of Appendix F. In each bin take the symmetric product body with first-place widths \(R^{y/2+o(1)}\) in \(\Pi\), \(R^{y/2-\gamma+o(1)}\) transverse and conjugate radius \(R^{y/2+o(1)}\), rounding all bounds outward. Let \(V\) be the \(K\)-span of its \(\mathcal O^*\)-points and \(d'=\dim_K V\). In ranks 2 and 3 let \(R^X\) be the height of the saturated basis wedge of \(V\cap O^4\). The numbers of normal directions have exponents bounded by
\[
 P_1=0,\quad P_2=2y-X,\quad P_3=3y-\gamma-X,\quad P_4=4y-2\gamma .
\]
Rank one gives one direction. In dimension \(d'\ge2\), \(V^+_{\mathbb R}\cap\Pi^\perp\) has dimension at least \(d'-2\). The two-place sectional volume is \(\ll R^{d'y-(d'-2)\gamma+o(1)}\). A saturated \(O\)-basis and its \(\sqrt2\)-multiples have covolume \((2\sqrt2)^{d'}R^X\), with \(X=0\) in rank four. The fixed index for the dual order changes this by a bounded factor. Choose \(d'\) independent body points and their \(\sqrt2\)-multiples. A fundamental parallelepiped of their sublattice lies in a fixed dilate of the body. Pack translates for each coset in a fixed dilate and sum over the index. This gives sectional volume divided by saturated covolume up to a constant.

Put \((L_0,S_0)=(L,S)\) for \(g\le A\), \((r,r)\) otherwise. In rank two G3(b) projects the piece onto a line whose lattice generator has height \(\asymp R^{y-X}\). Use (H3) with diameters \(O(L_0),O(R)\) and E5 on the fibres. In rank three \(V=m^\perp\) for primitive \(m\) of height \(R^X\) by the saturated wedge identity. The projection to its affine section plane lies in a rectangle of sides \(O(L_0),O(S_0)\), by orthogonally projecting the containing segment and its neighborhood. The supplied F1 rectangle estimate gives
\[
 d'=2:\quad p\le1+\log_R L_0+X-y,\qquad
 d'=3:\quad 2p\le2+\log_R(L_0 S_0)+X-y.                    \tag{S4}
\]
Substitution of (S2),(S4) for \(g\le A\) gives
\[
 P_2\le h+g+4u-4p,\quad P_3\le 2h+g+7u-8p,\quad
 P_4\le3h+2g-A+12u-12p .
\]
By (S3), the bounds for \(P_{d'}+B_*+4p\) in ranks \(1,2,3,4\) are respectively
\[
 A+h+2u+(g-A)/3,\quad A+h+2u,\quad A+2h+5u-4p,\quad A+3h+8u-8p .
\]
For the first use \(3p\le6-4A+g+3u\) and \(g+B_*\le A-2u\). For \(g>A\) the corresponding bounds are
\[
 8-4g,\quad 8-4g,\quad16-A-8g-4p,\quad24-2A-12g-8p .
\]
All eight entries are \(\le A+h+2\xi\) since \(4p\ge h+3\xi\), \(u\le\xi\), with \(g\le A\) or \(g>A\) respectively. Sum the \(R^{o(1)}\) bins. Let \(\epsilon\downarrow0\). Now \(A+h+2\xi=A-\xi+4P\). Hölder with \(R^{A-\xi+o(1)}\) pairs gives all \(k\). \(\square\)

[PROVED] \(\mathbf{S5}\). For \(A=4a,\ \xi=4\eta,\ 0\le3\eta<a,\ T=2-5a+3\eta\ge0\),
\[
 \sum_{J,H}|E_{J,H}|\le N^{a-\eta+T/4+o(1)} .
\]
*Proof.* \(\log_N R=1/4+O(1/\log N)\), \(P=T\). Constants in aperture and length are absorbed into the comparability bounds. In particular \(381/1040\le a\le2/5\), \(0\le\eta\le(25a-9)/11\) imply \(T\ge0\) and \(3\eta<a\) since \(64a<27\). \(\square\)
