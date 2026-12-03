[PROVED] Let \(K=\mathbb Q(\sqrt2)\), \(O=\mathbb Z[\sqrt2]\), \(N=2^j\), \(R_\pm\asymp N^{1/4}\), \(0<a<1/2\), \(0\le b\le a\), \(e=N^{-a}\), \(B_b=N^{-a+b}\). Write
\[
 q=g\exp(\mathbf k\theta),\quad s=q\mathbf k,\quad
 \Pi=g\langle1,\mathbf k\rangle_{\mathbb R},\quad
 A_{b,\theta}=B_b^2P_q+B_bP_s+eP_{\Pi^\perp},
 \qquad T_b=2-5a+3b .
\]
For \(n\in O^4\) put \(L_{b,\theta}(n)^2=R_+^2|A_{b,\theta}n^+|^2+R_-^2|n^-|^2\). Denote the successive \(K\)-minima of \(L\) by \(\lambda_1,\ldots,\lambda_4\), and set \(t_i=2\log_N\lambda_{5-i}\). With \(g\) uniform on the unit quaternions and \(m\) normalized phase measure,
\[
 \Pr_g\left[
  m\left\{\theta:\sup_{0\le b\le a}\max_{1\le i\le4}|t_i(b,\theta)-T_b/4|
        \le C\frac{\log\log N}{\log N}\right\}
     \ge 1-O((\log N)^{-6})\right]
 \ge 1-O((\log N)^{-6}).
 \tag{1}
\]
For almost every fixed \(g\), the phase estimate holds at all sufficiently large \(j\). At each \(b\), every partition into phase intervals of lengths \(\asymp B_b\) satisfies \(\max_i|t_i(b,\theta_J)-T_b/4|\ll\log\log N/\log N\) at a proportion \(1-O((\log N)^{-6})\) of its midpoints \(\theta_J\).

*Proof.* At fixed \(b,\theta\), let \(X=N^{T_b/8}(\log N)^{-2}\), \(Q=X/R_-\), \(U=X/R_+\). In a shell \(S\le|n^+|<2S,\ |n^-|\le Q\), nonemptiness for a nonzero row implies \(SQ\gg1\) by a nonzero coordinate norm. Distinct possible first-place values of any coordinate differ by at least \(1/(2Q)\). Thus there are \(O((SQ)^4)\) vectors. In the rotated frame \(q^{-1}n^+/|n^+|\) is uniform on \(S^3\), since \(q\) is Haar. For \(D=\operatorname{diag}(B_b^2,B_b,e,e)\) in the frame \(1,\mathbf k,\mathbf i,\mathbf j\), put \(F(s)=\Pr_{\omega\in S^3}(|D\omega|\le U/s)\). Then
\[
 \Pr_g(\lambda_1\le X)
 \ll Q^4\sum_{S=2^\ell} S^4 F(S)
 \ll Q^4\int_0^\infty s^3F(s)\,ds
 \ll Q^4U^4/(B_b^3e^2)\ll(\log N)^{-16}.
\]
The integral inequality follows on \([S/2,S]\) by monotonicity, and the last integral is the ellipsoid volume divided by the area of \(S^3\).

The scaled real embedding lattice has covolume \(\asymp N^{T_b}\). If \(c_1,\ldots,c_8\) are its Euclidean minima, scale the orthonormal axes of a minimizing flag by \(c_i^{-1}\). A lattice vector of last nonzero index \(l\) has original length at least \(c_l\), hence new length at least one. Packing balls of radius \(1/2\) gives \(\prod c_i\ll N^{T_b}\). Since \(2i-1\) real independent rows have \(K\)-rank at least \(i\), \(\prod_{i=1}^4\lambda_i^2\ll N^{T_b}\). Hence \(\lambda_1>X\) implies \(t_i=T_b/4+O(\log\log N/\log N)\) for every \(i\). A \(1/\log N\)-net in \(b\) costs \(O(\log N)\), and interpolation changes all lengths by bounded factors. Fubini and Markov give (1), and the exceptional frame probabilities sum to \(O(\sum_{j\ge J}j^{-6})=o_{J\to\infty}(1)\) on every tail. If \(|\Delta\theta|\ll B_b\) then \(\|A_{b,\theta+\Delta\theta}A_{b,\theta}^{-1}\|+\|A_{b,\theta}A_{b,\theta+\Delta\theta}^{-1}\|\ll1\) by the two-by-two rotation formula. Every interval meeting the good set qualifies. \(\square\)

[PROVED] For almost every fixed \(g\) in (1), \(x=g\mathbf k\bar g\) satisfies, for \(e=N^{-a}\),
\[
 D_x(e)=N^{-a/3+o(1)},\qquad
 D_x(e)=\inf_{0\ne z\in O^3}|z^+||z^-|
 \left(e+\frac{|z^+\times x|}{|z^+|}\right).
\]

*Proof.* The symmetric convex body
\[
 |x\cdot z^+|\le C e^{-2/3},\qquad |z^+-(x\cdot z^+)x|\le C e^{1/3},
 \qquad |z^-|\le1
\]
has volume a constant times \(C^3\). For sufficiently large \(C\), its half-dilate has volume greater than the covolume of \(O^3\) in the two embeddings. Two points congruent modulo that lattice give a nonzero difference in the body. Its contribution to \(D_x(e)\) is \(O(e^{1/3})\).
For the reverse bound, balance \(z\) by a unit. The shell \(H\le|z^+||z^-|<2H\) has \(O(H^3)\) balanced candidates for dyadic \(H\ge1\) by (H3). For \(D_x(e)<N^{-\sigma}\) one needs \(H\le N^{a-\sigma}\) and \(|z^+\times x|/|z^+|\le N^{-\sigma}/H\). Since \(x\) is uniform on \(S^2\) by rotation invariance, the two angular caps have area fraction \(O(N^{-2\sigma}/H^2)\). Summing on \(H\) gives probability \(O(N^{a-3\sigma})\), zero if \(a<\sigma\). For \(\sigma>a/3\) the probabilities are summable in \(j\). Intersect the resulting full-measure sets for \(\sigma\downarrow a/3\) with that of (1). \(\square\)

[PROVED] Let \(3/8\le a\le2/5\). Consider the phase comparison with terminal allowance \(N^{q_\eta}\) per interval at \(0\le\eta\le a\), \(q_b=T_b/4\), and discarded hyperplane allowance at each \(b_0\le b\le\eta\),
\[
 b_0=2a-\tfrac34,\qquad k_b=\tfrac23(b-b_0),\qquad
 G_b=2k_b+(t_3(b)-k_b)_+/4.
\]
Allow either or both additional caps \(t_3(b)+t_4(b)\), \(q_b\) on the discard exponent. For the constant-in-phase limiting profile of (1), the infimum of the maximal total charge exponent is
\[
 \inf_{0\le\eta\le a}
 \max\left\{a-\eta+q_\eta,\
       \sup_{b_0\le b\le\eta}(a-b+\widehat G_b)\right\}
 =g(a)=\frac{41-48a}{58},                                     \tag{2}
\]
where \(\widehat G_b\) is \(G_b\) with the chosen caps. In particular \(g(3/8)-3/8=5/232\), \(g(41/106)=41/106\) and \(8/3-106/41=10/123\). The lower bound persists with full width-bin frequencies, arbitrary phase-dependent stopping intervals and charges at every traversed level (or a mesh of levels with maximal gap \(o(1)\)).

*Proof.* Set \(b_*=(67a-24)/29\). Then \(0\le b_0<b_*<a,\ k_{b_*}=3T_{b_*}/28=3q_{b_*}/7\). At \(b_*\), (1) gives on the same phase set
\[
 G_{b_*}=q_{b_*}+o(1),\quad t_3+t_4=2q_{b_*}+o(1),\qquad
 a-b_*+q_{b_*}=g(a).
\]
For \(\eta\le b_*\), \(a-\eta+q_\eta\ge g(a)\) by slope \(-1/4\). For \(\eta\ge b_*\) the supremum contains \(b_*\). For equality on the flat profile take \(\eta=b_*\). On \([b_0,b_*]\), \(k_b\le q_b\), so \(a-b+G_b=a-b+7k_b/4+q_b/4\) increases with slope \(17/48\).

Let \(E_N\) be the simultaneous good set of (1) for one of its frames and \(d\nu_N=N^{g(a)}1_{E_N}\,dm\). Any stopping interval at \(\eta\le b_*\) has mass \(\ll N^{g(a)-a+\eta}\le N^{q_\eta}\). In each interval stopped at \(\eta>b_*\), subdivide at \(b_*\). Every subinterval meeting \(E_N\) has mass \(\ll N^{q_{b_*}}\) and receives a discard allowance \(N^{q_{b_*}+o(1)}\) there, uniformly by (1) and midpoint comparability. Mesh error \(o(1)\) changes all exponents by \(o(1)\). Thus the sum of allowances dominates \(N^{-o(1)}\nu_N(S^1)=N^{g(a)-o(1)}\), including after any grouping by width vectors. Here \(\nu_N\) is a measure on phases. \(\square\)

[PROVED] Write \(d=1/2-a,\ r=1/2-2a+2b,\ l=1/2-a+b\). At fixed \(0\le b<a\), fix \(h\ge0,\ u=d-h\) and
\[
 u\ge v\ge w\ge r+h,\qquad v+w=r+l+2h .
\]
There are Hopf form lattices for which the full width bin \((u,u,v,w)+O(1/\log N)\) has phase measure \(N^{w-v+o(1)}\), with a sufficiently large fixed constant in the bin width.

*Proof.* Let \(P=\lceil N^{h/2}\rceil,\ x=P+\mathbf i,\ H=P^2+1,\ V=x(K+K\mathbf k),\ \Pi=V^+_{\mathbb R}\). In the frame \(1,\mathbf i,\mathbf j,\mathbf k\), the integral rows in \(V\) are \((Pm,m,-n,Pn)\), \(m,n\in O\). For any row outside \(V\) one of the transverse coordinates at both places has form \(y^\pm/\sqrt H\) for nonzero \(y\in O\). Thus its squared length is \(\gg R_+R_-e/H\gg N^u\). For a row \(z\), balancing by powers of \(1+\sqrt2\) gives least squared length on its unit orbit \(\asymp R_+R_-|A_{b,\theta}z^+||z^-|\). The product of squared minima on \(V\) is \(\asymp (R_+R_-)^2B_b^3H^2\asymp N^{v+w}\), by the flag packing above for the upper bound, and Hadamard on integral independent rows and their \(\sqrt2\)-multiples for the lower bound. The full product is likewise \(\asymp N^{2u+v+w}\).

Put \(M=N^{(w-r-h)/2}\). For \(M\to\infty\) choose \(M\le m^\pm\le2M\) in \(O\), giving \(\gg M^2\) choices by fundamental parallelograms. Take one representative \(n\), \(|n^\pm|\ll M\), per unit class modulo \(mO\). Rounding both coefficients to nearest integers leaves absolute norm at most \(1/2\), so \(O\) is norm-Euclidean. The number of classes is at least \(|\mathrm Nm|\prod_{p\mid\mathrm Nm}(1-1/p)^2\gg M^2/(1+\log M)^2\) by the Chinese remainder theorem, at most two prime ideals over each \(p\), and \(p_i\ge i+1\) for the ordered distinct divisors. Repeated \(K\)-lines of these primitive pairs differ by a unit bounded at both places, giving bounded multiplicity. Distinct directions in the real plane have angular separation \(\gg M^{-4}\) modulo \(\pi\) by the integral norm of their nonzero determinant. If \(M=1\) take \((1,0)\).

At each such direction the primitive row is radial and its balanced squared length is \(\asymp N^{r+h}M^2=N^w\). Other integral rows on that line have product height at least its primitive height. Every independent row in \(V\) has squared length \(\gg N^{v+w}/N^w=N^v\) by the two-row product bound. Hence the two minima on \(V\) have squared exponents \(w,v\) up to \(O(1/\log N)\), and the outside lower bound and full product supply \(u,u\). These estimates persist in arcs of radius \(\asymp B_b\). Since \(M^{-4}/B_b=N^{v-w}\), bounded overlap gives the lower measure \(N^{w-v+o(1)}\).

Conversely if \(v>w\), every row of squared length \(\ll N^w\) belongs to \(V\). Applied on \(V\), the Haar counting proof above uses random rotation only within its first-place circle. The candidate count in a dyadic shell of \((m^+,n^+)\) is \(O((SQ)^2)\) with \(Q\asymp N^{w/2}/(R_-\sqrt H)\). The first-place ellipse has area \(\ll N^w/(R_+^2 H B_b^3)\). Their radial integral therefore bounds the short-row event by \(\ll N^{2w}/[(R_+R_-)^2H^2B_b^3]\ll N^{w-v}\). For \(v=w\) use \(m(S^1)=1\). \(\square\)

[PROVED] For \(0<c<1,\ 0\le3\eta\le c\), the terminal comparison alone has exponent
\[
 c-\eta+\tfrac14(2-5c+3\eta)_+
 \ \ge\ \tfrac12-\tfrac c3
 \ \ge\ F_{3/8}(c)=
 \begin{cases}3/8,&0<c\le3/8,\\ 1-5c/3,&3/8\le c<1.\end{cases}
\]
Consequently this terminal allowance with the joint width frequencies of (1) cannot certify a rate \(>8/3\) on \(5/16<c\le3/8\).

*Proof.* Omitting the positive part gives \(1/2-(c+\eta)/4\). The two differences \((1/2-c/3)-F_{3/8}(c)\) are \((3/8-c)/3\) and \(4(c-3/8)/3\), respectively. For \(5/16<c\le3/8\) one has \(T_b>0\). Apply (1) with \(a=c\): the simultaneous flat bin costs zero in phase-frequency exponent. Equivalently, its restricted phase measure multiplied by \(N^{1/2-c/3}\) has mass \(\ll N^{T_\eta/4}\) in each terminal interval, for every allowed stopping scale. Apply G1, \(05\), (2). \(\square\)

[PROVED] At \(a=3/8,\ b_*=9/232\), let \(Y\) range over the cap samples defining \(C_j(2^{-3j/8})\), or the coset samples defining \(U_j(2^{-3j/8})\). Assign each member one signed lift over its cap or coset. In its phase partition into \(K_j\asymp N^{39/116}\) equal intervals put
\[
 m_J(Y)=\#\{y\in Y:\theta(y)\in J\},\qquad
 P_j(Y,s)=K_j^{-1}\#\{J:m_J(Y)\ge2^s\},\qquad
 A_j=\sup_Y\max_{s\in\mathbb Z_{\ge0}}2^sP_j(Y,s).
\]
For the corresponding \(X_j=C_j,U_j\),
\[
 \frac{\sup_Y|Y|}{K_j(1+O(j))}\le A_j\le\frac{\sup_Y|Y|}{K_j},
 \qquad A_j\le N^{14/232+o(1)},\qquad
 \limsup_j\log_N X_j(2^{-3j/8})<3/8
 \ \Longleftrightarrow\ \limsup_j\log_N A_j<9/232 .
\]

*Proof.* Each occupied level has \(s=O(j)\) by the integral shell coordinate bounds and (H3). For every integer \(m\ge0\),
\(\max_s 2^s{\bf1}_{m\ge2^s}\le m\le\sum_s2^s{\bf1}_{m\ge2^s}\), with \(s\ge0\). Sum over \(J\), then take the supremum in \(Y\). Use \(23/58-39/116=14/232\) and \(3/8-39/116=9/232\). \(\square\)

[OPEN] For \(X_j=C_j\) and for \(X_j=U_j\), determine whether
\[
 \exists\,5/16<c\le3/8,\ \epsilon>0:\quad
 \limsup_{j\to\infty}j^{-1}\log_2\max(1,X_j(2^{-cj}))\le 3/8-\epsilon .
\]
At \(c=3/8\) the required further saving from \(g(3/8)=23/58\) is \(5/232+\epsilon\).
