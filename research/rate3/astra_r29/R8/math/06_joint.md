[FALSE: \(|X_1|=2<3\)] \(\displaystyle |X_n|\ge3\cdot2^{n-1}\ (n\ge1)\) for the construction as written in G1.06.

\(\mathit{Counterexample.}\) Its deterministic shells have \(a_n=2^n,\ |X_n|=2^n\), including \(n=1\). For fixed \(D\) its large shells have exactly
\[
 |X_n|=2^n+D(n+1)+\lceil2^{Pn}\rceil+\lfloor\kappa\,2^{\sigma n}\rfloor
       =(1+o(1))2^n,\qquad P<1,\quad \sigma<1.
\]
In particular \(U_n(1)\le |X_n|<(9/8)2^n=3\cdot2^{n-1}m(1)\) eventually. This is the finite Haar lower inequality of 05(2).

[PROVED] Let \(0\le b\le1/3,\ P=(3-b)/4,\ q=1-b,\ p=q/2,\ \sigma=P/(1+q),\
 a_n=\min(2^n,D(n+1)),\ e_n=2^{-\sigma n}\), and put
\[
 W_n(r)=a_n+2^nm(r)+2^{Pn}m(r)^p .
\]
For either \(\rho=1\) or \(\rho=3/2\) there are disjoint shells \(X_n^{(\rho)}\), \(k|_{X_n^{(\rho)}}=n\), with \(\rho\,2^n\le |X_n^{(\rho)}|\ll2^n\) for \(n\ge1\), and \(X_0^{(\rho)}\) a singleton. With \(C_0=H\), \(U_n,V_n\) their shell and cumulative suprema,
\[
\begin{split}
 &W_n(r)/3\le |X_n^{(\rho)}\cap T_r(C_0)|\le U_n(r)\le5W_n(r),\\
 &U_n(r)\le36\,2^{n-j}U_j(r),\qquad V_n(r)\le72\,2^{n-j}V_j(r)
       \quad(0\le j\le n,\ r>0),                                                \tag{1}\\
 &\lim_{n\to\infty}n^{-1}\log_2 U_n(2^{-cn})=\max(0,1-2c,P-qc)\quad(c>0),    \tag{2}\\
 &\sup_z|X_n^{(\rho)}\cap B_r(z)|\ll n+1+2^nr^3+2^{Pn}r^{1+q}+2^{\sigma n}r
          \quad(0<r\le1),                                                        \tag{3}\\
 &|X_n^{(\rho)}\cap E|\ll n+1+2^n\mu(E^+)+2^{Pn}\mu(E^+)^p,                  \tag{4}\\
 & Q_n\asymp e_n^{-1},\quad e_n<\sin(\pi/(2Q_n)),\quad
    w_{n,d}\in X_n^{(\rho)},\quad
    d_{\rm proj}(w_{n,d},R_z(2\pi d/Q_n))\le e_n/2\quad(0\le d<Q_n,\ n\gg1). \tag{5}
\end{split}
\]
Here \(E\) is the intersection of one or two balls or tubes, and \(E^+\) replaces each radius \(h\) by \(2\max(h,2^{-n})\). Equation (2) holds also for fixed-axis Hopf caps with geodesic or chordal radius \(2^{-cn}\). For \(\rho=3/2\), \(U_n(r)\ge3\cdot2^{n-1}m(r)\) at every radius and \(n\ge1\), and \(3\cdot2^{n-1}\le|X_n^{(\rho)}|\le5W_n(\sqrt2)\le15\cdot2^n\).

\(\mathit{Proof.}\) Set \(d_0(x)=d_{\rm proj}(x,H)\). By 04(1), \(m(d_0(x))\) is uniform on \([0,1]\) under Haar probability. Define \(d\nu=p\,m(d_0)^{p-1}d\mu\). For \(\mu(F)=v\), the decreasing density is largest on \(\{m(d_0)\le v\}\), so \(\nu(F)\le v^p\), with equality on \(T_r(H)\). Also \(m(hr)\le h^2m(r)\) for \(h\ge1\), including saturation.

Let \(B_0'=1,\ B_n'=\rho2^n\) for \(n\ge1\). In the shells \(a_n=2^n\) choose \(B_n'\) distinct points on \(H\). Otherwise choose \(a_n\) points on \(H\), \(B_n'\) independent Haar points and \(\lceil2^{Pn}\rceil\) independent \(\nu\)-points. All deterministic points are chosen distinct across shells. In each latter shell add one independent uniform point from each \(e_n/2\)-ball about the \(Q_n=\lfloor\kappa/e_n\rfloor\) grid rotations if \(Q_n\ge3\). Take \(\kappa=1/1024\). For \(e\le1\),
\[
 \mu(B_{e/2})=\frac4\pi\int_0^{2\arcsin(e/4)}\sin^2\theta\,d\theta
       \ge \frac{2}{3\pi^3}e^3>e^3/64 .
\]
Grid spacing is \(2\sin(\pi/(2Q_n))\ge2/Q_n\), so the sample balls are disjoint and satisfy (5). For every \(F\), the grid mean is bounded by
\[
 \min(\kappa/e_n,64e_n^{-3}\mu(F))
 \le \kappa^{1-p}64^p e_n^{-1-2p}\mu(F)^p\le 2^{Pn}\mu(F)^p.                 \tag{6}
\]
Thus in a random shell the mean \(M(F)\) of the random count \(Y(F)\) satisfies
\[
 M(F)\le\tfrac32\,2^n\mu(F)+(2\cdot2^{Pn}+1)\mu(F)^p,\quad
 M(T_r(H))\ge 2^nm(r)+2^{Pn}m(r)^p .                                       \tag{7}
\]
All sampled distributions are absolutely continuous, so coincidences have probability zero.

Use a radius mesh of ratio \(1.01\) from \(2^{-n}\) up to \(2\), including the endpoint, and group nets of mesh \(h/1000\) for each radius \(h\). Disjoint half-ball packing gives \(O(h^{-3})\) points per net. Use net centers for balls and pairs of net elements for tube frames. Bi-invariance moves the core by at most \(2h/1000\). For a radius \(r\le\sqrt2\) round \(\max(r,2^{-n})\) up to \(h\), enlarge the mesh radius to \(1.01h\). The test set contains the given set and is contained in its concentric enlargement of radius \(1.05\max(r,2^{-n})\). Include intersections of two test sets, \(G\), and concentric inner mesh tubes around \(H\). For \(r\ge2^{-n}\) an inner radius is at least \(r/1.01\) until saturation. Include also the arc test sets in the proof of (8). There are at most \(\exp(H_*(n+1))\) tests for an absolute \(H_*\).

Independent Bernoulli indicators give \(\mathbb E\exp(\pm Y)\le\exp((\exp(\pm1)-1)M)\). Thus the probability of either \(Y>2M+u\) or \(Y<M/2-u\) is at most \(2e^{-u}\). Take \(u=(H_*+3)(n+1),\ D=\lceil1000(H_*+3)\rceil\). Each shell admits a realization satisfying all tests simultaneously, disjoint from all earlier choices. On \(r\ge2^{-n}\), set \(m=m(r),\ k_1=1.05^2\). The inner and outer tests give respectively
\[
 a_n-u+\tfrac{2^nm}{2(1.01)^2}+\tfrac{2^{Pn}m^p}{2(1.01)^{2p}},
 \qquad
 a_n+u+3k_1\,2^nm+(4\cdot2^{Pn}+2)k_1^p m^p
\]
as lower and upper bounds for the center and supremum in random shells. They imply the factors \(1/3,5\). At \(r<2^{-n}\), the two variable terms at the cutoff are \(\le1\) since \(P\le q\). The outer bound there is \(\le a_n+u+3k_1+6k_1^p\le5a_n\). The lower bound follows from \(a_n\ge1\). In deterministic shells \(a_n\le B_n'\le(3/2)a_n,\ W_n\in[a_n,3a_n]\).

Each term of \(W_n\) grows by at most \(2^{n-j}\) from \(j\) to \(n\). With \(d=n-j\),
\[
 \sum_{t=0}^n W_t\le2^d\sum_{h=0}^j W_h+(2^d-1)W_0
                   \le2^{d+1}\sum_{h=0}^j W_h .
\]
The lower bounds at the common \(H\) add. The resulting split constants are at most \(15,30\), respectively. At \(r=2^{-cn}\), \(m(r)\asymp r^2\), giving (2). For fixed-axis caps use 04(1) with \(v=k\), with \(H=p_k^{-1}(k)\) for the lower bound. Converting either cap radius multiplies the small tube radius by bounded factors. Outer tests for both factors of \(E\) and (7) give (4), adding \(\le(3/2)D(n+1)\) deterministic points. Averaging left translates at \(\rho=3/2\) gives the stated finite lower bound.

For a ball of radius \(h\), \(\mu(B_h)\ll h^3\). If \(d_0(z)>2h\), the density on \(B_h(z)\) is \(O(h^{2p-2})\). Otherwise \(B_h(z)\subset T_{3h}(H)\), and averaging over left \(H\) preserves \(\nu\). Each orbit meets the ball in arc fraction \(O(h)\) by the diameter \(2h\) on the projective circle. Thus \(\nu(B_h(z))\ll h^{1+2p}\) in both cases. Its grid candidates number \(O(1+Q_n h)\) since their centers lie within \(h+e_n/2\) of \(z\). Substitute these mean bounds into the outer ball tests. Below the mesh cutoff all three variable terms there are \(O(1)\). This gives (3). \(\square\)

[PROVED] The same realization satisfies, for \(2^{-n/2}\le h\le\lambda\le1,\ |I|=\lambda\),
\[
 |X_n^{(\rho)}\cap\{|P_{\Pi^\perp}z|\le h,\ P_\Pi z\ne0,\
          \arg P_\Pi z\bmod\pi\in I\}|
 \ll n+1+2^n\lambda h^2+2^{Pn}\lambda h^q .                                \tag{8}
\]
At \(3/8<c<1/2,\ h=2^{-cn},\ \lambda=h2^{\eta n},\ 0\le\eta\le2c-3/4,\ s'=2-5c+3\eta\), this is \(O(n+1+2^{bs'n})\) for \(s'\ge0\), and \(O(n+1)\) for \(b=0\) even at \(s'<0\).

\(\mathit{Proof.}\) Round \(h,\lambda\) upward to dyadic \(h',\lambda'\). Select an \(h'/10\)-net of orthonormal pairs of size \(O(h'^{-8})\) by packing in \([-1,1]^8\). The phase arc is \(u\cos t+v\sin t,\ 0\le t\le\lambda\), and the distance to its phase point is \(\le\sqrt2 h\). Thus a \(3h'\)-neighborhood of a mesh arc covers the packet. There are \(\exp(O(n+1))\) such tests, as used in (7). Each is covered by \(O(\lambda/h)\) balls of radius \(O(h)\), giving measures \(O(\lambda h^2),O(\lambda h^q)\) by the ball bounds. For \(h\le e_n\) the grid mean is \(O(e_n^{-3}\lambda h^2)\le O(2^{Pn}\lambda h^q)\). For \(h\ge e_n\) the candidate centers are in a ball of diameter \(O(\lambda+e_n)\) and number \(O(1+\lambda/e_n)\ll1+2^{Pn}\lambda h^q\). Concentration on the test gives (8).
\[
 (1-3c+\eta)-(P-(1+q)c+\eta)=(1+b)(1/4-c)<0,\qquad
 P-(1+q)c+\eta-bs'=(1-3b)(\eta-2c+3/4)\le0 .
\]
At \(b=0\), each packet has \(O(n+1)\) points, so for \(s'\ge0\) the section sums with at most \(2^{o(n)}\) hyperplanes per packet satisfy
\(\sum_{J,H}|E_{J,H}|^k\le2^{(c-\eta)n+o(n)}\le2^{(c-\eta+ks'/4)n+o(n)}\).
At \(c=2/5,\eta=0\) this also gives the fine-cell fourth moment. For the first moment at \(s'<0\) use (2) and the partition as in 03. \(\square\)

[PROVED] For the cost assigned to \(X_n^{(\rho)}\), the sharp single-tube information slope is \(\sigma\), including the endpoint up to an additive constant. At \(b=0\) the reciprocal slope is \(8/3\).

\(\mathit{Proof.}\) For \(A\) uniform on \(\{0,\ldots,Q_n-2\}\), \(W=w_{n,A}\), (5) and bi-invariance give
\[
 d_{\rm proj}(R_z(2\pi u/Q_n)W,R_z(2\pi(A+u)/Q_n))\le e_n/2,\quad
 I(A;W)=\log_2(Q_n-1)=\sigma n+O(1),\quad \mathbb E k=n .
\]
The disjoint grid balls give injectivity. Conversely put \(\varepsilon=2^{-L},\ K_0=Q-1,\ n_*=\lceil\log_2K_0/\sigma\rceil\le L/\sigma+O(1)\). By (1) and summing the geometric tail for cumulative counts,
\[
 \sum_{n\le n_*}2^{-\sigma n}\max(1,V_n(\varepsilon))
 \ll_\sigma \sum_{j\le n_*}2^{-\sigma j}
   \bigl(j+1+2^{j-2L}+2^{Pj-qL}\bigr)=O_\sigma(1),
\]
since \(1/\sigma\le 8/3<3\) and \(P-\sigma=q\sigma\). Apply the entropy split of 04. In particular (1)–(5), (8), and the finite shell-volume lower bound hold simultaneously in the repaired model \(\rho=3/2\). \(\square\)

[PROVED] In these realizations the arithmetic and factorization hypotheses can fail with probability one before selecting the positive-probability shell tests. In any random shell a sampled point \(z\) almost surely satisfies
\[
 P(2R\widehat z)\ne0\quad
 \text{for all }P\in K[X]\setminus(X\cdot X-4n_t),\qquad
 z\notin X_1^{(\rho)}X_{n-1}^{(\rho)}\quad(n\ge2).
\]

\(\mathit{Proof.}\) A polynomial outside the sphere ideal restricts to a nonzero rational function on a stereographic chart, by the inverse parametrization and irreducibility of the quadric. Its real zero set has measure zero by induction using univariate roots and Fubini. There are countably many polynomials and two signs. Earlier shells are finite, and each sample has an absolutely continuous distribution. The probability-one conditions may be imposed on every shell realization. For \(z\) outside the finite product choose a great circle through \(z\) missing that product since the forbidden tangent directions at \(z\) are finite. Taking \(r>0\) below the distance to the product gives
\[
 |X_n^{(\rho)}\cap T_r(C)|\ge1,\qquad
 \sum_{x\in X_1^{(\rho)}}|X_{n-1}^{(\rho)}\cap T_r(x^{-1}C)|=0 .
\]
The supremum inequalities (1) still hold. \(\square\)

[PROVED] Realizations of (1)–(5),(8) for \(\rho=3/2,\ b=0\) can satisfy all the section moment bounds 02(4) and still have packets of real affine rank four at
\[
 c=41/100,\quad \eta=1/100,\quad A=4c,\quad \xi=4\eta,\quad
 s=8-5A+3\xi=-2/25<0 . 
\]

\(\mathit{Proof.}\) Almost surely any five distinct random points in a shell, with any choice of lifts, are affinely independent, by conditioning on the first four and the zero surface measure of proper affine sections. Every hyperplane therefore has at most eight random signed points and \(O(n+1)\) deterministic signed points. Counting packets proves 02(4) for \(s\ge0\). For \(s<0\), (2) bounds the first moment as in 03.

Put \(h_0=2^{-cn}\), and pack \(J\asymp h_0^{-3}\) disjoint balls of radius \(h_0/100\) in \(G\) by maximality and the ball volume formula. Among \(T=(3/2)2^n\) independent Haar samples let \(Z\) count the five-element subsets in one of these balls. Their equal ball masses are \(v\asymp h_0^3\), so
\[
 \mathbb E Z=J\binom T5 v^5\asymp 2^{(5-12c)n}=2^{2n/25},\qquad
 \frac{{\rm Var}(Z)}{(\mathbb E Z)^2}
 \ll\sum_{j=1}^5 J^{-1}(Tv)^{-j}=O(2^{-2n/25}).
\]
Disjoint index sets are independent. Two intersecting index sets with \(j\) common members contribute at most \(O(JT^{10-j}v^{10-j})\), since they must occupy the same ball. Thus \(\Pr(Z=0)=O(2^{-2n/25})\), compatible with the simultaneous concentration event of probability at least \(1-2\exp(-3(n+1))\). In an occupied ball take a great circle through its center and a centered phase interval of length \(\asymp h_0 2^{\eta n}\). All five lifts in the local sign chart lie in the packet since their transverse distances and phase deviations are \(O(h_0/100)\). Their affine rank is four. \(\square\)
