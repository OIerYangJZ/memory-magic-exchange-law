[PROVED] Put \(A=\mathbb Z[\sqrt2],\ K=\mathbb Q(\sqrt2),\ \pi=\sqrt2,\ k^2=-1,\ L=K(k),\ E=\mathbb Z[\zeta_8],\ \zeta_8=(1+k)/\sqrt2\). Write \(\bar z\) for complex conjugation in \(L/K\), \(z'\) for the embedding \(\sqrt2\mapsto-\sqrt2,\ k\mapsto k\), and \(\mathcal N=N_{K/\mathbb Q}\). Use right coordinates \(w=a+\mathbf i b\), \(a,b\in L\), \(\mathbf i^2=-1,\ k\mathbf i=-\mathbf i k\). Put \(d=|a|^2+|b|^2\), \(p(w)=w k w^{-1}\), and
\[
 H(p)=\min_{0\ne c\in A,\ cp\in A^3}|\mathcal N c|.
\]
Every \(p\in S^2(K)\) has a representative \((a,b)\in E^2\), \((a,b)E=E\), with
\[
 H(p)\le |\mathcal N d|\le4H(p),\qquad d,d'\asymp |\mathcal N d|^{1/2}.                         \tag{1}
\]
*Proof.* For coefficient errors \(c_j\) on rounding in \(1,\zeta_8,\zeta_8^2,\zeta_8^3\), write \(z=\sum c_j\zeta_8^j\). Then \((|z|^2+|z'|^2)/2=\sum c_j^2\le1\). Equality requires four ties. Choose all four errors \(+1/2\) there, giving \(z=(1+k)(1+\zeta_8)/2\) of absolute norm \(1/2\). Thus \(E\) is norm-Euclidean. For \(p\ne-k\) take \(W=1-pk\), so \(Wk=pW\). At \(p=-k\) take \(W=\mathbf i\). Clear denominators and divide out a gcd on the right. The coordinates of \(d p(w)\) are \(|a|^2-|b|^2\) and the two real coordinates of \(2a\bar b\) up to signs and permutation. These transverse coordinates belong to \(A\), since \(z+\bar z,(z-\bar z)/k\in A\) for \(z\in E\). For \(cp\in A^3\), all four entries of
\[
 (2c/d)(a,b)^{\mathsf T}(\bar a,\bar b)
\]
belong to \(E\). The four products generate \(E\), whence \(2c/d\in E\cap K=A\). This gives (1) after multiplying the primitive representative by a power of the unit \(1+\sqrt2\). \(\square\)

[PROVED] For \(sa+tb=1\) in \(E\), set \(c=s\bar b-t\bar a\). For \(z=x+\mathbf i y\), \(x,y\in E\), the right coordinates of \(\overline w z\) (quaternion conjugation on \(w\)) are
\[
 \alpha=\bar a x+\bar b y,\qquad \beta=ay-bx .
\]
Their image and norm satisfy
\[
 \{(\alpha,\beta)\}=\{(f,g)\in E^2:f\equiv cg\pmod{dE}\},\quad
 1+c\bar c=d(|s|^2+|t|^2),\quad |\alpha|^2+|\beta|^2=d\,\operatorname{nrd}z.        \tag{2}
\]
*Proof.* The inverse is \((x,y)=d^{-1}(a\alpha-\bar b\beta,b\alpha+\bar a\beta)\). Use \(ac-\bar b=-td,\ bc+\bar a=sd\), and expand the two norm identities. \(\square\)

[PROVED] Let \(N=2^t,\ r=N^{-3/8}\), and select one signed parity-ball numerator \(u\) per state, or one per projective word. Use \(z=2u\), \(m=4n_t=\operatorname{nrd}z\), \(R=\sqrt m,\ R'=\sqrt {m'}\asymp R\asymp N^{1/4}\). In either selection put \(n_p=\#\{z:|p(z)-p|\le Cr\}\) for fixed \(C\). For \(1\le B\le N^{O(1)}\), with the sum over distinct rational directions admitting (1),
\[
 \sup_{H(p)\le B} n_p\ll N^{1/4+o(1)}B,\qquad
 \sum_{H(p)\le B} n_p\ll N^{1/4+o(1)}B^2.                                         \tag{3}
\]
For an ideal \(\mathfrak a\subseteq E\) of absolute norm \(Q\ge1\), the number of rows at a fixed such \(p\) with \(\beta\in\mathfrak a\) is
\[
 \ll N^{o(1)}(1+N^{1/4}B/Q).                                                       \tag{4}
\]
*Proof.* Choose one balanced primitive \(w\) per direction. The chord identity gives
\[
 |\beta|\ll R\sqrt d\,r=X\,O(1),\qquad |\beta'|\le R'\sqrt {d'}=Y,\qquad
 X^2Y^2\asymp N^{1/4}|\mathcal N d|,
 \quad X=R\sqrt d\,r .
\]
Distinct elements of \(\mathfrak a\) differ by \(b_0\) with \(|b_0|^2|b_0'|^2\ge Q\). After scaling the two disks to bounded radius, the separation in \(\mathbb R^4\) is \(\gg(Q/(X^2Y^2))^{1/4}\). Packing gives \(O(1+X^2Y^2/Q)\) choices. At a fixed \(\beta\), \(\alpha\bar\alpha=dm-\beta\bar\beta\). For nonzero right side its ideal has \(N^{o(1)}\) divisors by the divisor estimate in E5. Generators of a given ideal with that relative norm differ by a unit of absolute value one at both complex places, of which there are finitely many by lattice discreteness. Zero right side gives one choice. Equation (2) is injective. This proves (4) and the first part of (3).

For the sum in (3), group by \(|\mathcal N d|\asymp D\le4B\) in dyadic intervals and by \(j=v_\pi(d)\). Balanced \(d\in\pi^j A\) have \(O(1+D/2^j)\) choices, by the norm separation of their differences and the side lengths \(O(\sqrt D)\) at both embeddings. Here \(2^j\ll D\). For fixed \(d\) there are \(O(N^{1/4+o(1)}D)\) pairs \((\alpha,\beta)\) by the disk and divisor estimates. For each such pair there are \(O(2^j)\) factorizations \(\overline w z=\alpha+\mathbf i\beta\) of the selected types.

Indeed, in the completion \(K_\pi\) there is \(a_0\) with \(a_0^2+(2+\pi)^2=-1\). Starting at 1 the error has valuation \(v_\pi(8+4\pi)=5\), while the derivative has valuation 2. Each Newton iterate is a unit, its derivative has valuation 2, and its error valuation increases from \(v\) to \(2v-4\). The iterates converge in \(K_\pi\). With \(b_0=2+\pi\), use the matrix representation
\[
 \mathbf i\mapsto\begin{pmatrix}0&-1\\1&0\end{pmatrix},\qquad
 k\mapsto\begin{pmatrix}a_0&b_0\\b_0&-a_0\end{pmatrix}.
\]
The two matrices anticommute and square to \(-I\). They and their product together with \(I\) are linearly independent (on the symmetric traceless part the coefficient determinant is \(\pm(a_0^2+b_0^2)\)). Matrix determinant equals reduced norm. Write \(M\) for this isomorphism. Since \(2E\subset A[k]\), the rows of \(M(2w)\) generate a sublattice of the local integer lattice of rank two, of determinant valuation \(j+v_\pi(4)=j+4\). At valuation \(l\) there are \(\sum_{i=0}^l2^i\) such row lattices by triangular bases with diagonal \((\pi^i,\pi^{l-i})\) and one residue entry.

For two factorizations with the same row lattice,
\[
 g=w_1w_2^{-1}=z_1z_2^{-1},\qquad M(g)\in\mathrm{GL}_2(A_\pi),
 \qquad g\in A[1/2]^4 .
\]
Here \(A_\pi\) denotes the completed valuation ring, and the last inclusion uses \(\operatorname{nrd}z_2=m\), supported only at \(\pi\). The inverse of the fixed linear map \(M\) bounds the \(\pi\)-denominators of \(g\) by a constant. At each real embedding \(g\) has norm one. Lattice discreteness therefore gives \(O(1)\) possibilities for \(g\) relative to a fixed factorization in the row lattice. Each determines \((w_1,z_1)\). The contribution per \((D,j)\) is
\[
 \ll(D/2^j)\,(N^{1/4+o(1)}D)\,2^j .
\]
Summing proves (3). \(\square\)

[PROVED] For \(8\mid t\), the state-count pole masses of \(\widetilde A=2I\) and \(\rho_t\) are respectively \(\sqrt N\) and \(1+3c_0\sqrt N/(t+3)\), \(0<c_0<1\) (S4ga). Both exceed the uniform tube bound \(N^{13/32+o(1)}\) used in (8) and violate (3) at \(p=k,\ B=1\), since \(H(k)=1\) and \(N^{1/2}/(t+3)>N^{1/4+o(1)}\).
