[PROVED] Put \(G=\mathrm{PU}(2)\), \(U\) the projective Clifford group, \(\mathcal W_j=\{g:|g|_T=j\}\), \(M_j=|\mathcal W_j|\), \(\mu_j=M_j^{-1}\sum_{g\in\mathcal W_j}\delta_g\). Write \(d\) for projective chordal distance, \(B_h=B(1,h)\), \(m\) for Haar probability, \(K_h=1_{B_h}/m(B_h)\), \(D_{j,h}=\mu_j*K_h\). Uniformly for \(0<e\le1,\ 0<h\le1/4\),
\[
 \#\{(a,b)\in\mathcal W_j^2:d(a,b)\le e\}
 \ll 2^j+2^{2j+O(j/\log(j+2))}e^3,
 \qquad
 \max(1,(2^jh^3)^{-1/2})\ll\|D_{j,h}\|_2
 \ll (2^jh^3)^{-1/2}+2^{O(j/\log(j+2))}.
\]

*Proof.* Let \(o=U\) and join \(go\) to \(gT_i o\), where \(T_i\) is a \(\pi_{\rm circ}/4\) turn about coordinate axis \(i\). The Cliffords are the 24 determinant-one signed permutations, permute the axes up to signs, and \(T_i^2\in U\). Thus this undirected graph is well-defined. Put \(A=\mathbb Z[\sqrt2]\), \(\varpi=\sqrt2\), \(v_i=\sum_{l\ne i}e_l\bmod\varpi\). The rotation matrices give \(\varpi T_i\equiv v_iv_i^t\bmod\varpi\). For adjacent distinct indices \(v_i^tv_l=1\), so multiplying a nonempty such product of \(k\) matrices by \(\varpi^k\) gives a nonzero reduction. Hence it cannot be Clifford. The three neighbors are distinct (\(T_i^{-1}\) has the same scaled reduction as \(T_i\)), and a nonbacktracking path has distinct successive labels since \(T_i^2\in U\). Thus the graph is a trivalent tree. Moving Cliffords to the right identifies path distance with minimal \(T\)-count. Consequently \(M_0=24\), \(M_j=36\cdot2^j\) for \(j>0\).

For \(q=a^{-1}b\), \(a,b\in\mathcal W_j\), one has \(d_X(a^{-1}o,o)=d_X(a^{-1}o,qo)=j\), where \(d_X\) denotes tree distance. Then \(|q|_T=2s\le2j\), and \(a^{-1}o\) projects to the midpoint of \([o,qo]\) at distance \(j-s\). At most \(O(2^{j-s})\) vertices occur, each with 24 lifts. Thus the multiplicity of \(q\) is \(O(2^{j-s})\).

For \(s>0\) write \(R=2^{s/2}\in A\), and use a signed numerator \(w\) of \(q\in\mathcal W_{2s}\), with \(w\cdot w=R^2\), \(2w\in A^4\) by Appendix E. Both embeddings have length \(R\), writing \(R\) for its positive value here. Choose \(w_0^+\ge0\). For \(d(1,q)\le e\), \(b=2(R-w_0)\) is nonzero with \(0<b^+\le R e^2\), \(|b^-|\le4R\), giving \(R^2e^2\ge1/4\) by the integer norm. Also \(|2w_1^+|\le2Re\), \(|2w_1^-|\le2R\). In a two-place rectangle of widths \(L,L'\), distinct \(A\)-values have first-place separation at least \(1/L'\), so there are at most \(1+LL'\) values. Each choice of \((b,2w_1)\) cuts out a plane containing at most \(2^{O(s/\log(s+2))}\) points by E5 (a line meets the shell in at most two). For a nonempty ball slice, \(1+R^2e^2\ll R^2e^2\), \(1+R^2 e\ll R^2 e\). Therefore
\[
 \#(\mathcal W_{2s}\cap B_e)\ll 2^{2s+O(s/\log(s+2))}e^3.
\]
Multiply by \(O(2^{j-s})\) and sum over \(1\le s\le j\), adding \(O(2^j)\) from \(s=0\). Two translated \(h\)-balls can intersect only at center distance \(\le2h\), with intersection mass \(\le m(B_h)\asymp h^3\) by the \(S^3\) radial area density \(\sin^2(t)dt\). Squaring the density and integrating gives the upper bound. For the lower bound use \(\int D_{j,h}\,dm=1\) and support of mass \(\le\min(1,M_j m(B_h))\). \(\square\)

[PROVED] For \(n=2k\), \(N=2^n\), \(h=N^{-1/3}\), \(\check\mu_k(E)=\mu_k(E^{-1})\),
\[
 \|\check\mu_k*\mu_k*K_h\|_2\le N^{o(1)},\qquad
 \frac{\|\check\mu_k*\mu_k*K_h\|_2}{\|\mu_k*K_h\|_2}=N^{-1/4+o(1)}.
\]

*Proof.* The midpoint multiplicity bound and shell sizes give the measure inequality
\[
 \check\mu_k*\mu_k\le C\sum_{s=0}^k2^{s-k}\mu_{2s}.
\]
After convolution, the \(s\)-th weighted \(L^2\) norm is \(\ll2^{s-k}(2^{k-s}+2^{O(k/\log(k+2))})\). Their sum is \(N^{o(1)}\), with lower bound one for the left hand norm by mass. The first lemma gives \(\|D_{k,h}\|_2=N^{1/4+o(1)}\). \(\square\)

[PROVED] For \(n=2k,\ N=2^n,\ h=N^{-1/3}\), consider the twofold convolution in the Bourgain–Gamburd \(L^2\)-flattening lemma. Let \(1/3<\gamma\le1/2,\ A\subseteq\mathcal W_k,\ |A|\ge N^\gamma\), and \(f_A=\mu_A*K_h\) for the uniform probability \(\mu_A\) on \(A\). Then
\[
 \|\check f_A*f_A\|_2
 \le N^{-(3\gamma-1)/2+o(1)}\|f_A\|_2,\qquad
 \check f_A(g)=f_A(g^{-1}).
\]
In particular the gain is \(N^{-1/8+o(1)}\) at \(\gamma=5/12\).

*Proof.* Positivity gives \(\mu_A\le(M_k/|A|)\mu_k\).
Since \(K_h\) is central, symmetric and of mass one, the triangle inequality under convolution and the preceding twofold estimate give
\[
 \|\check f_A*f_A\|_2
 \le (M_k/|A|)^2\|\check\mu_k*\mu_k*K_h\|_2
 \ll N^{1+o(1)}|A|^{-2}.
\]
The support of \(f_A\) has mass \(O(|A|/N)\). Thus the norm ratio is
\(\ll N^{1/2+o(1)}|A|^{-3/2}\). \(\square\)

[PROVED] For \(N=2^n\), \(h=N^{-1/3}\), \(1\le p\le\infty\),
\[
 \sup_{x\in G}\#(B(x,h)\cap\mathcal W_n)\le N^{1/6+o(1)},\qquad
 1\le \|D_{n,h}\|_p\le N^{(1-2/p)_+/6+o(1)}.
\]

*Proof.* Write \(z=2w\in A^4\) for the lifts signed toward a fixed unit center \(x\), \(R_+,R_-\asymp N^{1/4}\) for their respective radii. The first-place diameter is \(O(R_+h)\). In affine dimension \(\le2\) use E5. In dimension three a nonconstant standard coordinate takes \(O(1+R_+R_-h)\ll N^{1/6}\) values by norm spacing, each fibre of dimension at most two.

In affine dimension four, let \(O_x\) be an orthogonal matrix taking \(x\) to the first coordinate axis, and define on the lattice of forms \(a\in A^4\) the embedding
\[
 a\longmapsto\big(R_+\operatorname{diag}(h^2,h,h,h)O_x a^+,\ R_-a^-\big).
\]
Its covolume is \(\asymp (R_+R_-)^4h^5\asymp N^{1/3}\). The first-place radial variation of \(z/R_+\) is \(O(h^2)\) by \(2\langle x,z/R_+\rangle=2-|x-z/R_+|^2\). Thus both embeddings of each pairing \(a\cdot(z-z_0)\) are \(O(\ell(a))\), where \(\ell(a)\) is the displayed embedding's length. Every nonzero \(a\) pairs nontrivially with some difference, giving \(\ell(a)\gg1\) by the integer norm.

Choose successively shortest lattice vectors outside the preceding real span, with lengths \(b_1\le\cdots\le b_8\). In orthonormal coordinates along their flag, divide coordinate \(j\) by \(b_j\). A nonzero vector with last nonzero index \(j\) originally had length \(\ge b_j\), hence now has length \(\ge1\). The resulting lattice has covolume at least the volume of a radius-\(1/2\) ball, by disjoint translates. Hence \(\prod_j b_j\ll N^{1/3}\). The first vector and some vector among the first three give two independent forms over \(F=\mathbb Q(\sqrt2)\), since an \(F\)-line has real span dimension two in the doubled embedding. Their joint fibre count by norm spacing is
\[
 O((1+b_1^2)(1+b_3^2))\ll b_1^2 b_3^2\le(\textstyle\prod_j b_j)^{1/2}\ll N^{1/6}.
\]
Every such fibre is an affine plane, so E5 proves the supremum bound. Since \(M_n m(B_h)\asymp1\), the same bound holds for \(\|D_{n,h}\|_\infty\). For \(p\ge2\) apply \(\int D^p\le\|D\|_\infty^{p-2}\|D\|_2^2\). For \(1\le p\le2\) use monotonicity. \(\square\)
