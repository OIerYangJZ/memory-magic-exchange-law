[PROVED] Let \(S_x=\{q\in\mathscr Q_t:|\pi(q)-x|\le e\}\), \(A_x=|S_x|\),
\(M=|\mathscr Q_t|e^2/4\), \(\mathcal R_t=\{x:D_x(e)>N^{-21/100}\}\), and
\[
 U(x)=P_t(x)-(2MA_x-M^2)/m .
\]
Take the coordinates \(u,v,y,\phi,\theta\) of 01-duality after a Clifford rotation with \(|x_3|\le 1/\sqrt3\). Such a rotation permutes the signed lifts (left multiplication), their conjugate distances, and the direction vectors in \(D_x\). Use horizontal phase \(s_x(q)=\arg\langle g,q\rangle\), where \(g\) is a unit lift of \(x\) and \(\langle\, ,\,\rangle\) is the complex Hermitian form, linear in its second argument. Uniformly in the choice of \(g\),
\[
 \theta(q)=s_x(q)+\arg g_1+O(e)\pmod{2\pi}\quad(q\in S_x).
 \tag{3}
\]
If \(q_0,q\in S_x\) and \(Z=\overline{u(q_0)}u(q)+\overline{v(q_0)}v(q)\), then
\[
 \arg Z=s_x(q)-s_x(q_0)+O(e^2)\pmod{2\pi},\qquad
 \chi_h((Z))=e^{8ih(s_x(q)-s_x(q_0))}+O(|h|e^2).
 \tag{4}
\]
Indeed \(q=g\lambda+\xi,\ \langle g,\xi\rangle=0,\ |\xi|=|\pi(q)-x|/2\), and \(|\lambda|^2=1-|\xi|^2,\ |g_1|\gg1\). This gives (3), and \(Z/r_1^2=\bar\lambda_0\lambda+\langle\xi_0,\xi\rangle\) gives (4). Under \(g\mapsto ge^{i\alpha}\) each \(s_x(q)\) changes by \(-\alpha\). Since \(\arg(O\setminus\{0\})\) is countable, for all but countably many origins none of the absolute phases on a nonempty \(S_x\) lies in this set.

[PROVED] Set \(H=\lfloor m/100\rfloor\) for \(t\) sufficiently large. For weights supported on the bulk band \(\mathscr B_x=\{q:|y(q)-x_3|\le e\}\), put
\[
 T_h(w)=\sum_{q\in\mathscr B_x}w(q)\chi_h((u(q))),\qquad
 \|V\|_H^2=H^{-1}\!\sum_{|h|<H}(1-|h|/H)|V_h|^2 .
\]
For \(c_i(w)=\sum_{\theta(q)\in I_i}|w(q)|\), one has
\[
 \|T(w)\|_H^2\ll\sum_i c_i(w)^2,\qquad
 w\ge0\ \Longrightarrow\ \|T(w)\|_H^2\asymp\sum_i c_i(w)^2 .
 \tag{5}
\]
The same bounds hold on any band with both spinor coordinates nonzero. With \(w_x=\mathbf1_{S_x}\), \(2/5<p\le7/15\),
\[
 \sup_{\mathcal R_t}U(x)\le N^{p+o(1)}
 \quad\Longleftrightarrow\quad
 \sup_{\mathcal R_t}\|T(w_x)\|_H^2\le N^{p+o(1)}.                   \tag{6}
\]

*Proof.* The pair kernel is \(K_H(8d)=|H^{-1}\sum_{a=0}^{H-1} e^{8iad}|^2\) for \(d=\theta(q)-\theta(v)\). It is bounded below by an absolute positive constant for \(|d|_{2\pi}\le 2\pi/m\), and above by \(C(1+m\,\operatorname{dist}(d,(\pi/4)\mathbb Z))^{-2}\). For a fixed \(I_i\), the sum over \(j\) of the suprema of this upper bound on \(I_i-I_j\) is \(O(1)\), by summing inverse squares about the eight translates. Apply \(2c_i c_j\le c_i^2+c_j^2\) for the upper bound and retain the same-cell terms for the lower bound. By (3) every \(s_x\)-bin maps into \(O(1)\) shifted \(\theta\)-bins, also conversely. Their squared occupancy sums are comparable. On \(\mathcal R_t\) the \(s_x\)-sum differs from \(U(x)\) by \(O(N^{2/5+o(1)})\), by D0.3 and \(A_x\le N^{2/5+o(1)},\ M\asymp N^{1/5}\). This proves (6). \(\square\)

[PROVED] Suppose \(0\le W\le1\) is supported on the signed lifts of a set of \(B\) states in \(B(x,2e)\). With \(T\) evaluated on this support,
\[
 \|T(W)\|_H^2\ll N^{1/5+o(1)}B^{2/3}.                             \tag{7}
\]
In particular \(U(x)\ll N^{1/5+o(1)} A_x^{2/3}+N^{1/15+o(1)}\) for all \(x\). On \(\mathcal R_t\),
\[
 (A_x-M)^2/m\le U(x)+O(N^{2/5+o(1)}).
 \tag{8}
\]

*Proof.* Cover \(B(x,2e)\) by \(O(1)\) radius-\(e\) caps. On each, (3) transfers the supplied fourth moment of 26Y, phase (1), to the \(\theta\)-partition since a fine interval meets \(O(1)\) transferred intervals in either direction. Thus \(\sum_F a_F^4\le N^{2/5+o(1)}\) also for the union and weights \(W\). Every state has eight lifts. Twice applying Hölder gives
\[
 \sum_i c_i^2\ll N^{1/15}\sum_F a_F^2
 \le N^{1/15}\Big(\sum_F a_F^4\Big)^{1/3}\Big(\sum_F a_F\Big)^{2/3}.
\]
This and (5) prove (7). The upper bound on \(U\) uses \(P_t\le\sum_i n_i(x)^2\) for the \(s_x\)-bin counts \(n_i(x)\), and \(M^2/m\ll N^{1/15}\). For (8), Cauchy gives \((A_x-M)^2/m\le\sum_i(n_i(x)-M/m)^2\), and D0.3 bounds the deleted pairs by \(A_x N^{o(1)}\). \(\square\)

[PROVED] For \(0\le\kappa\le1/50\) define
\[
 p=7/15-\kappa,\qquad
 L=\lfloor N^{1/5-\kappa/2}\rfloor,\qquad
 \gamma=7/10+3\kappa/2,\qquad J=\lceil N^\gamma\rceil,\qquad
 r=\lceil20\log(2N)\rceil,\qquad D=r(J-1).
\]
On the circle with measure \(d\psi/(2\pi)\), let
\[
 K(\psi)=c_{J,r}\left|J^{-1}\sum_{j=0}^{J-1}e^{ij\psi}\right|^{2r},
 \quad \int K=1,\qquad
 I_x(y)=\{\phi:|(\sqrt{1-y^2}\cos\phi,\sqrt{1-y^2}\sin\phi,y)-x|\le e\}.
\]
Let \(a_\ell(y)=\int_{I_x(y)}e^{-i\ell\phi}\,d\phi/(2\pi)\) and \(d_\ell(y)=\widehat K(\ell)a_\ell(y)\). For \(\ell=8j+b,\ 0\le b<8\), put
\[
 V_h(x)=\sum_{\substack{L<|\ell|\le D\\ |8h-\ell|>L}}\ \sum_{q\in\mathscr B_x}
 d_\ell(y(q))\,e^{ib\phi(q)}
 \chi_{h-j}((u(q)))\,\chi_j((v(q))).
 \tag{9}
\]
Uniformly in \(x\),
\[
 \big|\ \|T(w_x)\|_H-\|V(x)\|_H\ \big|\le N^{p/2+o(1)}.           \tag{10}
\]
The same bound holds if the two excluded integer sets \(\{|\ell|\le L\}\) and \(\{|8h-\ell|\le L\}\) are replaced by \(\{\ell\in E_0\}\) and \(\{\ell-8h\in E_1\}\), respectively, for arbitrary \(E_0,E_1\subset\mathbb Z\) with \(|E_0|+|E_1|\ll L\).

*Proof.* In the bulk, \(I_x(y)\) is empty or an arc of length \(O(e)\), since its horizontal radius is bounded below and its chord diameter is at most \(2e\). Thus \(|d_\ell(y)|\ll e\), and the low polynomial \(W_{\rm lo}=\sum_{|\ell|\le L}d_\ell(y)e^{i\ell\phi}\) satisfies \(|W_{\rm lo}|\ll eL\) on \(\mathscr B_x\). Distinct \(u/r_1\) are \(\gg N^{-1/2}\)-separated by \(|u-\tilde u|^2|u^\bullet-\tilde u^\bullet|^2\ge1\). Their radial range in this band has width \(O(e)\). In any \(\theta\)-bin, disjoint discs of radii \(c N^{-1/2}\) about them have union area \(O(e/m)\), by enlarging the annular sector by \(O(N^{-1/2})\). Each \(u\) has \(N^{o(1)}\) completions, so the full band mass in a bin is \(O(N^{1+o(1)}e/m)\). By (5),
\[
 \|T(W_{\rm lo})\|_H^2\ll (eL)^2 m(Ne/m)^2 N^{o(1)}
 = N^{1/15+o(1)}L^2\le N^{p+o(1)} .                             \tag{11}
\]

The strip \(\ell=8h+k,\ |k|\le L,\ L<|\ell|\le D\) has the same bound (11). Indeed, let \(\phi_x\) be the longitude of \(x\). All \(I_x(y)\) are contained in a common arc \(E_x=\{\alpha:|\alpha-\phi_x|_{2\pi}\ll e\}\) by the bulk latitude condition. For fixed \(k\), its contribution is the \(h\)-vector
\[
 {\bf1}_{L<|8h+k|\le D}\widehat K(8h+k)
 \int_{E_x} e^{-i(8h+k)\alpha}
 \sum_{q\in\mathscr B_x}{\bf1}_{I_x(y(q))}(\alpha)
       e^{ik\phi(q)}\chi_h((v(q)))\,\frac{d\alpha}{2\pi}.
\]
The factors outside the integral have modulus at most one, and the phase depending on \(\alpha\) preserves the norm for each fixed \(\alpha\). For the inner vector use (5) in \(\arg v\). Just as for \(u\), the radial width in \(v/r_1\) is \(O(e)\), separation is \(\gg N^{-1/2}\), and there are \(N^{o(1)}\) completions per \(v\). Hence its norm is \(O(N^{13/30+o(1)})\), uniformly in \(\alpha,k\). Integration over \(E_x\) and summation over \(k\) give \(O(e L N^{13/30+o(1)})\) in norm. For general \(E_0,E_1\), the first polynomial has modulus \(O(e|E_0|)\), and the second integral is summed over \(k\in E_1\) with the multiplier \({\bf1}_{8h+k\notin E_0,\ |8h+k|\le D}\). The same bounds follow. The strip argument also applies to \(I_x^+(y)\) in (12), whose union has length \(O(e)\).

Write \(W=K*\mathbf1_{I_x(y)}\), convolving in longitude at fixed \(y\). The normalization satisfies \(c_{J,r}\ll J\sqrt r\), by integrating on \(|\psi|\le1/(J\sqrt r)\) where the unnormalized kernel is \(\gg1\). For \(4\pi/J\le|\psi|_{2\pi}\le\pi\) the geometric sum divided by \(J\) has absolute value \(\le\pi/(J|\psi|_{2\pi})\le1/4\). Hence \(W-w_x\) is \(O(N^{-12})\) off
\[
 \mathscr D_x=\{p:\big||p-x|-e\big|\le4\pi/J\},
\]
since rotating the longitude by \(\psi\) moves the state by at most \(|\psi|\).

Every spherical disc of radius \(\delta=c N^{-3/4}\) contains at most \(N^{o(1)}\) states. Indeed, with \(s=(\sqrt2)^t\), the state numerators \(sp\in R^3\) have radii \(s\) at both places (24A F1). For four points in a disc the determinant of three physical differences of unit vectors is \(O(\delta^4)\), by projecting onto the tangent plane and its normal (widths \(O(\delta),O(\delta),O(\delta^2)\)). Its conjugate for the normalized differences is \(O(1)\). The field norm of the numerator determinant is an integer of size \(O(N^3\delta^4)<1\). All numerators in the disc are affinely coplanar. The fixed-norm plane bound E5 applies to \((sp,0)\) of norm \(N=n_{2t}\), with polynomial-height differences, and gives the assertion.

A maximal \(\delta\)-separated subset of \(\mathscr D_x\) has
\[
 O\big((1+e/\delta)(1+J^{-1}/\delta)\big)
 =O(N^{11/10-\gamma})
\]
points, by disjoint discs of radius \(\delta/3\) in the annulus enlarged by \(\delta\), whose area is \(O(e(J^{-1}+\delta))\). Here \(7/10\le\gamma\le73/100<3/4\). Covering by its \(\delta\)-discs gives \(\#(D_t\cap\mathscr D_x)\le N^{2/5-3\kappa/2+o(1)}\). By (5), its upper bound for signed weights, and the argument of (7), the boundary contribution to \(\|T(W-w_x)\|_H^2\) is at most \(N^{p+o(1)}\). The weights off the annulus contribute \(O(N^{-11})\) in norm. Finally
\[
 \chi_h((u))e^{i\ell\phi}=e^{ib\phi}\chi_{h-j}((u))\chi_j((v)),
 \qquad T(W)=T(W_{\rm lo})+T_{\rm strip}+V ,
\]
where \(T_{\rm strip}\) is the vector just bounded. The triangle inequality gives (10). \(\square\)

[PROVED] There is also a sufficient estimate at upper longitude frequency \(J_0-1\), \(J_0=\lceil N^{2/5}\rceil\). In (9) take \(D=J_0-1\) and replace \(d_\ell(y)\) by
\[
 (1-|\ell|/J_0)\int_{I_x^+(y)}e^{-i\ell\phi}\,d\phi/(2\pi),\qquad
 I_x^+(y)=I_x(y)+[-100/J_0,100/J_0]
\]
with empty enlargement for the empty set. Denote the resulting vector by \(V^+(x)\). Then
\[
 \sup_{\mathcal R_t}\|V^+(x)\|_H^2\le N^{p+o(1)}
 \quad\Longrightarrow\quad
 \sup_{\mathcal R_t}U(x)\le N^{p+o(1)}.                            \tag{12}
\]
Indeed the full polynomial is the convolution \(W^+\) with \(J_0^{-1}|\sum_{j<J_0,\,j\ge0} e^{ij\psi}|^2\). The kernel has mass greater than \(1/2\) on \(|\psi|\le100/J_0\) by integrating \(\pi^2/(J_0|\psi|^2)\) outside. Thus \(w_x\le2W^+\). Positivity of the pair kernel in (5) gives \(\|T(w_x)\|_H\le2\|T(W^+)\|_H\), and both deleted strips obey (11) since \(|E_x+[-100/J_0,100/J_0]|\ll e\). Apply (6). \(\square\)
