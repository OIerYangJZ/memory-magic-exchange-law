[PROVED] Let \(K=\mathbb Q(\sqrt2),\ A=\mathbb Z[\sqrt2],\ N=2^t\), with embeddings \(+,-\). For \(a\in A^3\setminus\{0\}\) and \(z\in S^2\) put
\[
 H(a)=|a^+||a^-|,\qquad s_a(z)=|a^+\times z|/|a^+|,\qquad
 D_z(e)=\inf_a H(a)(e+s_a(z)).
\]
Put \(k=(0,0,1)\), \(C_{v,x}=\{[u]\in S^3/\{\pm1\}:uv\bar u=x\}\), \(T_e(C)=\{[u]:\min_{[w]\in C}\min_\pm|u\pm w|\le e\}\).
Let \(Z_t(v,x;e)\) count signed shell numerators of Appendix E in this tube. For \(e=N^{-c}\), fixed \(0<c<1\), uniformly over the two axes,
\[
 Z_t(v,x;e)\ll N^{o(1)}\{1+N D_x(e)D_v(e)\},\qquad D_k(e)=e.                 \tag{1}
\]
The same bound holds for the state count in \(B(x,e)\) at \(v=k\).

*Proof.* Every doubled numerator \(q\in A^4\) has \(q\bar q=m=4n_t\), \(m^\pm\asymp\sqrt N\). Any nonzero coordinate norm gives \(H(a)\ge1\). The vector \(k\) attains \(D_k(e)=e\) and gives \(D_z(e)\le1+e\) for every \(z\). Choose \(a,b\) within a factor two of the infima for \(x,v\); their heights are \(O(e^{-1})\). Balance each pair of lengths to \(\asymp\sqrt{H(a)},\asymp\sqrt{H(b)}\) by powers of \(1+\sqrt2\).

Write \(A_1=a^+/|a^+|,\ B_1=b^+/|b^+|\). For \([w]\in C_{v,x}\), \(z=wB_1\bar w\) satisfies
\[
 |A_1\cdot z-(A_1\cdot x)(B_1\cdot v)|\le s_a(x)s_b(v),\qquad
 |A_1\times z|\le s_a(x)+s_b(v).
\]
Indeed \(z\cdot x=B_1\cdot v\); expand using the projections onto \(x^\perp\), and use the triangle inequality for angles of unoriented lines (or expand \(z=(x\cdot z)x+P_{x^\perp}z\)). For \([u]\) at distance \(\le e\) from \([w]\), put \(z'=uB_1\bar u\). Then \(|z'-z|\le2e\), \(z\cdot(z'-z)=-|z'-z|^2/2\). Decomposing \(A_1\) along and perpendicular to \(z\) gives
\[
 |A_1\cdot(z'-z)|\le 2e^2+2e(s_a(x)+s_b(v)).
\]
Hence \(l=a\cdot(q b\bar q)\in A\) ranges over a first-place interval of length \(O(m^+|a^+||b^+|(e+s_a(x))(e+s_b(v)))\) with \(|l^-|\le m^-|a^-||b^-|\). By \(|\mathrm N(l_1-l_2)|\ge1\) for distinct values the number of levels is
\[
 \ll 1+NH(a)H(b)(e+s_a(x))(e+s_b(v)).
\]

For fixed \(l\), let \(S(q)=-a q b\), \(d=\sqrt{(a\cdot a)(b\cdot b)}\), \(E=K(d)\). The field \(E\) is totally real of degree at most four, \(d\) is integral, \(S=S^{\mathsf T}\), \(S^2=d^2 I\), \(q\cdot Sq=l\). Also \(\operatorname{tr}S=0\) by computing on quaternion basis units (mixed left and right units have zero diagonal, equal units have two signs of each kind). Thus \(T_\pm=dI\pm S\) have rank two,
\[
 u_\pm=T_\pm q,\qquad |u_\pm|^2=2d(dm\pm l),\qquad u_++u_-=2dq .
\]
For either sign take independent integral columns \(p,r\) of \(T_\pm\), with nonzero two-row minor \(\Delta\). For integral \(u\) in their span write \(\Delta u=pX+rY,\ X,Y\in\mathcal O_E\). Put \(h=p\cdot p,\ j=p\cdot r,\ D=h(r\cdot r)-j^2\); the sum of squared minors makes \(D\) totally positive. With complex conjugation on \(L=E(\sqrt{-D})\),
\[
 \alpha=hX+jY+Y\sqrt{-D},\qquad \alpha\bar\alpha=h\Delta^2|u|^2=M.
\]
The case \(M=0\) gives \(u=0\). Otherwise \(1\le S_0=|\mathrm N_{E/\mathbb Q}M|\le N^{O(1)}\) since all conjugate entries have polynomial height. As in the binary norm count of E5, \((\alpha)\mid(M)\), with at most eight prime ideals over each rational prime \(p_0\mid S_0\), each to exponent \(\le2v_{p_0}(S_0)\). Their divisor count is \(\le\tau(S_0)^{16}=N^{o(1)}\) by E5's divisor estimate. Generators for fixed \((\alpha),M\) differ by a unit of modulus one at every embedding. Its monic minimal polynomial has degree at most eight and coefficients bounded by \(2^8\), hence there are \(O(1)\) possibilities. Each \(\alpha\) determines \((X,Y)\) and \(u\), proving the fibre estimate for the pair \((u_+,u_-)\). For the cap assertion a shortest rotation taking \(u k\bar u\) to \(x\) lifts to a unit quaternion of distance \(2\sin(\angle(u k\bar u,x)/4)\le |u k\bar u-x|\) from \(1\). Appendix E gives the required lifts. \(\square\)

[PROVED] Put \(c=3/8,\ 0<\eta<1/8,\ e=N^{-c}\). On the sets
\[
 \mathcal G_t=\{(v,x):D_x(e)D_v(e)\le N^{-5/8-\eta}\},\qquad
 \mathcal G_{t,k}=\{x:D_x(e)\le N^{-1/4-\eta}\}
\]
the frame and cap exponents, respectively, are at most \(3/8-\eta\).
If all admissible conditional frames at every sufficiently large cost lie in \(\mathcal G_t\), the restricted rates include \(0<\alpha<1/(3/8-\eta/3)\); likewise for caps and \(\mathcal G_{t,k}\). At \((k,k)\) the exponent is at most \(1/4\), and the pole masses of both controls violate (1) for \(8\mid t\).

*Proof.* Apply (1). For \(s=c-\eta/3\),
\[
 D_z(N^{-s})\le N^{c-s}D_z(e),\qquad
 Z_t(v,x;N^{-s})\ll N^{3/8-\eta+2(c-s)+o(1)}=N^{s+o(1)} .
\]
Fixed aperture constants cost fixed factors by the same inequality. Apply the checked F4 Gibbs criterion to the admissible cost slices (cutoff \(\lceil\alpha\log_2(Q-1)\rceil\)). The pole masses \(\sqrt N,\ 1+3b\sqrt N/(t+3)\) for fixed \(0<b<1\) exceed \(N^{1/4+o(1)}\). \(\square\)

[PROVED] For every sufficiently large even \(t=2s\), some \(v=v_t\in S^2\) and an absolute \(c_0>0\) satisfy
\[
 \begin{gathered}
 e=N^{-3/8},\qquad D_{v}(e)=D_{-v}(e)>c_0 N^{-1/4},\
 C_{v,-v}=\mathbb P_\pm\{u\in S^3:\operatorname{Re}u=0,\ u\cdot v=0\},\qquad
 \#\{[u]\in\mathcal W_t\cap T_e(C_{v,-v}):\operatorname{Re}u=0\}
       \ge N^{1/8-o(1)} .                                                 \tag{2}
 \end{gathered}
\]
Here \(\mathbb P_\pm\) identifies the two signs, \(\mathcal W_t\) denotes minimal-cost words, and the single hyperplane \(\operatorname{Re}u=0\) has primitive normal height one. In particular, occupancy \(N^{1/8-o(1)}\) on one hyperplane does not imply \(D_v(e)D_x(e)\le N^{-5/8}\) for all frames.

*Proof.* Identify projective words with their rotations. Put \(\lambda=\sqrt2\), \(T_i=R_i(\pi/4)\) for the three Pauli axes. Take \(w=T_{i_1}\cdots T_{i_s}\) with consecutive indices distinct, \(i_s\in\{1,2\}\), and let \(J\) be the Clifford half-turn about \(b=(1,1,0)/\sqrt2\). Modulo \((\lambda)\), \(\lambda T_i\equiv\lambda T_i^{-1}\equiv v_i v_i^{\mathsf T}\) with \(v_i=(1,1,1)^{\mathsf T}-e_i\). Hence
\[
 \lambda^s w\equiv v_{i_1}v_{i_s}^{\mathsf T},\qquad
 \lambda^{2s}wJw^{-1}\equiv v_{i_1}(v_{i_s}^{\mathsf T}Jv_{i_s})v_{i_1}^{\mathsf T}
 =v_{i_1}v_{i_1}^{\mathsf T}\ne0 .
\]
Indeed \(J\) interchanges the first two axes and negates the third; distinct \(v_i,v_j\) have scalar product one modulo \(\lambda\). A rotation of cost less than \(d\) vanishes modulo \(\lambda\) after scaling by \(\lambda^d\), since Cliffords are integral. The costs of \(w,wJw^{-1}\) are therefore \(s,2s\). The zero row identifies the first index of \(w\); cancellation and iteration give \(2^s\) distinct choices. For fixed \(wJw^{-1}\), the rotations \(w\) send \(b\) to either of two opposite axes. Each equation on its unit quaternion lift is linear, \(u b=\pm z u\), defining a two-plane (a coset of the circle commuting with \(b\)). Lemma E5 bounds the number of signed cost-\(s\) numerators in each plane by \(N^{o(1)}\); three distinct sphere points in that plane span it affinely. Thus there are \(\ge N^{1/2-o(1)}\) distinct projective half-turns \([p]\) of cost \(t\), all with pure unit lifts.

Write \(\mu\) for normalized surface area on \(S^2\). For \(Y\ge1\) unit balancing puts representatives of \(Y\le H(a)<2Y\) in a radius-\(O(\sqrt Y)\) ball of the fixed lattice \(A^3\subset\mathbb R^6\), giving \(O(Y^3)\) representatives. For \(e\le B\le1\) the cap-pair area bound \(\mu\{v:s_a(v)\le h\}\le h^2\) for \(0\le h\le1\) gives
\[
 \mu\{v:D_v(e)\le B\}\ll
 \sum_{Y=2^j\le 2B/e}Y^3(B/Y)^2\ll B^3/e .
\]
A factor two suffices for the infimum. Choose \(B=c_0N^{-1/4}\) with \(c_0\) small enough that this measure is \(\le e/4\). For each half-turn \([p]\), \(\mu\{v:|p\cdot v|\le e/2\}=e/2\); at least \(e/4\) of this measure has \(D_v(e)>B\). For such \(v\), the nearest unit vector to \(p\) on the equator perpendicular to \(v\) has chordal distance \(\le\sqrt2|p\cdot v|\le e\). Finally \(u v=-v u\) is precisely \(\operatorname{Re}u=0,\ \operatorname{Im}u\cdot v=0\). Integrating the half-turn count proves (2). \(\square\)
