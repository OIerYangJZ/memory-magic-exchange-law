[PROVED] Let \(K=\mathbb Q(\sqrt2),\ O=\mathbb Z[\sqrt2],\ N=2^j,\ R_\pm\asymp N^{1/4},\ e=N^{-a},\ B=N^{-a+\eta}\), where \(0\le\eta<a\). Put
\[
 r=\tfrac12-2a+2\eta,\quad l=\tfrac12-a+\eta,\quad d=\tfrac12-a,
 \qquad T=r+l+2d.
\]
For a unit quaternion \(q\), let \(\lambda_i(q)\) be the \(i\)-th successive \(K\)-minimum of \(O^4\) for the length
\[
 L_q(n)^2=R_+^2\big(B^4\langle n^+,q\rangle^2+B^2\langle n^+,q\mathbf k\rangle^2
             +e^2|P_{\langle q,q\mathbf k\rangle^\perp}n^+|^2\big)+R_-^2|n^-|^2,
 \qquad t_i(q)=2\log_N\lambda_{5-i}(q).
\]
Suppose \(0\le v\le u\le d\), \(2u+2v=T\). There are Hopf planes \(\Pi_N\) such that, for \(q\) on a set of normalized length \(1-O((\log N)^{-7})\) on the unit circle of \(\Pi_N\),
\[
 (t_1,t_2,t_3,t_4)=(u,u,v,v)+O\!\left(\frac{\log\log N}{\log N}\right).
 \tag{1}
\]
The same estimate holds for the midpoints of a proportion \(1-O((\log N)^{-7})\) of any partition into intervals of lengths \(\asymp B\).

*Proof.* Set \(h=d-u\), \(P=\lceil N^{h/2}\rceil\), \(x=P+\mathbf i\), \(H=|x|^2=P^2+1\asymp N^h\), \(V=x(K+K\mathbf k)\), \(\Pi_N=V^+_{\mathbb R}\), and \(q=x\exp(\theta\mathbf k)/\sqrt H\). In coordinates \((1,\mathbf i,\mathbf j,\mathbf k)\),
\[
 xz_1+x\mathbf k z_2=(Pz_1,z_1,-z_2,Pz_2),\qquad V\cap O^4=x(O+O\mathbf k).
\]
The orthogonal projection of \(O^4\) onto \(V^\perp\) has coordinates \((n_0-Pn_1,Pn_2+n_3)/\sqrt H\) in an orthonormal basis at either place. Consequently for \(n\notin V\) a nonzero integral numerator \(y\) gives
\[
 L_q(n)^2\gg R_+R_-e\,|y^+y^-|/H\gg N^{d-h}=N^u.                 \tag{2}
\]

For a two-place lattice of rank \(m\) over \(O\), free with a basis over \(O\), and with real covolume \(D\) after invertible linear scaling separately at the two places, its \(K\)-minima satisfy \(\prod_{i=1}^m\lambda_i^2\asymp_m D\). Indeed the independent minimizing vectors and their \(\sqrt2\)-multiples generate a full real sublattice, since the two embeddings of \(\sqrt2\) differ. Hadamard's inequality gives \(D\ll_m\prod\lambda_i^2\). For the reverse bound, the ordinary minima \(b_i\) in a shortest independent flag satisfy \(\prod_{i=1}^{2m}b_i\ll_m D\) by packing half-unit balls after division of the orthonormal flag coordinates by their successive minima. The last nonzero coordinate test gives shortest length at least one in the scaled lattice. Since \(\lambda_i\le b_{2i-1}\), the reverse bound follows. Applied on \(V\) and on \(K^4\) respectively the covolumes are
\[
 D_V\asymp (R_+R_-)^2 B^3 H^2\asymp N^{r+l+2h}=N^{2v},
 \qquad D_4\asymp (R_+R_-)^4 B^3e^2\asymp N^T.                  \tag{3}
\]

Take \(L=N^{v/2}(\log N)^{-2}\). A nonzero \(n=x(z_1+z_2\mathbf k)\) of length at most \(L\) has \(|z^-|\le Q=L/(R_-\sqrt H)\), \(|z^+|\ll A=L/(R_+B^2\sqrt H)\), and first-place tangential component of \(z^+\) of magnitude at most \(D'=L/(R_+B\sqrt H)\). In a nonempty shell \(S\le |z^+|<2S\) one has \(SQ\gg1\). There are \(O((SQ)^2)\) candidates since nonidentical scalar coordinates at the first place are separated by \((2Q)^{-1}\) when their conjugates are bounded by \(Q\). Each candidate occupies a set of angles of measure \(O(\min(1,D'/S))\). Summation over \(O(\log N)\) dyadic shells bounds the exceptional measure by
\[
 O((\log N)Q^2 A D')=O((\log N)L^4/D_V)=O((\log N)^{-7}).
\]
Off this set, (2) and (3) put the two minima on \(V\) between \(L\) and \(O(N^{v/2}(\log N)^2)\). In \(K^4\) the first two minima have the same bounds, by (2), and the third has lower bound \(\gg N^{u/2}\) since every \(K\)-independent triple contains a vector outside \(V\). The product estimate with \(D_4\) bounds the fourth by \(O(N^{u/2}(\log N)^4)\). Rotation through \(O(B)\) changes every length by a factor bounded above and below because its off-diagonal entries in the scaled radial and tangential coordinates are \(O(1)\). Every interval intersecting the good set satisfies (1) at its midpoint. \(\square\)

[PROVED] At \(a=3/8,\ \eta=15/536,\ T=14/67\), a sequence of actual Hopf packet form lattices has
\[
 (t_1,t_2,t_3,t_4)=(42,42,26,2)/536+O(1/\log N)=(21,21,13,1)T/56+O(1/\log N).                \tag{4}
\]

*Proof.* Use the plane above with \(h=25/536\). Put \(E=1+\sqrt2\), \(z=E^{-\lfloor(105/536)\log_E N\rfloor}\), \(q=x(1+z^+\mathbf k)/|x(1+z^+\mathbf k)|\). Then \(|z^+|\asymp N^{-105/536}\), \(|z^-|\asymp N^{105/536}\). The two vectors \(x,x(1+z\mathbf k)\) belong to \(V\cap O^4\) and are \(K\)-independent. If a vector has first-place scaled length \(A>0\) and conjugate scaled length \(C>0\), multiplication by a suitable integer power of \(E\) gives squared length \(\asymp AC\), as \(|E^-|=1/E^+\). Here \((r,l,d)=(-104,82,67)/536\). For the first vector the balanced squared length is
\[
 \asymp H R_+R_-\max(B^2,B|z^+|)\asymp N^{(25+\max(-104,82-105))/536}=N^{2/536}.
\]
For the second, the direction is radial at the first place and its conjugate length acquires the factor \(\asymp |z^-|\). The balanced squared length is \(\asymp N^{(25-104+105)/536}=N^{26/536}\). By (3) the two squared minima on \(V\) have product \(\asymp N^{28/536}\), so both estimates are attained up to constant factors. By (2) the squared lengths outside \(V\) are \(\gg N^{42/536}\). Their two successive minima attain this exponent by the full product (3). \(\square\)

[PROVED] For the planes of (4), every partition into intervals of lengths \(\asymp B\) has \(N^{162/536+o(1)}\) midpoints satisfying (4), with a fixed sufficiently large constant in its error. The union of the corresponding intervals has normalized measure \(N^{-24/536+o(1)}\).

*Proof.* Set \(Q=N^{81/1072}\). There are \(\gg Q^2\) choices of \(m\in O\) with \(Q\le m^\pm\le2Q\), by counting fundamental parallelograms of the fixed embedding lattice. For each \(m\) select representatives \(b\) of the units of \(O/mO\), with \(|b^\pm|\ll Q\) by reducing into a fundamental parallelogram of \(mO\). There are \(\gg Q^2/(\log Q)^2\) such classes. Indeed \(O\) is Euclidean by coefficient rounding, and for \(M=|\mathrm N m|\asymp Q^2\) the Chinese remainder theorem gives
\[
 |(O/mO)^\times|=M\prod_{\mathfrak p\mid(m)}(1-|O/\mathfrak p|^{-1})
 \ge M\prod_{p\mid M}(1-p^{-1})^2\ge M/(1+\log_2 M)^2.
\]
There are at most two primes over each \(p\) by \(O/pO=\mathbb F_p[X]/(X^2-2)\), and the \(i\)-th distinct prime divisor of \(M\) is at least \(i+1\). The pairs \(z=(m,b)\) are primitive. Two pairs defining the same \(K\)-line differ by a unit with both embeddings bounded by \(2\), hence the multiplicity is bounded. This gives \(\gg Q^4/(\log Q)^2\) directions in \(\Pi_N\) of the form \(x(z_1^++z_2^+\mathbf k)\). For distinct lines the conjugate determinant of two such pairs is \(O(Q^2)\), so their first-place angular separation modulo \(\pi\) is \(\gg Q^{-4}\) by its nonzero integral norm. This exceeds any fixed multiple of \(B=N^{-186/536}\) for large \(N\).

At the phase of each direction the row \(x(z_1+z_2\mathbf k)\) is radial and has balanced squared length \(\asymp H R_+R_- B^2 Q^2\asymp N^{2/536}\). Within its \(K\)-line every integral row is an \(O\)-multiple by primitivity and saturation of \(V\cap O^4\), and each nonzero multiplier has norm of absolute value at least one. An independent row in \(V\) of at most this length would contradict the two-dimensional lower product bound (3). The squared minima on \(V\) are thus \(\asymp N^{2/536}\), \(\asymp N^{26/536}\), and (2),(3) give (4). Transport to the nearest packet midpoint changes lengths by bounded factors. Distinct directions give distinct midpoints by separation. Conversely the phase estimate (2) of \(01\) bounds the number by \(O(B^{-1} N^{(2-26)/536})=O(N^{162/536})\) at any fixed constant in (4)'s error. Multiplication by \(B\) gives the measure assertion. \(\square\)

[PROVED] Let \(k=\tfrac23(\eta-2a+\tfrac34)_+\), and put
\[
 D_k(t)=\min\{(t_2-k)_+/4,\ (t_3-k)_+/2,\ (t_3-k)_++(t_4-k)_+\}.
\]
At the parameter values in the table, (1) realizes the displayed limiting exponents on a proportion \(1-o(1)\) of packet midpoints in a single Hopf plane.
\[
\begin{array}{c|c|c|c|c|c}
 a&\eta&T&h&t_1=t_2&t_3=t_4\\\hline
 3/8&3/88&5/22&5/88&3/44&1/22\\
 31/80&1/16&1/4&3/80&3/40&1/20\\
 2/5&28/335&3\eta&1/10-9\eta/8&9\eta/8&3\eta/8
\end{array}
\]
In the first two rows
\[
 k=T/10,\qquad D_k(t)=T/20+o(1),\qquad
 \min\{t_3+t_4,2k+D_k(t)\}-(t_3-t_4)=T/4+o(1).
\]
The respective exponents \(a-\eta+T/4\) are \(35/88\) and \(31/80\). In the third row \(k=15\eta/56\) and \(\min\{t_3+t_4,2k+(t_2-k)_+/4\}=3\eta/4+o(1)\).

*Proof.* Each row satisfies \(0\le v=t_3=t_4\le u=t_1=t_2\le d\) at its limiting values, \(2u+2v=T\), \(h=d-u\). Substitute these exponents from (1). In the first two rows \(t_2=3T/10+o(1),\ t_3=t_4=T/5+o(1)\), giving both class exponents \((t_2-k)_+/4=(t_3-k)_+/2+o(1)=T/20+o(1)\). In the last row \((t_2-k)_+/4=3\eta/14+o(1)\). \(\square\)

[PROVED] In the H2 transverse subdivision let \(a=3/8,\ y=(a-1/4)/9=1/72,\ b=3/4-a-y=26/72,\ B=N^{-b},\ E=N^{-a-y}\). For a transverse-cell centre \(Y\in\Pi^\perp\), \(|Y|\ll N^{-a}\), replace the radial and tangent axes \(q_\theta,s_\theta\) by \(\sqrt{1-|Y|^2}\,q_\theta+Y,s_\theta\), with first-place weights \((B^2,B,E,E)\). Uniformly in the phase, varying \(Y\) changes each width exponent by \(O(1/\log N)\). The transverse-seed vector
\[
 (t_1,t_2,t_3,t_4)=(4,4,2,0)/72+O(1/\log N)
   =(2/5,2/5,1/5,0)\,(10/72)+O(1/\log N)
 \tag{5}
\]
occurs simultaneously at every transverse cell of some genuine Hopf frame. Uniformly in the plane, the phase fraction carrying (5) at any transverse cell is \(O(N^{-2/72})\) for any fixed constant in the error.

*Proof.* The change is a rotation through angle \(O(N^{-a})\) in the span of \(q_\theta,Y\), fixing \(s_\theta\) and its remaining perpendicular direction. The scaled change and its inverse have bounded operator norms since \(N^{-a} E/B^2=N^{-3/72}\), \(N^{-a} B^2/E=N^{-51/72}\). Thus the two-place norms and minima are comparable uniformly in \(Y\). For \(Y=0\) use (2),(3) of this file with \(h=4/72,\ d=1/2-a-y=8/72,\ r=1/2-2b=-16/72,\ l=1/2-b=10/72\), replacing \(e\) by \(E\). Take \(q=x(1+z^+\mathbf k)/|x(1+z^+\mathbf k)|\) with \(z\) a central unit of first-place size \(\asymp N^{-14/72}\). As in (4), the independent rows \(x,x(1+z\mathbf k)\) have balanced squared lengths of exponents \(h+\max(r,l-14/72)=0\) and \(h+r+14/72=2/72\). Their plane product is \(\asymp N^{2/72}\), and a row outside the plane costs \(\gg N^{4/72}\) in squared length. The full product \(\asymp N^{10/72}\) proves (5). At \(Y=0\) the two shortest product heights in (5) have ratio \(\asymp N^{-2/72}\), and the larger is \(\ll N^{2/72}\ll R_+R_- E\). The phase estimate of 01_phase, (2), gives the asserted measure and the same bound for the fraction of interval midpoints. The uniform change-of-norm constants allow the union over all \(Y\). \(\square\)
