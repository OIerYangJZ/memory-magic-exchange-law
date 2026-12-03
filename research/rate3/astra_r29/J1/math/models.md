[PROVED] Let \(A=\mathbb Z[\sqrt2]\), \(K=\operatorname{Frac}A\), \(\sigma(\sqrt2)=-\sqrt2\), \(N=2^t\), \(e=N^{-2/5}\), \(m=\lfloor N^{3/8}\rfloor\). Let \(\mathcal P\) be a pool of \(P\ge\binom m2\) distinct positive integer edge labels with witnesses
\[
 H=|\mathrm N_{K/\mathbb Q}(S d)|,\qquad d=1-u\cdot v,\qquad
 u,v\in S^2(K),\quad 0<|u-v|\le e,\quad S\in\{2^s:0\le s\le t,\ s\in\mathbb Z\}.
\]
Assign labels to the unordered edges of \(K_m\) by a uniform injection. The expected number of ordered septuples of distinct vertices admitting simultaneous realization of **all their assigned witness defects** \(d_{il}=1-y_i\cdot y_l\), \(y_i\in S^2(\mathbb R)\), is at most
\[
 2^5(m)_7\left(\frac{t+1}{P-20}\right)^{10}\qquad (P>20).
 \tag{1}
\]
The same bound holds if a realization is tested by positive semidefiniteness and rank \(\le3\) of the matrix with diagonal \(1\) and entries \(1-d_{il}\). If each label admits at most \(T\) possible such defects subject to \(H=S^2|\mathrm N d|\), and any may be chosen at realization, the bound is multiplied by \(T^{11}\).

*Proof.* A symmetric positive semidefinite matrix of rank \(\le3\) is \(Y^\mathsf{T}Y\) for a real three-row matrix \(Y\). Expose \(12,1i,2i\) for \(3\le i\le7\), eleven edges. Fix unit vectors \(y_1,y_2\) at their assigned angle. Their Gram matrix is invertible since \(0<|y_1-y_2|<2\). Given the exposed dot products of \(y_i\), its projection onto \(\langle y_1,y_2\rangle\) is unique; its unit length allows at most two choices of normal component. There are at most \(2^5\) lists for all ten unexposed defects, or \(2^5T^{11}\) allowing all admissible choices on the exposed edges. At fixed \(d\), \(H=S^2|\mathrm N d|\) gives at most \(t+1\) pool labels. Sampling the remaining edges without replacement gives (1) and its variant by the union bound. \(\square\)

[PROVED] For the I2 abstract graph, both the one-colour and the seven-colour construction admit assignments having
\[
 \#\{H_{12}H_{23}H_{45}H_{67}\}\ \gg N^{21/8-o(1)},\qquad
 \#\{\text{ordered septuples jointly realizable with any admissible close-pair defects for their labels}\}=0 .
 \tag{2}
\]
The products in (2) may be restricted by I2 (11)'s edge separation, disjoint-pair \(L\), forest \(W_G\) and \(U_Z\) tests.

*Proof.* Cover \(S^2\) by \(O(e^{-2})\) sets of diameter \(e\) and partition \(D_t\) among them. Cauchy–Schwarz and \(|D_t|\asymp N\) give \(\gg N^2e^2=N^{6/5}\) distinct ordered pairs at separation \(\le e\). For a level \(S=2^s\), the relative rotation of two states has a lift \(a/\sqrt S\), \(2a\in A^4\), \(\nu(a)=S\), by Appendix E. Its defect numerator \(D=Sd\) is integral by the rotation denominator and satisfies \(0<D\ll S e^2,\ 0<D^\sigma\le2S\). Norm spacing, including comparison with zero, gives \(O(S^2 e^2)\) such \(D\). Given \(H=|\mathrm N D|\), the ideal \((D)\) divides \((H)\) and the both-place bounds leave \(N^{o(1)}\) generators by the ideal divisor bound of E5 and unit spacing. Given \(D\), \(2a_1+2ia_2,\ 2a_0+2ia_3\) have squared moduli \(2D,\ 4S-2D\), respectively. The binary norm argument of E5 gives \(N^{o(1)}\) possibilities (one for a zero modulus). For each relative word the inverse starting vertex belongs to the ball of radius \(t-s\) about the midpoint of its length-\(2s\) segment: its distances to both endpoints are at most \(t\). The stabilizer has bounded order. Thus each level contributes \(\ll NS e^2 N^{o(1)}\) pairs and each \(H\) contributes \(\ll (N/S) N^{o(1)}\) pairs there.

Discard \(S<N^{1-\epsilon_t}\) for \(\epsilon_t\downarrow0\) sufficiently slowly. Discard separation \(\le N^{-271/552}\), costing \(N^{2-542/552+o(1)}\) pairs by the same spacing bound with that radius. There remain \(N^{6/5+o(1)}\) distinct \(H\). Discard \(H\le N^{11/10}\) and keep one witness per surviving \(H\). Then \(D^\sigma=H/D\gg N^{9/10}\), \(H\ll N^{6/5}\), and \(P=N^{6/5+o(1)}\). Across all levels each \(H\) has at most \(N^{o(1)}\) possible defects \(D/S\) by the ideal and unit count above, including witnesses of any separation \(<2\). Thus (1), with any choices of close-pair witnesses at realization (in particular at separation \(O(N^{-3/8})\)), is \(N^{21/8-12+o(1)}=o(1)\).

In either prescribed colour pattern there are \(\asymp m^7\) ordered injective septuples (all seven colours distinct in the equidistributed seven-colour case). For \(\ell\) forest edges, \(W_G\ge N^{11\ell/10}\); for \(\ell=1,2\), \(E(j,v,k)\ge(7-2\ell)127/335\) and \(11\ell/10+E(j,v,k)>251/96\). For \(\ell\ge3\), \(11\ell/10>251/96\). For a fixed disjoint edge pair order the levels \(S_1\le S_2\). If \(L_{12,34}\le N^{3/10}\), fixing the first label restricts \(\lambda=S_2(d_2-d_1)\in A\) to \(|\mathrm N\lambda|\le N^{3/10}S_2/S_1=N^{3/10+o(1)}\). Both embeddings have absolute value \(O(N)\). For each nonzero integer norm, ideal divisors and unit spacing give \(N^{o(1)}\) choices. Thus the fraction of bad ordered label pairs is at most \(N^{3/10+o(1)}/P=o(1)\), summing levels and both orders. Here \(251/96-B_j<3/10\) at \(j=1,7\).

For any fixed four forest edges, put \(Z=(\log N)^2\), \(U_Z(M)=\prod_{p>Z,\ v_p(M)=1}p\). Their product \(M\le X\ll N^{24/5}\) has \(N^{o(1)}\) ordered factorizations. For \(U_Z(M)\le B\), write \(M=uvw\), with \(u=U_Z(M)\), \(v\) supported on primes \(\le Z\), \(w\) squarefull. At fixed \(1/2<\beta<1\), summing \((X/(uvw))^\beta\) costs \(\ll_\beta X^\beta B^{1-\beta}\exp(O_\beta(Z^{1-\beta}))\), since \(w=a^2b^3\). Letting \(\beta\downarrow1/2\) gives \(\le X^{1/2}B^{1/2}N^{o(1)}\) possibilities. At \(B=N^{11/48+4/20}\) this is \(o(P^4)\). The bounded union of the bad events therefore excludes \(o(m^7)\) tuples in expectation. Markov's inequality and (1) give a simultaneous assignment retaining \(\gg m^7\) tuples and admitting no jointly realized septuple. An integer product fixes its four labels up to \(N^{o(1)}\) choices; injectivity of the assignment recovers their four unordered edges, which cover all seven slots. This gives (2). \(\square\)

[PROVED] Set \(r=N^{-3/8}\) and fix \(C\ge1\). The assignments in (2) can simultaneously have no ordered septuple satisfying the \(5\times5\) minors of the **quaternion scalar Gram matrix at the first embedding**. For each edge label any signed integral relative-word witness of Bloch separation \(\le Cr\) may be used, independently across edges. For a restricted pool of size \(P=N^{6/5+o(1)}\), the expected number of such septuples under the uniform injection is
\[
 \ll N^{21/8-3(6/5-5/16)+o(1)}=N^{-3/80+o(1)}. \tag{2a}
\]

*Proof.* Write a unit lift of a witness as \(a/\sqrt S\), \(2a\in A^4,\ \nu(a)=S\). Put \(s_0=a_0/\sqrt S\), \(u=\sqrt{1-s_0^2}\). The scalar product of two unit quaternions equals the real component of their relative product. Discard every label admitting even one such witness with \(u\le N^{-1/16}\). For \(r\le U\le N^{-1/16}\) and \(U\le u\le2U\), the two first-place intervals for \(a_0\) have total length \(O(\sqrt S U^2)\) since \(|1-|s_0||\le u^2\). The conjugate bound \(|a_0^\sigma|\le\sqrt S\) and spacing in \(\frac12 A\) give \(O(1+SU^2)\) possibilities. At fixed \(a_0\),
\[
 0\le S u^2-a_3^2=D/2\ll_C S r^2,\qquad
 \bigl|\sqrt S u-|a_3|\bigr|\ll_C\sqrt S r^2/u .
\]
The same spacing gives \(O_C(1+S r^2/U)\) values of \(a_3\). The pair \(a_0,a_3\) determines \(D\) as an element of \(K\), hence its norm. For \(u\le r\) the count is \(O((1+S r^2)(1+Sr))\). Thus the number discarded is
\[
 \ll_C N^{o(1)}
 \left((1+Nr^2)(1+Nr)+
       \max_{r\le U\le N^{-1/16}}(1+NU^2)(1+Nr^2/U)\right)
 \ll N^{19/16+o(1)}=o(P)
\]
after summing dyadic \(U,S\). All the tests in (2) keep their probability bounds since the remaining pool still has size \(N^{6/5+o(1)}\).

Conversely a fixed scalar \(s_0\) determines \(a_0\) at each \(S\), and the retained pool allows at most \(O_C((t+1)(1+Nr^2N^{1/16}))=N^{5/16+o(1)}\) labels for this scalar. Allowing both signs has bounded cost. Each exposed label allows \(N^{o(1)}\) scalars over all levels by the binary norm count in (2).

Any real symmetric matrix \(G\) of rank \(k\) has a nonsingular principal submatrix \(G_{II}\) of size \(k\): write \(G=B^\mathsf{T}JB\) with \(J\) nonsingular diagonal and \(B\) of row rank \(k\), and choose \(k\) independent columns. Put \(G_{ii}=1\), \(G_{il}=s_{0,il}\). For \(1\le k\le4\) and fixed \(I\), expose the labels on all edges incident to \(I\). There are \(N^{o(1)}\) lists of their scalars. Whenever \(G_{II}\) is invertible, the vanishing Schur complement fixes \(G_{I^c I^c}=G_{I^c I}G_{II}^{-1}G_{I I^c}\). The \(\binom{7-k}2\ge3\) remaining edges must each realize its prescribed scalar. Sampling without replacement bounds the conditional probability by \(N^{o(1)}(N^{5/16+o(1)}/(P-20))^3\). Sum over \(k,I\) and at most \(m^7\) ordered node lists to obtain (2a). Add this event to the exceptional events in (2). \(\square\)

[PROVED] Write \(O=A[1/2]\), \(\mathbb H(B)=B+B\mathbf i+B\mathbf j+B\mathbf k\), \(\nu(z)=\bar z z\), \(h(z)=z\mathbf k\bar z\) for \(\nu(z)=1\). For \(z_s\in\mathbb H(A)\) with \(\nu(z_s)=n\), \(n n^\sigma=16N\), put \(y_s=q_s z_s\), \(q_s\in\mathbb H(\mathbb Q)\), \(\nu(q_s)=1\). For a connected graph \(G\) on the indices, and any root \(0\),
\[
 (\forall il\in E(G))\quad \bar y_i y_l\in\mathbb H(O)
 \quad\Longleftrightarrow\quad
 (\forall l)\quad q_l\in q_0U,\qquad
 U=\{\pm1,\pm\mathbf i,\pm\mathbf j,\pm\mathbf k\}
 \ \cup\ \{(\pm1\pm\mathbf i\pm\mathbf j\pm\mathbf k)/2\}.
 \tag{3}
\]
For distinct \(z_s\) the cap occupancy of such a family satisfying (3) is bounded by \(24\) times the supremal occupancy of the integral norm-\(n\) shell at the same radius, also for tubes about great circles. All Galois modifications satisfy the two-place Gram rank, Plücker, Cayley–Menger and quaternion product identities and \(\overline{\sigma(y_s)}y_s=\overline{\sigma(z_s)}z_s\).

*Proof.* In \(\bar y_i y_l=\bar z_i(\bar q_i q_l)z_l\) the outer factors are invertible in \(\mathbb H(O)\) since \(n^{-1}=n^\sigma/(16N)\). Rational coordinates in \(O\) are in \(\mathbb Z[1/2]\). If \(2^a q\) is a primitive-denominator integral multiple of such a rational unit, its four squares sum to \(4^a\). For \(a\ge2\) their sum modulo \(4\) forces zero or four odd entries, and four odd squares sum to \(4\bmod 8\). This contradicts minimality of \(a\). For \(a=0,1\) the unit solutions are exactly \(U\), a group by multiplicativity and inversion. Propagation along \(G\) proves (3). Each common multiplier \(q_0u\) acts isometrically on \(S^3\) and on the Hopf base. The Gram and determinant identities hold for the coordinate matrices of the actual \(K^4\) vectors, and \((\bar y_i y_l)(\bar y_l y_k)=n\bar y_i y_k\) by multiplication. Since \(\sigma(q_s)=q_s\), the one-point label is unchanged. \(\square\)

[FALSE: independent rational left rotations] Two-place Gram rank, Plücker, Cayley–Menger, quaternion product identities and the exact individual Galois labels imply a power saving below \(N^{3/8}\) in radius-\(N^{-3/8}\) cap occupancy.

*Proof.* Choose \(\lfloor N^{3/8}\rfloor\) distinct integral doubled lifts at cost parity \(t\) by Appendix E; their common norm has norm \(16N\). They may have distinct one-point labels: equality of labels implies \(g=z_l z_i^{-1}\) satisfies \(\nu(g)=1\), \(\overline{\sigma(g)}g=1\), hence \(\sigma(g)=g\) and \(g\in U\) by (3)'s unit calculation. There are \(\asymp N\) distinct states available. For any \(x\in S^2\), choose for each lift a real left rotation carrying its normalized lift into the Hopf fibre of \(x\). Taking its sign in the closed hemisphere of nonnegative scalar part gives a stereographic parameter in \([-1,1]^3\). On a cube of side \(cN^{-2/5}\) about this parameter the rational chart \((1-|v|^2,2v)/(1+|v|^2)\) gives normalized Hopf images in \(B(x,N^{-2/5})\) for sufficiently small constant \(c\), by bounded derivatives. Each previous image excludes a two-plane of left multipliers, and the previous cosets \(q_iU\) exclude at most \(24m\) points. For each exclusion use one proper real hyperplane containing it. After clearing the chart denominator its equation is a nonzero polynomial of degree at most two. On a product grid with \(J\) distinct values per coordinate it has at most \(2J^2\) zeros, by induction on the variables. The grid of mesh \(N^{-2}\) in the cube permits \(J\gg N^{8/5}\) choices per coordinate, so \(O(m)\) exclusions leave a rational unit \(q_s\) of polynomial height. The identities follow from (3). Even for one common nonintegral multiplier \(q=(3+4\mathbf i)/5\), all relative products equal the original ones although \(qz_s\notin\mathbb H(O)\), since \(z_s^{-1}\in\mathbb H(O)\). In this common-multiplier case all cap counts are carried isometrically. \(\square\)

[PROVED] For \(8\mid t\), both positive state-count controls have seventh moment in radius-\(N^{-3/8}\) net caps \(\ge N^{7/2-o(1)}\), and their pole lifts violate the integral two-plane occupancy \(N^{o(1)}\).

*Proof.* The checked F3 pole masses are \(\sqrt N\) for \(\widetilde A=2I\) and \(1+3c\sqrt N/(t+3)\), \(0<c<1\), for \(\rho_t\). Some net cap contains the pole. Every positive lift of its atom lies above it on \(S^3\cap\langle1,\mathbf k\rangle\). Apply E5 to this plane on the integral shell. \(\square\)
