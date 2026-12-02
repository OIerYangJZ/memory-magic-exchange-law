[PROVED] **C1.** Let \(N=2^t,\ J\ge16,\ M=\lfloor J\rfloor,\ K=\lfloor M/8\rfloor,\ m=K+1,\ e=J^{-1}\). For \(0\le j\le j_*:=\lfloor M(3^{-1/2}+e)\rfloor\), put
\[
 W_j=[j/M,(j+1)/M),\quad
 A_j=\{p\in D_t:p_3\in W_j\},\quad B_j=|A_j|,\quad
 \phi_p=\arg(p_1+i p_2),\quad S_\ell(j)=\sum_{p\in A_j}e^{i\ell\phi_p}.
\]
For \(J\le N\),
\[
 B_j\le N^{o(1)}L,\qquad L=N/J .
\]
Indeed \(p_3=Z/(\sqrt2)^t\), \(Z\in\mathbb Z[\sqrt2]\), \(|Z^\bullet|\le (\sqrt2)^t\) by the norm sphere identity D1.1a of \(\mathtt{latitude.md}\). Distinct \(Z,Z'\) satisfy \(|Z-Z'|\ge(2(\sqrt2)^t)^{-1}\) by the nonzero integral norm. Thus \(W_j\) contains at most \(1+2N/M\) latitudes. At each latitude the relative norm equation \((X+iY)(X-iY)=2^t-Z^2\) has \(N^{o(1)}\) solutions by D1.1b–c. The upper endpoint of every \(W_j\) is at most \(3^{-1/2}+e+1/M<1\).

[PROVED] **C2.** With \(d\) the spherical distance, put
\[
 R_j^2=K^{-1}\sum_{r=1}^{K}|S_{8r}(j)|^2,\quad
 F_m(s)=m^{-2}\Big|\sum_{a=0}^{m-1}e^{ias}\Big|^2,\quad
 V_j=\sum_{p,q\in A_j}F_m\big(8(\phi_p-\phi_q)\big)-B_j^2/m .
\]
Then
\[
 V_j=\frac2m\sum_{r=1}^K(1-r/m)|S_{8r}(j)|^2\in[0,2R_j^2],
 \qquad
 \sup_{x\in S^2}\#(D_t\cap B(x,e))
 \ll \max_{j\le j_*}\big(B_j/m+\sqrt{V_j}\big).
\]
Indeed
\[
 F_m(s)=m^{-1}\sum_{|r|<m}(1-|r|/m)e^{irs},\qquad
 F_m(s)\ge4/\pi^2\quad (|s|\le\pi/m).
\]
The coefficient identity subtracts the actual \(B_j^2/m\) exactly. For every \(b\in\mathbb R\), Cauchy–Schwarz gives
\[
 \left|\sum_{p\in A_j}F_m(8(\phi_p-b))-B_j/m\right|^2
 \le V_j\frac2m\sum_{r=1}^K(1-r/m)\le V_j .
\]
Choose a Clifford taking the coordinate of \(x\) of least absolute value to its third coordinate. Then \(|x_3|\le 3^{-1/2}\). Every geodesic segment of length \(\le e\) from \(x\) has \(|p_3|\le3^{-1/2}+e\) throughout. Since \(ds^2=dz^2/(1-z^2)+(1-z^2)d\phi^2\), the circular difference in azimuth is \(\le e/\sqrt{1-(3^{-1/2}+e)^2}<2e\). Thus \(8m|\phi_p-\phi_x|_{2\pi}\le 2+16/J\le3<\pi\). The latitude interval of length \(2e\) meets at most four mesh bands on each side of zero. The Clifford \((x,y,z)\mapsto(x,-y,-z)\) takes their negative-latitude portions into positive bands with the opposite azimuth. Summing the majorants proves the supremum bound.

[PROVED] **C3.** For \(2<\beta\le3,\ J=N^{1/\beta}\), let \(0<a<1\). Then
\[
 \max_{j\le j_*}R_j\le N^{o(1)}L^a
 \quad\Longrightarrow\quad
 \sup_x\#(D_t\cap B(x,J^{-1}))
 \le N^{o(1)}\big(N^{1-2/\beta}+N^{a(1-1/\beta)}\big).
\]
For \(a(\beta-1)\le1\) this implies every \(r=2\) rate \(\alpha<\beta\). Indeed C1–C2 give the cap bound, both exponents are \(\le1/\beta\), and every fixed multiple of \(B(x,J^{-1})\) in radius is covered by \(O(1)\) such caps. For \(t\le\alpha\log_2(1/\varepsilon)+O(1)\), the angular test radius \(4\arcsin(\varepsilon/2)\ll 2^{-t/\beta}\). The eightfold stabilizer bound of A1.1 of \(\mathtt{arcs.md}\) and the Gibbs sum \(\sum_t 2^{-t(1/\alpha-1/\beta)+o(t)}<\infty\) give the rate. In particular the power \(a=2/3-\delta,\ 0<\delta<1/6\), suffices for every rate below \(\beta\) whenever \(5/2<\beta\le1+(2/3-\delta)^{-1}\) and the hypothesis holds at this \(\beta\).

[PROVED] **C4.** At \(\beta=13/5\),
\[
 J=N^{5/13},\qquad L=N^{8/13},\qquad
 \begin{aligned}
 \max_j R_j\le N^{o(1)} L^{5/8}
 &\ \Longrightarrow\ \max_j V_j\le N^{10/13+o(1)}
 \\[-2pt]&\ \Longrightarrow\ \sup_x\#(D_t\cap B(x,J^{-1}))\le N^{5/13+o(1)}
 \ \Longrightarrow\ \{\alpha<13/5\}_{r=2}.
 \end{aligned}
\]
Indeed \(5/8=2/3-1/24,\ B_j/m\ll N^{3/13+o(1)},\ L^2/m\asymp N^{11/13}\). For \(B_j\asymp L\) the required pair error is \(N^{-1/13+o(1)}\) relative to \(B_j^2/m\).

[PROVED] **C5.** At \(J=N^{1/\beta},\ \beta>2\),
\[
 \max_j R_j\le N^{o(1)}L^{(\beta-2)/(\beta-1)}
 \quad\Longrightarrow\quad
 \sup_{x\in S^2}\#(D_t\cap B(x,\varepsilon))
 \le N^{o(1)}(1+N\varepsilon^2)\qquad(\varepsilon\ge J^{-1}).
\]
Indeed \(L^{(\beta-2)/(\beta-1)}=N/J^2\). C1–C2 give the bound at \(J^{-1}\). A maximal \(J^{-1}\)-separated subset of \(B(x,\varepsilon)\) has \(O((1+\varepsilon J)^2)\) points by area comparison, and its \(J^{-1}\)-caps cover. For \(\beta=13/5\) the sufficient power in this implication is \(3/8\), and for \(\beta=3\) it is \(1/2\).

[PROVED] **C6.** For a positive measure on the angle circle with \(B=L\) and \(0<a<1\), the unweighted angular mean-square inequality \(R\le L^a\) permits a \(J^{-1}\)-arc of mass at least \(L^a\). Indeed take
\[
 d\eta=(L-L^a)\,d\phi/(2\pi)+L^a\delta_0,
 \qquad \widehat\eta(8r)=L^a\quad(r\ne0).
\]
At \(\beta=13/5,\ a=5/8\), this mass equals \(N^{5/13}\), whereas \(N/J^2=N^{3/13}\).

[PROVED] **C7.** Write \(q_t=2N-1,\ \sigma_C=\tfrac16\sum_{v\in\{\pm e_i\}_{i=1}^3}\delta_v\), with \(\sigma\) the probability area measure. For the two scalar spectral controls, take \(8\mid t\) and
\[
 b_t=Q_t(2)=\sqrt N
 \quad\text{or}\quad b_t=\int Q_t\,d\rho_t=1+\frac{3c\sqrt N}{t+3}\quad(0<c<1).
\]
The second choice is the scalar mixture with law \(\rho_t\) of \(\mathtt{astra\_spectral\_notes.md}\), §6. The artificial pole measure with constant coefficient \(q_t\) and nonconstant Clifford multipliers \(b_t\) is
\[
 \mu^*=(q_t-b_t)\sigma+b_t\sigma_C .
\]
Indeed projection of the pole mass to Clifford invariants gives \(\sigma_C\). For \(W_0=[0,1/M)\), \(r\ge1\),
\[
 \int_{p_3\in W_0} e^{8ir\phi_p}\,6d\mu^*(p)=4b_t,
 \qquad R_0^*=4b_t\gg \sqrt N/(t+3).
\]
Thus both violate the C4 hypothesis. The true \(P^t\) identity is \(6Q_t(A)\Pi_C\delta_{e_3}=\sum_{p\in D_t}\delta_p\) with \(A=3\Pi_C\pi(T)\Pi_C\). F1–F2a of \(\mathtt{family.md}\) evaluate the angular coefficients of its relative norm fibres. At \(p_3=0\) the latter have total mass \(N^{o(1)}\) by C1's divisor estimate. Each scalar control has mass \(4b_t\) there after multiplication by six.

[PROVED] **C8.** For every great circle \(G\ni e_3\) and every mesh band in C1,
\[
 |D_t\cap G|\le12(2t+1),\qquad
 \#\{(p,q)\in A_j^2:8(\phi_p-\phi_q)\in2\pi\mathbb Z\}
 \le48(2t+1)B_j .
\]
If \(G\) contains a nonpolar state, let \((a,b)\) be its horizontal numerator pair divided by its gcd in \(R=\mathbb Z[\sqrt2]\). The ring is norm-Euclidean, since rounding both rational coordinates in \(\mathbb Q(\sqrt2)\) gives a remainder of absolute norm \(\le1/2\). Every horizontal numerator pair on \(G\) is \((av,bv)\) with \(v\in R\) by Bézout. Write \(d=a^2+b^2\), \(E=\mathbb Q(\sqrt2,\sqrt{-d})\). Then \(d\) is totally positive and \([E:\mathbb Q]=4\). The map
\[
 (av,bv,Z)\longmapsto w=Z+v\sqrt{-d}\in\mathcal O_E,\qquad
 \mathrm N_{E/\mathbb Q(\sqrt2)}(w)=Z^2+dv^2=2^t
\]
is injective. The relative ideal norm of \((w)\) is \((\sqrt2)^{2t}\). At the sole base prime \((\sqrt2)\), a split prime gives two nonnegative exponents summing to \(2t\), and an inert or ramified prime gives at most one choice. The quotient of any two such generators of the same ideal is a relative-norm-one unit, hence has modulus one at both complex places. By Kronecker it belongs to \(\mu(E)\), whose order \(n\) satisfies \(\varphi(n)\le4\), hence \(n\le12\). If \(G\) contains only polar states there are at most two. The azimuths congruent to \(\phi_p\bmod\pi/4\) lie on four such great circles, giving the ordered-pair bound.

[PROVED] **C9.** For a fixed \(\beta_0>2\), (T2) at \(\beta_0\) implies every \(r=2\) rate
\[
 \alpha<\min\{\beta_0,\ \beta_0/(\beta_0-2)\}.
\]
Indeed the count at \(N^{-1/\beta_0}\) is at most \(N^{1-2/\beta_0+o(1)}\), and the smaller accuracy radii in C3 satisfy the same bound. The Gibbs sum converges for \(\alpha(1-2/\beta_0)<1\). This threshold exceeds \(5/2\) for \(5/2<\beta_0<10/3\).

The literal cap inequality (T2) holds unconditionally at \(\beta_0=4\). Indeed A2.2 of \(\mathtt{arcs.md}\) and \(E_t(D;z,x)\ll(1+t)^2ND^2\), with dyadic \(D\asymp N^{1/4}\), \(D N^{-1/4}\le1/2\), give
\[
 \sup_x\#(D_t\cap B(x,N^{-1/4}))\ll N^{1/2}(1+t).
\]
C5's covering gives the larger radii. Along \(8\mid t\), both scalar pole measures of C7 likewise obey the cap bound at every radius \(\ge N^{-1/4}\), by their explicit densities and atoms. Their mass in \(B(e_3,N^{-1/\alpha})\) is \(\ge b_t/6\gg\sqrt N/(t+3)\) for every \(2<\alpha<4\).
