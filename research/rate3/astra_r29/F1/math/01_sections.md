[PROVED] Let \(K=\mathbb Q(\sqrt2)\), \(A=\mathbb Z[\sqrt2]\), \(\sigma_1,\sigma_2:K\hookrightarrow\mathbb R\), and let \(\mathcal O,\mathcal O^*\) be the order and its \(A\)-dual of Appendix E. Put
\[
 n_t=\begin{cases}2^{t/2}&2\mid t,\\
 (2+\sqrt2)2^{(t-1)/2}&2\nmid t,\end{cases}\qquad
 R=\sqrt{\sigma_1 n_t}\asymp\sqrt{\sigma_2 n_t}\asymp 2^{t/4},\qquad
 \mathcal S_t=\{w\in\mathcal O:w\cdot w=n_t\},\qquad h(v)=|\sigma_1v|\,|\sigma_2v|.
\]
Let \(V=m^\perp\subset K^4\) with \(m\in A^4\) primitive, \(n\in V\cap\mathcal O^*\) primitive in \(\mathcal O^*\), and \(E\subset\{w\in\mathcal S_t:n\cdot w=b\}\).
If the first-place orthogonal projections \(P_V E\) lie in a rectangle of sides \(O(L),O(S)\) in their affine two-plane, then
\[
 |E|\ \ll\ R^{o(1)}\left(1+\left(L S R^2\frac{h(m)}{h(n)}\right)^{1/2}\right).
 \tag{1}
\]

*Proof.* In \(V\cap n^\perp\) put \(M=P_V(\mathcal O)\cap n^\perp\), \(M^\vee=\{\ell:\ell\cdot M\subset A\}\). By the projected lattice identity in G3(a),
\[
 \operatorname{covol}M\asymp h(n)/h(m).
\]
In the two-place Euclidean pairing the \(\mathbb Z\)-dual of \(M\) is \((2\sqrt2)^{-1}M^\vee\), since the trace dual of \(A\) is \((2\sqrt2)^{-1}A\). Thus \(\operatorname{covol}M^\vee=8^2/\operatorname{covol}M\).
Take the symmetric body with first-place half-widths \(Y/L,Y/S\) in the rectangle axes and second-place radius \(1/R\), where \(Y=C(LSR^2/\operatorname{covol}M)^{1/2}\). For large absolute \(C\) its half-dilate has volume \(>\operatorname{covol}M^\vee\). Integration over a fundamental domain gives two distinct points of that half-dilate congruent modulo \(M^\vee\). Their difference is a nonzero \(\ell\in M^\vee\) in the body.
For \(w_0\in E\),
\[
 \ell\cdot(w-w_0)=\ell\cdot P_V(w-w_0)\in A,\qquad
 |\sigma_1(\ell\cdot(w-w_0))|\ll Y,\qquad
 |\sigma_2(\ell\cdot(w-w_0))|\ll1 .
\]
By (H3) there are \(O(1+Y)\) values. Since \(0\ne\ell\perp n\), each value fixes an affine two-plane together with \(n\cdot w=b\). By E5 each fibre costs \(R^{o(1)}\) (at most two points if it does not span the plane). This gives (1). \(\square\)

[PROVED] Put \(a=8/5,\ e=R^{-a}\). For every real two-plane \(\Pi\subset\mathbb R^4\), with an orthonormal basis, put
\[
 q=\sigma_1w/R,\qquad \theta(w)=\arg P_\Pi q,\qquad
 \mathscr X=\{w\in\mathcal S_t:|P_{\Pi^\perp}q|\le C_0 e\}.
\]
Fix \(C_0>0,\ 0\le\xi\le1/5\) and \(M(R)=R^{o(1)}\). Partition the phase circle into intervals \(J\) of lengths \(\asymp R^{-a+\xi}\) with fixed comparison constants. In each \(J\) take at most \(M(R)\) sets \(E\subset\mathscr X\cap\{\theta\in J\}\), each contained at the first place in one real affine hyperplane. Uniformly in \(\Pi\), the intervals and the sets, for \(1\le k\le4\),
\[
 \sum_J\sum_{E\ {\rm in}\ J}|E|^k
 \le R^{a-\xi+3k\xi/4+o(1)} .
 \tag{2}
\]

*Proof.* It suffices by Hölder to prove (2) for \(k=4\), since the number of sets is \(\le R^{a-\xi+o(1)}\). Sets of size at most \(R^{3\xi/4+o(1)}\) contribute at most \(R^{a+2\xi+o(1)}\). By E5 every larger set spans its hyperplane. Its differences over \(K\) give an equation \(n\cdot w=b\), \(n\) primitive in \(\mathcal O^*,\ b\in A\). At the first place orient the unit normal \(\nu\) so that \(\nu\cdot q=c\ge0\). Write
\[
 r=R\sqrt{1-c^2}=R^{1-g},\qquad h(n)=R^y .
\]
A zero-radius section has at most one point. For \(g\ge2\), differences of doubled numerator coordinates have widths \(O(R^{-1}),O(R)\) at the two places, hence \(O(1)\) values by (H3). Otherwise \(0\le g\le2,\ 0\le y\le6+o(1)\). Indeed (H2) gives the lower height bound, and twice the Hodge dual of three independent doubled differences belongs to \(A n\) and has height \(O(R^6)\).

For a subset of phase span \(O(R^{-a+u})\), \(0\le u\le\xi\), put \(L=R^{1-a+u},\ S=R^{1-a}\). Its first-place points are within \(O(S)\) of a tangent segment of length \(O(L)\), since \(L^2/R\ll S\). In the section hyperplane the component of \(d=\sigma_1(w-w_0)\) along the radial unit vector of the section at \(w_0\) equals \(-|d|^2/(2r)\). The two-fold wedges of differences have size \(O(LS)\), also after orthogonal projection to the tangent plane of the section. Expansion along its radial coordinate bounds every three-fold determinant by \(O(L^3S/r)\). A maximal determinant of three differences from \(w_0\) bounds the convex hull volume up to an absolute factor, by Cramer's rule. Thus for size \(R^p\) of positive limiting exponent, F2 gives
\[
 R^p\ll R^{o(1)}\left(1+R\left(\frac{L^3S}{rR^y}\right)^{1/3}\right),\qquad
 y\le g-\tfrac25+3(u-p)+o(1).
 \tag{3}
\]
For \(g\ge a\), the convex hull of the whole section has volume \(O(r^3)\), so also
\[
 y\le 6-3g-3p+o(1).
 \tag{4}
\]
Applying (3) first with \(u=\xi\) to a retained set gives \(g\ge 2/5-3\xi/4-o(1)>0\). Hence
\[
 |q-\nu|\ll R^{-g},\qquad |P_{\Pi^\perp}\nu|\ll R^{-g}+e,\qquad
 A_0:=|P_\Pi\nu|=1-o(1).
\]

Write \(\theta_n=\arg P_\Pi\nu\). Split each set at the extrema of \(\cos(\theta-\theta_n)\), at cost \(O(1)\) in its fourth power. On a resulting piece let \(R^p\) be its size and \(\ell\) its phase diameter. Discard small pieces by the same bound as for small sets. Bin \(g,y,p\) and the parameter \(u\) below to width \((\log R)^{-1/2}\). There are \(R^{o(1)}\) bins since (H3) on the four coordinates gives \(p\le8+o(1)\). Take limiting exponents along a subsequence of maximal-contribution bins. Exponent inequalities below omit \(o(1)\) at these limits. It suffices to treat \(p>3\xi/4\), hence \(p>0\).

If \(g\le a\), take \(u=0\) for \(\ell\le e\), and \(\ell=eR^u\) otherwise. The unit-sphere equation gives
\[
 |A_0\cos(\theta-\theta_n)-c|\ll e(R^{-g}+e)\ll eR^{-g}.
\]
For \(\ell>e\), the endpoint cosine difference on the monotone arc is at least \(1-\cos\ell\gg\ell^2\). The mean value theorem bounds the absolute sine at an intermediate point by \(O(eR^{-g}/\ell)\). Consequently \(g\le a-2u+o(1)\) and every phase is within \(O(\ell+eR^{-g}/\ell)=O(R^{-g-u})\) of \(\theta_n\bmod\pi\). For \(\ell\le e\) the same conclusions follow from \(u=0,\ |q-\nu|\ll R^{-g}\). Thus per normal up to units, including all offsets, the number of pieces in a bin is \(\le R^{B+o(1)}\), where
\[
 B=[a-g-u-\xi]_+,\qquad g+B\le a-2u,\qquad 2g-a+B\le a-4u .
 \tag{5}
\]
Indeed the intervals \(J\) have comparable lengths, \(u\le\xi\) in the limit, and each \(J\) supplies \(R^{o(1)}\) pieces. For \(g\ge a\) take \(u=0,B=0\), since the phases are within \(O(e)\) of \(\theta_n\bmod\pi\).

Put \(\gamma=\min(g,a)\). Balance \(n\) by a unit using (H1). In each bin these representatives belong to the body
\[
 \mathcal B=\{(v,v'):|P_\Pi v|\le R^{y/2+o(1)},\
 |P_{\Pi^\perp}v|\le R^{y/2-\gamma+o(1)},\
 |v'|\le R^{y/2+o(1)}\}
\]
with radii enlarged to the upper ends of the bin bounds. Let \(V=\operatorname{span}_K(\mathcal B\cap\mathcal O^*)\), \(d=\dim_K V>0\).
For \(d=2,3\) write \(R^X\) for the height of a basis wedge of \(V\cap A^4\). In rank three \(V=m^\perp\) for a primitive \(m\in A^4\) of height \(R^X\), by the saturated wedge identity. The number of represented normal directions is \(\le R^{P_d+o(1)}\), where
\[
 P_1=0,\qquad P_2=2y-X,\qquad
 P_3=3y-\gamma-X,\qquad P_4=4y-2\gamma .
 \tag{6}
\]
In rank one use G2. In the other ranks a basis of \(V\cap A^4\) gives two-place covolume \((2\sqrt2)^d\) times its wedge height. Since \(2A^4\subset\mathcal O^*\subset A^4\), the covolume of \(\Lambda=V\cap\mathcal O^*\) is comparable, and is \(\asymp1\) in rank four. At least \(d-2\) orthonormal directions in \(V_1=\operatorname{span}_{\mathbb R}\sigma_1 V\) belong to \(\Pi^\perp\). The sectional volume in \(V_1\times V_2\) is therefore \(\ll R^{dy-(d-2)\gamma+o(1)}\), where \(V_2=\operatorname{span}_{\mathbb R}\sigma_2 V\). Take \(d\) independent vectors of the body and their \(\sqrt2\)-multiples. The resulting sublattice has a fundamental parallelepiped in a constant dilate of the body. Packing its translates in each coset and multiplying by the index bounds the count by a constant times sectional volume divided by \(\operatorname{covol}\Lambda\). This proves (6).

For \(g\le a\) put \(L_0=L,\ S_0=S\), and for \(g>a\) put \(L_0=S_0=r\). In rank two the projection of the piece onto \(V\) lies on a line of lattice generator height \(\asymp h(n)R^{-X}\) by G3(b), with two-place diameters \(O(L_0),O(R)\). Use (H3) on its parameters and E5 on its fibres. In rank three the projection of the piece lies in an affine two-plane in \(V\). Orthogonally projecting its containing segment and \(O(S_0)\)-neighborhood onto this plane gives a rectangle of sides \(O(L_0),O(S_0)\). Thus G3(b) and (1), respectively, give
\[
 d=2:\quad p\le 1+\log_R L_0+X-y,\qquad
 d=3:\quad 2p\le 2+\log_R(L_0S_0)+X-y .
 \tag{7}
\]
For \(g\le a\), substitution of (3) into (6),(7) gives
\[
 P_2\le g+4u-4p,\qquad P_3\le g+7u-8p,\qquad
 P_4\le2g-a+12u-12p .
\]
The fourth-power contribution exponent \(P_d+B+4p\) in ranks \(2,3,4\) is at most, respectively,
\[
 a+2u,\qquad a+5u-4p,\qquad a+8u-8p .
\]
All three are \(\le a+2\xi\) by (5), \(u\le\xi,\ p\ge3\xi/4\). In rank one (3),(5) and \(y\ge0\) give \(B+4p\le a+2u+(g-a)/3\le a+2\xi\).
For \(g\ge a\), (4),(6),(7) give
\[
 P_2\le8-4g-4p,\quad P_3\le16-a-8g-8p,\quad P_4\le24-2a-12g-12p .
\]
Each \(P_d+4p\le a\), and in rank one \(4p\le4(2-g)\le a\). Summing the bins proves (2). \(\square\)

[PROVED] For every partition into fine intervals \(F\) of lengths \(\asymp e\), uniformly in \(\Pi\),
\[
 A_F=\#\{w\in\mathscr X:\theta(w)\in F\},\qquad
 \sum_F A_F^4\le R^{8/5+o(1)} .
 \tag{8}
\]

*Proof.* Put \(v=(\log R)^{-1/2}\). Split each \(F\) at phase scale \(R^{-a-v}\), and the unit-coordinate transverse disk of radius \(C_0 e\) into squares of side \(R^{-a-2v}\), giving \(O(R^{5v})\) boxes per \(F\). In the frame at each subinterval midpoint the first-place differences have widths
\[
 O(R^{1-2a-2v}),\quad O(R^{1-a-v}),\quad O(R^{1-a-2v}),\quad O(R^{1-a-2v}),
\]
by E1, since \(eR^{-a-2v}=R^{-2a-2v}\). The conjugate differences are \(O(R)\). Every four-difference determinant belongs to \(2^{-4}A\) and has absolute norm \(O(R^{8-5a-7v})=o(1)\), hence it vanishes. Each box lies in a hyperplane. Apply (2) with \(\xi=0,\ k=4\) to these sets in \(F\), and use \((\sum_B b_B)^4\le O(R^{15v})\sum_B b_B^4\) for their occupancies in each \(F\). \(\square\)
