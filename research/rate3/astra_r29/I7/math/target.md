[CONDITIONAL: H1] For \(N=2^j,\ a=3/8\), the H1 profile for caps \(C_j\) and exact-cost coset tubes \(U_j\) gives
\[
 g(a)=\frac{47-54a}{67}=\frac{107}{268}=a+\frac{13}{536},
 \qquad g(47/121)=47/121,\qquad
 (0,121/47)\subset\mathfrak R_2\cap\mathfrak R_{\rm all}.
\]

[PROVED] Put \(e=N^{-3/8}\). Use the doubled signed shell \(Z\), \(X=X(\Pi_{v,x})\), \(\mathcal H(u)\) of \(\textit{section_lattice.md}\) and the nonlinear component unions \(\mathcal V_2,\mathcal V_{\le2}^{\rm aff}\) of \(\textit{surfaces.md}\). Define
\[
 \mathcal L=\mathcal H(5/136)\ \cup\ \mathcal V_2(1/140)\
                    \cup\ \mathcal V_{\le2}^{\rm aff}(1/200).
\]
Use height on the coefficients in the doubled, unnormalized numerator coordinates. For each frame let \(\mathcal B\) be the union of \(\mathcal L\) with any lists of the following sizes, with fixed degree bound on all nonlinear components. All list-size inequalities allow a uniform \(N^{o(1)}\) factor.
\[
\begin{array}{c|cc}
 &v=\mathbf k & v\in S^2\ {\rm arbitrary}\\ \hline
 \text{arbitrary affine hyperplanes}
      &N^{221/2320}&N^{1/32}\\
 \text{arbitrary nonlinear surface divisors}
      &N^{1/20}&N^{1/20}\\
 \text{proper pullbacks of base curves under }p_v
      &N^{17/80}&0
\end{array}
\]
In the first column one may further include all linear hyperplanes through zero of primitive normal height \(\le N^{29/320}\). Put \(H_{\rm aff}(z)=\min_{m\in O^4\setminus\{0\}}h(m,m\cdot z)\). Then
\[
 \begin{aligned}
 \sup_{x,v}\#(X\cap\mathcal B)&\le N^{29/80+o(1)},\\
 z\in X\setminus\mathcal B&\ \Longrightarrow\
              N^{5/136}<H_{\rm aff}(z)\ll N^{1/8},\\
 D_x(e)\le N^{-1/4-1/80},\ v=\mathbf k
       &\ \Longrightarrow\ \#X\le N^{29/80+o(1)},\\
 D_x(e)D_v(e)\le N^{-5/8-1/80}
       &\ \Longrightarrow\ \#X\le N^{29/80+o(1)}.                      \tag{1}
 \end{aligned}
\]
For each choice of the cap or all-frame family and \(0<\delta\le1/80\), a uniform bound \(N^{3/8-\delta+o(1)}\) on the complementary bad-frame, uncovered count suffices for every rate
\[
                 0<\alpha<\frac{8(1+\delta)}3 .
                                                                        \tag{2}
\]
At residual exponent \(29/80\), the right endpoint in (2) is \(27/10\). The checked unconditional inclusions are \((0,171/67)\subset\mathfrak R_2\), \((0,28/11)\subset\mathfrak R_{\rm all}\).

*Proof.* For \(\mathcal L\), the three bounds (6) of \(\textit{section_lattice.md}\), (5) and (7) of \(\textit{surfaces.md}\) each give at most \(29/80\). For the lists,
\[
 \frac{31}{116}+\frac{221}{2320}
 =\frac{53}{160}+\frac1{32}
 =\frac5{16}+\frac1{20}
 =\frac3{20}+\frac{17}{80}
 =\frac{29}{80}.
\]
Use (5) of \(\textit{section_lattice.md}\), (1) with a whole phase circle (\(b=0\)) and (2) of \(\textit{surfaces.md}\), respectively. For an arbitrary nonlinear geometric surface divisor the bounded-degree defining section is supplied by the checked quadric divisor lemma; if nonstable, use its intersection with a conjugate, or take the product of its equation with its complex conjugate. The whole-circle bound requires only \(O(1)\) arcs of length \(O(1)\). Equation (9) of \(\textit{hyperplanes.md}\) gives the additional through-zero bound.

The graph \(\{(m,m\cdot z):m\in O^4\}\) has two-place covolume \((\sqrt8)^4\sqrt{1+|z^+|^2}\sqrt{1+|z^-|^2}\asymp N^{1/2}\), by the Gram determinant of the graph map at each place. A product of four-balls of radii \(C_1 N^{1/16}\) in its two real spans has half-dilate volume larger than this covolume for large fixed \(C_1\). Overlap modulo the lattice gives a nonzero pair of height \(O(N^{1/8})\). Balancing by units makes all bounded-height searches finite up to units, so the minimum exists. The lower bound follows from the inclusion of \(\mathcal H(5/136)\). The last two lines of (1) follow from (1) of \(\textit{frames.md}\), since \(D_{\mathbf k}(e)=e\). Fixed tube-width constants change these estimates by at most fixed factors or \(N^{o(1)}\).

Appendix E gives a signed shell lift of each parity-ball cap state and each exact-cost word. For any such one-per-object lift set \(X_j^{\rm obs}\subseteq X\), (1) gives \(R_j\le\#X_j^{\rm obs}\le R_j+N^{29/80+o(1)}\) with the minimum uncovered count \(R_j\) of (3). Thus (3) is equivalent to the corresponding uniform exponent \(a-\delta\) at aperture \(e\). A fixed multiple of \(e\) costs \(O(1)\) cap covers, with \(v\) fixed for a coset tube. For \(s=a/(1+\delta)\) split at depth \(j=\lfloor st/a\rfloor+O(1)\), with cap parity respected. By checked F1 and the parity prefix bound there are \(O(2^{t-j})\) translated success sets of radius \(O(2^{-st})=O(2^{-aj})\) at this depth. Their total exponent in base \(2^t\) is
\[
 1-(1-a+\delta)s/a=s .
\]
Checked F4 with the truncated Gibbs sum gives (2). The unconditional inclusions are checked F3 and G1 with checked S4al.

For \(8\mid j\), choose \(v=x=\mathbf k\) and coordinates \((z_1,z_2,z_3,z_4)\) with pole fibre \(z_3=z_4=0\). Every positive lift of either pole control gives mass \(\ge N^{1/2-o(1)}\) on both \(z_3=0\) and the fixed nonlinear section \(z_1z_3+z_2z_4=0\). Indeed these loci contain the fibre, and the pole masses are \(\sqrt N,\ 1+3b\sqrt N/(j+3)\) for fixed \(0<b<1\). In the orthogonal coordinates \(((z_1,z_2)\pm(z_3,z_4))/\sqrt2\) the nonlinear section is the product of two conics of squared radius \(W/2\), geometrically integral with affine span four. Both controls therefore violate even the \(\mathcal L\)-part of (1). \(\square\)

[OPEN] For the cap family let \(X_j^{\rm obs}\) contain one doubled signed lift per state of \(D_j\) in \(B(x,e)\); for the frame family let it contain one per exact-cost projective word in \(T_e(C_{v,x})\). Fix the lift choice for each state or word at depth \(j\). With \(\mathcal B=\mathcal B(j,v,x)\) allowed the preceding lists up to integer parts of the displayed budgets and a fixed degree bound, put
\[
 R_j(v,x)=\min_{\mathcal B}\#\bigl(X_j^{\rm obs}\setminus\mathcal B\bigr).
\]
For caps, and then for all coset tubes, respectively, the remaining inequalities at \(a=3/8\) are
\[
 \begin{aligned}
 &\exists\,\delta\in(0,1/80]:
 &&\limsup_{j\to\infty}\frac1j\log_2
 \max\!\left(1,\sup_{D_x(e)>N^{-21/80}}R_j(\mathbf k,x)\right)
       \le\frac38-\delta,\\
 &\exists\,\delta\in(0,1/80]:
 &&\limsup_{j\to\infty}\frac1j\log_2
 \max\!\left(1,\sup_{D_v(e)D_x(e)>N^{-51/80}}R_j(v,x)\right)
       \le\frac38-\delta .
 \end{aligned}                                                          \tag{3}
\]
The required further saving relative to \(107/268\) is \(13/536+\delta\). The corresponding stronger inequalities replacing \(X_j^{\rm obs}\) by the whole \(X(\Pi_{v,x})\) are also open.

[PROVED] The normal-height, phase and saturated two-plane comparisons (2) of \(\textit{section_lattice.md}\) and (2)–(4), (8) of \(\textit{hyperplanes.md}\) do not force the normal of every potentially \(N^{31/116-o(1)}\)-rich section into the cap major set \(D_x(e)\le N^{-1/4}\). In their simultaneous scalar bounds there are badly approximable centres, actual integral normal directions and integral offsets with exponents
\[
 y_*=\frac{33}{232},\quad X_*=2y_*,\quad \beta_*=a,\quad
 p_*=\frac{31}{116},\quad
 a-2y_*=\frac{21}{232}<\frac14,\qquad
 \frac38-p_*=\frac{25}{232}<p_* .                                      \tag{4}
\]
These comparisons alone, with offset multiplicity estimated by integral norm spacing and per-offset occupancy by their minimum, permit a total exponent \(2p_*>3/8\).

*Proof.* Use (7) of \(\textit{hyperplanes.md}\) with \((d_0,y)=(1/4,y_*)\). Its centres have \(D_x(e)>N^{-1/4}\) and \(e\le2\alpha\le2e\), with \(h=N^{y_*+o(1)}\) and \(H_V=N^{2y_*+o(1)}\). Changing from a primitive order-dual normal to the primitive normal of \(O^4\) changes \(h\) by a bounded factor: on its \(K\)-line the two coefficient modules lie between \(2O\) and \(O\) after choosing a primitive \(O^4\)-generator. The specific integral Hopf direction extracted from the saturated plane has comparison value \(H_V(e+2\alpha)=N^{-21/232+o(1)}\); the major-set threshold requires a further \(37/232\) in this exponent. Its comparison yields no upper bound \(N^{-1/4}\).

For this primitive \(n\in O^4\), the rectangle of integral offsets
\[
 |t^+|\le R_+|n^+|e/8,\qquad |t^-|\le R_-|n^-|/2
\]
contains \(N^{1/2+y_*-a+o(1)}=N^{p_*+o(1)}\) elements of \(O\). In fact its side product has this order, and multiplication by a unit makes its sides comparable. A fixed fundamental parallelogram gives upper and lower counts of that order as the balanced sides tend to infinity. Each equation \(n\cdot z=t\) has an integral solution in \(O^4\) by primitivity. Its first-place section meets the exact real core since \(|t^+|/(R_+|n^+|)<\alpha\); its second-place section meets the conjugate sphere by the second inequality. These are separate real section tests.

All these offsets have \(r\ge1/2\). The cap determinant allowance in (2) of \(\textit{section_lattice.md}\) is \(53/160-9y_*/20=p_*\); the saturated-line allowance in (3) of \(\textit{hyperplanes.md}\) is \(1/2+X_*-y_*-a=p_*\). The other phase allowance there is \(a-y_*/3>p_*\). Thus using the separate per-offset allowances incurs \(p_*+p_*\) in total. A saving from a bound on the number of offsets carrying near-maximal mass would require at most \(N^{25/232-\delta+o(1)}\) such offsets for the \(3/8-\delta\) target. The separate tests give no such bound on simultaneous shell incidences. For nonlinear components, even exact vanishing along an isolated full fibre can occur at \(D_x(e)\gg N^{-3/16}\) by the quartic counterexample of \(\textit{surfaces.md}\). For all frames, (2) of \(\textit{frames.md}\) realizes \(N^{1/8-o(1)}\) actual exact-cost words on a single height-one hyperplane with \(D_v(e)D_x(e)\gg N^{-1/2}\). \(\square\)
