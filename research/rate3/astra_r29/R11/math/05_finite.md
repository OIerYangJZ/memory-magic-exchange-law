[PROVED] \(\mathbf{N1}.\)
For the product minima with \(R_+=R_-\), put \(J_A=\sigma_{\max}(A)/\sigma_{\min}(A)\). For the full module and for modules on subsets of the coordinate axes, an exhaustive list through the last minimum, modulo units, is given by
\[
 0\ne z=a+b\sqrt2,\qquad
 |z^+||z^-|\le J_A,\qquad
 \max(|z^+|^2,|z^-|^2)\le(1+\sqrt2)J_A .
\]
\(\mathit{Proof.}\)
The coordinate vectors bound the last product minimum by \(S\sigma_{\max}(A)\). Below this height, \(|z^+||z^-|\le J_A\). Balance the unweighted ratio in \([\epsilon^{-1},\epsilon]\) by a unit as in P1. This gives the second bound, hence finite bounds on both integer coefficients of every coordinate. The same list applies to \(A^{-1}\). For an enumerated row, compare the squared heights
\[
 S^2((z^+)^TA^2z^+)((z^-)^Tz^-)\in K
\]
by their exact signs at the plus place, and select in increasing order by \(K\)-rank. The encoding is \([u,v,c]=(u+v\sqrt2)/c\), \(c>0\). For the phase samples on the coordinate Hopf plane, distinct coefficient pairs in \(O^2\) are grouped by their \(K\)-line. The least unweighted product on a line also minimizes its weighted product there. Since both the weights and the coordinate module split as \(\Pi\oplus\Pi^\perp\), a row projects to rows of no greater product height. Thus the four minima are the ordered two plane minima and the two transverse minima \(Se,Se\). \(\square\)

[PROVED] \(\mathbf{N2}.\quad R_\pm=4,\ B=e=1/4,\ S=16.\)
For the Euclidean minima \(c_i,\lambda_i\) of P1 the cutoff \(L(z)^2\le18\) suffices. In particular
\[
 |z^+|^2\le288,\qquad |z^-|^2\le9/8,\qquad
 |a_i|\le9,\quad |b_i|\le6\quad(z_i=a_i+b_i\sqrt2).
\]
\(\mathit{Proof.}\)
The eight basis vectors \(\epsilon e_i,\sqrt2\epsilon e_i\) have
\[
 L(z)^2/S\le2(\epsilon^2/16+\epsilon^{-2})
 =(51-30\sqrt2)/8<9/8 .
\]
Invert the smallest singular value \(1/16\) at the first place. Use the half-sum and \(1/(2\sqrt2)\) times the difference of the two embeddings for the coefficient bounds. Real independence is the rational rank of the integer rows \((a_1,b_1,\ldots,a_4,b_4)\) because the two-place embedding is an invertible real change of coordinates. For a basis matrix \(U\in M_{4,m}(\mathbb Z)\), factoring \(\sqrt2\) from each radical basis column gives
\[
 \operatorname{covol}^2=2^m\det\begin{pmatrix}P+M&P-M\\P-M&P+M\end{pmatrix},
 \qquad P=S U^TA^2U,\quad M=S U^TU,\quad m=\#\mathrm{cols}(U).
\]
\(\square\)

[PROVED] \(\mathbf{N3}.\)
For a finite lower set \(\mathcal I\subset\mathbb Z_{\ge0}^2\), evaluated at the same index set scaled by \(p^\ell\),
\[
 \left|\det\big[(p^\ell k)^i(p^\ell l)^j\big]_{(k,l),(i,j)\in\mathcal I}\right|
 =p^{\ell\sum_{\mathcal I}(i+j)}\prod_{\mathcal I}i!\,j! .
\]
\(\mathit{Proof.}\)
Extract the column factors \(p^{\ell(i+j)}\) and replace the monomials by falling factorials by a unit triangular column change. In any order extending componentwise order, the evaluation matrix is triangular, with the displayed factorials on the diagonal. Take \(\mathcal I=[0,r]^2\) for the split quadric rectangle, or the first \(n=r^2+(r+1)^2\) indices by total degree then first index for a nonlinear block. In the latter case the free coordinates \(t,u\in p^\ell\mathbb Z_p\) lift as \((x,t,u,t^2)\) on the complete intersection \(x^2+t^2+u^2+t^4=1\), \(x\equiv1\bmod p\). For odd \(p\), each successive digit of \(x\) is determined by its unit derivative \(2x\). \(\square\)

[PROVED] \(\mathbf{N4}.\)
For a fixed set \(S_0\) of allowed generator degrees, put \(H_r=\sum_{0\le q\le r}(q+1)^2,\ F(r)=0\) for \(r<0\). The minimum sum of the block valuation bounds of D4 divided by \(\ell\), at initial residual degree \(D\), is \(F(D)\), where
\[
 F(r)=\min_{s\in S_0}\left[F(r-s)+
 \begin{cases}r(r+1)^2,&s=1,\\ E(H_r-H_{r-s}),&s\ge2.\end{cases}\right]\quad(r\ge0).
\]
\(\mathit{Proof.}\)
Prescribe the first degree \(s\). It consumes exactly \(H_r-H_{r-s}\) columns and leaves residual \(r-s\). Induct on \(r\). For the normalized comparison C2, homogeneity gives \(T=1\) when \(T>0\), and \(d=1/4\) minimizes \(\delta\) under \(1\le4d\). With \(t_1=1-u-v-w\), split the order tetrahedron at \(v=1/4\), the positive-part thresholds and equality of the two entries of the relevant cap. On each closed cell the objective is affine. Its maximum is attained at a vertex, which solves three independent rational face equations. \(\square\)

[PROVED] \(\mathbf{N5}.\)
For even \(j\), \(z=(z_0,z_1,z_2,z_3)\in O^4,\ z_i=a_i+b_i\sqrt2\), the finite shell and word computations use
\[
 \begin{aligned}
 z\in2\mathcal O
 &\Longleftrightarrow a_1\equiv a_2\equiv a_3\pmod2,\quad z_0-z_1-z_2+z_3\in2O,\\
 z\cdot z=4n_j
 &\Longleftrightarrow \sum_i(a_i^2+2b_i^2)=4\cdot2^{j/2},\quad
 \sum_i 2a_i b_i=0,\\
 z_{\rm word}
 &=\frac{(1+(\sqrt2-1)e_{\iota_1})\cdots(1+(\sqrt2-1)e_{\iota_j})z_C}
 {(2\sqrt2-2)^{j/2}},\quad e_{\iota_i}\in\{\mathbf i,\mathbf j,\mathbf k\},\
 \iota_i\ne\iota_{i+1}.
 \end{aligned}
\]
\(\mathit{Proof.}\)
Invert the doubled order basis \(2,\sqrt2(1+\mathbf i),\sqrt2(1+\mathbf j),1+\mathbf i+\mathbf j+\mathbf k\). The two middle coefficients are integral if the rational parts of the indicated differences are even. The first coefficient requires the \(2O\) condition. Squaring and summing gives the two shell equations. Each axis factor has norm \(4-2\sqrt2\) and represents a rotation of angle \(\pi/4\). The norm-\(4\) doubled Clifford representatives \(z_C\) are taken modulo sign. Since \((4-2\sqrt2)/\sqrt2=2\sqrt2-2\), the product has the prescribed norm after division. The checked exact-cost axis description G1.04–05 gives all cost-\(j\) words since adjacent distinct axes have nonzero scaled Pauli product modulo \(\sqrt2\), also after a terminal signed permutation. For phase bins use the first-place argument of the core projection. At \(t=|P_{\Pi^\perp}z^+|/|z^+|\), the conditions for the shell tube, projective coset tube, and chordal pole cap of radius \(e\) are respectively
\[
 t^2\le e^2,\qquad t^2\le e^2(1-e^2/4),\qquad 4t^2\le e^2\quad(\Pi=\langle1,\mathbf k\rangle\text{ for the cap}).
\]
The projective condition follows from C5's distance formula. The pole displacement is \(2t\) by \(q\mathbf k\bar q\) for unit \(q\). \(\square\)
