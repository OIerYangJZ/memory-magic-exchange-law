[PROVED] Use \(a,\eta,s,e,B,R,R',w\) of `packets.md`. In a packet let \(E\) span a \(K\)-affine hyperplane
\[
 \langle n,w\rangle=m_H,\qquad n\in\mathfrak o^4\ \text{primitive},\qquad h=|n|\,|n^\bullet|.
\]
Let \(r\in(0,1]\) be the radius of its first spherical section divided by \(R\). Then
\[
 |E|\le N^{o(1)}\left(1+\left[\frac{N^{3/2}}{h}
             \min\left(Be^2,\frac{B^3 e}{r}\right)\right]^{1/3}\right).
 \tag{4}
\]

*Proof.* Take \(w_0\in E\), \(d=w-w_0\). The differences are within \(O(Re)\) of a line in the first embedding and have norm \(O(RB)\), since \(B^2\ll e\). Their two-fold wedges have norm \(O(R^2Be)\), their three-fold wedges \(O(R^3Be^2)\). In the affine hyperplane the component of \(d\) along the section radius at \(w_0\) is \(-|d|^2/(2Rr)\). The section tangent plane there has dimension two. Expanding each triple determinant along the radial coordinate and projecting pairs to the tangent plane gives the additional bound \(O(R^3B^3 e/r)\).

In the three-dimensional difference space take a triple of maximal absolute determinant \(V>0\). All differences belong to its centred parallelepiped with coefficients in \([-1,1]\), by replacing one column at a time. In the conjugate difference space use a ball of radius \(C R'\). Let \(p\) be orthogonal projection to \(n^\perp\) over \(K\). The projected lattice \(p\mathfrak o^4\) in the two embeddings has covolume \(\asymp1/h\). Indeed \(\mathfrak o\) is Euclidean for the absolute norm (round both rational coefficients, giving absolute norm error \(\le1/2\)). Hence primitive \(n\) extends to an \(\mathfrak o\)-basis. The full covolume is the product of the covolume of \(\mathfrak o n\), equal to \(\sqrt8\,h\), and that of the orthogonal projection.

Apply (2) with \(d=3\) to the projected lattice, mapping a first-embedding form to its three pairings with the chosen triple, and scaling the second space by \(R'\). Its transformed covolume is \(\ll V(R')^3/h\). The shortest nonzero projected form \(u\) has transformed length \(\lambda\) with \(\lambda^2\ll(V(R')^3/h)^{1/3}\). Each \(\langle u,d\rangle\) lies in \(\mathfrak o\) by lifting \(u\) through \(p\), and both embeddings have size \(O(\lambda)\). There are \(O(1+\lambda^2)\) such values by norm spacing. Each fixes an affine plane within the hyperplane, contributing \(N^{o(1)}\) by E5 on the original shell. Substitution of the two bounds for \(V\) gives (4). \(\square\)

[PROVED] Set \(\epsilon_0=1/10000\). Partition the \(m=\lceil N^{1/3}\rceil\) equal phase intervals \(I\) into the fine intervals \(F\) of width \(\asymp e\) of the checked fourth-moment bound
\[
 \sum_F a_F^4\le N^{a+o(1)},\qquad a_F=\#\{q:|\pi(q)-x|\le e,\ \operatorname{phase}(q)\in F\}.
 \tag{5}
\]
Group consecutive \(F\) within each \(I\) into packets \(J\) of \(\asymp N^\eta\) fine intervals apiece, with group sizes differing by at most one within \(I\). Thus \(|J|\asymp B\). Choose at most two point subsets \(E\) per \(J\), each in an affine hyperplane. Uniformly on
\[
 D_x(e)=\inf_{0\ne v\in\mathfrak o^3}|v|\,|v^\bullet|
         \left(e+\frac{|v\times x|}{|v|}\right)>N^{-21/100},
\]
one has
\[
 \sum_{J}\sum_{E\text{ chosen in }J}|E|^2\le N^{a+\eta-\epsilon_0+o(1)}.
 \tag{6}
\]

*Proof.* Write \(n_J=\sum_{F\subset J}a_F\). By (5) and integral occupancy,
\[
 \sum_J n_J\le\sum_F a_F^4,\qquad \sum_J n_J^4\ll N^{3\eta}\sum_F a_F^4 .
 \tag{7}
\]
The subsets with \(|E|\le N^{\eta-\epsilon_0}\) cost \(O(N^{\eta-\epsilon_0}\sum_J n_J)\) in (6). Affine dimension \(\le2\) gives \(|E|\le N^{o(1)}\) by E5. For the remaining subsets use (4), and write
\[
 h=N^y,\qquad r=N^{-g},\qquad \gamma=\min(g,a),\qquad v_0=a-2\eta=0.376.
\]
Here \(y\ge0\) by a nonzero coordinate norm. Since \(|E|>N^{\eta-\epsilon_0}\), (4) gives
\[
 y\le T(\gamma)+3\epsilon_0+o(1),\qquad T(\gamma)=\min(0.276,\gamma-0.1).
 \tag{8}
\]
Indeed \(3/2-s-2a-3\eta=0.276\), \(3/2-3s-a+g-3\eta=g-0.1\), and for \(g\ge a\) the first bound suffices. Thus \(\gamma\ge0.1-3\epsilon_0-o(1)\).

Write the hyperplane in unit coordinates as \(\langle\nu,q\rangle=c\), with \(|\nu|=1\), \(c=\sqrt{1-r^2}\ge0\) by choice of sign. Then \(|\nu-q|^2=2(1-c)\le 2r^2\) on the section. In particular \(|P_{\Pi^\perp}\nu|\ll r+e\), \(\alpha=|P_\Pi\nu|=1-o(1)\). Write \(s_\nu\) for its projected phase. From \(q=\sqrt{1-|z|^2}\,g\exp(k\theta)+z\), \(z\in\Pi^\perp\), \(|z|\le e/2\), the phases of \(E\) lie in
\[
 J\cap\{\theta:|\alpha\cos(\theta-s_\nu)-c|\le C e(r+e)\}.
 \tag{9}
\]
Split (9) at the extrema of the cosine. There are \(O(1)\) intervals. If all have length \(<B N^{-\epsilon_0}\), then at most \(O(1+N^{\eta-\epsilon_0})\) fine intervals in \(J\) meet them. Cauchy–Schwarz bounds these subsets' contribution by \(O(N^{\eta-\epsilon_0}\sum_F a_F^2)\).

Otherwise a monotone interval of length \(\ge BN^{-\epsilon_0}\) in (9) contains a point with \(|\sin(\theta-s_\nu)|\ll e(r+e)N^{\epsilon_0}/B\), by the mean value theorem. There \(\cos(\theta-s_\nu)\ge1/2\) for large \(N\). Thus for a fixed unoriented normal and a fixed dyadic layer of \(\max(r,e)\), all such packets meet intervals about its two signed phases of total length \(O(B+e\max(r,e)N^{\epsilon_0}/B)\). The number per normal, allowing all offsets, is
\[
 \ll N^{W_0+\epsilon_0+o(1)},\qquad W_0=[v_0-\gamma]_+,\qquad [u]_+=\max(0,u).
 \tag{10}
\]

To count normals, also layer \(h\) dyadically. By (8) there are \(O((1+\log N)^2)\) pairs of layers, with exponent uncertainties \(O(1/\log N)\). Multiplication by a power of \(1+\sqrt2\) balances the two lengths of \(n\) within constant factors of \(\sqrt h\). These representatives belong to the symmetric convex body
\[
 \mathcal B=\{(v,v'): |P_\Pi v|\le C\sqrt h,\quad
 |P_{\Pi^\perp}v|\le C\sqrt h\,N^{-\gamma},\quad |v'|\le C\sqrt h\}.
\]
Use the upper bounds of the layers for the widths. Right multiplication by \(k\) preserves \(\mathcal B,\mathfrak o^4\) and squares to \(-1\). The \(K\)-span of its lattice points therefore has dimension \(d=0,2,4\). For \(d>0\), take \(d\) independent body vectors and their \(\sqrt2\)-multiples. The \(2d\) vectors generate a sublattice with fundamental parallelepiped in a constant dilate of the body. In each coset the translated parallelepipeds based at its body points have disjoint interiors and lie in a constant dilate. Multiplying the volume bound per coset by the index gives the section volume bound divided by the full sectional lattice covolume.

In rank four this gives the count \(\ll N^{[4y-2\gamma]_++o(1)}\). In rank two let \(V\) be the \(K\)-plane, \(u_1,u_2\) a basis of \(V\cap\mathfrak o^4\) over \(\mathfrak o\), and \(H_V=|u_1\wedge u_2|\,|u_1^\bullet\wedge u_2^\bullet|\ge1\). Its covolume is \(8H_V\) by using \(u_1,u_2,\sqrt2u_1,\sqrt2u_2\) across the embeddings. The section volume is \(O(h^2)\). For a nonempty layer choose an actual section normal \(n\) in it. The first real plane of \(V\) is \(n\operatorname{span}_{\mathbb R}(1,k)\), and all of its unit vectors have the same Hopf image \(\pi(n/|n|)\). For \(v=\pm\operatorname{Im}(u_2\bar u_1)\in\mathfrak o^3\), choose the sign giving \(v/|v|=\pi(n/|n|)\), using \(u_2\in u_1\operatorname{span}_{\mathbb R}(1,k)\). In either embedding \(|\operatorname{Im}(u_2\bar u_1)|=|u_1\wedge u_2|\). Therefore
\[
 N^{-21/100}<D_x(e)\le H_V(e+|\pi(n/|n|)-x|)
 =H_V(e+2|P_{\Pi^\perp}\nu|)\ll H_V N^{-\gamma}.
\]
The rank-two count is \(\ll N^{[2y-(\gamma-0.21)_+]_++o(1)}\).

The number of packets with a remaining subset in a layer is consequently \(\le N^{0.3867+o(1)}\). Explicitly, with \(T=T(\gamma)\),
\[
 \begin{array}{c|cc}
 &\gamma\le v_0&\gamma\ge v_0\\ \hline
 W_0+[2T-(\gamma-0.21)_+]_+
 &\le\max(v_0-\gamma,\,v_0+\gamma-0.2-(\gamma-0.21)_+)
 &\le[0.552-v_0+0.21]_+\\
 W_0+[4T-2\gamma]_+
 &\le\max(v_0-\gamma,\,v_0+\gamma-0.4)
 &\le[1.104-2v_0]_+
 \end{array}
\]
The two row maxima are at most \(0.386+o(1),0.352+o(1)\), respectively, since \(v_0-\gamma\le0.276+3\epsilon_0+o(1)\). Inserting (8),(10) adds at most \(7\epsilon_0+o(1),13\epsilon_0+o(1)\), respectively. Rank zero contributes nothing. By (7) and Cauchy–Schwarz these packets contribute at most
\[
 N^{(0.3867+a+3\eta)/2+o(1)}=N^{0.41135+o(1)}
 \le N^{a+\eta-\epsilon_0+o(1)} .
\]
There are at most two assigned subsets per packet. Together with the small subsets and (9) this proves (6). \(\square\)
