[PROVED] Let \(K=\mathbb Q(\sqrt2),\ O=\mathbb Z[\sqrt2],\ N=2^j,\ c=3/8,\ e=N^{-c}\). Write \(z=2w=X+\sqrt2Y\), with \(w\) a signed shell numerator of Appendix E, \(X,Y\in\mathbb Z^4\), \(|z^\pm|=R_\pm=2\sqrt{n_j^\pm}\asymp R=N^{1/4}\). Fix \(\Pi\in{\rm Gr}_2(\mathbb R^4)\). Let \(\mathcal T\) be the set with \(|P_{\Pi^\perp}z^+|\le C R_+ e\). Identify its subsets with subsets of \(\mathbb Z^8\) by \(z\mapsto(X,Y)\). For nonempty \(P\subset\mathcal T\) let
\[
 \Gamma=\sum_{z,z'\in P}\mathbb Z(z-z'),\qquad
 r={\rm rk}_{\mathbb Z}\Gamma,\quad d=\dim_K K\Gamma,\quad
 H={\rm covol}_{\mathbb R\Gamma}(\Gamma)
\]
with the Euclidean metric in \((X,Y)\) and the \(K\)-span taken in \(K^4\). If the projected phase in \(\Pi\) ranges over an arc of length \(O(N^{-p})\), \(0\le p\le c\), put \(s_k\) equal to the sum of the \(k\) smallest entries of \((p,2p,c,c)\), \(s_0=0\). For \(r>0\) there are integral affine coordinates on \(P\) as in rational_sections (5)–(8) with widths \(W_1\ge\cdots\ge W_r\ge2\) satisfying, for \(V=\prod W_i\),
\[
 V\ll \min\left\{R^rN^{-s_{(r-4)_+}}/H,\ 
 R^r H N^{-s_d},\ 
 R^r N^{-(s_d+s_{r-d})/2}\right\}.                                 \tag{1}
\]
If \(P\subset z_0+\Gamma_0\) and \({\rm rk}\,\Gamma_0=r\), \(\Gamma_0\subset\mathbb Z^8\), (1) holds also with \(H={\rm covol}(\Gamma_0)\).

*Proof.* Use a lattice basis \(B\) with eight rows and \(r\) columns, for \(\Gamma\) or \(\Gamma_0\). Its entries and its left inverse on the span can be chosen of polynomial height. Indeed project injectively onto \(r\) ordinary coordinate axes using independent differences. The image lattice has index \(O(R^r)\) in \(\mathbb Z^r\) by those differences. A triangular integer basis from successive coordinate gcd's with the off-diagonal entries reduced modulo the diagonal entries has entries \(O(R^r)\). Lift by solving in the independent difference columns. The maximal minors of \(B\) have absolute value \(\le H\), by the Gram determinant. In coordinates \((X-X_0,Y-Y_0)=B t,\ t\in\mathbb Z^r\), write \(B^\pm=B_X\pm\sqrt2 B_Y\). Each stack of \(r\) rows from \(B^+,B^-\) has determinant in \(O\), of both-place size \(O(H)\) by expansion in the original minors.

At the plus place the differences have an enclosing ellipsoid with semiaxes \(O(R_+N^{-b})\), \(b=p,2p,c,c\). Indeed the projected radius on the unit sphere equals \(1+O(e^2)\), giving radial variation \(O(N^{-2p}+e^2)\); the tangent width is \(O(N^{-p})\). Use radius \(O(R_-)\) at the second place. The section of the resulting eight-dimensional ellipsoid (with a fixed factor dilation) by the direction of the concatenated columns has \(r\)-volume at most the product of the \(r\) largest semiaxes times a constant, by the min-max characterization of singular values restricted to a subspace. The concatenated embedding is a fixed invertible real linear change of the ambient coordinates. Hence the \(t\)-ellipsoid volume is \(\ll R^r N^{-s_{(r-4)_+}}/H\).

Select \(d\) independent rows from \(B^+\) and \(r-d\) from \(B^-\) completing them to rank \(r\); this is possible since the combined map is injective and each block has rank \(d\). The chart determinant \(\Delta\ne0\) satisfies \(1\le|\Delta\tau\Delta|,\ |\tau\Delta|\ll H\), where \(\tau(\sqrt2)=-\sqrt2\). Projected onto the \(d\) physical coordinates, the physical ellipsoid has volume \(O(R^dN^{-s_d})\) by the exterior power norm. The selected conjugate coordinates have volume \(O(R^{r-d})\). An enclosing ellipsoid in the joint chart differs in volume from the product by at most a dimension constant. Pull back to \(t\), giving \(\ll R^r N^{-s_d}/|\Delta|\); the conjugate chart gives \(\ll R^r N^{-s_{r-d}}/|\tau\Delta|\). Take the smaller bound and use their geometric mean and \(|\Delta|^{-1}\ll H\).

For the smallest-volume ellipsoid so obtained, take independent integer dual rows of successively minimal lengths \(\lambda_i\) in its support norm. Their product is \(O_r({\rm vol})\): in an orthonormal flag for the successive minima of the transformed row lattice, divide coordinates by their corresponding minima; the last nonzero coordinate index places each nonzero vector outside the preceding flag, so its rescaled length is at least one. The half-unit ball packing bound proves the product inequality. A nonzero row has a nonzero integer pairing with a point difference, hence \(\lambda_i\gg1\). Use its integral values as coordinates with widths \(\max(2,C_r\lambda_i)\), ordered by size. The charts, inverse semiaxes, rows and inverse row charts have polynomial heights or polynomial real norms as applicable, by the lower bounds on the nonzero minors, the fixed powers in the widths, and Cramer's rule on integer row matrices. This gives (1). \(\square\)

[PROVED] Uniformly over all rational affine flats \(L\) in the restriction of scalars \(\mathbb A^8_\mathbb Q\),
\[
\begin{array}{c|c}
\dim_{\mathbb Q} L &\#(L\cap\mathcal T)\ \le\\ \hline
 \le2 & N^{o(1)}\\
 3 & N^{3/16+o(1)}\\
 4 & N^{13/64+o(1)}\\
 5 & N^{53/160+o(1)} .
\end{array}                                                         \tag{2}
\]
For points with actual \(r=5,\ d=4\) the last exponent can be replaced by \(89/272\). A four-flat on which the normalized embeddings satisfy \(z^-/R_-=A z^+/R_+\), \(A\in{\rm O}(4)\), costs \(N^{1/8+o(1)}\).

*Proof.* Work on the affine span of the points. For \(d\le2\) use E5. For \(r=d=3\), (1) and slicing by the narrowest integer coordinate, with E5 on its real plane fibres, give per arc
\[
 N^{o(1)}N^{1/4-s_3/6}.
\]
For a similarity four-flat, nonzero triple wedges of physical differences have length \(\gg1\). Indeed a nonzero coordinate minor of a triple wedge and its conjugate have product of modulus at least one, and the two exterior vectors have lengths in the ratio \((R_-/R_+)^3\). On an arc of length \(b_0 N^{-1/8}\) the three largest unnormalized widths have product \(O_C(R^3(b_0 N^{-1/8})^3 e)\) for large \(N\), which is \(O_C(b_0^3)\). Choose \(b_0>0\) sufficiently small. The triple wedges vanish, so E5 bounds the arc occupancy by \(N^{o(1)}\). This gives per phase interval of length \(O(N^{-p})\) the bound \(N^{(1/8-p)_++o(1)}\).

For actual \(r=4,\ d\ge3\), outside the proportional case, the rational quadrics of rational_sections (5) give either one geometrically integral quartic, costing \(N^{o(1)}(W_2W_4)^{1/2}\le N^{o(1)} V^{1/4}\), or at most two geometric linear-section components. In the latter case rational points on each component are contained in a rational affine flat of dimension at most three: four independent differences of rational vectors would have real rank four. Use the preceding lower-rank bounds. With \(s_d+s_{4-d}\ge \min(s_4,s_3+s_1)=s_3+s_1\), all sets of rank at most four on one arc thus cost at most \(N^{D(p)+o(1)}\), where
\[
 D(p)=\max\left(0,\ 1/4-s_3/6,\ (1/8-p)_+,\ 1/4-(s_3+s_1)/8\right).
                                                                    \tag{3}
\]
This gives \(D(0)=13/64\).

Suppose \(r=5,\ d=4\). Write \(H=N^u\) for the actual difference lattice. Without phase restriction, (1) and rational_sections (6) give exponent at most \(\max(1/8,1/2-2u/5)+o(1)\), since any exceptional slice is a similarity four-flat. Partition into \(O(N^p)\) phase arcs. In arcs of full rational rank five use (1) with the original lattice, giving \(V\ll N^{5/4-3p-2c+u}\); in the others use (3). After including the exceptional graph slice on each full-rank arc the resulting exponent is at most
\[
 \max\bigl(p+D(p),\ 1/5+2u/5-p/5\bigr)+o(1).
\]
Taking the minimum with the unrestricted bound gives
\[
 \max\bigl(p+D(p),\ 7/20-p/10\bigr)+o(1).
\]
At \(p=31/136\in[c/2,c]\), \(s_1=p,\ s_3=p+2c,\ D(p)=5/32-p/4\).
Then \(p+D(p)=7/20-p/10=89/272\). For \(r=5,\ d\le3\) all points are on a single real affine hyperplane and hyperplanes (1) gives \(53/160\). This proves (2). \(\square\)

[PROVED] Let \(P\subset\mathcal T,\ |P|\ge N^{c-\delta}\), \(0\le\delta<7/160\) fixed. Uniformly, for all sufficiently large \(j\),
\[
 d=4,\qquad 6\le r\le8,\qquad
 \begin{array}{c|c}
 r & \log_N H \\ \hline
 6 & [\,7/160-3\delta-o(1),\ 113/160+3\delta+o(1)\,]\\
 7 & \le 23/32+7\delta/4+o(1)\\
 8 & \le 13/20+8\delta/5+o(1).
 \end{array}                                                        \tag{4}
\]
In rank eight \(H=[\mathbb Z^8:\Gamma]\). For \(b<7/160-\delta\), deletion of any union of \(O(N^b)\) rational affine five-flats removes \(o(|P|)\). At least \((|P|-N^{53/160+o(1)})/7\) disjoint septuples can be chosen with six rationally independent differences from their first point.

*Proof.* Equations (2) and hyperplanes (1) give \(r\ge6,\ d=4\). In ranks seven and eight apply rational_sections (8) to (1) with \(p=0\). The volume exponents before division by \(H\) are respectively \(7/4-c=11/8,\ 2-2c=5/4\); subtract \((c-\delta)r/(r-3)\). For rank six put \(H=N^u\), fix \(0<p<7/160-\delta\) and partition into \(O(N^p)\) arcs. Rank-deficient arcs cost at most \(N^{p+53/160+o(1)}=o(|P|)\) by (2). In a full-rank arc, \(s_2=3p,\ s_4=3p+2c\). By (1) and (8), summing over all full-rank arcs,
\[
 |P|-o(|P|)\ll N^{o(1)}\min\bigl(N^{3/4-(u+p)/2},\
                                      N^{3/8+(u-p)/2}\bigr).
\]
Thus \(p-2\delta-o(1)\le u\le3/4-p+2\delta+o(1)\). Take \(p\uparrow7/160-\delta\) after the uniform limsup. The deletion estimate follows by summation of (2). Select seven affinely independent points and remove them until the remaining set lies in a five-flat. Its cardinality is \(O(N^{53/160+o(1)})\). \(\square\)

[PROVED] Let \(V\subset K^4\) be a rational six-dimensional direction space with \(KV=K^4\). Put \(H_0={\rm covol}(V\cap O^4)\) in the \((X,Y)\) metric, \(U=V\cap\sqrt2V\), \(N^y=D(U\cap O^4)\) in the notation of hopf_index (4), and \(N^s=\max(1,\|A\|)\) for the map \(A\) of hyperplanes (2). Then
\[
 N^{y+s}\ll H_0^2,\qquad
 H_0\le N^b,\ 0\le b<1/8\quad\Longrightarrow\quad
 \sup_{z_0}\#\big((z_0+V)\cap\mathcal T\big)\le N^{1/4+b+o(1)}.       \tag{5}
\]
In the rank-six row of (4),
\[
 \log_N H\ge \log_N H_0\ge1/8-\delta-o(1),\qquad
 s\ge 3/32-7\delta/4-o(1),\qquad y+s\ge1/4-2\delta-o(1).             \tag{6}
\]

*Proof.* The \(K\)-plane \(U\) has rational dimension four since \(V+\sqrt2 V=K^4\). Take an \(O\)-basis \(u_1,u_2\) of its integral lattice. The corresponding four-vector integer basis extends by \(v_1,v_2\) to \(V\cap O^4\), by saturation. At either place let \(P_\pm\) be the two by two matrix of the projected \(v_i^\pm\) in orthonormal coordinates perpendicular to \(U^\pm\). The integral norm of \(\det_K[u_1,u_2,v_1,v_2]\ne0\) gives
\[
                   N^y|\det P_+\det P_-|\ge1 .
\]
Under the fixed concatenated embedding the first four lattice vectors have joint volume \(\asymp N^y\) in \(U^+\oplus U^-\). The projected remaining pair has joint squared area \(\det(P_+^tP_++P_-^tP_-)\). With \(\lambda_1\ge\lambda_2>0\) the singular values of \(P_-P_+^{-1}\), block volume factorization gives
\[
 H_0^2\asymp N^{2y}|\det P_+\det P_-|
       (\lambda_1+\lambda_1^{-1})(\lambda_2+\lambda_2^{-1}).
\]
Since \(A=(R_+/R_-)P_-P_+^{-1}\), this proves the first inequality. The separation proof of hyperplanes (3) gives \(O(N^{o(1)}(1+N^{1/4+(y+s)/2}))\) whenever \(N^{1/4+(y+s)/2}e=O(1)\); constants in (5) preserve this for \(b<1/8\). For (6), applying hyperplanes (2),(3) along any subsequence with a fixed exponent gap in the contrary direction gives \(|P|=o(N^{c-\delta})\); \(H/H_0\) is a positive integer. \(\square\)

[PROVED] Under the richness hypothesis of (4) put \(M=|P|\) and \(0\le b<3/56-3\delta/7\). Except for a fraction
\[
 O\big(N^{-7/160+\delta+o(1)}+N^{-3/4+14b+6\delta+o(1)}\big)           \tag{7}
\]
of the ordered septuples in \(P^7\), the six differences from the first point are rationally independent, span \(K^4\) over \(K\), and their saturated rational difference lattice has covolume \(>N^b\).

*Proof.* The first failure of rational independence of successive differences costs at most \(6N^{53/160+o(1)}M^6\) tuples by (2). Failure of \(K\)-independence among the first four differences costs \(O(N^{53/160+o(1)}M^6)\) by hyperplanes (1). There are \(N^{8b+o(1)}\) rational six-planes of covolume \(\le N^b\) as an upper bound: in each saturated lattice choose independent integer vectors of length product \(O(N^b)\) by the successive-minima packing proof of (1) applied to the Euclidean lattice itself. Every length is \(\ge1\), and counting vectors in dyadic bins of radii \(T_i\) costs \(O(\prod_i T_i^8)\). There are \(N^{o(1)}\) bins. Fix the first point. By (5), each such direction of full \(K\)-span gives \(\le N^{1/4+b+o(1)}\) possibilities for each remaining point in that translate. Divide by \(M^7\) and use \(M\ge N^{c-\delta}\). \(\square\)
