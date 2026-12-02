[PROVED] Let \(R=\mathbb Z[\sqrt2]\), \(K=\mathbb Q(\sqrt2)\), \(N=2^t\), \(e=N^{-2/5}\), \(h=N^{-1/3}\). Use the D0.3 signed numerators \(w_q\), \(q=w_q/r_1\), \(q'=w_q^\bullet/r_2\), \(r_1,r_2\asymp N^{1/4}\). For distinct lifts over the cap in one phase interval put
\[
 y_{qv}=2(w_v-w_q)\in R^4,\qquad
 \mathfrak c_{qv}=(y_{qv,1},\ldots,y_{qv,4}),\qquad
 c_{qv}=\mathrm N\mathfrak c_{qv},\qquad
 b_{qv}=\max(e,\|s(v)-s(q)\|),\quad u_{qv}=|v'-q'|.
\]
For any nonzero ideal \(\mathfrak d\subset R\), write \(d_0=\mathrm N\mathfrak d\), \(r(q)=2w_q\bmod\mathfrak d R^4\), and let \(G\) be the cardinality of any nonempty finite label set containing the attained residues. If \(n_{i,r}=\#\{q\in\mathscr S_x:s(q)\in I_i,\ r(q)=r\}\), then
\[
 C_{\mathfrak d}:=\sum_{q,v\in\mathscr S_x}\mathbf1_{I(q)=I(v)}\mathbf1_{r(q)=r(v)}
 =G^{-1}\sum_i n_i^2+\sum_{i,r}(n_{i,r}-n_i/G)^2.
 \tag{1}
\]
Indeed the two kernels are Gram matrices of coordinate unit vectors, their product is the Gram matrix of the tensor products, and orthogonal projection onto the constant residue vector gives (1).

[PROVED] Uniformly for \(D_x(e)>N^{-21/100}\), for each \(q\in\mathscr S_x\) and each \(\mathfrak d\ne0\),
\[
 \#\{v\ne q:I(v)=I(q),\ r(v)=r(q),\ 
       u_{qv}b_{qv}^{2/3}\le c_*d_0 N^{-67/200}\}\le N^{o(1)} .
 \tag{2}
\]
In particular \(C_{\mathfrak d}\le N^{2/5+o(1)}\) for \(d_0\ge C_*N^{203/1800}\).

*Proof.* Take dyadic \(b\asymp b_{qv}\), \(e\le b\ll h\). Relative to \(q\), the first-embedding differences have size \(O(b)\), and size \(O(e+b^2)=O(e)\) perpendicular to the tangent of the core circle. Their conjugate differences have size \(O(c_* d_0 N^{-67/200}b^{-2/3})\). Let \(a\) generate \(\mathfrak d\). For three independent differences from \(q\), the normal
\[
 n=\star(y_{qv_1}\wedge y_{qv_2}\wedge y_{qv_3})/a^3
\]
belongs to \(R^4\setminus\{0\}\). The D0.1 wedge estimate for the pole \(n\mathbf k\bar n\) acquires the height factor \(d_0^{-6}\), since division by \(a^3\) preserves the real normal line. Thus
\[
 D_x(e)\ll d_0^{-6}N^3(c_* d_0N^{-67/200}b^{-2/3})^6
           (b^2e^5+b^4e^3)
 \ll c_*^6N^{-21/100}.
\]
For sufficiently small absolute \(c_*\) the points of each layer lie in an affine plane. The fixed-norm circle bound E5 gives \(N^{o(1)}\) there. Sum the \(O(1+t)\) layers. Use \(u_{qv}\le2\), \(b_{qv}\ll h\), \(67/200-2/9=203/1800\), and \(A_x\le N^{2/5+o(1)}\) for the last assertion. \(\square\)

[PROVED] Write \(\Pi=g\operatorname{span}_{\mathbb R}(1,\mathbf k)\), \(x=\pi(g)\), and \(Jz=z\mathbf k\). For all centres, dyadic \(B\asymp b_{qv}\), \(C\asymp u_{qv}\), and an absolute \(K_0\) sufficiently large,
\[
 \#\{(q,v): q,v\in\mathscr S_x,\ q\ne v,\ I(q)=I(v),\ 
           b_{qv}\asymp B,\ u_{qv}\asymp C,\
           c_{qv}\ge K_0 N^{1/2}(Be)^{1/2}C\}\le A_x N^{o(1)} .
 \tag{3}
\]
Here and below dyadic comparisons may be taken with fixed endpoint ratios \(2\).

*Proof.* For a threshold \(D\ge1\), take a generator \(a\) of \(\mathfrak c_{qv}\) balanced by a power of \(1+\sqrt2\) so that \(|a|,|a^\bullet|\asymp\sqrt{c_{qv}}\). For \(c_{qv}\ge D\), the primitive vector \(z=y_{qv}/a\in R^4\) lies in the body
\[
 |P_\Pi z|\ll r_1 B/\sqrt D,\qquad
 |P_{\Pi^\perp} z|\ll r_1 e/\sqrt D,\qquad
 |z^\bullet|\ll r_2 C/\sqrt D.
\]
Take the same absolute constants in the body for all pairs. The body and lattice are \(J\)-invariant. Four independent vectors over \(K\) would give a determinant in \(R\) of absolute norm between \(1\) and \(O(N^2 B^2e^2 C^4/D^4)\). With the threshold of (3) their span has dimension at most two since \(J^2=-I\) and \(i\notin K\). If the threshold is less than one, set \(D=1\). All associated differences lie in this same span. For each fixed \(q\), apply E5 in its affine translate through \(w_q\). \(\square\)

[PROVED] Let \(P_{\ge D}(x)\) count all ordered distinct same-interval pairs over the cap with \(c_{qv}\ge D\). For \(0\le\eta<1/15\), \(D\ge1\), uniformly in \(x\),
\[
 P_{\ge D}(x)\ll N^{o(1)}
 \left(N^{2/5}+N^{7/15-2\eta}+N^{8/15+\eta}D^{-3}\right).
 \tag{4}
\]
Consequently,
\[
 \begin{aligned}
 0<\delta\le1/30:\quad
 P_{\ge N^{1/45+\delta}}(x)&\le N^{7/15-2\delta+o(1)},\\
 P_{\ge N^{29/900}}(x)&\le N^{67/150+o(1)},\qquad
 P_{\ge K_1 N^{2/15}}(x)\le N^{2/5+o(1)}
 \end{aligned}
 \tag{5}
\]
for a sufficiently large absolute \(K_1\). The divisor \(\mathfrak c_{qv}\) may vary with the pair.

*Proof.* Use the fine cells \(F\) of width \(\asymp e\) and their checked bound \(\sum_F a_F^4\le N^{2/5+o(1)}\) (26Y, phase (1)). If \(b_{qv}\le K_2 e\) for a fixed \(K_2\), only boundedly many neighbouring fine cells contribute for each \(F\), giving \(O(\sum_F a_F^2)\le N^{2/5+o(1)}\). Pairs with both \(a_{F(q)},a_{F(v)}\ge N^\eta\) contribute at most
\[
 O(h/e)\sum_F a_F^2\mathbf1_{a_F\ge N^\eta}\le N^{7/15-2\eta+o(1)} .
\]
Orient every remaining pair with a light endpoint \(q\), at cost at most two.

Use dyadic layers \(B\asymp b_{qv}>K_2e\), \(C\asymp u_{qv}\). There are \(O((1+t)^2)\) layers since a nonzero coordinate of \(y_{qv}\) has nonzero integral norm and \(1\ll N^{1/2}BC\). Now balance the primitive direction \(z\) itself by a unit so \(|z|,|z^\bullet|\asymp \sqrt{H(z)}\), \(H(z)=|z||z^\bullet|\). Write \(y_{qv}=a z\) with the corresponding generator \(a\). Then
\[
 1\le H(z)\ll N^{1/2} BC /D,\qquad
 |P_{\Pi^\perp}z|/|z|\ll e/B.
\]
Indeed \(|q-v|\asymp B\), \(|P_{\Pi^\perp}(v-q)|\le e\), and \(|a a^\bullet|=c_{qv}\). In each additional dyadic layer \(H\asymp H(z)\), the directions lie in the \(J\)-invariant body
\[
 \mathcal B=\{(z_1,z_2):|P_\Pi z_1|\ll\sqrt H,\ 
      |P_{\Pi^\perp}z_1|\ll\sqrt H\,e/B,\ |z_2|\ll\sqrt H\}.
\]
If its lattice points span \(K\)-dimension at most two, E5 gives \(A_x N^{o(1)}\) pairs as in (3). Otherwise the dimension is four, and
\[
 \#\big(\mathcal B\cap\{(w,w^\bullet):w\in R^4\}\big)
       \ll H^4(e/B)^2 .
\]
Indeed four \(K\)-independent lattice vectors together with their \(\sqrt2\)-multiples in Minkowski space give eight real independent lattice vectors in a constant dilate of \(\mathcal B\). A fundamental parallelepiped of their sublattice lies in another constant dilate. Within each coset, disjoint translates of that parallelepiped about the points counted lie in a constant dilate of \(\mathcal B\). Multiplying the volume bound per coset by the sublattice index gives the claim since the full covolume is constant.

For a fixed such direction the admissible multipliers obey
\[
 |a|\ll r_1 B/|z|,\qquad |a^\bullet|\ll r_2 C/|z^\bullet|,\qquad
 \#\{a\}\ll N^{1/2}BC/H .
\]
The product of the two lengths is \(\gg1\) for a nonempty layer, and distinct first coordinates are separated by the reciprocal of twice the second bound. For fixed \(z,a\), put \(\hat z=z/|z|\) and let \(\theta\) be the phase of \(P_\Pi\hat z\). The two sphere equations give
\[
 \langle q,\hat z\rangle=-a|z|/(4r_1),\qquad
 \cos(s(q)-\theta)=-\frac{a|z|}{4r_1|P_\Pi\hat z|}
                         +O(e^2/B+e^2).
\]
Here \(|P_{\Pi^\perp} q|\le e/2\), \(|P_\Pi q|=1+O(e^2)\) and \(|P_\Pi\hat z|\ge1/2\) for large enough \(K_2\). The fixed term is \(O(B)=o(1)\), so \(s(q)\) lies in two arcs of width \(O(e^2/B+e^2)=O(e)\). At most \(O(N^\eta)\) light endpoints occur, and \(q,z,a\) determine \(v\). Thus the rank-four layer contributes at most
\[
 O\!\left(N^\eta H^4(e/B)^2 \frac{N^{1/2}BC}{H}\right)
 \ll \frac{N^{2+\eta}B^2e^2 C^4}{D^3}
 \ll \frac{N^{8/15+\eta}}{D^3}.
\]
Sum the layers and use \(A_x\le N^{2/5+o(1)}\). In (4) take \(\eta=\delta\), and then \(\delta=1/100\). The last bound in (5) follows from (3) and \(N^{1/2}(he)^{1/2}=N^{2/15}\). \(\square\)

[PROVED] For \(0<\kappa\le1/15\), put
\[
 \Lambda_{qv}=\left(\frac{b_{qv}}h\right)^2\frac{u_{qv}^4}{c_{qv}^3}.
\]
Uniformly for \(x\in S^2\),
\[
 \#\{(q,v):q,v\in\mathscr S_x,\ q\ne v,\ I(q)=I(v),\
       \Lambda_{qv}\le N^{-1/15-3\kappa/2}\}
 \le N^{7/15-\kappa+o(1)} .
 \tag{6}
\]
In particular \(\kappa=1/50\) gives the exponent \(67/150\) with cutoff \(\Lambda_{qv}\le N^{-29/300}\).

*Proof.* In the proof of (4) take \(\eta=\kappa/2\) and a further dyadic layer \(D\le c_{qv}<2D\). There are \(O(1+t)\) such layers because \(c_{qv}\ll N^{1/2}BC\). For an occupied layer of (6), the rank-four bound is
\[
 N^{2+\eta}B^2 e^2 C^4/D^3
 \ll N^{8/15+\eta-1/15-3\kappa/2}=N^{7/15-\kappa}.
\]
The remaining bounds are \(N^{2/5+o(1)}+N^{7/15-2\eta+o(1)}\). \(\square\)
