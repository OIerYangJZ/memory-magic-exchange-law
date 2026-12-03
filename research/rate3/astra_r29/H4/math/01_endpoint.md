[PROVED] Let \(A=\mathbb Z[\sqrt2]\), \(K=\operatorname{Frac}(A)\), \(N=2^t\), \(a=3/8\), \(r=N^{-a}\), and let \( '\) denote the second embedding. For every fixed \(C>0\),
\[
 \sup_{x\in S^2}|D_t\cap B(x,Cr)|\le N^{13/32+o(1)}. \tag{1}
\]

*Proof.* Put \(n_t=(\sqrt2)^t(1+\sqrt2)^{t\bmod 2}\). Use the S4al signed lifts \(u\) of norm \(n_t\), \(2u=w\in A^4\), and write \(R,R'\asymp N^{1/4}\) for the two radii of \(w\). In the unit first sphere their lifts over the cap have distance \(O_C(r)\) to its Hopf circle in the plane \(\Pi\). Partition its phase into \(O_C(N^a)\) cells of length \(\asymp r\). Each cell lies in a chordal ball of radius \(O_C(r)\) in \(S^3\). Fix \(0<h<1/100\), \(l=rN^{-h}\). Subdivide each cell into \(O_C(N^{3h})\) sets of diameter \(O(l)\) by packing disjoint \(l/2\)-balls in a concentric ball of radius \(O_C(r)\). Write \(J\) for such a set.

In unit coordinates at the centre of \(J\) write the sphere as \((1-U,X,Y,Z)\), where \(U=O(l^2)\), \(X,Y,Z=O(l)\) and \(X^2=2U-U^2-Y^2-Z^2\). Put \(\sigma=a+h\). Use the degree-\(\le d\) reduced monomials \(X^iY^jZ^kU^m\) with \(i\le1\). Their index sums are \(I=\sum i=\binom{d+2}{3}\), \(L=\sum j=\sum k=\sum m=(d+1)I/2\), by summing over total degrees. For the integral unrotated coordinates reduce by \(S(w)=w\cdot w-4n_t\) in one coordinate. After extracting the radii column by column, the unit basis changes under orthogonal substitution, translation and monic reduction, in both directions, are \(O_d(1)\). The norm of each full-column minor is at most
\[
 O_{C,d}(1)(RR')^{I+3L}l^{I+4L}
 \ll_{C,d}N^{(1/2-\sigma)I+(3/2-4\sigma)L}=o(1)
\]
for \(d=d(h)\) large. Integral norms force rank deficiency. A maximal invertible minor and one further column give \(G_J\ne0\) in the integral reduced basis with \(S\nmid G_J\), \(G_J|_J=0\), degree \(\le d\) and both-place coefficient heights \(N^{O_d(1)}\).

For full affine rank in \(J\), apply the dual-form construction of S4al, packets (2), to differences from an integral row. The first widths are \(O(Rl^2),O(Rl),O(Rl),O(Rl)\), the second radius \(O(R')\). The scaled form lattice has covolume \(\asymp (RR')^4l^5\). Its real minima \(\mu_i\) give four independent \(K\)-forms of scaled lengths \(\lambda_i\le\mu_{2i-1}\), with \(\prod_i\lambda_i^2\ll(RR')^4l^5\). Each gives a nonzero integral pairing on some difference, bounded at both places by \(O(\lambda_i)\), so \(\lambda_i\gg1\). Reorder \(H_i\asymp\max(2,\lambda_i)\) decreasingly, \(t_i=2\log_N H_i\). The transformed integral coordinates and cleared coefficients have both-place heights \(N^{O_d(1)}\) by adjugates. Write \(u_2=t_2,v=t_3,s=t_4,T=2u_2+v+s\le2-5\sigma+o(1)\). Every two-plane pulls back to a two-plane of fixed-norm rows with \(N^{o(1)}\) points by E5. S4al, algebra (A2), (B), global (2), (7)–(8) and reduction, applied to the transformed quadric and \(G_J\), give at most \(d\) assigned hyperplanes. The curve, quartic and degree-\(m\ge6\) contributions off them have respective upper exponents
\[
 u_2/4,\qquad (u_2+s)/2,\qquad
 \min\left(s+u_2/4,\max\left\{(u_2+v)/\sqrt m,(u_2+v)/(2\sqrt m)+u_2/4\right\}\right).
\]
Only components meeting the affine chart occur. Each exponent is \(\le T/4\) since \(u_2\ge v\ge s\ge0\), \(2(u_2+v)/\sqrt m+u_2\le T\), and \(s+u_2/4>T/4\) implies \(T>(7u_2+4v)/3\ge4(u_2+v)/\sqrt6\). At smaller affine rank assign one hyperplane. The off-hyperplane total is \(\ll N^{a+3h+(2-5\sigma)/4+o(1)}\).

Assign the remaining rows of each \(J\) disjointly to its hyperplanes. Pieces of size \(\le N^{1/32}\) cost \(O_d(N^{a+3h+1/32})\). Each larger piece spans a three-flat by E5. Let \(\nu\) be its first-place unit normal, signed to give nonnegative offset. Write \(N^y=|n||n'|\) for the height of a primitive dual-order normal and \(N^{-g}\) for the section radius on the unit sphere. An integral three-fold wedge gives \(y=O(1)\), and integrality gives \(y\ge-o(1)\). Put \(N^z=\#\mathrm{piece}\). The diameter is \(O(Rr)\) in numerator coordinates. When \(g<a\) the section sagitta bounds a tetrahedral volume by \(O(R^3r^4N^g)\). When \(g\ge a\) the volume is \(O(R^3N^{-3g})\). A maximal-volume based simplex bounds the hull volume to a constant factor by Cramer's rule. F2 therefore gives
\[
 y\le g-3z+o(1)\quad(g<a),\qquad
 y\le3/2-3g-3z+o(1)\quad(g\ge a).
\]
Indeed F2 bounds the count by \(N^{o(1)}(1+R'(V/N^y)^{1/3})\) for hull volume \(V\). Hence \(\min(a,3/32)-o(1)\le g=O(1)\). Put \(\gamma=\min(a,g)\). Since every row of the unit section is \(O(N^{-g})\) from \(\nu\), one normal direction meets \(O(N^{a-\gamma})\) phase cells, allowing either sign. Moreover \(|P_{\Pi^\perp}\nu|\ll N^{-\gamma}\).

Group the bounded exponents \(y,g,z\) in layers of width \((\log N)^{-1/2}\), allowing \(o(1)\) in exponents. By F5, unit-balanced normals lie in a body of widths \(O(N^{y/2+o(1)})\) along \(\Pi\), \(O(N^{y/2-\gamma+o(1)})\) transverse to \(\Pi\), and conjugate radius \(O(N^{y/2+o(1)})\). Right multiplication by the Hopf axis preserves the dual lattice and the body, and squares to \(-1\), so its nonzero \(K\)-span has rank two or four. Independent body vectors and their \(\sqrt2\)-multiples generate a full-rank sublattice in this span with fundamental parallelepiped in a bounded dilation. Counting translates in each coset bounds the number of balanced normals by sectional volume divided by saturated covolume up to constants. The resulting upper exponents are \(4y-2\gamma\) in rank four and \(2y-X_0\) in rank two, where \(N^{X_0}\) is the saturated plane height (F5). In rank two, G3(b) projects each piece onto a line of generator height \(\asymp N^{y-X_0}\), with E5 fibres. Its two projection diameters are \(O(RN^{-\max(a,g)})\), \(O(R')\). By H3,
\[
 2y-X_0\le y+1/2-\max(a,g)-z+o(1).
\]
For each normal there are \(O_d(N^{a-\gamma+3h+o(1)})\) assigned pieces, including all offsets. Adding \(a-\gamma+z\) to the normal-count exponent gives in ranks four and two, respectively,
\[
 \begin{array}{c|cc}
    &4&2\\ \hline
 g<a &a+g-11z &1/2-3z\\
 g\ge a&6-12g-2a-11z&2-4g-3z .
 \end{array}
\]
Each entry is \(\le13/32\) for \(z\ge1/32\). Summing and taking \(h\downarrow0\) after the upper log limit gives (1). \(\square\)

[PROVED] Let \(n_c=|D_t\cap B(c,r)|\) for a maximal \(r/2\)-separated net of centres, \(M_k=\sum_c n_c^k\), \(H(m)=\#\{c:m\le n_c<2m\}\), \(z=\log_N m\). Uniformly on nonempty dyadic layers \(m\ge2\),
\[
 H(m)m^2\le N^{5/4-(z-3/8)_+/2+o(1)},\qquad
 M_k\le N^{(26k+27)/64+o(1)}\quad(k\ge3\text{ fixed}). \tag{2}
\]

*Proof.* Choose one signed numerator per state. At an odd rational prime \(p\), put \(M=p^2\). Elements of a translate of \(p^b A\) in a two-place box of interval lengths \(U,V\) number \(\le1+UV/M^b\), since distinct first coordinates differ by \(\ge M^b/V\). If the translate representative belongs to both intervals its exclusion removes the additive one.

For signed \(u,v\) in distinct states, the projective quotient corresponding to \(q=\bar u v/n_t\) has even tree distance \(2j\), \(0\le j\le t\). Put \(D=(\sqrt2)^j,\ S_0=2^j,\ b=Dq\in\tfrac12 A^4\), from the fixed-norm lift at level \(2j\). Then \(|b|=|b'|=D\). Each quotient occurs at most \(O(N/S_0)\) times since, for the midpoint \(m_0\) of the segment from \(o\) to \(q o\), the inverse first vertex is in \(B(m_0,t-j)\) by the tree metric, and vertex stabilizers and signs are bounded. For a prescribed pair of coordinates of \(2b\), the two other coordinates represent a fixed sum of two squares in \(A\), with \(N^{o(1)}\) choices. Indeed the principal ideal of \(x+iy\) in the integers of \(K(i)\) divides the fixed nonzero norm element, which has absolute norm \(N^{O(1)}\). E5's divisor bound applies, and a quotient unit of relative norm one lies in a fixed bounded set at both complex places. For zero norm \(x=y=0\).

For distinct states within \(2r\) the two numerator coordinates transverse to the Clifford torus are \(O(Dr)\) at the first place since the Hopf image of \(q\) is within \(2r\) of the pole. Their pair has \(O((1+S_0r)^2)\) choices by the spacing bound with modulus one. Multiplying by \(N^{o(1)}N/S_0\) and summing over \(j\) bounds the global count by \(N^{5/4+o(1)}\). Net cap multiplicities are bounded. Hence \(H(m)m^2\ll N^{5/4+o(1)}\).

Suppose also that \(2u\equiv2v\bmod pA^4\) and the unit signed lifts are within \(O(r)\). Then
\[
 0<D-b_0\ll Dr^2,\qquad |b_3|\ll Dr,\qquad
 2(b_0-D)\in p^2 A,\quad 2b_3\in p A .
\]
Indeed \(q-1=\bar u(v-u)/n_t\) is in \(pA_{(p)}^4\), \(A_{(p)}=A\otimes\mathbb Z_{(p)}\), and \(2(1-\operatorname{Re}q)=|q-1|^2\). Since \(2,D,n_t\) are \(p\)-units and \(2b\) is integral the displayed congruences hold globally. Equality \(b_0=D\) would force \(u=v\). With comparison \(2D\) (conjugate \(2D'\)), the choices for \(2b_0,2b_3\) are bounded by \(O(S_0r^2/M^2)\) and \(O(1+S_0r/M)\), respectively. The binary norm count and the midpoint bound give, after summing \(j\),
\[
 \#\{(u,v)\}\ll N^{o(1)}(Nr^2/M^2+N^2r^3/M^3). \tag{3}
\]

For \(h,d,J,G_J\) in (1)'s proof and fixed \(\theta>0\), take a common pool of \(O_d(1+\log N)\) odd primes \(p\asymp N^{\theta/2}\). Divide \(G_J\) modulo \(S\) in \(w_4\) to obtain \(A_0+w_4 A_1\ne0\). The polynomial
\[
 W=A_0^2-(4n_t-w_1^2-w_2^2-w_3^2)A_1^2
\]
is nonzero, since the quadratic factor has rank-four homogenization, is irreducible and has odd valuation on itself. Its coefficients at both places have height \(N^{O_d(1)}\). For every \(J\) choose one \(p\) in the pool avoiding the absolute norm of one nonzero coefficient. Such a norm has \(O_d(1+\log N)\) prime divisors. For the prime count, writing \(\vartheta(x)=\sum_{p\le x}\log p\), dyadic summation of \(\vartheta(2m)-\vartheta(m)\le\log\binom{2m}{m}\le2m\log2\) gives \(\vartheta(x)\ll x\), and \(2m\log2-\log(2m+1)\le\log\binom{2m}{m}\le\sum_{p^j\le2m}\log p=\vartheta(2m)+O(\sqrt m\log^2 m)\) gives \(\vartheta(x)\gg x\). Hence \([x,C_0 x]\) contains \(\gg x/\log x\) primes for sufficiently large fixed \(C_0\).

Over each residue field of size \(q_p\) above the chosen \(p\), \(W\) has \(O_d(q_p^2)\) zeros by induction on the variables and the univariate root bound. Over each zero the sphere supplies at most two fourth coordinates. The residue fields in \(A/pA\) have sizes multiplying to \(p^2\) since \(p\) is odd. Thus \(J\) occupies \(O_d(p^4)\) residue classes. Divide each cap into its patches \(J\) and each patch into its occupied classes at the chosen prime. Put \(M_0=N^\theta\). There are \(O_{C,d}(N^{a+3h}M_0^2)\) buckets per cap. When \(m\gg N^{a+3h} M_0^2\) by a power, Cauchy–Schwarz and diagonal subtraction give \(\gg m^2/(N^{a+3h}M_0^2)\) distinct ordered pairs in common buckets per counted cap. Summing (3) over the pool and using bounded cap multiplicity gives
\[
 H(m)m^2\ll N^{o(1)}N^{a+3h}\left(Nr^2+N^2r^3/M_0\right).
\]
Along any sequence with \(z\to z_*>a\), take \(0<\theta<(z_*-a-3h)/2\) then let \(h\downarrow0,\ \theta\uparrow(z_*-a)/2\). The first term is smaller since \(z_*\le13/32\) by (1). For \(z_*\le a\) use the unrestricted pair count. Compactness of the exponent interval gives the uniform first inequality. The moment exponent on these layers is
\[
 5/4+(k-2)z-(z-a)_+/2
 \le 5/4+(k-2)13/32-1/64=(26k+27)/64 .
\]
Sum the \(O(\log N)\) layers and the \(O(N)\) singleton contribution. \(\square\)

