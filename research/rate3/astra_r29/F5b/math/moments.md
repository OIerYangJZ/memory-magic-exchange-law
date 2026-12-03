[PROVED] Let \(a=2/5,\ p=31/80,\ e=N^{-a}\), let \(\sigma\) be probability area on \(S^2\), and write
\[
 b_h=\sigma(B(x,h))=h^2/4,\quad n_h(x)=\nu(B(x,h)),\quad v_h=b_h\nu(S^2),\qquad
 M_k(h)=b_h^{-1}\int n_h(x)^k\,d\sigma(x)
\]
for chord caps and positive measures of mass \(\asymp N\). Write \(V(h)=b_h^{-1}\int(n_h-v_h)^2\,d\sigma\). For \(k\ge2\), \(0\le n'_h(x)\le\min(T,n_h(x))\),
\[
 b_h^{-1}\int (n'_h)^k\,d\sigma \le b_h^{-1}(2v_h)^k+4T^{k-2}V(h).                                      \tag{1}
\]
On \(n_h\le 2v_h\) use the first term. On its complement, \((n'_h)^k\le T^{k-2}n_h^2\le4T^{k-2}(n_h-v_h)^2\). The same proof holds with \(b_h^{-1}\int\) replaced by a sum over \(\asymp h^{-2}\) cells of equal mean.

For \(\nu=\sum_{p'\in D_t}\delta_{p'}\), the cap bound of S4al gives \(T=N^{p+o(1)}\). The global \(L^2\) premise of NOTES §14(c) is \(V(e)\le N^{1+o(1)}\). Its operator formulation follows from
\[
 n_e=6 S_t\Pi_C\mathbf1_{B(z,e)},\qquad
 \sqrt{V(e)}\le 6\|S_t(I-P_0)\|
\]
since \(\|(I-P_0)\Pi_C\mathbf1_{B(z,e)}\|_2\le\sqrt{b_e}\), where \(S_t\) is the parity-ball operator of mass \(2N-1\), \(\Pi_C\) is Clifford averaging and \(z=(0,0,1)\). Hence the interpolation with the packet and global integral section bounds gives
\[
 M_k(e)\le N^{\max((4+k)/5,\,1+(k-2)p)+o(1)},\qquad
 M_4(e)\le N^{71/40+o(1)}.                                                     \tag{2}
\]
The old \(k=4\) interpolation extremizer at exponent \(9/5\) violates (2). The remaining exponent over the fourth Poisson moment is \(71/40-8/5=7/40\). The two exponents in (2) cross at \(k=46/15\). With the extra truncation \(T=N^{(k-1)/(5(k-2))}\), (1) gives the Poisson upper exponent for \(k>2\), in particular at thresholds \(N^{3/10},N^{4/15},N^{1/4}\) for \(k=4,5,6\), respectively.

[PROVED] The exponent in (2) is sharp for the numerical packet, section and fourth-moment inequalities together with the global centred \(L^2\) inequality at the critical scale. There are sets of \(N\) unit masses in \(S^3\), with Hopf projection \(\nu\), such that
\[
 \begin{gathered}
 \sup_x n_e(x)=N^{p+o(1)},\qquad V(e)\le N^{1+o(1)},\qquad
 M_k(e)=N^{\max((4+k)/5,\,1+(k-2)p)+o(1)}\quad(k\ge2\text{ fixed}).            \tag{3}
 \end{gathered}
\]
Every critical tube about every great circle obeys the fourth-moment and section inequalities. For each Hopf packet with \(0\le\eta\le1/20\), the points satisfy a real quadratic equation independent of the sphere equation. For fixed \(1/80<\eta<1/20\) and fixed \(d\), (3)'s lower exponent \(1+(k-2)p\) persists after deleting from each projected cap the lifts lying on any \(d\) real affine hyperplanes per phase packet of that cap.

*Proof.* Put \(m=\lfloor N^p\rfloor,\ l=\lfloor N^{1-2p}\rfloor\). Identify \(S^3\) with the unit quaternions and \(\mathbb C^2\) in Hopf coordinates, \(\pi(q)=qk\bar q\). Take \(l\) independent Haar unit quaternions \(g_i\), \(x_i=\pi(g_i)\). For cluster \(i\) use \(m\) lifts \(g_i u_{ij}\), where
\[
 u_{ij}=(\sqrt{1-s^2}\exp(i\theta_{ij}),\ s\exp(i\phi_{ij}))v,
 \qquad s=e/1000,\quad |v-1|<s.
\]
Here \(v\) is a fixed unit quaternion, \(0\le j<m\), the \(\theta_{ij}\) are independently uniform within \(1/(10m)\) of \(2\pi j/m\), and the \(\phi_{ij}\) are independently uniform on the circle. All projected cluster points lie within \(e/20\) of \(x_i\) by \(|\pi(q)-\pi(q')|\le2|q-q'|\). Add \(N-lm\) independent Haar points, with a reserve of \(N\) additional independent Haar points. Since \(l^2(N^{-1/3}\log N)^2=o(1)\), with probability \(1-o(1)\) the centres are pairwise farther than \(N^{-1/3}\log N\).

Before replacements, at every radius \(h\le 1\) each single lift has uniform projection. The variance of the count from one cluster at a fixed \(x\) is at most \(m^2b_h\) by Cauchy–Schwarz on its centred indicators. Independence across clusters and background points gives \(\mathbb E V(h)\le N+lm^2\le2N\). Markov's inequality gives \(V(h)\le N\log^4 N\) simultaneously, with probability \(1-o(1)\), at \(h=e\) and on any prescribed \(O(\log^2 N)\) further radii. Exclude background points within projected distance \(e\log N\) of any \(x_i\). Their expected number, including reserve, is \(O(Nle^2\log^2N)=N^{17/40+o(1)}\). With probability \(1-o(1)\) this number is less than \(N^{9/20}\). Replace each excluded background point by a distinct admissible reserve point. The norm \(\sqrt{V(h)}\) changes by at most \(2N^{9/20}\), since each centred cap indicator has \(L^2\) norm at most \(\sqrt{b_h}\).

Write \(B_*=eN^{1/20}\). With probability \(1-o(1)\), each tube segment of length \(O(B_*)\) and transverse width \(O(e)\), in any great-circle tube, contains at most nine points of the joint background and reserve. Indeed take a net for the midpoint in \(S^3\) of mesh \(e\) and for its unit tangent direction of mesh \(e/B_*\) in a two-sphere. Packing disjoint half-mesh balls gives \(O(e^{-3}(B_*/e)^2)=O(N^{13/10})\) choices. A rotation of size \(O(e)\) identifies nearby tangent spheres. By the formula \(u\cos\theta+v'\sin\theta\) for an arc, these tests with enlarged widths cover all segments. Constants up to \(\log N\) cost only powers of \(\log N\). A test has Haar volume \(O(B_* e^2)\) up to these factors, by covering its core with \(O(B_*/e)\) balls of radius \(O(e)\). The union bound for ten specified background points costs at most
\[
 N^{13/10+o(1)}(N B_*e^2)^{10}=N^{-1/5+o(1)} .
\]
For projected cap counts, net \(S^2\) at mesh \(e\): each enlarged projected cap has probability \(O(e^2)\) per background point. For a binomial count \(Y\) of mean \(O(Ne^2)\), \(\mathbb E\exp Y\le\exp((\exp(1)-1)\mathbb EY)\). A union bound gives background supremum \(O(Ne^2)\) for all projected caps of radius \(e\), including reserve.

Choose a realization with these properties. Every phase packet, for any great circle and \(0\le\eta\le1/20\), has diameter \(O(eN^\eta)\) and sees at most one cluster by centre separation. In that cluster the first complex coordinate after inverse rotation and right multiplication by \(v^{-1}\) gives the bound
\[
 O(1+m eN^\eta)=O(1+N^{\eta-1/80})=O(N^{3\eta/4}).                         \tag{4}
\]
There are \(O(e^{-1})\) fine cells per tube, each of bounded occupancy. Almost surely each real affine hyperplane contains at most four sample points, including background and reserve: condition on all \(g_i\) and successively on at most four independent earlier samples. Every proper affine flat is null for each sample, since an affine linear form constant on an open patch of \((\sqrt{1-s^2}e^{i\theta},s e^{i\phi})\) is constant on all of \(\mathbb R^4\), by varying \(\theta,\phi\) separately. Thus the selected section sums of powers one and two are \(O_d(N^{2/5-\eta})\) for any \(\eta\) in the section theorems, including S4be with \(\xi=4\eta\). Every Hopf packet meeting a cluster sees no background, by the projected exclusion. Its lifts obey the cluster torus equation \(|(g_i^{-1}qv^{-1})_2|^2=s^2\). A background-only packet admits a quadratic by interpolation in the \(14\)-dimensional space of polynomials of degree at most two modulo the sphere equation. These constructions are on the real sphere; no common integral denominator of size \(N^{1/4+o(1)}\) is assumed.

For all \(x\in B(x_i,e/2)\) one has \(n_e(x)\ge m\). The balls are disjoint, \(\|n_e\|_\infty\le m+O(Ne^2)\), and
\[
 M_k(e)\gg l m^k\asymp N^{1+(k-2)p},\qquad M_k(e)\ge b_e^{-1}v_e^k\asymp N^{(4+k)/5}
\]
by Jensen's inequality. Equation (1) yields the reverse estimate. In each such cap at most \(O_d(N^{2/5-\eta})=o(m)\) lifts are lost to the hyperplanes, since each of its \(O(N^{2/5-\eta})\) packets loses at most \(4d\) points. \(\square\)
