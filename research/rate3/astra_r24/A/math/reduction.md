[PROVED] **G1.** Let \(J=N^{5/13},\ L=N/J,\ \mathfrak p=(\sqrt2),\ a=2^{\lceil t/2\rceil}\). In the mesh band \(A_j\) of C1 put
\[
 z_p=a p_3\in R=\mathbb Z[\sqrt2],\quad b_p=a^2-z_p^2,\quad
 \mathfrak g(p,q)=(b_p,b_q)\subset R,\quad
 \mathrm n\mathfrak d=|R/\mathfrak d|.
\]
For \(Y\ge1\),
\[
 \max_j\#\{(p,q)\in A_j^2:\mathrm n\mathfrak g(p,q)\ge Y\}
 \ \ll\ N^{o(1)}(L+L^2/Y).
\]
Indeed \(|z_p^\bullet|\le a,\ |z_p|<a,\ b_p\ne0\), and the latitude multiplicity is \(N^{o(1)}\) by F1. In each residue class modulo any nonzero ideal \(\mathfrak d\), the window contains \(O(1+L/\mathrm n\mathfrak d)\) distinct \(z_p\). For two distinct elements the absolute norm of their difference is at least \(\mathrm n\mathfrak d\), the other embedding differs by \(\le2a\), and the first interval has length \(a/\lfloor J\rfloor\).

Write \(e=v_{\mathfrak p}(\mathfrak g),\ E=2^e\). If \(a\mid z_p\), then \(z_p/a\in R\) has both conjugates of absolute value at most one, and its physical absolute value is \(<1\). The norm gives \(z_p=0\). Otherwise \(v_{\mathfrak p}(b_p)=2v_{\mathfrak p}(z_p)<2v_{\mathfrak p}(a)\), as \(a\) is a power of \(\sqrt2\) up to a unit. Thus \(e\) is even and both \(z_p,z_q\) are divisible by \(\mathfrak p^{e/2}\). At fixed \(e\) there are \(O(1+L/\sqrt E)\) first latitudes. For \(E\ge Y\), the pair count at this \(e\) is \(\ll N^{o(1)}(1+L/\sqrt E)^2\). For \(E<Y\), the odd part \(\mathfrak d\) of \(\mathfrak g\) divides \((b_p)\), has norm \(\ge Y/E\), and requires \(z_q^2\equiv a^2\bmod\mathfrak d\). There are \(N^{o(1)}\) such divisors since \(|\mathrm N_{F/\mathbb Q}(b_p)|\ll N^2\), \(F=\mathbb Q(\sqrt2)\). For each such divisor at most \(2^{\omega(\mathfrak d)}=N^{o(1)}\) residue classes solve the congruence, by invertibility of \(2a\) off \(\mathfrak p\) and the two simple roots at each odd prime. Imposing \(\mathfrak p^{e/2}\mid(z_q)\) gives the same number of classes modulo \(\mathfrak d\mathfrak p^{e/2}\) by the Chinese remainder theorem. Hence the pair count at this \(e\) is at most
\[
 N^{o(1)}(1+L/\sqrt E)(1+L\sqrt E/Y)
 \ll N^{o(1)}(L+L^2/Y).
\]
There are \(O(1+t)\) choices of \(e\). The congruences and the count at \(\mathfrak p\) use the single complementary norm product \((a-z_p)(a+z_p)\) of the true orbit.

[PROVED] **G2.** Use \(u,\ i=i(p,q)\) from Q1, \(H=\lfloor\lfloor J\rfloor/16\rfloor,\ r=\lceil\log(2N)\rceil\), and put
\[
 d_1=d(p,T^i q),\qquad d_2=d(p^\bullet,(T^i q)^\bullet),\qquad
 \mathcal P_j=\{(p,q)\in A_j^2:d_8(\phi_p-\phi_q)\le16r/H\}.
\]
The nontrivial pairs with a second small distance satisfy, for \(0<\lambda\le1\),
\[
 \max_j\#\{(p,q)\in\mathcal P_j:p\ne T^i q,\ d_2\le\lambda\}
 \ll N^{2+o(1)}J^{-2}\lambda^2 .
\]
Indeed \(d_1\ll r/J\) by Q1. For lifts \(g,h\in G_u\) of \(p,T^i q\), put \(k=g^{-1}h\), \(\ell(k)=2s,\ S=2^s\). All conjugate rotations are isometries, by applying \({}^\bullet\) to their orthogonality identities. Write \(kz=(X,Y,Z)/S,\ z=e_3\). Then
\[
 0<S-Z=S(1-\cos d_1)\ll S(r/J)^2,\quad
 0<(S-Z)^\bullet=S(1-\cos d_2)\ll S\lambda^2 .
\]
In this rectangle, including zero as a comparison point, distinct elements of \(R\) have first coordinates separated by \(\gg(S\lambda^2)^{-1}\) by the norm. There are \(O(S^2(r/J)^2\lambda^2)\) nonzero values. Each gives at most \(N^{o(1)}\) quotients by Q3's fibre argument. For each \(k\) there are \(24(2^{u-s+1}-1)\ll N/S\) lift pairs by Q1. Sum over the eight rotations and the dyadic \(S\le2^u\).

[PROVED] **G3.** With \(K_H\) from F4, write
\[
 \begin{aligned}
 U&=N^{15/104},&Y&=N^{49/104},&
 S_0&=N^{29/52},&\lambda&=N^{-49/208},\\
 \mathcal R_j
 &=\{(p,q)\in\mathcal P_j:\ 
      \Delta(p,q)>U,\ \mathrm n\mathfrak g(p,q)<Y,\
      2^{d_u(p,T^{i(p,q)}q)/2}>S_0,\ d_2>\lambda\},\\
 P_j^*&=\sum_{(p,q)\in\mathcal R_j}K_H(\phi_p-\phi_q).
 \end{aligned}
\]
Here \(\Delta(p,q)\) is the minimum absolute norm of the nine differences in F4. With \(f\) the frequency weight there, let \(\mathcal A_j=H^{-1}\sum_{h\ne0} f(h/H)|S_{8h}(j)|^2\). Uniformly on the entire mesh,
\[
 \max_{0\le j\le j_*}
 \left|\mathcal A_j-\left(P_j^*-\frac{B_j^2}{H}\right)\right|
 \le N^{79/104+o(1)} .
\]
Indeed F4 removes the outside of \(\mathcal P_j\) at cost \(O(B_j^2N^{-3})\), and \(\|K_H\|_\infty\ll1\). For \(\Delta\le U\) its fibre count costs \(N^{o(1)}L(1+U)\). G1 costs \(N^{o(1)}(L+L^2/Y)\). For \(2^{d_u/2}\le S_0\), the counting proof of Q4 on the single range \(Jd_8\ll r\) costs
\[
 N^{o(1)}\left[B_j+r^2\left(NS_0/J^3+\sqrt N S_0^{3/2}/J^{3/2}\right)\right].
\]
The coincident points are included here. G2 costs \(N^{2+o(1)}J^{-2}\lambda^2\) for the remaining pairs. Each bound is \(\le N^{79/104+o(1)}\), since
\[
     LU=L^2/Y=\sqrt N S_0^{3/2}/J^{3/2}=N^2J^{-2}\lambda^2=N^{79/104}.
\]
Consequently
\[
 \begin{aligned}
 \max_j(P_j^*-B_j^2/H)\le N^{10/13+o(1)}
 &\ \Longleftrightarrow\ \max_j\mathcal A_j\le N^{10/13+o(1)}
 \\[-2pt]&\ \Longrightarrow\
 \sup_{x\in S^2}\#\{p\in D_t:d(x,p)\le N^{-5/13}\}\le N^{5/13+o(1)}
 \\[-2pt]&\ \Longrightarrow\ \{\alpha<13/5\}_{r=2}.
 \end{aligned}
\]
The first implication to the cap uses F4's Fejér inequality at \(m'=H+1\), and the last uses C3. For \(B_j\asymp L\), \(B_j^2/H\asymp N^{88/104}\), the admissible excess is \(N^{80/104+o(1)}\), and the discarded error is \(N^{79/104+o(1)}\).

[PROVED] **G4.** For every sufficiently large \(t\), there exist a mesh index \(j\) and real coefficients \(c_Z\) on its represented latitudes \(Z=(\sqrt2)^t p_3\) such that
\[
 \begin{gathered}
 B_j\gg L,\qquad |c_Z-1|\le N^{-1/52},\qquad
 \sum_{p\in A_j}c_{Z_p}=B_j,\\
 \sum_{(p,q)\in\mathcal R_j}c_{Z_p}c_{Z_q}K_H(\phi_p-\phi_q)-B_j^2/H
 \ \ge\ N^{21/26-o(1)},\qquad \frac{21}{26}>\frac{10}{13}.
 \end{gathered}
\]
Indeed Clifford symmetry puts \(\gg N\) states in \(0\le p_3\le1/\sqrt3\), since each point has some coordinate of absolute value \(\le1/\sqrt3\). Among \(O(J)\) mesh bands choose one with \(B_j\gg L\). The Fejér argument of F3 at \(H=\lfloor\lfloor J\rfloor/16\rfloor\) gives \(1\le h_0\le H\) and real fibre coefficients \(a_Z=F_Z(8h_0)\) with \(A:=\sum_Z|a_Z|\ge B_j N^{-o(1)}\). Put \(S=\sum_Z a_Z,\ n_Z=F_Z(0),\ d_Z=\operatorname{sgn}(a_Z),\ d_*=\sum_Z n_Zd_Z/B_j\).
If \(|S|\ge A/2\), use \(c_Z=1\). Otherwise \(A-d_*S\ge A/2\). For one choice of sign in
\[
 c_Z=1\pm\tfrac12N^{-1/52}(d_Z-d_*)
\]
we have \(\big|\sum_Z c_Za_Z\big|\ge \tfrac14 N^{-1/52}A\), by subtracting the two possible sums. The total mass is exactly \(B_j\) for either sign. As \(f(h_0/H)=1\) and \(f\ge0\), the weighted frequency sum is at least
\[
 \frac1H\left|\sum_Z c_Za_Z\right|^2
 \gg N^{-1/26-o(1)}L^2/H=N^{21/26-o(1)} .
\]
The Fourier expansion has the same constant term \(B_j^2/H\). Every deletion in G3 bounds an absolute pair sum, so \(|c_Z|\le2\) multiplies its error by at most four. Subtracting \(O(N^{79/104+o(1)})\) proves the inequality.

[OPEN] **G5.** For the \(\mathfrak p^t\) state ball, \(N=2^t,\ J=N^{5/13}\), and the unweighted \(\mathcal R_j\) in G3,
\[
 \forall\eta>0\quad\exists C_\eta,t_\eta\quad\forall t\ge t_\eta:\qquad
 \max_{0\le j\le\lfloor\lfloor J\rfloor(3^{-1/2}+J^{-1})\rfloor}
 \left[
   \sum_{(p,q)\in\mathcal R_j}K_H(\phi_p-\phi_q)
     -\frac{B_j^2}{H}
 \right]\ \le C_\eta N^{10/13+\eta}.
\]
