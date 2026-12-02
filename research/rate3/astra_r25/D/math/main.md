[PROVED] **Lemma D0.1 (four quaternion numerators).** Let \(K=\mathbb Q(\sqrt2)\), \(R=\mathbb Z[\sqrt2]\), \(\mathcal O\subset\tfrac12 R^4\) be the Clifford order, \(N=2^t\), and \(\bullet\) the second embedding. Write \(\pi(q)=qk\bar q/|q|^2\) for \(q\ne0\), and use chord distance. For \(x\in S^2\) set
\[
 H(a)=|a||a^\bullet|,\qquad d_x(a)=|a\times x|/|a|,\qquad
 D_x(e)=\inf_{0\ne a\in R^3}H(a)(e+d_x(a)).
\]
Suppose
\[
 w_i\in\mathcal O,\quad |w_i|=r_1,\quad |w_i^\bullet|=r_2,\quad
 r_1,r_2\asymp N^{1/4},\qquad q_i=w_i/r_1,\quad q_i'=w_i^\bullet/r_2
 \quad(0\le i\le3).
\]
Suppose the four \(w_i\) are affinely independent, \(|\pi(q_0)-x|\le e\), and for some real line \(L\subset\mathbb R^4\) through zero and \(0<u\le b\le2,\ 0<c\le2\),
\[
 |q_i-q_0|\le b,\qquad |P_{L^\perp}(q_i-q_0)|\le u,\qquad
 |q_i'-q_0'|\le c .
\]
There is a nonzero \(a\in R^3\) with
\[
 \boxed{\quad D_x(e)\le H(a)(e+d_x(a))
 \ll N^3 c^6\big(e b^2u^4+b^4u^3\big).\quad}                 \tag{1}
\]

*Proof.* Set \(Y_i=2(w_i-w_0)\), \(n=\star(Y_1\wedge Y_2\wedge Y_3)\in R^4\setminus\{0\}\), \(h=|n||n^\bullet|\). A nonzero term of the three-fold wedge has at least two factors perpendicular to \(L\). A two-fold wedge of any two differences is \(O(r_1^2 bu)\). Hence
\[
 |n|\ll r_1^3 bu^2,\qquad |n^\bullet|\ll r_2^3 c^3,\qquad
 h\ll N^{3/2}bu^2c^3.
\]
Write \(Y_i=Z_i+\delta_i q_0\), \(Z_i\perp q_0\). The sphere identity gives
\(\delta_i=-r_1|q_i-q_0|^2\). The wedge of the three \(Z_i\) has Hodge dual parallel to \(q_0\), and orthogonal projection contracts two-fold wedge norms. For \(\theta=\angle(n,q_0)\),
\[
 |n|\sin\theta\le\sum_{i=1}^3|\delta_i|
 \left|\bigwedge_{j\ne i} Z_j\right|\ll r_1^3 b^3u,\qquad
 h\sin\theta\ll N^{3/2}b^3u c^3 .
\]
The pure quaternion \(a=nk\bar n\) has integral coordinates and \(H(a)=h^2\). The rotation of \(\bar q_0n/|n|\) has displacement at most \(2\sin\theta\) on \(S^2\). Thus \(d_x(a)\le|\pi(n)-x|\le e+2\sin\theta\). Substitution proves (1). \(\square\)

[PROVED] **D0.2 (Hopf planes in the normal count).** For a unit \(g\) with \(\pi(g)=x\), put \(\Pi=g\operatorname{span}_{\mathbb R}(1,k)\) and \(Jq=qk\). For \(h,\psi>0\) let
\[
 \mathcal K=\{(n_1,n_2):|P_\Pi n_1|\le\sqrt h,\ 
             |P_{\Pi^\perp}n_1|\le\psi\sqrt h,\ |n_2|\le\sqrt h\},
 \qquad
 V=\operatorname{span}_K\{n\in\mathcal O^*:(n,n^\bullet)\in\mathcal K\}.
\]
The \(K\)-rank of \(V\) is \(0,2\), or \(4\). In rank two there exists \(a_V\in R^3\setminus\{0\}\) with
\[
 H(a_V)=H_V,\qquad
 \left|x-\frac{a_V}{|a_V|}\right|=2\sin\theta_V,\qquad
 D_x(e)\le H_V(e+2\sin\theta_V),
                                                               \tag{2}
\]
where \(H_V\) is the saturated Plücker height and both principal angles of \(V_1\) with \(\Pi\) equal \(\theta_V\). If \(V\) contains a section normal from Lemma F5 of class at least \(g_0>0\), then \(\sin\theta_V\ll R'^{-\gamma}\), \(\gamma=\min(g_0,a_0)\), \(e\asymp R'^{-a_0}\), \(R'\asymp N^{1/4}\). In particular, with \(e=N^{-s}\), \(D_x(e)>N^{2s-1-\kappa}\) implies
\[
 H_V\gg N^{2s-1-\kappa}R'^\gamma .
                                                               \tag{3}
\]
For the cubic \(x_*\) of D1.4, every such rank-two layer satisfies \(H_V\gg R'^{2\gamma/3}\). At \(a_0=E_*=8/5,\ 4/5\le g_0\le8/5\), the rank-two parameter \(X=\log_{R'}H_V\) of the projection bound satisfies
\[
 X-G_3'\ge \tfrac4{15}-O(1/\log R'),\qquad
 G_3'=E_*-4+a_0+\gamma .
\]

*Proof.* Since \(k,-k\in\mathcal O^\times\), \(\langle nk,w\rangle=\langle n,-wk\rangle\) gives \(J\mathcal O^*=\mathcal O^*\). Both projections commute with \(J\). Thus \(JV=V\) and \(J^2=-I\) makes \(V\) a \(K(i)\)-space. For \(\dim_K V=2\) take an \(R\)-basis \(v,w\) of \(V\cap R^4\). In the first embedding \(w=\alpha v+\delta vk\), \(\delta\ne0\). The coordinates of \(\operatorname{Im}(w\bar v)\) are integral, and in either embedding
\[
 |\operatorname{Im}(w\bar v)|^2=|w|^2|v|^2-\langle w,v\rangle^2
 =|v\wedge w|^2 .
\]
Choose the sign of \(a_V=\pm\operatorname{Im}(w\bar v)\) so \(a_V/|a_V|=\pi(v)\). For unit \(q\in V_1\), \(q=(v/|v|)\exp(k\varphi)\), so \(\pi(q)=\pi(v)\) and \(|P_{\Pi^\perp}q|\) is constant. Writing \(\bar g q\) in \(\operatorname{span}(1,k)\oplus\operatorname{span}(i,j)\) gives \(|x-\pi(q)|=2|P_{\Pi^\perp}q|\). This gives (2). F5 bounds the perpendicular projection of a *unit* section normal by \(O(R'^{-\gamma})\), giving (3). For \(x_*\), C1 of round 24 gives \(d_{x_*}(a)\gg H(a)^{-3/2}\). Apply this to \(a_V\). The last difference is at least \(2g_0/3-(g_0-4/5)-O(1/\log R')\). \(\square\)

[PROVED] **D0.3 (pairs in a phase interval).** Put
\[
 e=N^{-2/5},\qquad \mathcal R_t=\{x:D_x(e)>N^{-21/100}\},\qquad
 m=\lceil N^{1/3}\rceil .
\]
Use all signed unit quaternion lifts \(q\) of the parity ball \(\mathcal G_t\). Write \(\mathscr Q_t\) for this set and \(q'\) for the normalized second embedding of its fixed-norm numerator. For \(x=\pi(g)\) write \(s(q)=\arg_\Pi(P_\Pi q)\) in the basis \(g,gk\). Partition the phase circle into \(m\) equal half-open intervals, and put
\[
 \mathscr S_x=\{q\in\mathscr Q_t:|\pi(q)-x|\le e\},\qquad
 B(q,v)=\max(e,|s(q)-s(v)|_{\mathbb R/2\pi\mathbb Z}).
\]
For an absolute \(c_0>0\), uniformly in \(x\in\mathcal R_t\), \(q\in\mathscr S_x\) and the origin of the intervals,
\[
 \#\left\{v\in\mathscr S_x:
 \begin{array}{l}
 s(q),s(v)\ \text{in the same interval},\\
 |q'-v'|\,B(q,v)^{2/3}\le c_0 N^{-67/200}
 \end{array}\right\}\le N^{o(1)} .                              \tag{4}
\]
At \(B=e\) the conjugate distance cutoff in (4) is \(c_0N^{-41/600}\). At \(B=N^{-1/3}\) it is \(c_0N^{-203/1800}\).

*Proof.* A word of exact length \(j\equiv t\bmod2\) has numerator of reduced norm \(n_j\) as in Appendix E1. Multiplication by \((\sqrt2)^{(t-j)/2}\) gives reduced norm \(n_t\). Thus both radii satisfy D0.1, with one common radius per embedding. Distinct signed lifts give distinct numerators at that norm.

For \(B\in[b,2b]\) dyadic relative to \(e\), \(e\le b\ll N^{-1/3}\) and \(b^2\ll e\). For every \(v\) in this part, the distance to \(q\) is \(O(b)\). The component of \(v-q\) perpendicular to the tangent line of the core circle at phase \(s(q)\) is \(O(e+b^2)=O(e)\). Indeed \(|P_{\Pi^\perp}v|\le e/2\), \(|P_\Pi v|=1+O(e^2)\), and the radial difference on the phase circle is \(O(b^2)\). These bounds, with absolute constants, also hold for differences of two points of the part. Its conjugate diameter is \(O(c_0 N^{-67/200} b^{-2/3})\). Four affinely independent points would give, by (1),
\[
 D_x(e)\ll N^3(c_0 N^{-67/200} b^{-2/3})^6
       (b^2 e^5+b^4e^3)
 \ll c_0^6 N^{3-201/100-6/5}=c_0^6N^{-21/100}.
\]
Choose \(c_0\) sufficiently small. Each part therefore spans an affine plane or a subspace of smaller dimension. The fixed-norm circle estimate, Lemma E5, bounds it by \(N^{o(1)}\), uniformly in the plane: its proof uses only integral differences of height \(N^{O(1)}\), the common totally positive norm and a binary quadratic norm equation. Summing \(O(1+\log N)\) parts proves (4). \(\square\)

[PROVED] **D0.3a (quotient lengths).** Let \(q,v\in\mathscr Q_t\) be distinct. For either projective quotient represented by \(q\bar v\) or \(\bar v q\), write its tree length as \(2j\). Then
\[
 2^j |q-v|^2 |q'-v'|^2 \ge 1 .
\]
In particular, every pair retained in D0.4 has both quotient lengths at least \(4t/3-O(1)\).

*Proof.* Both lengths are even by tree parity. The signed quotient is a unit quaternion in \(K^4\), since the two original numerators have the same norm \(n_t\). Its real part is \(\langle q,v\rangle\), with conjugate \(\langle q',v'\rangle\). Multiplication by \((\sqrt2)^j\) gives its signed numerator of norm \(n_{2j}=2^j\) in \(\mathcal O\). Hence \(0\ne d=2(\sqrt2)^j(1-\langle q,v\rangle)\in R\), and
\[
 1\le |\mathrm N_{K/\mathbb Q}d|
 =4\cdot 2^j(1-\langle q,v\rangle)(1-\langle q',v'\rangle)
 =2^j|q-v|^2|q'-v'|^2 .
\]
Within a phase interval \(|q-v|\ll N^{-1/3}\) by D0.3, and \(|q'-v'|\le2\). \(\square\)

[PROVED] **D0.4 (centered pair count).** With D0.3, fix \(g\) for each \(x\) and the phase intervals starting at \(0\). Put
\[
 A_x=|\mathscr S_x|,\quad M_t=|\mathscr Q_t|e^2/4,\quad
 n_i(x)=\#\{q\in\mathscr S_x:s(q)\in I_i\}.
\]
Let \(P_t(x)\) count the ordered pairs \((q,v)\in\mathscr S_x^2\) in a common interval with
\(|q'-v'| B(q,v)^{2/3}>c_0N^{-67/200}\).
For \(x\in\mathcal R_t\),
\[
 \begin{aligned}
 A_x&=8\#(D_t\cap B(x,e)),\qquad M_t=8(12N-6)e^2/4,\\
 \sum_{i=1}^m \big(n_i(x)-M_t/m\big)^2
 &=P_t(x)-\frac{2M_t A_x-M_t^2}{m}+O(N^{2/5+o(1)}),\\
 (A_x-M_t)^2&\le m\sum_{i=1}^m \big(n_i(x)-M_t/m\big)^2 .
 \end{aligned}                                                     \tag{5}
\]
The error in (5) is nonnegative. Consequently
\[
 \sup_{x\in\mathcal R_t}
 \left(P_t(x)-\frac{2M_t A_x-M_t^2}{m}\right)\le N^{67/150+o(1)}
 \ \Longrightarrow\
 \sup_x \#(D_t\cap B(x,e))\le N^{39/100+o(1)}
 \ \Longrightarrow\
 (0,300/119)\subseteq\{\alpha:\alpha\text{ is a two-round exchange rate}\}. \tag{6}
\]

*Proof.* The true parity-ball identity M2a gives four projective lifts per state and the two signs give eight. Normalized Haar measure on \(S^3\) projects to probability area on \(S^2\). Rotation on the right by \(\exp(k\varphi)\) preserves the cap preimage and translates its phase, so its mass per interval is \(e^2/(4m)\). Expanding the squares in (5) subtracts the constant component exactly. By (4) the omitted pairs, including the diagonal, number \(O(A_xN^{o(1)})\). D2.5 gives \(A_x\le N^{2/5+o(1)}\). Cauchy–Schwarz gives the last inequality of (5).

Since \(2/5<67/150\), \(1/3+67/150=78/100\) and \(M_t\asymp N^{1/5}\), (5) gives the first cap bound on \(\mathcal R_t\). Its complement satisfies that bound by C1, since \(NeN^{-21/100}=N^{39/100}\). Put \(s'=119/300\). A cap of radius \(N^{-s'}\) is covered by \(O(N^{2(2/5-s')})\) critical caps. Its exponent is at most \(39/100+2(2/5-s')=s'\). For every \(\alpha<1/s'\), the two-round Gibbs sum at small depths is bounded by \(\sum_t 2^{-(1/\alpha-s')t+o(t)}<\infty\), using the eightfold stabilizer bound and \(2^{-L}\ll2^{-s't}\) for \(t\le\alpha L+O(1)\). The grid alphabet bounds the larger depths as in the single-scale Gibbs lemma. \(\square\)

[PROVED] **D0.4a.** Let \(z=k\), \(\omega_z=\tfrac16\sum_{y\in\{\pm i,\pm j,\pm k\}}\delta_y\), and let \(\sigma\) be probability area. For \(8\mid t\), the scalar control \(\widetilde A=2I\) and the tilted pole control \(\rho_t\) have respective fixed-source realizations
\[
 \nu_{t,\lambda}=6(2N-1-\lambda)\sigma+6\lambda\,\omega_z,\qquad
 \lambda=Q_t(2)=\sqrt N,\qquad
 \lambda=\int Q_t\,d\rho_t=1+3a\sqrt N/(t+3),\quad 0<a<1.
\]
Indeed their positive-degree pole moments are the corresponding moments of \(6\omega_z\) multiplied by \(\lambda\), by S6 of round 24. Both realizations have mass \(6(2N-1)\), whereas at \(e=N^{-2/5}\)
\[
 D_z(e)=e,\qquad
 \nu_{t,\lambda}(B(z,e))\ge\lambda\gg_a \frac{\sqrt N}{t+3}
 \gg N^{1/5+o(1)}=N^{o(1)}(1+NeD_z(e)).
\]
Here \(H(a')\ge1\) for \(a'\ne0\) and \(a'=k\) attains the minimum. Thus neither control satisfies the major-arc estimate used in (6). \(\square\)

[PROVED] **D0.5.** At \(e=N^{-2/5}\), let \(I_t(x)\) count singleton phase cells of width \(\asymp e\) modulo sign in the projective fixed-norm shell over \(B(x,e)\). Then
\[
 \begin{gathered}
 \sup_{D_x(e)\le N^{-21/100}}\#(D_t\cap B(x,e))
       \le N^{39/100+o(1)},\qquad
 \sup_x\#(D_t\cap B(x,e))\le N^{2/5+o(1)},\\
 \exists x_t\in D_t:\quad D_{x_t}(e)\asymp N^{-2/15},\qquad
       I_t(x_t)\gg N^{1/5},\\
 x\in\mathcal R_t,\quad b=e,\quad c\le c_1 N^{-41/600}
 \ \Longrightarrow\
 \sup_{\substack{|\pi(q)-x|\le e\\ y'\in S^3}}
 \#\{v\in\mathscr S_x:|q-v|\le b,\ |y'-v'|\le c\}
       \le N^{o(1)},\\
 \dim_K V\in\{0,2,4\},\qquad
 x\in\mathcal R_t,\quad\dim_K V=2,\quad
 \exists\,n\in V\ \text{a class-}g_0\text{ section normal}
 \ \Longrightarrow\ H_V\gg N^{-21/100}R'^{\min(g_0,8/5)} .
 \end{gathered}
\]
Here \(c_1>0\) is an absolute constant and \(q\in S^3\). The first line is C1 and D2.5, and gives every two-round rate \(\alpha<5/2\) by the Gibbs sum in D0.4. The singleton bound is D2.4. For the joint ball bound take \(u=b\) in (1) with diameters \(2b,2c\). The right side is \(O(c_1^6 N^3 e^7 N^{-41/100})=O(c_1^6N^{-21/100})\). Apply E5 as in (4). The last line is (3). \(\square\)

[OPEN] **D0.6.** With the actual single-norm lifts, intervals and ordered pairs of D0.3–D0.4, \(N=2^t\), \(e=N^{-2/5}\), \(m=\lceil N^{1/3}\rceil\),
\[
 \forall\epsilon>0\quad\exists C_\epsilon,t_\epsilon\quad\forall t\ge t_\epsilon:
 \qquad
 \sup_{\substack{x\in S^2\\D_x(N^{-2/5})>N^{-21/100}}}
 \left[P_t(x)-\frac{2M_t A_x-M_t^2}{\lceil N^{1/3}\rceil}\right]
 \le C_\epsilon N^{67/150+\epsilon}.
\]
