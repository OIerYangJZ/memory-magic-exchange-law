[PROVED] **G1.1.** Let \(I_J=\{2,4,\ldots,2\lfloor J/2\rfloor\},\ n=\max I_J,\ N=2^t\). Write \(U_s\) for the second-kind Chebyshev polynomial, \(c_0=1,\ c_{m>0}=\sqrt2\). In degree \(j\in I_J\) use the real cosine coordinates \(m=0,4,\ldots,4\lfloor j/4\rfloor\). For \(x=(\sin\theta\cos\phi,\sin\theta\sin\phi,\cos\theta)\) set
\[
 (e_x)_m=c_m\sqrt{(j-m)!/(j+m)!}\,P_j^m(\cos\theta)\cos(m\phi),\qquad
 P=(I+2R)/3,\quad D_{mm}=(-1)^{m/4},\quad A=3PDP .
\]
Here \(R\) is the compressed quarter turn of B1. Then
\[
 v_{-1}(y)=0,\quad v_0(y)=Pe_y,\quad
 v_{s+1}(y)=(I+2R)Dv_s(y)/\sqrt2-v_{s-1}(y),
\]
\[
 q_{j,t}(x,y)=e_x^\top v_t(y)=(Pe_x)^\top U_t(A/\sqrt8)Pe_y,qquad
 F_t(x,y):=E_t(J;x,y)/(NJ)=J^{-1}\sum_{j\in I_J}(2j+1)q_{j,t}(x,y)^2.
\]
Indeed the probability-area evaluation vector compressed to the cosine coordinates is \(\sqrt{2j+1}\,e_x\) by the addition theorem. Its norm before compression is \(\sqrt{2j+1}\). B1 and the Chebyshev recurrence give the identities on \(\operatorname{ran}P\). For \(y=\hat z\), \(e_y=e_0\) (the first coordinate vector). For sources \(y_1,\ldots,y_b\) each recurrence holds columnwise. A target matrix with rows \(e_x^\top\) evaluates all the columns. Independent signed permutations of each endpoint preserve \(F_t\), by even degree and Clifford invariance.

[PROVED] **G1.2.** With \(Y_\sigma=(I+\sigma D)/2\), \(W_s=Y_\sigma[v_s(y_i)]_i\),
\[
 W_{s+1}=\frac{\sigma}{\sqrt2}(4Y_\sigma RY_\sigma-I)W_s-W_{s-1},\qquad
 Pe_y=\tfrac13(e_y+e_{Cy}+e_{C^2y}),
\]
where \(C\) cyclically permutes the three Cartesian coordinates. The signed permutation subgroup preserving the unoriented polar axis fixes the cosine coordinates for even \(j\). Its three cosets give the projection identity. The block recurrence follows from D2.S1a applied to each initial column in \(\operatorname{ran}P\).

[PROVED] **G1.3.** For polar amplitudes \(u_m=\sqrt{(j-m)!/(j+m)!}\,(-1)^m P_j^m(z)\), \(z=\cos\theta\), and \(b_m=4^{-m}\binom{2m}{m}\), one has
\[
 u_{mm}=\sqrt{b_m}\sin^m\theta,\quad u_{m-1,m}=0,\qquad
 u_{jm}=\frac{(2j-1)zu_{j-1,m}-\sqrt{(j-1)^2-m^2}\,u_{j-2,m}}{\sqrt{j^2-m^2}}\quad(j>m).
\]
At fixed \(j\), with \(d_m=\sqrt{(j+m)(j-m+1)}\),
\[
 d_m u_{m-1}=2m\cot\theta\,u_m-d_{m+1}u_{m+1},\qquad
 u_0^2+2\textstyle\sum_{m=1}^j u_m^2=1,\quad u_j>0\ (0<\theta<\pi).
\]
These follow from the associated Legendre recurrences and the addition theorem. At azimuths \(\phi_h=\pi h/(4f)\) the coefficient at \(m=4k\) multiplies \(\cos(\pi kh/f)\). Orders congruent to \(\pm k\bmod 2f\) can be added before the cosine transform at any spacing.

[PROVED] **G1.4.** For angular distance \(r\) to an oriented pole, the norm of the evaluation coordinates of orders \(|m|\ge M\), before cosine compression and after normalization by \(\sqrt{2j+1}\), is at most
\[
 T_M(jr)=\sum_{k\ge M}(jr)^k/k!\le (jr)^M/[M!(1-jr/(M+1))]\quad(M+1>jr).
\]
Indeed \(\pi_j(R_y(r))=\exp(-irJ_y)\), \(\|J_y\|=j\), and \(J_y^k e_0\) is supported on \(|m|\le k\). In particular \(M>2eJr+64\) gives \(T_M(jr)<2^{1-M}\) by \(M!\ge(M/e)^M\). At two poles truncated through order 24, the omitted cosine orders begin at 28. For \(Jr_x,Jr_y\le\sqrt8\) the absolute error in \(q_{j,t}\) is at most \(2(t+1)T_{28}(\sqrt8)\), by contraction of the coordinate projections and Ramanujan. The retained amplitudes are
\[
 u_{jm}=\sqrt{\frac{(j+m)!}{(j-m)!}}\frac{(\sin\theta)^m}{2^m m!}
 {}_2F_1(m-j,j+m+1;m+1;\sin^2(\theta/2)),\quad m\le j,
\]
by differentiating \(P_j\). For \(j\ge m\) the hypergeometric series terminates. For \(0\le k<j-m\) the absolute numerator in its term ratio is \((j-m-k)(j+m+k+1)\le j(j+1)\).

[PROVED] **G1.5.** Let \(a_h\) represent the folded height-\(h\) shell, \(1\le h\le3\). These shells have one orbit each by B1.2. For a Clifford-invariant function let \(Bf(x)=\sum_{i=1}^3 f(T_i x)\). Then
\[
 q_{j,t}(a_h,x)=2^{-h}(Q_h(B)-Q_{h-1}(B))\,q_{j,t}(\hat z,x).
\]
Indeed \(B=3\Pi_C\pi(T)\) on invariants, since \(T_i^{-1}\) differs from \(T_i\) by a left Clifford. D1.1a gives \(Q_h(A)Pe_0=\frac16\sum_{p\in D_h}Pe_p\). Subtract the preceding ball. The shell has \(6\cdot2^h\) states. Commute the two polynomials in \(A\). The coefficients in ascending powers of \(B\) are \((-1,1)/2,(-2,-1,1)/4,(2,-4,-1,1)/8\).

[PROVED] **G1.6.** Whenever \(F_t(\hat z,\hat z)>0\), the pole pair is a strict local maximum in all four tangent coordinates. In orthonormal geodesic coordinates there,
\[
 \nabla F_t=0,\qquad \nabla^2 F_t=
 -\frac1J\sum_{j\in I_J}(2j+1)j(j+1)q_{j,t}(\hat z,\hat z)^2\, I_4 .
\]
Indeed each endpoint separately has a quarter-turn stabilizer. This kills each first derivative, makes each pure Hessian scalar and kills the mixed Hessian. The scalar Hessian of \(q_j\) is half its spherical Laplacian, namely \(-j(j+1)q_j/2\). Differentiate the sum of squares.
