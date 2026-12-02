[PROVED] **Lemma (congruence classes of latitude differences).** Set \(N=2^t,\ q=2N-1,\ J_C=N^{4/11}\). Take a prime \(\ell\equiv1\pmod8\) outside the finite exceptional set of round 22, D1.3d, and a prime \(\mathfrak l\) of \(\mathbb Z[\sqrt2]\) over \(\ell\). Write \(r_p=p_3\bmod\mathfrak l\), \(h=r_p-r_{p'}\), \(T(h)=2\mathbf1_{h=0}+\mathbf1_{h=2}+\mathbf1_{h=-2}\), \(V(h)=1-T(h)/2\). For \(F\colon\mathbb F_\ell\to\mathbb R\), let
\[
 M_x(F)=\tfrac1{36}\sum_{p,p'\in D_t} F(h)H_{J_C}(x\cdot p,x\cdot p'),\quad
 C(F)=\tfrac1{36}\sum_{p,p'\in D_t}F(h),\qquad S(x)=M_x(1)-q^2 .
\]
Let \(R_x(F)\) be the corresponding sum with exactly the restrictions and weights of round 24C, R1, so \(R_x(1)=R_t(x)\). There exist \(c,\epsilon>0\) such that for every sufficiently large \(t\) and every such \(\ell\le N^\epsilon\),
\[
 \sup_x\big[R_x(V)-(1-2/\ell)q^2\big]\le-cq^2/\ell^2,\qquad
 \inf_x\big[R_x(T/2)-(2/\ell)q^2\big]\ge cq^2/\ell^2 .
\]
For all such primes without the size restriction,
\[
 0\le S(x)\le\tfrac\ell4\big(M_x(T)-C(T)\big).
\]
*Proof.* The compact kernel minus one and the residue kernel \(T(h)-4/\ell\) are Gram matrices. Their entrywise product summed over pairs is nonnegative by repulsion.md, (9). The exact local sphere count and congruence equidistribution in that file, (5)–(7), give
\[
 M_x(T-4/\ell)\ge C(T-4/\ell)
 =q^2\left[(6-16/\ell)/(\ell+1)^2+O(e^{-c_0t}\ell)\right].
\]
Use \(M_x(V)-(1-2/\ell)q^2=(1-2/\ell)S(x)-M_x(T-4/\ell)/2\) and the complementary equality for \(T/2\). K2 and R1 give \(0\le S(x)\ll(1+t)^2N^{19/11}\) and \(0\le M_x(F)-R_x(F)\le N^{16/11+o(1)}\) for \(0\le F\le1\). Take \(0<\epsilon<\min(3/22,c_0/(4\log2))\). The identity (9) gives the last inequality after rearrangement. \(\square\)

[PROVED] **Lemma 1 (cyclic gaps, with multiplicities).** Let \(B\ge1\), \(0\le y_1\le\cdots\le y_B<1\), \(y_{i+B}=1+y_i\), and \(d_{ik}=y_{i+k}-y_i\). For \(0<v<1/2\) put
\[
 C(v)=\sum_{i=1}^B\left[
 \sum_{1\le k\le Bv}(d_{ik}-v)_+
 +\sum_{Bv< k<B}(v-d_{ik})_+\right],\qquad
 T_v(s)=(v-\|s\|_{\mathbb R/\mathbb Z})_+ .
\]
For every real even \(C^2\) kernel \(K\) of period one,
\[
\begin{aligned}
 \sum_{i,l}T_v(y_i-y_l)-B^2v^2
    &=\{Bv\}(1-\{Bv\})+2 C(v),\\
 \sum_{i,l}K(y_i-y_l)-B^2\widehat K(0)
    &=B^2\sum_{a\in\mathbb Z\setminus\{0\}}\widehat K(aB)
       +2\int_0^{1/2} K''(v) C(v)\,dv .
\end{aligned}                                                    \tag{1}
\]
*Proof.* For \(1\le k<B\), \(\sum_i d_{ik}=k\) by telescoping. For \(k\le Bv\),
\[
 \sum_i(v-d_{ik})_+=Bv-k+\sum_i(d_{ik}-v)_+ .
\]
For \(d\in[0,1]\), \(T_v(d)=(v-d)_++(v-1+d)_+\). Reversing the ordered pairs interchanges the two terms for \(k\ne0\), including coincident angles at distinct indices. Thus the first sum in (1) is \(Bv+2\sum_{k=1}^{\lfloor Bv\rfloor}(Bv-k)+2C(v)-B^2v^2\). At the nodes \(i/B\) all crossing terms vanish. Since \(K'(1/2)=0\),
\[
 K(s)=K(1/2)+\int_0^{1/2}K''(v)T_v(s)\,dv .
\]
Subtract the sum on the nodes \(i/B\), then use their finite Fourier sum. \(\square\)

[PROVED] **2.** Take \(N=2^t,\ J=N^{5/13},\ M=\lfloor J\rfloor,\ H=\lfloor M/16\rfloor\ge1,\ 0\le j\le j_*=\lfloor M(3^{-1/2}+J^{-1})\rfloor\). In \(A_j=\{p\in D_t:j/M\le p_3<(j+1)/M\}\) order the \(B=B_j\) values \(y_p=4\arg(p_1+ip_2)/\pi\pmod1\), breaking ties lexicographically in \((p_3,p_1,p_2)\). Set
\[
 k_H(v)=H^{-1}\sum_{h\in\mathbb Z}f(h/H)e^{2\pi i h v},\qquad
 \mathcal A_j=H^{-1}\sum_{h\ne0}f(h/H)\left|\sum_{p\in A_j}e^{2\pi ih y_p}\right|^2
\]
with \(f\) from round 24 A, F4. Write \(P_j^*\) for G3's sum on \(\mathcal R_j\), and \(C_j\) for \(C\) in (1), with \(C_j=0\) on an empty band. Uniformly in \(j\),
\[
\begin{aligned}
 P_j^*-B_j^2/H
   &= 2\int_0^{1/2}(k_H'')_+ C_j
      -2\int_0^{1/2}(-k_H'')_+ C_j
      +O(N^{79/104+o(1)}),\\
 \mathcal A_j
   &= B_j^2 H^{-1}\sum_{a\ne0} f(aB_j/H)
      +2\int_0^{1/2} k_H'' C_j .
\end{aligned}                                                       \tag{2}
\]
The lattice term is defined as zero for \(B_j=0\), vanishes for \(B_j>7H/4\), and is \(O(H)\) otherwise. For \(T_v\), the centered sum restricted to distinct folded angles is exactly
\[
 \sum_{i,l:\,y_i\ne y_l}T_v(y_i-y_l)-B^2v^2=-v\sum_y m_y^2+\{Bv\}(1-\{Bv\})+2C_j(v),\qquad
 m_y=\#\{p\in A_j:y_p=y\}.
                                                                    \tag{3}
\]
*Proof.* Use (1), \(\widehat k_H(0)=1/H\), \(0\le f\le1\), \(\operatorname{supp} f\subset[-7/4,7/4]\), and round 24 A, G3. In (3) delete all equal-angle contributions, each of weight \(v\). In particular \(C_j\ge0\); both curvature integrals in (2) are nonnegative. \(\square\)

[PROVED] **3.** Put \(m=\lceil N^{3/8}\rceil\). With indices cyclic and the points of each band ordered as in Lemma 1, define
\[
 X_j=\sum_{i=1}^{B_j}\sum_{m<k<B_j}(1-H d_{ik})_+,\qquad
 X_j^*=\sum_{i=1}^{B_j}\sum_{m<k<B_j}
       \mathbf1_{(p_i,p_{i+k})\in\mathcal R_j}(1-H d_{ik})_+ .
\]
Uniformly in the bands, for large \(t\),
\[
 0\le X_j-X_j^*\le N^{79/104+o(1)},\qquad
 0\le X_j\ll \mathcal A_j,\qquad
 \sup_{x\in S^2}\#(D_t\cap B(x,J^{-1}))
 \ll m+1+\sqrt{\max_j X_j^*+N^{79/104+o(1)}} .                 \tag{4}
\]
*Proof.* Each positive summand has \(d_8(\phi_{p_i}-\phi_{p_{i+k}})\le\pi/(4H)\). The unweighted deletion counts in G3 (F4, G1, Q4 on its inner angular range, G2) bound the number of omitted ordered pairs on this range by \(N^{79/104+o(1)}\); every weight is at most one.

Partition \(\mathbb R/\mathbb Z\) into \(H\) half-open cells of length \(1/H\). Write \(n_l\) for the occupancy of the two consecutive cells centered jointly at \(l/H\), \(0\le l<H\). A positive summand with first point in the left cell gives \(n_l>m\). Hence
\[
 X_j\le\sum_l n_l^2\mathbf1_{n_l>m}.
\]
For \(b=\lfloor H/4\rfloor\), let
\[
 F_b(s)=b^{-2}\Big|\sum_{a=0}^{b-1}e^{2\pi i a s}\Big|^2,qquad
 g(s)=\sum_i F_b(s-y_i)-B_j/b.
\]
Since \(F_b(s)\ge 4/\pi^2\) for \(\|s\|\le1/H\) and \(B_j/b\le N^{3/13+o(1)}=o(m)\) by round 24 A, C1, one has \(g(l/H)\gg n_l\) whenever \(n_l>m\). Discrete Parseval, \(2(b-1)<H\), and \(f|_{[-1,1]}=1\) give
\[
 \sum_l |g(l/H)|^2
  =\frac{H}{b^2}\sum_{0<|h|<b}(1-|h|/b)^2
       \Big|\sum_i e^{2\pi i h y_i}\Big|^2\ll\mathcal A_j .
\]
If a closed folded arc of length \(\le1/(2H)\) contains \(n\) entries, sort them along that arc, choosing its lift to \(\mathbb R\). At least \(\binom{(n-m)_+}{2}\) forward pairs have cyclic index difference \(>m\) and each contributes \(\ge1/2\). Thus \(n\le m+1+2\sqrt{X_j}\). After a Clifford permutation the least absolute coordinate of any center is its third. The cap meets \(O(1)\) bands after reflection across the equator. Its azimuths in each reflected or unreflected part lie within \(2/J\) of the corresponding center azimuth by the spherical metric (round 24 A, C2). Their folded arc length is \(\le16/(\pi J)<1/(2H)\). Summation gives (4). \(\square\)

[PROVED] **4.** For \(v=1/H\), the statistic \(X_j\) is zero whenever every arc of length \(v\) has occupancy \(\le m\). For positive measures \(\eta\) of mass \(B\) its extension in mass coordinates is
\[
 X_m(\eta)=\int_0^B\int_m^B
   \big[1-H(Y(s+k)-Y(s))\big]_+\,dk\,ds
 \quad (B>m),\qquad Y(s+B)=Y(s)+1,
\]
where \(Y\) is a nondecreasing quantile lift. An atom of mass \(a>m\) contributes at least \((a-m)^2/2\). For the two pole controls \(\widetilde A=2I,\rho_t\), take their measures \(6\mu^*\) in round 24 A, C7, restrict to \(A_0\)'s latitude interval, and fold the azimuth. Along \(8\mid t\) the resulting single atom at zero has mass at least \(4b_t\), where respectively
\[
 b_t=\sqrt N,\qquad b_t=1+3c\sqrt N/(t+3)\quad (0<c<1).
\]
Thus \(X_m(\eta)\gg_c N/(t+3)^2\) for both controls. Indeed an interval of length \(a\) with constant quantile supplies all ordered real index pairs in a triangle of area \((a-m)^2/2\). For counting measure and integer \(1\le m<B\), integration on each pair of unit index cells gives
\[
 X_m(\eta)=X_j+\tfrac12\sum_i(1-Hd_{im})_+.
\]
The cells at index difference \(m\) contribute half their area; all cells at index differences \(m<k<B\) contribute their full area. \(\square\)

[PROVED] **5.** There are unit-weight angle configurations with \(B\asymp N^{8/13}\), all angles distinct, for which
\[
 X_j=0,\qquad
 \mathcal A_j\gg N^{21/26},\qquad \frac{21}{26}>\frac{10}{13}.
\]
Indeed take \(B=\lfloor N^{8/13}\rfloor\), \(\epsilon=N^{-1/52}\), \(F(y)=y+(\epsilon/2\pi)\sin(2\pi y)\) on \([0,1]\), and \(y_i=F^{-1}((i-1/2)/B)\). An arc of length \(1/H\) contains at most \((1+\epsilon)B/H+2<m\) entries for large \(N\). The quantile quadrature error for \(e^{2\pi i y}\) in the unnormalized sum is at most its total variation \(2\pi\). Hence \(\sum_i e^{2\pi i y_i}=B\epsilon/2+O(1)\), and the \(h=1\) term gives the assertion. \(\square\)

[PROVED] **5a.** Set \(J_C=N^{4/11},\ e=1/J_C,\ h_t=\lfloor t/22\rfloor,\ \rho=N^{-15/44}\),
\[
 D_x(e)=\inf_{0\ne a\in\mathbb Z[\sqrt2]^3}|a|\,|a^\bullet|(e+|a\times x|/|a|),\qquad
 \mathcal M_t=\{d(x,D_{h_t})\le\rho\}\cup\{D_x(e)\le N^{-3/11}\}.
\]
For either scalar control \(\mu^*=(q-b_t)\sigma+(b_t/6)\sum_{i=1}^3(\delta_{e_i}+\delta_{-e_i})\) of 4, and any positive measure on \(S^2\times\mathbb F_\ell\) with marginal \(\mu^*\), define \(M_x^*,C^*\) by pair integration as in the first lemma, using the finite-coordinate differences. For \(8\mid t\) large, \(\ell\asymp N^{1/22}\),
\[
 \sup_{x\notin\mathcal M_t}\big(M_x^*(T)-C^*(T)\big)
 \gg \frac{b_t^2 J_C N^{2/11}}{\ell}
 \gg_c \frac{N^{33/22}}{(t+3)^2}.
                                                                    \tag{5}
\]
*Proof.* Put \(z=e_3\). The annulus \(N^{-2/11}\le d(x,z)\le2N^{-2/11}\) has area \(\asymp N^{-4/11}\). Round 24A, Q6, gives \(\sigma\{D_x(e)\le N^{-3/11}\}\ll N^{-9/11}/e=N^{-5/11}\), by applying its strict inequality with twice the threshold. The first part of \(\mathcal M_t\) has area \(\ll2^{h_t}\rho^2\le N^{-7/11}\). Thus the annulus contains a point outside \(\mathcal M_t\). At each of its points use the vectors
\[
 v_i=\big(\sqrt{2j+1}\, P_j(x_i)\big)_{2\le j\le J_C,\ 2\mid j}.
\]
The Christoffel estimate of round 22, D1.3a, gives \(\|v_3\|^2\asymp J_C N^{2/11}\), \(\|v_1\|^2+\|v_2\|^2\ll J_C\). Since \(b_j\ge1/2\) through \(J_C\), the reverse triangle inequality yields
\[
 M_x^*(1)-q^2\ge2^{-16}(b_t/3)^2\|v_1+v_2+v_3\|^2
 \gg b_t^2 J_C N^{2/11}.
\]
The sum-of-squares proof of the first lemma applies by integration to every such measure, proving (5). \(\square\)

[PROVED] **6.** For the unweighted state ball, (2) cancels the angular main term \(B_j^2/H\) exactly before the \(O(N^{79/104+o(1)})\) deletions. With \(\mathfrak R_2\) denoting the two-round exchange rates, (4) gives
\[
 \mathrm{G5}\ \Longrightarrow\ 
 \max_{0\le j\le j_*}X_j^*\le N^{10/13+o(1)}
 \ \Longrightarrow\
 \sup_{x\in S^2}\#(D_t\cap B(x,N^{-5/13}))\le N^{5/13+o(1)}
 \ \Longrightarrow\ (0,13/5)\subseteq\mathfrak R_2 .
\]
The last implication is round 24 A, C3, by the convergent sum
\(\sum_t2^{-t(1/\alpha-5/13)+o(t)}\) for \(0<\alpha<13/5\). For \(\ell\) the least good prime \(\equiv1\pmod8\) above \(N^{1/22}\), repulsion.md, (10), gives
\[
 \sup_{x\notin\mathcal M_t}\big(M_x(T)-C(T)\big)\le N^{31/22+o(1)}
 \ \Longrightarrow\ (0,11/4)\subseteq\mathfrak R_2,\qquad
 C(T)=\tfrac1{36}\sum_c(n_{c-1}+n_{c+1})^2=N^{43/22+o(1)},
 \quad n_c=\#\{p:r_p=c\}.
\]
Unconditionally,
\[
\begin{gathered}
 3\le t\le8\quad\Longrightarrow\quad
       \sup_x(R_t^*(x)-q^2)<0 \qquad (\mathrm{U2}),\\
 t=12\quad\Longrightarrow\quad
       \max_{0\le j\le14}(P_j^*-B_j^2/H)\le-12430
       \qquad (\mathtt{g5.md},\ \text{Lemma }4),\\
 (0,5/2)\subseteq\mathfrak R_2\qquad(\text{Theorem }\mathrm{rate52}).
\end{gathered}
\]

[OPEN] **7.**
\[
 \forall\eta>0\ \exists C_\eta,t_\eta\ \forall t\ge t_\eta:\qquad
 \max_{0\le j\le\lfloor\lfloor N^{5/13}\rfloor(3^{-1/2}+N^{-5/13})\rfloor}
 \sum_{i=1}^{B_j}\sum_{\lceil N^{3/8}\rceil<k<B_j}
 \mathbf1_{(p_i,p_{i+k})\in\mathcal R_j}
       (1-\lfloor N^{5/13}/16\rfloor d_{ik})_+
 \le C_\eta N^{10/13+\eta},
 \qquad N=2^t .
\]
