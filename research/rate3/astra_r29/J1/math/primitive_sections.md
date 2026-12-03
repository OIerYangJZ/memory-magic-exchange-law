[PROVED] Use \(A,K,B,N,m,\pi,\Lambda=\Lambda_a(\mathfrak q)\) of \(\texttt{plucker}\) (1)–(2), with \(\mathfrak q\) odd, \(Q=\mathrm N\mathfrak q=N^\theta\le N^{O(1)}\), and \(z_a\) of norm \(m\). For \(x\in S^2\), fixed \(C>0\), let
\[
 P=\{z\in\Lambda:\ z\cdot z=m,\ |\pi(z)-x|\le C N^{-c}\},\quad
 (c,q,s)\in\left\{
 \left(\frac25,\frac{679}{2400},\frac{1721}{4800}\right),
 \left(\frac38,\frac{131}{480},\frac{409}{960}\right)\right\},
 \quad s=\frac{3-5c-q}{2}.
\]
Uniformly in \(x,z_a,\mathfrak q\), for fixed \(\eta>0\), \(\epsilon=\min(\eta/4,1/200)\),
\[
 \theta\ge s\ \Longrightarrow\ |P|\ll N^{q+o(1)},\qquad
 \theta\ge s+\eta\ \Longrightarrow\ |P|\ll N^{q-\epsilon+o(1)}.       \tag{1}
\]

*Proof.* Let \(e=N^{-c}\), \(R_\sigma=\sqrt{m^\sigma}\), \(b=c/2\). The Hopf core is the unit circle in \(\Pi=\{u:xu=u\mathbf k\}\); right multiplication by \(\mathbf k\) preserves this plane. For a primitive \(n\in A^4\), put
\[
 V=Kn+K(n\mathbf k),\quad h=|n^+||n^-|,\quad
 \mathfrak a=n\cdot\Lambda=(n\mathbf k)\cdot\Lambda,\qquad
 N^Y=\frac{hQ}{\mathrm N\mathfrak a}.
\]
For \(h\le N^{O(1)}\) choose a unit multiple balancing the two lengths. For every \(z\in P\),
\[
 T_z=(n\cdot z)^2+((n\mathbf k)\cdot z)^2\in\mathfrak a^2,\qquad
 T_z^+=|n^+|^2m^+\,|P_{V^+}(z^+/R_+)|^2 .
\]
The squared projection in this formula is constant on the core: orthogonal projection to \(V^+\) commutes with right multiplication by \(\exp(\mathbf k t)\). It varies by \(O_C(e)\) on the tube by Lipschitz continuity on the unit sphere and the Hopf distance identity. The conjugate range is in \([0,|n^-|^2 m^-]\). Each distinct integral difference in \(\mathfrak a^2\) has absolute norm at least \((\mathrm N\mathfrak a)^2\). At any \(T_z\) there are \(N^{o(1)}\) possible pairs of coefficients, by the binary norm divisor argument of \(\texttt{models}\) (2), including \(T_z=0\). Each pair defines an affine two-plane, so E5 gives
\[
 |P|\ll N^{o(1)}(1+N^{1-c}h^2/(\mathrm N\mathfrak a)^2)
     =N^{o(1)}(1+N^{1-c+2Y-2\theta}).                               \tag{2}
\]

Partition the core into \(O(N^b)\) arcs of length \(N^{-b}\). Shell differences from a point \(z_0\) in any one packet have first-place widths \(O_C(R_+N^{-b},R_+N^{-c},R_+N^{-c},R_+N^{-c})\), the first along the core tangent and the radial width from \(2b=c\). All conjugate widths are \(O(R_-)\). Consider either the packet in ambient dimension \(k=4\), or its intersection with an affine \(K\)-hyperplane \(z_0+U\) in dimension \(k=3\). In either case require that the differences of the selected shell points span the direction \(U\) of dimension \(k\), and put \(M=\Lambda\cap U\). Smaller affine ranks in a hyperplane cost \(N^{o(1)}\) by E5. In dimension three let \(n\) be a primitive normal of \(U\); its balanced lengths are polynomially bounded by three independent integral differences and their wedge. Let \(C_K\) have as columns a basis of \(M\) over \(A\); let \(C_\sigma\) represent those columns in orthonormal coordinates on \(U^\sigma\). Set
\[
 Y_4=\theta,\qquad Y_3=Y,\qquad |\det C_+|\,|\det C_-|=N^{Y_k}.
\]
These equalities follow from the index computation in \(\texttt{plucker}\) (3), including its exact covolume before taking the lower bound. Orthogonal projection of the enclosing ellipsoids onto \(U^\sigma\) gives widths along their principal axes bounded in decreasing order by the original widths, by the variational characterization of singular values.

The integral polynomial in \(k\) variables
\[
 F(y)=(z_0+C_Ky)\cdot(z_0+C_Ky)-m
\]
has coefficient content \((g)\) with \(g\mid2\). Indeed at primes of \(A\) outside the contractions of the prime divisors of \(\mathfrak q\), the quotient \(A^4/\Lambda\simeq B/\mathfrak q\) localizes to zero. The lattice \(M\) is saturated locally in \(U\), and its \(k\)-dimensional reduction in the nondegenerate four-dimensional dot pairing cannot be totally orthogonal. The coefficients generate an ideal containing all entries of \(2 C_K^{\mathsf T}C_K\), giving the bound there. At a contraction \(\mathfrak p\), necessarily odd, \(E=A_{\mathfrak p}z_a+A_{\mathfrak p}(z_a\mathbf k)\) lies in \(\Lambda_{\mathfrak p}\) and has Gram matrix \(m I_2\), unimodular. Here \(d_{a,z_0}\bar d_{a,z_0}\in\mathfrak p A_{\mathfrak p}\) since \(d_{a,z_0}\in\mathfrak q\) and a prime over \(\mathfrak p\) divides \(\mathfrak q\). The orthogonal projection \(p_E\) onto \(E\) is integral locally, and
\[
 m\, p_E(z_0)\cdot p_E(z_0)=m^2-d_{a,z_0}\bar d_{a,z_0}.
\]
Thus \(p_E(z_0)\) has nonzero norm modulo \(\mathfrak p\). Choose an \(E\)-primitive \(u\in U_{K_{\mathfrak p}}\cap E\), possible since this intersection has rank at least one, and hence \(u\in M_{\mathfrak p}\). In the residue plane, either \(u\cdot u\ne0\) or \(u\cdot p_E(z_0)\ne0\), since the perpendicular line to a nonisotropic vector is nondegenerate. The quadratic and linear coefficients of \(F(tu)\), using \(M_{\mathfrak p}\)-coordinates for \(u\), cannot both vanish modulo \(\mathfrak p\). This proves the content bound.

For fixed \(D\ge2\) write \(P_D=A[y]_{\le D}\), \(F_0=F/g\). A basis \(\mathcal B\) of \(P_D/(F_0 P_{D-2})\) lifts to \(P_D\) since the quotient is free over the Euclidean ring \(A\): if \(\varpi U_0=F_0W_0\), reduction modulo \(\varpi\) gives \(\varpi\mid W_0\). Adjoining the \(F_0y^\gamma,\ |\gamma|\le D-2\), gives a unimodular basis. At each embedding, in the orthonormal principal axes based at \(z_0^\sigma\), use \(X=C_\sigma y\); the equation \(F_X\) has quadratic part \(\sum X_i^2\). The monomials \(\mathcal A_D=\{X^\alpha:|\alpha|\le D,\ \alpha_1\le1\}\) with the \(F_X X^\gamma\) give determinant of absolute value one in the ordinary monomial basis by monic division in \(X_1\). Put
\[
 E_d=\binom{d+k}{k+1},\qquad L_D=E_D-E_{D-2},\qquad
 I_D=\#\{\alpha:|\alpha|\le D,\ \alpha_1=1\},\qquad H=\binom{D-2+k}{k}.
\]
The sums of the exponents of \(X_i\) in \(\mathcal A_D\) are \(I_D\) for \(i=1\) and \(L_D\) for \(i>1\); the latter follows by subtracting the monomials \(X_1^2X^\gamma\). Thus \(I_D/L_D=O_k(1/D)\). Substitution \(y=C_\sigma^{-1}X\) on degree \(\le d\) has determinant \((\det C_\sigma)^{-E_d}\), by diagonal matrices and elementary shears. On the equation summand its determinant in the indicated bases is \((g^\sigma)^{-H}(\det C_\sigma)^{-E_{D-2}}\). Consequently every full-size evaluation minor on the same set of rows at both places satisfies
\[
 |\mathrm N\det\operatorname{ev}\mathcal B|
 =|\mathrm Ng|^H N^{-Y_k L_D}\,
  |\det\operatorname{ev}_+\mathcal A_D|\,|\det\operatorname{ev}_-\mathcal A_D|
 \ll_{C,D} N^{((k-1)(1/2-c)-Y_k)L_D+(1/2-b)I_D}.                  \tag{3}
\]
The last bound uses \(R_+R_-\asymp N^{1/2}\), with the longest projected axis numbered \(1\). Whenever \(Y_k>(k-1)(1/2-c)\) by a fixed margin, a fixed sufficiently large \(D\) forces all the minors to vanish by integrality. A nonzero degree-\(\le D\) class modulo \(F\) then vanishes on the selected shell points, also when fewer than \(\#\mathcal B\) rows occur.

For the resulting counts take the dual \(A\)-valued forms of \(M\) scaled along the projected principal axes at both places, as in \(\texttt{plucker}\) (4). The covolume is \(O_C(N^{T_k})\), \(T_k=k/2-b-(k-1)c-Y_k\). The successive-minima construction there gives \(k\) independent integral-valued forms on the differences, of both-place size \(O(N^{t_i/2})\) in decreasing order, \(t_i\ge0\), \(\sum t_i\le T_k+O_C(1/\log N)\), whenever the selected set has full affine rank \(k\).

These integral coordinates and their inverse affine maps have polynomial height after clearing denominators. Indeed project \(U\) to \(k\) independent coordinate axes. The image of \(M\) contains \(k\) independent difference columns of polynomial height, so its index in \(A^k\) is polynomial by their determinant norm. A triangular basis for this image has polynomial height: balance each diagonal generator by a unit, the product of their absolute norms being the index, then reduce each off-diagonal coordinate modulo its row's diagonal entry by coefficient rounding in \(A\). The inverse coordinate projection on \(U\) has polynomial height by Cramer's rule on the chosen differences. This gives a bounded-height basis in the original coordinates. The dual rows have polynomial physical sizes since all projected semiaxes are between \(N^{-O(1)}\) and \(N^{O(1)}\), and their integral pairings with the bounded-height basis have polynomial sizes at both places. Inverting its Gram matrix gives dual coefficients of polynomial height. The same determinant and norm argument bounds all inverse denominators. In these coordinates one can choose the degree-\(\le D\) cut of (3) with coefficients of polynomial height: omit the square of a coordinate with nonzero quadratic coefficient to obtain a monomial quotient basis over \(K\), then use cofactors of independent evaluation rows and columns. Section quadrics in full affine rank are nonsingular with positive definite quadratic part at both places (at either place a zero-radius section is a singleton).

In dimension four the component estimates in checked S4al, \(\mathrm{packets}\) (2), applied to this cut cost \(N^{[T_4]_+/4+o(1)}\) outside at most \(D\) affine hyperplanes, where \([u]_+=\max(0,u)\). More explicitly, their coordinate parameters \(u=t_2,\ v=t_3,\ s_0=t_4\) satisfy \(2u+v+s_0\le T_4+o(1)\); their corrected divisor decomposition applies to components meeting the affine chart. Plane fibres still cost \(N^{o(1)}\) by E5 under the inverse change. The quartic-component bound \((u+s_0)/2\), and the curve and higher-degree component inequalities of that proof, are at most \((2u+v+s_0)/4\). For any exceptional hyperplane with affine rank three, its direction is spanned over \(K\) by three differences; use (3) with \(k=3\). A proper cut on this ellipsoid leaves curves of bounded total degree. Adjoin a fourth coordinate fixed to zero and its square to the ellipsoid equation; checked F3, \(\mathrm{02\_packets}\) (2), bounds these curves by \(N^{t_2/4+o(1)}\le N^{[T_3]_+/8+o(1)}\). This also applies directly when the packet starts in affine rank three. Smaller ranks cost \(N^{o(1)}\).

Suppose first \(\theta\ge s+\eta\) and \(|P|\ge N^{q-\epsilon}\). By (2) every rank-three direction used above has
\[
 Y_3\ge \theta+(q-\epsilon-1+c)/2-o(1)
     \ge 1-2c+\eta-\epsilon/2-o(1).
\]
Also \(Y_4\ge s>3/2-3c\) at both pairs. Both margins in (3) are fixed. For \(\theta\ge s\), the alternative supposition \(|P|\ge N^{q+\zeta}\), fixed \(\zeta>0\), gives instead \(Y_3\ge1-2c+\zeta/2-o(1)\), with the same four-dimensional margin. Summing over the arcs in either case bounds the exponent by
\[
 b+\max\left\{0,\ \frac{[2-7c/2-s]_+}{4},\
                       \frac{[3/2-5c/2-(1-2c)]_+}{8}\right\}+o(1)
 =\begin{cases}4999/19200+o(1)& c=2/5,\\ 971/3840+o(1)& c=3/8.\end{cases}
\]
Both upper bounds are smaller than \(q-1/200\). This contradicts the corresponding supposition. Let \(\zeta\downarrow0\) in the second case to obtain (1). \(\square\)

[PROVED] For \(j=1,7\), fix \((c_j,q_j,s^\dagger_j)\) equal to the corresponding triple of (1). In the notation of \(\texttt{plucker}\) (5)–(6), uniformly in the endpoint sets,
\[
 \begin{aligned}
 \#\{Y\in\mathcal Y_{j,t}(\kappa):Q_{[7]}\ge N^{s^\dagger_j}\}
    &\ll N^{251/96+o(1)},\\
 \#\{Y\in\mathcal Y_{j,t}(\kappa):\exists I,\ |I|=3,\ Q_I\ge N^{s^\dagger_j+\eta}\}
    &\ll N^{251/96+o(1)}+N^{-\min(\eta/4,1/200)+o(1)}M_t .
 \end{aligned}                                                        \tag{4}
\]

*Proof.* Two slots in the indicated set give \(N^{2-2c_j+o(1)}\) choices at their prescribed proximity, by the integral defect count of \(\texttt{mixed\_minors}\) (2). Their nonzero determinant admits \(N^{o(1)}\) ideal divisors. For the seven-slot set each of the other five slots belongs to the cap in (1) for one of those ideals and the first fixed anchor. Use \(2-2c_j+5q_j=251/96\) and bounded parent multiplicity. For a marked triple use the bins of \(\texttt{plucker}\) (6). Those of mass \(m_B\le N^{q_j}\) contribute at most \(N^{5q_j}\sum_B m_B^2\ll N^{251/96+o(1)}\). In each larger bin choose six slots, including the first two marked slots, then bound the third by (1) after summing the \(N^{o(1)}\) divisors. Since \(m_B^6N^{q_j-\epsilon}\le m_B^7N^{-\epsilon}\), summation gives (4). \(\square\)
