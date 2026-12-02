[PROVED] **Lemma D2.1.** Put \(C_t(x,e)=\#(D_t\cap B(x,e))\), \(N=2^t\), \(e=N^{-s}\), \(1/3<s\le2/5\), \(0\le\eta<s\). Uniformly along every sequence \((t,x_t)\) with \(t\to\infty\),
\[
 C_t(x_t,e)\ge N^{s-\eta-o(1)}
 \quad\Longrightarrow\quad D_{x_t}(e)\ge N^{2s-1-\eta-o(1)}.
\]
For every fixed \(c>0\), along the same sequence,
\[
 \inf_{\substack{w\in\mathcal O\setminus K\\ |R_wx_t-x_t|\le ce}}M(w)
 \ \ge N^{6s-2-2\eta-o(1)},\qquad \inf\varnothing=+\infty.
\]

*Proof.* C1 gives \(NeD_{x_t}(e)\ge N^{s-\eta-o(1)}-1\). For \(v=\operatorname{Im}w\), \(n_i=\sigma_i(\operatorname{nrd}w)\), \(h=|R_wx_t-x_t|\),
\[
 D_{x_t}(e)\le H(2v)(e+d_{x_t}(2v))
 =4|v|\,|v^\bullet|e+2\sqrt{n_1}\,|v^\bullet|h
 \le4\sqrt{M(w)}(e+h/2).
\]
Combine the inequalities. \(\square\)

[PROVED] **D2.2.** Let \(R'\asymp N^{1/4}\), \(a_0=-\log_{R'}e\), and let \(\lambda=R'^{-b},\rho=R'^{-a}\) denote the angular length and normalized transverse width in Lemma E1. For \(a=a_0\) the two conditions on \(b\) in E1 are
\[
 (8-2a_0)/3 < b\le a_0.
\]
For \(a_0=8/5+\mu\), \(0<\mu\le1/10\), the continuum certificate of \(\mathrm{thm{:}rate52}\) has
\[
 E_1=\frac85-\frac{2\mu}3,\qquad T=E_1+\frac{10\mu}{33}
 =\frac85-\frac{4\mu}{11},\qquad
 \frac45-\frac{7\mu}{11}\le g\le\frac85-\frac{7\mu}{3}
\]
for its maximizing section classes, with section radius \(R'^{1-g}\) up to constants. In its rank-three balance the deepest crossing offset exponent is \(y+2-2g\), the points-per-section exponent is zero and the balancing height exponent is \(y=g-2/5+\mu/11\). The rank-two balance satisfies \((1+1/10)(10/33)=1/3\). At \(a_0=8/5\) the limiting angular length and the cap radius both have exponent \(-8/5\) in base \(R'\). For \(0<a_0<8/5\), allowing every transverse exponent gives
\[
 \inf_{\substack{a\ge a_0,\ b\le (a+a_0)/2\\ 2a+3b>8}} [2(a-a_0)+b]
 =\frac{40-18a_0}{7}>a_0,\qquad
 (a_*,b_*)=\left(\frac{16-3a_0}{7},\frac{8+2a_0}{7}\right)
\]
as the limiting exponents for the box count. At \(e=N^{-2/5}\), for five points in an arc of length \(\lambda=Je\), \(J\ge1\), in the full transverse tube,
\[
 \left|N_{K/\mathbb Q}\det(w_1-w_0,\ldots,w_4-w_0)\right|
 \ll R'^8\lambda^3 e^2\ll J^3.
\]

*Proof.* E1 uses \(2a+3b>8\) and \(a_0+a\ge2b\). Thus \(a>(16-3a_0)/7\) and \(2(a-a_0)+b>(4a+8-6a_0)/3>(40-18a_0)/7\). For \(a_0<8/5\) take \(a\downarrow a_*\), \(b=(a+a_0)/2\). For the full transverse tube at \(e=N^{-2/5}\) the first embedding has difference widths \(O(R'\lambda^2),O(R'\lambda),O(R'e),O(R'e)\), and its second embedding has widths \(O(R')\). The bounds and the rank balances follow from E1 and the continuum verification in \(\mathrm{app{:}rate52}\). The determinant lattice is \(16^{-1}\mathbb Z[\sqrt2]\), with nonzero norm at least \(2^{-8}\). For one point in each participating cell there are zero ordered five-tuples of distinct points within any of those cells. \(\square\)

[FALSE: \(x=x_*,\,w_j=2^{t/4}u_j\)] **D2.3.** At \(4\mid t\), let \(e=N^{-2/5}\), \(w_j\in K^4\), \(u_j=w_j/2^{t/4}\), \(\pi(u)=u\mathbf k\bar u\). The conditions
\[
 \begin{gathered}
 |w_j|^2=|w_j^\bullet|^2=n_t,
 \qquad \#\{\pi(u_j)\}=\#\{w_j\},\qquad \pi(u_j)\in B(x,e),\\
 \#\{u_j\text{ in }I\}=1\quad(I\text{ in a partition of the Hopf phase into intervals of length }\asymp e),\\
 \det(w_{j_1}-w_{j_0},\ldots,w_{j_4}-w_{j_0})=0\quad(\forall j_0,\ldots,j_4),\\
 \sup_{P\subset\mathbb R^4\text{ affine plane}}\#\{w_j\in P\}\le3
 \end{gathered}
\]
imply
\[
 D_x(e)\le N^{-1/5+o(1)}
 \quad\lor\quad
 \exists w\in\mathcal O\setminus K:\ M(w)\le N^{2/5+o(1)},\quad |R_wx-x|\ll e.
\]

*Counterexample.* Let \(b^3-b-1=0\), \(b\in\mathbb R\), \(x_*=(b^2-1,b,1)/|(b^2-1,b,1)|\), \(g\in S^3\) with \(\pi(g)=x_*\). By rational stereographic parametrization choose \(g_t\in S^3\cap\mathbb Q^4\) with \(|g_t-g|<e^2/100\). Put
\[
 V_t=g_t\operatorname{span}_{\mathbb R}(1,\mathbf k,\mathbf j),\qquad
 m=\lfloor 2\pi/e\rfloor,\qquad I_l=[2\pi l/m,2\pi(l+1)/m).
\]
The points \(g_t\exp(\mathbf k\operatorname{mid}I_l)\) lie within \(e^2/100\) of the corresponding original core midpoints. Their Hopf images are within \(e^2/50\) of \(x_*\), and their phases, given by orthogonal projection onto \(g\operatorname{span}(1,\mathbf k)\), differ from \(\operatorname{mid}I_l\) by \(O(e^2)\). Hence each lies in a relatively open disc of \(V_t\cap S^3\) in its original phase cell and tube. The rational points are dense in this two-sphere by multiplication by \(g_t\) and stereographic parametrization of \(S^2\). Choose \(u_l\) successively in these rational discs, omitting every preceding Hopf fibre, every affine plane through three preceding points, and \(2^{-t/4}\mathcal O\). Each fibre and each such plane cuts the two-sphere in a closed set of empty interior. The last excluded set intersects its rational points in a finite set since \(\mathcal O\cap\mathbb Q^4\subset(\tfrac12\mathbb Z)^4\). Three distinct points of a sphere are affinely independent. Thus \(w_l=2^{t/4}u_l\in K^4\setminus\mathcal O\) satisfy the displayed hypotheses, with all five-point determinants zero in the single linear hyperplane \(V_t\). C1 gives \(D_{x_*}(e)\asymp N^{-2/15}\). D2.1's quaternion inequality gives \(M(w)\gg N^{8/15}\) whenever \(|R_wx_*-x_*|\ll e\). \(\square\)

[PROVED] **D2.4.** For \(e=N^{-s}\), \(1/3<s\le2/5\), \(e\le U\le1\), put \(T=U/e\), \(\mathcal A=\{x:D_x(e)\le U\}\), \(\mathcal A_r=\{x:\operatorname{dist}(x,\mathcal A)\le r\}\). Then
\[
 \#(D_t\cap\mathcal A_e)\ll NU^2T+(1+t)N^{1/2}e^{-1}(U^2T)^{1/2}.
\]
For some absolute \(c>0\), take \(U=c e^{1/3}\). Then
\[
 \sup_{x\in D_t\setminus\mathcal A_e}\#\big((D_t\setminus\mathcal A_e)\cap B(x,e)\big)\gg Ne^2,
 \qquad D_x(e)\asymp e^{1/3}\quad(x\notin\mathcal A_e).
\]
Throughout \(1/3<s\le2/5\) the same lower bound holds with states of exact depth \(t\) in distinct singleton phase cells of \(\pi^{-1}B(x,e)\) on \(\operatorname{nrd}=n_t\), for a phase partition of width \(\asymp e\) modulo sign. At \(s=2/5\) there exist \(\gg N^{1/5}\) such singleton cells in one cap at \(x\in D_t\) with \(D_x(e)\asymp N^{-2/15}\).

*Proof.* If \(p\in\mathcal A_{2e}\), some \(a\in R^3\) and \(y\in\mathcal A\) satisfy \(1\le H(a)\le T\), \(|p-y|\le2e\), \(d_p(a)\le d_y(a)+2e\le2U/H(a)\). There are \(O(h^3)\) projective directions in \(h\le H(a)<2h\) by D1.1. Their pairs of caps have area \(O((U/h)^2)\) each, so \(v:=\sigma(\mathcal A_{2e})\ll U^2T\). Let \(z=(0,0,1)\), \(f=\mathbf1_{B(z,e)}\), \(m_e=\int f\,d\sigma=e^2/4\), \(h=\mathbf1_{\mathcal A_{2e}}\). For the parity ball define \(S_tf=24^{-1}\sum_{g\in\mathcal G_t}f(g^{-1}\cdot)\). It factors through the Clifford projection, \(S_t1=q_t=2N-1\) and \(\|S_t\|_{L_0^2\to L_0^2}\le(1+t)\sqrt N\) by Ramanujan and the parity-ball recurrence. For every \(gz\in\mathcal A_e\), \(g B(z,e)\subset\mathcal A_{2e}\), and each state has four such projective lifts in \(\mathcal G_t\). Hence
\[
 \tfrac16 m_e\#(D_t\cap\mathcal A_e)
 \le \langle h,S_tf\rangle=q_t v m_e+\langle h-v,S_t(f-m_e)\rangle
 \le q_t v m_e+(1+t)\sqrt{N v m_e}.
\]
For \(U=c e^{1/3}\), \(U^2T=c^3\), giving \(\#(D_t\cap\mathcal A_e)\ll c^3N+(1+t)c^{3/2}N^{1/2+s}\). Fix \(c>0\) small enough that the count is less than \(3N\) for all sufficiently large \(t\). C1 gives \(D_x(e)\ll e^{1/3}\) everywhere.

Let \(\mathscr W_t=\{w\in\mathcal O:\operatorname{nrd}(w)=n_t\}\), \(R'=\sqrt{\sigma_1n_t}\asymp N^{1/4}\). For fixed \(C>0\),
\[
 P:=\#\{(w,w')\in\mathscr W_t^2:0<|w-w'|\le CeR'\}
 \ll N^{2+o(1)}e^3=N^{2-3s+o(1)}.
\]
Indeed, \(\mathscr W_t/\{\pm1\}\subset\mathcal G_t\): outside \(\mathfrak p=(\sqrt2)\) the elements are units, and at \(\mathfrak p\) the integral matrix has elementary-divisor exponents \(a,b\ge0\), \(a+b=t\), hence tree distance \(|a-b|\le t\) of parity \(t\). The full \(\{\mathfrak p\}\)-arithmetic group is \(\Gamma\). For distinct projective points the quotient \(\gamma=[w'w^{-1}]\) has \(\ell(\gamma)=2j\) for some \(0\le j\le t\). Write a numerator of \(\gamma\) as \(v=A+B_1\mathbf i+B_2\mathbf j+B_3\mathbf k\), with \(\operatorname{nrd}v=2^j\), \(r=(\sqrt2)^j\). Taking the sign near \(+1\) gives
\[
 0<u=r-A\ll e^2 r,\qquad |u^\bullet|\ll r,
 \qquad |B_i|\ll er,\quad |B_i^\bullet|\ll r.
\]
Here \(u=r|v/r-1|^2/2\) and \(u\ne0\) since \(\gamma\ne1\). As \(u\in\tfrac12R\), \(1/4\le |u u^\bullet|\ll e^2 2^j\). H3 therefore gives \(O(e^2 2^j)\) possibilities for \(u\) and \(O(e2^j)\) for \(B_1\). For fixed \((u,B_1)\), \(B_2^2+B_3^2=2^j-A^2-B_1^2\) has at most \(N^{o(1)}\) solutions by the binary divisor count in \(\mathrm{app{:}clifford}\) (one solution when the right side is zero). There are \(\ll N^{o(1)}e^3 2^{2j}\) eligible quotients. Each has \(24(2^{t-j+1}-1)\) ordered parity-ball pairs by the midpoint identity. Each projective pair has at most four signed lifts and opposite lifts of one projective point are at distance \(2R'\). Summing the geometric progression proves the estimate.

Now \(|D_t\setminus D_{t-1}|=6N\). Discard from these states all images of numerators occurring in the pairs above and all states in \(\mathcal A_e\). Since \(2-3s<1\), there remain \(\gg N\) states. Cover \(S^2\) by \(O(e^{-2})\) sets of chord diameter \(\le e\). One set contains \(\gg Ne^2\) remaining states. Take any of these as \(x\). In the projective Hopf preimage of \(B(x,e)\), a phase cell of width \(\le 2e\) has diameter \(O(e)\), since the distance to the core is \(O(e)\) and its normalized core projection has that phase range. Choose \(C\) larger than the diameter constant. The lift of each selected state of depth \(t\) has no other projective shell point in its cell. \(\square\)

[PROVED] **D2.5.** For \(1/3<s\le2/5\) one has
\[
 \sup_x C_t(x,N^{-s})\le N^{6/5-2s+o(1)}.
\]
For fixed \(0<\kappa<s/2\), define \(\mathcal F_t=\{x:C_t(x,N^{-s})>N^{s-\kappa}\}\) and \(\mathcal A_t=\{x:D_x(N^{-s})\le N^{2s-1-2\kappa}\}\). For all large \(t\),
\[
 \mathcal F_t\cap\mathcal A_t=\varnothing,\qquad
 (\mathcal F_t\subset\mathcal A_t)\ \Longleftrightarrow\ (\mathcal F_t=\varnothing).
\]

*Proof.* For fixed \(0<\mu\le1/10\), use \(O(N^{2(2/5+\mu/4-s)})\) spherical caps of radius \(cN^{-2/5-\mu/4}\) to cover the given cap. The Hopf preimage of each is contained in a tube of radius \(O(cN^{-2/5-\mu/4})\). A fixed small \(c>0\) allows \(\mathrm{thm{:}rate52}\) at depth \(t\), giving \(N^{2/5-\mu/11+o_\mu(1)}\) per tube. Take the limsup in \(t\) and then \(\mu\downarrow0\). The disjointness follows from \(C_t(x,e)\le N^{o(1)}(1+N^{s-2\kappa})\) on \(\mathcal A_t\). \(\square\)

[OPEN] **D2.6.** For the fixed order \(\mathcal O\) and the single orbit \(D_t\),
\[
 \exists\, 1/3<s<2/5,\quad 0<\kappa<\tfrac12(3s-1):\qquad
 \sup_{\substack{x\in S^2\\ D_x(N^{-s})>N^{2s-1-2\kappa}}}
 C_t(x,N^{-s})\le N^{s-\kappa}\qquad(t\gg1).
\]
