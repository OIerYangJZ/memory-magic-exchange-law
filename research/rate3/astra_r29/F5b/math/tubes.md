[PROVED] Let \(N=2^t,\ a=2/5,\ e=N^{-a},\ R=\sqrt{\sigma_1 n_t},\ R'=\sqrt{\sigma_2 n_t}\asymp R\asymp N^{1/4}\), with numerator order \(\mathcal O\) and norm \(n_t\) of Appendix E. For a real two-plane \(\Pi\) in \(\mathbb R^4\) put
\[
 X_\Pi=\{v\in\mathcal O:v\cdot v=n_t,\ \operatorname{dist}(\sigma_1v/R,\Pi\cap S^3)\le C_0e\}.
\]
Partition the circle by \(J\) of phase lengths \(\asymp eN^\eta\) consisting of \(\asymp N^\eta\) cells \(F\) of length \(\asymp e\), for fixed \(0<\eta<1/20\). Assign \(O(1)\) affine hyperplanes per packet. Uniformly in the assignments, partition and \(\Pi\),
\[
 \sum_{J,H}\#\{v\in X_\Pi:\arg P_\Pi v\in J,\ \sigma_1v\in H\}
 \le N^{a-\eta/7+o(1)}.                                                   \tag{1}
\]

*Proof.* Put \(z_0=6\eta/7,\ f=\eta/21\). Discard cells with \(a_F\ge N^f\). By the all-circle fourth moment of S4be, their mass is at most \(N^{a-3f+o(1)}\). Section pieces of size \(\le N^{z_0}\), including at most two subpieces per section below, cost \(O(N^{a-\eta+z_0})\). A remaining group spans its section by E5, so it has a primitive dual-order normal \(n\) up to units and sign. Write
\[
 |\sigma_1 n|\,|\sigma_2 n|=N^y,\quad y\ge-o(1),\qquad
 r_H/R=N^{-g},\qquad \nu=\pm\sigma_1 n/|\sigma_1 n|,\qquad H/R=\{u:\langle\nu,u\rangle=c\},\quad c\ge0 .
\]
For a piece of size \(N^z\), \(z>z_0\), on an interval of length \(O(eN^h)\), \(0\le h\le\eta\), the first-place diameter is \(O(L)\), \(L=ReN^h\), and the piece lies within \(O(S)\) of a line, \(S=Re\), since \((eN^h)^2\ll e\). The section tangent plane at a point of the piece gives projected area \(O(LS)\) and normal height \(O(L^2/r_H)\) by the sphere equation. The convex hull volume is \(O(L^3 S/r_H)\). F2 therefore gives
\[
 z\le \tfrac14+\tfrac13\log_N(L^3S/(r_H N^y))+o(1),
 \qquad y\le g-\tfrac1{10}+3(h-z)+o(1).                                \tag{2}
\]
In particular \(g\ge1/10-3\eta/7-o(1)>0\) using \(h=\eta\); \(g\ge a\) is impossible since the section would meet only \(O(1)\) cells of mass \(<N^f\).

Let \(\Delta=|P_\Pi\nu|-c,\ \theta_\nu=\arg P_\Pi\nu\). By F4 in unit coordinates \(-O(eN^{-g})\le\Delta\ll N^{-2g}\) and the phase satisfies \(\big||P_\Pi\nu|\cos(\theta-\theta_\nu)-c\big|\ll eN^{-g}\). In the tangent range \(\Delta\le C'eN^{-g}\) put \(w=(a-g)/2\); otherwise \(w=-g-\frac12\log_N\Delta\). The quadratic cosine estimate at tangency and the derivative \(\gg\sqrt\Delta\) at crossings give at most two arcs, each of length \(O(eN^w)\), with
\[
 |\theta-\theta_\nu|_{2\pi}\ll N^{-g-w},\qquad w\le(a-g)/2+o(1).
\]
Split on these arcs and discard small pieces. On each remaining one put \(h=\min(w,\eta)\); its \(N^z\) points meet \(\gg N^{z-f}\) cells, so \(w\ge z-f-o(1)>0\). Group \(g,y,w,z\) in layers of widths \((\log N)^{-1/2}\); their ranges are bounded by (2), the fourth moment and these inequalities. Exponents below absorb the layer widths into \(o(1)\). For one primitive normal the number of packets of this layer, over *all* offsets, is at most \(N^{W+o(1)}\), with
\[
 W=[a-g-w-\eta]_+,\qquad W+g\le a-w-h+o(1).                           \tag{3}
\]
Indeed all phases lie within \(O(N^{-g-w+o(1)})\) of one of the two signed normal phases. For \(W=0\) use \(g\le a-2w+o(1)\); otherwise use \(h\le\eta\). There are \(O(1)\) assigned sections per packet.

By F5, balanced normals of the layer lie in a symmetric body of first-place radii \(O(N^{y/2+o(1)})\) in \(\Pi\), \(O(N^{y/2-g+o(1)})\) in \(\Pi^\perp\), and second-place radius \(O(N^{y/2+o(1)})\). Let \(l\) be the \(\mathbb K=\mathbb Q(\sqrt2)\)-rank of its integral dual-order vectors, \(N^X\) the saturated height of their span at ranks \(2,3\). The count of primitive directions is at most \(N^{\max(0,P_l)+o(1)}\), where
\[
 P_1=0,\quad P_2=2y-X,\quad P_3=3y-g-X,\quad P_4=4y-2g.
\]
Rank one uses G2. At other ranks the sectional Minkowski volume is \(O(N^{ly-(l-2)g+o(1)})\), since at least \(l-2\) directions at the first place belong to \(\Pi^\perp\); the covolume is \(\asymp N^X\) with \(X=0\) in rank four. Independent body vectors and their \(\sqrt 2\)-multiples give a full sublattice with fundamental parallelepiped in a fixed dilate of the body, hence the volume-over-covolume bound by counting cosets, as in S4be \(\mathrm{sections}(4)\).

In rank two G3(b), (H3) and E5 give \(N^z\ll N^{o(1)}(1+LR'N^{X-y})\) by projecting onto an affine line in the span. In rank three write the span as \(\mathfrak m^\perp\), \(h(\mathfrak m)=N^X\). Projection onto this span puts the section points in an affine plane of first projected area \(O(LS)\) and second diameter \(O(R')\); the projected difference lattice in the plane has covolume \(\asymp N^{y-X}\) by G3(a). Full \(\mathbb K\)-rank two of the projected differences gives the volume-over-covolume estimate using two independent differences and their \(\sqrt2\)-multiples in a dilate of the first difference body times the second ball. Each projection has at most two lifts by the norm equation on its line. Lower rank would put the original piece in an affine two-plane, excluded by E5. Thus \(N^z\ll N^{o(1)}(1+LS(R')^2 N^{X-y})\). Substituting (2), at ranks \(2,3,4\) respectively,
\[
 \begin{aligned}
 P_2&\le y+1/10+h-z\le g+4(h-z)+o(1),\\
 P_3&\le 2y-g+1/5+h-z\le g+7(h-z)+o(1),\\
 P_4&\le 2g-a+12(h-z)\le g-2w+12(h-z)+o(1).
 \end{aligned}                                                        \tag{4}
\]
If the positive part is zero, \(W+z\le a-\eta/7+o(1)\): for \(W=0\) use \(z\le\eta+f+o(1)\), otherwise \(z-w\le f+o(1)\) gives \(W+z\le a-g-\eta+f+o(1)\). For a positive \(P_l\), (3), (4) and \(h\le w,\eta\) give the layer mass exponent
\[
 W+P_l+z\ \le\
 \begin{cases}
 a+2\eta-3z+o(1),&l=2,\\
 a+5\eta-6z+o(1),&l=3,\\
 a+8\eta-11z+o(1),&l=4 .
 \end{cases}
\]
Since \(z>6\eta/7\) all three bounds are at most \(a-\eta/7+o(1)\). Summing the \(N^{o(1)}\) layers proves (1). \(\square\)

[PROVED] Uniformly over all real two-planes and fixed \(C_0>0\),
\[
 \sup_\Pi |X_\Pi|\le N^{\,2/5-1/140+o(1)}=N^{11/28+o(1)} .              \tag{5}
\]
Indeed use \(d\ge2,\ 0<\eta<(d-1)/(20(d+2))\). The S4al packet determinant and point count apply in the frame of any great circle. In its unit midpoint frame \((1-U,X,Y,Z)\) the tube gives \(|Y|+|Z|\ll e,\ |X|\ll B=eN^\eta,\ |U|\ll B^2\) and \(X^2=2U-U^2-Y^2-Z^2\). With \(I={d+2\choose3},\ \mathcal L=(d+1)I/2\), the ordinary integral determinant has norm
\[
 \ll_d (RR')^{3\mathcal L+I}B^{2\mathcal L+I}e^{2\mathcal L}
 \ll_d N^{(I-\mathcal L)/10+(2\mathcal L+I)\eta}=o(1).
\]
It vanishes. For affine rank four the differences have first widths \(O(RB^2),O(RB),O(Re),O(Re)\) and second widths \(O(R')\); the S4al scaled dual form lattice has covolume \(\asymp N^{3\eta}\). Thus its four independent integral forms give the same coordinate product bound \(\prod_i H_i^2\ll N^{3\eta}\). The remaining hypotheses of the checked S4al packet component estimates are a nonsingular norm quadric totally definite in both affine embeddings, the degree-\(d\) auxiliary independent of this quadric, polynomial integral heights after interpolation, and E5 on affine two-planes. They hold unchanged under the integral form coordinates; the choice of \(\Pi\) entered only the displayed widths. Thus outside \(d\) hyperplanes a packet contains \(\le N^{3\eta/4+o(1)}\) points by S4al \(\mathrm{packets}(2)\) and corrected algebra (A2). Affine rank at most three uses one hyperplane. The off-section total is \(\ll N^{a-\eta/4+o(1)}\). Apply (1) to the selected sections. Taking upper exponents first as \(t\to\infty\), then \(\eta\uparrow1/20\) through admissible \((d,\eta)\), proves (5). For \(8\mid t\) a positive lift of either pole control \(\widetilde A=2I,\rho_t\) assigns mass \(\gg N^{1/2}/(t+3)\) to the pole fibre. Its critical cells therefore have fourth moment \(\gg N^{4/5}/(t+3)^4\) by Hölder over \(O(N^{2/5})\) cells, violating the first deletion estimate and (5).

[PROVED] In every round \(i<r\) of Theorem \(\mathrm{rate52}\) every \(0<\alpha<141/56\) is an exchange rate. Let \(C_k(\epsilon)\) be the maximal count of projective words of minimum \(T\)-count \(k\) in the \(\epsilon\)-tube about any great circle. By the numerator representation and (5),
\[
 C_k(c2^{-ak})\le 2^{(a-\tau)k+o(k)},\qquad \tau=1/140 .
\]
For \(j\le k\), cut a minimum word after its first \(k-j\) rotations of angle \(\pi/4\) about Pauli axes, collecting its Clifford frame on the right. Conjugation by a Clifford permutes the signed axes; a rotation about a negative axis equals the positive-axis rotation times a Clifford on the right. Adjacent identical positive axes would collapse to a Clifford, contradicting minimality. Thus there are \(O(2^{k-j})\) prefixes and the suffix has minimum \(T\)-count \(j\). Left translations map great circles isometrically to great circles, giving
\[
 C_k(\epsilon)\ll 2^{k-j}C_j(\epsilon).
\]
Put \(\epsilon=c2^{-L},\ j_0=\lfloor L/a\rfloor,\ \beta_0=1+(1-a+\tau)/a=141/56\). For \(k\le j_0\) the critical estimate applies by inclusion. For \(k>j_0\) use \(j=j_0\) to get \(\log_2 C_k(\epsilon)\le k-(1-a+\tau)j_0+o(j_0)\) whenever the tube is nonempty. Since \(a-\tau\le1/\beta_0\), for \(\alpha<\beta<\beta_0\) both bounds give \(C_k(\epsilon)\le 2^{k/\beta+o(k)}\) for \(k\le\beta L+O(1)\): in the second range use \(\beta-1<(1-a+\tau)/a\). Hence the truncated Gibbs sum with weight \(2^{-k/\alpha}\) is bounded by \(O(1)+\sum_k 2^{-k(1/\alpha-1/\beta)+o(k)}<\infty\). The Gibbs lemma in Theorem \(\mathrm{rate52}\) with alphabet \(K_0\ll2^L\) and cutoff \(\lceil\alpha\log_2 K_0\rceil\) gives the stated exchange rate. \(\square\)

[PROVED] In the rank-three exponent inequalities (2)–(4) the bound \(a-\eta/7\) at the threshold cannot be decreased. For \(0<\eta<1/20\) set
\[
 z=6\eta/7,\quad h=w=\eta,\quad g=a-2\eta,\quad
 y=3/10-11\eta/7,\quad X=1/10-12\eta/7,\quad W=0.
\]
Then \(y,X>0,\ w=(a-g)/2,\ z\le w+f\), and
\[
 y=g-\tfrac1{10}+3(h-z),\qquad
 z=\tfrac15+h+X-y,\qquad
 P_3=3y-g-X=a-\eta,\qquad W+P_3+z=a-\eta/7 .
\]
The packet-count exponent \(a-\eta\) is also attained in this exponent system. A large-piece test with threshold \(\tilde z_0<6\eta/7\) includes these exponents; a small-piece bound with threshold \(\tilde z_0\ge6\eta/7\) already costs \(a-\eta+\tilde z_0\ge a-\eta/7\).
