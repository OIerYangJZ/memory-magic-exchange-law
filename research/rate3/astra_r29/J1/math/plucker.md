[PROVED] Let \(A=\mathbb Z[\sqrt2]\), \(K=\operatorname{Frac} A\), \(L=K(\mathbf k)\), \(\mathbf k^2=-1\), \(B=\mathbb Z[\zeta_8]\subset L\), \(N=2^t\), \(m=4n_t\), \(R_\sigma=\sqrt{m^\sigma}\asymp N^{1/4}\). Write a doubled lift as \(z=u+\mathbf i v\) with \(u,v\in A[\mathbf k]\). Set
\[
 d_{ij}=u_i v_j-u_j v_i,\qquad
 \gamma_{ij}=\bar z_i z_j,\qquad
 G_{ij}=\operatorname{Re}\gamma_{ij},\qquad
 \pi(z)=z^+\mathbf k\bar z^+/m^+.
\]
For shell lifts of norm \(m\),
\[
 \begin{split}
 &\operatorname{rank}_{K}G=\operatorname{rank}_{K}[z_1\ \cdots\ z_7]\le4,
 \qquad \gamma_{ij}\gamma_{jh}=m\gamma_{ih},\\
 &d_{ij}d_{hl}-d_{ih}d_{jl}+d_{il}d_{jh}=0,\qquad
 |d_{ij}^+|=\tfrac12m^+|\pi(z_i)-\pi(z_j)|,\quad |d_{ij}^-|\le m^-,\\
 & H_{ij}=\frac{4 S_{ij}^{\,2}}{(\mathrm N_{K/\mathbb Q}m)^2}
                 |\mathrm N_{L/\mathbb Q}d_{ij}|.
 \end{split}                                                     \tag{1}
\]
For an odd ideal \(\mathfrak q\subset B\) and any shell anchor \(z_a\),
\[
 \Lambda_a(\mathfrak q)=\{z\in A^4:d_{az}\equiv0\pmod{\mathfrak q}\},\qquad
 [A^4:\Lambda_a(\mathfrak q)]=Q:=\mathrm N\mathfrak q .
                                                                    \tag{2}
\]
Its reduction consists of the scalar multiples of \((u_a,v_a)\) modulo \(\mathfrak q\). Right multiplication by \(\mathbf k\) preserves \(\Lambda_a(\mathfrak q)\).

*Proof.* \(G=Z^{\mathsf T}Z\), and the first real dot product is definite. Quaternion multiplication gives the second identity. Expansion of the two-row minors gives the third. For unit spinors \(A_i=(u_i,v_i)/\sqrt{m}\) at either place,
\[
 |\det(A_i,A_j)|^2=1-|\langle A_i,A_j\rangle_{\mathbb C}|^2
 =\tfrac14|A_i\mathbf k\bar A_i-A_j\mathbf k\bar A_j|^2 .
\]
The last equality follows by expanding the diagonal and off-diagonal entries of the rank-one projectors \(A_i A_i^*\), or by left translation to \(A_i=1\). Thus \(S_{ij}(1-\pi(z_i)\cdot\pi(z_j))=2S_{ij}d_{ij}\bar d_{ij}/m^2\), with complex conjugation on \(L/K\). Taking norms gives (1). Since \(\sqrt2\,\zeta_8=1+\mathbf k\), \(A[\mathbf k]\to B/\mathfrak q\) is onto. The row \((u_a,v_a)\) is unimodular in this quotient by \(u_a\bar u_a+v_a\bar v_a=m\) and \(\mathrm N_{K/\mathbb Q}m=16N\). Extend it to an invertible two-row matrix there by adjoining \((-\bar v_a,\bar u_a)\). This gives (2) and its kernel description. Right multiplication by \(\mathbf k\) multiplies both entries by \(\mathbf k\). \(\square\)

[PROVED] Let \(\Lambda\subset A^4\) be any finite-index \(A\)-module invariant under right multiplication by \(\mathbf k\), of additive index \(Q\). Let \(n\in A^4\) be primitive, \(H=n^\perp\), \(V=Kn+K(n\mathbf k)\). For an \(A\)-basis \(a,b\) of \(V\cap A^4\) put \(H_V=|a^+\wedge b^+||a^-\wedge b^-|\). In the two-place Euclidean measure of \(H\),
\[
 \frac{\operatorname{covol}(\Lambda\cap H)}{(\sqrt8)^3}
 \ \ge\ \max\{h(n),\sqrt{QH_V}\},\qquad h(n)=|n^+||n^-|,\qquad H_V\ge1.      \tag{3}
\]

*Proof.* Rounding the two coefficients in \(K\) gives absolute norm of the remainder ratio \(\le1/2\), so \(A\) is Euclidean. Write \(\mathfrak a=n\cdot\Lambda=(n\mathbf k)\cdot\Lambda\), using right invariance and orthogonality. The index of the image of \(A^4\) under \((n,n\mathbf k)\) in \(A^2\) equals \(g=\mathrm N(\gcd(n\wedge n\mathbf k))\) by Smith normal form. The image of \(\Lambda\) lies in \(\mathfrak a\oplus\mathfrak a\); hence \(Q\ge(\mathrm N\mathfrak a)^2/g\). The basis wedge of the saturated plane is primitive, so \(gH_V=h(n)^2\). Its nonzero integral coordinates give \(H_V\ge1\). From the index formula for the map \(n\cdot{}: A^4\to A\),
\[
 [H\cap A^4:H\cap\Lambda]=Q/\mathrm N\mathfrak a .
\]
Complete a basis of \(H\cap A^4\) by \(l\) with \(n\cdot l=1\). The determinant at each place gives the corresponding basis three-volume \(|n^\sigma|\). Taking the two embeddings and the \(\sqrt2\)-multiples gives \(\operatorname{covol}(H\cap A^4)=(\sqrt8)^3 h(n)\). The two index bounds prove (3). \(\square\)

[PROVED] For \(0<c\le 2/5\), \(Q=N^\theta\), every translate of such a \(\Lambda\), every real two-plane \(\Pi\subset\mathbb R^4\), and fixed \(C\), the number of doubled shell points in the translate with \(|P_{\Pi^\perp}z^+|\le C R_+ N^{-c}\) is
\[
 \ll N^{A_c(\theta)+o(1)},\qquad
 A_c(\theta)=\max\left\{\frac c2,\ 1-\frac{5c}4-\frac\theta2,\
                  \frac12-\frac c3-\frac\theta6\right\}.                 \tag{4}
\]
The estimate is uniform for \(Q\le N^{O(1)}\).

*Proof.* Partition the phase circle of \(\Pi\) into \(O(N^{c/2})\) arcs of length \(N^{-c/2}\). In an occupied arc take differences from one shell point. In the first embedding the tangent width is \(O(R_+N^{-c/2})\), and the other three widths are \(O(R_+N^{-c})\). The two normal bounds are the tube condition and the radial bound follows from \(1-\cos u=O(u^2)\) and the unit sphere equation. All conjugate widths are \(O(R_-)\).

Let \(U\) be the \(K\)-span of these differences and \(d=\dim_K U\). For \(d\le2\) the arc costs \(N^{o(1)}\) by E5. Otherwise let \(M=U\cap\Lambda\); its two-place dual for the \(A\)-valued dot pairing has covolume a fixed dimensional constant times \(1/\operatorname{covol} M\), by applying the inverse transposes to an \(A\)-basis at both embeddings. Orthogonally project the two width ellipsoids to \(U^\pm\). The product of the \(d\) semiaxes at each place is at most the product of the \(d\) largest original semiaxes there, by the exterior power norm. Scale the dual lattice in these projected principal axes by the semiaxes. Its covolume is
\[
 \ll
 \begin{cases}
  N^{2-7c/2}/Q,&d=4,\\
  N^{3/2-5c/2}/\sqrt Q,&d=3
 \end{cases}
\]
by (3), with the primitive normal of \(U\) in dimension three. Every dual row of scaled length \(l\) pairs with each difference to an element of \(A\) of both sizes \(O(l)\); every nonzero row pairs nontrivially with at least one difference. Thus its length is \(\gg1\). For the real successive minima \(b_1\le\dots\le b_{2d}\), dividing orthonormal coordinates along a shortest independent flag by the respective \(b_i\) gives minimum at least one. Packing gives \(\prod b_i\ll\operatorname{covol}\) of the scaled lattice. Greedily choose \(d\) independent \(K\)-rows of increasing lengths \(l_h\le b_{2h-1}\). Thus \(\prod_h l_h^2\ll\operatorname{covol}\). Each row has \(O(1+l_h^2)\) possible pairings by norm spacing. Fix the shortest \(d-2\) values. The fibre lies in an affine two-plane and contributes \(N^{o(1)}\) by E5. The number per arc is therefore at most \(N^{o(1)}\max(1,\operatorname{covol})^{(d-2)/d}\). Adding the phase exponent gives (4). \(\square\)

[PROVED] Use I2's endpoint sets \(\mathcal Y_{j,t}(\kappa)\), \(j=1,7\), with \((c_1,c_7)=(2/5,3/8)\). Distinct states have \(d_{ab}\ne0\). For a set \(I\) of at least two slots put
\[
 Q_I=\mathrm N\gcd\big((d_{ab})_{\rm odd}:a,b\in I,\ a<b\big),
\]
where the odd part removes all primes above two. Put
\[
 B_0=251/96,\qquad q_j=(B_0-2+2c_j)/5,\qquad
 (q_1,q_7)=(679/2400,131/480),\qquad
 (s_1,s_7)=(201/400,49/80).
\]
For every fixed \(\kappa\), uniformly at both endpoints,
\[
 \#\{Y\in\mathcal Y_{j,t}(\kappa):Q_{[7]}\ge N^{s_j}\}
       \le N^{B_0+o(1)}.                                                \tag{5}
\]
If \(M_t=\sum_c n_c^7\) is the coarse moment and \(\eta>0\) is fixed, then
\[
 \#\{Y\in\mathcal Y_{j,t}(\kappa):\exists |I|=3,\ Q_I\ge N^{s_j+\eta}\}
 \ll N^{B_0+o(1)}+N^{-\epsilon_j(\eta)+o(1)} M_t,\quad
 \epsilon_j(\eta)=q_j-A_{c_j}(s_j+\eta)>0 .                            \tag{6}
\]

*Proof.* For a pair of distinct states at distance \(O(\rho)\), \(\rho=N^{-c_j}\), the I2 norm and tree count gives \(\ll N^{2+o(1)}\rho^2\) pairs (the pair computation in \(\mathrm{mixed\_minors}\)). A pair lies in \(O(1)\) relevant parent caps. Fix two slots in \(I\); the possible odd ideals common to their determinants with the other slots divide \((d_{ab})\). Their number is \(N^{o(1)}\) by the ideal divisor bound of E5 and (1). If \(Q_I\ge N^s\) the remaining slots in \(I\) all lie in one \(\Lambda_a(\mathfrak q)\) with \(Q\ge N^s\). Apply (4) over a cap of radius \(O(\rho)\) at one of the two points, using the Hopf projection identity. For \(I=[7]\) the exponent is \(2-2c_j+5A_{c_j}(s)\). Directly,
\[
 s_j=6(1/2-c_j/3-q_j),\qquad
 c_j/2<q_j,\quad 1-5c_j/4-s_j/2<q_j,\quad A_{c_j}(s_j)=q_j .
\]
This gives (5).

For \(j=7\) let a bin be a coarse cap; for \(j=1\) use intersections of a coarse cap with an occupied nearest-centre critical cell. Write \(m_B\) for its mass. Bounded overlap gives \(\sum_B m_B^7\ll M_t\) and the pair count, including \(O(N)\) diagonals, gives \(\sum_B m_B^2\ll N^{2-2c_j+o(1)}\). Bins with \(m_B\le N^{q_j}\) cost \(\le N^{B_0+o(1)}\). In each other bin choose six slots, including two of the indicated triple. Summing the possible ideals and applying (4) to its third slot gives \(m_B^6 N^{A_{c_j}(s_j+\eta)+o(1)}\). Sum over bins and triples. \(\square\)

[PROVED] Fix \(\eta>0\), \(d_0=\min(\eta/6,1/8)\). For any real two-plane \(\Pi\) and any translate of a right-\(\mathbf k\)-invariant module of index \(Q\ge N^{1/4+\eta}\), \(Q\le N^{O(1)}\), one has
\[
 \#\{z\in z_*+\Lambda:z\cdot z=m,\ |P_{\Pi^\perp}z^+|\le C R_+ N^{-3/8}\}
 \ll N^{3/8-d_0+o(1)} .                                                 \tag{7}
\]
If each depth-\(t\) exact-word coset tube of this aperture admits \(N^{\gamma+o(1)}\) such translates covering its chosen shell lifts except for \(N^{3/8-d_1+o(1)}\) words, uniformly with \(0\le\gamma<d_0\), \(d_1>0\), then
\[
 (0,\tfrac83(1+\min(d_0-\gamma,d_1)))\subseteq\mathfrak R_{\rm all}.     \tag{8}
\]

*Proof.* Use arcs of length \(N^{-1/4}\) in (4)'s proof. The widths, in decreasing order, have exponents \(1/4,3/8,3/8,1/2\) below \(R_+\), by core tangency, the two transverse bounds and the sphere equation. For \(\theta=\log_N Q\), the scaled dual covolumes in dimensions four and three are at most \(O(N^{1/2-\theta})\), \(O(N^{1/2-\theta/2})\) respectively. The same two-plane fibres give the total exponent
\[
 \max\{1/4,\ 1/2-\theta/2,\ 5/12-\theta/6\}\le3/8-d_0.
\]
Since the estimate is uniform in \(\Pi\), summing (7) and adding the uncovered words gives the exponent \(3/8-\min(d_0-\gamma,d_1)\) on each coset tube. Appendix E encodes each exact-cost projective word with bounded multiplicity in its doubled lifts. The checked F1 depth split and F4 truncated Gibbs criterion give (8) by the computation of \(\mathrm{remainder}\,(4)\) at \(a=3/8\). \(\square\)
