[PROVED] Let \(0<d\le1/10,\ \beta=5/2+d,\ N=2^t=J^\beta,\ r=J^{-1},\ L=J^{d/4},\ \rho=3d/2\). Put \(K=\mathbb Q(\sqrt2),\ o=\mathbb Z[\sqrt2]\), with embeddings \(\sigma_1,\sigma_2\) given by \(\sqrt2\mapsto\pm\sqrt2\), and
\[
 \mathcal O=o\oplus o(1+i)/\sqrt2\oplus o(1+j)/\sqrt2\oplus o(1+i+j+k)/2
 \subset(-1,-1)_K,\qquad \operatorname{nrd}(v)=v\bar v.
\]
Write \(\hat v=\sigma_1(v)/|\sigma_1(v)|,\ R_v y=\hat v y\overline{\hat v},\ z=k\),
\(\pi(q)=qk\bar q\) for \(q\in S^3\), and \(C=\{R_v:v\in\mathcal O,\operatorname{nrd}(v)=1\}\).
For \(x=\pi(g_x)\), put \(\Pi_x=g_x\operatorname{span}_{\mathbb R}(1,k)\) and
\[
 s_x(q)=\arg\big(\langle q,g_x\rangle+\mathrm i\langle q,g_xk\rangle\big)
 \pmod {2\pi}\quad(P_{\Pi_x}q\ne0),\qquad
 |P_{\Pi_x^\perp}q|=\tfrac12|\pi(q)-x|.
\]
Indeed, writing \(\bar g_x q=a+bi+cj+ek\) gives
\(\langle\pi(q),x\rangle=1-2(b^2+c^2)\).
Let \(\mathcal G_h\) consist of the Clifford+\(T\) rotations whose displacement of the dyadic base vertex is
\(\le h\) and congruent to \(h\bmod2\).
Let \(\mathcal T_h\) consist of both signed numerators of each rotation in \(\mathcal G_h\), of norm
\[
 n_h=\begin{cases}2^{h/2}&2\mid h,\\ (2+\sqrt2)2^{(h-1)/2}&2\nmid h.\end{cases}
\]
By 25D D0.3, \(\mathcal T_h\subset\mathcal O\), \((n_h)=(\sqrt2)^h\) and
\(\sigma_i(n_h)\asymp 2^{h/2}\). For rotations acting by pullback by their inverses, put
\(S_t=48^{-1}\sum_{g\in\mathcal T_t}R_g\), so \(S_t1=q_t1,\ q_t=2N-1\).

[PROVED] Put \(\mathcal P=\{\mathfrak l\nmid2:\mathfrak l\text{ prime},\ L\le\mathrm N\mathfrak l\le2L\}\),
\(p=|\mathcal P|,\ b=\sum_{\mathfrak l\in\mathcal P}(1+\mathrm N\mathfrak l)\) and
\(A=\sum_{\mathfrak l\in\mathcal P} H_{\mathfrak l}\), where \(H_{\mathfrak a}\) is the primitive spherical Hecke operator of ideal \(\mathfrak a\).
For each \(\mathfrak a=\mathfrak l\mathfrak q\), including \(\mathfrak l=\mathfrak q\), fix a totally positive generator \(m=m_{\mathfrak a}\) balanced by a square unit, so \(\sigma_i(m)\asymp M^{1/2},\ M=\mathrm N\mathfrak a\in[L^2,4L^2]\). Put
\[
 \mathcal V_m=\{w\in\mathcal O:\operatorname{nrd}(w)=m,\
 w\notin\mathfrak p\mathcal O\ (\mathfrak p\mid\mathfrak a)\}.
\]
By 24B L3, on \(C\)-invariants,
\[
 A^2=bI+\sum_{(\mathfrak l,\mathfrak q)\in\mathcal P^2}H_{\mathfrak l\mathfrak q},
 \quad H_{\mathfrak a}=48^{-1}\sum_{w\in\mathcal V_m}R_w,
 \quad |\mathcal V_m|=48 M\prod_{\mathfrak p\mid\mathfrak a}
 (1+(\mathrm N\mathfrak p)^{-1})\ll M,\quad
 b\asymp L^2/\log L,\quad p^2/b\ll1.
\]
Indeed for equal primes the two-step local walk returns in \(1+\mathrm N\mathfrak l\) ways or reaches each distance-two vertex once. At distinct primes the sphere sizes multiply.
For the identity put \(m=1,\ M=1,\ \mathcal V_1=\{1\}\).
For all these \(m\) define sets of distinct numerators
\[
 \mathscr W_{m,x}=\{v=wg:w\in\mathcal V_m,\ g\in\mathcal T_t,\ |R_vz-x|\le3r\}.
\]
Every \(v\in\mathscr W_{m,x}\) has at most \(48\) factorizations at fixed \(m\), satisfies
\(2v\in o^4\) and \(\operatorname{nrd}(v)=n_tm\), and has
\(|\sigma_i(v)|\asymp(NM)^{1/4}\). Indeed if \(wg=w'g'\), then
\[
 w^{-1}w'=g(g')^{-1}\in m^{-1}\mathcal O\cap n_t^{-1}\mathcal O=\mathcal O,
 \qquad\operatorname{nrd}(w^{-1}w')=1.
\]
The ideals \((m),(n_t)\) are coprime and \(\mathcal O\) has \(48\) norm-one elements (24B L3).

[PROVED] Let \(B(x,h)\) be the chordal cap in \(S^2\), \(\sigma\) probability area,
\(m_h=\sigma(B(x,h))=h^2/4\) for \(0\le h\le2\),
\(B_{x,h}=|C|^{-1}\sum_{c\in C}\mathbf1_{B(cx,h)}\). Put
\[
 f_r(x,y)=m_r^{-1}\sigma(B(x,2r)\cap B(y,r)),\qquad
 K_t(x)=\frac{\langle B_{x,2r},A^2 S_t B_{z,r}\rangle_{L^2(\sigma)}}{bm_r}.
\]
Then
\[
 0\le K_t(x)\le\frac1{48}
 \left(|\mathscr W_{1,x}|+\frac1b\sum_{(\mathfrak l,\mathfrak q)\in\mathcal P^2}
 |\mathscr W_{m_{\mathfrak l\mathfrak q},x}|\right).
 \tag{1}
\]
Indeed Clifford bi-invariance removes both cap averages from each rotation sum.
Its summands are \(f_r(x,R_gz)/48\) for the identity and
\(f_r(x,R_{wg}z)/(48^2b)\) for each ordered primitive term.
Use \(0\le f_r(x,y)\le \mathbf1_{B(x,3r)}(y)\) and the factorization count.
For \(a\in o^3\setminus\{0\}\) put \(H(a)=|\sigma_1(a)||\sigma_2(a)|\), and define
\[
 \begin{aligned}
 D_x(r)&=\inf_a H(a)\big(r+|\sigma_1(a)\times x|/|\sigma_1(a)|\big),\\
 \mathcal R_t&=\{x\in S^2: |R_wx-x|>4r\quad
  (w\in\mathcal O\setminus K,\ |\mathrm N_{K/\mathbb Q}\operatorname{nrd}(w)|\le4L^2)\},\\
 \mathcal U_t&=\{x\in\mathcal R_t:D_x(r)>J^{-1/2-3d/2}\}.
 \end{aligned}
\]
Let \(P_0f=\int f\,d\sigma\), \(A^\circ=(I-P_0)A\),
\(u_x=A^\circ B_{x,2r}/\|A^\circ B_{x,2r}\|_2\),
\(v_z=A^\circ B_{z,r}/\|A^\circ B_{z,r}\|_2\), and
\(a_t(x)=N^{-1/2}\langle u_x,S_tv_z\rangle\).
By 24B L3–L5, \(AS_t=S_tA\), and on \(\mathcal R_t\)
\[
 K_t(x)=q_tb m_{2r}+c_x\sqrt N\,a_t(x),\qquad
 c_x=\frac{\|A^\circ B_{x,2r}\|_2\|A^\circ B_{z,r}\|_2}{b m_r}
 =\tfrac16+O((\log L)^{-1}+br^2).
 \tag{2}
\]
The constant term follows from \(A1=b1\) and \(S_t1=q_t1\).

[PROVED] Partition \(\mathbb R/2\pi\mathbb Z\) into intervals \(F\) of lengths
\(\asymp r\) with fixed comparison constants, and put
\[
 a_{m,F}(x)=\#\{v\in\mathscr W_{m,x}:s_x(\hat v)\in F\},\qquad
 n=\lfloor(5/2)\log_2(J/4)\rfloor,\quad u=t-n,\quad e_n=2^{-2n/5}.
\]
Uniformly in \(x,m\) and these partitions, as \(t\to\infty\),
\[
 \sum_F a_{m,F}(x)^4\ll (M2^u)^4 J^{1+o(1)}\ll J^{1+4\rho+o(1)},\qquad
 \sum_{a_{m,F}\ge J^h}a_{m,F}\ll J^{1+4\rho-3h+o(1)}\quad(h\ge0).
 \tag{3}
\]
Indeed \(4r\le e_n\ll r\). For \(g\in\mathcal T_t\), cut a length-\(t\) walk to its vertex after \(u\) steps. Choose a lift of the intermediate vertex in \(\mathcal G_u\). The suffix belongs to \(\mathcal G_n\) since the remaining walk has length \(n\). Thus one can write \(\hat g=\hat j\hat h\) with \(j\in\mathcal T_u,\ h\in\mathcal T_n\), using both signs. Choose one representation per \(v\) in one row \((w,j)\). The number of rows is
\(T\le|\mathcal V_m||\mathcal T_u|\ll M2^u\ll J^{3d/2}\).
In a row put \(l=\hat w\hat j,\ y=R_l^{-1}x,\ g_y=l^{-1}g_x\). Then
\[
 \hat v=l\hat h,\qquad |\pi(\hat h)-y|\le3r,\qquad
 s_x(l\hat h)=s_y(\hat h).
\]
The row maps injectively into signed suffixes, since \(\hat v\) determines \(v\) at its fixed norm.
Write \(b_{w,j,F}\) for its occupancy. Each \(F\) meets \(O(1)\) of the phase cells of length \(\asymp e_n\) in 26Y (1), and conversely. That fourth moment at \(y\) gives
\(\sum_F b_{w,j,F}^4\le 2^{2n/5+o(n)}=J^{1+o(1)}\).
Now \((\sum_{w,j} b_{w,j,F})^4\le T^3\sum_{w,j} b_{w,j,F}^4\), and
\(a\mathbf1_{a\ge J^h}\le J^{-3h}a^4\) for \(a\ge0\).
