[PROVED] **Lemma A1 (centered complementary divisors).**
Let \(N=2^t,\ J=N^{5/13}\ge16,\ M=\lfloor J\rfloor,\ m=1+\lfloor M/8\rfloor,\ I_j=[j/M,(j+1)/M)\),
\(0\le j\le j_*=\lfloor M(3^{-1/2}+J^{-1})\rfloor\).
Write \(R=\mathbb Z[\sqrt2],\ \varpi=\sqrt2,\ s=\varpi^t,\ F=\mathbb Q(\sqrt2),\ E=F(i),\ \mathcal O=\mathbb Z[e^{\pi i/4}]\).
For \(1\le r<m\) and odd integral ideals of \(R\), set
\[
 A_{8r}(\mathfrak a)=\sum_{\mathrm N_{E/F}\mathfrak A=\mathfrak a}\chi_{8r}(\mathfrak A),\qquad
 \chi_{8r}((v))=(v/|v|)^{8r},\qquad d_r=\mu_R*A_{8r}
\]
with ideal Dirichlet convolution, ideal Möbius function \(\mu_R\), and the chosen complex embedding of F2.
Put
\[
 \begin{gathered}
 W(u)=C\exp\!\left(-\frac1{1-(4u/3)^2}\right)\quad (|u|<3/4),\qquad
 W(u)=0\quad(|u|\ge3/4),\qquad \int_{-1}^1W(u)\,du=1,\\
 c_j(u)=\mathbf1_{I_j}(u)-M^{-1}W(u),\qquad
 \mathcal Z=\{z\in R:|z|<s,\ |z'|<s\},\quad
 b_z=(s-z)(s+z),\quad M_z=((b_z))_{\rm odd},\quad
 c(z)=1-\tfrac12\mathbf1_{\varpi\nmid z},\\
 Z_{j,r}^{>D}=\sum_{z\in\mathcal Z}8c(z)c_j(z/s)
              \sum_{\substack{\mathfrak a\mid M_z\\ \mathrm N\mathfrak a>D}} d_r(\mathfrak a),\qquad
 \|v\|_m^2=\frac2m\sum_{r=1}^{m-1}(1-r/m)|v_r|^2.
 \end{gathered}
\]
For \(S_{8r}(j)=\sum_{p\in D_t:\,p_3\in I_j}e^{8ir\arg(p_1+ip_2)}\) and \(1\le D\le N\),
\[
 \max_{j\le j_*}\|(S_{8r}(j)-Z_{j,r}^{>D})_{r=1}^{m-1}\|_m
 \ll_\eta D N^\eta+(1+t)\sqrt{N/J}\qquad(\eta>0).
                                                                    \tag{A1}
\]

*Proof.* For \(z\in\mathcal Z\) define
\(F_z(8r)=\sum_{p\in D_t:\,sp_3=z}e^{8ir\arg(p_1+ip_2)}\), including empty sums.
The dyadic valuation of \(b_z\) is even: it equals \(2v_\varpi(z)\) for \(v_\varpi(z)<t\), and \(2t\) in the remaining case \(z=0\) by S1. The ramified local factor in F2 is completely multiplicative; its square at \(\varpi R\) is \(\chi_{8r}(\varpi\mathcal O)=1\). Thus F2 and Möbius inversion give
\[
 F_z(8r)=8c(z)A_{8r}(M_z)
        =8c(z)\sum_{\mathfrak a\mid M_z} d_r(\mathfrak a),
 \qquad |d_r(\mathfrak a)|\le\tau_R(\mathfrak a)^2 .
\]
Indeed \(|A_{8r}(\mathfrak l^k)|\le k+1\) by the ideal norm equation, so \(|d_r(\mathfrak l^k)|\le2k+1\) for \(k\ge1\); multiplicativity gives the bound.
Write
\[
 \Gamma_j(\mathfrak a)=\sum_{z\in\mathcal Z:\ \mathfrak a\mid M_z}8c(z)c_j(z/s).
\]
For fixed odd \(\mathfrak a\) there are \(2^{\omega(\mathfrak a)}\) classes modulo \(\mathfrak a\) solving \(\mathfrak a\mid(b_z)\), by coprimality of \(\mathfrak a\) and \((2s)\). After the two classes modulo \(\varpi\) are imposed, S2's rectangle discrepancy is \(O(\log(2N))\) per class. It applies to the interval \(I_j\) and by Stieltjes integration to \(W\), with loss at most \(O(1+\|W\|_{\rm BV})\). The area terms cancel exactly since \(\int_{-1}^1 c_j(u)\,du=0\). Hence, uniformly for every odd \(\mathfrak a\) of any norm,
\[
 |\Gamma_j(\mathfrak a)|\ll 2^{\omega(\mathfrak a)}\log(2N),
 \qquad Q(\mathfrak a)>N^2\ \Longrightarrow\ \Gamma_j(\mathfrak a)=0
\]
since \(Q(M_z)\le N^2\), writing \(Q(\mathfrak a)=\mathrm N\mathfrak a\). It follows that
\[
 \max_{j,r}\left|\sum_{z\in\mathcal Z}8c(z)c_j(z/s)
     \sum_{\mathfrak a\mid M_z,\ \mathrm N\mathfrak a\le D}d_r(\mathfrak a)\right|
 \ll \log(2N)\sum_{\mathrm N\mathfrak a\le D}2^{\omega(\mathfrak a)}\tau_R(\mathfrak a)^2
 \ll_\eta D N^\eta .
\]
Here the ideal divisor bound gives \(2^{\omega(\mathfrak a)}\tau_R(\mathfrak a)^2\ll_\eta(\mathrm N\mathfrak a)^\eta\), and S2 counts the ideals.

For \(\nu_t=\sum_{p\in D_t}\delta_p,\ g_r(p)=W(p_3)e^{8ir\arg(p_1+ip_2)}\), extend \(g_r=0\) at the poles. Let \(P_K\) project to spherical harmonic degrees \(K\le l<2K\), \(K=2^k,\ k\ge0\), in probability area measure. The genuine Hecke identity \(\nu_t=6Q_t(\widetilde A)\Pi_C\delta_{e_3}\) of round 24A, C7, and the Ramanujan bound \(\|Q_t(\widetilde A)\|\le(1+t)\sqrt N\) in the nonconstant degrees imply
\[
 \|P_K\nu_t\|_2\ll(1+t)\sqrt N\,K
\]
by the addition theorem \(\|P_K\delta_{e_3}\|_2^2=\sum_{K\le l<2K}(2l+1)\).
The \(P_Kg_r\) are pairwise orthogonal under axial rotations. Since \(W\) is smooth and supported away from the poles, \(\|(-\Delta)^a g_r\|_2\ll_a (1+8r)^{2a}\) for each integer \(a\ge0\). Spectral projection and Bessel's inequality give
\[
 \left(\sum_r|\langle P_K\nu_t,P_Kg_r\rangle|^2\right)^{1/2}
 \le\|P_K\nu_t\|_2 \max_r\|P_Kg_r\|_2
 \ll_a(1+t)\sqrt N\,K(1+K/J)^{-2a}.
\]
The constant harmonic of every \(g_r\) is zero. The dyadic triangle inequality with \(a=2\) yields
\[
 \sum_{r=1}^{m-1}|\nu_t(g_r)|^2\ll (1+t)^2NJ^2,
 \qquad \|(M^{-1}\nu_t(g_r))_r\|_m\ll(1+t)\sqrt{N/J}.
\]
Finally \(S_{8r}(j)=\sum_z c_j(z/s)F_z(8r)+M^{-1}\nu_t(g_r)\), which proves (A1). \(\square\)

[PROVED] **A2.** Set \(J=N^{5/13},\ 1\le D=D(N)\le J\), \(B_j=\#\{p\in D_t:p_3\in I_j\}\). Then
\[
 \begin{aligned}
 \max_j\|(Z_{j,r}^{>D})_r\|_m^2\le N^{10/13+o(1)}
 &\quad\Longleftrightarrow\quad \max_j V_j\le N^{10/13+o(1)}
 \\
 &\quad\Longrightarrow\quad
 \sup_{x\in S^2}\#(D_t\cap B(x,N^{-5/13}))\le N^{5/13+o(1)}
 \quad\Longrightarrow\quad\{0<\alpha<13/5\}_{r=2}.
 \end{aligned}
\]
Indeed for \(F_m(v)=m^{-2}|\sum_{a=0}^{m-1}e^{iav}|^2\), the exact projection removes the mass of the actual band:
\[
 V_j=\sum_{p,q:\ p,q\in D_t,\ p_3,q_3\in I_j}F_m(8(\phi_p-\phi_q))-B_j^2/m
    =\|(S_{8r}(j))_r\|_m^2.
\]
Use (A1), \((N/J)^{1/2}=N^{4/13}\), and the triangle inequality in both directions. In particular \(D=N^{79/208}\) gives additive norm error \(N^{79/208+o(1)}\), with \(79/208<5/13\). The last implications are C2–C4 of round 24A, since \(B_j/m\ll N^{3/13+o(1)}\).
For each of the scalar controls in C7 at \(8\mid t\), \(S_{8r}^*(0)=4b_t\) for all \(1\le r<m\), with \(|b_t|\gg\sqrt N/(t+3)\); hence \(V_0^*=16(1-1/m)|b_t|^2\gg N/(t+3)^2\). \(\square\)

[OPEN] **A3.** For every \(\eta>0\) at \(J=N^{5/13}\),
\[
 \max_{0\le j\le j_*}
 \frac2m\sum_{r=1}^{m-1}\left(1-\frac rm\right)
 \sum_{z,w\in\mathcal Z}64c(z)c(w)c_j(z/s)c_j(w/s)
 \sum_{\substack{\mathfrak a\mid((s-z)(s+z))_{\rm odd},\ \mathrm N\mathfrak a>J\\
                   \mathfrak b\mid((s-w)(s+w))_{\rm odd},\ \mathrm N\mathfrak b>J}}
 d_r(\mathfrak a)\overline{d_r(\mathfrak b)}
 \ll_\eta N^{10/13+\eta}.
\]
