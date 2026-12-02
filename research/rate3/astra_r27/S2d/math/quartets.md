[PROVED] \(F=\mathbb Q(\sqrt2),\ z=e_3,\ 0<d\le1/10,\ N=2^t=J^{5/2+d},\ L=J^{d/4},\ r=J^{-1}\). In the given S2 normalization let
\[
 \mathcal P=\{\mathfrak l\nmid2:\mathfrak l\text{ prime},\ L\le\mathrm N\mathfrak l\le2L\},\quad
 p=|\mathcal P|,\quad d_{\mathfrak l}=1+\mathrm N\mathfrak l,\quad
 A=\sum_{\mathfrak l\in\mathcal P}H_{\mathfrak l},\quad b=\sum_{\mathfrak l}d_{\mathfrak l}.
\]
Write \(C\) for the order-24 rotational Clifford group, \(V_j=\mathcal H_j(S^2)^C\), \(\mathcal B_j\) for a real simultaneous orthonormal Hecke basis of \(V_j\) with probability area, \(A_f\) for the \(A\)-eigenvalue, \(y_f\in[-1,1]\) for the given \(H_{\mathfrak P}/\sqrt8\)-eigenvalue. For \(j\ge1\),
\[
 D_j(y)=\sum_{f\in\mathcal B_j} A_f^2 f(y)^2
 \ll (2j+1)b\min\{b,\ 1+bL^4/\sqrt j\}\qquad(y\in S^2).                 \tag{1}
\]

*Proof.* Use the given primitive rotation sums of S2 (24B L3),
\[
 A^2=bI+\sum_{\mathfrak l}H_{\mathfrak l^2}
             +\sum_{\mathfrak l\ne\mathfrak q}H_{\mathfrak l\mathfrak q}.
\]
Extend \(I\) here by Clifford averaging. The resulting nonnegative bi-invariant rotation weights \(c_g\) have sum \(b^2\). The degree-\(j\) projector on the full sphere has kernel \((2j+1)P_j(y\cdot y')\), hence
\[
 D_j(y)=(2j+1)\sum_g c_g P_j(y\cdot gy).
\]
Set \(h=(1024L^4)^{-1}\). For any one primitive norm \(m\) in this expansion, \(M=|\mathrm N_{F/\mathbb Q}m|\le4L^2\). For either sign fix one numerator \(w_0\) with \(|R_{w_0}y\mp y|\le h\), if one exists. Each other such \(w\) gives a distinct \(v=\overline w_0 w\) of reduced norm \(m^2\), with \(|R_v y-y|\le2h\). For any two \(v,v'\) obtained this way,
\[
 |[v,v']|_1 |[v,v']|_2\le 8h M^2<1.
\]
Indeed \(|\mathrm{Im}(v)_1\times y|=|v_1||R_vy-y|/2\) and \([v,v']=2\mathrm{Im}(v)\times\mathrm{Im}(v')\). At the second embedding use \(|[v,v']|_2\le 2|v_2||v'_2|\). A nonzero integral commutator has \(|[v,v']|_1^2 |[v,v']|_2^2\in\mathbb Z_{\ge1}\). Thus all the \(v\) lie in a common totally imaginary quadratic extension \(E/F\) inside the quaternion algebra, by the cross product centralizer formula. If all are central, take \(E=F(i)\). Their principal ideals have relative norm \((m)^2\). At a split prime of exponent \(e\) in \((m)^2\) there are \(e+1\) choices, at any other prime at most one. Generators of fixed norm differ by units of modulus one at every embedding. All powers of such a unit lie in a bounded part of the integer lattice, hence it is a root of unity. The degree \([E:\mathbb Q]=4\) gives at most twelve. Consequently there are at most \(12\tau_F((m)^2)\le108\) numerators. The total weight at chord distance \(\le h\) from either \(y\) or \(-y\) is \(O(b+p^2)=O(b)\), since \(p\ll L\), \(b\asymp Lp\).

For \(0<\theta<\pi\),
\[
 P_j(\cos\theta)=\frac1\pi\int_0^\pi(\cos\theta+i\sin\theta\cos u)^j\,du,
 \qquad |P_j(\cos\theta)|\ll\min(1,j^{-1/2}/\sin\theta).
\]
The integral identity follows by summing its generating series to \((1-2s\cos\theta+s^2)^{-1/2}\), and the absolute bound follows by integrating \(\exp(-j\sin^2\theta\sin^2u/2)\). On the remaining rotations \(\sin\theta\gg h\), giving (1) upon summation. \(\square\)

[PROVED] For even \(j\to\infty\), with \(m_4=3b^2-\sum_{\mathfrak l}(d_{\mathfrak l}^2+d_{\mathfrak l})\),
\[
 \frac{1}{2j+1}\sum_{f\in\mathcal B_j}A_f^4 f(z)^2
 =m_4\frac{1+2P_j(0)}3+
 O\!\left(p^4+p^3L+\frac{b^4 L^2}{\sqrt j}\right).                    \tag{2}
\]
In particular, for each \(\epsilon>0\) and \(j\ge J^{3d+\epsilon}\), the left side is \((1+o(1))b^2\) as \(t\to\infty\).

*Proof.* In a product of four odd adjacency operators a decrease of distance in one local tree matches a preceding step at that prime, with coefficient at most \(2L+1\). Nonidentity primitive terms have zero or one decrease. Their coefficient sum is \(O(p^4+p^3L)\). With \(s_{\mathfrak a}\) the size of the primitive sphere at \(\mathfrak a\), the identity coefficient of \(H_{\mathfrak a}H_{\mathfrak b}\) is \(\mathbf1_{\mathfrak a=\mathfrak b}s_{\mathfrak a}\) by reversing a path. Squaring the expansion of \(A^2\) gives
\[
 b^2+\sum_{\mathfrak l}d_{\mathfrak l}(d_{\mathfrak l}-1)
       +4\sum_{\mathfrak l<\mathfrak q}d_{\mathfrak l}d_{\mathfrak q}=m_4 .
\]
The even degree Clifford diagonal at \(z\), divided by \(2j+1\), is \((1+2P_j(0))/3\) by the six coordinate poles. For the primitive terms, \(M\le16L^4\). Write \(k\) for the unit pure quaternion at \(z\). If \(|R_wz-z|\le h_0=1/(100L^2)\), then \(|[w,k]|_1|[w,k]|_2\le4h_0\sqrt M<1\). Thus \(w\in F(k)\) and \(R_wz=z\). Compose with a fixed norm-one unit interchanging \(z,-z\) for the other sign. The preceding ideal count at norm \(m\) gives \(O(1)\) exact returns to either pole per primitive term, since each ideal has at most four prime factors with multiplicity. All other rotations have \(\sin\theta\gg L^{-2}\). The Legendre bound and total weight \(b^4\) give (2).

Here \(p\ll L/\log L\), since each rational prime gives at most two prime ideals, norm-square primes contribute \(O(\sqrt L)\), and the rational primes in \((n,2n]\) divide \(\binom{2n}{n}\le4^n\). Also \(p\to\infty\) by the given S2 amplifier size \(b=J^{d/2+o(1)}\) and \(b\asymp Lp\). Therefore \(p^4+p^3L=o(b^2)\), \(m_4=(3+o(1))b^2\), and \(b^2 L^2/\sqrt j\ll J^{-\epsilon/2}\). \(\square\)

[PROVED] Set \(m_s=s^2/4\), \(\vartheta_s=2\arcsin(s/2)\),
\[
 C_s(j)=\tfrac12\int_0^{\vartheta_s}P_j(\cos u)\sin u\,du,\qquad
 W_j(x)=\frac{C_r(j)C_{2r}(j)}{c_x b m_r}
   \sum_{f\in\mathcal B_j}A_f^2 U_t(y_f) f(z)f(x).
\]
For \(x\in\mathcal R\) and \(c_x\asymp1\) as in S2,
\[
 a_t(x)=\sum_{j\ge1}W_j(x),\qquad
 \sum_{j\ge1}|W_j(x)|\le t+1,\qquad
 \sup_{j\ge1}|W_j(x)|\ll (1+t)J^{-1}.                              \tag{3}
\]

*Proof.* Rotational averaging of a degree-\(j\) harmonic over the cap gives \(C_s(j)f(y)\) with unnormalized indicator and probability area. Apply the orthogonal degree decomposition to the two given normalized mean-zero vectors \(u_x,v_z\). Since \(|U_t|\le t+1\) on \([-1,1]\), summing \((t+1)\|\Pi_j u_x\|\|\Pi_j v_z\|\) gives the second assertion. By the Legendre equation,
\[
 C_s(j)=-\frac{\sin\vartheta_s}{2j(j+1)}
         \left.\frac{d}{du}P_j(\cos u)\right|_{u=\vartheta_s},\qquad
 |C_s(j)|\ll\min(s^2,s/j).
\]
Indeed differentiating the integral in (1) gives derivative at most \(j\) since both \(|\cos u+i\sin u\cos v|\) and the modulus of its \(u\)-derivative are at most one. In the degree sum use \(\sum_f A_f^2 |f(z)f(x)|\le\sqrt{D_j(z)D_j(x)}\). For \(j\ge L^{12}\), (1) and \(b\ll L^2\) give
\[
 |W_j(x)|\ll (1+t)j r^2\min(1,(jr)^{-2})\le (1+t)r .
\]
For \(1\le j<L^{12}\), the first bound of (1) gives \(|W_j|\ll(1+t)L^{14}r^2\ll(1+t)r\), since \(14d/4<1\). \(\square\)

[PROVED] For \(1\le\Delta\le J\) define the ordered sum
\[
 F_\Delta(x)=\sum_{\substack{j_1,j_2,j_3,j_4\ge1\\
                  |j_a-j_b|>\Delta\ (a<b)}}\prod_{a=1}^4 W_{j_a}(x).
\]
Uniformly on \(\mathcal R\), with \(P=\Delta/J\),
\[
 |a_t(x)^4-F_\Delta(x)|\ll J^{o(1)}
       \big(Pa_t(x)^2+P^2+P^2|a_t(x)|+P^3\big).                       \tag{4}
\]
In particular, with the given baseline \(a_t\le J^{-1/4+d+o(1)}\),
\[
 |a_t(x)^4-F_{J^\gamma}(x)|\le J^{-1-2d-\eta+o(1)}
 \qquad(0\le\gamma<1/2-4d,\quad \eta=1/2-4d-\gamma>0).              \tag{5}
\]

*Proof.* Expand \(1-\prod_{a<b}(1-\mathbf1_{|j_a-j_b|\le\Delta})\) by inclusion-exclusion. In each nonempty edge graph, every isolated vertex contributes \(a_t(x)\) with its sign. For a connected component of size \(k\ge2\) choose a spanning tree, discard all other constraints after taking absolute values, and sum the leaves first. By (3) each leaf costs \((2\Delta+1)\sup_j|W_j|\), and the root costs \(\sum_j|W_j|\). The component contributes at most \(J^{o(1)}P^{k-1}\). The partitions \((2,1,1),(2,2),(3,1),(4)\) give (4), with (3) ensuring absolute convergence. By positivity of the given S2 kernel \(K_t=q_t b m_{2r}+c_x\sqrt N\,a_t\),
\[
 a_t(x)\ge-O(\sqrt N\, b r^2)=-O(J^{-3/4+d+o(1)}).
\]
Thus \(|a_t(x)|\le J^{-1/4+d+o(1)}\) and the exponents on the right of (4) are at most \(\gamma-3/2+2d=-1-2d-\eta\) in (5). \(\square\)

[PROVED] For every nonempty subset \(E_t\subseteq\mathcal R\), writing \(\xi=1/4+d/2\), \(\Delta_*=J^{1/2-d}\),
\[
 \sup_{E_t}a_t\le J^{-\xi+o(1)}
 \quad\Longleftrightarrow\quad
 \sup_{E_t}F_{\Delta_*}\le J^{-1-2d+o(1)}.                           \tag{6}
\]
The same holds for empty sets with both inequalities vacuous.

*Proof.* Here \(P=J^{-2\xi}\). The lower bound for \(a_t\) in (5)'s proof implies \((a_t)_-\ll J^{-\xi}\). Hence the forward implication follows from (4). Conversely (3) and (4) give \(a_t^4\le J^{o(1)}(P a_t^2+P^2)\). Dividing by \(P^2\) and solving the quadratic inequality for \(a_t^2/P\) gives \(|a_t|\le J^{-\xi+o(1)}\). \(\square\)
