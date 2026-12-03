[PROVED] Let \(O=\mathbb Z[\sqrt2]\), \(K=\mathbb Q(\sqrt2)\), \(N=2^j\), \(a=3/8\), \(h=1/8\), \(e=N^{-a}\), \(R_\pm=\sqrt{(4n_j)^\pm}\asymp N^{1/4}\). Let \(\Pi\subset\mathbb R^4\) be any real two-plane and \(P\) any subset of the distinct doubled signed numerators \(z\in O^4\) of Appendix E with \(z\cdot z=4n_j\) and \(|P_{\Pi^\perp}z^+|\le C R_+e\). Put \(M(P)=\sum_{x,y\in P}O(x-y)\). Uniformly for \(0\le\delta<7/160\) fixed,
\[
 |P|\ge N^{a-\delta}\quad\Longrightarrow\quad
 \operatorname{rank}_O M(P)=4,\qquad
 [O^4:M(P)]\le N^{(1+32\delta)/11+o(1)}.                           \tag{1}
\]
For any full-rank \(O\)-sublattice \(\Lambda\subset O^4\) with \(P\subset z_*+\Lambda\), put \([O^4:\Lambda]=N^\kappa\). At fixed \(0<\eta\le1/8,\ \kappa\ge8\eta/3+\epsilon_0,\ \epsilon_0>0\),
\[
 |P|\le N^{\,\max\{a-(7/10)\min(\eta,1/16),\ a-\eta+[h+3\eta-\kappa]_+/4\}+o(1)}.
                                                                        \tag{2}
\]
In particular
\[
 \kappa\ge1/11+\gamma,\quad\gamma>0
 \quad\Longrightarrow\quad |P|\le N^{a-\min(\gamma/4,21/880)+o(1)}.   \tag{3}
\]

*Proof.* If the affine \(K\)-span of \(P\) is proper, (1) of \(\mathrm{hyperplanes.md}\) gives exponent \(53/160=a-7/160\), which suffices for (1) and (2). In full rank a determinant of four independent differences bounds \([O^4:M(P)]\ll N^2\); hence \(\kappa=O(1)\).

Use packets of length \(eN^\eta\) and set \(P_0=[h+3\eta-\kappa]_+/4\). The degree-\(d\) determinant and coordinate compression in \(\mathrm{hopf\_index.md}\), proof of (2) through the S4al box estimate, apply to this \(\Pi,\Lambda\). Indeed the four first-place widths are \(O(R_+(eN^\eta)^2,R_+eN^\eta,R_+e,R_+e)\) by the sphere equation, the second place has diameter \(O(R_-)\), and the integral evaluations use only \(z-z_0\in\Lambda\). The content inequality \(|\mathrm N g|^4\le 2^8[O^4:\Lambda]^2\) and dual covolume \(\asymp N^{h+3\eta-\kappa}\) are independent of \(\Pi\). Thus \(O_d(1)\) hyperplanes per packet leave at most \(N^{P_0+o(1)}\) points there. For fixed \(0<\omega<\min(\eta,1/16)\) subdivide the packets into intervals of comparable length \(eN^\omega\), inheriting their selected hyperplanes. At section radius \(r>R_+/2\), the proof of (1) of \(\mathrm{hyperplanes.md}\) with \(p'=a-\omega>5/16\) gives per subinterval and per hyperplane
\[
 N^{(3/2-3p'-a)/10+o(1)}=N^{3\omega/10+o(1)}.
\]
Their sum costs \(N^{a-7\omega/10+o(1)}\). Take \(\omega\uparrow\min(\eta,1/16)\) after the uniform limsup.

For \(0<r\le R_+/2\) use \(n\in\Lambda^\vee\) primitive, \(N^y=|n^+||n^-|\), \(r=R_+N^{-g}\), \(N^p\) the mass of a cosine-monotone piece, \(eN^u=\max(e,\text{phase diameter})\), \(0\le u\le\eta+o(1)\), as in \(\mathrm{hopf\_index.md}\). Radius zero and pieces of mass \(\le N^{P_0+\varepsilon}\) cost \(O(N^{a-\eta+P_0+\varepsilon})\). Bin the remaining pieces as there, with \(\varepsilon>0\) fixed. Its equations (4), (6), (7) give
\[
 \begin{split}
 0\le y+\kappa&\le\min\{g+3(u-p),\ 3/2-3g-3p\}+o(1),\\
 b&=[a-g-u-\eta]_+,\quad g+b\le a-2u+o(1),\quad
 2g-a+b\le a-4u+o(1) \qquad(g\le a).
 \end{split}                                                        \tag{4}
\]
Here \(N^{b+o(1)}\) bounds the number of pieces per normal direction and one uses \(b=0\) for \(g\ge a\). For the lower bound in (4), \(D(\Lambda\cap n^\perp)=N^{\kappa+y}\ge1\): a nonzero coordinate of an integral basis wedge has absolute norm at least one. The upper bounds use only this covolume, section curvature, norm spacing, and E5. The phase bounds use the projection to \(\Pi\) and monotonicity of cosine.

For the balanced body of normals of the bin, with \(\gamma_0=\min(a,g)\), the first-place radii are \(N^{y/2+o(1)}\) along \(\Pi\), \(N^{y/2-\gamma_0+o(1)}\) along \(\Pi^\perp\), and the second-place radius is \(N^{y/2+o(1)}\). Write \(V\) for the \(K\)-span of the body vectors in \(\Lambda^\vee\), \(d_0=\dim_K V\), \(N^X=D(V\cap\Lambda^\vee)\). In dimensions two and four the small-section calculations of \(\mathrm{hopf\_index.md}\) use respectively the bound \(2y-X\) and \(4y-2\gamma_0+\kappa\) for the number exponent of directions. In dimension two they use only that differences project to a line of generator height \(N^{y-X}\) and projected diameter \(O(R_+eN^u)\), also \(O(r)\), at the first place. No rotation invariance enters these inequalities. Thus the small-section bounds (9) there give mass exponent \(\le a-\eta+P_0+o(1)\) in both dimensions.

For \(d_0=1\) there is one projective normal direction, up to the \(O(1)\) signs. The mass exponent is at most \(b+p+o(1)\). If \(g\le a\) and \(b>0\), (4) gives
\[
 b+p\le a-g-u-\eta+u+g/3+o(1)\le a-\eta+o(1).
\]
For \(g\le a,\ b=0\), \(p\le\eta+a/3+o(1)\le1/4+o(1)\le a-\eta+o(1)\); for \(g\ge a\), \(p\le1/2-g+o(1)\le1/8+o(1)\).

For \(d_0=3\) the sectional volume of the body at the first place is \(O(N^{3y/2-\gamma_0+o(1)})\), since \(V^+\cap\Pi^\perp\) has dimension at least one, giving width \(O(N^{y/2-\gamma_0+o(1)})\) in one unit direction and \(O(N^{y/2+o(1)})\) in the other two. The conjugate volume is \(O(N^{3y/2+o(1)})\). Counting translates of the parallelepiped of three independent body vectors and their \(\sqrt2\)-multiples, as in \(\mathrm{hopf\_index.md}\), gives at most \(N^{3y-\gamma_0-X+o(1)}\) directions.

The projected difference lattice on the section is contained in \(L=P_V\Lambda\cap n^\perp\), of rank two and \(D(L)=N^{y-X}\). Indeed \(P_V\Lambda\) is dual to the saturated \(V\cap\Lambda^\vee\), and \(n\cdot P_V\Lambda=O\); apply (4) of \(\mathrm{hopf\_index.md}\). In the physical real two-plane \(L^+_{\mathbb R}\), differences have length \(O(R_+ e N^u)\); one axis can be chosen orthogonal to the core tangent, of width \(O(R_+e)\) since \(2\eta<a\). Both widths are also \(O(r)\). At the second place both are \(O(R_-)\). Scale \(L^\vee\) by these widths. Its four-dimensional covolume using the first bounds is \(O(N^{2h+u+X-y})\), and using \(r,r\) it is \(O(N^{1-2g+X-y})\). A shortest nonzero form has squared length bounded by a constant times the square root of either covolume, using the respective scalings. Each level fixes a two-plane in the original section: its normal in \(V\cap n^\perp\) is nonzero and perpendicular to \(n\). Norm spacing and E5 give
\[
 2p\le 2h+u+X-y+o(1),\qquad
 2p\le 1-2g+X-y+o(1).                                               \tag{5}
\]
For \(g\le a\), (4) and (5) give the bin mass exponent
\[
 \begin{aligned}
 E&\le p+b+3y-g-X+o(1)
 \le b+g+7u+2h-7p-2\kappa+o(1)\\
 &\le a+2h+5\eta-7p-2\kappa+o(1).
 \end{aligned}
\]
For \(g\ge a\),
\[
 E\le p+3y-a-X+o(1)\le 4-8g-a-7p-2\kappa+o(1)
 \le a+2h-7p-2\kappa+o(1).
\]
As \(8P_0\ge 2h+6\eta-2\kappa\) and \(p>P_0\), both are at most \(a-\eta+P_0+o(1)\). Sum the \(N^{o(1)}\) bins and let \(\varepsilon\downarrow0\) after the uniform limsup. This proves (2).

For (1) take \(\kappa_\delta=(1+32\delta)/11,\ \eta_\delta=3\kappa_\delta/8=3/88+12\delta/11=h+4\delta-\kappa_\delta\). Here \(\eta_\delta<1/8,\ 7\eta_\delta/10-\delta=21/880-13\delta/55>0,\ 7/160-\delta>0\). At \(\kappa\ge\kappa_\delta+\gamma\), (2) gives exponent at most
\[
 a-\delta-\min\{\gamma/4,\ (7/10)\min(\eta_\delta,1/16)-\delta\}+o(1).
\]
Apply this to \(\Lambda=M(P)\) for every fixed \(\gamma>0\); (3) follows from the same estimate for \(\delta=0\). \(\square\)
