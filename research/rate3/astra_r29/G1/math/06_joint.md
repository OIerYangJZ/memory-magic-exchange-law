[PROVED] Let
\[
 0\le b\le1/3,\qquad P=(3-b)/4,\quad q=1-b,\quad p=q/2,\quad \sigma=P/(1+q).
\]
Put \(C_0=H\subset G=\mathrm{PU}(2)\), \(m(r)=\mu(T_r(C_0))\) for normalized Haar measure \(\mu\), and write \(B_r(z)\) for a projective metric ball in \(G\). There exist pairwise disjoint finite sets \(X_n\subset G\), \(n\ge0\), with cost \(k|_{X_n}=n\) and \(2^n\le |X_n|\ll2^n\). For these sets define
\[
 U_n(r)=\sup_{C\in\mathcal G}|X_n\cap T_r(C)|,\qquad
 V_n(r)=\sup_{C\in\mathcal G}\Big|\bigcup_{j\le n}X_j\cap T_r(C)\Big|.
\]
For an absolute integer \(D\), put
\[
 a_n=\min\{2^n,D(n+1)\},\qquad W_n(r)=a_n+2^n m(r)+2^{Pn}m(r)^p .
\]
Simultaneously for \(n\ge0\), \(r>0\), \(0\le j\le n\),
\[
 \frac{W_n(r)}3\le |X_n\cap T_r(C_0)|\le U_n(r)\le5W_n(r),\qquad
 U_n(r)\le36\cdot2^{n-j}U_j(r),\quad V_n(r)\le72\cdot2^{n-j}V_j(r).                \tag{1}
\]
For \(c>0\),
\[
 \frac1n\log_2 U_n(2^{-cn})\longrightarrow
 \max\{0,1-2c,P-qc\}.                                                               \tag{2}
\]
The same exponents hold for the supremum over the caps \(p_k^{-1}B_{S^2}(x,2^{-cn})\) with fixed right Hopf axis \(k\) and varying \(x\), using either geodesic or chordal caps. Also,
\[
 \sup_z |X_n\cap B_r(z)|\ll (n+1)+2^nr^3+2^{Pn}r^{1+q}+2^{\sigma n}r
 \qquad (0<r\le1).                                                                  \tag{3}
\]
For the intersection \(E\) of one or two projective balls or coset tubes of positive radii, let \(E^+\) enlarge each radius \(h\) to \(2\max(h,2^{-n})\). Then
\[
 |X_n\cap E|\ll (n+1)+2^n\mu(E^+)+2^{Pn}\mu(E^+)^p.                               \tag{4}
\]
For all large \(n\), let \(e_n=2^{-\sigma n}\). There exist \(Q_n\asymp e_n^{-1}\), \(e_n<\sin(\pi/(2Q_n))\), and \(w_{n,d}\in X_n\), \(0\le d<Q_n\), such that
\[
 d_{\rm proj}(w_{n,d},R_z(2\pi d/Q_n))\le e_n/2 .                                    \tag{5}
\]

*Proof.* By (1) of \(04\), \(m(r)=r^2(1-r^2/4)\) up to \(\sqrt2\), then \(m=1\). Thus \(m(hr)\le h^2m(r)\) for \(h\ge1\). For \(d_0(x)=d_{\rm proj}(x,C_0)\), \(m(d_0(x))\) is uniform on \([0,1]\) under \(\mu\). Put
\[
 d\nu(x)=p\,m(d_0(x))^{p-1}d\mu(x).
\]
For a measurable \(F\) of volume \(v\),
\[
 \nu(F)\le v^p,\qquad \nu(T_r(C_0))=m(r)^p.
\]
Indeed \(\{m(d_0)\le v\}\) has volume \(v\) and mass \(v^p\); exchanging its omitted part for an equal volume outside only decreases its mass by monotonicity of the density.

The spherical volume formula in \(S^3/\{\pm1\}\) gives \(\mu(B_h(z))\asymp h^3\) for \(0<h\le1\), by integrating \(\sin^2\theta\,d\theta\) up to \(2\arcsin(h/2)\). Fix an absolute \(d_*>1\) with \(\mu(B_{e/2})^{-1}\le d_* e^{-3}\) for \(0<e\le1\). Fix \(0<\kappa<1/(10d_*)\), \(e=e_n\), and \(Q_n=\lfloor\kappa/e\rfloor\). Whenever \(Q_n\ge3\), its projective grid spacing is \(2\sin(\pi/(2Q_n))\ge 2/Q_n\); the balls of radius \(e/2\) centered at its rotations are disjoint. Draw one independent Haar-uniform point from each such ball. If \(Q_n<3\), draw none. For each measurable \(F\) the expected sum of these indicators is bounded by
\[
 \min\{\kappa/e,d_*e^{-3}\mu(F)\}
 \le \kappa^{1-p}d_*^p e^{-1-2p}\mu(F)^p\le 2^{Pn}\mu(F)^p.                       \tag{6}
\]
Here \(p\le1/2\) and \(P=(1+2p)\sigma\). These points satisfy (5), and their nearest grid rotations are distinct. Their nearest points on \(C_0\) have distances \(\le e\) to the respective grid rotations by the triangle inequality, hence separated phases.

Choose \(a_n\) distinct deterministic points on \(C_0\) at each depth, disjoint across depths. If \(a_n=2^n\) take these points alone. Otherwise include these points, the grid samples of (6), \(2^n\) independent samples of \(\mu\), and \(\lceil2^{Pn}\rceil\) independent samples of \(\nu\), all independent. They have no coincidences almost surely. Thus the asserted total counts hold. In this latter case the random count \(Y(F)\) has mean \(M(F)\) satisfying
\[
 M(F)\le 2^n\mu(F)+(2\cdot 2^{Pn}+1)\mu(F)^p,\qquad
 M(T_r(C_0))\ge 2^n m(r)+2^{Pn}m(r)^p.                                              \tag{7}
\]
For independent Bernoulli sums,
\[
 \Pr\{Y>2M+u\}\le \exp(-u),\qquad \Pr\{Y<M/2-u\}\le\exp(-u)
\]
by applying Markov to \(\exp(\pm Y)\) and \(1+x\le\exp(x)\).

Fix \(\zeta=1/100\). Discretize radii in \([2^{-n},2]\) by \(2^{-n}(1+\zeta)^j\) through the first radius \(\ge2\); add \(2\). For each mesh radius \(h\), take a \(\zeta h/10\)-net of \(G\) of cardinality \(O((\zeta h)^{-3})\) by disjoint ball packing. Use its elements at each frame of a coset and as ball centers. Frame replacement moves the core by Hausdorff distance at most \(\zeta h/5\) by bi-invariance. For each mesh tube or ball include also its enlargement to radius \((1+\zeta)h\), include the concentric tubes around \(C_0\) at all mesh radii, and include all pairwise intersections of these test sets. Also include the arc neighborhoods of the mesh in (8) below. Their total number is \(\le\exp(H(n+1))\) for an absolute \(H\). For a nonmesh set of radius \(r\), use the next mesh radius above \(\max(r,2^{-n})\) and the enlarged approximating set. It contains the original set and is contained in the set with original frame and radius \(1.05\max(r,2^{-n})\). For \(r\ge\sqrt2\) use \(G\). The smaller mesh radius gives a concentric tube around \(C_0\) of radius \(\ge r/(1+\zeta)\) for \(2^{-n}\le r\le\sqrt2\).

Put \(u=(H+3)(n+1)\), \(D=\lceil100(H+3)\rceil\). A union bound gives a realization in each shell with
\[
 M(F)/2-u\le Y(F)\le 2M(F)+u
\]
for all test sets. The realizations can be chosen disjoint across shells since the countably many coincidence events have measure zero. For \(r\ge2^{-n}\) the outer mesh tube has volume \(\le 1.05^2m(r)\); the inner concentric tube has volume \(\ge m(r)/(1+\zeta)^2\). Apply (7), adding \(a_n\) in the lower and upper bounds. Since \(1.05^2<1.11\), \(4(1.11)^p<4.22\), and \(u+2(1.11)^p\le a_n/10\) in the random shells, this gives (1)'s factor bounds. For \(r<2^{-n}\), the two variable terms of \(W_n(2^{-n})\) are at most one each, since \(P\le q\). Use nesting and the deterministic points. In the deterministic shells \(a_n\le W_n\le3a_n\). Since \(W_n\le2^{n-j}W_j\), (1)'s shell split follows. Its cumulative split follows by summing the lower bounds at the common circle and using
\[
 \sum_{t=0}^{n}W_t\le 2^{n-j}\sum_{h=0}^jW_h+(2^{n-j}-1)W_0
 \le 2^{n-j+1}\sum_{h=0}^j W_h .
\]
Then (2) follows from \(m(r)\asymp r^2\) at small radii. For the Hopf caps the upper bound follows from (1) of \(04\); the lower bound uses that \(C_0=p_k^{-1}(k)\). For (4), apply the outer mesh sets to both factors, then (7) to their intersection; the deterministic contribution is at most \(D(n+1)\).

For (3), \(\nu(B_h(z))\ll h^{1+2p}\). Indeed, when \(d_0(z)>2h\), the density on the ball is \(O(h^{2p-2})\). Otherwise the ball lies in \(T_{3h}(C_0)\). Average its indicator over left multiplication by \(H\), preserving \(d_0\) and \(\nu\). Each orbit is an isometric copy of the phase circle and its intersection with the ball has arc fraction \(O(h)\): given any point of the intersection, the others lie within chordal distance \(2h\) of it. Thus \(\nu(B_h(z))\ll h\,m(3h)^p\ll h^{1+2p}\). The projective ball \(B_h(z)\) meets \(O(1+Q_n h)\) grid sample balls, since their centers are in \(B_{h+e/2}(z)\) on the equally spaced circle and \(Q_n e\le\kappa\). Apply the same upper concentration inequality to mesh balls with these three mean bounds. At \(h\le2^{-n}\) the terms at the mesh cutoff are \(O(1)\), so nesting proves (3) there. \(\square\)

[PROVED] For the cost alphabets of (1)–(5), let \(A\) be uniform on \(\{0,\ldots,Q_n-2\}\) and \(W=w_{n,A}\). For each fixed integer \(u\),
\[
 d_{\rm proj}\big(R_z(2\pi u/Q_n)W,R_z(2\pi(A+u)/Q_n)\big)\le e_n/2,qquad
 I(A;W)=\log_2(Q_n-1)=\sigma n+O(1),\qquad \mathbb E k(W)=n .
\]
Consequently (1)–(5) and correctness on this grid do not imply a single-tube inequality \(I(A;W)\le\alpha^{-1}\mathbb E k(W)+O_\alpha(1)\) on arbitrary cost alphabets for any \(\alpha>1/\sigma\). In particular \(b=0\) gives the obstruction \(\alpha>8/3\), with \(U_n(2^{-cn})=2^{n\max(0,1-2c,3/4-c)+o(n)}\) also for \(c\le3/8\).

*Proof.* Bi-invariance and (5) give the distance bound; nearest-grid decoding recovers \(A+u\bmod Q_n\). Divide the information inequality by \(n\) and let \(n\to\infty\). The cost assignment is \(k|_{X_n}=n\); (1) is a count inequality without the factorization hypothesis \(X_{u+n}\subseteq X_uX_n\) or the quaternion order norm equations. \(\square\)

[PROVED] The same sets \(X_n\) in (1)–(5) can be chosen with the following property. For an oriented real two-plane \(\Pi\subset\mathbb R^4\) with orthonormal basis, let \(\theta_\Pi([z])=\arg(P_\Pi z)\bmod\pi\). For \(2^{-n/2}\le h\le\lambda\le1\), let \(I\subset\mathbb R/\pi\mathbb Z\) be an interval of length \(\lambda\), and put
\[
 F=\{[z]\in G:|P_{\Pi^\perp}z|\le h,\quad P_\Pi z\ne0,\quad \theta_\Pi([z])\in I\}.
\]
Uniformly in \(\Pi,I,h,\lambda\),
\[
 |X_n\cap F|\ll n+1+2^n\lambda h^2+2^{Pn}\lambda h^q.                         \tag{8}
\]
In particular, if \(3/8<c<1/2\), \(h=2^{-cn}\), \(\lambda=h2^{\eta n}\), \(0\le\eta\le2c-3/4\), \(s'=2-5c+3\eta\ge0\), then
\[
 |X_n\cap F|\ll n+1+2^{bs'n}.
\]
For \(b=0\), \(|X_n\cap F|\ll n+1\) throughout those windows, including \(s'<0\), whereas \(Q_n\asymp2^{3n/8}\) in (5).

*Proof.* The core arc of \(F\) is \(\Gamma(B,\lambda)=\{[u\cos v+w\sin v]:0\le v\le\lambda\}\) for some orthonormal pair \(B=(u,w)\). The distance to its nearest phase point is \(\sqrt{2-2\sqrt{1-|P_{\Pi^\perp}z|^2}}\le\sqrt2 h\). Round \(h,\lambda\) upward to dyadic \(H_0,L_0\in[2^{-n},1]\), so \(H_0\le L_0\). Take an \(H_0/10\)-net of orthonormal pairs in the Euclidean matrix norm, of size \(O(H_0^{-8})\) by cubical packing in \([-1,1]^8\). For the nearest pair \(B'\), corresponding phase points move by at most \(H_0/10\). Hence \(F\) lies in the \(3H_0\)-neighborhood \(F'\) of \(\Gamma(B',L_0)\). There are \(\exp(O(n+1))\) such test sets over both dyadic widths; include them in the common concentration event of (7), increasing \(H,D\) there. Each \(F'\) has diameter \(O(\lambda)\) and is covered by \(O(\lambda/h)\) balls of radius \(O(h)\) by spacing the arc at intervals \(H_0\). Thus
\[
 \mu(F')\ll\lambda h^2,qquad \nu(F')\ll\lambda h^q
\]
by the ball estimates used in (3). If \(h\le e_n\), the total mean from the disjoint grid balls is \(\ll e_n^{-3}\lambda h^2\le e_n^{-(1+q)}\lambda h^q=2^{Pn}\lambda h^q\). If \(h\ge e_n\), their contributing centers lie in a ball of diameter \(O(\lambda+e_n)\) on the grid circle, giving at most \(O(1+\lambda/e_n)\ll1+2^{Pn}\lambda h^q\) candidates. Apply \(Y(F')\le2M(F')+(H+3)(n+1)\), and add \(a_n\le D(n+1)\), proving (8).

For the indicated powers the difference of the two variable exponents in (8) is
\[
 (1-3c+\eta)-(P-(1+q)c+\eta)=(1+b)(1/4-c)<0.
\]
Moreover
\[
 P-(1+q)c+\eta-bs'=(1-3b)(\eta-2c+3/4)\le0.
\]
At \(b=0\) this holds regardless of the sign of \(s'\). Together with (5) these bounds preclude a rate greater than \(8/3\) in the single-tube cost-information inequality deduced from these packet cardinalities and (1)–(4) on arbitrary cost alphabets. \(\square\)
