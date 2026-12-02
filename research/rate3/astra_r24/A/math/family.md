[PROVED] **F1.** Let \(F=\mathbb Q(\sqrt2),\ M=F(i),\ R=\mathbb Z[\sqrt2],\ O=\mathbb Z[\omega],\ \omega=e^{i\pi/4},\ \varpi=\sqrt2,\ \mathfrak p=(\varpi)\subset R,\ \mathfrak P=(1-\omega)\subset O\). For \(t\ge2,\ s=\varpi^t,\ N=s^2\), the actual \(\mathfrak p^t\) Hecke identity is
\[
 24^{-1}\sum_{g\in\mathcal G_t}\delta_{g\hat z}
 =6^{-1}\sum_{p\in D_t}\delta_p,\qquad
 D_t=s^{-1}\{(X,Y,Z)\in R^3:X^2+Y^2+Z^2=N\}
 \tag{1}
\]
by D1.1a in `astra_r22/math/latitude.md`. For \(I\subset(-1,1)\) an interval, set
\[
 \mathcal B=\{p\in D_t:p_3\in I\},\quad B=\#\mathcal B,\quad
 w_p=X_p+iY_p,\quad \alpha_p=\arg w_p,
 \quad F_Z(\ell)=\sum_{p\in\mathcal B:sp_3=Z}e^{i\ell\alpha_p},
 \quad S_\ell=\sum_Z F_Z(\ell).
\]
Then \(F_Z(0)\le N^{o(1)}\) and \(B\ll N^{o(1)}(1+N|I|)\), uniformly. Indeed \(w_p\bar w_p=N-Z^2\), so D1.1b–c and the ideal divisor bound give the first inequality, since \(0<|\mathrm N_{F/\mathbb Q}(N-Z^2)|\le N^2\) for represented nonpolar levels. For different represented levels, \(|Z^\bullet-Z'^\bullet|\le 2s\) at the second real place, hence \(|Z-Z'|\ge1/(2s)\). In (1), replacing every nonconstant \(A_j\) by \(2I\) gives the nonconstant even moments of \(Q_t(2)\Pi_C\delta_{\hat z}\). Its completion with mass \(2N-1\) is \(Q_t(2)\Pi_C\delta_{\hat z}+(2N-1-Q_t(2))\sigma\), with nonzero continuous part at \(4\mid t\). The tilted \(\rho_t\ll\nu_{\rm KM}\) in `astra_r21/math/minor.md`, C4.1, cannot equal any normalized nonzero degree-\(j\) Hecke evaluation measure \(\sum_b|F_{j,b}(\hat z)|^2\delta_{\lambda_{j,b}}/\Pi_j^C(\hat z,\hat z)\), which is atomic.

[PROVED] **F2.** For \(4\mid\ell\), put \(b=(\ell/4)\bmod 2\). Let \(\xi\colon (O/\mathfrak P^2)^\times\to\{\pm1\}\) satisfy \(\xi(1)=1,\xi(\omega)=-1\). Define
\[
 \chi_\ell((w))=(w/|w|)^\ell
 \begin{cases}1&b=0,\\ \xi(w)&b=1,\end{cases}
 \qquad
 A_\ell(\mathfrak a)=\sum_{\mathrm N_{M/F}\mathfrak A=\mathfrak a}\chi_\ell(\mathfrak A),
\]
on nonzero integral ideals, prime to \(\mathfrak P\) or \(\mathfrak p\) if \(b=1\). For \(Z/s\in I,\ |Z^\bullet|<s,\ d=N-Z^2,\ e=v_{\mathfrak p}(d)\),
\[
 F_Z(\ell)=
 \begin{cases}
 4 A_\ell((s-Z)) A_\ell((s+Z))&4\mid\ell,\ e=0,\\
 8 A_\ell((s-Z)) A_\ell((s+Z))&8\mid\ell,\ e\ge2,\\
 0&\text{otherwise}.
 \end{cases}                                                       \tag{2}
\]
Indeed \(O\) has class number one and \(O^\times=\mu_8(1+\sqrt2)^{\mathbb Z}\) by D1.1c and Kronecker applied after division by a real unit with the same relative norm. Thus \(\chi_\ell\) is multiplicative and independent of its generator. For every ideal of relative norm \((d)\), exactly eight generators have relative norm \(d\). For \(e=0\), four belong to \(R[i]=R+\varpi O\), namely those of residue \(1\bmod\mathfrak P^2\). Their \(\ell\)-phases coincide for \(4\mid\ell\) and equal \(\chi_\ell(\mathfrak A)\). For \(e=1\) the sole residue of valuation one is forbidden. For \(e\ge2\) all eight occur, so only \(8\mid\ell\) contributes. For \(4\nmid\ell\) use \(w\mapsto iw\). The two ideals \((s-Z),(s+Z)\) are coprime off \(\mathfrak p\) since their sum as elements is \(2s\). At \(\mathfrak p\) the unique ramified prime has residue degree one, so \(A_\ell(\mathfrak p^a)=\chi_\ell(\mathfrak P)^a\) when \(b=0\). This proves (2).

[PROVED] **F2a.** For \(k=\lfloor t/2\rfloor+3,\ n=2^k,\ c=n/(2s)\), B3.1 of \(\mathtt{computations.md}\) represents every state by
\[
 p=n^{-1}(2\Re(\bar u v),2\Im(\bar u v),2u\bar u-n),\qquad
 u,v\in O,\quad u\bar u+v\bar v=n.
\]
For \(m,n-m\) totally positive and \(8\mid\ell\), put
\[
 a_\ell(m)=\sum_{u\bar u=m}(u/|u|)^\ell,\quad
 Z_m=m/c-s,\quad \kappa(0)=1/2,\quad \kappa(1)=0,\quad
 \kappa(e)=1\quad(e\ge2).
\]
Then the true \(D_t\) band coefficient is the short shifted convolution
\[
 S_\ell=\frac18
 \sum_{\substack{m,n-m\gg0,\ m\in R\\2m/n-1\in I,\ Z_m\in R}}
 \kappa\big(v_{\mathfrak p}(N-Z_m^2)\big)\,
 \overline{a_\ell(m)}\,a_\ell(n-m).
\]
Indeed \(a_\ell(m)=8A_\ell((m))\in\mathbb R\) by the relative norm generator count and conjugation. The two complementary arguments are \(m=c(s+Z_m),\ n-m=c(s-Z_m)\), and \(c\in\{4,2\sqrt2\}\) has only the ramified prime factor. At that prime the factor is completely multiplicative, and
\[
 A_\ell((c))^2=A_\ell((c^2))=\chi_\ell(cO)=1
\]
by uniqueness of the ideal of relative norm \((c^2)\). Total positivity is equivalent to \(|Z_m|,|Z_m^\bullet|<s\). Formula (2) gives the stated normalization at each latitude.

[PROVED] **F3.** For each fixed \(\beta\ge5/2\), set \(H=\lfloor N^{1/\beta}\rfloor\), \(L=N/H\). There exists an interval \(I\subset[-2/3,2/3]\) of length \(\asymp H^{-1}\) and a subset \(\mathcal Z\subset R\) with
\[
 L\ll B\le L N^{o(1)},\qquad
 \left(H^{-1}\sum_{h=1}^H\left|\sum_{Z\in\mathcal Z} F_Z(8h)\right|^2\right)^{1/2}
 \gg N^{-o(1)}\frac L{\sqrt H}
 =L^{1-1/(2(\beta-1))-o(1)} .                                  \tag{3}
\]
Indeed every unit vector has a coordinate in \([-1/\sqrt3,1/\sqrt3]\). Clifford symmetry and \(\#D_t=12N-6\) give at least \((12N-6)/3\) points with third coordinate in that interval. Partition it into \(\asymp H\) equal intervals and take one with \(B\gg L\). Set \(r_Z=F_Z(0)\), \(R_* =\max_Z r_Z\le N^{o(1)}\). Fejér positivity and its value \(H+1\) at zero give
\[
 \sum_{|h|\le H}\left(1-\frac{|h|}{H+1}\right)\sum_Z |F_Z(8h)|^2
 \ge(H+1)B,\qquad \sum_Z r_Z^2\le R_* B .
\]
Some \(1\le h_0\le H\) has \(\sum_Z|F_Z(8h_0)|^2\gg B\), hence \(\sum_Z|F_Z(8h_0)|\gg B/R_*\). Every \(F_Z(8h_0)\) is real by \(w\mapsto\bar w\). One of its two sign classes gives \(\mathcal Z\) with \(|\sum_{Z\in\mathcal Z}F_Z(8h_0)|\gg B/R_*\), proving (3). In particular a bound \(N^{o(1)}L^{2/3-\delta}\), \(\delta>0\), uniform in arbitrary \(0,1\) multipliers on the complementary norm pairs of (2), contradicts (3).
For a partition \((I_v)_{v=1}^H\) of \([-1/\sqrt3,1/\sqrt3]\) into equal intervals, write \(F_{v,Z}\) for the corresponding \(F_Z\). There is a single \(\mathcal Z_*\subset R\) with
\[
 \left(H^{-2}\sum_{v=1}^H\sum_{h=1}^H
 \left|\sum_{Z\in\mathcal Z_*}F_{v,Z}(8h)\right|^2\right)^{1/2}
 \gg N^{-o(1)}L/\sqrt H .
\]
Indeed apply the same Fejér inequality on the union of the bands, of mass \(\gg N\). One \(h_0\) and one sign class \(\mathcal Z_*\) give
\(\big|\sum_{v=1}^H\sum_{Z\in\mathcal Z_*} F_{v,Z}(8h_0)\big|\gg N/R_*\). Cauchy–Schwarz in \(v\) gives the inequality.

[PROVED] **F4.** Fix \(J=N^{5/13},\ H=\lfloor\lfloor J\rfloor/16\rfloor\ge1\), \(|I|\le C/H\), \(U=N^{2/13}\), \(d_8(a)=\min_{j\in\mathbb Z}|a-j\pi/4|\). Let \(r=\lceil\log(2N)\rceil,\ \eta_r(u)=2r\mathbf1_{[-1/(4r),1/(4r)]}(u),\ f=\mathbf1_{[-3/2,3/2]}*\eta_r^{*r}\), with convolution on \(\mathbb R\) and natural logarithm. Write
\[
 K_H(a)=H^{-1}\sum_{h\in\mathbb Z} f(h/H)e^{8iha},\qquad
 \mathcal A_I=H^{-1}\sum_{h\ne0} f(h/H)|S_{8h}|^2 .
\]
For \(p,q\in\mathcal B\), put
\[
 d_Z=Z_q-Z_p,\qquad d_j=\varpi\,\mathrm{Im}(\bar w_p\omega^j w_q)\in R\ (0\le j<8),\qquad
 \Delta(p,q)=\min_{d\in\{d_Z,d_0,\ldots,d_7\}}|\mathrm N_{F/\mathbb Q}(d)|.
\]
Then, for ordered pairs,
\[
 \mathcal A_I=
 \sum_{\substack{p,q\in\mathcal B,\ \Delta(p,q)>U\\d_8(\alpha_p-\alpha_q)\le 16r/H}}
 K_H(\alpha_p-\alpha_q)-\frac{B^2}{H}+O(N^{10/13+o(1)}).        \tag{4}
\]
Indeed Fourier expansion gives the identity over all pairs with no error. Here \(0\le f\le1,\ f|_{[-1,1]}=1\), and \(\operatorname{supp}f\subset[-7/4,7/4]\), so \(\|K_H\|_\infty\ll1\) and all frequencies used satisfy \(8|h|\le14H\le J\). For \(\widehat f(u)=\int f(x)e^{-iux}\,dx\),
\[
 |\widehat f(u)|\le3\min(1,4r/|u|)^r,\qquad K_H(a)=\sum_{k\in\mathbb Z}\widehat f\big(H(2\pi k-8a)\big)
\]
by the Fourier transform of \(\eta_r\) and Poisson summation. If \(d_8(a)>16r/H\), the nearest term is \(O(32^{-r})\), and the remaining sum is \(O((4r/(\pi H))^r\zeta(r))\). Thus the angular tail is \(O(B^2 N^{-3})\). Both embeddings of every \(d\) are \(O(N)\) by (1). The number of possible \(d\) with \(|\mathrm N_{F/\mathbb Q}d|\le U\) is \(\ll(1+U)N^{o(1)}\), since for nonzero \(d\), at most \(\tau(n)\) ideals have norm \(n\), and at most \(O(1+\log N)\) associates of a generator have both embeddings \(O(N)\). For fixed \(p\), each value of \(d_Z\) contributes at most \(\max_ZF_Z(0)=N^{o(1)}\) choices of \(q\) by F1. For fixed \(p,j\) the equation \(d_j=d\) gives a fixed latitude of \(q\) about the horizontal unit normal to the line of azimuth \(\alpha_p-j\pi/4\), since its projection on that normal is \(d/(\varpi s|w_p|)\). Theorem 1 of `astra_longpair.md` at source \(\hat z\) bounds this exact fibre by \(N^{o(1)}\) uniformly. Thus the total omitted small-norm contribution is \(\ll B(1+U)N^{o(1)}\ll N^{10/13+o(1)}\), by F1. By (4), F5 is equivalent to \(\sup_{I\subset[-2/3,2/3],\ |I|\le C/H}\mathcal A_I\le N^{10/13+o(1)}\). For \(C\ge1\) this gives the cap and rate conclusions of C4 of \(\mathtt{calibration.md}\). Indeed take its bands of width \(1/\lfloor J\rfloor\) and use C2 with \(m'=H+1\). Then \((m')^{-1}\sum_{0<|h|\le H}(1-|h|/m')|S_{8h}|^2\le\mathcal A_I\), \(B/m'\ll N^{3/13+o(1)}\), and on each cap \(8m'|\phi_p-\phi_x|_{2\pi}\le16m'/J<\pi\) for large \(t\). Hence \(\sup_x\#(D_t\cap B(x,J^{-1}))\le N^{5/13+o(1)}\), implying every \(r=2\) rate below \(13/5\) by C3.

[OPEN] **F5.** With the notation of F4, uniformly for \(I\subset[-2/3,2/3]\), \(|I|\le C/H\),
\[
 \sum_{\substack{p,q\in\mathcal B,\ \Delta(p,q)>N^{2/13}\\d_8(\alpha_p-\alpha_q)\le 16r/H}}
 K_H(\alpha_p-\alpha_q)
 \ \le\ \frac{B^2}{H}+N^{10/13+o(1)} .
\]
