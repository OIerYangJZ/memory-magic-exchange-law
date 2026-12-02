[PROVED] Put \(K=\mathbb Q(\sqrt2)\), \(\mathfrak o=\mathbb Z[\sqrt2]\), \(N=2^t\),
\[
 a=.4,\quad \eta=1/80,\quad s=a-\eta=.3875,\quad e=N^{-a},\quad B=\kappa N^{-s},
 \quad 0<\kappa\le1\ {\rm fixed},\quad \tau=1/1280,\quad \lambda=4\tau/3=1/960,\quad \theta=.201.
\]
Let \(w\in\mathfrak o^4\) be twice a signed numerator of the exact single-norm dyadic lifts of D0.3,
\(w\cdot w=4n_t\), \(R=2\sqrt{n_t}\asymp N^{1/4}\), \(R'=2\sqrt{n_t'}\asymp N^{1/4}\),
\(q=w/R\), \(\pi(q)=qk\bar q\), \(k^2=-1\).
Use the fine phase intervals \(F\) of 26Y (1) over \(|\pi(q)-x|\le e\), and group consecutive fine intervals within each \(I_i\) into packets \(J\) of lengths \(\asymp B\), each comprising \(\asymp N^\eta\) fine intervals. For each \(J\) take at most two subsets \(E\) of its numerators, each in a \(K\)-affine hyperplane. Then
\[
 D_x(e):=\inf_{0\ne v\in\mathfrak o^3}|v'|\big(e|v|+|v\times x|\big)>N^{-\theta}
 \quad\Longrightarrow\quad
 \sum_J\sum_{E\text{ in }J}|E|\ \ll N^{a-\tau+o(1)}.                 \tag{1}
\]

\(\mathit{Proof.}\) Write \(x=gk\bar g\), \(|g|=1\), \(\Pi=g\operatorname{span}_{\mathbb R}(1,k)\).
With \(z=P_{\Pi^\perp}q\), \(q=\sqrt{1-|z|^2}\,g\exp(k\varphi)+z\), \(|z|=|\pi(q)-x|/2\le e/2\).
Thus the differences \(d=w-w_0\), \(w,w_0\) in one packet, have length \(O(RB)\) and distance \(O(R(e+B^2))=O(Re)\) to the core tangent line at the phase midpoint. Hence
\[
 |d_1\wedge d_2|\ll R^2Be,\qquad |d_1\wedge d_2\wedge d_3|\ll R^3Be^2 .
\]
There are \(O(N^s)\) packets. The contribution of \(|E|\le N^{\eta-\tau}\) is \(O(N^{a-\tau})\). Affine dimension \(\le2\) implies \(|E|\le N^{o(1)}\) by the fixed-norm circle bound E5 applied to \(w/2\). For the remaining \(E\) let
\[
 H=\{\langle n,w\rangle=m\},\qquad n\in\mathfrak o^4\text{ primitive},\qquad
 h=|n|\,|n'|\ge1,\qquad
 \nu=n/|n|,\qquad c=m/(R|n|)\ge0,\qquad \rho=\sqrt{1-c^2}>0.
\]
The sign is chosen at the first embedding. Primitivity is possible since \(\mathfrak o\) is norm-Euclidean
\((|u|,|v|\le1/2\ \Rightarrow\ |u^2-2v^2|\le1/2)\).
For \(w_0\in E\) the radial component of \(d\) in the three-dimensional section space is \(-|d|^2/(2R\rho)\), by subtracting the two squared section radii. Expansion in this component, with the tangent pair areas \(\ll R^2Be\), gives
\[
 V:=\max_{w_i\in E}|(w_1-w_0)\wedge(w_2-w_0)\wedge(w_3-w_0)|
 \ll R^3\min(Be^2,B^3e/\rho).
\]
Take a maximizing triple \(d_1,d_2,d_3\). Each \(w-w_0\) is a linear combination of the triple with coefficients in \([-1,1]\) by Cramer's rule. Write \(p\) for the orthogonal projection to \(n^\perp\) over \(K\). The Minkowski lattice of \(p\mathfrak o^4\) has covolume \(\asymp h^{-1}\): extend the primitive \(n\) to an \(\mathfrak o\)-basis, project the other three basis elements, and divide the fixed covolume of \(\mathfrak o^4\) by the covolume \(\sqrt8\,h\) of \(\mathfrak o n\). Transform its first factor by the three pairings with \(d_1,d_2,d_3\) and its second by \(R'\). The resulting real lattice of dimension six has covolume \(\ll V(R')^3/h\). Its shortest length \(l\) satisfies \(l^6\ll V(R')^3/h\), since its open ball of radius \(l/2\) embeds in the quotient torus. For the corresponding \(u\in p\mathfrak o^4\setminus\{0\}\), \(\langle u,w-w_0\rangle\in\mathfrak o\) has both embeddings \(O(l)\). Distinct first values are separated by \(\gg1/l\) by the integral difference norm. Each value confines \(w\) to an affine plane and E5 applies. Therefore
\[
 |E|\ll N^{o(1)}
 \left(1+\left[\frac{N^{3/2}}{h}\min(Be^2,B^3e/\rho)\right]^{1/3}\right).              \tag{2}
\]
Set \(y=\log_N h,\ \gamma=\min(a,-\log_N\rho)\), \(v_0=2s-a=.375\), \(T(\gamma)=\min(.275,\gamma-.1)\).
From (2) and \(|E|>N^{\eta-\tau}\),
\[
 y\le T(\gamma)+3\tau+o(1),\qquad \gamma\ge .1-3\tau-o(1).
 \tag{3}
\]
Indeed \(3/2-s-2a-3\eta=.275\), \(3/2-3s-a-3\eta=-.1\), and \(.275<a-.1\).
Use dyadic layers of \(h,\max(e,\rho)\); (3) gives \(O((1+\log N)^2)\) layers and exponent variation \(O(1/\log N)\).

On the section, \(|q-\nu|=\sqrt{2(1-c)}\le\sqrt2\,\rho\), so \(|P_{\Pi^\perp}\nu|\ll e+\rho\).
Write \(P_\Pi\nu=\alpha g\exp(k\varphi_\nu)\), \(\alpha=1-o(1)\). The section phases belong to
\[
 J\cap\{\varphi:|\alpha\cos(\varphi-\varphi_\nu)-c|\le C e(\rho+e)\}.             \tag{4}
\]
Split at the cosine extrema; there are \(O(1)\) intervals. If each has length \(<BN^{-\lambda}\), then \(E\) meets \(O(1+N^{\eta-\lambda})\) fine intervals. For all such \(E\) the number of incident fine intervals, counted with multiplicity, is \(O(N^{a-\lambda})\); each \(F\) occurs \(O(1)\) times. With \(a_F\) its occupancy, the uniform fourth moment of 26Y (1) gives
\[
 \sum_{\rm short}|E|\ll (N^{a-\lambda})^{3/4}\left(\sum_F a_F^4\right)^{1/4}
 \le N^{a-3\lambda/4+o(1)}.
\]
Otherwise a monotone interval in (4) of length \(\ge BN^{-\lambda}\) contains a point where
\(|\sin(\varphi-\varphi_\nu)|\ll e(\rho+e)N^\lambda/B\) by the mean value theorem. Its cosine is positive by (3),(4). For a given unoriented normal in a layer, all such \(J\), for all offsets, meet neighborhoods of the two signed phases of total length \(O(B+eN^{-\gamma+\lambda}/B)\). Hence their number is
\[
 \ll N^{W+\lambda+o(1)},\qquad W=(v_0-\gamma)_+ .
\]

Multiply each \(n\) by a unit to balance \(|n|,|n'|\asymp\sqrt h\), using \(|1+\sqrt2|\,|1-\sqrt2|=1\). In a layer the resulting representatives belong to a body
\[
 \mathcal B=\{(v,v'):|P_\Pi v|\le C\sqrt h,\ |P_{\Pi^\perp}v|\le C\sqrt h\,N^{-\gamma},\
 |v'|\le C\sqrt h\}.
\]
Right multiplication by \(k\) preserves \(\mathcal B,\mathfrak o^4\) and squares to \(-1\). Thus the \(K\)-span \(U\) of its lattice points has dimension \(j=0,2,4\), as \(U\) is a \(K(i)\)-space. For \(j>0\), choose \(j\) independent lattice points of the body over \(K\); these points and their \(\sqrt2\)-multiples produce \(2j\) real-independent lattice vectors in a fixed dilate. The generated sublattice has a fundamental parallelepiped in a fixed dilate. In each coset modulo that sublattice the parallelepipeds at the body's lattice points have disjoint interiors within a fixed dilate of the body section. Multiplication by the index bounds the number of points by a constant times the section volume divided by the saturated covolume.

For \(j=4\) the resulting bound is \(O(1+h^4N^{-2\gamma})\). For \(j=2\), take an \(\mathfrak o\)-basis \(u_1,u_2\) of \(U\cap\mathfrak o^4\); set \(H_U=|u_1\wedge u_2|\,|u_1'\wedge u_2'|\ge1\). The section volume is \(O(h^2)\), and the saturated covolume is \(8H_U\) by using \(u_1,u_2,\sqrt2 u_1,\sqrt2 u_2\). Whenever a normal \(n\) occurs, \(U_1=n\operatorname{span}_{\mathbb R}(1,k)\) in the first embedding. Choose \(v=\pm\operatorname{Im}(u_2\bar u_1)\in\mathfrak o^3\) with \(v/|v|=\pi(\nu)\); indeed \(u_2=u_1(b_0+b_1 k)\) with \(b_1\ne0\), and \(\pi\) is constant on the unit circle of \(U_1\). Then \(|v|\,|v'|=H_U\), since \(|\operatorname{Im}(v_2\bar v_1)|=|v_2\wedge v_1|\) in either embedding. Consequently
\[
 N^{-\theta}<D_x(e)\le H_U(e+|\pi(\nu)-x|)
 =H_U(e+2|P_{\Pi^\perp}\nu|)\ll H_U N^{-\gamma}.
\]
The rank-two bound is \(O(1+h^2 N^{-(\gamma-\theta)_+})\). Rank zero has no normals.

For \(\gamma\le v_0\),
\[
 \begin{aligned}
 W+[2T-(\gamma-\theta)_+]_+&\le
 \max(v_0-\gamma,v_0+\gamma-.2-(\gamma-\theta)_+)\le .376+o(1),\\
 W+[4T-2\gamma]_+&\le\max(v_0-\gamma,v_0+\gamma-.4)\le .350+o(1).
 \end{aligned}
\]
For \(\gamma\ge v_0\) the respective bounds are \([.550-v_0+\theta]_+=.376\) and \([1.100-2v_0]_+=.350\).
Thus the number of packets with a remaining \(E\) is at most
\[
 N^{\max(.376+6\tau+\lambda,\ .350+12\tau+\lambda)+o(1)}
 \le N^{.382+o(1)} .
\]
There are \(\ll N^{.382+\eta+o(1)}\) fine intervals in them. Their contribution is
\[
 \sum_{\rm remaining}|E|\ll (N^{.382+\eta+o(1)})^{3/4}
 \left(\sum_F a_F^4\right)^{1/4}
 \le N^{.395875+o(1)}.
\]
Since \(.395875<a-\tau=.39921875\) and \(3\lambda/4=\tau\), (1) follows. \(\square\)
