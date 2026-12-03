[PROVED] \(K=\mathbb Q(\sqrt2)\), \(O=\mathbb Z[\sqrt2]\), \(N=2^{4k}\), \(R=2^k\), \(Q_R=\{w\in\mathbb A^4:w\cdot w=R^2\}\), \(e=N^{-2/5}\), \(E=N^{-3/8}\). Identify \(S^3\) with the unit quaternions, put \(h(q)=q\mathbf k\bar q\), and write \(\mathbb C_{\mathbf k}=\langle1,\mathbf k\rangle_{\mathbb R}\). For \(x=h(a)\) put
\[
 \theta_a(q)=\arg P_{\mathbb C_{\mathbf k}}(\bar a q).
\]
For every fixed integer \(d\ge1\) there are sets \(P_N\subset Q_R(\mathbb Q)\), of rational coordinate heights \(N^{O_d(1)}\), with the following properties:
\[
 \begin{gathered}
 h(P_N/R)\subset B(\mathbf k,E),\qquad
 |P_N|\asymp N^{3/8},\qquad
 \sup_{\dim_{\mathbb R}\pi=2}|P_N\cap\pi|\le3,\\
 P_N=\bigsqcup_{i=1}^M P_i,\quad M\asymp N^{1/20},\quad
 |P_i|=L=\lfloor N^{13/40}\rfloor,\quad P_i\subset H_i,
 \end{gathered}                                                     \tag{1}
\]
where the \(H_i\) are distinct rational linear hyperplanes with integral equations of height \(N^{O(1)}\). Every radius-\(e\) Hopf cap meets at most one \(h(P_i/R)\). For every such cap, every section \(a\) at its centre, and every phase interval \(J\) of length \(O(eN^\eta)\),
\[
 \#\{w\in P_N:h(w/R)\in B(h(a),e),\ \theta_a(w/R)\in J\}
 \ll 1+N^{\eta-3/40}\ll N^{3\eta/4}
 \qquad(0\le\eta\le3/10).                                           \tag{2}
\]
Every critical tube about any great circle, partitioned along its core into phase cells \(F\) of lengths \(\asymp e\), has \(\sum_F |P_N/R\cap F|^4\ll N^{2/5}\). For every real polynomial \(G\) of degree at most \(d\) with \(G|_{Q_R}\ne0\),
\[
 |P_N\setminus V(G)|\ \ge\ (M-d)\big(L-2d(2d+1)\big).               \tag{3}
\]
In particular (3) holds for the union of sections cut by polynomials of total degree at most \(d\), none identically zero on \(Q_R\).

*Proof.* For \(u,v\in\mathbb Q\) write
\[
 a(u,v)=\frac{1-u^2-v^2+2u\mathbf i+2v\mathbf j}{1+u^2+v^2}.
\]
The first two coordinates of \(h(a(u,v))\) have derivative \((u,v)\mapsto(4v,-4u)\) at \((0,0)\). On a sufficiently small fixed square their derivative differs in operator norm from this map by at most one. Hence the chordal distance between images is at least three times the parameter distance and at most six times the parameter distance, decreasing the square if necessary. Take a square grid of mesh \(10\cdot2^{-\lceil2\log_2 N/5\rceil}\) in \([-E/100,E/100]^2\), and denote its images in \(S^3\) by \(a_i\). Their Hopf images are \(>10e\) apart and in \(B(\mathbf k,E/2)\). There are \(M\asymp(E/e)^2\) of them. Put
\[
 H_i=a_i\langle1,\mathbf k,\mathbf i\rangle_{\mathbb R},\quad
 m=2d+1,\quad \lambda=2^{-\lceil4\log_2 N/5\rceil},\quad
 \Phi(s,r)=\frac{1-s^2-r^2+2s\mathbf k+2r\mathbf i}{1+s^2+r^2},\quad
 w_i(s)=R a_i\Phi(s,\lambda s^m).
\]
The unit normals \(a_i\mathbf j\) are distinct up to sign, rational, and of polynomial height. Each \(w_i(s)\) lies on \(Q_R\cap H_i\). For \(|s|\le1/8\),
\[
 \|w_i(s)/R-a_i\exp(2\mathbf k\arctan s)\|\ll e^2.                 \tag{4}
\]
In particular the Hopf images stay \(O(e^2)\) from their respective centres.

For any real polynomial \(G\) of degree \(\le d\) that does not vanish on \(Q_R\cap H_i\), clearing the denominator of \(G(Ra_i\Phi(s,r))\) gives a nonzero polynomial of total degree at most \(2d\). Indeed \(\Phi\) covers the unit two-sphere in \(\langle1,\mathbf k,\mathbf i\rangle\) except one point. The powers \(s^{b+mc}\), \(b+c\le2d\), are distinct; substitution \(r=\lambda s^m\) gives a nonzero polynomial of degree at most \(2dm\). In particular each real affine two-plane meets the parametrized arc in at most \(2dm\) parameter values: among the affine linear equations of the plane at least one cuts the two-sphere properly.

Choose \(L\) subintervals in \([-1/8,1/8]\) of lengths \(1/(16L)\) and pairwise gaps \(\ge1/(16L)\). On each arc choose one rational parameter from each subinterval successively, excluding all planes through triples of previously chosen points on all arcs. No three distinct points on a Euclidean sphere are collinear, and points from distinct arcs have separated Hopf images. The number of excluded parameter values is \(O_d((ML)^3)\). The grid of denominator \(N^3\) supplies \(\gg N^3/L\) candidates per interval, so all choices exist. Define \(P_i\) by these chosen values. This proves (1), with polynomial heights at both embeddings and the same shell norm \(R^2\) at both embeddings.

If \(B(h(a),e)\) meets \(h(P_i/R)\), then \(|h(a)-h(a_i)|\ll e\). Write \(b=\bar a a_i\). For unit \(b\),
\[
 4|P_{\mathbb C_{\mathbf k}^{\perp}}b|^2=|\mathbf k-b\mathbf k\bar b|^2 .
\]
Thus \(b=\exp(\phi\mathbf k)+O(e)\) for some \(\phi\) independent of \(s\). By (4), \(\theta_a(w_i(s)/R)=\phi+2\arctan s+O(e)\pmod{2\pi}\). Since \((2\arctan s)'\asymp1\) on the arc, the separated parameters give \(O(1+L(e+|J|))\) points. The centre separation allows at most one \(i\), proving (2) since \(\eta-3/40\le3\eta/4\) exactly when \(\eta\le3/10\). Any ball of radius \(Ce\) in \(S^3\) meets \(O_C(1)\) clusters by the Hopf Lipschitz bound, centre separation and packing in \(S^2\). Within each cluster (4) bounds its phase range by \(O_C(e)\), so the ball has \(O_C(1)\) points. Each phase cell of an arbitrary radius-\(O(e)\) tube lies in such a ball, and the \(O(e^{-1})\) cells give the fourth moment.

In \(A=\mathbb R[w_1,\ldots,w_4]/(w\cdot w-R^2)\), the defining linear polynomials \(l_i\) of \(H_i\) are prime: restriction modulo \(l_i\) gives the nonsingular affine two-sphere, whose quadratic equation is irreducible. Its real points are Zariski dense by the displayed rational parametrization and its inverse. Thus vanishing on that section implies divisibility in \(A\) by \(l_i\). For \(i\ne j\), \(l_i\) does not vanish on the entire section cut by \(l_j\). Degrees in the quotient filtration add under products since \(\operatorname{gr} A=\mathbb R[w]/(w\cdot w)\) is a domain. Consequently at most \(d\) of the sections can be contained in \(V(G)\): the product of their distinct primes divides the nonzero class of \(G\). All other sections contribute at most \(2dm\) parameter values each. This proves (3). \(\square\)

[FALSE: \(P_N\) in (1)–(3)] For some \(\epsilon>0\) and some fixed \(d\), the rational two-place shell equation, polynomial projective height, the plane occupancy and local divisor, packet and fourth-moment bounds of (1)–(2) imply a degree-\(\le d\) proper global cut with at most \(N^{3/8-\epsilon}\) points of the coarse cap off the cut.

[PROVED] Put \(\eta_*=28/335\), \(B_*=eN^{\eta_*}\), \(\gamma=\eta_*-3/40=23/2680\). There is one family \(P_N^*\subset Q_R(\mathbb Q)\) of coordinate heights \(N^{O(1)}\), independent of \(d\), with
\[
 |P_N^*|=ML\asymp N^{3/8},\qquad h(P_N^*/R)\subset B(\mathbf k,E),
 \qquad \sup_{\dim_{\mathbb R}\pi=2}|P_N^*\cap\pi|\le3.
\]
It satisfies (2) and the critical fourth-moment bound of (1)–(2). In every radius-\(e\) Hopf cap, with arbitrary phase origin, the points in any translated interval of length \(\le C B_*\) lie on \(O_C(1)\) rational linear hyperplane sections of integral coefficient height \(N^{O(1)}\). For every fixed \(d\ge1\),
\[
 \sup_{\substack{\deg G\le d\\G|_{Q_R}\ne0}}
 |P_N^*\cap V(G)|\ll_d N^\gamma .                                    \tag{5}
\]
The exponent in (5) is attained for \(d=1\). The same upper bound holds for every bounded-degree geometric surface divisor by the quadric divisor lemma of S4ga.

*Proof.* Use the \(M\) Hopf centres \(h(a_i)\) and the \(L\) separated parameter intervals of the proof of (1), now taking the intervals of length \(1/(16L)\) centred at \(-1/8+(j-1/2)/(4L)\), \(1\le j\le L\). Partition \([-1/8,1/8]\) into equal bins of length \(\asymp B_*\) and assign each parameter interval to the bin containing its midpoint. Each bin gets \(\asymp LB_*=N^{\gamma+o(1)}\) intervals. For each pair \((i,\nu)\) of centre and bin, choose a rational unit vector
\[
 v_{i\nu}=\frac{(1-u^2)\mathbf i+2u\mathbf j}{1+u^2},
 \qquad H_{i\nu}=a_i\langle 1,\mathbf k,v_{i\nu}\rangle_{\mathbb R},
\]
with all the \(H_{i\nu}\) distinct. For a fixed \(i\) each preceding hyperplane excludes at most one direction line of \(v_{i\nu}\), and therefore at most two finite values of \(u\). There are \(O(M/B_*)\) preceding planes. Choosing the first admissible integer \(0\le u\ll1+M/B_*\) gives integral defining coefficients of polynomial height after clearing denominators.

For each assigned interval \(I\), take an independent uniform choice from
\[
 (s,r)\in (N^{-6}\mathbb Z)^2\cap (I\times[0,e^2]),\qquad
 w=R a_i\frac{1-s^2-r^2+2s\mathbf k+2r v_{i\nu}}{1+s^2+r^2}.
\]
The two coordinate grids have cardinalities \(\gg N^6/L\) and \(\gg N^6e^2\), both \(\ge N^5\) eventually. Each \(w/R\) is \(O(e^2)\) from \(a_i\exp(2\mathbf k\arctan s)\). Distinct choices of labels have distinct points by the Hopf centre separation or the phase separation \(\gg L^{-1}\) within one centre. All heights are \(N^{O(1)}\). The proof of (2) gives the packet counts and the fourth-moment estimate. Moreover an interval of length \(\le C B_*\) intersects, at one centre, a parameter set contained in \(O(1)\) intervals of total length \(O_C(B_*+e)\), by (4) and the phase change there. Including the parameter-interval widths \(O(L^{-1})=o(B_*)\), only \(O_C(1)\) carrier bins occur. One radius-\(e\) Hopf cap meets at most one centre's cluster.

For \(1\le d\le\log N\), fix a polynomial of degree \(\le d\) cutting a given carrier section properly. Its restriction in \((s,r)\), after clearing the denominator, is a nonzero bivariate polynomial of degree \(\le 2d\). A uniform grid sample there is a zero with probability \(\le4d N^{-5}\): expand in \(r\), exclude the at most \(2d\) roots of one nonzero coefficient in \(s\), then count at most \(2d\) roots in \(r\). In particular, conditional on three labelled points, the affine plane they span cuts the sphere in any remaining carrier properly by at least one linear equation. The probability of any coplanar quadruple is \(O((ML)^4N^{-5})=o(1)\).

Let \(n_*=ML\) and \(h_d=\dim_{\mathbb R}\mathbb R[Q_R]_{\le d}\). Use the affine monomial evaluation rows in a fixed filtered basis. For every set \(A\) of fewer than \(h_d\) sample labels choose a nonzero form \(F_A\) in the kernel of its sampled rows, depending only on those rows. At most \(d\) carrier sections lie in \(V(F_A)\), by the prime-factor argument in (3). Conditional on the rows at \(A\), each sample outside \(A\) on every other carrier is independent and hits \(V(F_A)\) with probability \(\le4dN^{-5}\). The probability that some such \(A\) has at least \(h_d\) such hits is at most
\[
 (n_*+1)^{h_d}\binom{n_*}{h_d}(4dN^{-5})^{h_d}
 \le \big(4d(n_*+1)^2N^{-5}\big)^{h_d}.
\]
Its sum over \(d\le\log N\) is \(o(1)\). Choose a grid outcome avoiding these events and coplanar quadruples. For any \(G\) in (5), take \(A\) to index independent rows spanning the evaluations of all points on \(V(G)\). Its size is \(<h_d\), and every such point lies in \(V(F_A)\). At most \(d\) entire carriers contribute \(O(d(1+LB_*))\) samples; the selected rows and the other hits cost \(<2h_d\). This proves (5) simultaneously for every fixed degree as \(N\to\infty\). Each carrier itself contains \(\asymp L B_*\asymp N^\gamma\) points. \(\square\)

[FALSE: \(P_N^*\) in (5)] For some fixed \(d,C,\epsilon>0\), the rational shell equation of (1), polynomial coordinate height, the critical Hopf-packet covers through \(\eta_*\), the plane and fourth-moment bounds above and (5) for every fixed degree imply a cover of the coarse cap by at most \(C\) degree-\(\le d\) proper cuts with \(O(N^{3/8-\epsilon})\) uncovered points.

[PROVED] For \(k\ge1\),
\[
 \#(Q_R(\mathbb Q)\cap O^4)=24.
\]
*Proof.* \(O\cap\mathbb Q=\mathbb Z\). If eight divides the sum of four integer squares, the number of odd summands is divisible by four, and four odd squares sum to four modulo eight. Thus all coordinates are even. Divide by two repeatedly until the norm equation is \(\sum x_j^2=4\), with \(8+16=24\) solutions. Applying this at \(R\) and \(2R\), at most \(24\) rational points in either model have \(w\in O^4\), and at most \(24\) have \(2w\in O^4\). \(\square\)
