[PROVED] Let \(K=\mathbb Q(\sqrt2)\), \(R=\mathbb Z[\sqrt2]\), \(a' = a^\bullet\),
\(H(a)=|a||a'|\), \(d_y(a)=|a\times y|/|a|\),
\(D_y(r)=\inf_{0\ne a\in R^3}H(a)(r+d_y(a))\).
Let \(b^3-b-1=0\), \(b\in\mathbb R\), and
\[
 x_*=(b^2-1,b,1)/|(b^2-1,b,1)|,\qquad R_y=\max(r,|y-x_*|).
\]
Then
\[
 D_{x_*}(r)\gg r^{1/3},\qquad D_y(r)\gg rR_y^{-2/3}\qquad(0<r\le2).
 \tag{1}
\]
*Proof.* The cubic is irreducible over \(\mathbb Q\) by the rational root test and over \(K\) by the degree formula. For \(a\ne0\) put \(P_a(T)=a_0+a_1T+a_2T^2\). At either nonreal root \(v\), \(P_{x_*}(v)=0\) by division of the cubic by \(T-b\). The six factors of the absolute norm give
\[
 1\le |\mathrm N_{K(b)/\mathbb Q}P_a(b)|
 \ll |a|\,|a\times x_*|^2 |a'|^3=H(a)^3 d_{x_*}(a)^2 .
\]
Thus \(D_{x_*}(s)\gg\inf_{H>0}(Hs+H^{-1/2})\gg s^{1/3}\).
Since \(R_y+d_{x_*}(a)\le (2R_y/r)(r+d_y(a))\), (1) follows. \(\square\)

[PROVED] Write \(\pi(q)=q\mathbf k\bar q\), \(\sigma_3=\mathrm{Haar}_{S^3}\),
\(N=2^t\), \(e=N^{-2/5}\). Define a probability law on \(S^3\times S^3\) by
\[
 d\nu_N(q,q')= Z_N^{-1}(1+d^{-1/2}\mathbf1_{0<d\le e})\,d\sigma_3(q)\,d\sigma_3(q'),
 \qquad d=|\pi(q)-x_*|.
 \tag{2}
\]
For either coordinate marginal \(\lambda\), any \(0<r\le 1\), \(y\in S^2\), \(z\in S^3\), and real two-plane \(V\subset\mathbb R^4\) through zero,
\[
\begin{aligned}
 \lambda(\pi^{-1}B_r(y))&\ll r^2(1+R_y^{-1/2})\ll r D_y(r),\\
 \lambda(B_r(z))&\ll r^{5/2},\qquad
 \lambda\{q:\operatorname{dist}(q,V)\le r\}\ll r^{3/2}.
\end{aligned}\tag{3}
\]
For the first marginal, \(\lambda(\pi^{-1}B_r(x_*))\asymp r^2+\min(e,r)^{3/2}\).

*Proof.* The Hopf image of Haar probability is uniform area and its conditional measure is uniform arclength on each unit fibre, by left and right invariance. A chord cap has area fraction \(r^2/4\). Integrating \(s^{-1/2}\,d(s^2/4)\) gives the last assertion, \(Z_N\asymp1\), and the first estimate in (3) for \(|y-x_*|\le2r\). For \(|y-x_*|>2r\) use \(d\ge |y-x_*|/2\) on the cap, and then apply (1). A ball in \(S^3\) cuts each fibre in arclength \(O(r)\), and its image has diameter \(O(r)\) since \(\pi\) is 2-Lipschitz. This gives \(O(r\cdot r^{3/2})\). The tube lies in \(O(1/r)\) balls of radius \(O(r)\). \(\square\)

[PROVED] For every \(N=2^t\) there exists a binary tree of finite sets of marked points in \(S^3\times S^3\). At each node of height \(s\) put \(M=2^s\), \(L_M=\log(2M)\), \(e_M=M^{-2/5}\), \(h_M=M^{-1/3}\). A state label gives eight marks
\[
 (q h^i,q' (h^5)^i),\qquad h=\exp(\mathbf k\pi/4),\quad 0\le i<8 .
\]
Distinct labels have distinct states \(\pi(q)\). Write \(W_v(E)\) for the number of marks in \(E\) at a node \(v\). For \(0\le j\le s\), with \(w\) ranging over descendants at distance \(j\),
\[
 W_v(E)=\sum_{w}W_w(E),\qquad \#\{w\}=2^j.                    \tag{4}
\]
At every node and in either ordering of the two coordinates,
\[
\begin{split}
 W_v\{\pi(q)\in B_r(y)\}&\ll L_M+M r^2(1+R_y^{-1/2}),\\
 W_v\{q\in B_r(z)\}&\ll L_M+M r^{5/2},\\
 W_v\{\operatorname{dist}(q,V)\le r\}&\ll L_M+M r^{3/2}\qquad (0<r\le1).
\end{split}                                                        \tag{5}
\]
For any four distinct marks let \(B,C\) be their diameters in the first and second spheres, and \(U\) the infimum over affine lines in \(\mathbb R^4\) of the maximal first-coordinate distance to the line. Then
\[
 M^3 B^4 U^3 C^6\gg1,\qquad M^3 B^2 U^4 C^6\gg1 .                \tag{6}
\]
Every affine two-plane in either coordinate contains at most 24 marks. For distinct marks \(i,j\),
\[
 M |q_i-q_j|^2 |q'_i-q'_j|^2\gg1 .
\]
At the root there are exactly \(12N-6\) states, including \(\gg N^{2/5}\) states in \(B_{e/2}(x_*)\).

*Proof.* Place 32 independent labels with law (2) at each of \(N\) leaves, taking unions at internal nodes. The eight copies preserve each marginal in (2). Almost surely distinct labels give distinct states in either ordering. Four copies chosen from four distinct labels are affinely independent almost surely, by absolute continuity on the sphere. A plane therefore meets at most three labels.

Fix one label and condition on its two coordinates. At each ancestor there are at most \(32M\) independent other labels. For each test set of a single copy with probability \(p\), its other-label count \(S\) satisfies \(\mathbb E[2^S]\le\exp(32Mp)\). Use dyadic radii down to \((2M)^{-8}\), nets of spacing \(c r\) for centres and for orthonormal two-frames, and radii enlarged by an absolute factor. Each net has \(O(r^{-8})\) points by packing in bounded Euclidean coordinates. The lift of a cap, a ball, and a tube are each contained in the corresponding enlarged net set. For caps the two values of \(\max(r,|y-x_*|)\) are comparable. Below the last radius use monotonicity and \(M((2M)^{-8})^{3/2}\le1\). Thus by (3), summing the probability bounds for the nets, both orderings and the eight copies, the probability that (5) fails at this ancestor is at most \(\delta(2M)^{-2}\), for any fixed \(\delta>0\) by increasing the constants in (5). The conditioned label adds at most eight.

For (6) set \(H=M/\xi\), \(0<\xi<1\). First consider failures of \(H^3 B^4 U^3 C^6\ge1\) through the conditioned label with four distinct labels, treating each of the \(8^4\) copy choices separately. Use dyadic upper endpoints \(B\asymp b_0\), \(U\asymp u\), \(u\ll b_0\le4\). Choose as second endpoint a point at distance \(l\asymp b_0\) from the conditioned point. Projection on a line attaining width \(O(u)\) changes the secant direction by \(O(u/b_0)\) for \(u/b_0\) sufficiently small. The other two points are therefore within \(O(u)\) of the secant line, also trivially when \(u\asymp b_0\). Within distance \(O(b_0)\) of the first endpoint, the sphere in this line neighbourhood is covered by
\[
 O\big(\min(b_0,u/b_0)/u+1\big)\quad\text{balls of radius }O(u).
\]
Indeed a point on the secant line at signed distance \(v\) from the first endpoint has squared norm \(1+v(v-l)\). For a contributing point, \(|v|\ll b_0\), \(|v(v-l)|\ll u\), hence \(\min(|v|,|v-l|)\ll u/b_0\). Since \(u\ll b_0\le4\), the additive one is absorbed up to constants.

For the ordering with first marginal weighted in (2), the expected number of failures through the label at these scales is therefore
\[
 \ll M^3 b_0^{5/2}\min(b_0,u/b_0)^2 u^3
       \min(1,H^{-9/2} b_0^{-6} u^{-9/2}).                       \tag{7}
\]
Here the three independent Haar second coordinates are within \(O(H^{-1/2} b_0^{-2/3}u^{-1/2})\) of the fixed second coordinate. In (7), bound \(\min(b_0,u/b_0)\le b_0\) and sum in \(u\) on either side of \(u_0=H^{-1}b_0^{-4/3}\). This gives \(O((M/H)^3 b_0^{1/2})\). Alternatively use just the second term in the last minimum. The dyadic sum of \(\min(b_0,u/b_0)^2u^{-3/2}\) is \(O(b_0^{-1})\), by splitting at \(u=b_0^2\). This gives \(O((M/H)^3 H^{-3/2} b_0^{-9/2})\). Summing the smaller bound over \(b_0\), split at \(H^{-3/10}\), gives
\[
 O\big((M/H)^3 H^{-3/20}\big).                                    \tag{8}
\]
In the swapped ordering the first three small-ball probabilities use exponent 3 and the last three exponent \(5/2\). The scale bound is
\[
 \ll M^3 b_0^3\min(b_0,u/b_0)^2 u^4
       (H^{-1/2}b_0^{-2/3}u^{-1/2})^{15/2}
 \ll M^3 H^{-15/4}u^{1/4}.
\]
The double dyadic sum is \(O(M^3H^{-15/4})\) since \(u\ll b_0\le4\).

For a failure of \(H^3B^2U^4C^6\ge1\), replace the last factor in (7) by
\(\min(1,H^{-9/2}b_0^{-3}u^{-6})\). The change of regime is at \(u_1=H^{-3/4}b_0^{-1/2}\).
Summing over \(u\), using respectively \(\min(b_0,u/b_0)\le b_0\) and \(\min(b_0,u/b_0)\le u/b_0\), gives
\[
 \ll (M/H)^3\min(H^{3/4}b_0^3,H^{-3/4}b_0^{-2}).
\]
Splitting again at \(b_0=H^{-3/10}\) gives (8). In the swapped ordering the scale bound is at most
\[
 M^3 b_0^3\min(b_0,u/b_0)^2 u^4
       (H^{-1/2}b_0^{-1/3}u^{-2/3})^{15/2}
 = M^3 H^{-15/4} b_0^{1/2}\min(b_0,u/b_0)^2/u .
\]
The sum of the last quotient over dyadic \(u\) is \(O(1)\) by splitting at \(b_0^2\), and \(\sum_{b_0} b_0^{1/2}\ll1\).

Delete both labels of any distinct-label pair whose first coordinates in either ordering, for any copies, are at distance \(\le H^{-3/4}\). The conditional probability of such a pair through the fixed label is \(O(MH^{-15/8})\). For a quadruple using any label twice, \(B,C\gg1\). The secant estimate then puts four points in two balls of radius \(O(U)\). Two must be in a common ball, so \(U\gg H^{-3/4}\) after the pair deletion, since distinct copies of the same label are separated by an absolute constant. This gives both bounds in (6) for these quadruples.

Also delete pairs with \(|q_i-q_j||q'_i-q'_j|<H^{-1/2}\). Per fixed label the conditional failure probability for pairs with another label is
\[
 \ll M\sum_{b_0} b_0^{5/2}\min(1,H^{-3/2}b_0^{-3})\ll M H^{-5/4}
\]
by splitting at \(H^{-1/2}\). Distinct copies of the same label satisfy the bound for small \(\xi\).

At every node delete all labels in a failing (5) node, all labels in failing distinct-label quadruples and all labels in the specified close pairs. Delete these labels throughout the tree. The conditional probability of deletion of any one label, uniformly in its coordinates, is at most
\[
 \sum_{M=1,2,4,\ldots}\!\left(\delta(2M)^{-2}
   +O\big((M/H)^3 H^{-3/20}+M^3H^{-15/4}+MH^{-15/8}+MH^{-5/4}\big)\right)
 <10^{-3}
\]
by first fixing \(\delta\) and \(\xi\) sufficiently small. The estimates concern the ancestors of that label only. Every surviving node satisfies (4)–(6).

The original number \(S\) of labels in \(B_{e/2}(x_*)\) is binomial of mean \(m_0\asymp N e^{3/2}=N^{2/5}\) and variance \(\le m_0\). Conditional deletion gives expected losses at most \(10^{-3}m_0\) in this cap and \(10^{-3}\cdot32N\) overall. By the second moment bound for \(S\) and Markov's inequality for the losses, with positive probability at least \(m_0/4\) cap labels and at least \(16N\) total labels survive for large \(N\). Thin to \(12N-6\) retaining \(\min(12N-6,\#\text{ surviving cap labels})\) in the cap. The finitely many smaller \(N\) are absorbed by the absolute constants using generic finite sets with at least one state in the cap. \(\square\)

[PROVED] For the trees (4)–(6) one can simultaneously impose, with \(C_s(r)\) the supremum of state-cap counts at height \(s\) over all nodes of all trees and both coordinate orderings, and \(C^{\mathrm{root}}_t(r)\) the single-tree root maximum in the first ordering,
\[
\begin{gathered}
 H_M(r)=1+Mr^2+\min(M^{2/5},Mr^{3/2}),\\
 L_N^{-105}H_N(r)\ll C^{\mathrm{root}}_t(r)\le C_t(r)\ll L_N H_N(r),
 \qquad C_t(r)\le 2^{t-s} C_s(r),\qquad
 H_N(r)\le 2^{t-s}H_{2^s}(r)\quad(0\le s\le t,\ 0<r\le1).
\end{gathered}\tag{9}
\]

*Proof.* In the cap net of (5) use also the mass bound \(O(r^2+\min(r,e)^{3/2})\) from (2), for every centre. At height \(s\), \(M\le N\), giving \(e\le M^{-2/5}\) and the upper estimate. For the root lower bound, take dyadic \(r\) from \((2N)^{-8}\) to 1 and \(m_r=32N\nu_N\{\pi(q)\in B_r(x_*)\}\). Set \(M_0\) to the largest power of two at most \(L_N^{100}\), for large \(N\). After deletions specified at scales \(M\le M_0\), the surviving cap counts from disjoint \(M_0\)-blocks are independent, each between 0 and \(32M_0\). Their sum has mean at least \((1-10^{-3})m_r\) and variance at most \(32M_0m_r\). The expected additional cap loss at scales \(M>M_0\) is \(O(m_r M_0^{-3/20})\) by (8) and the other deletion estimates. Thus for all \(r\) with \(m_r\ge L_N^{104}\) the cap counts are simultaneously at least \(m_r/2\) with total failure probability \(O(L_N(M_0 L_N^{-104}+M_0^{-3/20}))\). The same variance and loss estimates for the entire sphere give at least \(16N\) survivors. Trimming in decreasing order of \(|\pi(q)-x_*|\) retains at least \(\min(12N-6,m_r/2)\) in these caps. For smaller \(m_r\) the cap maximum is at least 1. Monotonicity between dyadic radii gives the lower estimate, also giving \(\gg N^{2/5}\) labels in \(B_{e/2}(x_*)\) using a dyadic radius in \([e/4,e/2]\). The first depth inequality is (4) in the same cap at every descendant. The last follows since \(H_M(r)/M\) is nonincreasing in \(M\). \(\square\)

[PROVED] At each node of (4)–(6) put \(A_y(r)=W_v\{|\pi(q)-y|\le r\}\). In either ordering,
\[
 A_y(r)\ll L_M(1+Mr D_y(r)),\qquad 0<r\le1,                       \tag{10}
\]
\[
\begin{aligned}
 A_y(r)&\ll L_M\left[1+M\left(r^2|v_1||v_2|+h_0^2 n_1|v_2|/|v_1|\right)\right]\\
       &\ll L_M[1+M(r^2\sqrt{n_1n_2}+h_0^2n_1n_2)],
\end{aligned}\tag{11}
\]
\[
 \sup_V W_v\{\operatorname{dist}(q,V)\le c e_M M^{-\mu/4}\}
       \ll_c L_M+M^{2/5-3\mu/8}\ll_c L_M M^{2/5-\mu/11},
                    \qquad 0<\mu\le1/10 .                          \tag{12}
\]
Here \(w\in\mathcal O\setminus K\), \(n_i=\sigma_i(w\bar w)\), \(v_i=\sigma_i(\operatorname{Im}w)\),
\(|R_w y-y|\le h_0\). If four marks satisfy the geometric hypotheses of D0.1 with cap radius \(r\), diameter parameters \(b_1,c_1\), and line width \(u_1\), then
\[
 \exists\,a\in R^3\setminus\{0\}:\quad
 H(a)(r+d_y(a))\ll M^3 c_1^6(r b_1^2u_1^4+b_1^4u_1^3).           \tag{13}
\]
Let the phase circle over \(B_{e_M}(y)\) have \(m_M=\lceil M^{1/3}\rceil\) equal intervals \(I\), each split into equal intervals \(F\) of width \(\asymp e_M\) as in Y's phase bound, with masses \(n_I,a_F\). For every origin,
\[
 \sum_F a_F^4\ll M^{2/5}L_M^4,\qquad \max_I n_I\ll M^{1/15} L_M\ll M^{11/45}L_M, \tag{14}
\]
\[
 \max_{q,I}\#\{p:\pi(p)\in B_{e_M}(y),\ s(q),s(p)\in I,\ 
 |q'-p'|\max(e_M,|s(p)-s(q)|_{\mathbb T})^{2/3}\le c_0 M^{-67/200}\}\ll_{c_0} L_M, \tag{15}
\]
where \(q\) ranges over marks in the cap. Each dyadic phase-distance part of the set in (15) has affine dimension at most two for sufficiently large \(M\).

*Proof.* (10) follows from (1) and (5). Insert \(a=2\operatorname{Im}w\) in (10), use \(2|v_1|d_y(a)=\sqrt{n_1}|R_w y-y|\) by the quaternion rotation formula and \(r(r+d_y(a))\ll r^2+d_y(a)^2\). For (11) use \(1/4\le |v_1||v_2|\le\sqrt{n_1n_2}\), since a nonzero coordinate of \(2\operatorname{Im}w\in R^3\) has nonzero integer norm. Apply (5) for (12), since every left-right translate of a phase circle is a great circle. For (13) take \(a=(1,0,0)\). In (6), \(B\le2 b_1\), \(U\le u_1\), \(C\le2 c_1\). The right side of (13) is \(\gg1+r\).

For a cap centre \(y=\pi(g)\), put \(\Pi=g\operatorname{span}_{\mathbb R}(1,\mathbf k)\). The identity \(|P_{\Pi^\perp}q|=|\pi(q)-y|/2\) follows upon multiplication by \(\bar g\). Thus each \(F\) has physical diameter \(O(e_M)\). By (5) its mass is \(O(L_M+M e_M^{5/2})=O(L_M)\), and the total is \(O(L_M+M e_M^{3/2})\). Summing \(a_F^4\le(\max a_F)^3 a_F\) and counting \(O(M^{1/15})\) fine cells per \(I\) gives (14).
For \(b\le\max(e_M,|s(p)-s(q)|_{\mathbb T})\le2b\), \(e_M\ll b\ll h_M\), the first diameter of the selected points is \(O(b)\), their distance from the affine tangent line to the core circle at \(s(q)\) is \(O(e_M+b^2)=O(e_M)\), and their second diameter is \(O(c_0M^{-67/200}b^{-2/3})\). Four marks would have
\[
 M^3 B^4 U^3 C^6\ll_{c_0} M^{3-6/5-201/100}=M^{-21/100}.
\]
By (6) each of the \(O(L_M)\) parts has at most three marks for large \(M\). \(\square\)

[PROVED] In the root model one can take \(4\mid t\) and write all marks as \((w/N^{1/4},w^\bullet/N^{1/4})\) with \(w\in K^4\), \(w\bar w=N^{1/2}\). The denominator of \(w\) in \(R^4\) is unrestricted.

*Proof.* The image of \(K\) under its two embeddings is dense in \(\mathbb R^2\), being an invertible real linear image of \(\mathbb Q^2\). Apply rational stereographic parametrization of \(S^3\) independently in the two real places via a single parameter in \(K^3\). Approximate each of the finitely many pairs of label coordinates simultaneously, with the eight copies obtained by right multiplication, since \(h^\bullet=h^5\). The diameter and minimum line width of a finite tuple are continuous under perturbations (each changes by at most twice the largest displacement). Preserve half the lower bounds in (6) and the pair separation bound, affine independence for every quadruple from distinct labels, distinct states, and cap membership at the finitely many dyadic radii used in (9), whose boundaries have probability zero. Displacements \(<(2N)^{-12}\) preserve (5) up to constants by enlargement at radii \(\ge(2M)^{-8}\) and monotonicity below. Then take \(w=N^{1/4}q\). \(\square\)

[PROVED] Let \(\mathcal B\) denote the following numerical hypotheses on marked configurations. A split into depth-\(s\) pieces has at most \(O(2^{t-s})\) summands obeying the depth-\(s\) estimates in their respective coordinates, as in (4). The depth-wise upper bounds are C1, L1, the rate52 tube bound, D0.1, D0.3, \(\sum_F a_F^4\le M^{2/5+o(1)}\) and \(\max_I n_I\le M^{11/45+o(1)}\), with uniform constants. The pieces at a common height may depend on their prefix. Use the S4 normalization at the root,
\[
 m=\lceil N^{1/3}\rceil,\quad M_t=8(12N-6)e^2/4,\quad
 U_t(x)=P_t(x)-(2M_t A_x-M_t^2)/m .
\]
Then
\[
 D_{x_*}(e)\gg N^{-2/15}>N^{-21/100},\qquad
 U_t(x_*)=N^{7/15+o(1)}\quad\text{in the constructed trees},\qquad
 \inf\{p:\mathcal B\Longrightarrow \sup_{D_x(e)>N^{-21/100}} U_t(x)\le N^{p+o(1)}\}=7/15.
\]

*Proof.* Equations (4), (9)–(15) verify these hypotheses. By (1), (5) and the root lower bound, \(A_{x_*}\asymp N^{2/5}\). By (15) and Cauchy–Schwarz,
\[
 U_t(x_*)\ge (A_{x_*}-M_t)^2/m-O(A_{x_*}\log(2N))\gg N^{4/5-1/3}.
\]
Conversely \(U_t(x)\le O(N^{1/15})\sum_F a_F^2+M_t^2/m\le N^{7/15+o(1)}\) by the fourth-moment hypothesis and \(a_F\in\mathbb Z_{\ge0}\). Equation (4) holds for every subset of the two spheres, including simultaneous phase and conjugate restrictions. Iterated cuts give the corresponding partition into descendants. For \(0<\alpha<5/2\), (9) also gives
\[
 \sum_{s\ge1}2^{-s/\alpha} C_s\big(\min(1,c\,2^{-s/\alpha})\big)
 \ll_{\alpha,c} \sum_{s\ge1}(1+s)
 \big(2^{-s/\alpha}+2^{(1-3/\alpha)s}+2^{(2/5-1/\alpha)s}\big)<\infty .
 \qquad\square
\]
