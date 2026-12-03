[PROVED] \(\mathbf{M1}\). With the two-place form norms of \(\mathbf{P1}\), let
\[
 r=\tfrac12-2a+2\eta,\qquad l=\tfrac12-a+\eta,\qquad d=\tfrac12-a,\qquad
 T=r+l+2d,\quad 0\le v\le u\le d,\quad 2u+2v=T .
\]
There exist Hopf planes \(\Pi_N\) on which
\[
 (t_1,t_2,t_3,t_4)=(u,u,v,v)+O(\log\log N/\log N)
\]
on a phase set of measure \(1-O((\log N)^{-7})\) and at a proportion \(1-O((\log N)^{-7})\) of midpoints in any partition of lengths \(\asymp B\).

*Proof.* Set \(h=d-u,\ P=\lceil N^{h/2}\rceil,\ x=P+i,\ H=P^2+1\asymp N^h,\ V=x(K+Kk),\ \Pi_N=V^+_{\mathbb R}\). Use \(q_\theta=x\exp(k\theta)/\sqrt H\). In coordinates \((1,i,j,k)\),
\[
 x(z_1+z_2 k)=(Pz_1,z_1,-z_2,Pz_2),\qquad V\cap O^4=x(O+Ok).
\]
In orthonormal coordinates of \(V^\perp\), the projection of \(n\) has entries \((n_0-Pn_1,Pn_2+n_3)/\sqrt H\) at both places. For \(n\notin V\) one numerator \(y\in O\) is nonzero, so
\[
 H_\theta(n)\ge c_Re\,|\mathrm Ny|/H\gg N^u .                 \tag{M2}
\]
The respective scaled real covolumes on \(V\cap O^4\) and \(O^4\) are
\[
 D_V=(2\sqrt2)^2 c_R^2 H^2 B^3\asymp N^{r+l+2h}=N^{2v},\qquad
 D_4=(2\sqrt2)^4c_R^4 B^3e^2\asymp N^T .                     \tag{M3}
\]
Indeed the two basis vectors \(x,xk\) have length \(\sqrt H\) and are orthogonal at each place. By \(\mathbf{P1}\), the products of the squared successive \(K\)-minima are comparable to these covolumes.

Put \(L=N^{v/2}(\log N)^{-2}\). A nonzero \(xz\in V\cap O^4\) of length \(\le L\) satisfies
\[
 |z^-|\le Q=L/(R_-\sqrt H),\quad |z^+|\le A=L/(R_+\sqrt H B^2),\quad
 |z^+|\,|\sin(\arg z^+-\theta)|\le D'=L/(R_+\sqrt H B).
\]
For \(S\le |z^+|<2S\), nonemptiness implies \(SQ\ge1/2\) by the norm of a nonzero scalar coordinate. The first values of each scalar with conjugate bounded by \(Q\) are spaced by \(\ge(2Q)^{-1}\). At most \(O((SQ)^2)\) pairs occur. Each uses phase measure \(O(\min(1,D'/S))\). There are \(O(1+\log N)\) dyadic shells between \(1/(2Q)\) and \(A\), each contributing \(O(Q^2 A D')\). Their total is
\[
 O((\log N)L^4/D_V)=O((\log N)^{-7}).
\]
Off this set the two minima on \(V\) have lengths in \([L,O(N^{v/2}(\log N)^2)]\) by (M3). By (M2) the full first two are \(\gg L\), and its third is \(\gg N^{u/2}\). The two upper bounds from \(V\) and the fourth upper bound \(O(N^{u/2}(\log N)^4)\) from (M3) give the four assertions, also when \(u=v\). Intervals meeting the good set have comparable minima at their midpoints by \(\mathbf{P5}\). Wholly exceptional intervals number \(O(B^{-1}(\log N)^{-7})\). \(\square\)

[PROVED] \(\mathbf{M4}\). At \(a=3/8,\ \eta=15/536\), let \(h=25/536\) in the construction of \(\mathbf{M1}\). At suitable individual phases,
\[
 T=112/536=14/67,\qquad
 (t_1,t_2,t_3,t_4)=(42,42,26,2)/536+O(1/\log N)
 =(21,21,13,1)T/56+O(1/\log N).
\]

*Proof.* Here \((r,l,d)=(-104,82,67)/536\). Let
\[
 z=(1+\sqrt2)^{-\lfloor(105/536)\log_{1+\sqrt2}N\rfloor},\qquad
 q=x(1+z^+k)/|x(1+z^+k)| .
\]
Thus \(|z^+|\asymp N^{-105/536},\ |z^-|=1/|z^+|\). The independent integral vectors \(x,x(1+zk)\) have product heights
\[
 c_R H\sqrt{\frac{B^4+B^2(z^+)^2}{1+(z^+)^2}}\asymp N^{[25+\max(-104,82-105)]/536}=N^{2/536},
 \qquad c_R H B^2\sqrt{1+(z^+)^2}\sqrt{1+(z^-)^2}\asymp N^{26/536}.
\]
In \(V\) the product of the two minima is \(\asymp N^{28/536}\). The two independent upper bounds therefore hold in both directions. (M2) costs \(\gg N^{42/536}\) off \(V\). As \(112-28=2\cdot42\), the last two minima have this exponent by (M3). \(\square\)

[PROVED] \(\mathbf{M5}\). With \(\tau=(42,42,26,2)/536\), let \(\mathcal J_C\) consist of the intervals of any partition of lengths \(\asymp B\) with \(\max_i|t_i(\theta_J)-\tau_i|\le C/\log N\). On the planes of \(\mathbf{M4}\), for each sufficiently large fixed \(C\),
\[
 \#\mathcal J_C=N^{162/536+o(1)},\qquad
 m\left(\bigcup_{J\in\mathcal J_C}J\right)=N^{-24/536+o(1)} .
\]

*Proof.* Put \(Q=N^{81/1072}\). The square \([Q,2Q]^2\) in the two embeddings contains \(\gg Q^2\) elements \(m\in O\), by packing full fundamental tiles of the fixed embedding lattice in the square. For each \(m\) take representatives \(b\) of the invertible classes modulo \(m\) in a fundamental parallelogram of \(mO\). Its two widths are \(O(Q)\). For \(M=|\mathrm N m|\asymp Q^2\), the PID property and reduction of \(X^2-2\bmod p\) give
\[
 \#(O/mO)^\times=M\prod_{\mathfrak p\mid m}(1-1/\mathrm N\mathfrak p)
 \ge M\prod_{p\mid M}(1-1/p)^2\ge M/(1+\log_2 M)^2.
\]
Indeed each rational prime has at most two primes over it. The \(i\)-th distinct rational divisor is at least \(i+1\) and there are at most \(\log_2 M\). Then \((m,b)\) is primitive. Equal \(K\)-lines require a unit multiplier by primitivity, with both absolute values in \([1/2,2]\) from the denominators. Discreteness gives bounded multiplicity, hence \(\gg Q^4/(\log Q)^2\) lines. Distinct lines have nonzero integral determinant with conjugate \(O(Q^2)\). Dividing the first-place determinant by both first-place lengths gives
\[
 |\sin(\theta_1-\theta_2)|\gg Q^{-4}=N^{-162/536}\gg B=N^{-186/536}.
\]
These are angles modulo \(\pi\). One representative per line suffices.

At the radial phase for \(x(m+bk)\), its product height is \(\asymp c_R H B^2 Q^2\asymp N^{(25-104+81)/536}\). The line intersects \(O^4\) precisely in its integral multiples, by saturation and primitivity. An independent vector in \(V\) of height \(\ll N^{2/536}\) would force \(N^{28/536}\ll N^{4/536}\) by (M3). Consequently the two heights on \(V\) are \(\asymp N^{2/536},N^{26/536}\). (M2),(M3) give the other two. Each representative belongs to a different interval for large \(N\). The midpoint incurs a bounded multiplicative factor by \(\mathbf{P5}\). This gives the lower count. For the upper count thicken counted midpoints as in \(\mathbf{P5}\), with \(L\asymp_C N^{2/536},\ H'\asymp_C N^{26/536}\). Then
\[
 \#\mathcal J_C\ll_C B^{-1} L/H'\ll_C N^{(186+2-26)/536}.
\]
Summing the interval lengths gives the stated measure. Here \(t_i=\log_N m_{5-i}(H_\theta;O^4)\). \(\square\)

[PROVED] \(\mathbf{M6}\). In \(\mathbf{M1}\) the following exponents occur on a fraction \(1-o(1)\) of the midpoints, up to \(o(1)\). Write \(k=2(\eta-2a+3/4)_+/3\).
\[
 \begin{array}{c|c|c|c|c|c|c|c}
 a&\eta&T&h&u&v=w&k&D_k\\\hline
 3/8&3/88&5/22&5/88&3/44&1/22&1/44&1/88\\
 31/80&1/16&1/4&3/80&3/40&1/20&1/40&1/80\\
 2/5&28/335&3\eta&2/335&9\eta/8&3\eta/8&15\eta/56&3\eta/56
 \end{array}
\]
*Proof.* In each row \(0\le v\le u\le d,\ h=d-u,\ 2u+2v=T\). Apply \(\mathbf{M1}\). In the first two \(k=T/10,D_k=T/20,\min(2v,2k+D_k)=T/4\), with \(a-\eta+T/4=35/88,31/80\). In the third, \((u-k)/4=3\eta/14\), \((v-k)/2=3\eta/56\), and \(\min(2v,2k+(u-k)/4)=3\eta/4\). Appending \((v-k)_++(w-k)_+\) to the minimum defining \(D_k\) gives the same value. \(\square\)

[PROVED] \(\mathbf{M7}\). For \(a=27/72,\ B=N^{-26/72},\ e'=N^{-28/72}\), transverse centers \(Y\in\Pi^\perp,\ |Y|\ll N^{-a}\), use first radial axis \(\sqrt{1-|Y|^2}\,q+Y\), tangent \(qk\), weights \((B^2,B,e',e')\) in a Hopf frame. The vector \((4,4,2,0)/72+O(1/\log N)\) occurs at one phase simultaneously for all such centers. In any two-plane with its oriented tangent the union of phases giving this vector at some center has measure \(O(N^{-2/72})\).

*Proof.* The axis change is a rotation in \(\langle q,Y\rangle\). Its scaled off-diagonals and those of its inverse are bounded by \(O(N^{-a}e'/B^2)=O(N^{-3/72})\) and \(O(N^{-a}B^2/e')=O(N^{-51/72})\). Thus the minima are uniformly comparable to the central ones. Use the construction of \(\mathbf{M4}\) with \((r,l,d,h)=(-16,10,8,4)/72\), and a unit \(z\) of size \(\asymp N^{-14/72}\) at the first place. The two independent heights have exponents \((4+\max(-16,10-14))/72=0\) and \((4-16+14)/72=2/72\). Their product exponent \(2/72\) equals that in (M3) on \(V\). The exterior exponent is \((8-4)/72\). The full product exponent is \(10/72\). At any counted phase the central heights satisfy \(\mu_1\ll1,\ \mu_2\gg N^{2/72}\), with \(N^{2/72}=o(c_Re')\). Apply \(\mathbf{P4}\) with \(e'\) in place of \(e\) (its proof requires only \(e'\le B<1\)). Thicken as in \(\mathbf{P5}\) for midpoints. \(\square\)

[PROVED] \(\mathbf{M8}\). For every \(j>0\), the planes giving \(\mathbf{M4},\mathbf{M5}\) satisfy
\[
 \#\{z\in\mathcal S'_j:z^+\in\Pi_N\}=0 .
\]
*Proof.* The plane equations have integer coefficients, so a doubled integral point in the plane is \(x(z_1+z_2k)\), \(z_1,z_2\in O\). Its shell equation gives \(4n_j=H(z_1^2+z_2^2)\), whence \(H^2\mid |\mathrm N(4n_j)|=2^{j+4}\). But \(P=\lceil N^{25/1072}\rceil\ge2\). For even \(P\), \(H=P^2+1>1\) is odd. For odd \(P\), \(H>2\) and \(H\equiv2\pmod8\). Both contradict the divisibility. \(\square\)
