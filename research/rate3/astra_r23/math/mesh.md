[FALSE: \(t=0,J=4,y=\hat z\)] **G1.7.** \(\deg_x E_t(J;x,y)\le J\). In fact on \(x=(\sin s,0,\cos s)\), \(E_0(4;x,\hat z)=(21+35\cos4s)^2/1024\). There is no invariant in degree two. The degree-four projection is the mean of \(P_4\) at the three coordinates. Also \(E_1(4;x,\hat z)=E_0(4;x,\hat z)/4\), since the degree-four invariant line is spanned on the sphere by \(g(x)=\sum_i x_i^4-3/5\), and \((Bg)(\hat z)/g(\hat z)=(2/5-2/10)/(2/5)=1/2\).

[PROVED] **G1.8.** Set \(V_y(x)=((2j+1)^{1/2}q_{j,t}(x,y)/\sqrt J)_{j\in I_J}\). Its entries have degree at most \(n=2\lfloor J/2\rfloor\) in each variable and \(F_t=\|V_y\|^2\) has degree at most \(2n\) in each. Suppose a mesh \(G\) covers a region \(D\) to geodesic distance \(\rho\), allowing independent endpoint symmetries. Put \(m=\max_G F_t(\cdot,y)\), \(M=\sup_{S^2}F_t(\cdot,y)\). Then
\[
 \sup_D\sqrt{F_t(\cdot,y)}\le\sqrt m+n\rho\sqrt M .
\]
If \(D\) contains a global maximizer, and \(n\rho<\sqrt2\), then
\[
 m\le M\le c(n,\rho)m,\qquad c(n,\rho)=(1-n^2\rho^2/2)^{-2}.
\]
For any region and any independently available \(M\le U\), \(\sup_D F_t\le(\sqrt m+n\rho\sqrt U)^2\). For global nets in both endpoints with covering radii \(\rho_x,\rho_y\), \(\sup F_t\le c(n,\rho_x)c(n,\rho_y)\max_{G_x\times G_y}F_t\).

*Proof.* On any unit-speed great circle, every scalar projection of \(V_y\) onto a unit vector is a trigonometric polynomial of degree at most \(n\), with modulus at most \(\sqrt M\). Bernstein bounds its first and second derivatives by \(n\sqrt M,n^2\sqrt M\). At a global maximizer \(x_*\), project onto \(V_y(x_*)/\sqrt M\) for \(M>0\). The first derivative vanishes. Taylor's inequality at the nearest mesh point gives \(\sqrt m\ge(1-n^2\rho^2/2)\sqrt M\). Elsewhere integrate the first derivative. Apply the global inequality in one endpoint at a time for the product. \(\square\)

[PROVED] **G1.9.** Write \(D=\{x_1\ge x_2\ge x_3\ge0\}\cap S^2\). The two triangles \(D,-D\) represent the rotational Clifford quotient, with common boundary identifications. Evenness reduces their values to \(D\). A rectangular spherical mesh covering \(D\) is
\[
 (\cos\lambda_i\cos\phi_h,\cos\lambda_i\sin\phi_h,\sin\lambda_i),\quad
 \lambda_i=iL/b,\quad L=\arcsin(1/\sqrt3),\quad \phi_h=h\pi/(4f),
 \quad 0\le i\le b,\ 0\le h\le f,
\]
\[
 \rho=\tfrac12\sqrt{(L/b)^2+(\pi/(4f))^2}.
\]
The spherical metric is \(d\lambda^2+\cos^2\lambda\,d\phi^2\). Round each parameter to its nearest node and use the straight parameter segment. Alternatively, the normalized vectors \((b,i,h)/\|(b,i,h)\|\), \(0\le h\le i\le b\), cover \(D\) with \(\rho=1/(\sqrt2 b)\). Rounding \((b x_2/x_1,b x_3/x_1)\) preserves order. Normalization of \((1,u,v)\) has differential norm at most one.

[PROVED] **G1.10.** For the meshes of \(\texttt{certificate.csv}\), write \(A,C\) for the last two integer columns. With the tabulated \((t,J)\) and the exact real \(J=2^{\kappa t}\),
\[
 A\le10^6 S^2_t(J)\le C\quad(\texttt{product}=0),\qquad
 A\le10^6 S_t(J)\le C\quad(\texttt{product}=1).
\]
The finite checks and outward rounding are in \(\texttt{certificate.c},\texttt{certificate.py}\).

*Proof.* Put \(u=2^{-52},\ \epsilon=2^{-30},\ p=\lfloor n/4\rfloor+1,\ d=3\sqrt p\,\epsilon\). The quarter-turn column of order \(k=0\bmod4\) is a unit eigenvector of \(J_x\) at \(k\) with reflection \(w_{-m}=w_m\). The unsigned polar column at latitude \(\lambda\) is a unit eigenvector of \(J_z\sin\lambda-J_x\cos\lambda\) at zero with reflection \(w_{-m}=(-1)^m w_m\). Both spectral gaps are one. For each binary64 vector the code measures the Euclidean tridiagonal residual and the defect in squared norm after reflection. Both measured quantities are below \(2^{-34}\). The sine, cosine and mesh phase inputs are within \(2^{-51}\) of their exact values by ball arithmetic. For \(j\le4096\), the error in either defect measurement is at most \(100(j+1)u\). Indeed each edge is the square root of an exactly represented integer, and each row uses at most ten elementary operations. The norm of the vector of absolute row-operation bounds is at most \(20(j+1)\|w\|\) before the phase-input error. Positive sums of at most \(j+1\) squares incur relative error at most \(\gamma_{2j+4}\), \(\gamma_s=su/(1-su)\), including the final square root. The measured norm gives \(\|w\|<1+2^{-32}\). Subnormal absolute errors in these checks total less than \(10^{-285}\). Orthogonal projection onto the simple eigenspace and normalization now give distance below \(\epsilon\) to a signed exact unit vector. For the quarter turn, the sign is checked at \(m=0\) against D2.S1b, with measured magnitude greater than \(1/(4j+2)\). For polar columns either sign gives the same squared observation.

Compression and the factors \(c_k\le\sqrt2\) give \(\|\widetilde P-P\|\le d\) by the Frobenius norm. For a point evaluation column the corresponding signed error is at most \(2\epsilon\) after cosine multiplication. Set \(B=3PDP/\sqrt2\) on the entire cosine space. Ramanujan gives \(\|U_s(B/2)\|\le s+1\), including \(\ker P\). For the checked iterates the initial error is at most \(d+2\epsilon\), and the defect in one step is at most \((6d+\epsilon)(t+3)\). Indeed replacing both projectors costs at most \((3/\sqrt2)(2+d)d\) in operator norm. Each computed matrix product uses ordinary binary64 dot products with error per entry bounded by \(\gamma_{2p+2}\) times the corresponding absolute product. For the two matrix-vector products use \(\||\widetilde P|\|\le\|\widetilde P\|_F\le\sqrt p(1+d)\). For the first error propagated through the second product use \(\|\widetilde P\|\le1+d\). The measured pre-step norms are at most \(t+2\). These multiplication and subtraction errors cost less than \(\epsilon(t+3)\) for \(p\le1025\). The initial multiplication, when needed, costs less than the slack in \(d+2\epsilon\) from the Frobenius estimate. Variation of constants and the last dot product give the scalar error
\[
 e=(t+1)(d+2\epsilon)+\tfrac12t(t+1)(6d+\epsilon)(t+3)+3\epsilon(t+3).
\]
In the rectangular scan the last dot product includes both the polar amplitudes and the longitude cosine. Changes of sign of a polar eigenvector affect only the sign of an amplitude. If \(D_0\) is the maximum accumulated unnormalized squared norm, the positive sums of at most \(n/2\) terms, with thread reductions, round by a factor bounded above on inversion by \(1+\epsilon\). Thus for the mesh
\[
 \sqrt m\le\sqrt{(1+\epsilon)D_0/J}+e\sqrt{\big((n+1)(n+2)/2-1\big)/J}.
\]
Apply G1.8 and take the integer ceiling in ball arithmetic. For the lower bound subtract the same norm error from the computed mesh norm, truncate at zero, square, multiply by \(10^6\) and round down. The factor \(1-2\epsilon\) on the stored mesh energy covers both its nonnegative summation and the normalization by the binary64 cutoff. \(\square\)

[PROVED] **G1.11.** Let a compact patch be the image of a box \(|s_i|\le r_i<\pi\) under successive rotations of the endpoints about fixed axes, one rotation per parameter. Put \(a_i=\tan(r_i/2)\), and sample at the product of the nodes
\[
 s_{ik}=2\arctan(a_i\cos(k\pi/M_i)),\quad 0\le k\le M_i,
 \qquad n\pi/M_i<\sqrt2 .
\]
With \(m\) the maximum on that patch mesh,
\[
 \sup_{\rm patch}F_t\le m\prod_i
 \frac{(1+a_i^2)^{2n}}{(1-(n\pi/M_i)^2/2)^2}.
\]
For each scalar component and fixed other parameters, multiplication by \((1+u^2)^n\), \(u=\tan(s_i/2)\), gives a polynomial of degree at most \(2n\) by the rotation formula. At \(u=a_i\cos v\) this is a trigonometric polynomial. Its supremum is attained on \(0\le v\le\pi\), within \(\pi/(2M_i)\) of a node. Apply the second-derivative argument of G1.8 to the vector of these polynomials, then bound the multiplier on the nodes. Iterate over the box.

[PROVED] **G1.12.** For a sampled degree set \(I'\subset I_J\), positive weights \(w_j\), define \(f_j=(2j+1)q_{j,t}^2/J\) and \(\widehat F=\sum_{I'}w_jf_j\). Then \(F\ge \widehat F/\max_{I'}w_j\). For stratified simple random samples of two distinct degrees per stratum of size \(L\ge2\), take \(w=L/2\). The conditional variance estimator for \(\widehat F\) is
\[
 \widehat V=\sum_{\rm strata}w(w-1)(f_{j_1}-f_{j_2})^2.
\]
Indeed the sample variance of two observations is half their squared difference. The stratum total has variance \(L^2(1-2/L)\operatorname{Var}_{L-1}(f)/2\). Independent strata add. For a known control total \(U=\sum u_j\), and \(\beta\) chosen independently of these within-stratum draws, replace \(f_j\) by \(f_j-\beta u_j\) and add \(\beta U\) to the estimate. The means equal the full total under this sampling law. These pointwise variances give no simultaneous bound for a continuum supremum or for the error after maximization.

[PROVED] **G1.13.** In \(\texttt{axis\_certificate.csv}\), let \(p_0=p_*,p_1=p_\bullet\) from G3.13. At axis index \(i\), the last integers satisfy \(A\le10^6 F_t(p_i,p_i)\le C\). Indeed apply the error enclosure of G1.10 to the singleton product with \(\rho=0\). With \(a=\sqrt2-1\), take \(b=1,a\) respectively. The polar coordinates of the unit vector proportional to \((1,b,a)\) satisfy
\[
 (\cos\theta,\sin\theta)=(a,\sqrt{1+b^2})/\sqrt{1+b^2+a^2},\qquad
 \cos(4m\phi)=(-1)^m\ (b=1),\quad \cos(4m\phi)=\cos(m\pi/2)\ (b=a).
\]
The finite residual and phase checks are in \(\texttt{axis\_certificate.py}\).
