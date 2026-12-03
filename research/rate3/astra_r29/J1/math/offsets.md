[PROVED] Let \(O=\mathbb Z[\sqrt2]\), \(K=\mathbb Q(\sqrt2)\), \(H=O+O\mathbf i+O\mathbf j+O\mathbf k\), \(Q(u)=\bar u u\). Write \(N=2^j\), \(W=4n_j\), \(R_\pm=\sqrt{W^\pm}\asymp N^{1/4}\). Fix a totally positive \(D\in O\), with
\[
 h=\sqrt{\mathrm N D}=N^{33/232+o(1)},\qquad
 a=3/8,\qquad p=1/2+33/232-a=31/116 .
\]
Take \(U_+=N^{-a+o(1)}\sqrt{D^+}R_+\), \(U_-=\sqrt{D^-}R_-\), with \(D^\pm=N^{O(1)}\) after unit balancing. For \(Q(n)=D\), \(t\in O\), put
\[
 A_{n,t}=\#\{z\in H: Q(z)=W,\quad n\cdot z=t,\quad
 |t^\pm|, |((n\mathbf k)\cdot z)^\pm|\le U_\pm\}.
\]
Let \(A^*_{n,t}\) exclude \((n\cdot z,(n\mathbf k)\cdot z)=(0,0)\). Then
\[
 \sup_t\sum_{n\in H:Q(n)=D} A^*_{n,t}\ll N^{p+o(1)},\qquad
 0\le A_{n,t}-A^*_{n,t}\le \mathbf1_{t=0}N^{o(1)}.                 \tag{1}
\]
In the cap Hopf plane \(\Pi=\{q:xq=q\mathbf k\}\) the doubled shell with \(|P_{\Pi^\perp}z^+|\ll R_+N^{-a}\) and \(|P_\Pi n^+|/|n^+|\le N^{-a+o(1)}\) satisfies these scalar restrictions for a suitable \(U_+\).

*Proof.* Right multiplication by \(\mathbf k\) preserves \(\Pi\) and \(\Pi^\perp\). Cauchy–Schwarz gives the two first-place restrictions; the conjugate restrictions follow from the norms. Set
\[
 b=\bar n z=t+b_1\mathbf i+b_2\mathbf j+s\mathbf k,\qquad
 s=(n\mathbf k)\cdot z,\quad Q(b)=DW,\quad nb=Dz .
\]
For fixed \((t,s)\) there are \(N^{o(1)}\) possible \(b\). Indeed \(b_1^2+b_2^2=DW-t^2-s^2\); zero gives a singleton, and for a nonzero right side \(v\) the principal ideal of \(b_1+i b_2\) in \(K(i)\) divides \((v)\). The divisor bound in E5 and finiteness of units of absolute value one at both complex places give the claim. For \(t=s=0\) the original \(z\)'s lie in a two-plane, so E5 gives the second inequality of (1); equivalently this follows from the same binary norm count on that plane.

Fix \(b\) and define \(\mathfrak g=\prod_{\mathfrak q\mid D}\mathfrak q^{\min_i v_{\mathfrak q}(b_i)}\) using all four coordinates. The number of \(n\) with \(Q(n)=D\), \(b\in\bar n H\) is
\[
                     \ll N^{o(1)}\mathrm N\mathfrak g.                 \tag{2}
\]
For every \(\mathfrak q\mid D\) use the completion \(O_{\mathfrak q}\) with fraction field \(K_{\mathfrak q}\), uniformizer \(\pi\), and residue size \(q\). Choose \(c,d\in O_{\mathfrak q}\) with \(c^2+d^2=-1\). At odd residue characteristic the sets of squares and of negatives of one plus a square intersect, both having \((q+1)/2\) elements. A nonzero coordinate has unit derivative, so successive corrections modulo powers of \(\pi\) lift the solution. At \(\pi=\sqrt2\) take \(d=2+\sqrt2\), start at \(c=1\), and iterate \(c\mapsto c-(c^2+d^2+1)/(2c)\). The initial error \(8+4\sqrt2\) has valuation five; an error of valuation \(v\ge5\) becomes one of valuation \(2v-4>v\), and the iterates remain units.

The matrices
\[
 I=\begin{pmatrix}0&1\\-1&0\end{pmatrix},\qquad
 J=\begin{pmatrix}c&d\\d&-c\end{pmatrix}
\]
give \(\phi(\mathbf i)=I\), \(\phi(\mathbf j)=J\), \(\det\phi(u)=Q(u)\). Indeed \(I^2=J^2=-1\), \(IJ=-JI\), and quaternion conjugation maps to the adjugate. Half-sums and half-differences of the diagonal and off-diagonal entries recover the scalar and \(\mathbf i\) coefficients and the two combinations \(c u_2+d u_3,d u_2-c u_3\). The two-by-two system has determinant one. Hence
\[
 H(O_{\mathfrak q})\subseteq\phi^{-1}M_2(O_{\mathfrak q})
                  \subseteq \tfrac12 H(O_{\mathfrak q}),\qquad
 H(S)=S+S\mathbf i+S\mathbf j+S\mathbf k .
\]
For a possible \(n\), the column lattice of \(\phi(\bar n)\) has index \(q^k\), \(k=v_{\mathfrak q}D\), and contains the column lattice of \(\phi(b)\). Diagonalize the latter by integral basis changes as \(\langle\pi^m e_1,\pi^{m'}e_2\rangle\), \(m'\ge m\), by isolating an entry of minimum valuation and eliminating its row and column. Each index-\(q^k\) lattice has basis \((\pi^u,c_0),(0,\pi^v)\), \(u+v=k\), \(c_0\bmod\pi^v\), by projection to the first coordinate. Containment of \(\pi^m e_1\) requires \(u\le m\) and \(\pi^{m-u}c_0=0\bmod\pi^v\), leaving at most \((k+1)q^m\) lattices. The inverse coordinate formulas give \(m\le \min_i v_{\mathfrak q} b_i+v_{\mathfrak q}2\).

Two normals \(n,n'\) giving the same column lattices at every \(\mathfrak q\mid D\) have \(u=\bar n^{-1}\bar n'\) in the inverse matrix order at each such prime. At every other prime the formula \(u=n\bar n'/D\) is integral. Thus \(2u\in H\); \(Q(u)=1\) at both places leaves \(O(1)\) choices by two-place lattice discreteness. Multiplication of the local counts, with \(\prod_{\mathfrak q\mid D}(1+v_{\mathfrak q}D)=N^{o(1)}\) by E5, proves (2).

If \((t,s)\ne(0,0)\), then \(\mathrm N\mathfrak g\le U_+U_-=N^{p+o(1)}\) since \(t,s\in\mathfrak g\). For fixed \(t,\mathfrak g\), distinct possible \(s\)'s have first-place spacing \(\ge\mathrm N\mathfrak g/(2U_-)\) by the norm of their difference. There are \(O(1+U_+U_-/\mathrm N\mathfrak g)\) choices. Since \(\mathfrak g^2\mid(DW)\), there are only \(N^{o(1)}\) ideals to sum. The binary norm bound and (2), with \(z=nb/D\), now give (1). \(\square\)

[PROVED] Define \(B_n(\xi)=\#\{t:A_{n,t}\ge N^{p-\xi}\}\) with fixed \(0\le\xi<p\). Uniformly at the preceding norm \(D\), for \(0<\delta<25/232\),
\[
\begin{aligned}
 \sup_t\#\{n:Q(n)=D,\ A_{n,t}\ge N^{p-\xi}\}&\ll N^{\xi+o(1)},\\
 \sum_{Q(n)=D} B_n(\xi)&\ll N^{p+\xi+o(1)},\\
 \#\{n:Q(n)=D,\ B_n(\xi)\ge N^{25/232-\delta}\}
       &\ll N^{37/232+\xi+\delta+o(1)} .                               \tag{3}
\end{aligned}
\]
For any joint incidence of \(b_i=\bar n z_i\), \(1\le i\le k\), one has
\[
 \bar b_i b_l=D\bar z_i z_l\in DH\quad (1\le i,l\le k),\qquad
 \phi(b_i)O_{\mathfrak q}^2\subseteq\phi(\bar n)O_{\mathfrak q}^2
                     \quad(\mathfrak q\mid D).
\]

*Proof.* By (1), \(A_{n,t}^*\ge \tfrac12N^{p-\xi}\) at each incident rich offset for large \(j\). Divide the column sum in (1) by this threshold. The scalar rectangle for \(t\) has \(O(1+U_+U_-)=N^{p+o(1)}\) elements by norm spacing. Sum the column bounds and divide by \(N^{25/232-\delta}\); \(p-25/232=37/232\). The joint identities follow by quaternion multiplication. \(\square\)

[PROVED] In the endpoint patterns of I2 (11), let \(E_{j_0}(k,d)\), \(j_0\in\{1,7\}\), count septuples with a parent cap, admitting \(k\) marked slots whose doubled signed shell lifts lie on at most \(d\) parallel hyperplanes with one primitive normal \(n\),
\[
 h(n)=N^{y+o(1)},\quad y=33/232,\qquad
 |P_{\Pi}n^+|/|n^+|\le N^{-3/8+o(1)} ,
\]
where \(\Pi\) is the Hopf plane of the parent centre. Write \(q_1=127/335,\ q_7=13/32\). For \(5\le k\le7\), \(1\le d\le k\),
\[
 E_{j_0}(k,d)\ll N^{2y+(d+k)p+(7-k)q_{j_0}-\mathbf1_{j_0=1} k/80+o(1)} .
                                                                        \tag{4}
\]
In particular
\[
 E_1(7,2)\ll N^{21/8-53/2320+o(1)},\qquad
 E_1(5,1)\ll N^{21/8-6429/155440+o(1)},\qquad
 E_7(6,1)\ll N^{21/8-59/928+o(1)} .
\]

*Proof.* Balance \(n\) by a unit, so \(|D^\pm|\ll N^{y+o(1)}\), giving \(\ll N^{2y+o(1)}\) norms \(D\) by norm spacing. Choose the marked slots and their offset partition, then at most \(N^{dp+o(1)}\) offset lists at fixed \(D\). The number of \(n\) of this norm is \(\ll N^{2y+o(1)}\) by choosing the scalar and \(\mathbf k\) coefficients in rectangles of side product \(h\), and applying the binary norm bound to the remaining two. For \(j_0=7\), (1) gives
\[
 \sum_{Q(n)=D}A_{n,t}^k\ll N^{kp+o(1)}+N^{2y+o(1)}\ll N^{kp+o(1)} .
\]
Hölder over \(n\) bounds the sum of the product of the \(k\) marked-slot counts by the same exponent, even for distinct offsets.

Put \(r=N^{-3/8}\), \(e=N^{-2/5}\), \(U=N^{o(1)}r\) an upper bound for the normalized radial coordinate
\[
 a_z=\sqrt{(t^+)^2+(s^+)^2}/(\sqrt{D^+}R_+)
       =\tfrac12|\pi(n^+/|n^+|)+\pi(z^+/R_+)|,qquad \pi(u)=u\mathbf k\bar u .
\]
The equality follows by applying \(\pi\) to \(\bar n^+z^+/(\sqrt{D^+}R_+)\): its squared scalar and \(\mathbf k\) coordinates sum to \((1+\mathbf k\cdot\pi(\bar n^+z^+/(\sqrt{D^+}R_+)))/2\). If \(j_0=1\), all the marked \(a_z\)'s belong to one window \(J_l=[le,(l+C)e]\) for fixed large \(C\), \(0\le l\ll 1+U/e\), by their common critical cell. Denote by \(A_{n,t,l}\) the further restriction of \(A_{n,t}\) to this window and \(a_z\le U\).

For \(u=|t^+|/(\sqrt{D^+}R_+)\), the two signed ranges of \(s^+/(\sqrt{D^+}R_+)\) have lengths at most \(w_l\), the length of the image of \(J_l\cap[u,U]\) by \(x\mapsto\sqrt{x^2-u^2}\) (zero for an empty interval). The \(O_C(1)\) windows at distance \(O_C(e)\) from tangency have \(w_l\ll e+\sqrt{Ue}\). At distance between \(i e\) and \((i+1)e\) above tangency, \(i\ge1\), differentiation gives \(w_l\ll_C e+\sqrt{Ue/i}\). For \(k>2\),
\[
 \sum_l w_l^k\ll_{C,k}(1+U/e)e^k+(Ue)^{k/2}\ll N^{o(1)}(re)^{k/2}.
\]
Set \(V_l=U_-\sqrt{D^+}R_+ w_l\). In the proof of (1) sum first over \(\mathrm N\mathfrak g\le1+V_l\). For each \(\mathfrak g\), even in translated intervals the number of \(s\)'s is \(O(1+V_l/\mathrm N\mathfrak g)\), so this part of the column sum at \((t,l)\) is \(\ll N^{o(1)}(1+V_l)\). For \(\mathrm N\mathfrak g>1+V_l\), each ideal allows only \(O(1)\) values of \(s\) and hence \(N^{o(1)}\) choices of \(b\). At a fixed \(n\) this part costs \(N^{o(1)}\) after summing the ideals. The double-zero fibre also costs \(N^{o(1)}\) at fixed \(n\). Therefore, uniformly in \(t\),
\[
 \sum_{n,l} A_{n,t,l}^k
 \ll N^{o(1)}\sum_l\big((1+V_l)^k+N^{2y}\big)
 \ll N^{k(p-1/80)+o(1)} .
\]
Indeed \(U_-\sqrt{D^+}R_+=N^{p+3/8+o(1)}\), \(r/e=N^{1/40}\), and \(2y+1/40<5(p-1/80)\). Hölder over \((n,l)\) gives the same bound for the product of the \(k\) slot counts.

One marked state fixes \(O(1)\) possible parent caps and, when \(j_0=1\), fixes its nearest critical cell. Each unmarked slot costs \(N^{q_1+o(1)}\) by F3, 09 (1), in that critical cell, or \(N^{q_7+o(1)}\) in the parent by F4, 04, with S4al. Sum the offset lists and balanced norms to obtain (4). \(\square\)

[PROVED] In \(E_7(7,2)\), write the offsets as \(t_i=a_i+b_i\sqrt2\) and repeat the sole offset if necessary. At \(|a_1b_2-a_2b_1|\le N^{1/5}\) the count is
\[
                 \ll N^{21/8-3/1160+o(1)}.                            \tag{5}
\]
In \(E_7(7,3)\), the count with the offsets contained in a single \(\mathbb Q\)-line in \(K\) is \(\ll N^{2y+17p/2+o(1)}=N^{21/8-2/29+o(1)}\).

*Proof.* Multiply all the offsets by one power of \(1+\sqrt2\) balancing \(U_+,U_-\). The two integer coefficients per offset then lie in a square of side \(O(M)\) with \(M=N^{p/2+o(1)}\), and the absolute determinant is invariant. For two nonzero coefficient vectors, fix the absolute determinant \(h\). Write the first vector as \(m v\), with \(v\) primitive of sup norm \(H\). There are \(O(H)\) choices at each \(H\), and at fixed \(m,v\) the second vector is on at most two progressions of step \(v\), hence has \(O(M/H)\) possibilities. For \(h>0\), \(m\mid h\), with \(N^{o(1)}\) choices. For \(h=0\) take \(m\ll M/H\) and sum \(O(M^2/H)\) over \(H\). A zero vector costs \(O(M^2)\). Altogether there are \(N^{p+1/5+o(1)}\) pairs. Insert this instead of \(N^{2p+o(1)}\) in (4); \(21/8-2y-8p-1/5=3/1160\).

For up to three proportional offsets use the same primitive vector and three integer multipliers, allowing repetitions and zero. The number of triples is \(O(1+\sum_{H\le M}H(M/H)^3)=O(M^3)\). Substitution in (4) gives the second bound. \(\square\)

[PROVED] The two column and total inequalities in (3), and the bound \(A_{n,t}\le N^{p+o(1)}\), permit \(\max_n B_n(0)\ge N^{25/232+o(1)}\).

*Proof.* On \(\lfloor N^{25/232}\rfloor\) distinct columns set a single row to \(\lceil N^p\rceil\) and every other entry to zero. Then each column sum is \(N^{p+o(1)}\) and the total mass is \(N^{3/8+o(1)}\le N^{2p+o(1)}\). \(\square\)

[OPEN] With \(Q(n)=D\), \(h(n)=N^{33/232+o(1)}\), \(|P_\Pi n^+|/|n^+|\le N^{-3/8+o(1)}\), and primitive \(n\), let \(B^{\Pi}_n(\xi)\) use only doubled shell points in the specified tube. The uniform rich-offset bound is
\[
 \exists\,\xi,\delta>0:\qquad
 \sup_{D,\Pi,n} B^{\Pi}_n(\xi)\ll N^{25/232-\delta+o(1)} .
\]
