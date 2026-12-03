[PROVED] Let \(0<\gamma<1/44\), \(\lambda=N^{-\gamma}\), \(N=2^t\), \(q=2N-1\). There are positive weights \(c:D_t\to[1-\lambda,1+\lambda]\), invariant under all signed coordinate permutations, and a single pair \((j,x)\) such that
\[
 \begin{gathered}
 \sum_{p\in D_t}c(p)=6q,\qquad \sum_{p\in A_j}c(p)=B_j,\qquad x\notin\mathcal M_t,\\
 P^*_{j,c}-B_j^2/H\ge N^{11/13-2\gamma-o(1)},\quad J_G=N^{5/13},\\
 R^*_{t,c}(x)-q^2\ge N^{3/2-2\gamma-o(1)},\quad J_R=N^{4/11},\\
 E_c(K;x)\ge N^{3/2-2\gamma-o(1)},\qquad K=N^{1/4+o(1)}.                  \tag{1}
 \end{gathered}
\]
Here \(P^*_{j,c},R^*_{t,c}\) use the G3 and R1 pair tests with multiplier \(c(p)c(p')\), and \(E_c\) is the fixed-source square function of \(\sum c(p)\delta_p/6\). Every original lift and every original vanishing equation is retained. The packet exceptional masses, section sums of powers \(s=1,2\), and critical fourth moments are bounded by \((1+\lambda)^s\) times their original upper bounds, with \(s=1\) for packet mass and \(s=4\) for fourth moments. At \(\gamma=1/52\), the G5 and R6 excess exponents exceed the proposed bounds by \(1/26\) and \(1/143\), respectively.

*Proof.* Write \(J=J_G\), \(H=\lfloor\lfloor J\rfloor/16\rfloor\). Choose a G5 band \(I\) in \([0,1/\sqrt3+O(1/J)]\) with \(B_j\gg N/J\) by coordinate symmetry and averaging. Take \(X\subset A_j\) consisting of \(p\) with \(p_3>0\) for which exactly one of \(|p_1|,|p_2|,|p_3|\) lies in \(I\). The omitted equatorial fibre has size \(N^{o(1)}\) by the integral binary norm bound. When two absolute coordinates are in \(I\), the third has magnitude bounded below by an absolute constant. Solving for that coordinate on its two sheets covers the omitted region by \(O(1)\) caps of radius \(O(1/J)\). Each is covered by \(O((N^{2/5}/J)^2)\) critical caps, whence S4al gives
\[
 |A_j\setminus X|\le N^{31/80+4/5-10/13+o(1)}=N^{87/208+o(1)}.
\]
The same norm bound gives latitude multiplicity \(R_*\le N^{o(1)}\). Write \(f_z(h)=\sum_{p\in X:\,p_3=z}e^{8ih\phi_p}\in\mathbb R\) by reflection, and \(S_X(h)=\sum_z f_z(h)\). The Fejér diagonal calculation in coefficients.md gives \(h\in[1,H]\) with \(A=\sum_z|f_z(h)|\gg |X|/R_*\). If \(|S_X(h)|\ge A/2\), put \(a_z=0\). Otherwise put
\[
 d_z=\operatorname{sgn} f_z(h),\quad d_* = |X|^{-1}\sum_{p\in X}d_{p_3},\quad a_z=\pm(\lambda/2)(d_z-d_*).
\]
Then \(\sum_{p\in X}a_{p_3}=0\), and \(\sum_z(d_z-d_*)f_z(h)=A-d_*S_X(h)\ge A/2\). Choose the sign so that \(|\sum_{p\in A_j}(1+\mathbf1_X(p)a_{p_3})e^{8ih\phi_p}|\gg\lambda A\), extending \(a_z\) by zero where needed. In the first case this bound follows from \(|A_j\setminus X|=o(A)\).

Extend \(1+a_{p_3}\) on \(X\) by signed coordinate permutations to its saturation, and use one elsewhere, defining \(c_0\). The distinguished coordinate magnitude is unique on the saturation, and averaging \(\mathbf1_X(gp)\) over the signed permutations gives \(1/6\) there. Thus the total weight and \(B_j\) are preserved exactly. Let \(T=\{p:\exists i,\ |p_i|\in I\}\). Then \(|T\cap D_t|\ll N^{8/13+o(1)}\) by the latitude count of F1, and \(c_0=1\) off \(T\). The nonnegative Fourier sum in G3 contains the term \(H^{-1}|\sum_{p\in A_j}c_0(p)e^{8ih\phi_p}|^2\). Each omission in G3 uses an absolute bound: the angular tail, small determinant, large gcd, short quotient, and small conjugate distance together cost \(O(N^{79/104+o(1)})\). Bounded weights multiply this error by at most four. Thus every extension agreeing with \(c_0\) on \(A_j\) gives the G5 lower bound, since \(11/13-2\gamma>10/13>79/104\).

For spherical distances in the remainder of the proof use angles. Put \(r=N^{-1/4}\). For some \(x\notin\mathcal M_t\), the union \(U\) of the signed-permutation images of \(B(x,r)\) avoids \(T\) and contains \(O(\sqrt N)\) states. Indeed the exceptional area for meeting \(T\) is \(O(r+1/J)\) by the uniform distribution of each coordinate on \([-1,1]\), and \(\sigma(\mathcal M_t)=o(1)\) by the balanced integral vector count in coefficients.md. The expected number of states in \(U\) is \(O(Nr^2)\). Write \(D=U\cap D_t\), \(Z=D_t\setminus(T\cup U)\), \(b=|D|/|Z|\ll N^{-1/2}\). The three choices
\[
 c=c_0,\qquad c=c_0\pm\lambda(\mathbf1_D-b\mathbf1_Z)
\]
meet the symmetry and both normalization constraints.

Use the even Fejér polynomial \(f\) in coefficients.md for the two caps \(B(\pm x,r)\): for \(m=\lceil8/r\rceil\), \(k=\lceil2\log N\rceil\), \(K=k(m-1)\), take
\[
 F(\theta)=\left|m^{-1}\sum_{j'=0}^{m-1}e^{ij'\theta}\right|^2,\quad
 f(\cos\theta)=(F(\theta)^k+F(\pi-\theta)^k)/2,\quad a_0=\tfrac12\int_{-1}^1 f\gg r^2/\log N.
\]
It satisfies \(0\le f\le1\) and \(f(x\cdot p)=O(N^{-3})\) outside \(U\). Write \(L(c)=\frac16\sum c(p)f(x\cdot p)\). If \(L(c_0)\le qa_0/2\) take \(c=c_0\). Otherwise \(\frac16\sum_D f(x\cdot p)\ge qa_0/3\), since \(c_0=1\) on \(D\). The two signs differ in \(L(c)\) by at least \(\lambda qa_0/2\), as \(b\sum_Z f(x\cdot p)=O(N^{-2})\). One of the three choices consequently gives \(|L(c)-qa_0|\gg\lambda qa_0\). Cauchy–Schwarz in the Legendre expansion gives
\[
 E_c(K;x)\ge |L(c)-qa_0|^2/\big(\tfrac12\int_{-1}^1 f^2\big)\gg\lambda^2 q^2a_0.
\]
For the positive kernel \(H_{J_R}\) of R1, the full centred pair sum is the squared \(L^2\) norm of the nonconstant zonal density smoothed eight times by cap averaging at angular radius \(1/J_R\). Its degree-\(l\) contribution is the corresponding summand of \(E_c\) times \(b_l^{16}\), where \(b_l\) is the mean of \(P_l\) on \([\cos(1/J_R),1]\). For \(u\ge0\), integrating the Legendre equation from \(u\) to one and using \(|P_l|\le1\) gives \(|P_l'(u)|\le l(l+1)/(1+u)\). Hence \(b_l=1+O(K^2/J_R^2)=1+o(1)\) for \(l\le K\). Positivity of the remaining degree terms gives a lower bound \((1-o(1))E_c(K;x)\). All omitted pair weights for the positive kernel are at most four times the original R1 deletion cost \(N^{16/11+o(1)}\). Since \(3/2-2\gamma>16/11\), subtraction gives (1). For all \(h\le N^{-2/5}\), in the cap variance normalization of moments.md, the same full-support example satisfies
\[
 \sqrt{V_c(h)}\le\sqrt{V_1(h)}+N^{(1043/1040-2\gamma)/2+o(1)} .
\]
Indeed \(\xi=\sum_{p\in D_t}|c(p)-1|\delta_p\) has mass \(\ll\lambda N^{8/13+o(1)}\) by the bounds on \(T,D\) and the compensation on \(Z\), and cap supremum \(\ll\lambda N^{31/80+o(1)}\). Integration of \(\xi(B(y,h))^2\) costs at most \(b_h\xi(S^2)\sup_y\xi(B(y,h))\). In particular \(\gamma=1/52\) preserves the \(N^{1+o(1)}\) variance upper bound. \(\square\)

[PROVED] A single unit-mass subset \(E\subset D_t\) of density \(1-O(N^{-21/52+o(1)})\) attains all three lower bounds
\[
 P^*_{j,E}-|A_j\cap E|^2/H\ge N^{21/26-o(1)},\quad R^*_{t,E}(x)-(|E|/6)^2\gg N^{3/2},\quad E_E(N^{1/4+o(1)};x)\ge N^{3/2-o(1)} .
\]
Indeed first use the whole-latitude binary rounding at \(\gamma=1/52\) of coefficients.md in its one rich band, removing \(O(N^{31/52+o(1)})\) states. Choose the two antipodal empty caps by the preceding choice of \(x\) outside the enlarged coordinate bands and delete their points and signed-permutation images at cost \(O(\sqrt N)\). The G5 sum and its band mass are unchanged in this second deletion. Since \(q_E=|E|/6\asymp N\), the hole proofs of coefficients.md give the other two inequalities. At every radius \(h\le N^{-2/5}\), the change of normalized centred cap variance obeys
\[
 \sqrt{V_E(h)}\le\sqrt{V_{D_t}(h)}+N^{(31/52+31/80)/2+o(1)},\qquad 31/52+31/80=1023/1040<1 .
\]
For the deletion measure \(\xi\), \(b_h^{-1}\int \xi(B(y,h))^2d\sigma(y)\le |D_t\setminus E|\,\sup_y\xi(B(y,h))\) by integration of the first power, and the last supremum is at most the S4al cap bound. The centred-norm triangle inequality proves the estimate. Multiplying all masses by \(6q/|E|=1+o(1)\) restores total mass \(6q\) and multiplies all three centred excesses by the square of this factor, using the rescaled band mass in G5. With the original constant on the unit subset, positivity instead gives
\[
 R^*_{t,E}(x)-q^2\le R^*_t(x)-q^2,\qquad
 (R^*_{t,E}-q_E^2)-(R^*_{t,E}-q^2)=(q-q_E)(q+q_E).
\]
The first construction of (1) has \(q_c=q\) exactly.
