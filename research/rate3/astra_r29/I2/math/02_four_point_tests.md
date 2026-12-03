[PROVED] Use (1) of \(01\). Put \(P=13/32\), \(Q=127/335\), and let \(n_c=\#(D_t\cap c)\) for the coarse net caps. Uniformly for fixed \(C>0\),
\[
 \sup_x \#(D_t\cap B(x,Cr))\le N^{P+o(1)},\qquad
 \sup_x \#(D_t\cap B(x,Ce))\le N^{Q+o(1)}.                         \tag{5}
\]
For \(\rho\in\{r,e,N^{-1/2}\}\),
\[
 \#\{(y,v)\in D_t^2:0<|y-v|\le C\rho,\ S_{yv}=S\}
 \ll N^{1+o(1)} S\rho^2,\qquad
 \sum_{c\in\mathcal C_\rho} n_c^2\ll N^{1+o(1)}+N^{2+o(1)}\rho^2 .   \tag{6}
\]
Here \(\mathcal C_\rho\) has radius \(\rho\) and maximal \(\rho/2\)-separated centres.

*Proof.* Use F4, \(04\), with checked S4al at \(3/8\), and F3, \(09\), at \(2/5\). For distinct pairs, \(0<D\ll S\rho^2\), \(0<D'\le2S\). Distinct possible values, including comparison with zero, have first-place spacing \(\ge 1/(2S)\) by the integral norm. Thus there are \(O(S^2\rho^2)\) nonzero values. The binary norm and midpoint arguments of \(01\) cost \(N^{o(1)}N/S\) per value. Sum over \(S\), include \(O(N)\) diagonals and use bounded overlap. \(\square\)

[PROVED] For two disjoint pairs of slots form
\[
 L_{ab,uv}=S_{ab}S_{uv}\,|\mathcal N(d_{ab}-d_{uv})|.
\]
The contribution to \(T^\circ_{7,j}\) with some \(L_{ab,uv}\le N^b\), \(b\ge0\), is at most \(N^{B_j+b+o(1)}\), where
\[
\begin{array}{c|ccccc}
 j&1&2&3&4&5,6,7\\\hline
 B_j&6/5+3Q&5/4+3Q&5/4+P+2Q&5/4+2P+Q&5/4+3P .
\end{array}                                                        \tag{7}
\]
In particular \(b=1/8\) gives a saving of at least \(1/32\) for every \(j\).

*Proof.* Fix the cell partition of the slots. Among the marked pairs order the levels \(S_1\le S_2\). If the four endpoints use one cell put \(\rho=e\), otherwise put \(\rho=r\). Equation (6) counts the first pair by \(N^{1+o(1)}S_1\rho^2\). Given its defect \(d_1\), the second defect satisfies
\[
 \lambda=S_2(d_2-d_1)\in A,\quad |\mathcal N\lambda|\le N^b S_2/S_1 .
\]
For \(|\lambda|,|\lambda'|\ll N\), there are \(O((1+B)\log(2N))\) possible \(\lambda\) of norm of absolute value at most \(B\ge1\) by separating zero, grouping \(|\lambda'|\asymp V\) dyadically and using first-place spacing \(\gg1/V\) in \([-B/V,B/V]\). At fixed \(\lambda\) the second pair costs \(N^{o(1)}N/S_2\) by \(01\). The four slots thus cost \(N^{2+b+o(1)}\rho^2\), with \(O(1)\) parent caps per choice. If they meet \(k\) distinct cells, the remaining three slots cost \(N^{(j-k)P+(3-j+k)Q+o(1)}\) by choosing a representative in each as-yet-unoccupied cell and filling the specified cells. Maximize with \(1\le k\le\min(4,j)\) and \(j-k\le3\). Since \(0<P-Q<1/20\), this gives (7). \(\square\)

[PROVED] Set \(X_i=(\sqrt2)^t y_i\in A^3\). For three distinct anchors \(a,b,c\), put
\[
 l=(X_b-X_a)\times(X_c-X_a),\qquad I=(l_1,l_2,l_3)\subset A,\qquad
 V_i=l\cdot(X_i-X_a).
\]
Set \(h_i=1\) when \(V_i=0\), and \(h_i=\mathrm N((V_i) I^{-1})\) otherwise, with absolute ideal norm. Write \(k\in\{1,2,3\}\) for the number of critical cells among the anchors. The contribution to any \(T^\circ_{7,j}\) having a triple of this type with \(\prod_{i\notin\{a,b,c\}} h_i\le N^b\) is at most
\[
 N^{A_k+b+o(1)},\qquad
 (A_1,A_2,A_3)=(6/5+Q,\ 6/5+P,\ 5/4+P).                          \tag{8}
\]
In particular \(b=15/16\) saves at least \(1/32\).

*Proof.* Three distinct points of a real sphere are noncollinear. Both-place coordinates are \(O(\sqrt N)\), and all \(V_i\) are algebraic integers of polynomial height. With the anchors fixed, the zero flags and four positive norms of product at most \(N^b\) have \(N^{b+o(1)}\) choices by the integer divisor bound. For any given norm \(n\), an integral ideal of norm \(n\) divides \((n)\), hence has \(N^{o(1)}\) choices. Each choice fixes \((V_i)\) in the nonzero case. With polynomial bounds at both places this gives \(O(\log N)\) generators as in \(01\). For fixed \(V_i\), the point \(X_i\) lies on a plane of its ternary sphere of squared radius \(N\). If the fibre has at least three points, they span that plane. The completion of squares and binary ideal divisor bound of E5, with a zero fourth coordinate and squared norm \(n_{2t}=N\), give \(N^{o(1)}\) points. This also bounds a zero-determinant fibre. For the anchors use (6) with \(e\) if two are in one cell and with \(r\) otherwise. After this pair there are \(O(1)\) possible coarse caps. Bound the third slot by (5), at \(e\) if \(k=1\) and at \(r\) otherwise. \(\square\)

[PROVED] On the tree-diameter sector one has
\[
 T^\circ_{7,j}\big[\max_{i,l}s_{il}\le17t/20\big]
 \le N^{21/8-\eta_j+o(1)},\qquad
 320(\eta_1,\ldots,\eta_7)=(49,43,37,31,25,19,3).                    \tag{9}
\]

*Proof.* Put \(u=17/20\). At diameter \(2s\), let \(m\) be the midpoint of a diameter segment. Every slot vertex lies in \(B(m,s)\), by projection onto that segment. Since its endpoints lie in \(B(o,t)\), \(d(o,m)\le t-s\). There are \(O(N/2^s)\) choices for \(m\). Rotate by the inverse of a word sending \(o\) to \(m\). All slots now lie in one parity ball about \(o\) of depth at most \(s\) (their vertex distances have the same parity). The rotated parent caps still have bounded overlap and the critical cells still have diameter \(O(e)\).

If \(j\le6\), start with a distinct pair from one critical cell, using \(\rho=e\). For \(j=7\) use any pair and \(\rho=r\). At the rotated depth, (6)'s distinct-pair calculation, summed over the relative levels, gives \(\ll 2^{2s}\rho^2 N^{o(1)}\) pairs, with the bounded word stabilizer included. After summing over midpoints, this costs \(\le N^{1+u+o(1)}\rho^2\). Enlarge the suffix depth to \(ut+O(1)\) of the required parity. For each remaining slot (5)'s F4 profile \(11/16-3a/4\) at the effective scales \(a=(3/8)/u,(2/5)/u\in(3/8,1/2)\) gives the exponents
\[
 P_u=11u/16-9/32=97/320,\qquad Q_u=11u/16-3/10=91/320 .
\]
The additional exponents are \((j-1)P_u+(6-j)Q_u\) for \(j\le6\), and \(5P_u\) for \(j=7\). The first pair fixes \(O(1)\) possible parent caps. Sum over the cell patterns and \(s\). \(\square\)

[PROVED] For any nonempty forest \(G\) on a subset of the slots, omit isolated vertices. Write \(v\) for its number of vertices, \(k\) for their number of critical cells, and put
\[
 W_G=\left(\prod_{C\in\pi_0G}\frac{N}{\max_{i,l\in C}S_{il}}\right)
       \prod_{il\in E(G)}H_{il},\qquad
 E(j,v,k)=(j-k)P+(7-v-j+k)Q.
\]
For any fixed \(b\ge0\), the contribution with \(W_G\le N^b\) at these indices is
\[
 \ll N^{b+E(j,v,k)+o(1)}.                                          \tag{10}
\]
*Proof.* Fix all dyadic levels. The number of possible products is at most \(N^b/\prod_C(N/\max S_{il})\). Each fixes the norms and relative words on the forest up to \(N^{o(1)}\) choices by (1). Thus it fixes all relative words within each component up to the same loss. Start each component at a diameter pair and use the midpoint multiplicity in (1). The factors cancel. Choose the remaining slots using (5) as in (7). \(\square\)
