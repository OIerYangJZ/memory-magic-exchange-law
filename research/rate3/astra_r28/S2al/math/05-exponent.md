[PROVED] Put
\[
 d_k=\frac{k-1}{129k+255}\quad(k\ge2),\qquad
 d_2=\frac1{513},\qquad d_\infty=\frac1{129}.
\]
For the amplified coefficient of \(01\)-kernel,
\[
 \boxed{\quad 0<d<d_\infty\ \Longrightarrow\
 \sup_{x\in\mathcal U_t}a_t(x)\le J^{-1/4-d/2}
 \quad(t\ge t_0(d)).\quad}                                             \tag{1}
\]
At \(d=d_\infty\),
\[
 \boxed{\quad\sup_{x\in\mathcal U_t}a_t(x)
          \le J^{-1/4-1/258+o(1)}.\quad}                               \tag{2}
\]
The same bounds hold on \(\mathcal R_t\). With a second quadric alone, (1) holds for \(0<d<d_2\), and at \(d=d_2\) its right-hand side is \(J^{-1/4-1/1026+o(1)}\).

*Proof.* Put \(\rho=3d/2\) and
\[
 \Lambda_k(\rho)=\frac{k-1}{8(k+2)}-\frac{3k+5}{4(k+2)}\rho .
\]
For fixed \(k\) and \(8\rho\le\lambda\le\Lambda_k(\rho)\), \(0<\rho\le1/86\), apply \(03\)-packets to \(2\mathscr W_{m,x}\) at its own norm \(4n_tm\), and \(04\)-sections to the at most \(k\) resulting hyperplanes per packet. Uniformly in the mixed norm and \(x\in S^2\),
\[
 |\mathscr W_{m,x}|\le
 J^{1+(10\rho-\lambda)/16+o(1)}+J^{1-\rho/8+o(1)} .
 \tag{3}
\]
By \(01\)-kernel (1), \(p^2/b\ll1\) gives the same upper bound up to a constant for \(K_t(x)\). Here \(\Lambda_k(\rho)\ge10\rho\) is equivalent to \(d\le d_k\). At \(\lambda=\Lambda_k(\rho)\), \(d<d_k\), put
\[
 \delta=\min\{\rho/8,\,(\lambda-10\rho)/16\}>0.
\]
By \(01\)-kernel (2), \(c_x\asymp1\) on \(\mathcal R_t\) and \(q_tb m_{2r}\ge0\), whence
\[
 \sup_{\mathcal R_t}a_t\le J^{-1/4-d/2-\delta+o(1)}.
\]
At \(d=d_k\), take \(\lambda=10\rho\) in (3). Since \(d_k\uparrow d_\infty\), every \(d<d_\infty\) in (1) admits a fixed \(k\) with \(d<d_k\). At \(d=d_\infty\) one has \(\rho=1/86\) and \(\Lambda_k(\rho)\uparrow10\rho\). For all sufficiently large fixed \(k\) take \(\lambda=\Lambda_k(\rho)>8\rho\), giving
\[
 \limsup_{t\to\infty}
 \frac{\log(1+\sup_{S^2}K_t)}{\log J}
 \le 1+\frac{10\rho-\Lambda_k(\rho)}{16}.
\]
Infimizing in \(k\) gives (2). The checked S2 reduction (24B P4) therefore gives \((0,647/258)\subseteq\mathfrak R_2\), where \(\mathfrak R_2\) denotes the two-round exchange rates. \(\square\)

[PROVED] Let \(\mathsf C(\tau)\) mean
\[
 \sup_x\#(D_t\cap B(x,N^{-2/5}))\le N^{2/5-\tau+o(1)} .
\]
At critical depth alone the degree-\(k\) estimates above give
\[
 \mathsf C(\tau_k),\qquad
 \tau_k=\frac{k-1}{320(k+2)},\qquad
 \mathsf C(1/320).
 \tag{4}
\]
The exponents from the transfer \(\mathsf C(\tau)\Rightarrow {\rm S2}(d)\) of 26Z (7), and the exponents from (3), satisfy
\[
 \begin{array}{c|c|c}
 &5\tau/3 & d\text{ from (3), in the exponent}\\ \hline
 k=2 &1/768&1/513\\
 k\to\infty &1/192&1/129
 \end{array} .
 \tag{5}
\]

*Proof.* In the unmixed shell set \(J_0=N^{2/5}\), \(r=J_0^{-1}\), \(\rho=0\), \(\lambda=(k-1)/(8(k+2))\), \(\delta=\lambda/16\). Use caps of radius \(r\) and exponents to base \(J_0\). The checked \(26\mathrm Y\) bound and bounded overlap of comparable phase partitions give \(\sum_F a_F^4\le J_0^{1+o(1)}\). The determinant and slicing of \(03\)-packets give \(J_0^{1-\delta+o(1)}\) points outside the hyperplanes. In \(04\)-sections retain sets \(E\) with \(|E|=J_0^{\lambda+z+o(1)}\), \(z\ge-\delta-o(1)\). Smaller sets cost \(O_k(J_0^{1-\delta})\). Intervals of length at most \(BJ_0^{-2\delta}\) occupy \(O_k(J_0^{1-2\delta})\) fine cells in total, giving \(J_0^{1-3\delta/2+o(1)}\) points by Hölder. In the notation of \(04\)-sections (3), (6), \(C_0=1/4\), \(A=1-2\lambda\),
\[
 y\le G-1/4-3z+o(1),\qquad
 2y-X\le G-4z+o(1),\qquad 4y-2\gamma\le 2G-1-12z+o(1).
\]
For the longer intervals the per-normal packet exponent is \(A-G+2\delta+o(1)\). Including the occupancy, the three exponents from rank two, rank four and the zero branch are at most
\[
 1-\lambda+5\delta,\qquad 1-3\lambda+13\delta,\qquad
 1-\lambda-\tfrac14+4\delta
\]
up to \(o(1)\). Each is \(\le1-\delta\). The state count is bounded by the signed numerator count. Thus \(\tau_k=2\delta/5\). Taking the infimum of the cap exponents after the depth limsup gives \(\mathsf C(1/320)\).

For the transfer, choose \(n,u\) from \(01\)-kernel (3), and translate each row back to depth \(n\). Under \(\mathsf C(\tau)\) each row costs \(O((2^n)^{2/5-\tau+o(1)})\), since the signed pole multiplicity is eight by 25D D0.3. There are \(O(J^{3d/2})\) rows per norm. Thus \(K_t\le J^{1+3d/2-5\tau/2+o(1)}\). Substitution gives (5). \(\square\)

[CONDITIONAL: S4a] With the S4a value \(\tau=1/40000\), \(5\tau/3=1/24000\) in the transfer above.

[CONDITIONAL: S4c] With the S4c value \(\tau=1/20000\), \(5\tau/3=1/12000\) in the same transfer.

[PROVED] At \(8\mid t\), the two positive pole controls violate both the fourth-moment input on the mixed family and the resulting all-centre kernel estimate. Put \(q_t=2N-1\),
\[
 S^*=\ell_t I+(q_t-\ell_t)P_0,\qquad
 \ell_t=\begin{cases}
 \sqrt N&(\widetilde A=2I),\\
 1+3a\sqrt N/(t+3),\quad 0<a<1&(\rho_t).
 \end{cases}
\]
By 25D D0.4a and 24B P2 these are the pole compressions on \(C\)-invariants. The pole has mass \(\ge\ell_t/6\). For any positive lift, let \(b_F\) be the fine phase masses over \(B(k,3r)\) in the identity term. Then
\[
 \sum_F b_F^4\ge\frac{(\ell_t/6)^4}{(\#F)^3}
       \gg_a \frac{J^{2+2d}}{(t+3)^4},\qquad
 2+2d>1+4\rho\quad(0<d\le1/10).
\]
Moreover \(A^2-bI\) preserves nonnegativity, as do \(S^*\) and \(S^*-\ell_t I\). The six Clifford images of the pole have disjoint \(2r\)-caps for large \(J\), so
\[
 K_t[S^*](k)\ge\ell_t\,\langle B_{k,2r}, B_{k,r}\rangle/m_r
   =\ell_t/6\gg_a J^{5/4+d/2}/(t+3).
\]

[OPEN] For \(1/129<d\le1/10\), establish
\[
 \limsup_{t\to\infty}
 \frac{\log(1+\sup_{x\in\mathcal U_t}K_t(x))}{\log J}\le1,
 \qquad
 \sup_{x\in\mathcal U_t}a_t(x)\le J^{-1/4-d/2+o(1)} .
\]
At \(d=1/129\) the loss-free endpoint is
\(\sup_{\mathcal U_t}a_t(x)\le J^{-1/4-1/258}\) for all sufficiently large \(t\).

[PROVED] The two inequalities used for the determinant and for the nonhyperplane count to have upper exponent \(\le1\) have the feasibility region
\[
 \{\lambda:10\rho\le\lambda\le\Lambda_k(\rho)\}\ne\varnothing
 \quad\Longleftrightarrow\quad
 (86k+170)\rho\le k-1
 \quad\Longleftrightarrow\quad d\le d_k.
\]
Indeed \(8(k+2)\cdot10\rho+2(3k+5)\rho=(86k+170)\rho\).
For \(d>1/129\) even the limiting lower bound for the exponent on the right of \(03\)-packets (4), subject to its determinant inequality, is
\[
 1+\frac{10\rho-\sup_{k\ge2}\Lambda_k(\rho)}{16}
   =1+\frac{129d-1}{128}>1 \qquad(d\le1/10).
\]
