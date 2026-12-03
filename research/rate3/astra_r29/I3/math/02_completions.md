[PROVED] Let \(q=z/R\) for the rows of \(01\), and put \(d_\pm(q,v)=\min(|q-v|,|q+v|)\) on projective unit quaternions. In any real two-plane tube \(|P_{\Pi^\perp}q|\le Cr\), the rows whose projected phases belong to an interval of length \(l\in[r,1]\) number
\[
 \ll (1+l/r)N^{1/8+o(1)}.                                                   \tag{5}
\]
The same bound holds for a projective ball of radius \(l\) intersected with the tube.

*Proof.* An interval of length \(r\) lies in a spherical ball of radius \(O(r)\). Relative to its centre the first-place row widths are \(O(Rr^2,Rr,Rr,Rr)\), the second-place widths \(O(R')\). In affine rank at most two apply E5. In rank three the first-place three-volume is \(O((Rr)^3)\) and the primitive normal has height \(\gg1\). F2 and E5 give \(N^{o(1)}(1+RR'r)\). In rank four use integral dual forms on \(A^4\). Scale their two real coordinate systems by the indicated widths. The resulting dimension-eight lattice has determinant \(\asymp(RR')^4r^5\asymp N^{1/8}\). Its successive minima \(\mu_i\) have product \(\ll N^{1/8}\) by the successive-minima estimate of S4al, packets (2). The first \(2i-1\) real independent vectors have \(K\)-rank at least \(i\). Choose four \(K\)-independent forms of scaled lengths \(\lambda_i\le\mu_{2i-1}\), with \(\prod_i\lambda_i^2\ll N^{1/8}\). Each form pairs nontrivially with some row difference, so the integral norm gives \(\lambda_i\gg1\). A form takes \(O(1+\lambda_i^2)\) values by two-place norm spacing. The two shortest give \(O(N^{1/16})\) pairs of values and E5 applies to each joint fibre. Subdivide the interval. The projection of a projective ball meets at most two arcs of length \(O(l)\), since projected lengths are \(1+O(r^2)\). \(\square\)

[PROVED] For two signed rows \(z_1,z_2\) in the tube, fix \(S=z_1+z_2\) and write
\[
 b=|S|/R,\qquad a=|z_1-z_2|/R=(4-b^2)^{1/2}.
\]
If \(b\ge C_1 r\) for a sufficiently large fixed \(C_1(C)\), and \(a>0\), their completion count is at most
\[
 N^{o(1)}\left[1+(a\,h_S)^{-1/3}\right],                                   \tag{6}
\]
where \(h_S=|s||s'|\) for an \(A\)-primitive vector \(s\) on \(KS\). Either sign of either original slot is allowed when specified in advance.

*Proof.* Put \(D=(z_1-z_2)/R\), so \(D\perp S\), \(|D|=a\). Its transverse component is \(O(r)\). Its component along \(P_\Pi S\) is \(O(r^2/b)\) by orthogonality, since \(|P_{\Pi^\perp}S|\ll Rr\). About the axis \(\Pi\cap S^\perp\) in the three-space \(S^\perp\), \(D\) therefore belongs to the sphere of radius \(a\) within \(O(r)\) of the axis. In the two signs along the axis the three-dimensional hull volumes of the corresponding \(z_1\) are \(\ll R^3r^4/a\), by the spherical sagitta for \(a\gg r\) and by \(O(R^3a^3)\) for \(a\ll r\). All \(z_1\) satisfy \(2\langle z_1,S\rangle=|S|^2\). In affine rank three apply F2 with this hull volume and normal height \(\asymp h_S\). Passing between \(A^4\) and the fixed order lattice changes primitive height by bounded factors, by commensurability. Use \(RR' r^{4/3}\asymp1\). In rank at most two apply E5. \(\square\)

[PROVED] Put \(p_v(z)=zvz^{-1}\), \(v^2=-1\), \(v\) unit imaginary. For \(h\in\{5,7\}\) let \(e_i=1\) for \(1\le i\le h\) and \(-1\) for \(h<i\le2h\). Count ordered distinct projective words with
\[
 \sum_{i\le h} z_i=\sum_{i>h} z_i=W,\qquad |W|\ge hR/2,\qquad
 |p_v(z_i)-p_v(W)|\le4r .
\]
Write \(D_* =\max_{i,j}d_\pm(q_i,q_j)\). Uniformly in \(v\), the contribution with \(D_*\le C_2 N^{-5/16}\), for fixed \(C_2\), is
\[
 \ll N^{1+(2h-3)3/16+o(1)}.                                                  \tag{7}
\]
*Proof.* Fixing any one row restricts all rows to the \(O(r)\)-tube of the plane with fibre \(p_v^{-1}(p_v(z_i))\), by \(|p_v(q)-x|=2|P_{\Pi_{v,x}^\perp}q|\). There are \(O(N)\) choices for that row by the word count. For \(D_*\ll r\), choose \(2h-1\) rows with one anchor and use (5), then solve the last slot by addition. This costs \(N^{1+(2h-2)/8+o(1)}\).

For \(D_*\ge C_3r\) with \(C_3\) sufficiently large there is a pair among \(y_i=e_iq_i\) with \(|y_i-y_j|\gg1\) and \(|y_i+y_j|\gg D_*\). If \(D_*\ge1/10\), use a maximizing pair. Otherwise the \(y_i\) lie near opposite ends of a single axis. Both sign classes occur because \(\sum y_i=0\). Some pair from opposite classes has projective distance at least \(D_*/2\), by the triangle inequality applied to a maximizing pair. Its ordinary difference has length \(\gg1\). Fix the two indices. Of the other \(2h-2\) slots choose one anchor and then \(2h-3\) rows in its projective \(C_2N^{-5/16}\)-ball and its \(O(r)\)-tube. Equation (5) bounds each number by \(N^{3/16+o(1)}\). The signed pair sum is fixed. Apply (6) with \(a\gg1,\ b\gg D_*,\ h_S\gg1\). \(\square\)

[PROVED] For every fixed \(C_4\) the total number of ordered distinct projective word pairs with \(d_\pm(q_1,q_2)\le C_4 r\) is \(\ll N^{7/8+o(1)}\).

*Proof.* Use the integral matrices \(M(z_i)\) at \(\pi\) of \(01\), with determinant valuation \(t+4\). For \(g=z_2z_1^{-1}\) the local elementary divisors of \(M(g)\) are \(\pi^{-j},\pi^j\), \(0\le j\le t+4\), up to units. Indeed diagonal reduction over a valuation ring uses a least-valuation entry as pivot; the valuations sum to zero. The columns of \(M(z_1)\) generate a lattice in \(A_\pi^2\cap M(g)^{-1}A_\pi^2\), of index \(2^{t+4-j}\) in this intersection. Thus a fixed \(g\) occurs \(O(N/2^j)\) times: count column lattices by the triangular-basis formula of \(01\). Two matrices with equal column lattice have integral quotient \(M(z_1)^{-1}M(\widetilde z_1)\), and \(z_1^{-1}\widetilde z_1\) has bounded denominators and norm one at both real places as in \(01\).

For a fixed integer \(c\ge0\), large enough for the inverse linear map \(M^{-1}\), put \(J=\pi^{j+c}\), \(S_0=2^j\). The coordinates of \(f=Jg\) belong to \(A\), since \(g\in A[1/2]^4\) and \(\pi^jM(g)\) is integral. Choose its sign near \(1\) projectively, allowing a factor two. Then
\[
 0<J-f_0\ll Jr^2,\quad |(J-f_0)'|\ll |J'|,\quad
 |f_3|\ll Jr,\quad |f_3'|\le |J'|.
\]
Equality \(f_0=J\) is projective coincidence. Norm separation including zero gives \(O(S_0r^2)\) choices for the nonzero defect, and \(O(1+S_0r)\) for \(f_3\). Given both, \(f_1^2+f_2^2=J^2-f_0^2-f_3^2\) has \(N^{o(1)}\) solutions by the binary divisor argument of \(01\). Multiplying by the lattice multiplicity and summing gives \(N^{o(1)}(Nr^2+N^2r^3)\). \(\square\)

[PROVED] Put \(b_5=4,\ b_7=7\). Uniformly in \(v\), the count of the tuples of (7) coverable by \(b_h\) projective quaternion balls of radius \(Cr\), without the upper restriction on \(D_*\), is
\[
 \ll N^{a_h+o(1)},\qquad a_5=79/32,\quad a_7=61/16 .                      \tag{8}
\]
*Proof.* For \(D_*\ll r\) apply the small-diameter estimate in the proof of (7). Otherwise choose the pair solved by (6) there. Partition the remaining \(2h-2\) slots into \(b\le b_h\) nonempty groups of diameters \(\le2Cr\). Only finitely many slot partitions occur. One group contains a distinct pair. Choose it globally in \(N^{7/8+o(1)}\) ways. Each of the \(b-1\) other anchors lies in the \(O(r)\)-tube determined by the first row, which contains at most \(N^{13/32+o(1)}\) words. Indeed G1, 03 (2), with the checked S4al value \(b=1/4\), gives the exponent \(1-(5-1/4)(3/8)/3=13/32\) at exact cost; summing the smaller costs uses monotonicity of the radius. The remaining \(2h-3-b\) free slots have \(N^{1/8+o(1)}\) choices each by (5). Apply (6) to the solved pair. The exponent is \(7/8+(b-1)13/32+(2h-3-b)/8\), increasing in \(b\). \(\square\)

[PROVED] In the state selection at \(v=k\), put \(n_*(W)=\#\{z:|p(z)-p(W)|\le6r\}\). The order-fourteen contribution with \(n_*(W)\le N^\sigma\), \(1/4\le\sigma\le3/8\), without any restriction on denominator height or independent relations, is
\[
 \ll N^{5/4+10\sigma+o(1)}.                                                        \tag{8a}
\]
*Proof.* There are at most \(N^{5/4+o(1)}\) ordered pairs with \(|p(z_1)-p(z_2)|\le 10r\). In the preceding local multiplicity proof take \(g=z_1^{-1}z_2\), using conjugate rows for the lattice count, so a quotient has multiplicity \(O(N/2^j)\). The two coordinates of \(Jg\) transverse to \(K(k)\) are \(O(Jr)\) at the first place and \(O(|J'|)\) at the second. Norm spacing gives \(O((1+2^j r)^2)\) choices. The other two coordinates have fixed sum of squares, hence \(N^{o(1)}\) choices. Summing gives \(N^{o(1)}(N+N^2 r^2)\).

For \(D_*\ll r\) use the small-diameter bound in (7). Otherwise choose the two indices of the pair completed by (6) as in (7). Among the other twelve slots choose two by the global pair count. For an \(r/2\)-separated maximal net, some centre \(b\) satisfies \(|b-p(W)|\le r/2\). Only \(O(1)\) such candidates lie within \(5r\) of the first chosen state. For each contributing \(b\), \(B(b,5r)\) contains all the remaining states and has occupancy at most \(n_*(W)\). This gives \(N^{10\sigma}\) choices before the final pair completion. \(\square\)
