[PROVED] Put \(O=\mathbb Z[\sqrt2]\), \(K=\mathbb Q(\sqrt2)\), \(N=2^t\), \(W=4n_t\), \(R_\pm=\sqrt{W^\pm}\asymp N^{1/4}\), \(a=3/8\), \(e=N^{-a}\). For doubled quaternion lifts \(z=2w\in O^4\) of norm \(W\) put \(q=z^+/R_+\), \(\pi(q)=q\mathbf k\bar q\). Given \(x\in S^2\), \(\Pi=\{u:xu=u\mathbf k\}\), a primitive \(n\in O^4\), and fixed \(C>0\), set
\[
 Z_{n,x}=\{z:n\cdot z=0,\ |P_{\Pi^\perp}q|\le Ce\},\qquad
 h=|n^+||n^-|=N^y,\quad \nu=n^+/|n^+|,\quad
 \alpha=|P_\Pi\nu|,\quad \beta=-\log_N\max(\alpha,e).
\]
If \(Z_{n,x}\) contains three \(K\)-linearly independent lifts, then \(0\le y\le3/2+O(1/\log N)\). Uniformly in such \(n,x\), \(p=\log_N\max(1,|Z_{n,x}|)\) satisfies
\[
 \begin{split}
 y\le1/4&:\quad p\le \frac{53}{160}-\frac{9y}{20}-\frac{a-\beta}{2}+o(1),\\
 y\ge1/4&:\quad p\le \frac7{32}+o(1),\\
 &p\le\min\{1/8+y,\ 31/116\}+o(1).
 \end{split}                                                        \tag{1}
\]
The uniform \(31/116\) bound holds for every linear hyperplane.

*Proof.* Rounding the coefficients of \(s+t\sqrt2\) to integers gives remainder of absolute field norm at most \(1/2\), so \(O\) is norm Euclidean. The wedge of three independent lifts is Hodge dual to a nonzero integral multiple of \(n\); hence \(h\ll (R_+R_-)^3\). A nonzero coordinate of \(n\) has nonzero integral norm, giving \(h\ge1\). A section of affine dimension at most two costs \(N^{o(1)}\) by E5. For a section of affine dimension three use \(\Lambda=O^4\cap n^\perp\). An \(O\)-basis \(c_1,c_2,c_3\) of \(\Lambda\), together with \(v\in O^4\) of \(n\cdot v=1\), forms a basis of \(O^4\). The matrices \(C_\pm\) of these three columns in orthonormal coordinates of the two hyperplanes satisfy \(|\det C_+|\,|\det C_-|=h\), by expanding the full basis determinant along the normal at each place and taking its absolute norm.

Take a nonempty phase interval of length \(O(B)\), \(B=N^{-b}\), \(a/2\le b\le a\), and a lift \(z_0\) in it. For \(z=z_0+\sum c_i Y_i\), the section sphere equation is \(F(Y)=z\cdot z-W=0\). Its coefficient gcd \(g\) divides \(2\). Indeed, its coefficients generate an ideal containing twice every entry of the Gram matrix \((c_i\cdot c_j)\). Modulo any prime those columns span a three-space in a nondegenerate four-dimensional dot pairing, with one-dimensional orthogonal complement. Therefore at least one Gram entry is a unit locally.

For \(D\ge2\), let \(P_D=O[Y]_{\le D}\), \(F_0=F/g\). The quotient \(P_D/(F_0P_{D-2})\) is free since reduction modulo any prime preserves \(F_0\ne0\) and gives the saturation of \(F_0P_{D-2}\). Explicitly, \(\varpi A=F_0B\) implies \(B=0\bmod\varpi\), hence \(A\in F_0P_{D-2}\). Lift a quotient basis \(\mathcal B\). It extends with \(F_0Y^\gamma,\ |\gamma|\le D-2\), to a unimodular basis. At either place in Euclidean section coordinates \(X=C_\pm Y\) based at \(z_0^\pm\), use the quotient monomials \(\mathcal A=\{X^\gamma:|\gamma|\le D,\ \gamma_2\le1\}\). Monic division by the physical equation \(F_X\), with coefficient one on \(X_2^2\), extends them by \(F_X X^\gamma,\ |\gamma|\le D-2\), to a basis with determinant of absolute value one. Substitution by a three-by-three matrix \(S\) on degree \(\le D\) polynomials has determinant \((\det S)^{E_D}\), \(E_D=\binom{D+3}{4}\), by diagonal substitutions and elementary shears. On the ideal summand the determinant of the substitution \(Y=C_\pm^{-1}X\) in the indicated bases is \((g^\pm)^{-M}(\det C_\pm)^{-E_{D-2}}\), \(M=\binom{D+1}{3}\). Block triangularity and the norm of the full unimodular determinant give, for any square full-size evaluation minor on the interval,
\[
 |\mathrm N\det\operatorname{ev}\mathcal B|
 =|\mathrm Ng|^M h^{-L}
 |\det\operatorname{ev}_+\mathcal A|\,|\det\operatorname{ev}_-\mathcal A|,
 \qquad L=E_D-E_{D-2}=D(D+1)(2D+1)/6 .
\]

At the first place take axis 1 along \(z_0^+\), axis 2 along the projection of the core tangent at the interval midpoint on the section tangent plane, and axis 3 perpendicular to them in the section. If that projection is zero use any tangent axes. The differences have length \(O(R_+B)\) and distance \(O(R_+e)\) to the line parallel to the core tangent since \(B^2\le e\). Their radial component equals minus squared difference length divided by \(2R_+\). Thus the first-place widths in these axes are \(O(R_+B^2,R_+B,R_+e)\), and all conjugate widths are \(O(R_-)\). The three exponent sums over \(\mathcal A\) are \(L,I,L\), \(I=\binom{D+1}{2}\), by summing the layers \(\gamma_2=0,1\). Consequently
\[
 |\mathrm N\det\operatorname{ev}\mathcal B|\ll_D
 N^{(1-2b-a-y)L+(1/2-b)I}.
\]
If \(2b>1-a-y\) by a fixed margin, fix \(D\) large enough to make the exponent negative. The norm is an integer, so the evaluation has deficient rank. This also holds for fewer than \(|\mathcal B|\) points. A nonzero quotient class cuts the nonsingular ternary section sphere properly and gives a curve of bounded total degree, by the degree computation for a proper hypersurface section in S4al, algebra (A2).

On the same interval the two-place lattice of \(O\)-valued forms on \(\Lambda\) has physical basis matrices \(C_\pm^{-\mathsf T}\) on \(O^3\). Multiply its first-place axes by \(R_+B^2,R_+B,R_+e\) and its conjugate axes by \(R_-\). The resulting real six-dimensional lattice has covolume \(\asymp N^T,\ T=3/2-3b-a-y\). Unless affine rank is at most two, every nonzero such form pairs nontrivially with some difference. These pairings are integral and have magnitudes at both places at most a constant times the scaled form length, so that length is \(\gg1\). Let \(s_1\le\cdots\le s_6\) be the real successive minima. In an orthonormal basis along a successive shortest independent flag, divide coordinate \(i\) by \(s_i\). A nonzero vector ending at coordinate \(i\) had length at least \(s_i\) by the greedy choice of the flag. The transformed lattice has minimum at least one. Packing half-unit balls yields \(\prod_i s_i\ll N^T\). Among the first \(2i-1\) flag vectors the \(K\)-rank is at least \(i\). Thus three independent integral forms can be chosen with scaled lengths at most \(s_1,s_3,s_5\). Their values on the differences, in decreasing width, give integral coordinates \(u_i\), bounded at both places by \(O(N^{t_i/2})\), \(t_1\ge t_2\ge t_3\ge0\), \(\sum_i t_i\le T+O(1/\log N)\).

The coordinate change is invertible over \(K\), so the transformed points are on a bounded-degree curve on an ellipsoid of positive definite quadratic part at both places. Plane fibres cost \(N^{o(1)}\) by E5. Adjoin \(u_4=0\) and add \(u_4^2\) to the ellipsoid equation. F3, 02_packets (2), gives \(N^{t_2/4+o(1)}\) points on the curve union. For a second bound discard nonstable components by intersection with a distinct conjugate, and planar components by E5. On a remaining geometrically integral \(K\)-curve \(\Gamma\), \(L_0=u_3\) is nonconstant. Some coordinate \(Y\) is outside \(K(L_0)\), since otherwise substituting sufficiently large real \(L_0\) into all the rational functions yields points on a bounded real ellipsoid with third coordinate \(L_0\). Therefore the \(2(d+1)\) columns \(L_0^iY^k,\ 0\le i\le d,\ 0\le k\le1\), are independent on \(\Gamma\). Their exponent sums are \(I_0=d(d+1)\), \(J_0=d+1\). The plane image in \((L_0,Y)\) has bounded degree by a generic line section, with bounded fibres since a fixed \(L_0\) cuts \(\Gamma\) properly. For \(H=2(d+1),\ M_0=H(H-1)/2\), apply the divided-difference determinant estimate in the proof of F3, 02_packets (2), with these columns. Specifically normalize the two axes by \(U=\max(2,O(1)N^{t_3/2})\), \(V=\max(2,O(1)N^{t_1/2})\), taking their constants to bound the coordinates at both places. The first-place normalized plane curve splits into \(O_{d,\deg\Gamma}(\log N)\) graph intervals with derivatives through order \(H-1\) bounded after rescaling the parameter, apart from \(O_{d,\deg\Gamma}(1)\) endpoint intervals of \(L_0\)-width \(O(U^{-2})\) before normalization. Norm spacing costs \(O(1)\) values at each endpoint. On any graph subinterval of relative length \(\lambda\), the divided-difference upper bound for the absolute norm is \(O_{d,\deg\Gamma}(U^{2I_0}V^{2J_0}\lambda^{M_0})\). Taking \(\lambda=c_{d,\deg\Gamma}(U^{2I_0}V^{2J_0})^{-1/M_0}\) forces vanishing and a proper curve cut, costing \(O_{d,\deg\Gamma}(1)\) points. Since \(I_0/M_0\to1/2\), \(J_0/M_0\to0\), this gives \(N^{t_3/2+o(1)}\). Hence the interval costs
\[
 N^{\min(t_2/4,t_3/2)+o(1)}\le N^{[T]_+/10+o(1)}
\]
in full affine rank, using \(2t_2+t_3\le\sum_i t_i\); the lower ranks satisfy the latter bound by E5.

On the core \(u(\theta)\) the first coordinate along \(\nu\) is \(\alpha\cos(\theta-\theta_0)\). The section imposes \(|\alpha\cos(\theta-\theta_0)|\ll e\), confining the phases to \(O(1)\) arcs of length \(O((e/\max(\alpha,e))^{1/2})\). Cover these arcs by \(B\)-intervals. Take \(b=b_*+\epsilon,\ b_*=\max(a/2,(1-a-y)/2)\), then \(\epsilon\downarrow0\). Since \(b_*\ge(a-\beta)/2\), this gives
\[
 p\le b_*-(a-\beta)/2+[3/2-3b_*-a-y]_+/10+o(1).
\]
The error is uniform by first fixing \(\epsilon>0\) independently of all the parameters. For \(y\le1/4\) the bracket equals \((a+y)/2\), and for \(y\ge1/4\), \(b_*=3/16\) and the bracket is at most \(5/16\).

Right multiplication by \(\mathbf k\) preserves \(\Pi,\Pi^\perp\). The orthogonal projection of its unit core onto \(\langle\nu,\nu\mathbf k\rangle\) is a circle of radius \(\alpha\), since the projected cosine and sine coordinates are orthogonal of equal amplitude. At \(n\cdot z=0\), \(|(\nu\mathbf k)\cdot q|\) therefore differs from \(\alpha\) by \(O(e)\). The integral \((n\mathbf k)\cdot z\) lies at the first place in two intervals of length \(O(|n^+|R_+e)\), and at the second in an interval of length \(O(|n^-|R_-)\). Norm spacing gives \(O(1+hR_+R_- e)\) values, each fixing a second independent linear equation and hence costing \(N^{o(1)}\) by E5. This gives \(p\le1/8+y+o(1)\). Its intersection with \(53/160-9y/20\) occurs at \(y=33/232,\ p=31/116\), proving (1). Any linear hyperplane containing a subset of linear rank three is its \(K\)-span with an integral normal, and lower linear rank costs \(N^{o(1)}\). \(\square\)

[PROVED] Let \(\mathcal C\) be the coarse caps of radius \(e=N^{-3/8}\) on a maximal \(e/2\)-separated net. For each \(y\in D_t\) choose one doubled shell lift \(z_y\). Write \(m_c=|D_t\cap c|\), \(M_7=\sum_{c\in\mathcal C}m_c^7\). Uniformly in the representatives,
\[
 \sum_{c\in\mathcal C}
 \#\{(y_1,\ldots,y_7)\in(D_t\cap c)^7:
       \dim_K\langle z_{y_1},\ldots,z_{y_7}\rangle\le3\}
 \ll N^{81/32+o(1)}.                                                 \tag{2}
\]
The same estimate holds when each slot ranges over all signed shell lifts of its state. In particular the products in either I2 endpoint arising from seven lifts of linear rank at most three have cardinality at most \(N^{21/8-3/32+o(1)}\).

*Proof.* The fibre of any state is in its linear Hopf two-plane, with \(N^{o(1)}\) shell points by E5. It suffices to count configurations using first pairs and triples of lifts, multiplying the corresponding state counts by such fibre bounds. The pair estimate in the proof of \(\texttt{mixed_minors.md}\) (5), including the \(O(N)\) diagonal, gives \(\sum_c m_c^2\ll N^{5/4+o(1)}\), by bounded cap overlap. In rank at most two a linearly independent pair fixes a linear plane costing \(N^{o(1)}\) for every remaining lift. In rank one an initial lift fixes the line and the same bound holds. Thus these ranks cost \(N^{5/4+o(1)}\).

In rank three an independent triple fixes a unique homogeneous hyperplane with primitive normal \(n\) up to units. For \(y=\log_N h(n)\ge1/4\), the first pair costs \(N^{5/4+o(1)}\), the third slot \(N^{13/32+o(1)}\) by F4 with S4al at the parent scale, and the remaining four at most \(N^{7/8+o(1)}\) by (1). There are a bounded number of choices of triple indices. Their exponent is \(5/4+13/32+7/8=81/32\).

For \(y\le1/4\) group \(y,\beta\) into intervals of length \(1/\log N\). Up to units the normals in a height bin number \(O(N^{4y})\): a power of \(1+\sqrt2\) balances both lengths to \(O(N^{y/2})\), and each of four coefficients then has \(O(N^y)\) possibilities in \(O\). For the fixed normal, left multiplication by \(x\) followed by right multiplication by \(\mathbf k\) is a symmetric orthogonal involution with negative eigenspace \(\Pi\). Its inner product on \(\nu\) is \(-x\cdot\pi(\nu)\). Thus \(2|P_\Pi\nu|=|x+\pi(\nu)|\). The parent centres in the \(\beta\)-bin lie in a cap of radius \(O(N^{-\beta})\) about \(-\pi(\nu)\), with \(O(N^{2(a-\beta)})\) choices by net separation. The mass bound in (1) applies because the Bloch cap of radius \(e\) lifts into \(|P_{\Pi^\perp}q|\le e/2\) by the same projection identity. By (1) the seven-slot exponent in the bin is at most
\[
 4y+2(a-\beta)+7\bigl(53/160-9y/20-(a-\beta)/2\bigr)
 \le 371/160+17y/20\le81/32 .
\]
Summing the bins proves (2), including tuples with repeated lifts. \(\square\)

[PROVED] With \(m_c,M_7\) as in (2), let \(m_{\rm bad}\) count ordered parent septuples with at least one \(K\)-dependent four-subset of their lifts. Then
\[
 m_{\rm bad}\ll N^{251/96+o(1)}+N^{-79/13920+o(1)}M_7 .             \tag{3}
\]

*Proof.* With \(\gamma=131/480\), the parents with \(m_c\le N^\gamma\) contribute at most \(N^{5\gamma}\sum_c m_c^2\ll N^{251/96+o(1)}\). In a fixed heavier parent and a marked four-subset, expose its first three points. If their rank is three, the last slot is in their hyperplane, of mass at most \(N^{31/116+o(1)}\) by (1). If their rank is smaller, one of the three belongs to the linear span of at most two earlier exposed points, costing \(N^{o(1)}\) by E5. In all cases the count in the parent is \(O(m_c^6 N^{31/116+o(1)})\). Sum over four-subsets and heavy parents using \(\gamma-31/116=79/13920\). \(\square\)
