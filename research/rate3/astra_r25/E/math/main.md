[PROVED] **Lemma E0 (one-sided Hilbert coefficient reduction).** For \(N=2^t,\ J=N^{5/13}\), let \(V_j\) be the angular pair sum in mesh band \(I_j\) minus its exact constant \(B_j^2/m\), as in (E5). Let \(\mathcal T_j\) be the sum (E9a) of the coefficients \(\mu_R*A_{8r}\) over the four factors \(s-z,s+z,s-z-h,s+z+h\), with both divisor norms \(>N^{79/208}\) and their least common multiple of norm \(>N^{79/104}\). Then
\[
 \max_j\left|\sqrt{V_j}-\sqrt{(\mathcal T_j)_+}\right|
   \le N^{79/208+o(1)},\qquad
 \sup_{x\in S^2}\#(D_t\cap B(x,J^{-1}))
 \ll N^{79/208+o(1)}+\sqrt{\max_j(\mathcal T_j)_+}.
\]
*Proof.* (E9b), (E10). \(\square\)

[PROVED] **Lemma E1 (four-factor local term at the pole).**
Let \(F=\mathbb Q(\sqrt2),\ R=\mathbb Z[\sqrt2],\ \varpi=\sqrt2,\ s=\varpi^t,\ N=s^2,\ q=2N-1\).
Write \(h'\) for the second real embedding and \(\mathfrak S_t(h)\) for the normalized four-factor product of (LS) in `fixedsum.md`, including its dyadic reciprocity factor.
Let \(2\le J\le N\), let \(k=k_{16}\) be the density, relative to probability area, of sixteen successive isotropic spherical cap averages of radius \(1/J\), and let \(H_J\) be its zonal kernel (round 24C, K1).
Put
\[
 \begin{split}
 G_J(v)&=\tfrac14\int_{[-1,1]\cap[-1-v,1-v]} H_J(u,u+v)\,du,\qquad
 T(b)=\tfrac14(2-|b|)_+,\\
 M_t(J)&=\frac{\sqrt8\,q^2}{N}
  \sum_{h\in R\setminus\{0,2s,-2s\}}\mathfrak S_t(h)G_J(h/s)T(h'/s).
 \end{split}
\]
Then, uniformly in \(J\),
\[
 |M_t(J)-q^2|\ll_\eta NJN^\eta\quad(\eta>0).
 \tag{E1}
\]
In particular at \(J=N^{4/11}\) the absolute and relative errors are \(O(N^{15/11+o(1)})\) and \(O(N^{-7/11+o(1)})\), respectively.

*Proof.* Let \(P\) be uniform on \(S^2\) and \(Q\mid P\) have density \(k(d(P,Q))\). For a fixed pole the joint density of their latitudes is \(H_J(u,v)/4\) by azimuthal integration. Given \(r=|P-Q|\), the vector \(Q-P\) has uniform direction by simultaneous rotation invariance. The density of \(r\) is \(r k(2\arcsin(r/2))/2\) on \([0,2]\). Therefore
\[
 G_J(v)=\frac14\int_{|v|}^2 k(2\arcsin(r/2))\,dr\quad (|v|\le2),
 \qquad \int_{\mathbb R}G_J=\int_{\mathbb R}T=1 .
\]
In particular \(G_J\) is a positive mixture of indicators of symmetric intervals, of total mixing mass \(G_J(0)\ll J\): the cap density has supremum \(O(J^2)\), averaging is an \(L^\infty\) contraction, and \(r\le16/J\) on the support. The triangle \(T\) has such a representation of mass \(1/2\).
Integrate (LS) over the two interval radii. The integral of the rectangle area divided by \(\sqrt8\) is \(N/\sqrt8\). Its discrepancy contributes \(O_\eta(JN^\eta)\). Multiplication by \(\sqrt8\,q^2/N\) proves (E1). \(\square\)

[PROVED] **E2 (global shifted remainder).** For \(f_t(z)=\#\{p\in D_t:sp_3=z\}\), extended by zero, let
\[
 C_t(h)=\frac1{36}\sum_{z\in R:\,2z+h\ne0}
 f_t(z)f_t(z+h) H_J(z/s,(z+h)/s),
 \qquad
 L_t(h)=\frac{\sqrt8\,q^2}{N}\mathfrak S_t(h)G_J(h/s)T(h'/s)
\]
on \(h\notin\{0,\pm2s\}\), omitting zero fibres. At \(J=N^{4/11}\),
\[
 \sum_h C_t(h)-q^2=\sum_h\big(C_t(h)-L_t(h)\big)+O(N^{15/11+o(1)}).
\]
Thus (R3) is equivalent to \(\sum_h(C_t(h)-L_t(h))\le N^{16/11+o(1)}\). Indeed the only pair at shift \(\pm2s\) has \(2z+h=0\). K1 gives the restrictions \(|h|\le16s/J,\ |h'|\le2s\). Apply (E1). The density prefactor also satisfies
\[
 \sqrt8\,q^2/N=4\sqrt8\,N+O(1),\qquad
 \#D_t/(4N/\sqrt8)=6\sqrt2+O(N^{-1});
\]
the latter limiting density equals \(12/\sqrt2\) by the reciprocal-divisor factorization and its odd Euler product in `fixedsum.md`. \(\square\)

[OPEN] **E3.** For every \(\eta>0\), at \(J=N^{4/11}\),
\[
 \sum_{h\in R\setminus\{0,\pm2s\}}(C_t(h)-L_t(h))\ll_\eta N^{16/11+\eta}.
\]

[PROVED] **E4 (squareclasses of complementary norms).** Write \(b_z=N-z^2\), \(\mathfrak b_z=(b_z)\), and \(\operatorname{sf}(\mathfrak a)=\prod_{v_{\mathfrak l}(\mathfrak a)\ {\rm odd}}\mathfrak l\).
For fixed \(z\) with \(b_z\gg0\), and each totally positive squareclass \(c\in F_{++}^\times/F^{\times2}\),
\[
 \#\{w\in R: b_w\gg0,\ [b_z b_w]=c\}\le12(2t+1).
 \tag{E4}
\]
Indeed choose a totally positive representative \(d\) of \(c/[b_z]\). In \(E=F(\sqrt{-d})\), each \(w\) gives an algebraic integer \(w+\sqrt{-b_w}\) of relative norm \(N\), using the positive imaginary root at the first place. Its relative trace is \(2w\). Only the dyadic prime divides \((N)=(\varpi)^{2t}\); there are at most \(2t+1\) integral ideals of \(E\) of this relative norm, by the splitting law. Two generators of the same ideal with this norm differ by a unit of modulus one at all archimedean places. By Kronecker it is a root of unity. Its order divides \(|\mu(E)|\), with \(\varphi(|\mu(E)|)\le4\), so \(|\mu(E)|\le12\).
Equal squarefree kernel ideals of totally positive elements give equal squareclasses, since \(R\) is principal and its totally positive units are squares. There are \(O(X)\) possible kernel ideals of norm at most \(X\ge1\) (S2 in `spectral.md`). Consequently, in any mesh band of round 24A, C1, of mass \(B_j\),
\[
 \#\{(p,p')\in A_j^2:\ \mathrm N\operatorname{sf}(\mathfrak b_{sp_3}\mathfrak b_{sp'_3})\le X\}
 \ll B_j X N^{o(1)} .
\]
For each permitted \(w\), D1.1b,c give at most \(N^{o(1)}\) states. \(\square\)

[PROVED] **E5 (centered Hecke coefficient).** Let \(K=F(i),\ O=\mathbb Z[e^{i\pi/4}]\). For integral \(\mathfrak n\subset R\), set
\[
 \mathcal K_m(\mathfrak n)=
 \sum_{\mathrm N_{K/F}\mathfrak A=\mathfrak n}
 \left(F_m(8\arg\alpha_{\mathfrak A})-\frac1m\right),\qquad
 F_m(v)=\frac1{m^2}\left|\sum_{a=0}^{m-1}e^{iav}\right|^2,
 \quad \mathfrak A=(\alpha_{\mathfrak A})\subset O .
\]
All generators give the same summand by the unit description in round 24A, F2. Let \(B_j\) be the mass of \(A_j\) and let \(Z_j=\{sp_3:p\in A_j\}\). Put \(c_z=4(1+\mathbf1_{\varpi\mid z})\).
Writing \(\phi_p=\arg(p_1+ip_2)\), one has
\[
 \begin{split}
 V_j&=\sum_{p,p'\in A_j}F_m(8(\phi_p-\phi_{p'}))-B_j^2/m\\
 &=\sum_{z,w\in Z_j}c_z c_w
 \sum_{\substack{\mathfrak d\mid(\mathfrak b_z,\mathfrak b_w)\\
                \mathfrak l\mid\mathfrak d\ \Rightarrow\ \mathfrak l\ {\rm split\ in}\ K/F}}
 \mathcal K_m(\mathfrak b_z\mathfrak b_w/\mathfrak d^2).
 \tag{E5}
 \end{split}
\]
*Proof.* Take \(r\in\mathbb Z\) and \(A_r(\mathfrak n)=\sum_{\mathrm N_{K/F}\mathfrak A=\mathfrak n}e^{8ir\arg\alpha_{\mathfrak A}}\).
This is the real dihedral coefficient \(A_{8r}\) of F2; conjugation pairs its summands.
F2 gives \(\sum_{p:sp_3=z}e^{8ir\phi_p}=c_z A_r(\mathfrak b_z)\): the two linear factors \(s-z,s+z\) are coprime off \(\varpi\), the ramified coefficient is completely multiplicative, and \(v_\varpi(b_z)=0\) for \(\varpi\nmid z\), at least two otherwise.
At a split prime, write the two Satake parameters as \(u,u^{-1}\); their product is one since a generator of the extended base prime can be taken in \(F\). Then
\[
 D_a(u)D_b(u)=\sum_{k=0}^{\min(a,b)}D_{a+b-2k}(u),
 \qquad D_a(u)=\sum_{i=0}^a u^{a-2i},
\]
by multiplication of Laurent polynomials. At an inert prime, both exponents are even for represented levels; the unique ideal with each such relative norm has a generator in \(F\), giving coefficient one. At the ramified prime the two coefficients multiply. Multiplying these identities gives the inner divisor sum of (E5) with \(A_r\) in place of \(\mathcal K_m\). Multiply by \(m^{-1}(1-|r|/m)\) and sum over \(0<|r|<m\). The excluded frequency at each ordered pair subtracts its exact mass divided by \(m\), since \(c_z A_0(\mathfrak b_z)=f_t(z)\). \(\square\)

[PROVED] **E6 (one-sided reduction, uniformly in the centre).** Take
\[
 J=N^{5/13},\quad M=\lfloor J\rfloor,\quad m=1+\lfloor M/8\rfloor,
 \quad X=N^{15/104},\quad Y=N^{49/104},\quad L=N/J.
\]
Use \(A_j=\{p:j/M\le p_3<(j+1)/M\}\cap D_t\), \(0\le j\le j_*:=\lfloor M(3^{-1/2}+J^{-1})\rfloor\), for \(J\ge16\).
Let \(U_j\) be the right hand side of (E5) restricted to
\[
 w=z+h,\quad h\in R\setminus\{0\},\quad
 \mathrm N\operatorname{sf}(\mathfrak b_z\mathfrak b_{z+h})>X,\qquad
 \mathrm N(\mathfrak b_z,\mathfrak b_{z+h})<Y .
 \tag{E6a}
\]
Then
\[
 \max_j|V_j-U_j|\le N^{79/104+o(1)},\qquad
 \sup_{x\in S^2}\#(D_t\cap B(x,J^{-1}))
 \ll N^{3/13+o(1)}+\big(\max_j (U_j)_+ +N^{79/104+o(1)}\big)^{1/2}.
 \tag{E6b}
\]
Indeed \(|F_m-1/m|\le1\). The deleted small squareclasses in (E4) cost \(LX N^{o(1)}\), since \(B_j\le L N^{o(1)}\).
The deleted common ideals cost \((L+L^2/Y)N^{o(1)}\) by round 24A, G1: the ideal generator there for odd \(t\) is \(2b_z\), so the corresponding common-ideal norm is at least the one used here.
The diagonal \(w=z\) has squarefree kernel \(R\). The two powers \(LX,L^2/Y\) are both \(N^{79/104}\). These deletions use the per-pair identity in (E5) before any individual ideal term is bounded.
There are \(O(1+L)\) candidate shifts: \(|h|<s/M,\ |h'|\le2s\), with separation \(\ge1/(4s)\).
Round 24A, C2 gives the second bound by a Clifford permutation of the coordinates of each centre, using \(B_j/m\le N^{3/13+o(1)}\). \(\square\)

[PROVED] **E7 (scalar controls).** For the scalar measures of round 24A, C7, along \(8\mid t\), the zero band has every nonconstant coefficient of order \(8r\) equal to \(4b\), where \(b=\sqrt N\) or \(1+3c\sqrt N/(t+3)\), \(0<c<1\). Thus
\[
 V_0=16b^2(1-1/m)\gg_c N/(1+t)^2 .
\]
Indeed the area component has zero azimuthal moments at these frequencies and the four equatorial Clifford atoms have phase one. The Fejér weights sum to \(1-1/m\) away from zero. Hence neither control satisfies the bound on \(V_j\) resulting from (E6b)'s first estimate and \(\max_j U_j\le N^{10/13+o(1)}\). \(\square\)

[PROVED] **E8.** At the pole and \(J=N^{4/11}\), the normalized local term of (E1) satisfies
\[
 M_t(J)/q^2=1+O(N^{-7/11+o(1)}),\qquad
 (\mathrm{R3})\iff S_J(f_t-2P_{N^{4/11}})\le N^{16/11+o(1)}
\]
by E1 and S4 in `spectral.md`. At \(J=N^{5/13}\), (E5) cancels the angular constant \(B_j^2/m\) exactly and (E6) gives
\[
 \max_j U_j\le N^{80/104+o(1)}
 \quad\Longrightarrow\quad
 \sup_{x\in S^2}\#(D_t\cap B(x,N^{-5/13}))\le N^{5/13+o(1)}
 \quad\Longrightarrow\quad
 \{0<\alpha<13/5\}_{r=2}.
\]
The last implication follows by the bounded stabilizer and the convergent Gibbs series \(\sum_t 2^{-t(1/\alpha-5/13)+o(t)}\) as in round 24A, C3. \(\square\)

[PROVED] **E8a (single Fourier index of Hilbert cusp forms).** Put \(h_0=2^{\lceil t/2\rceil},\ \epsilon=t\bmod2,\ K_0=\lceil N^{41/104}\rceil\). For \(\ell=8r,\ 1\le r<m\), define
\[
 Y_{\ell,d}(u)=(1-u^2)^{\ell/2}P_d^{(\ell,\ell)}(u),\quad
 \Phi_j(u)=\Phi(Mu-j),\qquad
 c_{j,\ell,d}=\frac{\int_{-1}^1\Phi_jY_{\ell,d}\,du}
                    {\int_{-1}^1Y_{\ell,d}^2\,du},
\]
where \(0\le\Phi\in C_c^\infty((-1,2))\), \(\Phi|_{[0,1]}=1\).
Let \(H_{r,d}^{(\epsilon)}\) be the two Rankin–Cohen brackets in S7a,c of \(\mathtt{spectral.md}\), added at weight \((2\ell+2+2d,2)\). Set
\[
 \mathcal H_{j,r}=\sum_{0\le d\le K_0-8r}
 c_{j,8r,d}\frac{a_\infty(H_{r,d}^{(\epsilon)};2h_0)}
                       {16(2h_0)^d h_0^{8r}}.
\]
Then
\[
 \sup_{x\in S^2}\#(D_t\cap B(x,N^{-5/13}))
 \ll N^{3/13+o(1)}+\max_{0\le j\le j_*}\|(\mathcal H_{j,r})_r\|_m .
\]
In particular a bound \(N^{5/13+o(1)}\) on the last norm suffices for every two-round rate below \(13/5\).

*Proof.* \(Y_{\ell,d}(p_3)e^{i\ell\phi_p}\) spans order \(\ell\) in degree \(\ell+d\), by the associated Legendre formula in S7b. Thus \(c_{j,\ell,d}\) are the exact coefficients of \(G(p)=\Phi_j(p_3)e^{i\ell\phi_p}\) in this basis. All supports have \(|p_3|\le 9/10\) for large \(t\), and \(\|(-\Delta)^a G\|_2\ll_a J^{2a}\) by differentiation. On a degree block \(k<l\le2k\), the addition theorem and the spectral inequality give
\[
 \|P_{(k,2k]}G\|_\infty\ll k\|P_{(k,2k]}G\|_2
            \ll_a k(J/k)^{2a}.
\]
Summing at \(k=2^iK_0,\ i\ge0,\ a=230\), gives uniform projection error \(O(N^{(41-460)/104})\). Since \(|D_t|\ll N\), S7c gives
\(\sum_{p\in D_t}\Phi_j(p_3)e^{8ir\phi_p}=\mathcal H_{j,r}+O(N^{-3})\).
The polar terms vanish on the support. For the positive measure \(\sum_p\Phi_j(p_3)\delta_{\phi_p}\) the Fejér variance identity of E5 subtracts its exact squared mass divided by \(m\). This mass before squaring is \(O(LN^{o(1)})\) by the latitude spacing and fibre bound. In each mesh band \(\Phi_j\ge1\); the nonnegative Fejér majorant in the proof of C2 majorizes its contribution to the cap and works also after reflecting a negative band. This proves the estimate. In either scalar model of E7 the smooth zero band has all these nonconstant moments \(4b\), since \(\Phi(0)=1\) and the area contributes zero. The same projection error is \(O(N^{-3})\) by the model's total variation \(O(N)\), so its projected zero-band norm is \(\gg_c\sqrt N/(1+t)\). \(\square\)

[OPEN] **E8b.** For the fixed cut-off \(\Phi\) of Q8 in \(\mathtt{mesh\_checks.md}\),
\[
 \forall\eta>0,\qquad
 \max_{j\le j_*}\frac2m\sum_{r=1}^{m-1}
 (1-r/m)\left|\sum_{d=0}^{\lceil N^{41/104}\rceil-8r}
 c_{j,8r,d}\frac{a_\infty(H_{r,d}^{(t\bmod2)};2h_0)}
                       {16(2h_0)^d h_0^{8r}}\right|^2
 \ll_\eta N^{10/13+\eta}.
\]

[PROVED] **E9 (local subtraction and simultaneous large moduli).**
Use \(J,M,m,L,X,Y,I_j=[j/M,(j+1)/M)\) as in E6, and \(W,\mathcal Z,d_r=\mu_R*A_{8r},M_z=(\mathfrak b_z)_{\rm odd},\|\cdot\|_m\) as in A1 of \(\mathtt{angular.md}\). Set
\[
 \lambda=N^{-15/104},\quad D=N^{79/208},\quad P=N^{79/104},\quad
 v_j=(j+1/2)/M,\quad
 g_j(u)=\mathbf1_{I_j}(u)-\frac1{M\lambda}W\!\left(\frac{u-v_j}{\lambda}\right).
\]
For odd ideals \(\mathfrak a,\mathfrak b\) and \(z,w\in\mathcal Z\), define
\[
 \begin{aligned}
 \Gamma_j(\mathfrak a)&=\sum_{z\in\mathcal Z:\,\mathfrak a\mid M_z}c_z g_j(z/s),\\
 B_m(\mathfrak a,\mathfrak b)&=\frac2m\sum_{r=1}^{m-1}(1-r/m)
                    d_r(\mathfrak a)\overline{d_r(\mathfrak b)},\\
 \mathcal T_j&=
 \sum_{\substack{z,w=z+h\in\mathcal Z\\
         \mathrm N\operatorname{sf}(\mathfrak b_z\mathfrak b_w)>X,\
         \mathrm N(M_z,M_w)<Y}}
 c_zc_w g_j(z/s)g_j(w/s)
 \sum_{\substack{\mathfrak a\mid M_z,\ \mathfrak b\mid M_w\\
        \min(\mathrm N\mathfrak a,\mathrm N\mathfrak b)>D,\
        \mathrm N[\mathfrak a,\mathfrak b]>P}}
 B_m(\mathfrak a,\mathfrak b),
 \end{aligned}                                                        \tag{E9a}
\]
where \([\mathfrak a,\mathfrak b]=\mathfrak a\cap\mathfrak b\). Then, uniformly on the mesh,
\[
 \left|\sqrt{V_j}-\sqrt{(\mathcal T_j)_+}\right|
   \le N^{79/208+o(1)} .                                              \tag{E9b}
\]
The support in (E9a) has \(0<|h|\le 2s\lambda,\ |h'|\le2s\).

*Proof.* Each \(W_j(u)=\lambda^{-1}W((u-v_j)/\lambda)\) is supported in a fixed compact subinterval of \((-1,1)\) for large \(N\). Its integral is one, so \(\int g_j=0\). Its total variation is \(O(1/\lambda)\) and \(M\lambda\gg1\).
The rectangle calculation of A1 at every odd ideal gives
\[
 |\Gamma_j(\mathfrak a)|\ll 2^{\omega(\mathfrak a)}\log(2N)
           (1+(M\lambda)^{-1}).
 \tag{E9c}
\]
For the removed angular term use \(G_{j,r}(p)=W_j(p_3)e^{8ir\phi_p}\). By differentiating on its support,
\[
 \|(-\Delta)^aG_{j,r}\|_{L^2(S^2)}\ll_a
      \lambda^{-1/2}(\lambda^{-1}+8r)^{2a}
 \ll_a \lambda^{-1/2}J^{2a}\qquad(a\in\mathbb N_0).
\]
At each fixed \(j\), projection to a spherical harmonic degree block preserves orthogonality in \(r\). A1's dyadic Bessel calculation with this norm and \(\nu_t=\sum_{p\in D_t}\delta_p\) yields
\[
  \|(M^{-1}\nu_t(G_{j,r}))_r\|_m
   \ll (1+t)\sqrt{N/(J\lambda)}=(1+t)N^{79/208}.
\]
Set \(Z_{j,r}=\sum_{\mathrm N\mathfrak a>D}d_r(\mathfrak a)\Gamma_j(\mathfrak a)\).
F2 and Möbius inversion give the full sum with all norms as in A1. By (E9c) and the uniform divisor bound, the portion with \(\mathrm N\mathfrak a\le D\) is \(O(DN^{o(1)})\) for every \(r\).
Thus \(\big|\sqrt{V_j}-\|Z_j\|_m\big|\le N^{79/208+o(1)}\).

On squaring \(\|Z_j\|_m\), the terms with \(\mathrm N[\mathfrak a,\mathfrak b]\le P\) have total absolute value at most
\[
 \sum_{\mathrm N\mathfrak l\le P}\ \
 \sum_{\mathfrak a,\mathfrak b\mid\mathfrak l}
 |\Gamma_j(\mathfrak a)\Gamma_j(\mathfrak b) B_m(\mathfrak a,\mathfrak b)|
 \le PN^{o(1)}.
 \tag{E9d}
\]
Indeed (E9c), \(|d_r(\mathfrak a)|\le\tau_R(\mathfrak a)^2\), and the number of divisors of \(\mathfrak l\) bound the inner sum by \(N^{o(1)}\). Counting \(\mathfrak l\) costs \(O(P)\). Here \(P/(N/J)=N^{15/104}\).

Expand the remaining \(\Gamma_j\)'s, and set \(b_j(z)=|c_z g_j(z/s)|\). Norm spacing gives \(\sum_z b_j(z)\ll L\): the two intervals have lengths \(1/M\) and \(O(\lambda)\), with weights \(O(1)\) and \(O(1/(M\lambda))\), respectively. For any odd \(\mathfrak g\), the same spacing in each root class gives
\[
 \sum_{w:\,\mathfrak g\mid M_w} b_j(w)
 \ll 2^{\omega(\mathfrak g)}
 \left(1+L/\mathrm N\mathfrak g+(M\lambda)^{-1}\right).
\]
In either interval distinct \(w\) of a given class have first coordinates separated by at least \(\mathrm N\mathfrak g/(2s)\). For a fixed \(z\) there are \(N^{o(1)}\) divisors of \(M_z\); those of norm at least \(Y\) cost \(N^{o(1)}(1+L/Y)\) in \(w\). E4 gives \(O(X(1+t))\) possible \(w\) for the squareclass deletion. For each pair the sum of absolute divisor coefficients is \(N^{o(1)}\), also at unrepresented latitudes since \(\mathrm N M_z\le N^2\). The two deletions together cost
\[
 N^{o(1)}(L+L^2/Y+LX)=N^{79/104+o(1)} .
\]
Hence \(\big|\|Z_j\|_m^2-\mathcal T_j\big|\le N^{79/104+o(1)}\). Apply \(|\sqrt a-\sqrt{b_+}|\le\sqrt{|a-b|}\) for \(a\ge0\). On the support, \(|z/s-v_j|,|w/s-v_j|\le \lambda\) for all sufficiently large \(t\). The diagonal is deleted by the squareclass condition. \(\square\)

[PROVED] **E10.** The four-factor local sum at the pole has error \(O(N^{15/11+o(1)})\) about \((2N-1)^2\) at \(J=N^{4/11}\). At \(J=N^{5/13}\) the simultaneous restrictions (E9a) give
\[
 \begin{aligned}
 \sup_{x\in S^2}\#(D_t\cap B(x,N^{-5/13}))
 &\ll N^{79/208+o(1)}+\sqrt{\max_{0\le j\le j_*}(\mathcal T_j)_+},\\
 \max_j\mathcal T_j\le N^{10/13+o(1)}
 &\quad\Longleftrightarrow\quad \max_j V_j\le N^{10/13+o(1)}
 \quad\Longrightarrow\quad \{0<\alpha<13/5\}_{r=2}.
 \end{aligned}
\]
Apply E1, E9b and round 24A, C2 with \(B_j/m\le N^{3/13+o(1)}\), then E8. The admissible exponent in the squared norm is \(80/104\), and the error in (E9b) is \(N^{79/208+o(1)}\) in the norm. The two scalar controls violate the equivalent bound on \(V_0\) by E7. \(\square\)

[OPEN] **E11.**
\[
 \begin{gathered}
 N=2^t,\quad J=N^{5/13},\quad |h|/s\le 2N^{-15/104},\quad
 I_j=[j/\lfloor J\rfloor,(j+1)/\lfloor J\rfloor),\\
 \min(\mathrm N\mathfrak a,\mathrm N\mathfrak b)>N^{79/208},\qquad
 \mathrm N[\mathfrak a,\mathfrak b]>N^{79/104},\qquad
 \mathrm N(M_z,M_{z+h})<N^{49/104},\qquad
 \mathrm N\operatorname{sf}(\mathfrak b_z\mathfrak b_{z+h})>N^{15/104},\\
 \forall\eta>0\quad\exists C_\eta,t_\eta\quad\forall t\ge t_\eta:\qquad
 \max_{0\le j\le\lfloor\lfloor J\rfloor(3^{-1/2}+J^{-1})\rfloor}
 \mathcal T_j\le C_\eta N^{10/13+\eta},\qquad
 \mathcal T_j\ \text{as in (E9a)}.
 \end{gathered}
\]
