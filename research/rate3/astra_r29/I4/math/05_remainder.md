[PROVED] Put \(N=2^t,\ r=2N^{-3/8},\ 0<\delta<1/128\), \(\mathcal V=\{z\}\) or \(S^2\). For \(|p|=t,\ v\in\mathcal V\), let \(\mathcal E_t(p,v;\delta)\) be the pairs \((s,b)\) counted in \(\sum_{s=0}^t M_{t,s}(p,v,r)\) satisfying all the following conditions. Use the midpoint \(p_s\), the integer \(k\), the depth \(m=s-k\), and the conjugate \(b'\) of (1).
\[
\begin{gathered}
 k<s,\qquad m>(21/22-\delta)t,\qquad
 b'\in\mathcal W_{2m},\quad v_P(\operatorname{trd}w')=0,\quad
 P_m\in[o,b'o],\quad |b'v_k-v_k|\le r,\\
 h(b)>N^{-(1/12+\delta)},\qquad
 G(b)^3<2^{2m}h(b)N^{-9/8+\delta},\\
 M_\pm(b')>N^{3/8-\delta}\rho_\pm(b')^{2/3}\quad(\text{both signs in (18)}),\\
 \mathrm N\mathfrak d(b')>N^{3/8-\delta},\qquad
 l(F_{b'})>(3/8-\delta)t,\qquad m/l(F_{b'})\in\{1,2\},\qquad
 b\notin\{\gamma^e:\gamma\in\Gamma,\ e\ge2\}.
\end{gathered}\tag{13}
\]
\[
\begin{gathered}
 v=z\quad\Longrightarrow\quad
 s>(513/536-\delta)t,\qquad J(b)>N^{1/10-\delta},\qquad
 |\mathrm N g_\perp(b)|<N^{21/40+\delta}.
\end{gathered}\tag{14}
\]
In (14) require a nonzero transverse pair, and compute \(J,g_\perp\) before conjugation. Uniformly in both choices of \(\mathcal V\),
\[
 0\le\sum_{s=0}^t M_{t,s}(p,v,r)-\#\mathcal E_t(p,v;\delta)
 \le N^{3/8-11\delta/16+o(1)}.                                    \tag{15}
\]
In particular at \(s=t\) the remaining dyadic trace valuations satisfy \(k<(1/22+\delta)t\). At \(s=m=t\) the remaining full imaginary contents satisfy \(G<N^{7/24+\delta/3} h^{1/3}\).

*Proof.* Apply (2) to the depth exclusions and the phase estimate following (11) to the half-angle exclusion. In each remaining \((s,k)\) stratum use (1). Split \(h\) into dyadic intervals \((H/2,H]\). There are \(O(t)\) relevant intervals. For the complement of the content inequality take \(G_0=\max(1,(2^{2m}H N^{-9/8+\delta}/2)^{1/3})\). Formula (4) costs
\[
 N^{o(1)}(1+2^{m/3}+N^{3/8-\delta}).
\]
Use (8) at \(Y=N^{3/8-\delta},\ L=(3/8-\delta)t\); since \(l(F)\mid m\) and \(3(3/8-\delta)>1\), only the indicated two indices survive. Apply (18) to the two rational square roots, (12) to powers in the word group, and (9) before conjugation when \(v=z\). Summation costs a polynomial in \(t\). \(\square\)

[CONDITIONAL: H1] Replacing \(21/22\) by \(363/376\) throughout (13), the upper bound in (15) is \(N^{3/8-\min(47/67,3/4)\delta+o(1)}\). At \(s=t\) this requires \(k<(13/376+\delta)t\).

*Proof.* Apply the H1 bound in the conjugation estimate following (2) to the reduced depth \(m\). At the H1 fixed point \(47/121\) the checked diagonal Gibbs criterion gives every positive rate \(\alpha<121/47\) for both choices of \(\mathcal V\). \(\square\)

[PROVED] Let \(\mathfrak R_{\{z\}}=\mathfrak R_2\), \(\mathfrak R_{S^2}=\mathfrak R_{\rm all}\) be the exchange-rate sets. For either choice of \(\mathcal V\), if
\[
 \sup_{|p|=t,\ v\in\mathcal V}\#\mathcal E_t(p,v;\delta)
     \le N^{3/8-\epsilon_R+o(1)},\quad \epsilon_R>0,
 \qquad e=\min(\epsilon_R,11\delta/16),
\]
then
\[
 (0,\tfrac83(1+e))\subseteq\mathfrak R_{\mathcal V}.
                                                                  \tag{16}
\]
Unconditionally the checked F3 and G1 bounds give respectively
\((0,171/67)\subseteq\mathfrak R_2\) and \((0,28/11)\subseteq\mathfrak R_{\rm all}\).

*Proof.* If a cap of radius \(N^{-3/8}\) meets \(\mathcal W_t v\) at \(a_0v\), use \(p=a_0^{-1}o\). Each word \(a\) in this cap maps injectively to \(b=a_0^{-1}a\), with \(d(p,bo)=t\) and \(|bv-v|\le r\). The tree distance formula gives \(d(o,bo)=2(p\mid bo)_o\), hence the count is bounded by the sum in (15). Conversely for any \(p=a_0^{-1}o\) this entire sum injects into the cost-\(t\) cap about \(a_0v\) of radius \(r\). A fixed aperture factor costs a bounded spherical cover. The exact-shell cap exponent is therefore \(\le f=3/8-e\) at aperture exponent \(c=3/8\). At \(c'=c/(1+c-f)\) strip down to suffix length \(j=\lfloor c't/c\rfloor\); the exponent is \(1-(1-f)c'/c=c'\). Apply the checked diagonal Gibbs criterion of F4 and its all-round version in G1 with the truncated cost sum. The unconditional inclusions use F3 (with its truncated Gibbs tail) and G1 with the checked S4al input. \(\square\)

[PROVED] For either \(\mathcal V\), a strict bound in (17) is equivalent to a strict saving in H6 (7) for some \(5/16<c\le3/8\).

*Proof.* A midpoint estimate at radius \(2^{-3j/8}\) majorizes the exact-overlap sum at radius \(2^{-3t/8}\) by its sum over \(j\le t\), using the ancestor at depth \(j\). Cover radius-\(O(2^{-3t/8})\) caps by boundedly many caps of half the base radius before recentering at a word, and use both injections of (16). Conversely the midpoint count is the \(s=t\) term in (15). Monotonicity in the radius gives the assertion for existence over \(5/16<c\le3/8\). \(\square\)

[OPEN] For \(\mathcal V=\{z\}\), and for \(\mathcal V=S^2\),
\[
 \exists\,0<\delta<1/128,\ \epsilon_R>0:\qquad
 \sup_{|p|=t,\,v\in\mathcal V}\#\mathcal E_t(p,v;\delta)
       \le 2^{(3/8-\epsilon_R)t}\quad(t\gg1).                       \tag{17}
\]

[PROVED] For every prescribed midpoint \(P_m\), every fixed \(0<\xi<1/6\), and \(S=2^m\), the number of distinct unsigned traces on the genuine sector satisfying
\[
 v_P(T)=0,\qquad h(b)\gg1,\qquad l(F_b)=m,\qquad
 \mathrm N\mathfrak d(b)>S^{2/3-\xi}
\]
is \(\ge S^{2/3-o(1)}\), with an absolute positive lower cutoff on \(h\). Thus counting all the traces on a primitive sector and applying (7) term by term cannot certify the exponent \(3/8\).

*Proof.* There are \(2^m\) descendant vertices at depth \(2m\). For the \(24\) representatives of each one, the first edge towards \(b^{-1}o\) is uniform on three possibilities, since right multiplication by \(U\) permutes the three unoriented Pauli axes transitively. Sixteen representatives have distinct first edges towards \(bo,b^{-1}o\), hence unit trace by (1)'s proof. At most one representative per vertex has projective distance less than half the minimum separation of \(U\) from the identity among its nonidentity elements. The rest have \(h(b)\gg1\).

In the suffix hyperplane of the proof of (7) the primitive normal height is \(\asymp S^{1/2}\), also for the dual-order primitive normalization up to an absolute factor. Without a return condition the three-volume is \(O(R^3)\). F2 bounds the full trace fibre by
\[
 S^{o(1)}(1+R'(R^3/S^{1/2})^{1/3})\ll S^{1/3+o(1)} .
\]
It follows that there are \(\ge S^{2/3-o(1)}\) traces. One field gives \(O(1)\) traces here by the split-prime argument of (8). Fields with \(l(F)<m\) have \(l(F)\le m/2\), yielding \(O(S^{1/2})\) traces; fields with \(\mathrm N\mathfrak d\le S^{2/3-\xi}\) yield \(O(S^{2/3-\xi})\) traces. Subtraction proves the claim. \(\square\)
