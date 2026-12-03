[PROVED] \(G=\mathrm{SO}(3),\ z=(0,0,1),\ H=\operatorname{Stab}_G(z),\ C=\mathrm{Clifford}/\mathrm U(1),\ N=2^n\). Put
\[
 Y(v)=v_1^4+v_2^4+v_3^4-3/5\quad(v\in S^2),\qquad h(g)=Y(gz),
 \qquad B_0=1,\ B_1=X,\ B_2=X^2-3,\ B_{j+1}=XB_j-2B_{j-1}\ (j\ge2).
\]
For the exact word shell \(\mathcal W_n\) and normalized Haar measure \(\mu\),
\[
 \int_G h\,d\mu=0,\qquad \sum_{g\in\mathcal W_n}h(g)=24\,Y(z)B_n(1/2)\ll 2^{n/2}\quad\text{in absolute value}.                   \tag{1}
\]
For the independent sampling in G1, \(06\_\mathrm{joint}\), \(b=0\), almost surely
\[
 \lim_{n\to\infty}2^{-3n/4}\sum_{g\in X_n}h(g)=2/45.                   \tag{2}
\]

*Proof.* Each spherical coordinate is uniform on \([-1,1]\), so \(\int v_i^4=1/5\). Signed coordinate permutations preserve \(Y\). For the three rotations \(A_i\) by \(\pi/4\) about the coordinate axes,
\[
 \sum_i\sum_j ((A_i^{-1}v)_j)^4=2\sum_i v_i^4+3\sum_{i<j}v_i^2v_j^2
 =\tfrac32+\tfrac12\sum_i v_i^4.
\]
Thus the one-step sphere operator on \(C\)-invariants sends \(Y\) to \(Y/2\). The three neighbors are \(A_i C\). In the product of the one-step sphere with sphere \(j\), an endpoint at distance \(j+1\) occurs once and an endpoint at distance \(j-1\) occurs twice for \(j\ge2\), three times for \(j=1\). Hence the sphere operators are \(B_n\) of the one-step operator. Invert the shell, sum by right \(C\)-cosets and use \(|C|=24\). The characteristic roots at \(X=1/2\) are distinct of modulus \(\sqrt2\), proving (1).

Put \(T(g)=(1-z\cdot gz)/2\). Under \(\mu\), \(T\) is uniform on \([0,1]\), and \(T=m(d(g,H))\), where \(d\) is projective chordal distance and \(m(r)=\mu\{d(g,H)\le r\}\). The G1 density is \(d\nu=(2\sqrt T)^{-1}d\mu\). Azimuthal averaging of \(Y(v)\) at \(v_3=s\) gives
\[
 s^4+\tfrac34(1-s^2)^2-\tfrac35=\tfrac25 P_4(s),\qquad P_4(s)=(35s^4-30s^2+3)/8 .
\]
Thus
\[
 \int h\,d\nu=\tfrac25\int_0^1(1-20T+90T^2-140T^3+70T^4)\frac{dT}{2\sqrt T}
 =\tfrac25(1-20/3+18-20+70/9)=2/45.
\]
The \(N\) Haar samples and \(\lceil N^{3/4}\rceil\) samples of \(\nu\) give variance \(O(N)\) for their combined sum of \(h\). The probability of a deviation \(>N^{5/8}\) is \(O(2^{-n/4})\). The remaining \(O(n+N^{3/8})\) terms are bounded. Summability proves (2). The G1 mesh events also have summable failure probabilities, by their Bernoulli tail and union bound, so (2) holds simultaneously with their conclusions for all sufficiently large \(n\). \(\square\)

[PROVED] For every choice in the original G1 construction,
\[
 |X_1|^{-1}\sum_{a\in X_1}h(a)=Y(z)\ne Y(z)/6
   =|\mathcal W_1|^{-1}\sum_{a\in\mathcal W_1}h(a).
\]
Let \(L_a f(v)=f(a^{-1}v)\) on \(S^2\), \(\mathcal P=24^{-1}\sum_{u\in C}L_u\), and \(K_X=|X|^{-1}\sum_{a\in X}L_a\). At \(n=10\) the Clifford average satisfies
\[
 \|\mathcal P K_{X_{10}}\mathcal P\|_{L^2_0(S^2)\to L^2_0(S^2)}
 \ge \tfrac13 > \frac{11}{48}
 =\frac{(10+1)2^{10/2}}{3\cdot 2^{10-1}} .
\]

*Proof.* Since \(D\ge100\), \(X_1,X_{10}\subset H\) by \(2^j\le D(j+1)\) at \(j=1,10\). Use (1) at \(n=1\). Let \(E_r\) be the union of six disjoint radius-\(r\) caps around the signed coordinate axes, of total probability area \(m_r\). For each \(a\in H\), the two caps about \(\pm z\) are invariant, so \(|E_r\cap aE_r|\ge m_r/3\). With \(f={\bf1}_{E_r}-m_r=\mathcal P f\), the Rayleigh quotient is at least \((1/3-m_r)/(1-m_r)\). Let \(r\downarrow0\). \(\square\)

[PROVED] Put \(e=N^{-3/8}\), \(W_n(r)=n+1+Nm(r)+N^{3/4}\sqrt{m(r)}\). There exist pairwise disjoint finite sets \(Z_n\subset G\), \(|Z_n|\asymp N\), such that, for every \(K>0\), with \(\pi_\ell\) the degree-\(\ell\) irreducible unitary representation of \(G\),
\[
 \max_{1\le\ell\le 2^{Kn}}\Big\|\sum_{g\in Z_n}\pi_\ell(g)\Big\|_{\rm op}\ll_K (n+1)\sqrt N. \tag{3}
\]
For the family of great circles \(C'\) in projective quaternion space, uniformly in \(n,r\),
\[
 |Z_n\cap T_r(H)|\asymp U_n(r):=\sup_{C'}|Z_n\cap T_r(C')|\asymp W_n(r),\qquad
 U_n(r)\ll 2^{n-j}U_j(r)\quad(0\le j\le n).                            \tag{4}
\]
There are \(Q_n\asymp e^{-1}\) and distinct \(g_a\in Z_n\) with \(d(g_a,R_z(2\pi a/Q_n))\le e/2\), \(e<\sin(\pi/(2Q_n))\), for all large \(n\). For any intersection \(E\) of one or two balls or coset tubes, write \(E^+\) for the intersection after replacing each radius \(h\) by \(2\max(h,N^{-1})\). Then
\[
 \begin{aligned}
 |Z_n\cap E|&\ll n+1+N\mu(E^+)+N^{3/4}\sqrt{\mu(E^+)},\\
 \sup_x |Z_n\cap B_r(x)|&\ll n+1+Nr^3+N^{3/4}r^2+N^{3/8}r &&(0<r\le1),\\
 |Z_n\cap F|&\ll n+1+N\lambda h^2+N^{3/4}\lambda h &&(N^{-1/2}\le h\le\lambda\le1).
 \end{aligned}                                                        \tag{5}
\]
Here \(F\) consists of the unit projective quaternions whose component normal to an oriented two-plane has length \(\le h\) and whose phase in the plane belongs to an interval of length \(\lambda\) modulo \(\pi\). In particular, for \(3/8<c<1/2\), \(h=N^{-c}\), \(\lambda=hN^\eta\), \(0\le\eta\le 2c-3/4\), one has \(|Z_n\cap F|\ll n+1\).

*Proof.* Take \(D(n+1)\) distinct points of \(H\), disjoint across \(n\), and independently take
\[
 N\text{ samples of }\mu,\qquad \lceil\sqrt N\rceil\text{ samples of }\nu(\,\cdot\mid T\le N^{-1/2}),\qquad
 1\text{ Haar sample in each }B_{e/2}(R_z(2\pi a/Q_n)),
\]
where \(Q_n=\lfloor e^{-1}/20\rfloor\), with the grid indexed by \(0\le a<Q_n\) for \(Q_n\ge3\) and empty otherwise. The grid balls are disjoint. Noncoincidence has probability one. The expected counting measure of the truncated samples is between \(N^{3/4}\mathbf1_{T\le N^{-1/2}}\nu\) and twice this measure. With \(v=m(r)\), their mean in \(T_r(H)\) is \(\asymp N^{3/4}\min(\sqrt v,N^{-1/4})\). For \(v\ge N^{-1/2}\), \(N^{3/4}\sqrt v\le Nv\). The total tube mean, including deterministic points, is thus \(\asymp W_n(r)\) at \(H\).

For every set of volume \(v\), \(\nu(E)\le\sqrt v\) by rearrangement in \(T\). The grid mean is \(O(\min(e^{-1},e^{-3}v))=O(N^{3/4}\sqrt v)\), by disjointness and \(\mu(B_s)\asymp s^3\) for \(s\le1\). Also \(\nu(B_s(x))\ll s^2\). Indeed, for \(d(x,H)>2s\) the density is \(O(1/s)\) there since \(m(s)\asymp s^2\). Otherwise \(B_s(x)\subset T_{3s}(H)\), and on each left \(H\)-orbit the arc fraction in the ball is \(O(s)\) by chordal separation. Use \(H\)-invariance and \(\nu(T_{3s}(H))\ll s\). At most \(O(1+s/e)\) grid balls meet \(B_s(x)\), by separation on \(H\). A fixed-radius enlargement by \(O(h)\) of the core arc of \(F\) is covered by \(O(\lambda/h)\) balls of radius \(O(h)\), giving volume and \(\nu\)-mass \(O(\lambda h^2)\) and \(O(\lambda h)\). For \(h\le e\) its grid mean is \(O(e^{-3}\lambda h^2)\le O(N^{3/4}\lambda h)\). For \(h>e\), its diameter is \(O(\lambda)\), giving grid mean \(O(1+\lambda/e)\ll1+N^{3/4}\lambda h\).

For simultaneous bounds, mesh radii between \(N^{-1}\) and \(2\) geometrically with ratio 1.01 and include the terminal radius \(2\). At mesh radius \(s\), mesh ball centers and pairs of orthonormal frame vectors to accuracy \(s/100\) in Euclidean coordinates. Nets have sizes \(O((1+s^{-1})^8)\) by packing in a fixed cube. Enlarge the radii of ball and tube tests by \(1.1\), include pairwise intersections, and include inner concentric tests at \(H\). Every original intersection lies in a test contained in \(E^+\), since perturbing the two frame vectors by \(s/100\) moves each core point by at most \(s/50\). For arcs mesh \(h,\lambda\) upwards, absorb the initial phase into the frame, and use the \(4h_{\rm mesh}\)-neighborhood of the mesh arc as the test. There are at most \(\exp(A(n+1))\) tests with absolute \(A\). For a random count of mean \(M\), independent summands give
\[
 \Pr\{Y>2M+u\}+\Pr\{Y<M/2-u\}\le 2e^{-u}
\]
by the two exponential moments at \(\pm1\). Choose \(u=(A+5)(n+1)\) and \(D>10(A+5)\). The deterministic count at \(H\) absorbs \(u\) in the lower bound. Since \(m(1.1s)\asymp m(s)\), the mesh gives (4) and (5) with failure probability \(O(\exp(-4n))\). Below the cutoff use nesting and \(W_n(N^{-1})\ll n+1\). Depth splitting follows from \(W_n\le 2^{n-j}W_j\). In the packet range \(1-3c+\eta\le1/4-c<0\) and \(3/4-2c+\eta\le0\).

For a spin of dimension \(d=2\ell+1>1\), let \(S=\sum_{i=1}^{N}\pi_\ell(g_i)\) over the Haar component. Haar averaging projects to the invariant vectors, giving \(\mathbb E\pi_\ell(g_i)=0\). In \(\mathbb E\operatorname{tr}(S^*S)^k\), each word with a singleton index vanishes by independence. Every other word uses at most \(k\) distinct indices and has trace of absolute value \(\le d\). Encode the word by its pattern in order of first occurrence and the list of its distinct indices. Hence
\[
 \mathbb E\operatorname{tr}((S^*S)^k)\le d(2k)^{2k} N^k,\qquad
 \Pr\{\|S\|>Lk\sqrt N\}\le d(2/L)^{2k}.
\]
For each integer \(K\ge1\) use \(k=n\) and sum over \(\ell\le2^{Kn}\), obtaining \(O(2^{2Kn}(2/L_K)^{2n})\). Taking \(L_K=2^{2K+6}\) makes the sum over \(K\) smaller than \(O(2^{-6n})\). The remaining \(O(n+\sqrt N)\) points contribute at most their cardinality in every operator norm. Joint positive probability gives (3)–(5) for all large \(n\), and the finite remaining shells are absorbed into the constants. \(\square\)

[PROVED] For finite \(S_n\subset G\), let \(L_g f(x)=f(g^{-1}x)\) on \(L^2_0(G)\). For all large \(n\) there are finite \(S'_n\supset S_n\) satisfying
\[
 \left\|\sum_{g\in S'_n}L_g\right\|\le\left\|\sum_{g\in S_n}L_g\right\|+O(N^{3/8}),\qquad
 \inf_{0<c\le3/8}|S'_n\cap T_{N^{-c}}(H)|\gg N^{3/8}.
\]
If \(S_n=C S_n C=S_n^{-1}\), the same symmetries hold for \(S'_n\). Thus an all-degree norm bound \(O((n+1)\sqrt N)\) by itself permits the grid obstruction to every rate \(>8/3\).

*Proof.* Let \(D_n\) consist of one point outside \(S_n\) from each grid ball above. Adjoin \(C(D_n\cup D_n^{-1})C\), of size \(O(N^{3/8})\). Each added translation has norm one. The \(Q_n\) grid points give disjoint decoding balls and \(\log_2(Q_n-1)/n\to3/8\). \(\square\)

[PROVED] \(Q_n(X)=\sum_{0\le j\le n/2}B_{n-2j}(X)\). For infinitely many \(8\mid n\),
\[
 Q_n(1/2)<-\tfrac12\sqrt N<0<\min\{\sqrt N,\ 1+3a\sqrt N/(n+3)\}\qquad(0<a<1).
\]
Thus both scalar controls \(\widetilde A=2I,\rho_n\) fail the degree-four parity-ball identity on this subsequence, with their scalar multipliers as in S4ga, \(\mathbf F_{\rm controls}\).

*Proof.* The recurrence for \(B_j\) gives \(Q_n(\sqrt8\cos\theta)=2^{n/2}\sin((n+1)\theta)/\sin\theta\) by induction. At \(X=1/2\) one has \(2\cos\theta=1/(2\sqrt2)\), of norm \(-1/8\). If \(\theta/\pi\in\mathbb Q\), this equals a root of unity plus its inverse, hence is an algebraic integer, contrary to its norm. The angles \((8k+1)\theta\bmod 2\pi\) are dense, giving infinitely many sines less than \(-1/2\). \(\square\)
