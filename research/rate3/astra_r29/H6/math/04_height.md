[PROVED] Put \(K=\mathbb Q(\sqrt2)\), \(A=\mathbb Z[\sqrt2]\), \(G=S^3/\{\pm1\}\), \(H=G\cap\mathbb P(\operatorname{span}_{\mathbb R}(1,i))\). Write \(T_r(C)=\{g:d_{\rm proj}(g,C)\le r\}\), \(\mathcal W_t=\{g:t_{\min}(g)=t\}\), \(N=2^t\), and \(p(g)=g i g^{-1}\), with the Bloch pole \(z\) identified with the imaginary unit \(i\). For \(w,w'\in\mathcal O\) the normalized quaternion numerators of words \(g\in\mathcal W_s,g'\in\mathcal W_t\), set \(Q=\bar w w'=a+bi+cj+dk\). Then
\[
 Q\in\mathcal O,\qquad a,b,c,d\in\tfrac12 A,\qquad
 a^2+b^2+c^2+d^2=n_sn_t,\qquad
 |\sigma_1 Q|\,|\sigma_2 Q|=2^{(s+t)/2}.
\]
If \(p(g),p(g')\in B_{S^2}(x,r)\) (chordal radius), then
\[
 \sqrt{\sigma_1(c)^2+\sigma_1(d)^2}\le r\sqrt{\sigma_1(n_s n_t)},\qquad
 z\in\{c,d\}\setminus\{0\}\ \Longrightarrow\quad
 \tfrac14\le |N_{K/\mathbb Q}z|\le r\,2^{(s+t)/2}.
\]
For \(h=t_{\min}(A_1)+t_{\min}(A_2)\), \(A_1,A_2\in\langle\mathrm{Clifford},T\rangle\),
\[
 |\mathcal W_t\cap T_r(A_1HA_2)|
 \le 2^{O((t+h+1)/\log(t+h+2))}\big(1+2^{t+h}r^2\big).                 \tag{1}
\]

*Proof.* The numerator normalization of Appendix E gives \(|w|_{\sigma_j}=\sqrt{\sigma_j(n_s)}\), \(N_{K/\mathbb Q}(n_s)=2^s\). Quaternion conjugation preserves the order since \(\bar w=\mathrm{trd}(w)-w\) and \(\mathrm{trd}(w)\in A\). Multiplicativity gives the norm of \(Q\). For \(q=\sigma_1Q/|\sigma_1Q|\),
\[
 |p(g')-p(g)|=|qi-iq|=2\sqrt{\sigma_1(c)^2+\sigma_1(d)^2}/|\sigma_1Q|.
\]
For \(2z\in A\setminus\{0\}\), \(|N(2z)|\ge1\). For a single word in \(T_r(H)\), its two transverse numerator coordinates each satisfy \(|\sigma_1 z|\le r\sqrt{\sigma_1 n_t}\), \(|\sigma_2z|\le \sqrt{\sigma_2 n_t}\). In a rectangle \(|\sigma_1 z|\le X,|\sigma_2 z|\le Y\), two distinct \(z\in\tfrac12A\) have first-coordinate spacing \(\ge (8Y)^{-1}\). Thus there are \(O((1+2^{t/2}r)^2)\) pairs. Each fibre lies on a circle in a translate of \(\operatorname{span}(1,i)\), with \(2^{O((t+1)/\log(t+2))}\) points by E5 (including fibres of size at most two). The injection \(g\mapsto A_1^{-1}g A_2^{-1}\) maps the original set into \(\bigcup_{j\le t+h}(\mathcal W_j\cap T_r(H))\). Summation gives (1). \(\square\)

[PROVED] Put \(\zeta=\exp(i\pi/4)\), \(B=\mathbb Z[\zeta]\). Then
\[
 \{\alpha\in B[1/2]:\alpha\bar\alpha=1\}
    =\{\pm1,\ \pm\zeta,\ \pm\zeta^2,\ \pm\zeta^3\},
 \qquad
 \sup_x|\{g\in\mathcal W_t:|p(g)-x|\le r\}|\le4
        \quad(0\le r<2^{-t}/4).
\]
For every \(L\in G\), the same-shell relative product constraint
\[
 g^{-1}g'=[\sigma_1(Q/n_t)],\quad Q\in\mathcal O,\quad
 \operatorname{nrd}Q=n_t^2\qquad (g,g'\in L X_t)
\]
fails for every sufficiently large \(t\) and every choice of the deterministic torus points of G1 \(06\).

*Proof.* With \(\varpi=1-\zeta\), \(B/(\varpi)=\mathbb F_2\) by \(\zeta^4+1=0\) and \(B=\mathbb Z[X]/(X^4+1)\) (indeed \(\mathbb Q(\zeta)=\mathbb Q(\sqrt2,i)\) has degree four). For \(j=1,3,5,7\), \((1-\zeta^j)/\varpi\) is integral in \(B\) and has absolute field norm one by Galois conjugacy, so its inverse belongs to \(B\) by the product of its conjugates. Thus \(2=\prod_j(1-\zeta^j)\) is associated to \(\varpi^4\), and \(\bar\varpi\) to \(\varpi\). If \(\alpha=b/\varpi^m\) with \(m\ge0\) minimal and \(\alpha\bar\alpha=1\), then \(m>0\) implies \(\varpi\mid b\bar b\), hence \(\varpi\mid b\), a contradiction. For \(b=\alpha=\sum_{\ell=0}^3 b_\ell\zeta^\ell\) the four conjugates have absolute value one, whence
\[
 1=\frac14\sum_{j=1,3,5,7}\Big|\sum_{\ell=0}^3b_\ell\zeta^{j\ell}\Big|^2
   =\sum_{\ell=0}^3 b_\ell^2 .
\]
This gives the eight elements and four projective classes. For a nonempty cap as displayed, choose one point \(g\) in its preimage. By the relative-product gap above at \(s=t\), every \(g^{-1}g'\) counted has both transverse coordinates zero. Since \(n_t\) is a unit times \((\sqrt2)^t\), one has \(Q/n_t\in B[1/2]\) in the torus plane, of relative norm one. There are at most four possible projective products. In \(L X_t\) choose a deterministic \(g\in LH\); all \(D(t+1)\) deterministic points there have different quotients by \(g\) in \(H\). For \(D(t+1)>4\) these quotients contradict the same bound. \(\square\)

[PROVED] Let \(C(\Pi)=\mathbb P(\Pi)\cap G\) for a real two-plane \(\Pi\subset\mathbb R^4\), \(V\subset K^4\) a \(K\)-plane of saturated height \(H_V\) as in F5(b), \(V_1=\sigma_1(V)\otimes\mathbb R\), and \(s(\Pi,V_1)=\|P_\Pi-P_{V_1}\|_{\rm op}\). For \(N^{-1/2}\le r\le1\),
\[
 |\mathcal W_t\cap T_r(C(\Pi))|\ll
 2^{O((t+1)/\log(t+2))}\, H_V N r(r+s(\Pi,V_1)).                           \tag{2}
\]
In particular, for \(r=N^{-3/8},\ H_V\le N^\eta,\ s(\Pi,V_1)\le N^{-d}\), the exponent is at most
\[
 \max(1/4+\eta,5/8+\eta-d)+o(1)<3/8
 \qquad(0\le\eta<1/8,\ d>1/4+\eta).
\]
For any \(X_t\subset G\) containing \(\gg N^{3/8}\) distinct points within \(N^{-3/8}/2\) of grid points in \(H\), (1) and (2) at \(H\) fail for all large \(t\). In particular they exclude the \(b=0\) alphabet of G1, 06_joint, (5). For \(8\mid t\) the pole atoms of the two positive controls \(\widetilde A=2I,\rho_t\) have masses \(\sqrt N,\ 1+3a\sqrt N/(t+3)\), respectively \((0<a<1)\), by S4ga, cap, fixed-source controls. Each exceeds the parity-ball bound \(N^{1/4+o(1)}\) obtained by summing (1) at the fixed radius \(N^{-3/8}\), \(h=0\), over \(t,t-2,\ldots\).

*Proof.* By F5(b), take \(K\)-independent \(m_1,m_2\in V^\perp\cap\mathcal O^*\) with \(h(m_1)h(m_2)\ll H_V\), \(h(m)=|\sigma_1m|\,|\sigma_2m|\gg1\). The projection of the unit core onto \(V_1^\perp\) is an ellipse of length \(\ll s(\Pi,V_1)\), possibly degenerate, by the operator norm on the core plane. Its \(r\)-neighbourhood is covered by \(O(1+s(\Pi,V_1)/r)\) discs of radius \(O(r)\) by arc length. Over each disc the first-place ranges of \(\langle m_j,w\rangle\in A\) have lengths \(\ll |\sigma_1m_j|\sqrt{\sigma_1 n_t}\,r\), and their second-place lengths are \(\ll |\sigma_2m_j|\sqrt{\sigma_2 n_t}\). By integral norm spacing their respective cardinalities are \(O(1+h(m_j)N^{1/2}r)\). Their product is \(O(H_VNr^2)\) since \(rN^{1/2}\ge1\). Each joint fibre is a sphere section by a translate of \(V\), so E5 bounds it as above. At \(H\), take \(V=K+Ki\). Then \(s=0\), \(H_V=O(1)\), and \(N^{1/4+o(1)}=o(N^{3/8})\). \(\square\)

[PROVED] There are a fixed \(g_0\in G\) and pairwise disjoint finite sets \(Y_t\subset G\), \(|Y_t|\asymp N\), satisfying (uniformly in the displayed parameters)
\[
 \begin{aligned}
 |Y_t\cap T_r(A_1HA_2)|&\ll (t+1)+2^{t+h}r^2 &&(h=t_{\min}(A_1)+t_{\min}(A_2),\ r>0),\\
 |Y_t\cap T_r(C(\Pi))|&\ll (t+1)^5 H_V N r(r+s(\Pi,V_1)) &&(N^{-1/2}\le r\le1),\\
 |Y_t\cap T_{N^{-3/8}}(g_0H)|&\gg N^{3/8} &&(t\gg1).
 \end{aligned}                                                               \tag{3}
\]
The last tube contains \(Q_t\asymp N^{3/8}\) words, one within \(N^{-3/8}/2\) of each \(g_0\exp(i\pi j/Q_t)\), \(0\le j<Q_t\). Hence (1), (2), shell size, and shifted grid decodability together do not imply a uniform \(N^{3/8-\epsilon}\) tube bound at any \(5/16<c\le3/8,\ r=N^{-c},\ \epsilon>0\), or a single-tube cost-information inequality of rate \(>8/3\).

*Proof.* Choose \(x\in S^2\) with normalized area measure, write \(p^{-1}(x)=g_0H=C(P)\), and let \(D(U,L)=\|P_U-P_L\|_{\rm op}\). The number of arithmetic cosets of frame-cost sum \(h\) is \(O((h+1)2^h)\) by the shell cardinalities. Each \(p(A_1HA_2)\) is a point or a curve of bounded length since \(p\) is Lipschitz. Its \(a\)-neighbourhood has area \(O(a)\) by covering by \(O(1/a)\) caps. Thus, almost surely,
\[
 d_{\rm proj}(C(P),A_1HA_2)\gg_x 2^{-5h/4}\quad\text{for every } A_1,A_2.
                                                                            \tag{4}
\]
Here the distance between sets is the infimum of their pointwise distances. Indeed \(\sum_h(h+1)2^h2^{-5h/4}<\infty\), distances to each fixed curve are positive almost surely, and \(p\) is Lipschitz.

Each nonzero order-dual vector of height \(\le B\), modulo units, admits a representative with both lengths \(\ll\sqrt B\) by multiplying by a power of \(1+\sqrt2\). Packing in the fixed eight-dimensional lattice gives \(O((1+B)^4)\) possibilities. The pair from F5(b) determines \(V\), hence by dyadic summation there are \(O(B^4\log(2B))\) such planes with \(H_V\le B\) for \(B\ge2\). If \(D(P,V_1)\le a\), a fixed unit vector of \(V_1\) lies within \(O(a)\) of a unit vector of \(P\), so \(x\) lies in a cap of radius \(O(a)\) by the Lipschitz bound for \(p\). At \(B=2^k,\ a=B^{-2}(1+k)^{-3}\) the exceptional probabilities sum to \(O(\sum_{k\ge1}(1+k)^{-5})\). Removing the limsup and the countably many null exact coincidences gives, simultaneously with (4),
\[
 d_V:=D(P,V_1)\gg_x (1+H_V)^{-2}(\log(2+H_V))^{-3}.                        \tag{5}
\]

Fix such a plane \(P\). Write \(\mu\) for Haar probability and \(z(y)=d_{\rm proj}(y,C(P))\). For tubes \(T=T_r(C(\Pi))\) and \(0<r\le1\), put \(\delta=D(\Pi,P)\). Then
\[
 \mu(T)\ll r^2,\qquad
 I(T):=\int_T z^{-1}\,d\mu\ll \min\{r,\ r^2\log(2/r)/\delta\},              \tag{6}
\]
with the second alternative omitted at \(\delta=0\). Indeed a tube of width \(a\le1\) has volume \(O(a^2)\) and its core phase is uniform, by the spherical coordinates \((\cos v\cos u,\cos v\sin u,\sin v\cos w,\sin v\sin w)\) with volume element \(\cos v\sin v\,du\,dv\,dw\). In principal-angle coordinates on either core plane, distance on the unit core to the other plane is at least \(\delta |\sin u|\). Thus
\[
 \mu(T\cap\{z\le a\})\ll \min(a,r)^2\min\{1,(a+r)/\delta\}
\]
by projecting from the thinner tube onto its core. Integrating against \(a^{-2}da\) for \(0<a<1\) and adding \(O(r^2)\) gives (6).

Put \(e=N^{-3/8}\), \(Q_t=\lfloor1/(16e)\rfloor\). For each \(t\) take \(N\) independent Haar points, and, when \(Q_t\ge2\), one independent uniform point from the radius-\(e/2\) ball about each \(g_0\exp(i\pi j/Q_t)\). The latter balls are disjoint, have volumes \(\asymp e^3\), and satisfy \(z\le e\). The sum of all sampling densities is therefore
\[
 \ll N+e^{-3}{\bf1}_{z\le e}\ll N+N^{3/4}z^{-1}.                           \tag{7}
\]
At widths \(N^{-2}\le r\le1\), round widths up dyadically and approximate planes by an operator-norm \(r/100\)-net using orthonormal frames in \([-1,1]^8\). Test the approximating tubes with three times the rounded width. There are \(\exp(O(t+1))\) tests, and the test covering any given tube lies in the given concentric tube of radius \(8r\). For any test count \(Z\) of mean \(M\), independence gives \(\Pr(Z\ge 2M+u)\le e^{-u}\) by the exponential moment at one. Hence a realization exists with, simultaneously for these widths and all planes,
\[
 |Y_t\cap T_r(C(\Pi))|\ll (t+1)+N r^2+N^{3/4} I(T_{8r}(C(\Pi))).
                                                                            \tag{8}
\]
Widths bounded below by an absolute positive constant use \(|Y_t|=O(N)\). Across shells disjointness holds outside null events.

For \(C=C(\Pi)=A_1HA_2\), let \(d=d_{\rm proj}(C(P),C)\). If \(8r\le d/2\), then \(I(T_{8r}(C))\ll r^2/d\). For \(8r>d/2\), (6) also gives \(I(T_{8r}(C))\ll r\ll r^2/d\). When \(h\le t/2\), (4) gives \(N^{3/4}/d\ll N2^h\). When \(h>t/2\), \(N^{3/4}r\ll 1+N2^hr^2\). This proves the first bound for \(r\ge N^{-2}\). At smaller widths (6) and (8) at \(N^{-2}\) give \(O(t+1)\) uniformly.

For the second bound of (3), \(H_V\gg1\). If \(H_V\ge N^{1/4}\), then \(N^{3/4}r\le H_VNr^2\) since \(r\ge N^{-1/2}\). Otherwise, (5) gives \(H_V N^{1/4}d_V\gg(t+1)^{-3}\). If \(s(\Pi,V_1)\ge d_V/2\), use the first bound of (6). If \(s(\Pi,V_1)<d_V/2\), then \(\delta>d_V/2\) by the projector triangle inequality and the second bound of (6) applies. Substitution in (8) proves (3). Finally the \(Q_t\) grid balls lie in the last tube of (3) and nearest-grid decoding after \(g_0^{-1}\) distinguishes their labels since their center spacing is \(2\sin(\pi/(2Q_t))>2e\). A uniform label gives information \(\log_2Q_t=(3/8)t+O(1)\) at cost \(t\). \(\square\)

[PROVED] There are pairwise disjoint \(S_t\subset G\) with \(|S_t|=|\mathcal W_t|\), satisfying both arithmetic count envelopes (1) and (2), and
\[
 \begin{aligned}
 |S_t\cap T_{N^{-3/8}}(g_0H)|&\gg N^{3/8},\\
 \sup_{C}|S_t\cap C|&\le\max\bigl(2,\sup_C|\mathcal W_t\cap C|\bigr),\\
 \sup_{\pi}\left\|\sum_{g\in S_t}\pi(g)-\sum_{g\in\mathcal W_t}\pi(g)\right\|_{\rm op}&\ll N^{3/8},
 \end{aligned}
\]
where the supremum runs over all unitary representations of \(G\), including the left translations on \(L^2_0(G)\). In particular, if the true shells satisfy an operator norm upper bound \(O((t+1)\sqrt N)\) on a family of unitary representations, then the same bound on the entire family, (1), (2), exact shell cardinalities and shifted grid decodability together admit the \(8/3\) obstruction.

*Proof.* Let \(D_t\) be the \(Q_t\) samples in the shifted grid balls of (3), avoiding \(\bigcup_j\mathcal W_j\) almost surely, and use \(D_t=\varnothing\) at small \(t\). For any \(E_t\subset\mathcal W_t\) with \(|E_t|=|D_t|\), take \(S_t=(\mathcal W_t\setminus E_t)\cup D_t\). The grid retains its decoding and \(D_t\subseteq Y_t\) obeys (3). Adding (3) to (1), (2) preserves both envelopes since fixed powers of \(t+1\) are absorbed by their subexponential factors. For a triple containing a grid sample, condition on the other two points and \(g_0\). Their span meets the sphere in a Haar-null circle, and the remaining sample has a density. Countable union preserves the null bound. The operator norm difference is at most \(|D_t|+|E_t|\) by unitarity. \(\square\)

[PROVED] For each fixed \(b>0\), the same simultaneous conclusions for \(S_t\) hold with the additional inequality
\[
 \sup_C |S_t\cap T_{bN^{-3/2}}(C)|
 \le \max\bigl(2,\sup_C|\mathcal W_t\cap T_{bN^{-3/2}}(C)|\bigr).
                                                                            \tag{9}
\]
In particular the right side is at most four for the \(b=b_0\) of \(01\_\mathrm{tree}\), (5). Simultaneously, \(\sup_x|\{g\in S_t:|p(g)-x|<1/(4N)\}|\le4\).

*Proof.* Sample \(g_0\) with Haar law and write the grid samples as \(g_0 v_j\), with the \(v_j\) independent in the radius-\(e/2\) balls about \(\exp(i\pi j/Q_t)\), independently of \(g_0\). Conditions (4), (5) hold almost surely. Conditional on \(g_0\), the failure probabilities in the mesh argument of (8) are summable by taking \(u=L(t+1)\) with \(L\) sufficiently large. Write \(a=bN^{-3/2}\), \(Q=Q_t\), and for projective unit vectors put \(s(u,v)=\sqrt{1-|u\cdot v|^2}\asymp d_{\rm proj}(u,v)\). For three distinct vectors in a common \(a\)-tube, their wedge has size \(O(a)\) by multilinearity, so the third has distance \(O(a/s(u,v))\) to the projective circle of the first two.

For old points \(u,v\in\mathcal W_t\), \(u\ne v\), each of the two numerator differences \(w_u\pm w_v\) has some nonzero coordinate \(z\in\tfrac12 A\) with \(|\sigma_2 z|\le2\sqrt{\sigma_2 n_t}\). Integral norm spacing gives \(s(u,v)\gg N^{-1/2}\) after dividing by \(\sqrt{\sigma_1 n_t}\) and taking the smaller distance. Disjoint-ball packing in \(G\) bounds the number within distance \(d\gg N^{-1/2}\) of any \(u\) by \(O(\min(N,N^{3/2}d^3))\). Dyadic summation, splitting at \(d=N^{-1/6}\), gives \(\sum_{u\ne v}s(u,v)^{-2}\ll N^{7/3}\) over old pairs. For grid slots at cyclic index distance \(1\le l\le Q/2\), the center separation is \(2\sin(\pi l/(2Q))\ge 2l/Q\), and perturbation subtracts at most \(e\le1/(16Q)\). Hence \(\sum_{i\ne j}s(v_i,v_j)^{-2}\ll Q^3\).

A triple with one new point has, for each old pair, hit probability \(O(a^2/s(u,v)^2)\), by the Haar marginal of the new point. With two new points, conditional on \(v_i,v_j\), the old point pulled back by \(g_0^{-1}\) is Haar. For triples of all new points work in the unshifted frame. A tube of radius \(a'\le e\) intersects a ball of radius \(e\) in volume \(O(e(a')^2)\), since projection to the tube core of this intersection has phase length \(O(e)\). The conditional probability for a third independent slot is thus \(O(a^2/(e^2s(v_i,v_j)^2))\), also valid trivially if \(a/s(v_i,v_j)>e\). The expected counts of triples sharing an \(a\)-tube, respectively with one, two, three new points, are bounded by
\[
 O(Qa^2N^{7/3})=O_b(N^{-7/24}),\qquad
 O(Na^2Q^3)=O_b(N^{-7/8}),\qquad
 O(Qa^2Q^3/e^2)=O_b(N^{-3/4}).
\]
The sum over \(t\) is finite, so almost surely eventually every \(a\)-tube with three or more points of \(S_t\) contains only old points. At chordal pole-image separation \(1/(2N)\), the expected count of unordered pairs containing a new point is \(O(NQ N^{-2}+Q^2e^{-2}N^{-2})\). A shifted new point has Haar marginal for a comparison with an old point. For two new points undo the common shift, and use the density bound \(O(e^{-2})\) for the image of one grid ball from \(02\_\mathrm{products}\). These bounds are summable. Thus every open cap of radius \(1/(4N)\) containing a new image eventually contains only its one word. The same-shell relative-product bound applies to the old words. Set \(S_t=\mathcal W_t\) at the finitely many exceptional depths. Distinct grid samples avoid every true shell almost surely, hence disjointness persists. \(\square\)
