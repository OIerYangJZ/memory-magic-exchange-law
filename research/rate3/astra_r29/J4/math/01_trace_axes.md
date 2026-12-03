[PROVED] Let \(n\ge1,\ N=2^n,\ A=\mathbb Z[\pi],\ \pi=\sqrt2,\ e=1+\pi,\ m_n=\pi^ne^{n\bmod2},\ R_\pm=\sqrt{m_n^\pm}\asymp N^{1/4}\). Write \(\mathcal W_n\) for the exact-depth projective shell, \(M=|\mathcal W_n|\asymp N\). For \(T\in A,\ T^+\ge0\), put \(d=4m_n-T^2\) and
\[
 B(T,y)=\left(\frac{T-y_1-y_2+y_3}{2},
              \frac{y_1-y_3}{\pi},\frac{y_2-y_3}{\pi},y_3\right).
\]
For \(d\) totally positive define the finite set
\[
 Y_T=\{y\in A^3:y\cdot y=d,\ B(T,y)\in A^4\setminus\pi A^4\}.
\]
Take \(Y_T=\varnothing\) otherwise. For \(x=\operatorname{Ad}_g v,\ v\in S^2,\ C=gH_v,\ 0<h<1\), define
\[
 t=\frac{T^+}{2R_+},\qquad b=\frac{y^+}{2R_+},\qquad
 s=|b|,\qquad \omega=b/s,\qquad
 X_v(t,b)=(t^2-s^2)v+2(b\cdot v)b+2t\,b\times v,
 \qquad \ell=\sqrt{\frac{1+x\cdot X_v(t,b)}2}.
\]
With \(e_T=(1+\mathbf1_{T=0})^{-1}\) and \([t+b]\) denoting the projective unit quaternion,
\[
\begin{aligned}
 \sum_{w\in\mathcal W_n}F(w)
   &=\sum_{T^+\ge0} e_T\sum_{y\in Y_T}F([t+b]),\\
 \mathbf1_{T_h(C)}([t+b])
   &=\mathbf1_{\{|X_v(t,b)-x|\le 2h\sqrt{1-h^2/4}\}},\\
 P_vD_{n,h}(g)
   &=\frac1{M\,m(B_h)}\sum_{T^+\ge0}e_T\sum_{y\in Y_T}
          L_h\!\left(\sqrt{(1+x\cdot X_v(t,b))/2}\right),\\
 L_h(\ell)&=
 \begin{cases}
 (2/\pi_{\rm circ})\arccos((1-h^2/2)/\ell),&\ell\ge1-h^2/2,\\
 0,&\ell<1-h^2/2 .
 \end{cases}
\end{aligned}                                                    \tag{1}
\]
Here \(m\) is probability Haar measure, \(B_h\) the projective chordal \(h\)-ball at \(1\), \(K_h=\mathbf1_{B_h}/m(B_h)\), \(\mu_n=M^{-1}\sum_w\delta_w,\ D_{n,h}=\mu_n*K_h\). For \(n=4m,\ S=2^m,\ T=2S-u,\ u\equiv1\bmod\pi,\ T^+>0,\ d\gg0\) (totally positive), the inner sum in (1) is exactly
\[
 \sum_{\substack{z\in A\\ |z^\pm|\le\sqrt{d^\pm}}}
 \ \sum_{\substack{\beta=a+ib\in A[i]\\
    \beta\bar\beta=u(4S-u)-z^2\\
    a\equiv b\equiv z\bmod\pi\\ T-a-b+z\equiv0\bmod2}}
 F\!\left(\left[\frac{T^++a^+i+b^+j+z^+k}{2S}\right]\right)
 \quad\text{for the first identity},                              \tag{2}
\]
with \(d=u(4S-u)\). Each \(z\) has \(\le N^{o(1)}\) summands.

*Proof.* In the order basis \(1,U,V,UV\), \(U=(1+i)/\pi,\ V=(1+j)/\pi\), \(B(T,y)\) gives the coefficients of \(w=(T+y_1i+y_2j+y_3k)/2\). Thus \(\operatorname{nrd} w=m_n\), and \(w\notin\pi\mathcal O\) is equivalent to the displayed primitivity condition. By checked R4 (A1), divide an integral \(w\) of norm \(m_n\) on the left \(n\) times by factors \((UV)^a(1+U)\), \(0\le a\le2\), of norm \(\pi e\). Each has a one-\(T\) representation. The remainder has norm \(e^{-2\lfloor n/2\rfloor}\). Multiplication by \(e^{\lfloor n/2\rfloor}\) gives a norm-one Clifford lift by R4 (K1). Thus the projective depth is \(\le n\), and a numerator divisible by \(\pi\) has depth \(\le n-2\) by division by \(\pi\) and the same argument. If an integral primitive \(w\) had depth \(l<n\), Appendix E supplies \(w'\in\mathcal O\) of norm \(m_l\) with the same projective image. Hence \(w=cw'\) with \(c\in\mathbb Q(\sqrt2)^\times\) by a nonzero coordinate. Then \(c^2=m_n/m_l\) forces \(v_\pi(c)=(n-l)/2>0\) and all odd valuations zero. This contradicts primitivity. The only scalar shell image has depth zero. The two signs coincide projectively and exactly one has positive trace when \(T\ne0\).

Quaternion multiplication gives \(\operatorname{Ad}_{t+b}v=X_v(t,b)\). Write \(q'=\bar g(t+b)\), so \(|\operatorname{Ad}_{q'}v-v|=|q'v-vq'|=2|P_{\langle1,v\rangle^\perp}q'|\). Thus the length of the projection of \(t+b\) into the plane of \(C\) is \(\ell\), and its inner product with a lift of the core at arclength \(\phi\) equals \(\ell\cos(\phi-\phi_0)\). Projective chordal distance \(\le h\) is equivalent to absolute inner product \(\ge1-h^2/2\), giving both the indicator and the probability arclength \(L_h(\ell)\). For (2), \(T\) is a unit modulo \(\pi\), so divisibility of \(w\) by \(\pi\) is impossible by reduced trace. At fixed \(T,z\) the other coordinates lie in an affine two-plane, hence E5 bounds the binary-norm count, including \(\beta=0\). \(\square\)

[PROVED] For each \(z\) in (2) write \(d-z^2=E+\sqrt2 F\) with \(E,F\in\mathbb Z\). For any weight \(W\) on \(A[i]\) (including the congruences and the axis kernel of (1)), let
\[
 S_z(W)=\sum_{\beta\in A[i],\ \beta\bar\beta=d-z^2} W(\beta).
\]
If \(E=F=0\) then \(S_z(W)=W(0)\). If \(E+\sqrt2 F\ne0\) is not totally positive or \(F\) is odd, then \(S_z(W)=0\). Otherwise put \(H=F/2,\ D=E^2-8H^2\). With complex conjugation on \(\mathbb Z[i]\),
\[
\begin{split}
 S_z(W)={}&\mathbf1_{H=0}\sum_{p\in\mathbb Z[i],\ p\bar p=E}W(p)\\
 &+\sum_{\substack{(V,G)\in\mathbb Z^2\\V^2+8G^2=D\\Q=(E+V)/4\ \in\mathbb Z_{>0}}}
 \ \sum_{\substack{q\in\mathbb Z[i],\ q\bar q=Q\\
                 (H+iG)q\in Q\mathbb Z[i]}}
 W\!\left(\frac{(H+iG)q}{Q}+\sqrt2\,q\right).
\end{split}                                                        \tag{2a}
\]
For the first identity of (1) take \(W(a+ib)\) equal to the order and primitivity indicator at \((T,a,b,z)\) times \(F_0([(T+a i+b j+z k)^+/(2R_+)])\), for any test function \(F_0\). For the projected density take the same indicator times \(L_h(\ell)/(M m(B_h))\). In both cases sum (2a) over \(z,T\) with weight \(e_T\). For the integer columns of \(\mathtt{trace\_axes.csv}\),
\[
 \begin{gathered}
 n\in\{8,16,24,32,40\},\quad S=2^{n/4},\quad
 j=\max\{l\ge0:l\in\mathbb Z,\ (3+2\sqrt2)^l\le S\},\\
 u_a+\sqrt2 u_b=(3-2\sqrt2)^j,\qquad T=2S-u_a-\sqrt2 u_b,\qquad h=4N^{-3/8},\\
 (\mathtt{trace\_words},\mathtt{pole\_tube\_words})
 =\sum_{y\in Y_T}\big(1,\mathbf1_{(d-y_3^2)^+\le S^2(4h^2-h^4)}\big).
 \end{gathered}
\]

*Proof.* Write \(\beta=p+\sqrt2 q\) uniquely with \(p,q\in\mathbb Z[i]\). The equations are \(p\bar p+2q\bar q=E\), \(2\Re(p\bar q)=F\). For \(Q=q\bar q>0\) write \(p\bar q=H+iG\). Then
\[
 G^2=Q(E-2Q)-H^2,\qquad (4Q-E)^2+8G^2=D.
\]
Conversely the integrality condition in (2a) recovers the unique \(p\), with \(p\bar q=H+iG\) and \(p\bar p=E-2Q\). The case \(q=0\) is the first sum. Nonzero relative norms are positive at both real places.

For \(W=1\), each \(V+2G\sqrt{-2}\) divides \(D\) in \(\mathbb Z[\sqrt{-2}]\), and each \(q\) divides \(Q\) in \(\mathbb Z[i]\). Both rings are norm Euclidean by rounding the two coefficients, with norm errors at most \(3/4\) and \(1/2\). Each has at most four units, and each rational prime has at most two irreducible factors counted with multiplicity by taking norms. The number of element divisors of \(m>0\) in either ring is at most \(4\prod_{p^a\parallel m}(2a+1)^2\ll_\epsilon m^\epsilon\), since \((2a+1)^2\le p^{\epsilon a}\) for all sufficiently large primes and the finitely many other primes cost a bounded factor at fixed \(\epsilon\). Here \(D,Q,E\le N^{O(1)}\), as both places of \(d-z^2\) have size \(O(\sqrt N)\). Thus \(S_z(1)\le N^{o(1)}\). \(\square\)

[PROVED] Fix \(h\asymp N^{-3/8}\). Let \(C\) be any projective great circle, \(s(w)=|\operatorname{Im}q|\) for either unit lift \(q\) of \(w\). Uniformly for \(h\le S'\le1/8\),
\[
\begin{aligned}
 Q(S',C)&=\#\{w\in\mathcal W_n\cap T_h(C):S'\le s(w)\le 2S'\}\\
 &\ll N^{o(1)}(1+(S')^{-1/3})
       (1+\sqrt N(S')^2+\sqrt{S'/h})\\
 &\ll N^{o(1)}\big(N^{1/8}+\sqrt N(S')^{5/3}
                              +N^{3/16}(S')^{1/6}\big),\\
 \#\{w\in\mathcal W_n:s(w)\le h\}&\ll N^{1/8+o(1)} .
\end{aligned}                                                       \tag{3}
\]
In particular if \(0<\delta<1/20\), the words with \(s(w)\le N^{-3/40-\delta}\) contribute
\[
 \ll N^{1/8-5\delta/3+o(1)}
 \quad\text{to }\ \sup_{g,v} P_vD_{n,4N^{-3/8}}(g).                 \tag{4}
\]

*Proof.* Distinct \(t=T^+/(2R_+)\) are separated by \(\Delta=cN^{-1/2}\), since \(|(T-T')^-|\le4R_-\) and \(|\mathrm N(T-T')|\ge1\). The same separation applies to each normalized imaginary coordinate at conjugate modulus \(\le1\) after normalization by \(2R_-\) there. For \(s\le h\) there are \(O(1+\sqrt N h^2)\) possible \(t\), and \(O(1+\sqrt N h)\) possible \(y_3^+/(2R_+)\) per \(t\). Apply E5.

For \(s\asymp S'\), take the lift with \(t>0\), and parametrize the lifted core \(q_C(\phi)\) so that \(\operatorname{Re}q_C(\phi)=B\cos\phi\), \(0\le B\le1\). If \(|q_C(\phi)-q|\le h\), then \(1-\operatorname{Re}q_C(\phi)=|q_C(\phi)-1|^2/2\), giving
\[
 |B\cos\phi-t|\ll S'h,\qquad B\ge1-O((S')^2+h^2),\qquad
 |\phi|\ll S'\pmod {2\pi_{\rm circ}} .
\]
Here \(B\gg1\), since \(t\ge\sqrt{15/16}\) and \(h=o(1)\). Set \(E=C_0S'h\) with a sufficiently large fixed \(C_0\), and \(u=B-t\). The allowed phases lie on \(O(1)\) intervals of total length \(L_t\ll \sqrt E\) for \(-E\le u\le2E\), and \(L_t\ll E/\sqrt u\) for \(u>2E\), by \(1-\cos\phi\asymp\phi^2,\ |\sin\phi|\asymp|\phi|\) there. For \(-E\le u\ll(S')^2\), summing over \(\Delta\)-spaced \(u\), the first range costs \(O((1+E/\Delta)\sqrt E)\). In the second range the first term and the integral of the decreasing majorant give \(O(\sqrt E+\Delta^{-1}ES')\). Consequently
\[
 \sum_t L_t\ll\sqrt E+\Delta^{-1}ES',
 \qquad
 \sum_t(1+L_t/h)\ll1+\sqrt N(S')^2+\sqrt{S'/h}.
\]
For each \(t\) this covers the points by \(O(1+L_t/h)\) normalized balls of radius \(O(h)\). A nonempty ball in the trace section is contained in its \(O(h)\)-ball about a sampled point. In the imaginary sphere of normalized radius \(s\), its two tangential widths are \(O(h)\), and its radial width is \(O(h^2/s)\) by \((b-b_0)\cdot b_0=-|b-b_0|^2/2\). In numerator units the convex three-volume in the section is \(O(R_+^3h^4/s)\). The scalar hyperplane has a fixed primitive normal of height \(\asymp1\). F2 and E5 bound occupancy by \(N^{o(1)}(1+R_+^2(h^4/s)^{1/3})\ll N^{o(1)}(1+s^{-1/3})\). This proves (3). Finally \(L_h(\ell)\ll h\), \(m(B_h)\asymp h^3\). Sum (3) over \(O(\log N)\) dyadic intervals and divide by \(Mh^2\asymp N^{1/4}\) for (4). \(\square\)

[PROVED] Let \(P\mu=\int(\operatorname{Ad}_u)_*\mu\,dm(u)\). For \(h\asymp N^{-3/8}\),
\[
 \sup_C(P\mu_n)(T_h(C))\le N^{o(1)}h^2,\qquad
 \sup_{g,v}P_vPD_{n,h}(g)\le N^{o(1)} .                            \tag{5}
\]

*Proof.* Under \(P\), a scalar value \(t\) of mass \(m_t\) becomes the uniform probability on the directions \(\omega\) multiplied by \(m_t\). Choice of the third imaginary coordinate followed by E5 gives
\[
 m_t\le N^{o(1)}(N^{-1}+N^{-1/2}s),\qquad s=\sqrt{1-t^2}.
\]
Let \(s_0=N^{-1/2}/h\). For \(s\ge s_0\), assign disjoint scalar intervals \([t,t+\Delta/2]\), where \(\Delta=cN^{-1/2}\) as above. On each, \(s'\asymp s\) since \(\Delta\ll s_0^2\), and at fixed direction the displacement of the corresponding unit lifts is \(O(\Delta/s)=O(h)\). Haar disintegration is a constant times \(s'\,dt'\,d\omega\), by spherical coordinates. The assigned interval has Haar mass \(\gg s\Delta\). Summing the comparison at fixed directions bounds the contribution by \(N^{o(1)}m(T_{O(h)}(C))\ll N^{o(1)}h^2\) using \(O(h^{-1})\) balls.

For \(s\le h\) use (3) divided by \(M\). For \(h\le s\asymp S'\le s_0\) the core intervals have total length \(O(\sqrt{S'h})\), and each of \(O(\sqrt{S'/h})\) balls of radius \(O(h)\) captures \(O((h/S')^2)\) of uniform spherical area in the imaginary coordinates. Thus the fraction meeting the tube is \(O((h/S')^{3/2})\). The bin contributes
\[
 N^{o(1)}(1+\sqrt N(S')^2)(N^{-1}+N^{-1/2}S')(h/S')^{3/2}
 \ll N^{o(1)}(N^{-1}+N^{-1/2}h+(hs_0)^{3/2})\ll N^{o(1)}h^2 .
\]
There are \(O(\log N)\) bins. Since \(K_h\) is central, \(PD_{n,h}=(P\mu_n)*K_h\). Integrate \(L_h(\ell)\ll h\mathbf1_{T_h(C)}\) as in (1). \(\square\)

[PROVED] For either control \(\widetilde A=2I,\rho_n\), let \(\nu_*\) be any probability normalization of a positive lift. For \(8\mid n,\ h=4N^{-3/8}\),
\[
 \max\big(\|P_k((P\nu_*)*K_h)\|_\infty,\
          \|P_k(((I-P)\nu_*)*K_h)\|_\infty\big)
       \gg (n+3)^{-1}N^{1/4}.                                       \tag{6}
\]
*Proof.* The checked S4be pole bounds give \(\nu_*(H_k)\gg(n+3)^{-1}N^{-1/2}\). For \(q\in H_k\) and \(g=1\), \(\ell=1,\ L_h(1)\asymp h\). The left hand side is at least \(\tfrac12 P_k(\nu_* *K_h)(1)\) by the triangle inequality, hence \(\gg h^{-2}\nu_*(H_k)\). \(\square\)
