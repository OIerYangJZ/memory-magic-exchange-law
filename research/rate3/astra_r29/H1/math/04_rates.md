[PROVED] Put \(c_0=2337/6400,\ g(c)=(47-54c)/67,\ L_0(c)=1-3794c/2337\). For caps of \(D_t\) and projective Clifford+\(T\) words of minimum cost \(t\) in coset tubes, respectively, the following profiles hold, uniformly in the centre and the coset. For every fixed \(c,d>0,\ N=2^t\),
\[
 C_t(dN^{-c})\le N^{f_H(c)+o(1)},\qquad
 U_t(dN^{-c})\le N^{f_G(c)+o(1)},
\]
\[
\begin{array}{c|c@{\qquad}c|c}
 c& f_H(c)&c& f_G(c)\\ \hline
 (0,c_0]&L_0(c)&(0,c_0]&L_0(c)\\
 [c_0,27/41]&g(c)&[c_0,30/53]&g(c)\\
 [27/41,1]&(1-c)/2 &[30/53,1]&1/2-9c/20\\
 [1,\infty)&0 &[1,\infty)&(6-4c)_+/40
\end{array}                                                        \tag{12}
\]
In particular \(f_H(3/8)=f_G(3/8)=107/268,\ f_H(2/5)=f_G(2/5)=127/335\).

*Proof.* Take \(a=c,\ A=4c\). For \(c>51/140\) let \(\widehat\xi=4\eta_*(c)\) from (4). First take any fixed \(0\le\xi<\widehat\xi\). Apply (5) in each of \(O(R^{A-\xi})\) intervals, then (8),(9) to their exceptional hyperplanes. The two exponents in \(R\)-units are bounded respectively by \(E_H\) and \(\max(E_H,E_L)\), where
\[
 E_H=A-\xi+\tfrac14[8-5A+3\xi]_+,\quad
 E_L=A-b+\tfrac1{10}[6-4A+3b]_+,\quad b=\min(\xi,(3A-4)/2).
\]
Both are nonincreasing in \(\xi\). Take \(\limsup_{t\to\infty}\) at fixed parameters, then \(\xi\uparrow\widehat\xi\). Degree bounds may depend on the slack. In the range \(51/140<c<c_0\) substitution gives \(E_H/4=91/80-2c\) and \(E_L\le E_H\). For \(c\ge c_0\) one has
\[
 \widehat\xi=\min(A,(149A-216)/67),\qquad
 E_H/4=\begin{cases}g(c)&c\le27/41,\\(1-c)_+/2&c\ge27/41.\end{cases}
\]
For \(\widehat\xi\le(3A-4)/2\) and \(A\le164/97\), \(E_L\le E_H\): for positive \(6-4A+3\widehat\xi\) the comparison is \(9\widehat\xi\ge17A-28\), which holds on the indicated branches (when \(A\le28/17\) it is automatic). For \(164/97\le A\le4\), \(\widehat\xi\ge(3A-4)/2\), giving \(E_L=2-9A/20\). Its crossing with \(4g(A/4)\) is \(A=120/53\), and it dominates \(E_H\) thereafter up to \(A=4\). For \(A\ge4\) one has \(b=\widehat\xi=A,\ E_L=(6-A)_+/10,\ E_H=0\).

For \(v,x\in S^2\) in the imaginary quaternions put \(p_v([q])=qv\bar q,\ C_{v,x}=p_v^{-1}(x)\). The lifts of \(G_1R_zG_2\) form such a circle with \(v=\bar g_2 k g_2,\ x=g_1k\bar g_1\); every great circle is of this form by writing it \(z\exp(\mathbb R\bar z z')\) in an orthonormal basis \(z,z'\). In particular a chordal cap around \(x\) for \(p_k\) lifts to \(|P_{\Pi^\perp}q|\le dN^{-c}/2\) with \(\Pi=g\langle1,k\rangle\), by the Hopf identity. Appendix E puts every parity-ball word over denominator \(n_t\) (multiply shorter same-parity numerators by the compensating power of \(\sqrt2\)). Each cap state has a lift. For \(U_t\), projective distance \(\le dN^{-c}\) from a circle implies \(|P_{\Pi^\perp}q|\le dN^{-c}\); distinct words have disjoint signed lifts. Thus the shell estimates give the asserted counts on the direct branches, also for exact-cost words restricted to left translates of the Hopf circle.

Write \(\mathcal W_j\) for the minimum-cost \(j\) shell and \(V_n(e)\) for the supremum tube count at costs \(\le n\). There are \(\le24\) projective Cliffords, determined by the images of two Pauli axes. Commuting Cliffords through \(T\) gives axis rotations by \(\pi/4\), moving the sign into a Clifford since \(R_i(-\pi/4)=R_i(\pi/4)R_i(-\pi/2)\). Adjacent equal axes combine into a Clifford. Thus \(|\mathcal W_j|\le36\cdot2^j\), \(\sum_{j\le u}|\mathcal W_j|\le72\cdot2^u\). Cutting a minimum word after \(u\) costly gates gives minimum factors, and left multiplication is an isometry preserving each family of tubes. Hence \(U_{u+n}\le36\cdot2^u U_n,\ V_{u+n}\le72\cdot2^u V_n\) at fixed radius; for cumulative counts cut after the lesser of \(u\) and the cost. The same bounds apply to left translates of the Hopf circle. At \(c=c_0\) the exact-cost exponent is \(g(c_0)=1303/3200\) for both families. At \(j=\lfloor ct/c_0\rfloor,\ 0<c\le c_0\), depth splitting gives the exponent \(1-(1-g(c_0))c/c_0=L_0(c)\). The cumulative bound follows by summing over depths \(h\le t\) since \(2^{-ct}\le2^{-ch}\) and \(\max_{h\le t}|o(h)|=o(t)\). This includes parity-ball cap states using the Hopf circle. \(\square\)

[PROVED] Put \(s_*=47/121\). In the model of \(\mathrm{thm{:}rate52}\), every \(\alpha<121/47,\ \alpha>0\), is a two-round rate and an all-round rate. More precisely for \(L=\log_2(1/\varepsilon)\) sufficiently large, \(K_0=Q-1\) on the separated grid, and \(B=(1-2\delta)m\log_2K_0-2m h_2(\delta)-S\),
\[
 \bar T_i\ge\alpha(B-mA_\alpha)\quad(1\le i<r),\qquad
 \bar T_{\rm pre}\ge(r-1)\alpha(B-mA_\alpha),\qquad A_\alpha=O_\alpha(1).
                                                                    \tag{13}
\]
The supremum given by the scalar Gibbs criterion from either profile (12) is exactly \(121/47\).

*Proof.* For coset tubes the map \(p_v\) identifies a tube of projective radius \(h\le\sqrt2\) with the preimage of a geodesic ball of radius \(4\arcsin(h/2)\). Indeed, the least angle of a rotation carrying \(p_v([q])\) to \(x\) is their spherical angle \(\phi\); the least projective distance is \(2\sin(\phi/4)\). The area fraction of a ball of geodesic radius \(\phi\) is \(\sin^2(\phi/2)\). Packing disjoint half-radius balls therefore covers a radius-\(h\) tube with \(O((h/h')^2)\) tubes of radius \(0<h'\le h\), all with the same \(v\). Haar measure of the preimage is its area fraction by conjugation invariance, giving the matching lower bound by subadditivity, even with varying \(v\). The same two-dimensional covering estimate holds for caps.

For a profile \(f\) of exact-cost counts, summation at shorter depths first bounds \(V_j(2^{-cj})\le2^{jf(c)+o(j)}\). Writing \(a=L/n,\ j=un+O(1)\), (12)'s depth and covering estimates give
\[
 \frac{\log_2\max(1,V_n(2^{-L}))}{n}
 \le H_c(a)+o_c(1),\quad
 H_c(a)=\min_{0\le u\le1}(1-u+uf(c)+2(cu-a)_+).
\]
The minimum occurs at \(u=0,1\) or \(u=a/c\) if feasible. It equals
\[
 \min\{1-(1-f(c))\min(1,a/c),\, f(c)+2(c-a)_+\}.
\]
Its unique crossing with the diagonal is
\[
 \ell_c=
 \begin{cases}
 f(c),&f(c)\ge c,\\
 \min\{c/(1+c-f(c)),(f(c)+2c)/3\},&f(c)<c .
 \end{cases}
\]
For \(s>1/3,\ 0<c<1\), \(H_c(s)<s\) is equivalent to \(f(c)<F_s(c)\), where \(F_s(c)=s\) for \(c\le s\) and \(F_s(c)=1-(1/s-1)c\) for \(c>s\). In the latter case \(1+c-c/s>3s-2c\) by \((c-s)(3-1/s)>0\). Both profiles are nonincreasing, equal \(s_*\) at \(s_*\), and satisfy \(f(c)\ge g(c)\) for \(s_*<c<1\). Since \(g(c)\ge1-74c/47\) for \(c\ge s_*\) by equality there and comparison of slopes, \(\inf_{0<c<1}\ell_c=s_*\). Larger \(c\ge1\) cannot lower the crossing since \(F_{s_*}(c)\le0\) there and \(H_c(s_*)\ge s_*\) from the same minimum. For every \(s\), monotonicity gives \(H_c(a)\ge\ell_c\) below \(\ell_c\), \(H_c(a)\le\ell_c\) above it; approximating \(\inf_c\ell_c\) proves \(\sup_a\min(a,\inf_c H_c(a))=\inf_c\ell_c\).

Take \(c=s_*\), so \(f(c)=c\). For \(r=2\) the first successful coordinate word lies in a left Hopf tube with previous word the identity, as in the proof of \(\mathrm{thm{:}rate52}\) (inversion preserves minimum cost). For every \(r\ge2\), in round \(i<r\) conditioning on the snapshot, other shares and tape fixes words \(X,Y\) before and after the round, and success for \(YWX\) puts the coordinate word \(W\) in \(T_\varepsilon(Y^{-1}R_zX^{-1})\). Use the respective left-Hopf and all-coset bounds at \(s_*\). With \(n_*=\lceil\alpha\log_2 K_0\rceil\), grid separation gives \(n_*\le\alpha(L+O(1))+1\). Hence for \(n\le n_*\), \(L\ge s_* n-O(1)\), and cumulative success-context counts are \(\ll2^{s_*n+o(n)}\). For \(\lambda=1/\alpha>s_*\) the truncated Gibbs sum is bounded uniformly by a constant times \(1+\sum_{n\ge1}2^{-(\lambda-s_*)n+o(n)}\). On the branch \(k(W)>n_*\) the coordinate carries at most \(\log_2K_0\le\lambda n_*\) bits. The checked Gibbs lemma gives the conditional information bound \(\lambda\mathbb E[k(W)]+A_\alpha\) on success. Applying the checked round-information inequality in the proof of \(\mathrm{thm{:}rate52}\) gives \(B\le\lambda\bar T_i+mA_\alpha\), hence (13). At \(\lambda=s_*\) the same argument with \(n_*=\lceil\log_2(K_0)/s_*\rceil\) has log Gibbs sum \(o(L)\), giving \(\bar T_i\ge s_*^{-1}(B-m\,o(L))\). \(\square\)

[PROVED] For either positive state-count control \(\widetilde A=2I,\rho_t\), along \(8\mid t\),
\[
 C^{\rm ctrl}_t(dN^{-s_*})\ge N^{1/2-o(1)}>N^{s_*+o(1)} .
\]
Every positive lift of either control violates the corresponding all-circle estimate at \(s_*\).

*Proof.* The checked S4ga pole computation gives masses \(\sqrt N\) and \(1+3c'\sqrt N/(t+3)\) respectively, \(0<c'<1\). The pole lies in its centred cap, and its entire Hopf fibre lies in the tube about \(\langle1,k\rangle\). \(\square\)
