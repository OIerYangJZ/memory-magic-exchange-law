[PROVED] **B0.** For \(J=2^{t/3}\),
\[
 (J,t)=(16,12),(32,15),(64,18),(128,21),(256,24),(512,27),(1024,30)
 \quad\text{at }J=2^4,\ldots,2^{10}.
\]
In particular \(2^{14/3}\ne32\). For real \(J\), the numerator uses \(j\le\lfloor J\rfloor\) and the denominator uses \(2^tJ\).

[NUMERICAL] **B0.1.** With \(U=E_t/(2^tJ)\), the independently enumerated pole values at \(t=(12,15,18,21,24)\) are
\[
 (0.9143668312,\ 2.3677221848,\ 2.6464908651,\ 3.3670698586,\ 5.8736988669).
\]
At \(t=14\), \(J=2^{14/3}\), \(U=2.5717473059\). At \((21,128)\) and Gaussian pair 12 of seed 20261130,
\[
 (U_{\rm words},U_{\rm spectrum})=(0.03483928022255,0.03483928022221).
\]
The generic controls are all 32 successive independent pairs of normalized three-dimensional standard normals from \(\operatorname{PCG64}(20261130)\).

[PROVED] **B1.** Let \(Q_t(\lambda)=2^{t/2}U_t(\lambda/\sqrt8)\), with \(U_t\) the Chebyshev polynomial of the second kind. In a real orthonormal Hecke eigenbasis,
\[
 U=J^{-1}\sum_{2\le j\le J,\ 2\mid j}(2j+1)^{-1}
 \left(\sum_b U_t(\lambda_{j,b}/\sqrt8)F_{j,b}(x)F_{j,b}(y)\right)^2.
\]
In the real cosine basis \(m=0,4,\ldots\le j\), let \(R\) be the compression of \(R_y(\pi/2)\), \(P=(I+2R)/3\), and let \(V\) be orthonormal columns spanning \(\operatorname{ran}P\). The Hecke matrix is \(3V^\top\operatorname{diag}((-1)^{m/4})V\). To compute column \(k=0,4,\ldots\) of \(R\), put
\[
 e_m=\sqrt{(j+m)(j-m+1)},\qquad
 w_{j+1}=0,\quad w_j=1,\qquad e_m w_{m-1}=2k w_m-e_{m+1}w_{m+1}\quad(j\ge m\ge1).
\]
Then \(R_{mk}=c_m c_k w_m/(w_0^2+2\sum_{a=1}^j w_a^2)^{1/2}\), \(c_0=1,c_{a>0}=\sqrt2\). Indeed the rotated \(J_z=k\) eigenvector has \(J_x=k\), giving this tridiagonal recurrence. In the standard Wigner convention its highest component has sign \((-1)^{j-k}=1\), and \(w_{-m}=(-1)^{j-k}w_m=w_m\). The columns for \(k,-k\) differ by \((-1)^{j-m}\) in row \(m\). Compression to cosine modes gives the two factors \(c_m,c_k\).

[PROVED] **B1.1.** Write \(v^\downarrow=\operatorname{sort}_{\rm decreasing}(|v_1|,|v_2|,|v_3|)\) and \(\mathcal O_{\pm}=C\cup(-C)\). For a unit vector \(p\) with coordinates in \(\mathbb Z[\sqrt2,1/\sqrt2]\),
\[
 H(p)=\min\{h\ge0:(\sqrt2)^hp\in\mathbb Z[\sqrt2]^3\}.
\]
Each \(T\) increases the denominator exponent by at most one. At minimal exponent \(h>0\), let the three numerators be \(a_i+b_i\sqrt2\). Then
\(\sum_i(a_i^2+2b_i^2)=2^h,\ \sum_i a_i b_i=0\).
Exactly two \(a_i\) are odd. Their two \(b_i\)'s have the same parity. Applying a \(\pi/4\) rotation in their coordinate plane divides their sum and difference by \(\sqrt2\). Those numerators were divisible by \(2\) after taking sum and difference, and the third numerator was divisible by \(\sqrt2\). Thus the common exponent drops by one. At exponent zero the first identity gives a signed coordinate axis. Induction proves equality.

[PROVED] **B1.2.** Let \(D_{-1}=\varnothing\), \(T_x,T_y,T_z\) be the coordinate \(\pi/4\) rotations, and \(\mathcal S_h=(D_h\setminus D_{h-1})^\downarrow\). Then
\[
 \mathcal S_0=\{(1,0,0)\},\qquad
 \mathcal S_{h+1}=\{(T_i p)^\downarrow:p\in\mathcal S_h,\ i=x,y,z,\ H(T_i p)=h+1\}.
\]
Indeed \(D_h\) is stable under \(C\) and under \(p\mapsto-p\), and the two signs of a coordinate \(\pi/4\) rotation differ by a Clifford. B1.1 supplies a predecessor to every new state. The rearrangement inequality gives
\[
 \min_{g\in\mathcal O_{\pm}}\|p-gv\|=\|p^\downarrow-v^\downarrow\|.
\]
Thus the nearest distances in A1 use all arithmetic axes of each queried height. For any \(r\ge0\), set \(b_r(p)=\min\{H(v):d(p,v)\le r\}\). Then \(d_h(x,y)\le r\iff b_r(x)+b_r(y)\le h\).

[NUMERICAL] **B1.3.** The sample uses
\[
 t=12,\ldots,30,\quad (p_3,p_5)=(1/3,2/5),\quad
 J_{tc}=\min(2000,2^{p_c t}),\quad l_{tc}=\mathbf1_{2^{p_c t}>2000},\quad
 h=0,\ldots,16,\quad K\in\{0,1/4,1/2,1,2,4,8,16\}.
\]
For the 1,722 stored axes and 5,297 ordered pairs, let \(a\in\bigcup_{h\le8}\mathcal S_h\) or \(a=(HT)^i z,\ 0\le i\le8\), let \(a',a''\) be its tangent-plane geodesic displacements, and let \(u,v\) be Gaussian unit vectors. The pair-family indices are
\[
 \begin{array}{c|rrrrrrrrrrrrr}
 i&0&1&2&3&4&5&6&7&8&9&10&11&12\\\hline
 (x,y)&(z,z)&(z,z')&(z,a)&(a,a)&(a,b)&(z,a')&(a,a')&(a',a')&(u,v)&(z,v)&(a,v)&(u,u)&(a',a'')
 \end{array}
\]
with \(b\) another arithmetic axis and first-occurrence indexing of duplicates. Pole rays have tangent angles \(0.071,0.386,0.735\) and distances
\[
 \{10^{-4+i/6}:0\le i\le24\}\ \cup \{(1\pm1/32)K/J_{tc}\}\cap[10^{-4},1]
\]
with the interval restriction on the second set. The folded polar-harmonic recurrence uses \(|z_{\rm folded}|\le1/\sqrt3\). Even degrees through 1000 use the supplied spectral cache. Larger even degrees use B1. At degrees \(128,768,1000,1024,1536,2000\), depths \(0,1,3,8\), and four pairs, the largest absolute discrepancy between word enumeration and B1 for \(K_{j,t}/[(2j+1)2^{t/2}]\) is \(4.03\cdot10^{-11}\) or less.

[PROVED] **B2.** For sample indices \(i\), let \(d_{hi}=d_h(x_i,y_i)\), \(u_{tci}=E_t(J_{tc};x_i,y_i)/(2^tJ_{tc})\),
\[
 I_{tchK}=\{i:J_{tc}d_{hi}>K\},\qquad m_{tchK}=\max_{i\in I_{tchK}} u_{tci}.
\]
An empty maximum is recorded as a null entry. Put \(T_t=C(t/12)^B\), and let \(\mathcal T\) contain the unclipped cases or all cases as indexed by \(\texttt{include_clipped}=0,1\). For a fixed \(h\), the conditions \(I_{tchK}\ne\varnothing,\ m_{tchK}\le T_t\) at every \((t,c)\in\mathcal T\) are equivalent to
\[
 \begin{split}
 K^-_h&\le K<K^+_h,\\
 K^-_h&=\max(\{0\}\cup\{J_{tc}d_{hi}:(t,c)\in\mathcal T,\ u_{tci}>T_t\}),\qquad
 K^+_h=\min_{(t,c)\in\mathcal T}\max_i J_{tc}d_{hi}.
 \end{split}
\]
Indeed the first inequality excludes every offending index, and the second retains at least one sample in every case. For fixed \(K\) the smallest time-dependent height is the minimum admissible height at each \(t\). The slopes in the growth table use least squares of \(\log_2 m\) on \(1,\log_2 t\) and on \(1,t\) separately, over nonempty unclipped cases.

[NUMERICAL] **B2.1.** For the finite envelope \((C,B)=(4,0)\), the smallest admissible constant height is 3. At height 3 the admissible real \(K\) intervals, to the displayed precision, are
\[
 [2.721485066,9.092414910)\quad(l_{tc}=0),\qquad
 [3.052895916,9.092414910)\quad(\text{all cases}).
\]
The smallest tested \(K\) at this height is 4. In both designs the least tested-height linear policy at \(K=4\), of the form \(h(t)=\lfloor\kappa t\rfloor\), has \(\kappa=1/9\). The coordinatewise minimum heights at \(K=4\), in order \(t=12,\ldots,30\), are
\[
 \begin{array}{c|rrrrrrrrrrrrrrrrrrr}
 l_{tc}=0&0&0&0&0&0&0&0&0&0&0&1&1&2&2&2&3&1&2&2\\
 \text{all}&0&0&0&0&0&0&0&0&0&0&1&1&2&2&2&3&2&3&3 .
 \end{array}
\]
For \((C,B)=(1,0)\) or \((2,0)\), \(\{h\in[0,16]\cap\mathbb Z:K^-_h<K^+_h\}=\varnothing\) in both designs. For \((h,K)=(3,4)\) the unclipped maxima over time on curves 3 and 5 are \(2.741043283\) and \(2.992090194\). The corresponding fitted powers of \(t\) are \(1.219527\) and \(0.589842\). With clipped rows included the joint maximum is \(3.235141943\).

[NUMERICAL] **B2.1a.** For \((h,K)=(0,0)\), in both cutoff designs,
\[
 \max_{t,c}m_{tc00}/t=0.508581439,\qquad
 \max_{t,c}\frac{\log m_{tc00}}{\log t}=0.792477014
\]
to the displayed precision. Both maxima occur at \((t,c)=(26,5)\). Thus the least pair for the finite envelope \(m\le t\) is \((0,0)\).

[PROVED] **B2.2.** Every nonempty finite list of sampled maxima has a finite constant upper bound, including the list at \((h,K)=(0,0)\). For any such list \(m(t)\), both \(m(t)=1\) and \(m(t)=2^t\) for \(t>30\) define extensions of the list. Hence an asymptotic smallest \((h(t),K)\) is undetermined by these finite data.

[PROVED] **B3.** For \(p\notin\Gamma z\), density of \(\Gamma\) gives \(\inf_{v\in\Gamma z}d(p,v)=0\) and \(\arg\min_{v\in\Gamma z}d(p,v)=\varnothing\). For \(H<\infty\) define
\[
 d_H(p)=d(p,D_H),\qquad h_H(p)=\min\{H(v):v\in D_H,\ d(p,v)=d_H(p)\},
\]
where the function \(H(v)\) denotes the state height. At angular radius \(\varepsilon=2^{-2\tau/5}\), use
\[
 n_\tau(p)=\#(D_\tau\cap B(p,\varepsilon)),\qquad
 V_\tau=(12\cdot2^\tau-6)\sin^2(\varepsilon/2),\qquad \xi=d_H(p)/\varepsilon.
\]
The bin intervals are \([b_i,b_{i+1})\), \(b=(0,1/4,1/2,1,2,4,8,16,+\infty)\). The tabulated entry is the maximum of \(n_\tau(p)/V_\tau\) over sampled \(p\) at fixed \((\tau,H,h_H,i)\).

[PROVED] **B3.1.** For the base ball \(D_b\) use \(k=\lfloor b/2\rfloor+3\). In \(\mathbb Z[\omega]\), \(\omega=e^{i\pi/4}\), enumerate \(u,v\) with \(u\bar u+v\bar v=2^k\). The Bloch vector is
\[
 2^{-k}(2\operatorname{Re}(\bar u v),2\operatorname{Im}(\bar u v),2u\bar u-2^k).
\]
Appendix \(\mathrm{clifford}\) supplies representatives for all states in \(D_b\), with denominator promoted to \((\sqrt2)^k\). A common phase at this denominator lies in \(\mathbb Q(\omega)\), has relative norm one and is a unit away from \(2\), since \((u,v)\) divides \((2^k)\). At the unique prime over \(2\), conjugation fixes the valuation and the relative norm forces valuation zero. Every conjugate of the phase has modulus one, so the phase is a power of \(\omega\). For nonzero \(u,v\), selecting one argument in \([0,\pi/4)\) for each and emitting all eight relative phases counts each state once. The two poles are included separately. B1.1 filters by exact minimal \(T\)-count.

[PROVED] **B3.2.** Write \(\mathcal R_a\) for the right-\(C\) coset representatives in \(\mathcal G_a\). For \(a+b=\tau,\ a,b\ge1\), and any Borel cap \(B\),
\[
 \#(D_\tau\cap B)=\sum_{w\in\mathcal R_a}\#(D_b\cap w^{-1}B)
                -2\sum_{w\in\mathcal R_{a-1}}\#(D_{b-1}\cap w^{-1}B).
\]
Indeed \(\sum_{v\in D_b}\delta_v=6Q_b(A)\delta_z\) with Clifford projection on the input, and \(Q_aQ_b-2Q_{a-1}Q_{b-1}=Q_{a+b}\) by the recurrence. The full inner state ball is Clifford invariant. Every state of new height \(b+s\) lies in \(wD_b\) with \(\ell(w)=s\) by splitting a minimal word, and all states of \(wD_b\) have height at most \(b+s\). Thus the first height attaining the nearest distance is obtained by minimizing first in the base shells, then over these successive word lengths.

[NUMERICAL] **B3.3.** For each \(\tau\in\{12,15,18,21,24,27,30\}\), the sample has \(1038\) centres and \(H\in\{4,8,16,\tau\}\cap[0,\tau]\). At both check radii \(\varepsilon\pm2\cdot10^{-13}\), a second factorization reproduces all 7,266 integer counts. The centres are the folded height-\(\le8\) axes, their displacements at \(d/\varepsilon\in\{0.17,0.42,0.83,1.37,2.8,5.7,11.3\}\) along tangent angles \(0.198,0.613\), and 48 Gaussian directions. At \(H=8\) the triples \((\tau,\max_p n_\tau(p),\max_p n_\tau(p)/V_\tau)\) are
\[
 (12,29,1.831911),\ (15,42,1.750062),\ (18,56,1.539435),\ (21,115,2.085696),\
 (24,305,3.649511),\ (27,174,1.373618),\ (30,243,1.265625).
\]

[FALSE: requested nice 10, effective nice 0] **B4.** \(\texttt{nice}_{\rm effective}=\texttt{nice}_{\rm requested}\) on the recorded runs. In fact \((\texttt{nice}_{\rm requested},\texttt{nice}_{\rm effective},\texttt{pthread\_qos})=(10,0,9)\), \(\texttt{setpriority}\mapsto\mathrm{EPERM}\), \(9=\texttt{QOS\_CLASS\_BACKGROUND}\). 

[NUMERICAL] **B4.1.** The resource-table run indices \(0,1,2,3\) denote validation, energy, caps and degree checks respectively. The harmonic and distance evaluations use floating-point arithmetic. Cap hits are accumulated as integers. In the energy table the stored nonarithmetic axes are normalized binary64 vectors. For a nonzero arc radius within \(6\cdot10^{-14}\) of a computed shell distance, the membership comparison uses 75 decimal digits with the exact quadratic-integer shell coordinates. The boundary-count column uses tolerance \(4\cdot10^{-14}\). In the cap table distances within \(3\cdot10^{-14}\) in chord length tie at the least height.
