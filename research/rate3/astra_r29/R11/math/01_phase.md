[PROVED] \(\mathbf{P1}.\quad K=\mathbb Q(\sqrt2),\ O=\mathbb Z[\sqrt2],\ \epsilon=1+\sqrt2,\ N=2^j,\ S=R_+R_-\asymp N^{1/2},\ 0\le b<a,\ B=N^{b-a},\ e=N^{-a},\ d=1/2-a,\ T=2-5a+3b.\)
For an orthonormal basis \(p,r\) of \(\Pi\subset\mathbb R^4\), set
\[
 q=p\cos\theta+r\sin\theta,\quad s=q',\quad
 A=B^2P_q+BP_s+eP_{\Pi^\perp},\quad
 H(n)=S|An^+||n^-|,\quad H^*(n)=S^{-1}|A^{-1}n^+||n^-|.
\]
For \(V\le K^4,\ m=\dim_K V,\ M=V\cap O^4\), let \(\mu_i(V)\) be the \(i\)-th \(K\)-minimum of \(H|_M\), and \(\zeta=\bigwedge_{\nu=1}^m n_\nu\) for an \(O\)-basis of \(M\). Then
\[
 \prod_{i=1}^m\mu_i(V)\asymp_m S^m|(\bigwedge^m A)\zeta^+|\,|\zeta^-|.
 \tag{P1}
\]
\(\mathit{Proof.}\)
\(\min_{z\in O}|\mathrm N(x-z)|\le1/2\) for \(x\in K\), by rounding the coefficients to errors \(u,v\in[-1/2,1/2]\) and taking \(|u^2-2v^2|\). Euclidean elimination on the saturated module gives the basis (equivalently, induct on coordinates by splitting off a generator of the first nonzero coordinate ideal). Put
\[
 Dn=(R_+An^+,R_-n^-),\quad x=R_+|An^+|,\quad y=R_-|n^-|.
\]
Multiplication by \(\epsilon^k\) multiplies \(x/y\) by \(\epsilon^{2k}\), preserving \(xy\). Thus
\[
 2H(n)\le\min_k|D(\epsilon^k n)|^2\le(\epsilon+\epsilon^{-1})H(n).
\]
Bounded balls contain finitely many embedded rows. Hence the minima are attained and the \(K\)-minima \(\lambda_i\) of \(|D\cdot|\) satisfy \(\lambda_i^2\asymp\mu_i\). For the real lattice minima \(c_j\),
\[
 \lambda_i\le c_{2i-1}\le c_{2i}\le\sqrt2\,\lambda_i .
\]
Indeed a \(K\)-span of rank \(i-1\) embeds in a real space of dimension \(2i-2\). For \(i\) independent \(x_\nu\), the \(D x_\nu,D(\sqrt2 x_\nu)\) are real independent by adding and subtracting their two embedding equations, using independence at each embedding.
Choose a shortest independent real flag and orthonormal axes along its successive increments. A nonzero lattice vector with last index \(k\) has length at least \(c_k\). Dividing the axes by \(c_j\) gives minimum at least one. Packing the open ball of radius \(1/2\) modulo the scaled lattice and taking the determinant of the unscaled flag give
\[
 \mathrm{vol}_{2m}(\mathbb B_{1/2})\prod_j c_j\le\operatorname{covol}(DM)
 \le\prod_j c_j .
\]
In the basis \(Dn_\nu,D(\sqrt2 n_\nu)\), separating the embedding blocks contributes \((2\sqrt2)^m\). The two remaining volumes are \(R_+^m|(\bigwedge^m A)\zeta^+|\) and \(R_-^m|\zeta^-|\). This gives (P1). \(\square\)

[PROVED] \(\mathbf{P2}.\quad (t_1,u,v,w)=\log_N(\mu_4,\mu_3,\mu_2,\mu_1)\) for \(V=K^4\). Then
\[
 t_1+u+v+w=T+O(1/\log N),\qquad
 1\le\mu_i^*\mu_{5-i}\ll1,\qquad
 \mu_1(V)\mu_2(V)\asymp G_\theta(V)=S^2|(\bigwedge^2A)\zeta^+|\,|\zeta^-|
 \quad(\dim V=2).
\]
\(\mathit{Proof.}\)
\(\det A=B^3e^2,\ S^4\det A\asymp N^T\). Apply (P1) also to \((A^{-1},R_+^{-1},R_-^{-1})\). Given minimizing spans of ranks \(i,5-i\) on the two sides, some pair of their attaining rows \(m,n\) has \(m\cdot n\ne0\), since \(5-i>4-i\). Then
\[
 1\le|\mathrm N(m\cdot n)|\le H^*(m)H(n)\le\mu_i^*\mu_{5-i},\qquad
 \prod_i(\mu_i^*\mu_{5-i})\asymp1.
\]
The last assertion is (P1) at \(m=2\). For \(|\phi-\theta|\le C B\), the matrix changing the weighted plane coordinates has the norm of
\[
 \begin{pmatrix}\cos(\phi-\theta)&-B\sin(\phi-\theta)\\
 B^{-1}\sin(\phi-\theta)&\cos(\phi-\theta)\end{pmatrix}.
\]
Both it and its inverse have norm \(O_C(1)\). The reciprocal weights interchange \(B,B^{-1}\), and the transverse block is the identity. This proves two-sided comparability for \(H,H^*,G\) and all the corresponding minima. \(\square\)

[PROVED] \(\mathbf{P3}.\)
On \(\mathbb R/\pi\mathbb Z\), let a finite family satisfy \(F_\ell(\phi)^2=D_\ell^2+C_\ell^2\sin^2(\phi-\phi_\ell)\). Suppose \(E\) admits labels \(\ell(\theta)\) with \(F_{\ell(\theta)}(\theta)\le L\), and
\[
 \theta\in E,\quad F_\ell(\theta)<H\ \Longrightarrow\ \ell=\ell(\theta),
 \qquad \max F_\ell\ge H\quad(\ell\in\ell(E)).
\]
Then \(|E|\ll \min(1,L/H)\).

\(\mathit{Proof.}\)
For \(L/H<1/100\) each used label has \(D_\ell\le L,\ C_\ell\ge\sqrt{H^2-L^2}\).
With \(I_\ell=\{|\phi-\phi_\ell|_\pi\le H/(8C_\ell)\}\),
\[
 \{F_\ell\le L\}\subset I_\ell,\qquad
 \sup_{3I_\ell}F_\ell^2\le L^2+9H^2/64<H^2,\qquad
 |E\cap3I_\ell|\le|\{F_\ell\le L\}|\ll L/C_\ell .
\]
Take intervals greedily in nonincreasing length, discarding those meeting an earlier selection. Each discarded interval lies in its selected neighbour's triple dilate. The selected lengths sum to at most \(\pi\), so \(|E|\ll (L/H)\sum_{\rm selected}|I_\ell|\ll L/H\). For \(L/H\ge1/100\) use \(|E|\le\pi\). \(\square\)

[PROVED] \(\mathbf{P4}.\)
Let \(I\) consist of centres of disjoint intervals of lengths \(\asymp B\) with the four exponents within \(h\) of \(t_1,u,v,w\), now denoting bin centres. Put
\[
 \delta=(\min(v,d)-w)_+,\qquad
 D_+=
 \begin{cases}(t_1-\max(u,d))_+,&B^2\le e,\\0,&B^2>e.\end{cases}
\]
Then \(B\#I\ll N^{-\max(\delta,D_+)+O(h)}\). If \(\Pi\mathbf k=\Pi\), the maximum can include \(v-w,t_1-u\) for every \(B\).

\(\mathit{Proof.}\)
Work on the union \(E\) of the intervals, with phase taken modulo \(2\pi\) (two copies in P3). By P2 the minima throughout \(E\) satisfy the bin bounds with fixed multiplicative constants on the heights. A primitive \(z\) generates all integral rows on its line, so \(H(cz)=|\mathrm Nc|H(z)\ge H(z)\) for nonzero \(c\in O\), also for \(H^*\). Only finitely many minimizing lines occur, by unit balancing and the uniform lower singular value of the embedding for fixed \(N\). If \(P=|P_\Pi z^+|,\ U=|P_{\Pi^\perp}z^+|\), then
\[
 H_\theta(z)^2=S^2|z^-|^2\{B^4P^2+e^2U^2+(B^2-B^4)P^2\sin^2(\theta-\arg P_\Pi z^+)\}.
\]
For \(P=0\) the oscillatory term vanishes. For \(H^*\) replace the plane weights by their reciprocals and shift the minimum phase by \(\pi/2\). A nonzero coordinate gives \(|z^+||z^-|\ge1\). Maximizing the two expressions gives respectively
\[
 \max_\theta H_\theta(z)\ge Se,\qquad \max_\theta H_\theta^*(z)\ge(Se)^{-1}\quad(B^2\le e).
\]
With large fixed \(C\) and small fixed \(c\), take
\[
 \begin{array}{c|cc}
 &L&H\\ \hline
 H_\theta&C N^{w+h}&cN^{\min(v,d)-h}\\
 H_\theta^*\ (B^2\le e)&C N^{-t_1+h}&cN^{-\max(u,d)-h}.
 \end{array}
\]
The first minimum is \(\le L\) and the second is \(\ge H\) by P2. If \(L/H<1/100\), a primitive line with height \(<H\) at an event must be the unique minimizing line. P3 gives both bounds, hence their maximum discount. For \(\Pi\mathbf k=\Pi\), right multiplication by \(\mathbf k\) preserves \(O^4\) and \(\Pi^\perp\), rotates \(\Pi\) by \(\pm\pi/2\), and preserves \(|z^-|\). The rows \(z,z\mathbf k\) are \(K\)-independent since no element of \(K\) squares to \(-1\). At a minimizing event with first height \(<H\le\mu_2\), the shifted height of \(z\) equals the height of \(z\mathbf k\), hence is \(\ge H\). The same argument applies to \(H^*\). Thus the last column may be \(cN^{v-h},cN^{-u-h}\), respectively. Dividing \(|E|\) by the minimum interval length gives the count. The same proof directly bounds the continuous bin measure. \(\square\)

[PROVED] \(\mathbf{P5}.\)
For the bin of P4, either
\[
 B\#I\ll N^{v-u+O(h)}
 \quad\text{or}\quad
 \exists V\in\operatorname{Gr}_2(K^4),\quad
 \sup_\theta G_\theta(V)\ll N^{w+u+O(h)}. \tag{P5}
\]
\(\mathit{Proof.}\)
In an orthonormal frame \((p,r,e_3,e_4)\) write the unit bivector of \(V^+\) as \(P_0p\wedge r+p\wedge U+r\wedge V_0+E_0 e_3\wedge e_4\). With \(H_V=|\zeta^+||\zeta^-|\),
\[
 \frac{G_\theta^2}{S^4H_V^2}=B^6P_0^2+e^4E_0^2+
 e^2\{B^4|U\cos\theta+V_0\sin\theta|^2+
 B^2|-U\sin\theta+V_0\cos\theta|^2\}.
\]
Diagonalization of the real binary form gives exactly \(D_V^2+C_V^2\sin^2(\theta-\theta_V)\), including \(C_V=0\).
Take \(L=C N^{w+v+2h}, H=cN^{w+u-2h}\) on the thickened event \(E\) of P4. For \(L/H\ge1/100\) the first conclusion holds. Otherwise \(\mu_2<\mu_3\) throughout \(E\) by the bin bounds and the choice of \(C/c\). The span \(V(\theta)\) of the rows of height \(<\mu_3(\theta)\) has dimension two. P2 gives \(G_\theta(V(\theta))\le L\). For any used plane \(V'\) and any \(\phi\in E\),
\[
 G_\phi(V')<H\ \Longrightarrow\
 \mu_2(V';\phi)\ll G_\phi(V')/\mu_1(\phi)
 \ll cN^{u-h}<\mu_3(\phi)\ \Longrightarrow\ V'=V(\phi).
\]
Balanced generating rows for the used planes lie in a fixed bounded set for fixed \(N\). If one used plane has maximum \(<H\), it supplies the second conclusion. Otherwise P3 gives \(|E|\ll L/H\), proving the first. \(\square\)

[PROVED] \(\mathbf{P6}.\)
Put \(\delta_2=u-v\) in the absence of a wedge satisfying the second bound of (P5), and \(\delta_2=0\) otherwise (with the uniform constants of P5). The joint discount is
\[
 D=\max(\delta,D_+,\delta_2),\qquad B\#I\ll N^{-D+O(h)}.
\]
For Hopf planes the same holds with \(D=\max(\delta,D_+,\delta_2,v-w,t_1-u)\). For a nonempty bin, \(3b<a\), and sufficiently small \(h\) in terms of \(a-3b\), any wedge satisfying (P5) obeys
\[
 H_V\ll N^{(a-3b)/2+O(h)},\qquad H_V\sin\alpha\ll N^{-(a-b)/2+O(h)},
\]
where \(\alpha\) is the larger principal angle of \(V^+,\Pi\).

\(\mathit{Proof.}\)
Intersect the bounds of P4 and P5. At an event \(2(w+u)\le T+O(h+1/\log N)\) by ordering and P2. Let \(P=|P_0|,\ E'=|E_0|,\ M=(|U|^2+|V_0|^2)^{1/2}\). The phase mean in P5 has mixed term \(e^2(B^2+B^4)M^2/2\). Thus
\[
 H_V(P,M,E')\ll
 \big(N^{(a-3b)/2},N^{-(a-b)/2},N^{-(a-3b)/2}\big)\,N^{O(h)}
\]
componentwise, using \(S^2\asymp N\). An integral nonzero Plücker coordinate gives \(H_V\ge1\). Hence \(P^2=1-M^2-(E')^2\ge1/2\) eventually. In principal coordinates with \(\alpha_1\le\alpha\), \(P=\cos\alpha_1\cos\alpha\) and \(M^2=\cos^2\alpha_1\sin^2\alpha+\sin^2\alpha_1\cos^2\alpha\). This yields both bounds. \(\square\)
