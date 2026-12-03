[PROVED] Let \(G=\mathrm{PU}(2)=\mathrm{SO}(3)\), \(U\) be the projective Clifford group, \(T_i\) the rotations through \(\pi/4\) about the three coordinate axes, \(\Gamma=\langle U,T_3\rangle\), and \(|g|\) the minimal \(T\)-count. Put \(\mathcal W_n=\{g\in\Gamma:|g|=n\}\). The graph \(X\) on \(\Gamma/U\) with neighbors \(gT_iU\) at \(gU\) is a trivalent tree. For \(o=U\),
\[
 |g|=d_X(o,go),\quad |\mathcal W_0|=24,\quad |\mathcal W_n|=36\cdot2^n\ (n\ge1),
 \qquad \mathcal W_{s+t}\subseteq\mathcal W_s\mathcal W_t. \tag{1}
\]

*Proof.* Conjugation on the three Pauli axes identifies \(U\) with the determinant-one signed permutations. Indeed the Clifford generators \(H,S\) act by interchanging the \(x,z\) axes with \(y\mapsto-y\), and by a \(\pi/2\) turn about \(z\), respectively. Their permutations generate \(S_3\), and the conjugates of \(S^2\) give all even diagonal sign changes. Thus \(|U|=24\), \(u T_i u^{-1}=T_{\pi(i)}^{\pm1}\), and \(T_i^{-1}U=T_iU\). The graph is undirected, connected, and independent of the coset representatives. Write \(O=\mathbb Z[\sqrt2]\), \(\lambda=\sqrt2\), and \(v_i=\sum_{j\ne i}e_j\in(O/(\lambda))^3=\mathbb F_2^3\). Rotation matrices give
\[
 \lambda T_i^{\pm1}\equiv v_i v_i^{\mathsf T}\pmod\lambda,\qquad
 v_i^{\mathsf T}v_j=1\ (i\ne j).
\]
For \(i_1,\ldots,i_m\) with adjacent indices distinct, \(m\ge1\), the reduction of \(\lambda^m T_{i_1}^{\pm1}\cdots T_{i_m}^{\pm1}\) equals \(v_{i_1}v_{i_m}^{\mathsf T}\ne0\). Hence the product lies outside \(U\). In particular the three neighbors are distinct. With consecutive representatives \(g, gT_i\), the return edge at \(gT_iU\) is the edge labeled \(i\), since \(T_i^2\in U\). A nonbacktracking path has adjacent indices distinct and cannot close. Graph distance equals minimal \(T\)-count by moving all Clifford factors to the right. Counting vertices at distance \(n\) gives \(3\cdot2^{n-1}\) for \(n>0\), each with \(24\) representatives. Cutting a geodesic at distance \(s\) proves (1). \(\square\)

[PROVED] For \(H=\exp(\mathbb R k)\subset G\) and \(C=gHh\), \(g,h\in G\),
\[
 \#(\mathcal W_n\cap C)\le4,\qquad \#(\mathcal W_0\cap H)=4. \tag{2}
\]

*Proof.* For \(x\in\Gamma\cap C\), \(\Gamma\cap C=xA\), \(A=\Gamma\cap h^{-1}Hh\) abelian. Every finite subgroup of \(\Gamma\) preserves the finite hull of an orbit in \(X\) and fixes its center, a vertex or edge midpoint. The stabilizer of a vertex has order \(24\), that of an unoriented edge at most \(48\). If \(A\) has only torsion, every finitely generated subgroup is finite, whence \(|A|\le48\). Finite subgroups of a circle are cyclic by taking the smallest positive angle. The action of \(U\) on the four unoriented body diagonals of the cube is faithful. An element fixing the four lines gives signs on their unit representatives, all equal since every pair has nonzero inner product. The lines span three-space and \(-I\notin U\). Hence \(U\hookrightarrow S_4\), whose elements have order at most four by their cycle lengths. If finite \(A\) fixes a vertex, \(|A|\le4\). Otherwise it preserves an edge, and its subgroup preserving the tree colors fixes both endpoints, hence has size at most four. The parity of \(|xb|\) for \(b\in A\) fixes the action of \(b\) on the colors, so a shell contains at most four points in either case.

Otherwise take \(a\in A\) of infinite order. In the barycentric subdivision of \(X\), minimize \(d(v,av)=l\) over vertices. Then \(l>0\) by the finite stabilizers. The segments \([a^{-1}v,v],[v,av]\) concatenate without backtracking. Otherwise moving \(v\) to their common neighbor shortens the displacement by two if \(l\ge2\), and \(l=1\) would give an edge inversion, impossible in the subdivision. The translates of \([v,av]\) form a line \(L\) translated by \(a\), with \(d(y,ay)=l+2d(y,L)\) by projection onto \(L\). Hence \(A\) preserves \(L\), and each element acts by a translation since it commutes with \(a\). In oriented subdivided edge units write \(j(b)\in\mathbb Z\) for the translation of \(b\in A\). Its kernel fixes an original vertex of \(L\) and both its neighbors on \(L\) in the original trivalent tree, hence all three neighbors. In the conjugate of \(U\) stabilizing that vertex, the action on the three neighbors is the coordinate permutation by (1). Its kernel is conjugate to the four diagonal sign changes of determinant one, all of order dividing two. Their intersection with \(A\) has size at most two, since a circle has only one involution. Let \(p=x^{-1}o,q=o\), with projections \(p',q'\) on \(L\). Unless \(j(b)=p'-q'\),
\[
 2|xb|=d(p,bq)=d(p,L)+d(q,L)+|p'-q'-j(b)|.
\]
At the exceptional translation the two projections agree, so \(d(p,bq)\le d(p,L)+d(q,L)\). All other translations give a strictly larger distance. Thus one shell admits at most two translations, each with at most two lifts. The four quarter-turn multiples about the third axis belong to \(\mathcal W_0\cap H\). \(\square\)

[PROVED] For the projective chordal metric \(d\), write \(T_e(C)=\{g:d(g,C)\le e\}\). For some absolute \(b_0>0\),
\[
 \sup_{g,h\in G}\#(\mathcal W_m\cap T_{b_0 2^{-3m/2}}(gHh))\le4.               \tag{3}
\]
For \(0<c<3/2\), fixed \(B>0\), all \(n\ge1\),
\[
 \sup_{g,h\in G,\ L<G\ {\rm proper,closed}}\#(\mathcal W_n\cap T_{B2^{-cn}}(gLh))
 \ll_{B,c}2^{(1-2c/3)n}.                                                         \tag{4}
\]

*Proof.* Use the checked numerator representation of Appendix E. With \(K=\mathbb Q(\sqrt2)\), \(\sigma_\pm(\sqrt2)=\pm\sqrt2\), take \(z=2w\in O^4\) with
\[
 w\cdot w=n_m,\qquad n_{2j}=2^j,\quad n_{2j+1}=(2+\sqrt2)2^j,qquad
 |z^\pm|=2R_\pm=2\sqrt{\sigma_\pm n_m}\asymp2^{m/4}.
\]
The signed lifts of \(gHh\) form the unit circle in a linear two-plane \(P\). For three vertices of the tube choose one signed numerator each. Each coordinate \(D\) of their triple wedge lies in \(O\). Multilinearity and \(|P_{P^\perp}z^+|\le2R_+e\) give
\[
 |D^+|\ll R_+^3 e,\qquad |D^-|\ll R_-^3,\qquad |N_{K/\mathbb Q}D|\ll 2^{3m/2}e.
\]
At the width of (3) all these integer norms are zero. All the signed representatives lie in a real plane of dimension at most two. Every linear two-plane meets the unit sphere in a coset circle, since for an orthonormal basis \(u,v\), \(u^{-1}v\) is pure unit and \(u(\cos t+(u^{-1}v)\sin t)\) parametrizes the circle. Thus (2) gives (3).

For large \(n\) choose \(m=\lfloor(2/3)(cn+\log_2(b_0/B))\rfloor\). Left translations preserve \(d\). By (1), (3), any width-\(B2^{-cn}\) coset-circle tube meets \(\mathcal W_n\) in at most \(4|\mathcal W_{n-m}|\) elements.

For a finite \(L\subset\mathrm{SO}(3)\) of order \(h_0>60\), count fixed poles of nonidentity rotations by exceptional pole orbits, with stabilizer orders \(r_i\ge2\) to obtain
\[
 \sum_i (1-1/r_i)=2-2/h_0.
\]
There are two or three orbits. In the two-orbit case both are singletons. In the three-orbit case order \(r_1\le r_2\le r_3\). Since \(\sum_i1/r_i>1\), \(r_1=2\), and \(r_2\ge3\) forces \(r_2=3,r_3\le5\), hence \(h_0\le60\). Thus \(r_1=r_2=2\), \(r_3=h_0/2\) and there is an orbit of size two. The orbit preserves an unoriented axis, through its poles if antipodal and through their sum otherwise. In the singleton case its pole defines an axis.

For infinite closed \(L\), a sequence of nonidentity rotations tending to identity has a subsequence with converging axes and angles tending to zero. Its integer powers approximate every rotation about the limiting axis. The space \(\mathfrak l=\{V\in\mathfrak{so}(3):\exp(tV)\in L\ (t\in\mathbb R)\}\) is closed under addition and bracket. Indeed \((\exp(tV/j)\exp(tW/j))^j\to\exp(t(V+W))\) by first-order expansion. For \(t\ge0\), the \(j\)-th powers of the group commutators with parameters \(s=\sqrt{t/j}\) tend to \(\exp(t[V,W])\) by the expansion \(I+s^2[V,W]+O(s^3)\), with inverses for \(t<0\). Under the axis identification the bracket is the cross product. Since every rotation is exponential and \(L\ne G\), \(\mathfrak l\) is a line; \(\operatorname{Ad}L\) preserves this axis. Rotations preserving an unoriented axis form two torus cosets, by the two possible images of an oriented unit axis. Finite groups of size at most \(60\) are covered by at most \(60\) circle cosets. Thus (4) follows. \(\square\)

[PROVED] For \(\gamma\ne1\) of even depth, set \(d_*(\gamma)=\min_{v\in\Gamma}|v^{-1}\gamma v|\). Then
\[
 d(1,\gamma)\gg 2^{-d_*(\gamma)/4}.                                              \tag{5}
\]
For even \(j\ge2\), \(0<e\le1\),
\[
 \#\{\gamma\in\mathcal W_j:d(1,\gamma)\le e\}\ll 2^{j+O(j/\log(j+2))}e^3.        \tag{6}
\]

*Proof.* Parity of depth is the homomorphism giving the action on the two colors of \(X\). For even depth \(j\), \(s=2^{j/4}\in O\) with \(|s^-|=s^+\). For a numerator \(w\) of \(\gamma\) take its sign so \(w_0^+\ge0\). Then \(v=2(s-w_0)\in O\setminus\{0\}\), \(|v^-|\le4s^+\). Thus \(|v^+|\ge1/(4s^+)\) and \(d(1,\gamma)^2=v^+/s^+\gg2^{-j/2}\). Conjugacy preserves \(d(1,\cdot)\), proving (5).

For \(d(1,\gamma)\le e\), \(2w_0^+\) varies in an interval of length \(\ll s^+ e^2\), \(2w_1^+\) in one of length \(\ll s^+ e\), and both conjugate coordinates in intervals of length \(\ll s^+\). In a two-place rectangle of side lengths \(A,B\), distinct \(O\)-values have first-place separation \(\ge B^{-1}\) by the integer norm, so their number is at most \(1+AB\). Each pair \((2w_0,2w_1)\) fixes an affine real two-plane; if at least three distinct sphere points occur, they span it. Checked Lemma E5 bounds each plane fiber by \(2^{O(j/\log(j+2))}\). The resulting bound is
\[
 2^{O(j/\log(j+2))}(1+2^{j/2} e^2)(1+2^{j/2}e).
\]
If the set is nonempty, (5) implies \(2^{j/2}e^2\gg1\). This gives (6). \(\square\)

[PROVED] For \(f,g:\Gamma\to\mathbb C\) supported on \(\mathcal W_s,\mathcal W_t\), respectively, and \(0\le k\le\min(s,t)\),
\[
 \|1_{\mathcal W_{s+t-2k}}(f*g)\|_{\ell^2(\Gamma)}^2
 \le24\|f\|_2^2\|g\|_2^2 .
\]
Consequently, for \(A\subset\mathcal W_n\), \(p_A(q)=\#\{(a,b)\in A^2:a^{-1}b=q\}\),
\[
 E_0(A):=\sum_{q\in\Gamma}p_A(q)^2\le24(n+1)|A|^2.                                \tag{7}
\]

*Proof.* For \(|h|=s+t-2k\), let \(r\) be the fixed representative of the vertex of \([o,ho]\) at depth \(s-k\); put \(b=r^{-1}h\), \(|b|=t-k\). In every contributing factorization \(h=uv\) the branch vertex of \(o,uo,ho\) is \(ro\); thus \(u=ra\) with \(|a|=k\). Cauchy–Schwarz gives
\[
 |(f*g)(h)|^2\le F(r)J(b),\qquad
 F(r)=\sum_{|a|=k}|f(ra)|^2,\qquad J(b)=\sum_{|a|=k}|g(a^{-1}b)|^2 .
\]
Summing over the larger product of representative and suffix sets, \(\sum_rF(r)\le\|f\|_2^2\), since \(|ra|=s\) fixes \(ro\) on the geodesic from \(o\) to \(rao\). For \(v=a^{-1}b\) of length \(t\), \(a^{-1}o\) is the unique vertex at depth \(k\) on \([o,vo]\), giving at most \(24\) lifts for \(a\), with \(b=av\). Hence \(\sum_bJ(b)\le24\|g\|_2^2\). For \(f=1_{A^{-1}},g=1_A\), the nonzero summands belong to the \(n+1\) disjoint depth classes in (7) by the tree triangle. \(\square\)
