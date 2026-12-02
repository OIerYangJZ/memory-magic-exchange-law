[PROVED] \(F=\mathbb Q(\sqrt2),\ \mathfrak o=\mathbb Z[\sqrt2],\
u=2w\in\mathfrak o^4,\ u\cdot u=4n,\ P=|\mathrm N n|\le 4J^{5/2+\rho},\
R_i=2\sqrt{\sigma_i(n)}\asymp P^{1/4}\).
For every real affine two-plane \(T\),
\[
 \#\{u:\sigma_1u\in T\}\le J^{o(1)}.                                      \tag{1}
\]

*Proof.* Three distinct points on the sphere span a plane. Choose one \(u_0\)
and two independent differences \(d_1,d_2\). For \(u=u_0+x d_1+y d_2\)
choose a nonzero coordinate minor \(\Delta\) of \((d_1,d_2)\).
Then \(X=\Delta x,Y=\Delta y\in\mathfrak o\). Multiplying the sphere
equation by \(\Delta^2\) gives
\[
 aX^2+2bXY+cY^2+2eX+2fY=0,\quad D=ac-b^2,\quad \sigma_i(D)>0
\]
at both places. All coefficient conjugates are \(J^{O(1)}\).
For \(U=aX+bY+e,\ V=DY+af-be\),
\[
 V^2+DU^2=M=(af-be)^2+De^2,\qquad |\mathrm N M|\le J^{O(1)} .
\]
If \(M=0\) there is at most one solution. Otherwise \(V+U\sqrt{-D}\)
is integral of relative norm \(M\). For \(\mathfrak p^k\Vert(M)\)
there are at most \(k+1\) ideal factors above \(\mathfrak p\) of that
relative norm, by the split, inert and ramified factorizations.
Their product over \(\mathfrak p\) is \(J^{o(1)}\), since
\(k+1\le(\mathrm N\mathfrak p)^{\epsilon k}\) for sufficiently large
\(\mathrm N\mathfrak p\), with a bounded multiplier per remaining prime.
The ratio of two generators of the same ideal with the same relative norm is an integral unit
with all four conjugates of modulus one. Its minimal polynomial has degree
at most four and bounded integral coefficients, giving \(O(1)\) ratios.
The map \((X,Y)\mapsto(U,V)\) is injective. \(\square\)

[PROVED] \(r=J^{-1},\quad 0<\rho\le1/86,\quad 8\rho\le\lambda\le1/8,\quad
B=cJ^{-1+\lambda}\ (c>0\ \text{fixed})\).
Let \(q=\sigma_1u/R_1,\ \pi(q)=qk\bar q,\ k^2=-1\), and use the shell
of (1) restricted to the mixed numerators of \(01\)-kernel.
Over \(|\pi(q)-x|\le3r\), partition the phase into packets \(I\) of
length \(\asymp B\). For each \(I\) take at most \(C\) subsets \(E\)
of its points, each in an affine hyperplane. Then
\[
 \sup_{x\in S^2}\ \sum_I\sum_{E\ {\rm in}\ I}|E|
 \ \ll_{c,C}\ J^{\,1-\rho/8+o(1)}.                                      \tag{2}
\]

*Proof.* Write \(\mathcal F\) for the equal fine phase cells of width
\(\asymp r\), \(a_f\) for the true mixed occupancy at \(x\), and use
\(\sum_{f\in\mathcal F}a_f^4\le J^{1+4\rho+o(1)}\) of \(01\)-kernel.
Sets with \(|E|\le J^{\lambda-\rho/8}\) cost \(O(J^{1-\rho/8})\).
For the rest, (1) gives affine dimension three. Layer
\(|E|=J^{\lambda+z+o(1)}\) dyadically, \(z\ge-\rho/8-o(1)\).
Let \(n_0\in\mathfrak o^4\) be a primitive normal to its affine span,
\(h=|\sigma_1 n_0|\,|\sigma_2 n_0|=J^y\).
The Hodge dual of the integral threefold wedge of spanning differences is an integral multiple of the
primitive normal, giving \(1\le h\ll(R_1R_2)^3\). Here \(\mathfrak o\) is Euclidean for the absolute norm
by rounding both rational coordinates.
Write \(s\) for the first section radius divided by \(R_1\), and
\(\gamma=-\log_J\max(s,r)\).

Put \(x=gk\bar g,\ |g|=1,\ \Pi=g\,{\rm span}_{\mathbb R}(1,k)\).
Then \(|P_{\Pi^\perp}q|=|\pi(q)-x|/2\). The part of the unit core circle
in \(I\) lies within \(O(B^2)\) of its tangent at the midpoint, and
\(B^2\ll r\). All first differences of points in \(E\) therefore have
length \(O(R_1B)\) and transverse width \(O(R_1r)\) from one line.
Their twofold wedges are \(O(R_1^2Br)\). From a fixed \(u_0\in E\)
the component of a difference \(d\) along the section radius at \(u_0\)
is \(-|d|^2/(2R_1s)\). Expanding a triple determinant along that
direction gives, for the maximal absolute triple volume,
\[
 V_3\ll R_1^3\min(Br^2,B^3r/s).
\]
Let \(p\) be the orthogonal projection to \(n_0^\perp\) at both places.
The Minkowski lattice \(p\mathfrak o^4\) has covolume \(\asymp h^{-1}\)
since the primitive column extends to a basis and the covolume of
\(\mathfrak o n_0\) is \(\sqrt8\,h\). Transform the projected forms
by taking the three pairings with a maximal first triple and multiplying
the conjugate coordinates by \(R_2\). The new covolume is
\(\asymp V_3R_2^3/h\). A cube of volume greater than this covolume
contains two points identical modulo the lattice by integration on a
fundamental domain. Their difference gives a nonzero projected form of
transformed length \(\ll(V_3R_2^3/h)^{1/6}\).
Every first difference from \(u_0\) has its three coefficients in the
maximal triple bounded by one, by Cramer's rule. The pairing of the
projected form with a difference belongs to \(\mathfrak o\), by lifting
the form to \(\mathfrak o^4\). Two intervals of lengths \(U_1,U_2\)
across the embeddings contain at most \(1+U_1U_2\) integral values,
by the absolute norm of differences. Thus the number of pairing levels
is \(O(1+(V_3R_2^3/h)^{1/3})\). Each level costs \(J^{o(1)}\) by (1).
Consequently
\[
 |E|\le J^{o(1)}\left(1+
 \big[P^{3/2}h^{-1}\min(Br^2,B^3r/s)\big]^{1/3}\right).
\]
Put \(A=1-2\lambda,\ G=\min(\gamma,A),\ C_0=1/4-3\rho/2\).
The \(Br^2\) bound gives \(y\le A-C_0-3z+o(1)\). For \(s\ge r\)
the second bound gives \(y\le\gamma-C_0-3z+o(1)\). For \(s<r\),
\(\gamma=1>A\). Hence
\[
 0\le y\le G-C_0-3z+o(1),\qquad
 \gamma\ge C_0-3\rho/8-o(1)>0.                                        \tag{3}
\]

Let \(\nu\) be the oriented first unit normal, with
\(\nu\cdot q=b_0=\sqrt{1-s^2}\ge0\) on the section. Then
\(|q-\nu|\le\sqrt2\,s\), so \(|P_{\Pi^\perp}\nu|\ll J^{-\gamma}\).
For \(\alpha=|P_\Pi\nu|=1-o(1)\) and the phase \(\theta_\nu\)
of \(P_\Pi\nu\), the phases of \(E\) lie in
\[
 I\cap\{\theta:|\alpha\cos(\theta-\theta_\nu)-b_0|
                   \ll r J^{-\gamma}\}.                                \tag{4}
\]
Indeed \(q=(1-|v|^2)^{1/2}g\exp(k\theta)+v,\ v\in\Pi^\perp,\ |v|\ll r\).
Cutting (4) at the cosine extrema gives \(O(1)\) intervals.
If all have length \(\le BJ^{-2\rho}\), at most \(O(J^{\lambda-2\rho})\)
fine cells meet them. Taken over all packets these sets use
\(O(J^{1-2\rho})\) cells, each counted \(O_C(1)\) times because \(r\ll B\).
Their mass, by Hölder, is
\[
 \ll_C (J^{1-2\rho})^{3/4}(J^{1+4\rho+o(1)})^{1/4}
 \le J^{1-\rho/2+o(1)}.                                                 \tag{5}
\]
Otherwise the mean value theorem on a monotone interval of length
\(>BJ^{-2\rho}\) gives a phase with
\(|\sin(\theta-\theta_\nu)|\ll rJ^{-\gamma+2\rho}/B\).
For a fixed unoriented normal and a dyadic layer of
\(\max(s,r)\), all such packets meet \(O(1)\) intervals about its signed
phases of length \(O(B+rJ^{-\gamma+2\rho}/B)\). Their number per normal
is \(\ll J^{A-G+2\rho+o(1)}\), including all offsets.

In each dyadic \(h,\max(s,r)\) layer, multiply primitive normals by units
to balance their two lengths within a fixed ratio. They lie in a body
\[
 |P_\Pi v|\ll\sqrt h,\qquad |P_{\Pi^\perp}v|\ll\sqrt h J^{-\gamma},
 \qquad |v'|\ll\sqrt h .
\]
Right multiplication by \(k\) preserves the body (using Euclidean balls),
the lattice \(\mathfrak o^4\), and \(\Pi\). Its square is \(-1\),
so the \(F\)-span of the body's lattice points has dimension \(0,2,4\).
In rank \(j>0\), take \(j\) independent body vectors and their
\(\sqrt2\)-multiples. A parallelepiped of their sublattice lies in a
constant dilate of the body. Translates at points of one coset have
disjoint interiors and lie in another fixed dilate. Summing over the
cosets bounds the count by the sectional volume divided by the full
sectional covolume up to a constant.
In rank four this is \(O(J^{[4y-2\gamma]_++o(1)})\),
\([a]_+=\max(0,a)\).
In rank two, for the saturated lattice in the span \(V_0\) let
\(J^X=|v_1\wedge v_2|\,|v_1'\wedge v_2'|\) for an \(\mathfrak o\)-basis.
Its covolume is \(8J^X\) by taking the basis and its \(\sqrt2\)-multiples.
The sectional volume is \(O(h^2)\), giving \(O(J^{[2y-X]_++o(1)})\).

In rank two, \(V_0\otimes_{\sigma_1}\mathbb R=n_0{\rm span}_{\mathbb R}(1,k)\).
The vector \(v=\pm{\rm Im}(v_2\bar v_1)\in\mathfrak o^3\) has
\(|v||v'|=J^X\) and, with one sign, \(v/|v|=\pi(\nu)\).
Thus on \(\mathcal U_t\) the badly approximable centre inequality gives
\[
 J^{-1/2-\rho}<D_x(r)
 \le J^X(r+|\pi(\nu)-x|)\ll J^{X-\gamma}.
\]
For arbitrary \(x\), take instead the saturated basis \(n_0,v_2\),
possible by primitivity. Each difference \(d\) of points of \(E\) has
\(n_0\cdot d=0\). Then \(v_2\cdot d=(p v_2)\cdot d\in\mathfrak o\),
and \(|pv_2|\,|(pv_2)'|=J^X/h\). The two widths of these pairings
have product \(O(R_1R_2 B J^X/h)\). Fixing the pairing restricts \(E\)
to an affine two-plane. By (1) and norm spacing,
\[
 J^{\lambda+z+o(1)}
 \le J^{o(1)}(1+J^{1/4+\rho/2+\lambda+X-y}),\qquad
 2y-X\le G+2\rho-4z+o(1)                                               \tag{6}
\]
by (3) and \(\lambda+z>0\).

The long-interval mass exponent per layer is at most
\(A-G+2\rho+\lambda+z+o(1)\) plus the positive part of the rank
exponent. For rank two its nontruncated branch by (6) is
\[
 1-\lambda+4\rho-3z\le1-\rho/8+o(1).
\]
For rank four, \(4y-2\gamma\le2G-4C_0-12z+o(1)\), so this branch is at most
\[
 2A+\lambda+2\rho-4C_0-11z+o(1)
 =1-3\lambda+8\rho-11z+o(1)\le1-\rho/8+o(1).
\]
For the zero branch, (3) bounds the exponent by
\(1-\lambda+2\rho-C_0-2z+o(1)\le1-\rho/8+o(1)\).
Rank zero is empty. The \(O((1+\log J)^3)\) dyadic layers, (5), and
the small sets prove (2). \(\square\)
