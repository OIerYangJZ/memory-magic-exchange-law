[PROVED] **B1.** Let \(K=\mathbb Q(\sqrt2)\), \(D=(-1,-1)_K\), \(\mathcal O\) be the maximal order with basis \(1,(1+i)/\sqrt2,(1+j)/\sqrt2,(1+i+j+k)/2\), and \(m\in\mathcal O_K\) be totally positive. Write
\[
 M=|N_{K/\mathbb Q}m|,\quad X_m=\{w\in\mathcal O:\operatorname{nrd}w=m\},\quad
 R_w x=\sigma_1(w)x\sigma_1(w)^{-1},
 \quad U_m(x,h)=\{w\in X_m: |R_w x-x|\le h\}
\]
for \(x\in S^2\subset\operatorname{Im}\mathbb H\), \(0\le h\le2\). If \(w\in U_m(x,h)\), \(v\in U_n(x,h)\), \(M'=|N_{K/\mathbb Q}n|\), then
\[
  wv\ne vw\quad\Longrightarrow\quad 4h\sqrt{MM'}\ge1 .
\]
Indeed, for \(u=\operatorname{Im}\sigma_1(w)\), \(b=\operatorname{Im}\sigma_1(v)\),
\[
 |R_w x-x|=|\sigma_1(w)x-x\sigma_1(w)|/\sqrt{\sigma_1m}
          =2|u\times x|/\sqrt{\sigma_1m}.
\]
Writing \(u=u_\parallel+u_\perp\) relative to \(x\), and likewise for \(b\), gives
\[
 |u\times b|\le |u_\perp||b|+|u_\parallel||b_\perp|\le h\sqrt{\sigma_1(mn)} .
\]
For \(c=wv-vw\in\mathcal O\), \(|c|_{\sigma_1}=2|u\times b|\), \(|c|_{\sigma_2}\le2\sqrt{\sigma_2(mn)}\).
If \(c\ne0\), its reduced norm is a nonzero algebraic integer, so
\[
  1\le |N_{K/\mathbb Q}(\operatorname{nrd}c)|^{1/2}
       =|c|_{\sigma_1}|c|_{\sigma_2}\le 4h\sqrt{MM'} .
\]

[PROVED] **B2.** Write \(d_K(\mathfrak m)=\prod_{\mathfrak p^e\parallel\mathfrak m}(e+1)\).
For any set \(S\) of totally positive \(m\) of absolute norm at most \(L\), either of
\[
 4hL<1,\qquad
 \exists\,v\in U_n(x,h)\setminus K:\ 4h\sqrt{L|N_{K/\mathbb Q}n|}<1
\]
implies
\[
 \exists F\subset D,\quad [F:K]=2,\qquad
 \bigcup_{m\in S}U_m(x,h)\subset F,\qquad
 \#U_m(x,h)\le12d_K((m))\quad(m\in S).
\]
In the first case B1 gives pairwise commutation. Take any noncentral \(v\) in the union, or take \(F=K(i)\) if all elements are central. In the second case take the stated \(v\). The centralizer of \(v\notin K\) is \(F=K(v)\), since commuting imaginary vectors have zero cross product over \(K\). This field is totally imaginary quadratic over \(K\) by definiteness at both places. Elements of \(F\cap X_m\) belong to \(\mathcal O_F\) and have relative norm \(m\). At a split prime \(\mathfrak p^e\parallel(m)\) there are \(e+1\) possible pairs of exponents in their principal ideal, and elsewhere there is at most one choice. Generators of the same ideal of relative norm \(m\) differ by a unit all of whose conjugates have modulus one. These units are roots of unity, at most twelve since \([F:\mathbb Q]=4\). In particular \(v=k\) fixes \(z=(0,0,1)\) and has norm \(1\), so \(4h\sqrt L<1\) gives \(U_m(z,h)=X_m\cap K(k)\).

[PROVED] **B3.** Let \(S\) index distinct ideals \(\mathfrak m=(m)\) prime to \((\sqrt2)\), choosing one totally positive generator for each, and assume one of the inequalities of B2. Put
\[
 r_{\mathfrak m}(x,h)=\frac{\# U_m(x,h)}{48\sqrt{N\mathfrak m}},\qquad
 \mathcal R_S(x,h)=\sup_{\sum_{\mathfrak m\in S}|a_{\mathfrak m}|^2\le1}
 \left|\sum_{\mathfrak m\in S} a_{\mathfrak m}r_{\mathfrak m}(x,h)\right|^2 .
\]
Then, uniformly in \(x\),
\[
 \mathcal R_S(x,h)=\sum_{\mathfrak m\in S}r_{\mathfrak m}(x,h)^2
 \ll\sum_{N\mathfrak m\le L}\frac{d_K(\mathfrak m)^2}{N\mathfrak m}
 \ll(\log(2L))^4 .
\]
The equality is Euclidean duality. For \(u=1/\log(2L)\), the divisor sum is at most
\[
 e\prod_{\mathfrak p}\frac{1+(N\mathfrak p)^{-1-u}}
 {(1-(N\mathfrak p)^{-1-u})^3}
 \le e\zeta_K(1+u)^4\ll u^{-4}
\]
by the simple pole of \(\zeta_K\). For \(S\) consisting of distinct primes of norm in \([L/2,L]\), \(L\ge4\), one has \(\mathcal R_S\ll 1/\log L\) by the Chebyshev bound for rational primes and \([K:\mathbb Q]=2\). In particular, at \(h=J^{-1}\) the bound \(\mathcal R_S\ll(\log(2L))^4\) holds for \(L<J/4\) at every \(x\), and for \(L<J^2/16\) at \(x=z\).

[PROVED] **B4.** Fix \(0\le h\le2\), \(x,y\in S^2\), and write \(V_m=\{w\in X_m:|R_w x-y|\le h\}\). If \(w_0\in V_{m_0}\), \(M_0=|N_{K/\mathbb Q}m_0|\), and \(8hM_0L<1\), then for all \(m\) with \(M\le L\),
\[
 \# V_m\le12d_K((m_0m)).
\]
Indeed \(w\mapsto\overline{w_0}w\) is injective from \(V_m\) into \(U_{m_0m}(x,2h)\) using the radius \(\min(2,2h)\), since \(R_{\overline{w_0}}=R_{w_0}^{-1}\). Apply B2 with absolute norm bound \(M_0 L\). In particular at \(h=J^{-1}\) and \(M_0\le L<\sqrt{J/8}\), the bound is uniform in both endpoints.

[PROVED] **B5.** For \(\mathfrak P=(\sqrt2)\), \(n_t=2^{t/2}\) at even \(t\) and \(n_t=(2+\sqrt2)2^{(t-1)/2}\) at odd \(t\), one has
\[
 (n_t)=\mathfrak P^t,\quad |N_{K/\mathbb Q}n_t|=N=2^t,\qquad
 \sup_x\# U_{n_t m}(x,h)\le12(t+1)d_K((m))
 \quad\big((m,\mathfrak P)=1,\ 4hNM<1\big).
\]
Indeed \(2+\sqrt2=\sqrt2(1+\sqrt2)\), and B2 applies to the singleton. At the fixed source \(x=z\) the same estimate holds if \(4h\sqrt{NM}<1\). For \(J=N^{1/\beta},\ \beta>5/2,\ h=J^{-1}\),
\[
 4h\sqrt{NM}\ge4N^{1/2-1/\beta}> 4N^{1/10}
 \qquad (N>1,M\ge1).
\]
The realization of the mixed ideal \(\mathfrak P^t(m)\) by the integral norm equation \(\operatorname{nrd}w=n_tm\) supplies the nonzero-integer inequality of B1 at depth \(t\). Neither \(\widetilde A_j=2I\) nor the perturbed Kesten--McKay functional \(\rho_t\) supplies these quaternion numerators.

[PROVED] **B6.** Let \(S(L)=\{\mathfrak m:(\mathfrak m,\mathfrak P)=1,\ N\mathfrak m\le L\}\), \(F=K(k)\), \(L\ge 2\). If \(4h\sqrt L<1\), then
\[
 \mathcal R_{S(L)}(z,h)=\frac1{36}\!
 \sum_{\mathfrak m\in S(L)}\frac{b(\mathfrak m)^2}{N\mathfrak m}
 \asymp (\log L)^2,\qquad
 b(\mathfrak m)=\#\{\mathfrak a\subset\mathcal O_F:N_{F/K}\mathfrak a=\mathfrak m\}.
\]
Indeed \(\zeta=(1+k)/\sqrt2\) is in \(\mathcal O\), since
\[
 \zeta=\sqrt2+\sqrt2(1+i+j+k)/2-(1+i)/\sqrt2-(1+j)/\sqrt2 .
\]
Thus \(\mathcal O\cap F=\mathbb Z[\zeta]=\mathcal O_F\). Every ideal of \(\mathcal O_F\) is principal by the Minkowski bound \( (4/\pi)^2(4!/4^4)\sqrt{256}<3\) and the principal prime \( (1-\zeta)\) of norm two. The norm of a generator of an ideal counted by \(b(\mathfrak m)\) differs from \(m\) by a totally positive unit of \(\mathbb Z[\sqrt2]\), hence by a square of a unit there. Rescaling gives a generator of relative norm \(m\), with precisely eight such generators per ideal. B2 and B3 give the equality.

Omit the Euler factors over \(\mathfrak P\), denoting the resulting zeta functions by a star. At a prime \(\mathfrak p\ne\mathfrak P\) split in \(F/K\), \(b(\mathfrak p^e)=e+1\), and at an inert prime \(b(\mathfrak p^e)=\mathbf1_{2\mid e}\). Thus for \(s>1\)
\[
 D(s)=\sum_{(\mathfrak m,\mathfrak P)=1}b(\mathfrak m)^2(N\mathfrak m)^{-s}
     =\frac{\zeta_F^*(s)^2}{\zeta_K^*(2s)},\qquad
 D(1+u)\sim c\,u^{-2}\quad(u\downarrow0),\qquad c>0 .
\]
The partial harmonic sum through \(L\) is at most \(e D(1+1/\log L)\).
For the lower bound put \(u=10/\log L\). Terms of \(D(1+u)\) with \(N\mathfrak m>L\) have sum at most \(e^{-5}D(1+u/2)\). The remainder is \(\gg u^{-2}\) for large \(L\) and is bounded above by the partial harmonic sum.

[PROVED] **B7.** For \(0\le h\le2,\ L\ge2,\ \eta>0\),
\[
 \# U_m(z,h)\ll_\eta M^\eta(1+Mh^2),\qquad
 \mathcal R_{S(L)}(z,h)\ll_\eta L^\eta(1+L^2h^4).
\]
For \(w=a+bi+cj+dk\in\mathcal O\) all four coordinates belong to \(\tfrac12\mathcal O_K\). By B1,
\[
 |\sigma_1 b|,|\sigma_1 c|\le h\sqrt{\sigma_1m}/2,\qquad
 |\sigma_2 b|,|\sigma_2 c|\le \sqrt{\sigma_2m}.
\]
For two distinct admissible values \(b,b'\), one has \(|N_{K/\mathbb Q}(b-b')|\ge1/4\), hence their first embeddings are separated by at least \(1/(8\sqrt{\sigma_2m})\). There are \(O(1+h\sqrt M)\) possibilities each for \(b,c\). For each pair, \(2a+2dk\in\mathcal O_F\) has relative norm \(u=4(m-b^2-c^2)\), whence either \(a=d=0\) or \(0<N_{K/\mathbb Q}u\le16M\). The ideal argument of B2 and the divisor bound give \(O_\eta(M^\eta)\) possibilities. Since \((1+h\sqrt M)^2\le2(1+Mh^2)\), this proves the first bound. Summing its square divided by \(48^2N\mathfrak m\) over \(S(L)\), and using \(\sum_{N\mathfrak m\le L}1/N\mathfrak m\ll\log(2L)\) from the simple pole of \(\zeta_K\), gives the second after decreasing the divisor exponent.

[PROVED] **B8.** For \(a_{\mathfrak m}\ge0\), \(\mathfrak m\in S(L)\), define the positive measure and its mass at the fixed source by
\[
 \eta_A=\sum_{\mathfrak m=(m)}\frac{a_{\mathfrak m}}{48\sqrt{N\mathfrak m}}
                    \sum_{w\in X_m}\delta_{R_w},\qquad
 s_A=\eta_A\{g:|gz-z|\le h\}.
\]
For every \(\xi>0\),
\[
 s_A\ll_\xi L^\xi\big(\|a\|_2+h^2\|\eta_A\|\big).
\]
Indeed the primitive norm sum alone has at least \(48N\mathfrak m\) numerators: by L3 its number divided by \(48\) is the product of the local sphere sizes \((1+q^{-1})q^e\) for \(\mathfrak l^e\parallel\mathfrak m\), \(q=N\mathfrak l\). Thus \(\|\eta_A\|\ge\sum a_{\mathfrak m}\sqrt{N\mathfrak m}\). Use B7 with exponent \(\xi/2\) and
\[
 \sum_{\mathfrak m\in S(L)}\frac{a_{\mathfrak m}}{\sqrt{N\mathfrak m}}
 \le\|a\|_2\left(\sum_{N\mathfrak m\le L}\frac1{N\mathfrak m}\right)^{1/2}
 \ll\|a\|_2\sqrt{\log(2L)} .
\]
In particular for fixed \(C,e>0\), \(a\ne0\), \(h=J^{-1}\), \(2\le L\le J^C\),
\[
 s_A\ge J^e\|a\|_2
 \quad\Longrightarrow\quad
 \frac{\|\eta_A\|}{s_A}\ge J^{2-o(1)} .
\]
Take arbitrarily small \(\xi>0\) with \(C\xi<e\) and absorb the first term. The same two bounds hold for the primitive norm sums, by their mass lower bound and their inclusion in the full return sums.
