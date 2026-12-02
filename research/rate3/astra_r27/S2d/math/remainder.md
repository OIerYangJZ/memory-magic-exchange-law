[PROVED] In the notation of \(\mathrm{theta.md}\) (1)–(3), for the true S2 kernel,
\[
 \begin{gathered}
 \sum_{H\le j\le2H}\sum_{f\in\mathcal B_j}|f(z)|^4\le H^{8/3+o(1)},\\
 \|P K_t\|_\infty\le J^{1/2+3d/2+o(1)},\qquad
 \|\mathcal QK_t\|_\infty\le J^{59/60+o(1)},\\
 \sup_{\mathcal R}|B^4-\mathcal T_{J^\gamma}|
 \le J^{-1-2d-(1/2-4d-\gamma)+o(1)}
 \qquad(0\le\gamma<1/2-4d).
 \end{gathered}                                                        \tag{1}
\]
Here \(P K_t\) is the contribution of the CM-weighted mean in each degree, and \(\mathcal Q\) projects onto the span of the degreewise zonal vectors of the dyadic CM points in the parity ball of depth \(\lfloor(\log_2 J)/12\rfloor\). The bounds follow from \(\mathrm{pole.md}\) (3), \(\mathrm{period.md}\) (2), \(\mathrm{cm\_span.md}\) (3), and \(\mathrm{theta.md}\) (3). With \(\Delta_*=J^{1/2-d}\), the last of these and the supplied rate reduction give
\[
 \begin{aligned}
 \sup_{\mathcal U_t}|\mathcal T_{\Delta_*}|&\le J^{-1+4d+o(1)},\\
 \sup_{\mathcal U_t}\mathcal T_{\Delta_*}\le J^{-1-2d+o(1)}
 &\ \Longrightarrow\ (0,5/2+d)\subset\mathfrak R_2,\\
 (-1+4d)-(-1-2d)&=6d,\qquad
 (-1/4+d)-(-1/4-d/2)=3d/2 .
 \end{aligned}
\]

[OPEN] With \(\mathcal U_t=\{x\in\mathcal R:D_x(J^{-1})>J^{-1/2-3d/2}\}\), \(N=2^t=J^{5/2+d}\), and \(\mathcal T\) formed from the four signed harmonic-theta coefficients in \(\mathrm{theta.md}\) (1),
\[
 \exists\,d\in(0,1/10]\qquad
 \sup_{x\in\mathcal U_t}\mathcal T_{J^{1/2-d}}(x)
 \le J^{-1-2d+o(1)}
 \quad(t\to\infty).
\]
[PROVED] Fix \(0<d\le1/10\). There are two finite families of positive joint spectral measures with identical full one-endpoint laws, identical absolute mixed moments of all orders, identical signed mixed polynomial tests of dyadic degree \(<t\), and identical actual odd-Hecke CM weights. Their degreewise CM-mean-subtracted mixed coefficients at time \(t\), averaged over a block of angular degrees of size \(\asymp J\), are respectively
\[
 0,\qquad M_t=J^{-1/4+d}.
\]
The second family has separated-degree fourth sum \((1+o(1))J^{-1+4d}\) for separation \(J^{1/2-d}\).

*Proof.* Let \(\mathcal I=[J/4,J/2]\cap 2\mathbb N\), \(D=|\mathcal I|\). Use the genuine sets \(\mathcal B_j\), source values \(Z_f=f(z)\), and all odd Hecke eigenvalues of \(f\) for \(j\in\mathcal I\). Put \(d_j^A=\sum_f A_f^2 Z_f^2\), \(s_j=\sum_f Z_f^2\). Then \(d_j^A\asymp bj\) throughout the block. The upper bound is \(\mathrm{quartets.md}\) (1). For the lower bound the term \(bI\) contributes \(bs_j\asymp bj\). All exact \(\pm z\) contributions in the primitive terms are positive in even degree. Away from these poles one has \(\sin\theta\gg L^{-2}\) by the integral commutator argument in \(\mathrm{quartets.md}\) (2), giving an absolute cost of \(O(jb^2L^2/\sqrt j)=o(bj)\).

Put \(n=2t+3,\ a=2^{-1/2}\), and, for \(1\le k\le n\), set
\[
 \theta_k=\frac{\pi k}{n+1},\qquad y_k=\cos\theta_k,\qquad
 v_k=\frac{2}{n+1}\sin^2\theta_k,\qquad
 w_k=\sum_{l=0}^{n-1} a^l U_l(y_k).
\]
From \(U_l(\cos\theta)\sin\theta=\sin((l+1)\theta)\) and the finite geometric series for exponentials,
\[
 \sum_{k=1}^n v_k U_l(y_k)U_m(y_k)=\delta_{lm}
 \quad(0\le l,m<n).
\]
The recurrence for \(U_l\) gives \(\sum_{l\ge0}a^l U_l(y)=(1-2ay+a^2)^{-1}\). Its tail from \(n\) is \(O(na^n)\) uniformly by \(|U_l(y)|\le l+1\). Hence \(0<c\le w_k\le C\) for all sufficiently large \(t\) and
\[
 \sum_k v_k w_k=1,\qquad \sum_k v_k w_k U_l(y_k)=a^l\quad (0\le l<n).
\]
In particular \(2^{l/2}\sum_k v_k w_k U_l(y_k)=1\) throughout this range.

For \(\eta\in\{0,M_t\}\) take the positive weighted counting measure in degree \(j\) on \(\mathcal B_j\times\{1,\ldots,n\}\times\{-1,1\}^2\) given by
\[
 \nu_{j,\eta}(f,k,\sigma,\tau)=v_kw_k\,\frac{1+\sigma\,\eta\,U_t(y_k)/w_k}{4}.
\]
Positivity follows from \(M_t(t+1)=o(1)\). On this space the odd operators have the actual multipliers \(\lambda_f(\mathfrak l)\), the model dyadic adjacency has multiplier \(\sqrt8 y_k\), and the two unamplified endpoint amplitudes are \(Z=\tau Z_f,\ X=\tau\sigma Z_f\). Conditional on \(f,k\), either endpoint has the uniform sign law on \(\{\pm Z_f\}\). Write \(\langle G\rangle_{j,\eta}=\int G\,d\nu_{j,\eta}\). For either family and every function \(\Phi\),
\[
 \big\langle\Phi(f,y_k,|X|,|Z|)\big\rangle_{j,\eta}
 =\sum_{f,k}v_k w_k\,\Phi(f,y_k,|Z_f|,|Z_f|).
\]
In particular all pole fourth moments in \(\mathrm{pole.md}\) and all odd-amplifier moments at the pole are preserved, as are the two single-endpoint spectral measures weighted by \(Z^2\) and by \(X^2\). For every weight \(g(f)\) and polynomial \(p\),
\[
 \langle g(f) XZ\,p(y_k)\rangle_{j,\eta}
 =\eta\sum_f g(f)Z_f^2\sum_k v_k U_t(y_k)p(y_k).
\]
The signed test vanishes for \(\deg p<t\) and equals \(\eta\sum_f g(f)Z_f^2\) for \(p=U_t\). Thus \(\langle XZ\rangle_{j,\eta}=0\), and, writing \(\bar h_j=s_j^{-1}\langle A_f^2 U_t(y_k)Z^2\rangle_{j,\eta}\), the normalized mixed coefficient of each degree is
\[
 B^{\rm mod}_j=\frac{\langle(A_f^2U_t(y_k)-\bar h_j)XZ\rangle_{j,\eta}}
                       {D\,d_j^A}=\frac{\eta}{D}.
\]
The normalization is the product of the two amplified vector norms in the direct sum, with each degree given squared norm \(1/D\) at each endpoint. Off the block put \(B^{\rm mod}_j=0\). Then \(\sum_j B^{\rm mod}_j=\eta\), \(\sup_j|B^{\rm mod}_j|\ll J^{-1}\), and the proportion of ordered quadruples in \(\mathcal I^4\) with a pair within \(\Delta\) is \(O((1+\Delta)/D)\), by choosing that pair first. Hence for \(\eta=M_t,\ \Delta=J^{1/2-d}\),
\[
 \sum_{|j_i-j_k|>\Delta\ (i<k)}\prod_{i=1}^4 B^{\rm mod}_{j_i}
 =M_t^4(1+O((1+\Delta)/D)).
\]
Consequently, on the class specified by these marginal, polynomial-test and degree-size data together with the baseline upper bound, no upper exponent \(-1/4+d-\kappa\), \(\kappa>0\), follows for the mixed coefficient. The arithmetic coupling \(X=f(x)\) and the common dyadic norm-shell identity (1) of \(\mathrm{theta.md}\) are additional constraints in S2. \(\square\)
