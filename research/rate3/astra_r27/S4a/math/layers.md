[PROVED] Let \(K=\mathbb Q(\sqrt2)\), \(\mathfrak o=\mathbb Z[\sqrt2]\), \(N=2^t\), \(e=N^{-2/5}\), \(R=\sqrt{\sigma_1(n_t)}\asymp N^{1/4}\), \(a=8/5\). Write \(\mathscr S_x\) for the signed lifts of D0.3, \(\Pi=g_0\operatorname{span}_{\mathbb R}(1,k)\) for their core plane, \(\pi(g_0)=x\), and \(a_F\) for their occupancies in the critical phase intervals of 26Y. In a box of 26Y of affine rank three put
\[
 r=R^{1-g},\quad h(n)=|n|\,|n^\bullet|=R^y,\quad b_B=R^\tau,\quad
 \gamma=\min(g,a),\quad d=\dim_K\operatorname{span}_K(\mathcal K\cap\mathcal O^*).
\]
Here \(r\) is the section radius, \(n\) its primitive normal and \(\mathcal K\) the balanced F5 body at \((y,\gamma)\). For \(d=2\) write \(H_V=R^X\) for the saturated height of its plane. Take limiting exponents along layers of width \(o(1)\) as in 26Y. For \(\tau>0\), equality in the fourth-moment layer bound with the F4 crossing depth retained is possible in the exponent inequalities precisely on
\[
 d=2,\qquad g=a,\qquad
 0<\tau\le \tfrac25,\qquad y=\tfrac65-3\tau,\qquad X=\tfrac45-2\tau.
 \tag{1}
\]
On \(D_x(e)>N^{-21/100}\) one necessarily has \(\tau\le1/50\) in (1). Equality requires \(R^{a-4\tau+o(1)}\) distinct normal directions, \(R^{o(1)}\) boxes per direction, and \(R^{\tau+o(1)}\) points per box. The \(\tau=0\) bound also allows one point per critical phase cell.

*Proof.* For \(v_0=(\log R)^{-1/2}\) the normalized angular and transverse widths of the boxes are \(\asymp R^{-a-v_0}\) and \(\asymp R^{-a-2v_0}\). Each \(F\) has \(O(R^{5v_0})\) boxes. The determinant norm in E1 is \(O(R^{8-3(a+v_0)-2(a+2v_0)})=O(R^{-7v_0})\), so the affine dimension is at most three. Dimensions at most two cost \(R^{o(1)}\) points by E5. For \(g\ge2\) the two coordinate widths are \(O(R^{-1}),O(R)\), giving \(O(1)\) points by H3. For \(\tau>0\), the tetrahedron volume bounds \(O(R^{4(1-a)}/r)\) for \(g\le a\) and \(O(r^3)\) for \(g\ge a\), with F2, give
\[
 \tau\le u,\qquad 3u=
 \begin{cases}g-2/5-y,&g\le a,\\6-3g-y,&g\ge a.\end{cases}
\]
Write \(W\) for the upper exponent of the boxes per normal. For \(g\le a\), F4 gives, with \(k_0=(a-g)/2\),
\[
 W=\max_{0\le w\le k_0}\bigl(w+[y+2-2g-2w]_+\bigr)
 =\max(k_0,a-g-3u).
\]
For \(g\ge a\), \(W=0\). The normal-count exponents are \(2y-X\) and \(4y-2\gamma\) in ranks two and four. Both are nonnegative in their respective ranks: a full set of independent vectors and their \(\sqrt2\)-multiples in the body generates a lattice with covolume at most a constant times its sectional volume. The sectional volumes are \(\ll R^{2y+o(1)}\) and \(\ll R^{4y-2\gamma+o(1)}\), and the saturated covolumes are \(\asymp R^X\) and \(\asymp1\), respectively. The same fundamental parallelepiped argument bounds the counts by these volume ratios. The endomorphism \(q\mapsto qk\) makes \(d\) even.

In rank four the layer exponent for \(4\le p\le12\) is at most \(g-(12-p)u\) for \(g\le a\) and \(a-12(g-a)-(12-p)u\) for \(g\ge a\). In rank two G3(b) gives \(\tau\le 2-\max(a,g)+X-y\). Consequently, for \(p\ge4\), the exponent \(E_p=2y-X+W+p\tau\) satisfies
\[
 E_p\le a+(p-4)\tau-3(u-\tau)-
 \begin{cases}
 \min((a-g)/2,3u),&g\le a,\\
 4(g-a),&g\ge a .
 \end{cases}
 \tag{2}
\]
Replacing \(W\) by \(a-g\) for \(g\le a\) as in the fourth-moment table allows \(u=\tau,\ y=g-2/5-3\tau,\ X=g-4/5-2\tau\) whenever \(X\ge0\). With the F4 value of \(W\), equality in (2) at \(p=4\) and exponent \(a\) forces \(g=a,\ u=\tau\) and equality in G3(b), giving (1). Conversely (1) gives \(u=\tau,\ W=0,\ 2y-X=a-4\tau\). The balanced body has first-place radii \(R^{y/2+o(1)}\) in \(\Pi\), \(R^{y/2-\gamma+o(1)}\) in \(\Pi^\perp\), and second-place radius \(R^{y/2+o(1)}\). Its section normals are within angle \(O(R^{-\gamma+o(1)})\) of \(\Pi\). In rank two the equal principal angles of the Hopf planes and the saturated wedge identity of D0.2 give \(D_x(e)\ll R^{X-\gamma+o(1)}\). Thus \(X\ge a-21/25=19/25\) on (1) for the indicated centres. For \(\tau=0\) the count of boxes is \(\ll R^{a+o(1)}\), and one point per \(F\) attains this exponent as an occupancy array. \(\square\)

[PROVED] For each \(19/25<X<4/5\), the normal plane and body on (1) can have \(D_x(e)>N^{-21/100}\) in the actual lattice.

*Proof.* Choose an even integer \(m\asymp R^{X/4}\), \(v=m+i\), \(V=Kv+Kvk\), \(\Pi=V_1\), and \(x=\pi(v)\). In the standard coordinate lattice \(v,vk\) have a unit two-row minor, so \(H_V=(1+m^2)^2\). The vector \(b=vk\bar v=(0,-2m,m^2-1)\) is primitive in \(\mathbb Z^3\). For \(c\in\mathfrak o^3\) nonparallel to \(b\), the nonzero integral wedge gives \(1\le H(c\times b)\le H(c)H_V d_x(c)\). For \(0\ne c\parallel b\), the integer coordinates of \(b\) generate \(\mathbb Z\), whence \(c\in\mathfrak o b\) and \(H(c)\ge H_V\). Hence
\[
 D_x(e)\ge\min(eH_V,H_V^{-1})\asymp R^{-\max(a-X,X)},\qquad
 \max(a-X,X)<21/25 .
\]
At \(g=a,\ y=3X/2\), a fixed integral multiple of each of \(v,vk\) belongs to \(\mathcal O^*\cap\mathcal K\). The plane \(V^\perp\) has two integral independent annihilating vectors of length \(O(m)\) in both embeddings, obtained from the coordinate relations of \(v,vk\). For \(n\in\mathcal K\cap\mathcal O^*\) the absolute norm of either pairing is \(\ll m^2 R^{y-a+o(1)}=R^{2X-a+o(1)}=o(1)\). Their denominators are bounded, so they vanish. Thus \(d=2\). \(\square\)

[PROVED] Let \(x\in\mathcal R_t=\{x:D_x(e)>N^{-21/100}\}\). For any set of \(b\) actual lifts in one box of 26Y the number of ordered pairs in that set counted by \(P_t(x)\) is at least
\[
 b^2-O\bigl(b N^{o(1)}\bigr).
\]
The distance inequality defining these pairs also permits the array \(a_F=1\) on every \(F\), with all distinct within-interval pairs retained, as an array of phases and conjugate positions in \(S^3\).

*Proof.* Each box lies in one \(F\subset I_i\), and D0.3 bounds omitted partners per lift by \(N^{o(1)}\). Thus for \(b=R^{\tau+o(1)}\), \(\tau>0\), the retained proportion is \(1-o(1)\). For the array use phase midpoints in each \(I_i\), and assign the \(\ell=\lceil |I_i|/e\rceil\) conjugate positions at equal spacings on a unit great circle. Then
\[
 \min_{j\ne j'} |q'_j-q'_{j'}|\gg\ell^{-1}\asymp N^{-1/15}
 \gg c_0N^{-41/600}\ge c_0N^{-67/200}B(q_j,q_{j'})^{-2/3}.
\]
The last bound uses \(B\ge e\). \(\square\)
