[PROVED] Use the actual Hopf tube, primitive \(n\), and notation of \(\mathrm{offsets}\,(1)\), with
\[
 a=3/8,\quad y=33/232,\quad p=31/116,\quad h_0=25/232,\quad h(n)=N^{y+o(1)},\quad
 |P_\Pi n^+|/|n^+|\le N^{-a+o(1)}.
\]
For the doubled lifts \(z\) write \(t=n\cdot z,\ s=(n\mathbf k)\cdot z\).
Let \(T\) be the offsets \(t\) of mass at least \(N^{p-\xi}\), \(B=|T|\); take one lift \(z_{ts}\) for each nonempty pair over \(T\). Put \(S_t=\{s:z_{ts}\text{ exists}\}\), \(S=|\bigcup_{t\in T}S_t|\). Define a rectangle by four occupied corners \((t_i,s_j)\), \(1\le i,j\le2\), with \(t_2\notin\{t_1,-t_1\}\), \(s_2\notin\{s_1,-s_1\}\), in the indicated order. Write \(R\) for the number of rectangles. If \(0\le\xi<p/4\), \(B\ge N^h\) and \(h>4\xi\) with a fixed gap, then uniformly
\[
 B^2 N^{2p-4\xi-o(1)}\ll R\le B^2 N^{2p+o(1)} .                    \tag{1}
\]
Let \(b_*\) and \(r_*\) denote \(\lim_{\xi\downarrow0}\limsup_{j\to\infty}\log_N(1+\sup B)\) and the corresponding exponent for \(R\), with the same families of frames and normals at each \(j\). Then
\[
 b_*>0\ \Longrightarrow\ r_*=2b_*+2p,\qquad
 b_*<25/232\ \Longleftrightarrow\ r_*<3/4 .                          \tag{2}
\]

*Proof.* The ideal-divisor binary norm count for \(b=\bar n z\) in \(\mathrm{offsets}\,(1)\) gives \(N^{o(1)}\) lifts per \((t,s)\), including zero binary norm. The scalar rectangle gives \(S\le N^{p+o(1)}\) and \(|S_t|\ge N^{p-\xi-o(1)}\). Write \(d_s=\#\{t:s\in S_t\}\). Then
\[
 \sum_{t_1,t_2}|S_{t_1}\cap S_{t_2}|=\sum_s d_s^2
 \ge (\sum_t|S_t|)^2/S\ge B^2 N^{p-2\xi-o(1)} .
\]
The pairs \(t_2=\pm t_1\) cost at most \(2BS\) in this sum. Cauchy–Schwarz on the remaining pairs gives a sum of squared intersection sizes \(\gg B^2 N^{2p-4\xi-o(1)}\); the exclusions \(s_2=\pm s_1\) cost at most \(2B^2 S\). The upper bound is \(B^2 S^2\). For \(b_*>0\) take subsequences realizing the offset exponent at sufficiently small fixed \(\xi\), then let \(\xi\downarrow0\) in (1). For \(b_*=0\), \(r_*\le2p\) by the upper bound. Now \(2h_0+2p=3/4\). \(\square\)

[PROVED] For each such rectangle put
\[
 v=z_{11}-z_{12}-z_{21}+z_{22},\qquad z_{ij}=z_{t_i s_j},\qquad
 V=Kn+K(n\mathbf k),\qquad R(v)=\#\{\text{rectangles with difference }v\}.
\]
For \(B>0\), with \(H_V\) as in \(\mathrm{plucker}\,(3)\),
\[
 \begin{split}
 &H_V\ge N^{2y-\xi-o(1)},\qquad v\in V^\perp\cap O^4,\quad
 \#\{v:R(v)>0\}\ll N^{1-2y+\xi+o(1)},\\
 &\sup_v R(v)\ll B^2 N^{p+o(1)} .                                    \tag{3}
 \end{split}
\]
For fixed \(\zeta>0\), under the hypotheses of (1), exclude zero and any family of at most \(N^{p-4\xi-\zeta}\) mixed differences, even a family depending on \(n,\Pi\). The surviving rectangles satisfy
\[
 \begin{split}
 \max_{v\ {\rm surviving}} R(v)&\gg B^2 N^{2p-1+2y-5\xi-o(1)},\\
 \sum_{v\ {\rm surviving}} R(v)^2&\gg B^4 N^{4p-1+2y-9\xi-o(1)} .
 \end{split}                                                         \tag{4}
\]
At \(B\ge N^{h_0-\delta}\) the two lower exponents in (4) are respectively \(1/29-2\delta-5\xi\) and \(91/116-4\delta-9\xi\).

*Proof.* The ideal of possible \(s\)-differences at a fixed \(t\), in the full lattice \(O^4\), has norm \(g=h(n)^2/H_V\). Indeed the map \((n,n\mathbf k)\) has image of index \(g\) by Smith normal form as in \(\mathrm{plucker}\,(3)\), and its projection to the first coordinate is \(O\) by primitivity. Thus the \(s\)-rectangle on each row has at most \(O(1+N^{p+o(1)}/g)\) elements by norm spacing. Richness and the pair fibre bound imply \(g\le N^{\xi+o(1)}\).

Both defining pairings with \(v\) vanish. All \(|v^\pm|\le4R_\pm\). The lattice \(V^\perp\cap O^4\) in its two-place span has covolume \(8H_V\): the Hodge dual of the primitive basis wedge of \(V\cap O^4\) is primitive and spans the exterior square of \(V^\perp\), so it differs by a unit from its basis wedge. If the vectors in these two balls span rank two, two independent vectors and their \(\sqrt2\)-multiples span a real sublattice with fundamental parallelepiped inside a fixed dilate of the balls. In each coset the translates of this parallelepiped at the counted vectors have disjoint interiors; sum over its index. This gives \(O((R_+R_-)^2/H_V)\) vectors. In rank one a primitive line generator has height \(\ge1\), giving \(O(1+R_+R_-)\) by norm spacing; rank zero costs one. This proves the support bound.

Fix \(v,t_1,t_2,s_1\). The two chosen lifts in the first column are determined. Write \(w=z_{21}-z_{11}+v\), so \(z_{22}=z_{12}+w\), \(n\cdot w=t_2-t_1\ne0\). Equal norms give \(2w\cdot z_{12}=-w\cdot w\); also \(n\cdot z_{12}=t_1\). If \(w=\lambda n\), then \(2t_1=-\lambda(n\cdot n)=t_1-t_2\), contrary to \(t_2\ne -t_1\). The two independent affine equations leave \(N^{o(1)}\) choices by E5. Each determines \(s_2\). This proves the last bound of (3). By (1), zero and the additional excluded differences contribute \(o(R)\) since \(p>4\xi\). Pigeonholing and Cauchy–Schwarz on the remaining support in (3) give (4). \(\square\)
