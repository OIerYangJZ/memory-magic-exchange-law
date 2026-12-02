[PROVED] With \(K_t,r,L,J\) as in \(\mathrm{period.md}\), set
\[
 u=\lfloor(\log_2 J)/12\rfloor,\qquad M=2^u,\qquad
 \Xi=D_u/\{\pm1\},\qquad m=|\Xi|.
\]
Choose one representative per line. For \(y\in\Xi\) let \(T_y\) average about the axis \(y\), with Haar mass one. Then
\[
 m=3(2M-1),\qquad
 \min_{y\ne y'\in\Xi}|y\times y'|\gg M^{-1},\qquad
 \max_{y\in\Xi}\|T_y K_t\|_\infty
 \ll J^{o(1)}(1+NM L^2r^2).                                      \tag{1}
\]
Indeed the given S2 parity ball has mass \(2M-1\), with 24 rotations per unit of mass and four rotations per state. The right Clifford action pairs \(y\) with \(-y\). For the state coordinates \(y=X/(\sqrt2)^u\), both embedding lengths of \(X\in\mathbb Z[\sqrt2]^3\) are \(\sqrt M\). At either sign a nonzero coordinate of \(X\pm X'\) therefore has first absolute value \(\ge(2\sqrt M)^{-1}\) by its integral norm. This bounds both chords below by \(1/(2M)\) and hence gives the sine bound.

Take a fixed parity-ball numerator \(g\) mapping \(z\) to \(y\), of reduced norm \(n_u\) with \(|N_{F/\mathbb Q}n_u|=M\). Rotating both caps by \(R_g^{-1}\) in the proof of (1) of \(\mathrm{period.md}\) replaces each numerator \(v\) by \(\bar g v\) and the averaging axis by \(z\). Multiplication by \(\bar g\) is injective. In each odd term of ideal norm \(B\le4L^2\), the new reduced norm has absolute field norm \(MNB\). The same latitude spacing, two binary relative-norm counts and arc fraction give \(J^{o(1)}(1+MNBr^2)\) for this term. The normalized sum of the primitive coefficients, including the identity, is \(1+p^2/b=O(1)\). \(\square\)

[PROVED] Put \(\mu=q_t b m_{2r}\), \(V=K_t-\mu\), \(q_t=2N-1\), and let \(\|\cdot\|_2\) use probability area. In the given S2 normalization,
\[
 \|V\|_2\ll(1+t)\sqrt N\,r,\qquad \int V=0.                         \tag{2}
\]
Indeed convolution with the radius-\(2r\) cap indicator has \(L^2\) norm at most \(m_{2r}\) by averaging rotations or by the integral kernel bound on its row and column integrals. The nonconstant dyadic operator has norm at most \((1+t)\sqrt N\) by the supplied S2 spectral interval and \(|U_t|\le1+t\). Moreover
\[
 \|A^2 B_{z,r}\|_2^2=\langle B_{z,r},A^4 B_{z,r}\rangle\ll b^2 m_r.
\]
In fact the tree expansion of \(A^4\) in \(\mathrm{quartets.md}\) (2) has total primitive coefficient \(O(b^2+p^4+p^3 L)=O(b^2)\). In each term an overlap at \(z\) requires \(|R_wz-z|\le2r\). The integral commutator bound there forces \(R_wz=z\) since \(rL^2=o(1)\). The relative-norm count for a product of at most four primes gives \(O(1)\) such numerators. Division by \(b m_r\) proves (2), and preservation of constants gives the mean. \(\square\)

[PROVED] For \(j\ge0\) let \(\mathcal L_j\subset\mathcal H_j(S^2)\) be the span of \(P_j(y\cdot\,\cdot)\) for \(y\in\Xi\), and set
\[
 \mathcal Q=\bigoplus_{j\ge0}\operatorname{proj}_{\mathcal L_j},\qquad h=\lfloor J^{3/8}\rfloor .
\]
Then
\[
 \begin{split}
 \dim(\mathcal L_j\cap \mathcal H_j^C)&=\#(C\backslash\Xi)\asymp J^{1/12}
                  &&(j>h,\ 2\mid j),\\
 \|\mathcal Q K_t\|_\infty
 &\le J^{\max(5/6+3d/2,\ 7/8+d/2)+o(1)}
 \le J^{59/60+o(1)}.                                                \tag{3}
 \end{split}
\]
The \(L^\infty\) representative in (3) is continuous.

*Proof.* Write \(V_j=\Pi_j V\) for degree projections in this proof. In even degree, the Gram matrix of the normalized zonal vectors is
\[
 G_j(y,y')=P_j(y\cdot y'),\quad G_j=I+E_j,\qquad
 \|E_j\|_{\rm op}\ll m M/\sqrt j
\]
by (1), the Legendre integral bound in \(\mathrm{quartets.md}\) (1), and the maximum row sum. For \(j>h\) this is \(O(J^{-1/48})\) for \(E_j\). The independent vectors are permuted by \(C\) on the lines, proving the rank formula. All odd \(V_j\) vanish since \(K_t\) is even by the antipodal symmetry of the Clifford orbit of \(z\).

For \(j>h\) write \(\mathbf p_j(x)=(P_j(x\cdot y))_{y\in\Xi}\) and \(\mathbf v_j=(V_j(y))_{y\in\Xi}\). Reproduction gives
\[
 (\mathcal Q V_j)(x)=\mathbf p_j(x)^{\mathsf T}G_j^{-1}\mathbf v_j,\qquad
 G_j^{-1}=I-E_j+E_j^2-E_j^3 G_j^{-1}.
\]
There are at most \(m^{k+1}\) terms in \(\mathbf p_j(x)^{\mathsf T} E_j^k\mathbf v_j\) for \(0\le k\le2\). Each is of the form
\[
 P_j(x\cdot y_0)
 \prod_{i=1}^k P_j(y_{i-1}\cdot y_i)\ V_j(y_k),\qquad y_{i-1}\ne y_i .
\]
Summed over all \(j\), it is a rotation of \(T_{y_k}V\) followed by \(k\) spherical averages of mass one. Indeed the rotation transports the axis \(y_k\) to \(y_0\), and averaging a harmonic on the circle \(\{\xi:\xi\cdot x=s\}\) multiplies it by \(P_j(s)\), by zonal averaging about \(x\). These identities hold in \(L^2\), and the indicated averages of the continuous function \(V\) are continuous. Summed over \(j\le h\), the same operators applied to \(\Pi_{\le h}V\) have norm at most \((h+1)\|V\|_2\) in supremum norm, by the addition formula and Cauchy–Schwarz. The entire low-degree orthogonal projection \(\mathcal Q\Pi_{\le h}V\) satisfies the same bound.

For the remaining term use \(\|\mathbf p_j(x)\|\le\sqrt m\), \(\|\mathbf v_j\|\le\sqrt{m(2j+1)}\|V_j\|_2\). Its sum for \(j>h\) converges absolutely and uniformly with bound
\[
 \ll m(mM)^3\sum_{j>h} j^{-1}\|V_j\|_2
 \ll m(mM)^3 h^{-1/2}\|V\|_2 .
\]
Since \(\mathcal Q1=1\), (1) and (2) now give
\[
 \|\mathcal QK_t\|_\infty\ll
 \mu +m^3\big(\mu+\max_y\|T_y K_t\|_\infty+(h+1)\|V\|_2\big)
 +m(mM)^3h^{-1/2}\|V\|_2.
\]
The three exponents from \(m^3 NM L^2r^2,\ m^3 h\sqrt N r,\ m(mM)^3 h^{-1/2}\sqrt N r\) are \(5/6+3d/2,\ 7/8+d/2,\ 31/48+d/2\), respectively. The mean satisfies \(\mu\ll J^{1/2+3d/2}\). This proves (3). \(\square\)

[PROVED] With \(\mathcal U_t=\{x\in\mathcal R:D_x(r)>J^{-1/2-3d/2}\}\),
\[
 \mathrm{S2}(d)\quad\Longleftrightarrow\quad
 \sup_{x\in\mathcal U_t}[(I-\mathcal Q)K_t(x)]_+\le J^{1+o(1)}.
\]
Indeed (3) is \(o(J)\), and on \(\mathcal R\) the checked S2 identity is \(K_t=\mu+c_x\sqrt N\,a_t\) with \(c_x\asymp1\). The given amplified C1 estimate bounds \(K_t\) by \(J^{1+o(1)}\) on \(\mathcal R\setminus\mathcal U_t\). \(\square\)
