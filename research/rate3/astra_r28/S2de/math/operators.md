[PROVED] Suppose \(0\le\tau\le1/5\), \(5\tau/3<d\le1/10\), and fix
\[
 0<\epsilon<\min\{3d/2-5\tau/2,\ d/4\}.
 \tag{8a}
\]
Along an unbounded sequence \(8\mid t\) there are positive self-adjoint operators \(S_j^*\) on \(L^2(S^2)^C\), \(n\le j\le t\), and \(x_*\in\mathcal B\), with
\[
 \begin{gathered}
 S_j^*1=q_j1,\qquad [S_j^*,H_{\mathfrak a}]=0\quad(\mathfrak a\text{ odd}),\qquad
 \|S_j^*(I-P_0)\|_{2\to2}\ll(1+t)2^{j/2},\\
 S_j^*\le S_{j-i}S_i^*\quad(n\le i\le j\le t)
 \quad\text{on nonnegative functions},\\
 \sup_y(S_j^*\Pi_C\delta_z)(B(y,2^{-2j/5}))\ll 2^{(2/5-\tau)j},\qquad
 K_2[S_t^*](x_*)-\mu_2\ge J^{1+\epsilon-o(1)} .
 \end{gathered}                                                     \tag{9}
\]
Here \(K_a[S]=b^{-1}A^2W_a(S\Pi_C\delta_z)\). Positivity of an operator in (9) means preservation of nonnegative functions.

*Proof.* Put \(L_t=2^{td/(4\beta)}\). For infinitely many \(8\mid t\) there are \(L_t^{1-o(1)}\) primes \(p\equiv7\pmod8\) in \([L_t,2L_t]\). Indeed the three nonprincipal real characters modulo eight have patterns \((+,-,+,-),(+,-,-,+),(+,+,-,-)\) on \(1,3,5,7\). Each series \(\sum\chi(m)/m\) has positive block sums (strict convexity of \(1/x\) for the middle pattern) and converges by bounded partial sums. Thus \(L(v,\chi)\to L(1,\chi)>0\) as \(v\downarrow1\), by uniform summation by parts. Expanding the absolutely convergent Euler products for \(v>1\), the prime powers of exponent at least two contribute \(O(1)\) to their logarithms. Character orthogonality gives
\[
 4\sum_{p\equiv7\ (8)}p^{-v}=\log\zeta(v)+O(1)\longrightarrow\infty .
\]
If the short count were eventually \(\le L_t^{1-\eta}\) for some \(\eta>0\), the reciprocal sum would converge by \(L_{t+8}/L_t=2^{2d/\beta}<2\) and \(\sum_{8\mid t}L_t^{-\eta}<\infty\). Take a diagonal subsequence. For each such prime let \(\zeta\in\mathbb F_{p^2}^\times\) have order eight. Evaluation at \(\sqrt2\mapsto\zeta+\zeta^{-1}\in\mathbb F_p\) gives an ideal of residue degree one since \((\zeta+\zeta^{-1})^2=2\). Also \(-1\) is a nonsquare in \(\mathbb F_p\).

Denote the chosen ideals by \(\mathcal P\). On this subsequence, with \(B\) the sum over unordered pairs, put
\[
 B=\sum_{\{\mathfrak p,\mathfrak q\}\subset\mathcal P,\ \mathfrak p\ne\mathfrak q}H_{\mathfrak p\mathfrak q},
 \qquad W=B1=J^{d+o(1)},\qquad b=J^{d/2+o(1)},\qquad A^2\ge B .
\]
These follow from the local tree degrees and the trivial upper bound \(O(L)\) for the number of prime ideals in \([L,2L]\). Let \(\mathcal H_h=S_h-S_{h-2}\) be the exact dyadic sphere of degree \(3\cdot2^{h-1}\) for \(h\ge2\). Define
\[
 \begin{gathered}
 k=\lfloor(1/2-d)\log_2J\rfloor,\quad h_j=k+t-j,\quad Q_j=2^{h_j},
 \quad c=J^{1-d/2+\epsilon},\quad c_j=2^{j-t}c,\\
 P f(y)=m_{r/10}^{-1}\int_{B(y,r/10)} f\,d\sigma,\qquad
 \mathcal M=c_j(3Q_j/2)W,\qquad
 S_j^*=c_j\mathcal H_{h_j}BP+(q_j-\mathcal M)P_0 .
 \end{gathered}
\]
The mass \(\mathcal M\) is independent of \(j\) and \(\mathcal M=J^{3/2-d/2+\epsilon+o(1)}=o(q_n)\). Isotropic averaging commutes with rotations. At each prime the sphere sums are polynomials in its adjacency operator by the distance recurrence. The factors at distinct primes commute. Since \(P\) has norm one, \(\|B\|\le W\), and \(\|\mathcal H_h(I-P_0)\|\ll(1+h)2^{h/2}\) by the parity-ball norm,
\[
 c_j\sqrt{Q_j}\,W=2^{(j-t)/2}J^{5/4+\epsilon+o(1)}
 \ll 2^{j/2}.
\]
Each vertex at distance \(h\ge1\) in the trivalent tree has \(2^\ell\) outward continuations of length \(\ell\), giving \(S_\ell\mathcal H_{h+\ell}\ge2^\ell\mathcal H_h\). Also
\[
 q_\ell(q_i-\mathcal M)-(q_{i+\ell}-\mathcal M)
 =(2^\ell-1)(q_i-1-2\mathcal M)\ge0 .
\]
These give the cut in (9).

Write \(E_h=D_h\setminus D_{h-2}\), so \(\mathcal H_h\Pi_C\delta_z=\frac16\sum_{p\in E_h}\delta_p\). Uniformly in \(n\le j\le t\) and fixed \(a_0>0\),
\[
 \sup_y (B\mathcal H_{h_j}\Pi_C\delta_z)(B(y,a_0r))\ll1 .
 \tag{10}
\]
To prove this, a mixed numerator is \(v=wu\), with dyadic norm generator \(n_h\) for \(u\), \(|\mathrm N n_h|=Q_j\), and \(\operatorname{nrd}w=m\) a fixed totally positive generator of \(\mathfrak p\mathfrak q\). Its odd absolute norm is \(M_m\le4L^2\). For two arrivals in the cap, \(R_{\bar v_1v_2}z\) is within \(2a_0r\) of \(z\). For any integral quaternion \(a\) returning \(z\) within \(h'\), a nonzero commutator satisfies
\[
 1\le |[a,z]|\,|[a,z]'|\le 2h'\sqrt{M(a)}.
\]
Indeed the squared product is a nonzero integer, and \(|[a,z]|=|a|\,|R_a z-z|\). Here \(rQ_j\sqrt{M_{m_1}M_{m_2}}\ll J^{-1/2+d/2}=o(1)\), so the pole images coincide.

At an odd prime dividing \(m\), use the split matrix order. The dyadic pole \(X=R_u z\) is integral there and satisfies \(X^2=-1\). The matrix \(w\bmod\mathfrak p\) has rank one and \(\operatorname{im}(\operatorname{adj}w)=\ker w\) modulo \(\mathfrak p\). Thus \(wX\operatorname{adj}w\equiv0\pmod{\mathfrak p}\) would give an \(X\)-invariant line, impossible since \(-1\) is a nonsquare. The odd denominator ideal of \(R_vz=wX\operatorname{adj}(w)/m\) is exactly \((m)\), at both primes and with no other odd denominator. Coincident images therefore belong to the same unordered prime pair. Two factorizations of one product satisfy \(w_1^{-1}w_2=u_1u_2^{-1}\in m^{-1}\mathcal O\cap n_h^{-1}\mathcal O=\mathcal O\), one of the 48 norm-one units. At a fixed image and a fixed product \(v_0\) above it, \(v\mapsto\bar v_0v\) injects products into integers in \(F(z)=\mathbb Q(\zeta_8)\) of relative norm \((mn_h)^2\). There is one ideal choice over the dyadic prime (unique prime above two) and at most three choices per odd prime. Generators of fixed ideal and relative norm differ by a unit with all conjugates of modulus one, of which there are finitely many by lattice discreteness. This proves (10).

Smoothing the atoms by \(P\) and using (10), for \(0<h'\le O(r)\) we obtain
\[
 (S_j^*\Pi_C\delta_z)(B(y,h'))\ll q_j(h')^2+c_j\min\{1,(h'/r)^2\}.
\]
At \(j=n+v\), \(c_j\ll 2^v J^{1-5\tau/2}\) by (8a), so substituting \(h'=2^{-2j/5}\) gives (9) as in (6).

For \(x_*\in E_k\), the least \(l\) with \((\sqrt2)^l x_*\in R^3\) belongs to \(\{k-1,k\}\) by the integral sphere identity. For nonparallel \(a\in R^3\), the absolute norm of a nonzero coordinate of \(a\times(\sqrt2)^l x_*\) gives \(|a'|\,|a\times x_*|\ge2^{-l}\). For \(a=\lambda x_*\ne0\), \(\lambda\in F\) and \(\lambda^2=a\cdot a\in R\), hence \(\lambda\in R\). Some coordinate of \((\sqrt2)^l x_*\) is a dyadic unit, so \((\sqrt2)^l\mid\lambda\) and \(|a'||a|\ge2^l\). Thus
\[
 D_{x_*}(r)\gg \min(2^kr,2^{-k})\gg J^{-1/2-d}>J^{-1/2-3d/2}
\]
for sufficiently large \(J\), with constants absorbed in the strict exponent gap. Every rotation \(w\) of \(B\) puts mass \(\ge1/144\) at \(R_w x_*\) in \(B\mathcal H_k\Pi_C\delta_z\), since each rotation has coefficient at least \(1/24\). After smoothing this entire contribution lies where \(W_2(R_wx_*,\cdot)=1\). The rotation list of \(B\) is invariant under inversion. By \(A^2\ge B\),
\[
 K_2[S_t^*](x_*)-\mu_2\ge\frac{cW}{144b}-\mathcal M b m_{2r},
 \qquad \frac{\mathcal M b^2m_{2r}}{c W}\ll2^k b^2r^2=o(1).
\]
This proves (9). \(\square\)

[PROVED] The operators in (9) satisfy (3), (4)'s separated counting bound and the S2e long-amplifier centred estimates simultaneously. For \(U=\sum u_{\mathfrak a}H_{\mathfrak a}\ne0\) of polynomial norm support, let \(d_{\mathfrak a}=H_{\mathfrak a}1\), \(D=\sum d_{\mathfrak a}|u_{\mathfrak a}|^2\), and \(G,G_+\) respectively equal \(|\sum d_{\mathfrak a}u_{\mathfrak a}|^2/D,(\sum d_{\mathfrak a}|u_{\mathfrak a}|)^2/D\). Put
\[
 K_{a,U}[S](x)=\frac{\langle B_{x,ar},S U^*U B_{z,r}\rangle}{D m_r}.
\]
Then
\[
 \int K_{a,U}[S_j^*]\,d\sigma=q_jGm_{ar},\qquad
 \|K_{a,U}[S_j^*]-q_jGm_{ar}\|_2
 \ll 2^{j/2}r(1+rG_+)J^{o(1)} .                              \tag{11}
\]
Indeed the odd pole bound in S2e commuting.md (6), endpoint.md (1)–(2), gives \(\|U^*U B_{z,r}\|_2\ll J^{o(1)}D\sqrt{m_r}(1+rG_+)\), by replacing the coefficients by their absolute values. Apply (9) and cap integration of norm \(\le m_{ar}\). The disjoint-cap proof of (3) applies to the original prime sum since \(D=G_+=b\). The same estimate holds for \(S_{j-i}S_i^*\) with its own mean, by multiplying centred operator norms. For positive pole-return inequalities, commute the odd correspondence to the pole. Each rotation moving \(z\) within \(h'\le r\) of \(Cz\) contributes the original overlap with target radius enlarged by \(h'\), by the triangle inequality, Clifford averaging and isotropy of \(P\).

[PROVED] For \(\nu_j^*=S_j^*\Pi_C\delta_z\), all \(2\le a\le4\) and \(n\le j\le t\),
\[
 W_a\nu_j^*(y)\ll J^{o(1)}(1+2^jrD_y(r)),\qquad
 K_a[S_j^*](y)\ll J^{o(1)}(1+2^j L^2 r D_y(r)).
 \tag{12}
\]
Indeed (10) bounds the nonconstant-source contribution before subtracting its mean by \(O(c_j)\) or \(O(bc_j)\), respectively. A contributing centre lies within \(O(r)\) of \(y_0=R_w p\) with \(p\in E_{h_j}\) and odd norm generator \(m\) of absolute norm \(M_m\ll L^4\), including both short odd factors from \(A^2\). If \(l\in\{h_j-1,h_j\}\) is the least denominator exponent of \(p\), then \(4m(\sqrt2)^l y_0\in R^3\) has height \(16M_m2^l\). For nonparallel \(a\in R^3\), use a nonzero coordinate of the integral cross product as above. For \(a=\lambda y_0\), \(\lambda\in R\) and \(4mR_{\bar w}a=4m\lambda p\in R^3\), forcing \(v_{(\sqrt2)}(\lambda)\ge l-4\). Hence
\[
 D_y(r)\gg D_{y_0}(r)\gg \min(Q_j r,(M_m Q_j)^{-1})\gg J^{-1/2-d}.
\]
Here \(J^{1/2-d}\ll Q_j\ll J^{1/2}\). Thus \(2^jrD_y(r)\gg 2^{j-t}J\gg c_j\). The constant background satisfies (12) by \(D_y(r)\ge r\).

[PROVED] There is one family \((\widehat S_i)_{i\ge0}\) with the uniform critical cap bound at every depth, satisfying (9)–(12) on infinitely many windows \([n,t]\) and, there, every scalar cut
\[
 \sup_x K_a[\widehat S_j](x)\ll b q_{j-i}\sup_y
   (\widehat S_i\Pi_C\delta_z)(B(y,(a+1)r))
 \qquad(0\le i\le j,\ n\le j\le t).
 \tag{13}
\]
*Proof.* Thin the prime subsequence to have \(4t_{m-1}<\log_2J_m\). Within block \(m\) omit the subscript \(m\) and put \(p=\lfloor\log_2 J\rfloor\), \(h=\lfloor\frac12\log_2 J\rfloor\), \(s=5\tau/2\). On \([n,t]\) take (9). On \([p,n)\) take
\[
 T_i=\lambda_i\mathcal H_h+(q_i-3\lambda_i2^{h-1})P_0,\qquad
 \lambda_i=2^{i-n}J^{1-s}.
\]
These operators are positive since \(3\lambda_i2^{h-1}/q_i\ll J^{-1-s}\). Points of \(E_h\) are \(\gg2^{-h}\)-separated by the two-embedding norm of a nonzero coordinate difference after clearing \((\sqrt2)^h\). For \(e_i=2^{-2i/5}\), packing gives a pole cap bound
\[
 \ll 2^{i/5}+\lambda_i(1+2^{2h}e_i^2)\ll 2^{(2/5-\tau)i}
\]
since \(i\le n\), \(\lambda_i\ll2^{(2/5-\tau)i}\), and \(\lambda_i2^{2h}e_i^2\ll 2^{i/5}J^{-1/2-s}\). Throughout \([p,t]\) mix each operator with the true \(S_i\) with weight \(\theta_m=2^{-2t_m}\), giving \(\widehat S_i=(1-\theta_m)T_i+\theta_m S_i\) with \(T_i=S_i^*\) on \([n,t]\). This adds cap mass at most \(\theta_m q_i\ll1\), and adds at most \(b\theta_m q_i=o(1)\) to \(K_a\). Both summands satisfy the window cuts and the centred norm bound there. The \(O(b\theta_m q_i)\) contribution is absorbed by the constant in (12). Outside the blocks take \(I+(q_i-1)P_0\).

For \(i<n\), the largest mass of an \((a+1)r\)-cap is \(\gg 2^{i-n}J^{1-s}\). On \([p,n)\) this follows from a shell atom of mass \((1-\theta_m)\lambda_i/6\). In the preceding gap use the unit Clifford pole measure. On all earlier blocks and gaps use an atom of mass \(\ge 2^{-2t_{m-1}}/6\) and \(2^{i-n}J^{1-s}\ll 2^{t_{m-1}}J^{-3/2-s}\). For \(n\le j\le t\), (10) and the constant background give \(\sup K_a[\widehat S_j]\ll b\,2^{j-n}J^{1-s}\), proving (13) for \(i<n\). For \(i\ge n\) use the operator cut and cap inclusion. \(\square\)
