[PROVED] Put \(A=\mathbb Z[\sqrt2]\), \(K=\mathbb Q(\sqrt2)\), and denote conjugation on \(K\) by a prime. For \(E=a+b\sqrt2,F=c+d\sqrt2\in A\), put
\[
 J(E,F)=|ad-bc|=\frac{|E'F-EF'|}{2\sqrt2}.
\]
Fix \(C\ge1\). For \(0<\rho\le1\), \(1\le S_1\le S_2\le N\) and \(h\in\mathbb Z_{\ge0}\),
\[
 \#\{(D_1,D_2)\in (A\setminus\{0\})^2:\ |D_i|\le C S_i\rho^2,\ |D_i'|\le C S_i,\ J(D_1,D_2)=h\}
 \ll_C S_1 S_2\rho^2 N^{o(1)}.                                      \tag{1}
\]

*Proof.* Nonemptiness gives \(1\le |D_iD_i'|\le C^2 S_i^2\rho^2\). Choose a power \(u\) of \(1+\sqrt2\) with \(\rho^{-1}\le u<(1+\sqrt2)\rho^{-1}\). Multiplication by \(u\) is unimodular on \(A\). Both embeddings of \(uD_i\) are \(O_C(S_i\rho)\). Their coefficient vectors \(v_i\in\mathbb Z^2\) thus satisfy \(0<\|v_i\|_\infty\le K_i\asymp_C S_i\rho\), \(1\le K_1\le K_2\), and \(J(D_1,D_2)=|\det(v_1,v_2)|\). Write \(v_1=fv\) with \(v\) primitive, \(f\ge1\), \(H=\|v\|_\infty\le K_1\). There are \(O(H)\) choices of \(v\) at height \(H\). For each integer \(n\), solutions of \(\det(v,v_2)=n\) lie on one progression of step \(v\), giving \(O(K_2/H)\) choices. For \(h=0\), sum \(O(H)(K_1/H)O(K_2/H)\) over \(H\). For \(h>0\), \(f\mid h\) and \(n=\pm h/f\). Summing \(O(H)\tau(h)O(K_2/H)\) gives \(O(K_1K_2\tau(h))\). For \(\epsilon>0\), \(s+1\le p^{\epsilon s}\) if \(p\ge 2^{1/\epsilon}\), and \(\sup_{s\ge0}(s+1)p^{-\epsilon s}<\infty\) for each smaller prime. Thus \(\tau(h)\ll_\epsilon h^\epsilon\). Since \(h\le2K_1K_2\ll_C N^2\) whenever represented, (1) follows. \(\square\)

[PROVED] For \(N=2^t\), take the parity-ball representatives \(g_y\) of distinct \(y=g_y\mathbf k\in D_t\). For an edge \(e=ab\) put \(S_e=2^{d(g_{y_a}o,g_{y_b}o)/2}\), \(D_e=S_e(1-y_a\cdot y_b)\). For the endpoint patterns \(j\in\{1,7\}\) of I2 (11), let \(T_j(\mathcal H)\) count the ordered septuples, with their parent cap, having two vertex-disjoint edges \(e,f\) with \(J(D_e,D_f)\in\mathcal H\subseteq\mathbb Z_{\ge0}\). The bound also holds after removing all restrictions of (11) except distinct states and the parent and critical cell conditions. With
\[
 (c_1,p_1)=(2/5,127/335),\qquad(c_7,p_7)=(3/8,13/32),
\]
one has
\[
 T_j(\mathcal H)\ll |\mathcal H|\,N^{2-2c_j+3p_j+o(1)}.             \tag{2}
\]
In particular, for \(b_1=8917/32160, b_7=7/48\),
\[
 T_j([0,N^{b_j}]\cap\mathbb Z)\ll N^{251/96+o(1)}=N^{21/8-1/96+o(1)} .   \tag{3}
\]

*Proof.* Fix \(e,f\), their levels \(S_1,S_2\), and write \(\rho=N^{-c_j}\). Each pair has diameter \(O(\rho)\). The relative rotation takes \(\mathbf k\) to a vector with coordinates in \(S_i^{-1}A\), since each costly gate increases the Bloch denominator by at most \(\sqrt2\), and the cost is \(2\log_2 S_i\). Thus \(D_i\in A\setminus\{0\}\), \(0<D_i\ll S_i\rho^2\), \(0<D_i'\le2S_i\). The last bound follows from orthogonality at the conjugate embedding. For the signed lift \(a/\sqrt{S_i}\) of the relative word, Appendix E gives \(2a\in A^4\) and \(a\cdot a=S_i\). The Hopf identity gives
\[
 |2a_1+2ia_2|^2=2D_i,\qquad |2a_0+2ia_3|^2=4S_i-2D_i .
\]
The ideal of each nonzero left-side factor divides the ideal of the prescribed squared modulus in \(K(i)\), of polynomial absolute norm. The ideal divisor bound of E5 gives \(N^{o(1)}\) possible ideals. Generators of one such ideal of the given relative norm differ by units of modulus one at both complex places, a finite set by lattice discreteness. A zero squared modulus gives just the zero factor. Hence a fixed \(S_i,D_i\) permits \(N^{o(1)}\) relative words \(q\). For a pair \(g,gq\) of absolute words of depth at most \(t\), \(g^{-1}o\) lies within distance \(t-\log_2 S_i\) of the midpoint of \([o,qo]\), since its distances to both endpoints are at most \(t\). The degree-three tree and bounded vertex stabilizer give \(O(N/S_i)\) choices of \(g\).

Apply (1) at fixed \(h\in\mathcal H\), interchanging \(e,f\) if necessary. The four marked slots contribute at most
\[
 N^{o(1)}(S_1S_2\rho^2)(N/S_1)(N/S_2)=N^{2+o(1)}\rho^2.
\]
The first marked point specifies \(O(1)\) parent caps by bounded overlap and its unique nearest-centre critical cell by fixed ties. For \(j=1\) each remaining point lies within \(O(N^{-2/5})\) of it, so F3, 09 (1), and bounded-dilation covering give \(N^{p_1+o(1)}\) choices per slot. For \(j=7\) each remaining point lies in the parent cap, giving \(N^{p_7+o(1)}\) choices by F4, 04, with S4al, \(p_7=11/16-3(3/8)/4\). Sum over \(h\), the \(O((1+t)^2)\) level pairs and the bounded number of marked slot choices. Finally \(2-2c_j+3p_j+b_j=251/96\). \(\square\)

[PROVED] For either I2 abstract graph in \(\texttt{models.md}\) (2), the \(\gg N^{21/8-o(1)}\) products there can simultaneously satisfy
\[
 J(D_e,D_f)\notin\mathcal H \quad(e,f\ {\rm vertex\text{-}disjoint})
\]
on their assigned witnesses, for any deterministic \(\mathcal H\) with \(|\mathcal H|\le N^{6/5-\delta}\), fixed \(\delta>0\).

*Proof.* The pool in \(\texttt{models.md}\) (2) has \(P=N^{6/5+o(1)}\) different labels, with a witness \(S,D\) of diameter at most \(N^{-2/5}\) for each. The pair \((S,D)\) determines the label \(H=|DD'|\). At each pair of levels, (1) with \(\rho=N^{-2/5}\) bounds the number of ordered witness pairs of any one mixed minor by \(N^{6/5+o(1)}\). Summing the \(O((1+t)^2)\) level pairs and the prescribed minors gives at most \(N^{12/5-\delta+o(1)}\) pairs. In the uniform injection the labels of two distinct edges are uniform on \(P(P-1)\) ordered pairs. Hence the expected fraction of septuples violating any marked-edge restriction is \(O(N^{-\delta+o(1)})\) by summing the bounded number of edge pairs. Add this exceptional fraction to those in the proof of \(\texttt{models.md}\) (2) before selecting the assignment. \(\square\)

[PROVED] In either endpoint pattern, order the seven distinct points and put \(X_i=(\sqrt2)^t y_i\in A^3\), \(d_{uv}=1-y_u\cdot y_v\). Choose \(k\in\{2,3,4\}\) distinct indices \(i\ge4\), each with a triple of distinct earlier indices \(a_i,b_i,c_i<i\). For \(a=a_i,b=b_i,c=c_i\) put
\[
 \ell_i=(X_b-X_a)\times(X_c-X_a),\quad
 I_i=(\ell_{i,1},\ell_{i,2},\ell_{i,3}),\quad
 V_i=\ell_i\cdot(X_i-X_a),\quad
 H_i=
 \begin{cases}1,&V_i=0,\\
 {\rm N}\bigl((V_i) I_i^{-1}\bigr),&V_i\ne0.
 \end{cases}
\]
Here \({\rm N}\) is the absolute ideal norm, and
\[
 V_i^2=N^3\det(d_{au}+d_{av}-d_{uv})_{u,v\in\{b,c,i\}}.             \tag{4}
\]
The septuples admitting such an ordering and triples with \(\prod_i H_i\le N^b\), \(b\ge0\), have total count
\[
 \ll N^{\,2-2c_j+(5-k)p_j+b+o(1)}.                                   \tag{5}
\]
If \(b\le251/96-2+2c_j-(5-k)p_j\), their count is at most \(N^{251/96+o(1)}\). At \(k=2\) these thresholds equal \(b_j\) from (3). In particular, septuples with five concyclic Bloch states cost at most \(N^{2-2c_j+3p_j+o(1)}\).

*Proof.* Integrality of \(X_i\) follows from the Bloch denominators. Each satisfies \(X_i\cdot X_i=N\) at both places. The dot products of the three differences equal \(N(d_{au}+d_{av}-d_{uv})\), proving (4) by the Gram determinant. Three distinct sphere points are noncollinear, so \(I_i\ne0\). Since \(V_i\in I_i\), each \(H_i\) is a positive integer. The possible ordered lists of \(k\) heights of product at most \(N^b\) number \(N^{b+o(1)}\) by the integer divisor bound. Fix one list, the ordering and the triples.

At a marked index the earlier points are fixed. For \(V_i\ne0\) the integral ideal \((V_i)I_i^{-1}\) divides \((H_i)\), so there are \(N^{o(1)}\) possibilities by E5's divisor bound. Each determines \((V_i)\). Both conjugates of \(V_i\) have magnitude \(O(N^{3/2})\) by the sphere radii, hence are \(\gg N^{-3/2}\) by the nonzero integral norm. For one ideal all generators differ by units of \(A\). There are \(O(\log N)\) possibilities in these ranges, since the logarithms of absolute values of units at one place form a discrete subgroup of \(\mathbb R\), with finite kernel by two-place lattice discreteness. Include \(V_i=0\) as one more value. For each value, the equation \(\ell_i\cdot(X-X_a)=V_i\) cuts an affine plane from \(K^3\). Its sphere points cost \(N^{o(1)}\) by E5's proof applied to \((0,X)\) with squared radius \(N\). Indeed, if the fibre contains at least three points, take two independent differences between three of them. Their coordinates are integral of polynomial height at both places. Cramer's rule and the completed binary norm of E5 give the bound for every integral point in the fibre.

The first two slots have mutual distance \(O(\rho)\), \(\rho=N^{-c_j}\). For their level \(S\) there are \(O(S^2\rho^2)\) nonzero defects by the balanced box in the proof of (1), each giving \((N/S)N^{o(1)}\) pairs by (2)'s proof. Sum over the levels for a total \(N^{2-2c_j+o(1)}\). The parent and the critical cell for \(j=1\) are fixed up to bounded choices. Insert the other five slots in order. Each unmarked slot costs at most \(N^{p_j+o(1)}\), and each marked slot at most \(N^{o(1)}\) by the plane fibres above. Summing the height lists and the boundedly many orderings and triples proves (5). For five concyclic points place them first, take indices four and five with the shared triple of the first three, and use \(V_4=V_5=0\). \(\square\)
