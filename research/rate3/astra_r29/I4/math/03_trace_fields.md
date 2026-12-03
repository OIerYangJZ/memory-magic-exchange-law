[PROVED] Let \(S=2^m,\ m\ge1,\ r>0\). For \(b\in\mathcal W_{2m}\), write \(T(b)=\operatorname{trd}(w)\) up to sign, \(\operatorname{nrd}(w)=\pi^{2m}\). Uniformly in the midpoint \(P_m\), the axis \(v\), and \(T\in A\), for some absolute \(c_0>0\),
\[
 Sr^3<c_0\quad\Longrightarrow\quad
 \#\{b:P_m\in[o,bo],\ |bv-v|\le r,\ T(b)=\pm T\}
 \le S^{o(1)} .                                                    \tag{7}
\]
The quantifier on \(b\) in (7) is \(b\in\mathcal W_{2m}\).

*Proof.* Write \(b=d u\), \(d o=P_m,\ u\in\mathcal W_m\), with numerator \(D\) for \(d\), numerator \(U'\) for \(u\), both of norm \(n_m\). Choose the signs so that \(\operatorname{Re}(b)\) in unit quaternion coordinates is fixed by \(T\). The lengths of the imaginary vectors \(B\) of these unit lifts are equal. Since \(2|B\times v|=|bv-v|\), separating by the sign of \(B\cdot v\) puts the lifts in two sets of diameter \(O(r)\): for either sign \(\min_\pm|B\mp |B|v|\le\sqrt2 |B\times v|\).

The product numerator \(D U'\) differs from the depth-\(2m\) numerator by the fixed factor \(n_m/\pi^m\), up to sign. Thus within each set the doubled suffix numerators lie on an affine hyperplane with normal \(\overline D\), where the bar is quaternion conjugation. The primitive \(A^4\)-normal \(n\) has \(|n^+|\,|n^-|\asymp S^{1/2}\): \(2\bar D\) has no common odd prime divisor of its coordinates by its norm; common divisibility by \(\pi^3\) would give \(D\in\pi\mathcal O\), contrary to the elementary divisors \((0,m)\).

Three independent differences of doubled suffix numerators have Hodge dual \(\gamma n\in A^4\), \(0\ne\gamma\in A\) by primitivity. Its product of lengths is at least \(\gg S^{1/2}\); on the other hand it is
\[
 \ll (\sqrt{n_m^+}\,r)^3(\sqrt{n_m^-})^3=S^{3/2}r^3 .
\]
For the specified \(c_0\) this is impossible. Each set has affine rank at most two; apply E5. \(\square\)

[PROVED] For a positive-depth unit-trace stratum in (1), put
\[
 T=T(b'),\quad v_P(T)=0,\quad
 \Delta=4\pi^{2m}-T^2,\quad F=K(\sqrt{-\Delta}),\quad
 \mathfrak d=\prod_{v_{\mathfrak l}(\Delta)\ {\rm odd}}\mathfrak l .
\]
Here unit trace means a \(P\)-adic unit. Write \(\bar\alpha\) for conjugation over \(K\) in \(F\). Put
\[
 \mathcal U_F=\{\alpha\in\mathcal O_F[1/2]^\times:\alpha\bar\alpha=1\},\quad
 l(F)=\min\{l\ge1:\exists\alpha\in\mathcal U_F,                 |v_{\mathfrak P}(\alpha)|=l\}\quad (\mathfrak P\mid P),
\]
with minimum of the empty set \(+\infty\); valuations are normalized by \(v_{\mathfrak P}(\pi)=1\) at the split prime. For these strata \(P\) splits in \(F\) and \(l(F)\mid m\). For \(m\le t,\ r=D_0 2^{-3t/8},\ Y\ge1,\ L\ge0\), and any prescribed set \(\mathcal T\) of unsigned traces,
\[
\begin{split}
 &\#\{b'\in\mathcal W_{2m}:P_m\in[o,b'o],\ |b'v_k-v_k|\le r, v_P(T)=0,\\
 &\hspace{35mm}
 T\in\mathcal T\ \lor\ \mathrm N\mathfrak d\le Y\ \lor\ l(F)\le L\}
 \ll 2^{o_{D_0}(t)}\bigl(\#\mathcal T+Y+2^L\bigr).
\end{split}\tag{8}
\]
In particular \(m/l(F)\ge3\) contributes \(\le 2^{t/3+o(t)}\).

*Proof.* The two embeddings of \(\Delta\) are positive by the norm equation, since equality at either would force a scalar word. The roots of \(Z^2-TZ+\pi^{2m}\) modulo \(P\) are distinct; each lifts in the completion by solving one linear congruence per digit with unit derivative. Their valuations are \(0,2m\). Thus \(F\) is imaginary at both real places and split at \(P\). Dividing the roots by \(\pi^m\) gives conjugate reciprocal eigenvalues in \(\mathcal U_F\) of valuations \(\pm m\) at \(\mathfrak P\). The valuation image of this group is a subgroup of \(\mathbb Z\), hence \(l(F)\mid m\).

For fixed \(F,m\), orient each eigenvalue to have valuation \(+m\) at the same prime. The ratio of any two such eigenvalues and its inverse are integral away from \(P\), and have valuation zero at both primes above \(P\). Their relative trace belongs to \(A[1/2]\) and is \(P\)-integral, so it belongs to \(A\). Both real embeddings of the relative trace are bounded by two, since the complex absolute values of the ratios are one. There are \(O(1)\) such traces by norm spacing, and at most two ratios per trace. Thus one field gives \(O(1)\) possible \(T\) up to sign for the given \(m\).

The ideal \(\mathfrak d\) determines the square class of \(\Delta\) up to a unit, since \(A\) is principal. There are \(O(1)\) unit classes modulo squares: multiplication by an even power of \(1+\pi\) places the absolute values of both embeddings of a unit in a fixed compact interval bounded away from zero. Each ideal of norm \(\le Y\) has a generator with both embeddings \(\ll\sqrt Y\) by the same balancing, hence there are \(O(1+Y)\) such ideals. This bounds the number of fields for the second condition. For the third, choose \(\alpha\in\mathcal U_F\) of valuation \(l=l(F)\). Then \(A\ni\pi^l(\alpha+\alpha^{-1})\) has both embeddings of absolute value \(\le2(\sqrt2)^l\), so there are \(O(2^l)\) possibilities. The trace specifies the quadratic field because \(\alpha\notin K\) by its nonzero valuation and relative norm one. Sum over \(l\le L\). Apply (7), using \(2^m r^3\le D_0^3 2^{-t/8}\). \(\square\)

[PROVED] Uniformly in \(p,s\),
\[
 \#\{b\in B_s(p):\exists\gamma\in\Gamma,\ e\in\mathbb Z,\ e\ge2,\ b=\gamma^e\}
 \ll (s+1)^2 .                                                     \tag{12}
\]

*Proof.* For fixed \(k<s\) apply (1) and conjugate the root as well. The unit trace gives \((b'o\mid b'^{-1}o)_o=0\). The translates of \([o,b'o]\) under all powers of \(b'\) form a line \(L\) without backtracking. For every vertex \(y\), projection to the line gives \(d(y,b'y)=2m+2d(y,L)\), so the root of \(b'\) preserves \(L\). It acts there by translation of length \(2m/e\) in the forward direction. In particular \(2\le e\le2m\), and the root sends \(o\) to the known ancestor of \(P_m\) at depth \(2m/e\). For fixed \(k,e\) there are at most \(24\) choices. Sum and include the at most \(24\) words for \(k=s\). \(\square\)

[PROVED] For \(b'\) in (1) with \(m>0\), put \(W=w'\), \(T=\operatorname{trd} W\), \(R_0=\pi^m\). For a sign \(\pm\), define
\[
 g_\pm=[W\pm R_0],\qquad
 C_\pm\in K^\times(W\pm R_0)\cap\mathcal O\quad
 (C_\pm\text{ primitive in }\mathcal O),\qquad
 M_\pm=2^{-m}|\mathrm N_{K/\mathbb Q}\operatorname{nrd} C_\pm|,\qquad
 \rho_\pm=|\operatorname{Re} C_\pm^+|/|C_\pm^+|.
\]
Changing the sign of \(W\) interchanges the two branches. For either branch, \(M_\pm\) is an odd positive integer, and \(M_+M_-=|\mathrm N_{K/\mathbb Q}\Delta|/G(b')^2\). Uniformly in \(P_m,v_k, X\ge1,\ 0<q\le1\),
\[
 \#\{b'\text{ in the unit-trace midpoint sector}: |b'v_k-v_k|\le r,\ M_\pm\le X,\ \rho_\pm\ge q\}
 \ll X(1+Xr/q)^2 .                                                \tag{18}
\]
In particular at \(r=D_0 N^{-3/8}\) the part with
\(M_\pm\le N^{3/8-\delta}\rho_\pm^{2/3}\) for at least one sign costs \(N^{3/8-\delta+o(1)}\).

*Proof.* The quadratic identity gives
\[
 (W\pm R_0)^2=(T\pm2R_0)W,\qquad
 \operatorname{nrd}(W\pm R_0)=R_0(2R_0\pm T).
\]
At \(P\) the matrix is primitive with determinant valuation \(m\). Primitivity of \(C_\pm\) is obtained by dividing by the coordinate gcd in an \(A\)-basis of \(\mathcal O\), a \(P\)-unit here. Thus \(g_\pm^2=b'\), \(d(o,g_\pm o)=m\), and \(d(o,g_\pm^2o)=2m\) forces \(g_\pm o=P_m\). Take a fixed prefix numerator \(D_m\) with \([D_m]o=P_m\) and norm \(n_m\). Then
\[
 U_\pm=D_m^{-1} C_\pm\in\mathcal O,\qquad
 |U_\pm^+|\,|U_\pm^-|=\sqrt{M_\pm}.
\]
Indeed \(D_m\) is a unit in the order at every odd prime. At \(P\) the quotient fixes the root lattice up to homothety and its determinant is a unit, so it preserves that lattice. Integrality in the global order follows coordinatewise in its \(A\)-basis. The product-of-lengths identity uses \(\mathrm N n_m=2^m\). At an odd prime the coordinate content of \(W\pm R_0\) is the gcd of \(T\pm2R_0\) and the three entries of \(2\operatorname{Im}W\). The two scalar factors are coprime away from \(P\), and their product up to sign is \(\Delta=(2\operatorname{Im}W)\cdot(2\operatorname{Im}W)\). Hence each odd prime power in the imaginary content occurs in full in exactly one of the two contents. Their product has ideal norm \(G(b')\). Dividing the two raw norms by the squares of the contents gives the identity for \(M_+M_-\).

For distinct projective points represented by \(U,V\) with \(M\le X\), a nonzero minor of \(U\wedge V\) lies in \(\tfrac14 A\). Its nonzero field norm gives
\[
 |\widehat U^+\wedge\widehat V^+|\gg (|U^+|\,|U^-|\,|V^+|\,|V^-|)^{-1}
 \ge X^{-1},\qquad \widehat U^+=U^+/|U^+|.
\]
For a fixed branch, the root determines \(b'\) by squaring. The chordal displacement identity for a rotation and its square gives \(|g_\pm v_k-v_k|=|b'v_k-v_k|/(2\rho_\pm)\). Hence the projective points \([U_\pm]\) belong to one translated great-circle tube of radius \(O(r/q)\). A tube of width \(y\le1\) in projective \(S^3\) is covered by \(O(X(1+Xy)^2)\) balls of radius \(1/X\): for \(y\le1/2\) use the core angle and the two perpendicular components in a disk of radius \(O(y)\), with bounded chart derivatives; at larger widths cover the full sphere by \(O(X^3)\) such balls. Each ball contains \(O(1)\) of the separated points by three-dimensional packing. This proves (18).

For \(q\le\rho_\pm\le2q\) take \(X=N^{3/8-\delta}(2q)^{2/3}\), omitting \(X<1\). Then \(X+X^3r^2/q^2\ll_{D_0}N^{3/8-\delta}\); only \(O(t)\) dyadic intervals have \(X\ge1\). \(\square\)
