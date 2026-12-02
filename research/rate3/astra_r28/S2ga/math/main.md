[PROVED] For \(a=2/5,\ \eta=1/80,\ \tau=1/1280,\ N=2^t\), let \(C_t(h)=\sup_{x\in S^2}\#(D_t\cap B(x,h))\) in chord distance. Then
\[
                       C_t(N^{-a})\le N^{a-\tau+o(1)}
                                      =N^{511/1280+o(1)}.                 \tag{1}
\]
Indeed, put \(e=N^{-a}\) and use the signed numerators and phase of \(\mathtt{packets.md}\). Partition the phase circle into \(m=\lceil N^{1/3}\rceil\) equal intervals and subdivide each into \(\lceil 2\pi/(me)\rceil\) equal fine intervals \(F\) as in 26Y (1). Group consecutive \(F\)'s within each interval into packets of lengths between \(B/3\) and \(B=\kappa N^{-a+\eta}\), with the fixed \(\kappa\) of \(\mathtt{packets.md}\). This is possible for large \(t\) since \(e=o(B)\) and \(B=o(1/m)\). Let \(A_x\) count the signed numerators over \(B(x,e)\). For \(D_x(e)>N^{-201/1000}\), equations (1) of \(\mathtt{packets.md}\) and \(\mathtt{sections.md}\) give, uniformly,
\[
 \begin{aligned}
 \#(D_t\cap B(x,e)) &\le A_x\\
 &\ll N^{a-\eta}\,N^{15\eta/16+o(1)}+N^{a-\tau+o(1)}
 \ll N^{a-\tau+o(1)},\qquad \eta/16=\tau .
 \end{aligned}
\]
For \(D_x(e)\le N^{-201/1000}\), the integral level bound 24C C1 gives
\[
 \#(D_t\cap B(x,e))\ll N^{o(1)}(1+NeD_x(e))
 \ll N^{399/1000+o(1)},\qquad 399/1000<511/1280.
\]
In fact \(Y=4n_t y\in\mathfrak o^3\) for \(y\in D_t\), with \(|Y|=4n_t,\ |Y'|=4n_t'\), \(\mathfrak o=\mathbb Z[\sqrt2]\). For any \(0\ne v\in\mathfrak o^3\), \(\langle v,Y\rangle\) has first width \(O(n_t e(e|v|+|v\times x|))\) on the cap and conjugate width \(O(n_t'|v'|)\). This follows by resolving \(v\) along and perpendicular to \(x\) and using \(\langle y-x,x\rangle=-|y-x|^2/2\). Norm spacing bounds the number of levels by \(O(1+Ne|v'|(e|v|+|v\times x|))\). Each level is a plane on the fixed sphere with \(N^{o(1)}\) points by the binary norm argument of Appendix E, Lemma E5: for three spanning points the two integral differences have height \(N^{O(1)}\), giving after completing squares \(V^2+D U^2=M\), \(D\) totally positive, \(|\mathrm NM|\le N^{O(1)}\). For \(M\ne0\) the ideal divisors of \((M)\) in the quartic CM field and its bounded number of roots of unity give \(N^{o(1)}\) choices; \(M=0\) gives at most one. Taking the infimum in \(v\) proves the level bound. \(\square\)

[PROVED] Put \(0<d\le1/10,\ \beta=5/2+d,\ N=2^t=J^\beta,\ r=J^{-1},\ L=J^{d/4},\ z=e_3\). With probability area \(\sigma\), rotational Clifford group \(C\) and its averaging projection \(\Pi_C\), write
\[
 \begin{gathered}
 B_{x,h}=\Pi_C\mathbf1_{B(x,h)},\qquad m_h=h^2/4,\quad
 S_j=24^{-1}\sum_{g\in\mathcal G_j}g,\quad S_j1=q_j=2^{j+1}-1,\\
 A=\sum_{\mathfrak l\nmid2,\ L\le\mathrm N\mathfrak l\le2L}^{\mathfrak l\ {\rm prime}} H_{\mathfrak l},\qquad
 b=A1=J^{d/2+o(1)},\qquad P=A/b,\\
 K^{(v)}[S](x)=\frac{\langle B_{x,vr},A^2 S B_{z,r}\rangle}{b m_r},\qquad
 K=K^{(2)}[S_t],\qquad
 n=\lfloor(5/2)\log_2J\rfloor,\quad u=t-n,\quad H_d=\tfrac32(d-\tfrac1{768}),\\
 \Omega_t=\bigcup_{\substack{y\in\mathcal Y\\ K^{(3)}[S_uS_n](y)>J}}B(y,r),
 \qquad \mathcal Y\subset S^2\text{ maximal }r\text{-separated}\quad\text{(26Z (4))}.
 \end{gathered}
\]
For fixed \(v\in\{2,3,4\}\), uniformly on \(S^2\),
\[
 0\le K^{(v)}[S_t](x)\le K^{(v)}[S_uS_n](x)
 \le J^{1+H_d+o(1)}.                                                    \tag{2}
\]
Consequently, with
\[
 \begin{gathered}
 F=\mathbb Q(\sqrt2),\quad M_w=|\mathrm N_{F/\mathbb Q}\operatorname{nrd}w|,\quad
 \mathcal R=\{x: |R_wx-x|>4r\ \ (\forall w\in\mathcal O\setminus F,\ M_w\le4L^2)\},\\
 \mathcal U=\mathcal R\cap\{x:D_x(r)>J^{-1/2-3d/2}\},\qquad
 D_x(h)=\inf_{v\in\mathfrak o^3\setminus\{0\}}|v'|(h|v|+|v\times x|),
 \end{gathered}
\]
one has
\[
 \begin{gathered}
 \sup_{x\in\mathcal R}(a_t(x))_+\le J^{-1/4+d-1/512+o(1)},\\
 \boxed{\quad 0<d\le 1/768\quad\Longrightarrow\quad
 \mathrm{S2}(d):\ \sup_{x\in\mathcal R}(a_t(x))_+\le J^{-1/4-d/2+o(1)}.\quad}        \tag{3}\\
 (0,1921/768)\subseteq\mathfrak R_2,\\
 0<d<1/768\quad\Longrightarrow\quad
 \Omega_t=\varnothing,\quad
 \inf_{x\in S^2}\mathbb P_{\mathfrak l}\{R_wx\notin C\Omega_t\}=1
 \quad(\mathfrak l\nmid2,\ L\le\mathrm N\mathfrak l\le2L,\ t\gg_d1).
 \end{gathered}
\]
Indeed, cutting a tree walk of length \(t\) after \(u\) steps gives \(\mathcal G_t\subset\mathcal G_u\mathcal G_n\); each product in the image has at least 24 factorizations by inserting the Clifford stabilizer. Hence \(S_t\le S_uS_n\) on nonnegative functions. In \(A^2 S_u\) the rotation weights sum to \(b^2 q_u\). For \(S_n B_{z,r}\) the centres have measure \(\tfrac16\sum_{y\in D_n}\delta_y\) by the four lifts per state and the normalization \(1/24\). Each overlap after rotation and Clifford averaging costs at most \(m_r\) and requires distance \(\le(v+1)r\). Thus
\[
 K^{(v)}[S_uS_n](x)\le b q_u C_n((v+1)r)
 \ll_v b\,2^u(2^n)^{a-\tau+o(1)}
 \le J^{\,1+3d/2-5\tau/2+o(1)}.
\]
Here \(2^n\asymp J^{5/2}\), \(2^u\asymp J^d\); a \((v+1)r\)-cap is covered by \(O_v(1)\) caps of radius \(2^{-2n/5}\asymp r\) by disjoint half-radius packing. Since \(5\tau/2=1/512\), this proves (2). On \(\mathcal R\), 24B L4–L5 give \(K=q_t b m_{2r}+c_x\sqrt N\,a_t(x)\), \(c_x=1/6+o(1)\) uniformly. Use \(q_t b m_{2r}\ge0\), \(1+H_d-\beta/2=-1/4+d-1/512\), and the checked two-round reduction 24B P4. When \(H_d<0\), (2) at \(v=3\) gives the asserted empty union. \(\square\)

[PROVED] Let \(X_t=\mathcal U\cap\Omega_t\), \(\Omega_t^C=\bigcup_{c\in C}c\Omega_t\),
\[
 s=\lceil2/d-6\rceil-1,\qquad
 \delta_d=sd/4-1/4-d/2\ge1/4-9d/4\ge1/40.
\]
For \(x\in\mathcal U\),
\[
 P^s\mathbf1_{(\Omega_t^C)^c}(x)\ge1-J^{-\delta_d+o(1)}.                \tag{4}
\]
For the true parity ball the equivalence is
\[
 \mathrm{S2}(d)\quad\Longleftrightarrow\quad
 \left[
 \forall\xi>0\ \ \forall t\gg_{d,\xi}1\ \ \forall x\in X_t,\quad
 K(x)>J^{1+\xi}\ \Longrightarrow\
 P^s\mathbf1_{\Omega_t^C}(x)\ge J^{-\delta_d/2}
 \right].                                                               \tag{5}
\]
In (5) the set \(\{x\in X_t:K(x)>J^{1+\xi}\}\) is empty for \(d\le1/768,\ t\gg_{d,\xi}1\).

Indeed, write the distinct coset branches of \(P^s\) as rotations \(g^{-1}\) with probabilities \(\nu_s(g)\). The representatives have \(M_g\le(2L)^s\) by multiplication. The sum of squared walk multiplicities on the product of local trees counts closed walks of length \(2s\). In each coordinate match every step away from its root to the first return along the same edge. There are at most \((2s)!\) matchings, at most \(b\) choices at each opening, and one at each closing; by the primitive-sphere correspondence (24B L3),
\[
                     \sum_g\nu_s(g)^2\le (2s)!\, b^{-s}.
\]
If two branch centres at \(x\) are within \(4r\), a noncentral relative numerator \(w\) has \(M_w\le(2L)^{2s}\) and \(|R_wx-x|\le4r\). For \(v=2\operatorname{Im}w\in\mathfrak o^3\setminus\{0\}\), \(|v|\le2\sqrt{\operatorname{nrd}w}\), \(|v'|\le2\sqrt{(\operatorname{nrd}w)'}\), and \(|v\times x|=\sqrt{\operatorname{nrd}w}|R_wx-x|\). Thus \(D_x(r)\le12r(2L)^s=o(J^{-1/2-3d/2})\) since \(sd/4<1/2-3d/2\). The branch centres are therefore \(4r\)-separated on \(\mathcal U\).

By 26Z (4), \(\Omega_t^C\) is covered by \(O((1+t)^4 J^{1/2+d})\) balls of radius \(r\). Each contains at most one branch centre, so Cauchy–Schwarz gives
\[
 P^s\mathbf1_{\Omega_t^C}(x)
 \ll_s (1+t)^2 J^{1/4+d/2} b^{-s/2}=J^{-\delta_d+o(1)}.
\]
This proves (4) and excludes the consequent in (5) for large \(t\). Outside \(\Omega_t\), \(K\le J\) by cap inclusion in the defining net and \(S_t\le S_uS_n\). For \(D_x(r)\le J^{-1/2-3d/2}\), 26Z (2) gives \(K\le J^{o(1)}(1+NL^2rD_x(r))\le J^{1+o(1)}\). Finally \(q_t b m_{2r}=J^{1/2+3d/2+o(1)}=o(J)\); hence on \(\mathcal R\) the absence of values \(K>J^{1+\xi}\) eventually for each \(\xi>0\) is equivalent to (3)'s coefficient bound at that \(d\). This gives (5); the last emptiness follows from (2). \(\square\)

[OPEN] For \(1/768<d\le1/10\), is
\[
 \sup_{x\in X_t} K(x)\le J^{1+o(1)},\qquad
 (1+H_d)-1=\tfrac32(d-\tfrac1{768})
\]
valid for the true parity ball, with \(\sup\varnothing=0\)? At \(d=1/10\), \(s=13,\ \delta_d=1/40\), the equivalent same-depth implication is
\[
 \forall\xi>0\ \ \forall t\gg_\xi1\ \ \forall x\in X_t,\qquad
 K(x)>J^{1+\xi}\ \Longrightarrow\ P^{13}\mathbf1_{\Omega_t^C}(x)\ge J^{-1/80},
\]
equivalently \(\sup_{x\in\mathcal R}(a_t(x))_+\le J^{-3/10+o(1)}\).

[PROVED] In the positive summation in (2), the scalar data \(\sum_i p_i=bq_u\), \(p_i\ge0\), \(0\le c_i\le(2^n)^{a-\tau}\) alone give
\[
 \max_{(c_i)}\sum_i p_i c_i=bq_u(2^n)^{a-\tau}
 =J^{1+3(d-1/768)/2+o(1)}
\]
by taking every \(c_i=(2^n)^{a-\tau}\). Its excess exponent over \(1\) is positive precisely for \(d>1/768\); at \(d=1/10\) it equals \(379/2560\). For the escape estimate (4) alone, \(\mathtt{transport.md}\) (3) gives a positive commuting countermodel at every \(0<d\le1/10\). \(\square\)
