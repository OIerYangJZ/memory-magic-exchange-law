[PROVED] Put \(N=2^t,\ R=\sqrt{\sigma_1 n_t},\ R'=\sqrt{\sigma_2 n_t}\asymp R\asymp N^{1/4}\), \(a_0=8/5,\ e=N^{-2/5}\asymp R^{-a_0}\). Write \(\mathcal O\) for the Clifford order, \(\mathcal O^*=\{n:\langle n,\mathcal O\rangle\subset\mathfrak o\}\), \(h(v)=|v|\,|v^\bullet|\), also for wedges. For \(\pi(q)=qk\bar q/|q|^2\), let \(\mathscr S_x\) be the signed parity-ball lifts satisfying \(|\pi(q)-x|\le e\), and \(\mathscr W_x=R\mathscr S_x\) the first-place numerators. D0.3 gives \(w\in\mathcal O\), \(w\cdot w=n_t\), both radii as above and \(2w\in\mathfrak o^4\). Multiplication by \(c_j=(\sqrt2)^{(t-j)/2}\) raises a numerator of minimal depth \(j\equiv t\bmod2\) to norm \(n_t\). The fixed first radius recovers each signed lift uniquely.

[PROVED] Write \(U_t=2^{O(t/\log(t+2))}=N^{o(1)}\). For \(P\) a real affine two-plane, split \(P\cap\mathscr W_x\) by minimal depth \(j\). At depth \(j\), multiplication by \(c_j^{-1}\) gives points of \(X_j\) in \(\sigma_1(c_j)^{-1}P\), with both shell radii \(\asymp2^{j/4}\). The normalized tube width \(O(2^{-2t/5})\) fits inside \(O(2^{-2j/5})\). Three distinct points span the plane since a line meets the sphere in at most two points. Thus E5 applies to a spanned plane at that exact depth, and the remaining cases cost at most two. Consequently
\[
 \#(P\cap\mathscr W_x)\ll
 \sum_{\substack{0\le j\le t\\j\equiv t\ (2)}} (2+2^{O(j/\log(j+2))})\le U_t
\]
with a uniform implied exponent. This also follows from the D0.3 fixed-norm form of E5. For a plane in slice coordinates, its inverse affine image in the doubled shell followed by division by two gives the required plane in the original shell.

[PROVED] In any translate of a rectangle of side lengths \(A,B\) in the two real embeddings there are at most \(1+AB\) elements of \(\mathfrak o\). For two distinct elements the conjugate difference has modulus \(\le B\), so the first difference has modulus \(\ge B^{-1}\) by the nonzero integral norm. This proves the translated version of H3. A nonzero integral coordinate proves \(h(v)\ge1\) for integral vectors and wedges. Multiplication by a unit \((1+\sqrt2)^m\) with \(m\) nearest to the logarithmic balancing value makes both lengths \(\asymp\sqrt{h(v)}\) because its absolute embeddings are reciprocal. Rounding both rational coefficients of a field quotient leaves \(u+v\sqrt2\) with \(|u|,|v|\le1/2,\ |u^2-2v^2|\le1/2\). Thus the ring is norm Euclidean and primitive vectors extend to a basis by elementary gcd operations.

[PROVED] Let \(M\) be an integral module free of rank \(d\), embedded at both places, and \(T=(T_1,T_2)\) separate real isomorphisms on its two spans. Put \(\Lambda=T(M)\), using the Minkowski embedding, and let \(\lambda_i\) be its successive minima for \(K\)-independence in the Euclidean ball. Equivalently choose shortest vectors \(v_i\) outside successive \(K\)-spans. If \(m_i\) are real successive minima, then
\[
 \lambda_i\le m_{2i-1}\le m_{2i}\le\sqrt2\,\lambda_i.
\]
Indeed a \(K\)-space of dimension \(i-1\) has Minkowski real span of dimension \(2i-2\), and \(i\) independent vectors with their \(\sqrt2\)-multiples are real independent in the two embeddings. For the latter assertion each embedding of their basis matrix has rank \(i\), and \(\left(\begin{smallmatrix}1&\sqrt2\\1&-\sqrt2\end{smallmatrix}\right)\) is invertible. Discreteness gives attainment. Independent real minimum vectors give \(\operatorname{covol}\Lambda\le\prod m_i\) by their determinant. In orthonormal coordinates along their flag divide coordinate \(i\) by \(m_i\). A lattice vector with last nonzero coordinate \(i\) has original length \(\ge m_i\), so the new length is \(\ge1\). The radius-\(1/2\) ball injects up to boundary into the new torus, giving \(\prod m_i\ll_d\operatorname{covol}\Lambda\). Hence
\[
 \prod_{i=1}^d\lambda_i^2\asymp_d\operatorname{covol}\Lambda .
 \tag{L}
\]
Norm equivalence gives (L) also for the cube minima, using vectors chosen at the cube minima.

[PROVED] Let \(V=(v_1,\ldots,v_d)\) denote the chosen minimum vectors in \(M\), \(D_j=|\det(T_j\sigma_j V)|\) in orthonormal coordinates of the spans. Then \(D_j\ll_d\prod\lambda_i\), and
\[
 [M:\textstyle\sum_i\mathfrak o v_i]
 =(\sqrt8)^dD_1D_2/\operatorname{covol}\Lambda\in\mathbb Z_{\ge1}.
\]
By (L) the index is bounded and \(D_j\asymp_d\prod\lambda_i\) individually. The factorial of a uniform integer upper bound for the index gives \(d_0>0\) annihilating the quotient. If \(m=\sum_i c_i v_i\in M,\ \|Tm\|\ll1\), Cramer's rule replacing the \(i\)-th transformed column gives
\[
 d_0c_i\in\mathfrak o,\qquad
 |\sigma_jc_i|\ll_d\frac{\prod_{k\ne i}\lambda_k}{D_j}\ll_d\lambda_i^{-1}.
 \tag{L'}
\]
The constants may include the fixed bound on \(\|Tm\|\).

[PROVED] For a finite subset \(Z\) of a first-place hyperplane section of radius \(r>0\) suppose its differences from \(w_0\in Z\) have length \(\ll L\) and lie within \(O(S)\) of a line through zero, \(S\le L\). In the three-dimensional hyperplane the component along the unit section radius at \(w_0\) equals \(-|w-w_0|^2/(2r)\). Each pair of differences, including their orthogonal projections, has exterior area \(O(LS)\). Thus their maximum triple determinant \(V_*\) satisfies
\[
 V_*\ll LS\min(S,L^2/r).
 \tag{V}
\]
For the \(LS^2\) term expand along the line direction, and for the \(L^3S/r\) term expand along the section radius using the two tangent-plane projected columns. If \(V_*>0\), differences lie in the parallelepiped on a maximizing triple with coefficients in \([-1,1]\) by column replacement. Hence \(\operatorname{vol}_3(\operatorname{conv}Z)\le8V_*\). If \(V_*=0\), E5 applies. For a tube arc of length \(\ll L/R\) and transverse width \(\ll S\), with \(S\le L\), \(L^2/R\ll S\), the line condition follows from the core tangent approximation with error \(O(S+L^2/R)\) (the full transverse disc has radius \(O(Re)\) in the coarse packets). The coarse F3(a) cell application has \(L=o(r)\). The radial-coordinate identity holds for every \(r>0\). For an isotropic diameter \(D\) the bounds \(O(D^4/r)\) and \(O(r^3)\) follow by tangent-plane expansion and the section diameter.

[PROVED] For a fixed-norm subset \(Z\) spanning a hyperplane, \(n\) primitive in \(\mathcal O^*\) and \(\langle n,w\rangle=m_H\in\mathfrak o\), the F2 bound is
\[
 |Z|\ll U_t\{1+R'(\operatorname{vol}_3(\operatorname{conv}Z)/h(n))^{1/3}\}.
 \tag{F}
\]
The same inequality for doubled integral points \(z=2w\) and \(n\) primitive in \(\mathfrak o^4\) follows directly. Put \(P=P_{n^\perp}\). Its projected module has rank three and covolume \((\sqrt8)^3/h(n)\), since the kernel \(\mathfrak o n\) has covolume \(\sqrt8 h(n)\) and covolumes multiply under orthogonal projection of a lattice with a basis extending the kernel. On the first span use pairings against the maximal triple of determinant \(V_*\), and on the conjugate span multiply by the conjugate radius \(2R'\). By (L) a nonzero projected form \(u\) has transformed length \(\lambda\) with \(\lambda^2\ll(V_*(R')^3/h(n))^{1/3}\). For \(d=z-z_0\), \(\langle u,d\rangle\in\mathfrak o\) by lifting \(u\) through \(P\). The first values are \(O(\lambda)\) by the parallelepiped, the conjugates \(O(\lambda)\) by the radius. H3 gives \(O(1+\lambda^2)\) values. Each fibre in the hyperplane lies in a two-plane since \(u\ne0\) is orthogonal to \(n\). Division by two gives the E5 bound there. Since \(2\mathfrak o^4\subset\mathcal O^*\subset\mathfrak o^4\), the two primitive normal heights differ by a bounded factor. Rescaling the volume by \(2^3\) gives (F) for the original subsets. A maximal tetrahedron lies in the hull and has volume \(V_*/6\).

[PROVED] Let \(V\) be a \(K\)-plane, let \(H_V=h(s_1\wedge s_2)\) for a basis of \(V\cap\mathfrak o^4\), and suppose \(n\in V\) is primitive in \(\mathcal O^*\). The saturated module has a basis extendible in \(\mathfrak o^4\), by gcd elimination. In the dual completed basis the last two vectors span \(V^\perp\cap\mathfrak o^4\) with wedge equal up to a unit to \(\star(s_1\wedge s_2)\). Thus both saturated covolumes are \(8H_V\). Bounded-index changes to \(\mathcal O,\mathcal O^*\) cost absolute factors. Hence \(\Gamma=P_V\mathcal O\) has covolume \(\asymp H_V^{-1}\). The image of pairing with \(n\) is an ideal \((a)\). Then \(n/a\in\mathcal O^*\), so primitivity forces \((a)=\mathfrak o\). The orthogonal projection of \(\Gamma\) onto \(Kn\) therefore has covolume \(\sqrt8/h(n)\). Its kernel is \(\mathfrak o\kappa=\Gamma\cap n^\perp\) with covolume \(\sqrt8 h(\kappa)\), hence \(h(\kappa)\asymp h(n)/H_V\). For any subset in \(\langle n,w\rangle=m_H\) of first diameter \(D\), the projected values lie on one translate of this line, and the coefficient interval lengths have product \(O(DR'H_V/h(n))\). H3 and E5 on the fibres of \(P_V\) give the subset form of G3(b),
\[
 |Z|\ll U_t(1+DR'H_V/h(n)).
 \tag{G}
\]
Thus the projected-line estimate requires only \(Z\subset\{\langle n,w\rangle=m_H\}\) and the two diameter bounds.

[PROVED] Write \(\Pi=g_0\operatorname{span}_{\mathbb R}(1,k)\), \(x=\pi(g_0)\), \(r/R=R^{-g}\), \(\gamma=\min(g,a_0)\), \(g>0\). Choose the sign of \(\nu=n/|n|\) so the section offset is nonnegative. For a point \(q=w/R\) on the section,
\[
 |\nu-q|^2=2(1-\sqrt{1-(r/R)^2})\le2(r/R)^2,\qquad
 |P_{\Pi^\perp}\nu|\le e/2+\sqrt2\,r/R .
\]
The F5 body inclusion follows, with balanced representatives, height upper endpoint \(h\) and transverse factor \(\psi\gg R^{-\gamma}\):
\[
 |P_\Pi n_1|\le C\sqrt h,\quad |P_{\Pi^\perp}n_1|\le C\psi\sqrt h,\quad |n_2|\le C\sqrt h .
\]
Only this inclusion is needed. Right multiplication by \(k\) is orthogonal, preserves both first-plane projections and both lattices \(\mathfrak o^4,\mathcal O^*\) (for the latter \(\langle nk,w\rangle=\langle n,-wk\rangle\)). Its square is \(-I\), and \(X^2+1\) is irreducible over \(K\). Thus the \(K\)-span of the body's lattice points has dimension \(d=0,2,4\).

[PROVED] In a nonzero body span pick \(d\) independent body vectors and their \(\sqrt2\)-multiples. Their parallelepiped lies in a fixed dilate of the body. Within each coset of the generated real sublattice \(\Lambda_0\), translates by the body points have disjoint interiors in that dilate enlarged once more. Multiplying by the index gives the count \(\ll_d\operatorname{vol}_{2d}(\mathrm{body}\cap\mathrm{span})/\operatorname{covol}(\Lambda_{\rm sat})\). A full independent tuple also gives a lower bound by a positive constant for this ratio. In rank four the count is \(\ll h^4\psi^2\), in rank two \(\ll h^2/H_V\), with either lattice and absolute constants. In rank two, for a section normal in the body, \(V_1=n\operatorname{span}_{\mathbb R}(1,k)\). Every unit vector therein has the same Hopf image. Put \(b=\pm\operatorname{Im}(s_2\bar s_1)\in\mathfrak o^3\), choosing sign towards that image. In each embedding \(|b|^2=|s_1|^2|s_2|^2-\langle s_1,s_2\rangle^2\). The two principal angles coincide by right circle rotation, and D0.2, or the chord identity, gives
\[
 h(b)=H_V,\qquad
 D_x(e)\le H_V\big(e+|\pi(n/|n|)-x|\big)
 =H_V(e+2|P_{\Pi^\perp}\nu|)\ll H_V R^{-\gamma}.
 \tag{H}
\]
