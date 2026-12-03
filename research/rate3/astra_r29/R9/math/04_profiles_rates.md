[PROVED] Let \(\mathcal W_t=\{W:t_{\min}(W)=t\}\), \(D_t\) the images of \(\mathbf k\) of the parity ball of depth \(t\), \(C_t(e)=\sup_x|D_t\cap B_{\rm chord}(x,e)|\), \(U_t(e)=\sup_{G_1,G_2}|\mathcal W_t\cap T_e(G_1R_zG_2)|\) in projective distance. Put
\[
 c_0=2337/6400,\quad g(c)=(47-54c)/67,\quad L_0(c)=1-3794c/2337 .
 \]
For \(c,d>0\), \(C_t(dN^{-c})\le N^{f_H(c)+o(1)},\ U_t(dN^{-c})\le N^{f_G(c)+o(1)}\), where
\[
 \begin{array}{c|c|c|c}
 c&f_H(c)&c&f_G(c)\\ \hline
 (0,c_0]&L_0(c)&(0,c_0]&L_0(c)\\
 [c_0,27/41]&g(c)&[c_0,30/53]&g(c)\\
 [27/41,1]&(1-c)/2&[30/53,1]&1/2-9c/20\\
 [1,\infty)&0&[1,\infty)&[6-4c]_+/40
 \end{array}                                                     \tag{12}
\]
In particular \(f_H(3/8)=f_G(3/8)=107/268,\ f_H(2/5)=f_G(2/5)=127/335\).

*Proof.* For \(p_v([q])=qv\bar q\), \(|v|=1,\ v\) imaginary, \(G_1R_zG_2=p_v^{-1}(x)\) with \(v=\bar g_2\mathbf k g_2,\ x=g_1\mathbf k\bar g_1\). Conversely a based great circle with orthonormal pair \(z,z'\) is \(z\exp(\mathbb R\bar z z')\). At \(v=\mathbf k\), \(\Pi=g\langle1,\mathbf k\rangle\), \(|p_{\mathbf k}([q])-p_{\mathbf k}([g])|=2|P_{\Pi^\perp}q|\) by quaternion multiplication. For any coset, distance \(\le e\) to its lifted circle implies \(|P_{\Pi^\perp}q|\le e\). Appendix E supplies signed shell lifts. For a shorter word of the same parity at cost \(j\), \((\sqrt2)^{(t-j)/2}\) multiplies its numerator to norm \(n_t\). Each counted state has a lift, and distinct words have disjoint signed lifts.

Set \(a=c,\ A=4c,\ 0\le\xi<\widehat\xi=4\eta_*(c)\). Since \(N\asymp R^4\), (5) summed over \(O(R^{A-\xi})\) intervals gives \(E_H=A-\xi+[8-5A+3\xi]_+/4\) in \(R\)-units. Equations (8a)–(8c) give the same exponent for all Hopf sections, and \(\max(E_H,E_L)\) for all sections, with \(E_L=A-b+[6-4A+3b]_+/10,\ b=\min(\xi,(3A-4)/2)\). First take the large-\(t\) limsup for fixed \(\xi\). Both exponents are continuous and nonincreasing in \(\xi\), so substitute \(\widehat\xi\).

For \(51/140<c\le c_0\), \(\widehat\xi=4b_f(c)\) gives \(E_H/4=91/80-2c\). From \(c_0\) onwards,
\[
 \widehat\xi=\min(A,(149A-216)/67),\qquad
 E_H/4=\begin{cases}g(c)&c\le27/41,\\ (1-c)_+/2&c\ge27/41.\end{cases}
 \]
For \(4(51/140)<A\le164/97\), \(b=\widehat\xi\). When \(V_b\le0\), \(E_L\le E_H\) immediately. Otherwise \(9\widehat\xi\ge17A-28\) suffices, by subtracting the two bracket arguments divided by \(4,10\). For \(A\le28/17\) the right side is nonpositive. On the rest the difference is \((202A-68)/67>0\). For \(164/97\le A\le4\), \(b=(3A-4)/2,\ V_b=A/2,\ E_L=2-9A/20\). The equalities
\[
 (149A-216)/67=(3A-4)/2,\qquad
 (149A-216)/67=A,\qquad
 4g(A/4)=2-9A/20
 \]
give \(A=164/97,\ 108/41,\ 120/53\), respectively. Beyond \(108/41\) up to \(4\), \(E_L-(2-A/2)=A/20\). At \(A\ge4\), \(b=\widehat\xi=A,\ E_L=(6-A)_+/10,\ E_H=0\).

At the junction \(g(c_0)=1303/3200\). There are \(\le24\) projective Cliffords by the two Pauli images. Commuting through a minimum word leaves a sequence of axis turns of angle \(\pi/4\) with distinct adjacent axes (a negative turn differs by a Clifford). Hence \(|\mathcal W_u|\le36\,2^u\), \(\sum_{h\le u}|\mathcal W_h|\le72\,2^u\). Cut after \(u\) turns in a minimum word. The remaining factors have minimum cost, and left multiplication preserves both families of tubes. Thus \(U_{u+j}(e)\le36\,2^uU_j(e)\). For the cumulative maximum \(V\) at costs \(\le u+j\), cutting at the lesser of \(u\) and the cost gives \(V_{u+j}(e)\le72\,2^uV_j(e)\). The same argument applies to left Hopf tubes. At \(0<c\le c_0\), choose \(j=\lfloor ct/c_0\rfloor\). \(2^{-ct}\le2^{-c_0j}\). The direct estimate at \(c_0\) gives exponent \(1-(1-g(c_0))c/c_0=L_0(c)\). Cumulative estimates follow by summing the individual depth bounds at \(2^{-ct}\le2^{-ch}\) for \(h\le t\), using \(\max_{h\le t}|o(h)|=o(t)\). This also bounds the parity-ball cap count. Substitution in \(g\) gives the two displayed values. \(\square\)

[PROVED] In the model of \(\mathrm{thm{:}rate52}\), set \(s=47/121,\ L=\log_2(1/\varepsilon),\ K_0=Q-1\) and \(B=(1-2\delta)m\log_2K_0-2m h_2(\delta)-S\). For each \(0<\alpha<121/47\) there exist \(A_\alpha,L_\alpha<\infty\) such that
\[
 L\ge L_\alpha,\quad r\ge2,\ 1\le i<r:\qquad
 \bar T_i\ge\alpha(B-m A_\alpha),\qquad
 \bar T_{\rm pre}\ge(r-1)\alpha(B-m A_\alpha).                    \tag{13}
\]
At \(\alpha=121/47\) the per-coordinate loss can be taken \(o(L)\). The scalar criterion applied to either function in (12) has supremum rate \(121/47\).

*Proof.* If \(\phi=\angle(p_v([q]),x)\), the least rotation angle taking \(p_v([q])\) to \(x\) is \(\phi\), and the least projective distance to \(p_v^{-1}(x)\) is \(2\sin(\phi/4)\). Haar mass of a tube of radius \(e\le\sqrt2\) equals the ball area fraction \(\sin^2(2\arcsin(e/2))=e^2(1-e^2/4)\). Packing disjoint half-radius spherical balls and pulling back a maximal separated cover, and conversely subadditivity of mass, give covering number \(\asymp(e/e')^2\) for \(e'\le e\). The packing fixes \(v\), and subadditivity also covers varying \(v\).

For \(f=f_H\) or \(f_G\), splitting at depth \(un+O(1)\) and covering give the F4/G1 envelope
\[
 H_c(x)=\min_{0\le u\le1}\{1-u+uf(c)+2(cu-x)_+\}
 =\min\{1-(1-f(c))\min(1,x/c),\ f(c)+2(c-x)_+\}.
 \]
The second equality evaluates the endpoints and the slope change. Its crossing with the diagonal is \(\ell_c=f(c)\) for \(f(c)\ge c\), and
\(\ell_c=\min\{c/(1+c-f(c)),(f(c)+2c)/3\}\) otherwise. Indeed \(H_c(x)-x\) is strictly decreasing. For \(x<\inf_c\ell_c\), all \(H_c(x)\ge\inf_c\ell_c\). For \(x>\inf_c\ell_c\), choose \(\ell_{c_j}\downarrow\inf_c\ell_c\) to obtain \(\inf_cH_c(x)\le\inf_c\ell_c\). Thus \(\sup_x\min(x,\inf_cH_c(x))=\inf_c\ell_c\). For \(s'>1/3\),
\[
 H_c(s')<s'\iff f(c)<F_{s'}(c),\qquad
 F_{s'}(c)=
 \begin{cases}s'&c\le s',\\ 1-(1/s'-1)c&c>s'.\end{cases}
 \]
Indeed for \(c>s'\) the second candidate threshold \(3s'-2c\) is smaller by \((c-s')(3-1/s')>0\). At \(s=47/121\), \(f(s)=g(s)=s\). Monotonicity gives \(f(c)\ge s\) below \(s\). Above \(s\), \(f(c)\ge g(c)\) and
\[
 g(c)-\big(1-74c/47\big)=(74/47-54/67)(c-s)\ge0 .
 \]
For \(c\ge1\) the threshold is already negative. Hence \(\inf_c\ell_c=s\).

In a successful coordinate context of round \(i\), the other shares, tape and snapshot fix prefix \(X\) and suffix \(Y\). Thus \(YWX\) successful implies \(W\in T_\varepsilon(Y^{-1}R_zX^{-1})\). At \(i=1\), \(X=1\), giving a left Hopf tube (inversion preserves minimum cost if the opposite composition convention is used). Set \(\lambda=1/\alpha,\ n_*=\lceil\lambda^{-1}\log_2K_0\rceil\). The separated grid gives \(\log_2K_0\le L+O(1)\). If \(\lambda\ge s,\ n\le n_*\), then \(sn\le L+O(1)\), and (12) gives uniformly \(V_n(2^{-L})\le 2^{sn+o(n)+O(1)}\). Hence
\[
 Z_\lambda=\sum_{n=0}^{n_*}\max(1,V_n(2^{-L}))2^{-\lambda n}
 \ll 1+\sum_{n\ge1}2^{-(\lambda-s)n+o(n)}=O_\alpha(1)\quad(\lambda>s).
 \]
At \(\lambda=s\), \(\log_2 Z_s\le O(1)+\log_2(n_*+1)+\max_{n\le n_*}|o(n)|=o(L)\).
On \(k(W)>n_*\) the information is \(\le\log_2 K_0\le\lambda k(W)\). On the complementary branch, nonnegativity of relative entropy against the normalized weights \(2^{-\lambda k(W)}\) bounds it by \(\lambda\mathbb E[k(W)\mid k(W)\le n_*]+\log_2 Z_\lambda\) in the successful context. The indicator costs one bit. Write \(A_\alpha=1+\sup\log_2 Z_\lambda\) for \(\lambda>s\). By separated-grid decoding and the snapshot bound, the round-information lower bound summed over coordinates is \(m[(1-\delta)\log_2K_0-h_2(\delta)]-S\). Splitting each coordinate on success and averaging adds at most \(m[h_2(\delta)+\delta\log_2K_0]\) to the weighted success information. Its cost contribution is \(\le\lambda\bar T_i\). Rearranging gives \(B\le\lambda\bar T_i+mA_\alpha\). Sum over \(i<r\). At \(\lambda=s\) use the finite-cutoff \(1+\log_2Z_s=o(L)\). \(\square\)

[PROVED] Along \(8\mid t\), both positive controls have
\[
 C_t^{\rm ctrl}(dN^{-s})\ge N^{1/2-o(1)},\qquad
 \nu^{\rm lift}(T_{dN^{-s}}(\langle1,\mathbf k\rangle))\ge N^{1/2-o(1)}
 \qquad (s=47/121,\ d>0).
 \]
*Proof.* The S4ga pole masses are \(\sqrt N,\ 1+3c'\sqrt N/(t+3)\) for fixed \(0<c'<1\). The centred cap contains the pole and the tube contains its complete fibre. Positivity gives both inequalities. \(\square\)
