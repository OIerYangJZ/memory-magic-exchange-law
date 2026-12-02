[PROVED] Use the S2 order \(\mathcal O\), the two real embeddings \(\sigma_1,\sigma_2\), and the probability-area normalization of \(\mathrm{period.md}\). For \(j>0,\ x\in S^2,\ v\in\mathbb H\), define the polynomial
\[
 H_{j,x}(v)=\mathcal Y_{j,x}(v k\bar v),\qquad
 \mathcal Y_{j,x}(0)=0,\qquad
 \mathcal Y_{j,x}(u)=|u|^j P_j(x\cdot u/|u|)\quad(u\ne0).
\]
Then \(H_{j,x}\) is homogeneous harmonic of degree \(2j\) on \(\mathbb R^4\). For a full \(R\)-lattice \(\Lambda\) in the quaternion algebra put
\[
 \Theta_{\Lambda,H}(\tau)=
 \sum_{v\in\Lambda}H(\sigma_1v)
 e^{2\pi i(\sigma_1(\operatorname{nrd}v)\tau_1+
            \sigma_2(\operatorname{nrd}v)\tau_2)},\qquad \tau\in\mathbb H_{\rm up}^2 .
\]
This series converges absolutely and locally uniformly. Write \([n]\Theta_{\Lambda,H}\) for its coefficient of index \(n\in F\).

Indeed the powers of \(P_j\) have the parity of \(j\), and its differential equation gives \(\Delta_3\mathcal Y_{j,x}=0\) in polar coordinates. For \(Q(v)=vk\bar v\) one has
\[
 \Delta Q_a=0,\qquad \nabla Q_a\cdot\nabla Q_b=4|v|^2\delta_{ab}.
\]
The first equality follows by summing \(2e k\bar e\) for \(e=1,i,j,k\). For the second, left multiplication by a unit quaternion rotates the image and acts orthogonally on the domain. At \(v=s>0\), \(DQ_s(h)=s(hk+k\bar h)\), whose three nonzero singular values are \(2s\) by evaluation on \(1,i,j,k\). The chain rule now gives \(\Delta_4 H_{j,x}=4|v|^2(\Delta_3\mathcal Y_{j,x})(Q(v))=0\). Gaussian decay on the rank-eight embedding lattice proves convergence. \(\square\)

[PROVED] Write \(s_j=\sum_{f\in\mathcal B_j}f(z)^2\), \(e_j(x)=\sum_f f(x)f(z)\), \(\omega_f=f(z)^2/s_j\) when \(s_j>0\). Let \(\mathcal B_j\) be a real joint Hecke basis. Set
\[
 h_f=A_f^2 U_t(y_f),\quad h_j^z=\sum_{f\in\mathcal B_j}\omega_f h_f,\qquad
 B_j(x)=\frac{C_r(j) C_{2r}(j)}{c_x b m_r}
        \sum_{f\in\mathcal B_j}(h_f-h_j^z)f(x)f(z)
 \qquad(x\in\mathcal R),
\]
with \(C_s(j)\) as in \(\mathrm{quartets.md}\). Set \(B_j=0\) if \(s_j=0\). Choose the positive rotation expansion \(A^2=\sum_w\alpha_w\pi(R_w)\) on Clifford invariants, with \(w=1\) for \(bI\) and the primitive odd norm numerators for the other terms. Put \(m_w=\operatorname{nrd}w\),
\[
 n_t=
 \begin{cases}
 2^{t/2}&2\mid t,\\
 (2+\sqrt2)2^{(t-1)/2}&2\nmid t,
 \end{cases}
 \qquad H^\circ_{j,x}=H_{j,x}-\frac{e_j(x)}{s_j}H_{j,z}.
\]
For \(s_j>0\),
\[
 B_j(x)=
 \frac{(2j+1)C_r(j) C_{2r}(j)}{48 c_x b m_r\sqrt N}
 \sum_w\alpha_w\,\frac{[m_w n_t]\Theta_{w\mathcal O,H^\circ_{j,x}}}
                             {\sigma_1(m_w n_t)^j}.                         \tag{1}
\]
Indeed the dyadic parity-ball identity is \(S_t=48^{-1}\sum_{g\in\mathcal O:\operatorname{nrd}g=n_t}\pi(R_g)\). In the given arithmetic tree realization, every such \(g\) is a unit away from \(\mathfrak P\) and has elementary-divisor valuations \(a,b\ge0,\ a+b=t\) there, hence distance \(|a-b|\le t\) of parity \(t\). Conversely a vertex of distance \(l\le t\) of this parity has its signed norm-\(n_l\) lifts promoted by \((\sqrt2)^{(t-l)/2}\). At fixed norm a projective rotation has exactly the two signs. With 24 Clifford rotations per vertex this gives the factor \(1/48\). The product sum absorbs Clifford averaging, so applying it to the full reproducing kernel \((2j+1)P_j(x\cdot z)\) evaluates the degree-\(j\) Hecke kernel. Multiplication \(g\mapsto wg\) bijects the norm-\(n_t\) shell of \(\mathcal O\) with the norm-\(m_w n_t\) shell of \(w\mathcal O\). On the latter shell \(H_{j,x}(v)=\sigma_1(m_w n_t)^j P_j(x\cdot R_v z)\), with the first embedding understood. The same formula at \(x=z\), multiplied by \(e_j(x)/s_j\) and subtracted, removes \(h_j^z e_j(x)\) after division by \(\sqrt N\). \(\square\)

[PROVED] With \(B=\sum_{j\ge1}B_j\) and \(\mathcal R\) the S2 nonresonant set,
\[
 \sup_{\mathcal R}|a_t-B|\le J^{-3/4+d+o(1)},\qquad
 \sup_{\mathcal R}\sum_j|B_j|\ll1+t,\qquad
 \sup_{\mathcal R,j}|B_j|\ll(1+t)J^{-1}.                              \tag{2}
\]
Indeed \(a_t-B=(P K_t-\mu)/(c_x\sqrt N)\) by \(\mathrm{period.md}\) (2)–(3), with \(P\) the orthogonal projection onto the degreewise CM lines. For \(s_j>0\), \(|e_j(x)|/s_j\le\sqrt{(2j+1)/s_j}\ll1\) by the six-pole formula (including the finitely many small degrees). The subtracted term in each \(W_j\) of \(\mathrm{quartets.md}\) is therefore bounded in absolute value by
\[
 \ll\frac{(1+t)|C_r(j)C_{2r}(j)|}{b m_r}\,D_j(z),\qquad
 D_j(z)=\sum_f A_f^2 f(z)^2.
\]
The proof of (3) in \(\mathrm{quartets.md}\) bounds this by \(O((1+t)J^{-1})\). To sum it, use
\[
 \sum_{j\ge1} C_s(j)^2 D_j(z)\le\|A B_{z,s}\|_2^2\ll b m_s,\qquad s=r,2r .
\]
In the \(A^2\) rotation expansion only overlaps within \(2s\) contribute. Each primitive term has \(O(1)\) such returns by the integral commutator with \(k\) and the fixed relative-norm count, since \(rL=o(1)\). The identity costs \(O(b m_s)\), and \(p^2\ll b\). Cauchy–Schwarz in the two cap radii proves the middle bound of (2). \(\square\)

[PROVED] Put \(\xi=1/4+d/2\), \(\Delta_*=J^{1/2-d}\) and
\[
 \mathcal T_\Delta(x)=
 \sum_{\substack{j_1,j_2,j_3,j_4\ge1\\|j_i-j_k|>\Delta\ (i<k)}}
          \prod_{i=1}^4 B_{j_i}(x),\qquad
 \mathcal U_t=\{x\in\mathcal R:D_x(J^{-1})>J^{-1/2-3d/2}\}.
\]
With empty-set bounds vacuous,
\[
 \begin{split}
 \sup_{\mathcal R}|B^4-\mathcal T_{J^\gamma}|
 &\le J^{-1-2d-(1/2-4d-\gamma)+o(1)}
 &&(0\le\gamma<1/2-4d),\\
 \mathrm{S2}(d)&\ \Longleftrightarrow\
 \sup_{\mathcal U_t}\mathcal T_{\Delta_*}\le J^{-1-2d+o(1)},\\
 \sup_{\mathcal U_t}|\mathcal T_{\Delta_*}|
 &\le J^{-1+4d+o(1)} .                                                \tag{3}
 \end{split}
\]
Indeed in the inclusion-exclusion proof of \(\mathrm{quartets.md}\) (4), (2) gives the same leaf and root bounds for \(B_j\), and an isolated vertex contributes \(B\). For \(P_\Delta=\Delta/J\) this gives
\[
 |B^4-\mathcal T_\Delta|\le J^{o(1)}
 (P_\Delta B^2+P_\Delta^2+P_\Delta^2|B|+P_\Delta^3).
\]
The supplied baseline and positivity give \(|B|\le J^{-1/4+d+o(1)}\) and \(B_-\le J^{-3/4+d+o(1)}\) by (2). Substitution gives the first and third bounds. At \(\Delta_*\) one has \(P_\Delta=J^{-2\xi}\). The middle bound in (3) follows by solving the quadratic inequality for \(B^2/P_\Delta\) in the reverse direction, and direct substitution in the forward direction. The given amplified C1 bound handles \(\mathcal R\setminus\mathcal U_t\). \(\square\)
