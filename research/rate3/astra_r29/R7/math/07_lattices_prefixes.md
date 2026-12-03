[PROVED] For \(0<\eta\le1/5,\ B=eN^\eta,\ R,R'\asymp N^{1/4}\), let \(T_q\) weight the first-place coordinates of \(n\in O^4\) in the frame \((q,q\mathbf k,q\mathbf i,q\mathbf j)\) by \(R(B^2,B,e,e)\), and the second-place coordinates by \(R'\). Let \(\lambda_i\) be the Euclidean \(K\)-successive minima, \(dq\) Haar probability on \(S^3\). Then outside a set of measure \(O((\log N)^{-15})\),
\[
 N^{3\eta/8}(\log N)^{-2}\le\lambda_1\le\lambda_4\ll N^{3\eta/8}(\log N)^6,\qquad
 \sup_q 2\log_N(\lambda_1\lambda_2)=3\eta/2+o(1).                  \tag{15}
\]
The supremum is over frames. On full-rank packets the two-shortest-form count is \(N^{2\log_N(\lambda_1\lambda_2)+o(1)}\) as an upper bound.

*Proof.* Set \(L=N^{3\eta/8}(\log N)^{-2}\),
\[
 A=L/(RB^2),\quad C=L/(Re),\quad D=L/(RB),\quad Q'=L/R',\qquad A\ge C\ge D.
\]
A candidate has \(1\le |n|Q'\), \(|n|\ll A\), \(|n'|\le Q'\). In \(P\le |n|<2P\), the norm spacing in each first-place coordinate gives \(O((PQ')^4)\) candidates when the shell is nonempty. For one candidate \(q^{-1}n/|n|\) is Haar. The probability of satisfying the two transverse and one tangent constraints is
\[
 \ll\min(1,C/P)^2\min(1,D/P).
\]
Keep the coordinate constraints of width \(<1/10\). A complementary signed coordinate has size \(\ge1/3\), and projection off that coordinate has bounded density on its patch. The omitted constraints cost at most constant factors in the displayed upper bound. Dyadic summation thus bounds the exceptional probability by
\[
 O((1+\log N)Q'^4 A C^2D)
 =O\left((1+\log N)L^8/((RR')^4B^3e^2)\right)=O((\log N)^{-15}).
\]
The covolume argument of (1) gives \(\prod\lambda_i^2\ll N^{3\eta}\), hence \(\lambda_4\ll N^{3\eta/2}L^{-3}\) off the exceptional set. Always \((\lambda_1\lambda_2)^4\ll N^{3\eta}\), and on the good frames \(\lambda_1\lambda_2\ge L^2\). In full rank \(\lambda_1\gg1\) by the nonzero pairing in (1). The two forms have \(O((1+\lambda_1^2)(1+\lambda_2^2))\) joint values and E5 bounds their fibres. \(\square\)

[PROVED] For \(0\le\eta<2/5,\ 0\ne n\in O^4\), put \(h=|n|\,|n'|\), \(u'=|\langle n,q\mathbf k\rangle|/|n|\), \(v'=|P_{q\langle\mathbf i,\mathbf j\rangle}n|/|n|\). Then
\[
 h N^{1/2}(B^2+u'B+v'e)=o(1)\ \Longrightarrow\
 Z_J\subseteq\{n\cdot w=c\},\qquad c\in O .
\]
For \(q\parallel n,\ h\ll N^y\), this holds if \(\eta<3/20-y/2\). The two scalar widths for \(y=0,\eta=3/20\) allow nonzero differences.

*Proof.* For all pairs the absolute norm of \(n\cdot(w-\widetilde w)\) is an integer \(\ll h RR'(B^2+u'B+v'e)\) by the frame widths of (1). In the radial case its exponent is \(y-3/10+2\eta\). At \(y=0,\eta=3/20\), the scalar widths are \(O(N^{-1/4}),O(N^{1/4})\). The units \((1+\sqrt2)^{-\lfloor\log_{1+\sqrt2}N^{1/4}\rfloor}\) have the two magnitudes \(\asymp N^{-1/4},\asymp N^{1/4}\). \(\square\)

[PROVED] Let \(V=\mathbb Z_2[\sqrt2],\ \pi=\sqrt2,\ v(\pi)=1,\ v(n_t)=t\), and \(0\le k\le t\). On \(M=\left(\begin{smallmatrix}a&b\\ c&d'\end{smallmatrix}\right)\in M_2(V)\) with \(ad'-bc=n_t,\ a\in V^\times,\ (c,d')\in\pi^kV^2\), the degree-\(\le D\) monic full determinants satisfy
\[
 \min_{\Delta\ne0}v(\Delta)=k S_D/2+O_D(1)\quad(t-k\to\infty).
 \qquad \#\mathbb P^1(V/\pi^k)=3\cdot2^{k-1}\quad(k\ge1).          \tag{16}
\]

*Proof.* Reduce \(bc=ad'-n_t\), omitting multiples of \(bc\). With \(0\le i,j\le r,\ u_0=\min(i,j),\ v_0=\max(i,j)\), the degree-\(r\) monomials for \(r\le D\) are
\[
 a^{r-v_0}b^{i-u_0}c^{j-u_0}(d')^{u_0}.
\]
Each column contains \(\pi^{kj}\). Summation gives \(kS_D/2\). Take
\[
 M=\begin{pmatrix}s&sx\\ \pi^k sy&\pi^k(sxy+n_t\pi^{-k}/s)\end{pmatrix}.
\]
After division the columns tend to \(s^rx^iy^j\) as \(t-k\to\infty\). They are independent on \(V^\times\times V^2\) by univariate identities. A fixed set of evaluation triples thus gives a normalized determinant with nonzero limit, hence eventually constant valuation.

A primitive image lattice of determinant \(n_t\) has elementary divisors \(1,\pi^t\). In these coordinates the intermediate lattices \(MV^2+\pi^j V^2\) are \(V\oplus\pi^jV\). Their images modulo \(\pi^j\) are free lines for \(1\le j\le t\). The number of primitive generators modulo \(\pi^k\) is \(2^{2k}-2^{2k-2}\), with \(2^k-2^{k-1}\) generators per line. In the first-coordinate unit chart the two matrices at \((s,x,y)=(1,0,0),(1,1,0)\) have the same image line and distinct projective reductions at \(k\ge1\). \(\square\)

[PROVED] For a removed prefix of length \(k=\kappa t+O(1),\ 0\le\kappa<1\), a degree-\(D\) column test forces vanishing for
\[
 \eta<\eta_{D,\kappa}
 =\frac{D-1}{20(D+2)}+\frac{3D+5}{4(D+2)}\kappa,\qquad
 \sup_{D\ge2}\eta_{D,\kappa}=\frac1{20}+\frac{3\kappa}4 .
\]
For \(3\eta\ge2\kappa\) the prefix-and-packet sum of fourth roots of dual covolumes has exponent \(2/5-\eta/4+\kappa/2\), hence saving at most \(1/80-5\kappa/16\) within this test.

*Proof.* Inverse left multiplication by the prefix preserves phase widths and the Hopf frame up to rotation. The suffix radii have product \(\asymp N^{(1-\kappa)/2}\). The proof of (3) thus gives exponent
\[
 I_D[(D+2)\eta-(D-1)b_0]-\kappa S_D/2 .
\]
Its strict negativity gives the finite threshold. The deficit of that threshold from its supremum is \((3/20+\kappa/4)/(D+2)\). The scaled form lattice has covolume \(\asymp N^{3\eta-2\kappa}\) by the width product. The tree has \(\asymp N^\kappa\) prefixes up to bounded frames, and the circle has \(\asymp N^{2/5-\eta}\) intervals. Thus the sum exponent is \(2/5-\eta+\kappa+(3\eta-2\kappa)/4\). Substitution of the supremum bounds the saving. \(\square\)
