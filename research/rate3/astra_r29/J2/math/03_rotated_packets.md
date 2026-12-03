[PROVED] Let \(k\ge1,\ D\ge0\). In a partition of a rectangular box in \(\mathbb R^k\) into \(M^k\) congruent closed boxes by a coordinate grid, the zero set of a nonzero real polynomial of degree \(\le D\) meets \(O_k((1+D)^kM^{k-1})\) boxes.

*Proof.* For \(k=1\) count the real roots, each in at most two intervals. For \(D=0\) the count is zero. Let \(a_{k,D}\) be the supremum of the count divided by \(M^{k-1}\). For each coordinate direction at most \(D\) slicing hyperplanes have identically zero restriction, since their distinct defining linear factors divide the polynomial. They contribute \(O_k(DM^{k-1})\) adjacent boxes. The other \(O_k(M)\) slices contribute at most \(a_{k-1,D}M^{k-2}\) faces each, with at most two incident boxes per face. This counts all boxes with a boundary zero. When \(k\ge2\), in any remaining box with an interior zero, the polynomial has constant strict sign on the connected boundary, so it attains an interior minimum or maximum. Fix a partial derivative which is a nonzero polynomial. Its zero set meets every such box. Thus \(a_{k,D}\le a_{k,D-1}+O_k(D+a_{k-1,D})\). Sum over degrees and induct on \(k\) to obtain \(a_{k,D}\ll_k(1+D)^k\). \(\square\)

[PROVED] Let \(N=2^t,\ e=N^{-3/8},\ 1/8<\eta<3/8,\ \lambda=N^{-3/8+\eta}\), with \(\eta\) fixed. Use the signed exact-word lifts \(X_t\) of (1) in \(02\_\mathrm{pair\_count}\). Set \(M=\lfloor(N\lambda e^2)^{1/3}\rfloor,\ L=\lambda/M,\ l=e/M,\ V=Ll^2\). Let \(G\) be Haar on \(\mathrm{SO}(4)\), and \(B_i\) the images of the \(M^3\) coordinate grid boxes of \([-b,b]^3\), \(b>0\) fixed, under
\[
 (u_1,u_2,u_3)\longmapsto \Psi(x,p)
 =\frac{(1-x^2-|p|^2,\,2x,\,2p)}{1+x^2+|p|^2},
 \qquad x=\lambda u_1,\quad p=e(u_2,u_3).
\]
For \(t\) sufficiently large,
\[
 \mathbb E\,|X_t\cap G B_i|^2
 \ll NV+N^{2+o(1)}V^2\ll N^{o(1)}. \tag{1}
\]

*Proof.* Each \(B_i\) has normalized area \(\asymp_b V\) on \(S^3\), by the Jacobian \(8(1+x^2+|p|^2)^{-3}\) of stereographic coordinates. Its chordal diameter is \(O_b(L)\). Write \(P_\perp\) for projection onto the last two coordinates. Within each \(B_i\),
\[
 |P_\perp q|\ll_b e,\qquad
 \operatorname{diam}P_\perp B_i\ll_b l+e\lambda L\ll_b l.
\]
Indeed \(P_\perp q=2p/(1+x^2+|p|^2)\) and the denominator varies by \(O_b(\lambda L+el)\).

For distinct sites of \(X_t\) at spherical distance \(r\le C_b L\), condition on the first inverse image \(q\) under \(G\) belonging to \(B_i\). Given \(q\), the other inverse image is \(q'=(\cos r)q+(\sin r)h\), where \(h\) is uniform on the unit sphere in \(q^\perp\), by invariance under its \(\mathrm{SO}(3)\) stabilizer. If \(q'\in B_i\),
\[
 |P_\perp h|\ll_b (l+er^2)/r\ll_b l/r
\]
since \(eL^2\le l\). The two nonzero singular values of \(P_\perp|_{q^\perp}\) are \(1,\sqrt{1-|P_\perp q|^2}\), from its two-dimensional Gram matrix \(I_2-(P_\perp q)(P_\perp q)^{\mathsf T}\). They exceed \(1/2\) for large \(t\). The area fraction of the resulting two spherical caps for \(h\) is \(O_b(\min(1,l^2/r^2))\). Pairs at distance \(>C_b L\) do not contribute when \(C_b\) is sufficiently large.

The pair count of \(02\_\mathrm{pair\_count}\) bounds pairs at spherical distance \(\le r\) by \(O(N+N^{2+o(1)}r^3)\), since chordal distance is at most spherical distance. Sum first over \(r\le l\) (including the diagonal), then over dyadic shells \(\rho\le r<2\rho,\ l\le\rho\le C_b L\). The second moment is at most
\[
 O_b(V)\left(N+N^{2+o(1)}l^3+
 \sum_{\rho}(N+N^{2+o(1)}\rho^3)l^2/\rho^2\right)
 \ll_b V(N+N^{2+o(1)}l^2L).
\]
Here \(NV\asymp1\) since \(N\lambda e^2=N^{\eta-1/8}\to\infty\). \(\square\)

[PROVED] In the same notation, let \(B\in\mathbb Z_{\ge1}\) and fix a transverse width constant \(C>0\). Let \(\Pi_0\) be the based coordinate plane of the first two axes. For a phase interval \(J\) of length \(\asymp\lambda\), put
\[
 U_J=\{q\in S^3:|P_{\Pi_0^\perp}q|\le Ce,\ \arg P_{\Pi_0}q\in J\},
 \quad A_J(G)=X_t\cap G U_J,\quad T_J(G)=|A_J(G)|.
\]
Let \(\mathcal D_J\) denote noninjectivity on \(A_J(G)\) of simple evaluation of \(\mathbb R[q]_{\le B}/((|q|^2-1)\cap\mathbb R[q]_{\le B})\). Uniformly in \(J\),
\[
 \mathbb E T_J\asymp N\lambda e^2\asymp M^3,\qquad
 \mathbb E\big[T_J\,1_{\mathcal D_J}\big]\ll B^{3/2}M^{5/2}N^{o(1)}. \tag{2}
\]
The latter bound is \(o(\mathbb E T_J)\) uniformly for \(1\le B\le N^\beta\) whenever \(\beta<(\eta-1/8)/9\).

*Proof.* Haar invariance under right multiplication by a rotation in \(\Pi_0\) permits centring \(J\) at phase zero. In this chart \(U_J\) contains the image of a fixed sufficiently small cube in the scaled \(u\) coordinates and lies in the image of \([-b,b]^3\) for fixed sufficiently large \(b\). This follows from the displayed formula for \(\Psi\) and its inverse \((x,p)=(q_2,q_3,q_4)/(1+q_1)\). Thus \(U_J\) has normalized area \(\asymp\lambda e^2\); integrate each of the \(72N\) indicators in \(T_J\).

On \(\mathcal D_J\), let \(F\) represent a nonzero section in the kernel. Then
\[
 (1+x^2+|p|^2)^B F(G\Psi(x,p))
\]
is a nonzero real polynomial of degree \(\le2B\) in \(u_1,u_2,u_3\). Indeed \(\Psi\) and its inverse are mutually inverse rational parametrizations on dense opens of the unit quadric, \(G\) acts invertibly on its coordinate ring, and the diagonal scaling is invertible. The polynomial vanishes at every inverse image of a point of \(A_J(G)\). By the grid bound at \(k=3,\ D=2B\) these points occur in only \(O(B^3M^2)\) grid boxes. Hence on \(\mathcal D_J\),
\[
 T_J^2\ll B^3M^2\sum_i |X_t\cap G B_i|^2.
\]
Integrate (1) and apply Cauchy–Schwarz to obtain (2). Since \(M\asymp N^{(\eta-1/8)/3}\), the ratio to \(\mathbb E T_J\) is \(O(N^{3\beta/2-(\eta-1/8)/6+o(1)})\). \(\square\)

[PROVED] Let \(Z_J\) be the doubled integral shell packet in a based plane \(\Pi\), and \(V_d=K[X]_{\le d}/((|X|^2-4n_t)\cap K[X]_{\le d})\) for \(K=\mathbb Q(\sqrt2)\). For fixed \(d,m\ge1\) define
\[
 \mathcal P_{\eta,d,m}(t,\Pi)=
 \left\{J:\operatorname{affrank}_K Z_J=4,\ 
 \ker\left(V_d\to\bigoplus_{z\in Z_J}\mathcal O_{Q,z}/\mathfrak m_z^m\right)=0\right\}.
\]
For \(1/8<\eta<3/8\), every partition of the based phase circle into intervals of lengths \(\asymp\lambda\) satisfies
\[
 \sup_{\Pi}\sum_{J\in\mathcal P_{\eta,d,m}(t,\Pi)}|Z_J|
 \gg N^{1/4}. \tag{3}
\]

*Proof.* Apply (2) with \(B=d\) to each interval and the same random \(G\). On \(\mathcal D_J^c\) every point of \(A_J(G)\) is the normalized first embedding of a unique doubled integral numerator in \(Z_J\) for \(\Pi=G\Pi_0\), by \(02\_\mathrm{pair\_count}\). The embedding \(K\subset\mathbb R\) and the substitution \(X=2\sqrt{n_t^+}\,q\) send nonzero sections to nonzero real sections by monic division in one coordinate. A kernel element would vanish at these points, contradicting injective simple evaluation. An affine linear relation would give the same contradiction. Thus \(J\in\mathcal P_{\eta,d,m}(t,G\Pi_0)\), and \(|Z_J|\ge T_J\). Taking expectations and summing gives
\[
 \mathbb E_G\sum_{J\in\mathcal P_{\eta,d,m}(t,G\Pi_0)} |Z_J|
 \ge\sum_J\mathbb E[T_J1_{\mathcal D_J^c}]
 \gg \lambda^{-1}N\lambda e^2=N^{1/4}.
 \qquad\square
\]
