[PROVED] \(\mathbf{O1}.\)
For fixed \(0<a<1/2,\ 0\le b\le a\), take \(q=g\exp(\mathbf k\theta)\), \(g\) Haar on \(S^3\), \(\Pi=g\langle1,\mathbf k\rangle_\mathbb R\), \(B=N^{b-a}\). Let \(\lambda_i\) be the \(K\)-minima of \((R_+^2|A_\theta n^+|^2+R_-^2|n^-|^2)^{1/2}\), \(t_i=2\log_N\lambda_{5-i}\), \(m\) normalized phase measure. For a sufficiently large fixed \(C\), set
\[
 E_N(g)=\{\theta:\sup_{0\le b\le a}\max_i|t_i-T_b/4|
 \le C\log\log N/\log N\}.
\]
Then \(\Pr_g(m(E_N(g)^c)>(\log N)^{-6})\ll(\log N)^{-9}\). In particular J3.04(1), its almost-everywhere assertion and its midpoint assertion for these frames hold.

\(\mathit{Proof.}\)
At fixed \(b,\theta\) put \(X=N^{T_b/8}(\log N)^{-2},\ Q=X/R_-,\ U=X/R_+\). For \(D=\operatorname{diag}(B^2,B,e,e)\) put \(F(s)=\Pr_{\omega\in S^3}(|D\omega|\le U/s)\). Left multiplication by \(q^{-1}\) sends any fixed direction to a Haar direction. In the shell \(s\le|n^+|<2s,\ |n^-|\le Q\) a nonzero row requires \(2sQ\ge1\). Distinct possible plus values of a coordinate are separated by \(1/(2Q)\) by its difference norm. There are \(\ll(sQ)^4\) rows in a nonempty shell. By a union bound, monotonicity on \([s/2,s]\), and polar integration,
\[
 \Pr(\lambda_1\le X)\ll Q^4\sum_{s=2^k}s^4F(s)
 \ll Q^4\int_0^\infty r^3 F(r)\,dr
 =\frac{Q^4 U^4}{4\det D}\,O(1)\ll(\log N)^{-16}.
\]
P1 gives \(\prod\lambda_i^2\asymp N^{T_b}\). For \(\lambda_1>X\), each \(\lambda_i\gg N^{T_b/8}(\log N)^{-2}\) and \(\lambda_4\ll N^{T_b/8}(\log N)^6\). A mesh of spacing \(\le1/\log N\) in \(b\) costs \(O(\log N)\). Interpolation multiplies every weight by bounded factors and changes \(T_b\) by \(O(1/\log N)\). Integrating the union bound over phase gives \(\mathbb E_g m(E_N^c)\ll(\log N)^{-15}\). Markov gives the claim, and \(\sum_{j\ge J}j^{-9}\to0\) gives the almost-everywhere assertion. For each \(b\), every interval of length \(\asymp B\) meeting \(E_N\) has the asserted midpoint bound by P2. The other intervals are disjoint of length \(\gg B\) inside \(E_N^c\), yielding bad proportion \(O(m(E_N^c))\) for every such partition. \(\square\)

[PROVED] \(\mathbf{O2}.\quad x=g\mathbf k\bar g,\ e=N^{-a}.\)
\[
 D_x(e)=\inf_{0\ne z\in O^3}|z^-|(e|z^+|+|z^+\times x|)=N^{-a/3+o(1)}
 \quad\text{for almost every }g .
\]
\(\mathit{Proof.}\)
Use plus-place bounds \(|x\cdot z^+|\le C e^{-2/3},\ |P_{x^\perp}z^+|\le C e^{1/3}\), and \(|z^-|\le1\). The volume of the half-body is a positive constant times \(C^3\). For large \(C\) it exceeds \((2\sqrt2)^3\). Two points of the half-body congruent modulo the lattice give a nonzero difference in the body and the upper bound \(O(e^{1/3})\). In a dyadic product-height shell \([H,2H)\), \(H\ge1\), balance by units. There are \(O(H^3)\) rows by (H3). A contribution \(<N^{-\sigma}\) requires \(H<N^{a-\sigma}\) and \(\sin\angle(z^+,x)<N^{-\sigma}/H\). The two caps on the uniform \(S^2\) have area fraction \(O(N^{-2\sigma}/H^2)\). Summing dyadically gives probability \(O(N^{a-3\sigma})\), zero for \(\sigma>a\). Sum over \(j\) for each \(\sigma>a/3\), then take a countable sequence \(\sigma\downarrow a/3\). \(\square\)

[PROVED] \(\mathbf{O3}.\quad 3/8\le a\le2/5,\quad q_b=T_b/4.\)
In the charge model with terminal exponent \(q_\eta\) and discard exponent \(G_b=2k_b+(t_3-k_b)_+/4\) at all traversed \(b\ge b_0\), let \(\widehat G_b\) incorporate either, both or neither of the caps \(t_3+t_4,\ q_b\). On the profile \(t_i=q_b\),
\[
 \inf_{0\le\eta\le a}\max\{a-\eta+q_\eta,\ \sup_{b_0\le b\le\eta}(a-b+\widehat G_b)\}
 =g(a)=(41-48a)/58 .
\]
\(\mathit{Proof.}\)
\(b_0<b_*=(67a-24)/29<a,\ k_{b_*}=3q_{b_*}/7,\ q_{b_*}>0\). All cap choices give \(\widehat G_{b_*}=q_{b_*}\). Before \(b_*\) the terminal cost has slope \(-1/4\). At or beyond \(b_*\) the discard supremum includes \(a-b_*+q_{b_*}=g(a)\). At \(\eta=b_*\) the uncapped discard on \([b_0,b_*]\) is \(a-b+7k_b/4+q_b/4\) with slope \(17/48>0\). This realizes the infimum, with \(g(3/8)-3/8=5/232,\ g(41/106)=41/106,\ 8/3-106/41=10/123\).

For adaptive terminal intervals and width bins, take a frame of O1 and \(d\nu=N^{g(a)}1_{E_N}\,dm\). For an interval \(I\) stopped at \(\eta\le b_*\),
\[
 \nu(I)\ll N^{g(a)-a+\eta}\le N^{q_\eta}.
\]
For an interval stopped above \(b_*\), its \(b_*\)-subintervals meeting \(E_N\) have mass \(\ll N^{q_{b_*}}\). O1 and P2 give \(\widehat G_{b_*}=q_{b_*}+o(1)\) at each of their centres. Thus the corresponding charges dominate their mass up to \(N^{o(1)}\). A level mesh with gap \(o(1)\) changes these estimates by \(N^{o(1)}\), using the last traversed level within that gap (or the terminal interval within the gap). Summing on a disjoint stopping partition gives total allowance \(\ge N^{-o(1)}\nu(S^1)=N^{g(a)-o(1)}\). Grouping by width bins preserves the sum. \(\square\)

[PROVED] \(\mathbf{O4}.\)
Set \(r=1/2-2a+2b,\ l=1/2-a+b,\ u=d-h,\ h\ge0,\ 0\le b<a\). If \(u\ge v\ge w\ge r+h,\ v+w=r+l+2h\), some Hopf form lattices have
\[
 m\{\theta:(t_1,t_2,t_3,t_4)=(u,u,v,w)+O(1/\log N)\}=N^{w-v+o(1)}
\]
with fixed sufficiently large bin constants.

\(\mathit{Proof.}\)
Put \(P=\lceil N^{h/2}\rceil,\ D=P^2+1,\ V=(P+\mathbf i)(K+K\mathbf k),\ \Pi=V^+_\mathbb R\). Its saturated module is \((Pm,m,-n,Pn)\), \(m,n\in O\), with orthogonal generators of norm \(\sqrt D\) at each place. The transverse components of any row \(z\notin V\) include \(y^\pm/\sqrt D\) for the same \(0\ne y\in O\) (\(y=z_1-Pz_2\) or \(Pz_3+z_4\), indices \(1,\ldots,4\)). Thus \(H_\theta(z)\ge Se/D\gg N^u\). P1 gives products of the squared Euclidean minima on \(V\) and globally comparable to \(S^2B^3D^2\asymp N^{v+w}\) and \(S^4 B^3e^2\asymp N^{2u+v+w}\), respectively.

Set \(M=N^{(w-r-h)/2}\). If \(M\to\infty\), take \(m\in O\) with both embeddings in \([M,2M]\), giving \(\gg M^2\) choices by tiling with a fixed fundamental parallelogram. Choose one \(n\) for each invertible residue modulo \(mO\). Rounding the coefficients of \(n/m\) gives \(|n^\pm|\ll M\). With distinct rational primes \(p_i\mid|\mathrm Nm|\),
\[
 |(O/mO)^\times|=|\mathrm Nm|\prod_{\mathfrak p\mid m}(1-1/\mathrm N\mathfrak p)
 \ge |\mathrm Nm|\prod_i(1-1/p_i)^2\gg M^2/(1+\log M)^2
\]
by factorization, at most two ideals over each \(p_i\), and \(p_i\ge i+1\) in increasing order. Equal lines from primitive pairs differ by a unit bounded at both embeddings since \(m^\pm\in[M,2M]\). Multiplicity is bounded. For distinct lines the nonzero integral determinant has conjugate \(O(M^2)\), so the first-place sine separation is \(\gg M^{-4}\). If \(M=1\) use the single pair \((1,0)\).

At the radial phase of a selected line its primitive row has height \(\asymp S B^2 D M^2\asymp N^w\), minimal on the line. For an independent row in \(V\), the product of the two row heights is \(\gg S^2B^3D^2\) by the two embedded areas and the nonzero integral basis determinant. Hence such rows cost \(\gg N^v\), and P1 fixes the other restricted minimum up to constants. The outside lower bound \(\gg N^u\) gives global first and second minima \(\asymp N^w,N^v\), and third minimum \(\gg N^u\). The full product then gives the last two \(\asymp N^u\). Squared Euclidean minima are comparable by P1. All persist in arcs of radius \(cB\) by P2. Since \(M^{-4}/B=N^{v-w}\ge1\), these arcs have bounded overlap. Their total measure is \(\gg B M^4/(1+\log M)^2=N^{w-v-o(1)}\). The reverse bound for the entire bin follows from the Hopf estimate P4, including when \(v=w\). Equivalently for \(v>w\), all short rows lie in \(V\). O1's radial integral in dimension two gives short-row measure
\[
 \ll \frac{N^{w}}{R_-^2D}\frac{N^{w}}{R_+^2D B^3}\asymp N^{w-v}.
\]
\(\square\)

[PROVED] \(\displaystyle
 a=2/5,\quad b=1/12,\quad \Pi=(1+\mathbf i)\langle1,\mathbf k\rangle_{\mathbb R},
 \quad V=(1+\mathbf i)(K+K\mathbf k),\quad \omega=C/\log N:
 \quad m\big(\operatorname{bin}(1/10,1/10,1/40,1/40;\omega)\big)=N^{o(1)},\quad
 \sup_\theta G_\theta(V)\asymp N^{1/20} .\)

\(\mathit{Proof.}\)
In O4 take \(h=0,\ r=-2/15,\ l=11/60,\ v=w=(r+l)/2=1/40\). Here \(|\zeta^+|=|\zeta^-|=2\), so \(H_V=4\) and \(G_\theta(V)=S^2 B^3H_V\), independent of \(\theta\). Thus \(u-v=3/40>0\) and the second alternative of P5 holds. \(\square\)

[PROVED] \(\mathbf{O5}.\)
For \(0<c<1,\ 0\le3\eta\le c\),
\[
 c-\eta+(2-5c+3\eta)_+/4\ge 1/2-c/3\ge F_{3/8}(c)
 =\begin{cases}3/8,&c\le3/8,\\1-5c/3,&c\ge3/8.\end{cases}
\]
\(\mathit{Proof.}\)
The first difference is at least \((c-3\eta)/12\). The second is \((3/8-c)/3\) or \(4(c-3/8)/3\). For \(5/16<c\le3/8\), \(T_\eta>0\), and O1 gives good mass \(1-o(1)\) with simultaneous flat widths. Its restriction weighted by \(N^{1/2-c/3}\) has mass \(\ll N^{T_\eta/4}\) in any terminal interval at scale \(\eta\). The resulting scalar exponent is therefore at least \(F_{3/8}(c)\). The checked G1.05(2) strict comparison for a rate \(>8/3\) fails for this terminal allowance on that range. \(\square\)

[PROVED] \(\mathbf{O6}.\quad a=3/8,\quad b_*=9/232,\quad K_j\asymp N^{a-b_*}=N^{39/116}.\)
For either sample family defining \(X_j=C_j,U_j\), choose one signed lift per member, partition the phase circle into \(K_j\) equal intervals, and set
\[
 m_J(Y)=|\{y\in Y:\theta(y)\in J\}|,\quad
 P_j(Y,s)=K_j^{-1}\sum_J1_{\{m_J(Y)\ge2^s\}},\quad
 A_j=\sup_Y\max_{s\in\mathbb Z_{\ge0}}2^sP_j(Y,s).
\]
Then
\[
 \frac{X_j(N^{-3/8})}{K_j(1+O(j))}\le A_j\le\frac{X_j(N^{-3/8})}{K_j},
 \qquad A_j\le N^{14/232+o(1)},\qquad
 \limsup_j\log_N X_j(N^{-3/8})<3/8\ \Longleftrightarrow\
 \limsup_j\log_N A_j<9/232 .
\]
\(\mathit{Proof.}\)
By (H3) in four coordinates the shell has polynomial size, so \(L_j=\lfloor\log_2\max(1,\sup_Y|Y|)\rfloor=O(j)\). For \(0\le m\le \sup_Y|Y|\) integral,
\[
 2^s1_{\{m\ge2^s\}}\le m,\qquad
 \sum_{s=0}^{L_j}2^s1_{\{m\ge2^s\}}
 =\begin{cases}2^{1+\lfloor\log_2m\rfloor}-1,&m>0,\\0,&m=0\end{cases}\ \ge m .
\]
Hence \(K_j\max_s2^sP_j(Y,s)\le|Y|\le (L_j+1)K_j\max_s2^sP_j(Y,s)\). Take the supremum and divide logarithms by \(\log N\). The two limsups differ by \(39/116\). \(3/8-39/116=9/232\), \(23/58-39/116=14/232\). Apply C6. \(\square\)

[PROVED] \(\mathbf{O7}.\)
For either \(X=C,U\), monotonicity of counts in the radius gives
\[
 \begin{aligned}
 &\exists\,5/16<c\le3/8,\ \epsilon>0:\ 
 \limsup_j\log_N\max(1,X_j(N^{-c}))\le3/8-\epsilon\\
 &\qquad\Longleftrightarrow\
 \limsup_j\log_N X_j(N^{-3/8})<3/8
 \ \Longleftrightarrow\
 \limsup_j\log_N A_j<9/232 .
 \end{aligned}
\]
\(\mathit{Proof.}\)
\(c\le3/8\Rightarrow X_j(N^{-3/8})\le X_j(N^{-c})\). Conversely take \(c=3/8\) and any sufficiently small fixed slack. Apply O6, with nonempty shell samples. The further saving over C6 is \(23/58-3/8+\epsilon=5/232+\epsilon\). \(\square\)

[FALSE: \(j=1,\ K_1=1,\ A_1^C\ge2,\ A_1^U\ge4\)] \(\mathbf{O8}.\quad
 \forall j\ge1,\ \forall(K_j)\asymp(2^{39j/116}),\qquad A_j\le 2^{14j/232}\)
for either family.

\(\mathit{Counterexample.}\)
Take \(K_j=\lfloor2^{39j/116}\rfloor\). The four rotations \(R_z((2l+1)\pi/4)\), \(0\le l<4\), have exact cost one and lie in \(H\). Thus \(2^2P_1(Y,2)=4\) for the coset sample. The two states \(R_x(\pi/4)\mathbf k,\ R_y(\pi/4)\mathbf k\) belong to \(D_1\), have dot product \(1/2\), and lie in the cap centred at their normalized sum with chordal radius \(\sqrt{2-\sqrt3}<2^{-3/8}\). For this sample \(2P_1(Y,1)=2\), whereas \(2^{14/232}<2\). \(\square\)
