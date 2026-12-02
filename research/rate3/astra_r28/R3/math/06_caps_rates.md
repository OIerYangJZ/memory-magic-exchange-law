[PROVED] \(\mathbf S.\) Under \(\mathbf P_1,\mathbf P_2\), outside \(O_D(1)\) hyperplanes the slicing exponent is \(E_{\rm sl}=t_4+t_1/4\le15\xi/16+o(1)\). With the surface determinant the uniform packet exponent is \(195\xi/226+o(1)\).

*Proof.* Divide the auxiliary equation by \(F\) in \(x_1\). The nonzero remainder \(B\) has \(x_1\)-degree at most one, total degree at most \(D\). One nonzero coefficient in \(x_1,x_2,x_3\) excludes at most \(D\) values of \(c=x_4\) where \(B_c\equiv0\). Retain those hyperplanes. Any slice with \(B_c\in K^\times\) is empty. If the slice has at least two points, complete the square in \(F_c\). Its ternary leading form is positive definite, and the level is positive since level zero has only one real point. The projective homogenization has rank four. Hence \(F_c\) is absolutely irreducible, and \(B_c\), of \(x_1\)-degree at most one, cuts it properly. By \(\mathbf D_2\) in \(\mathbb P^3\) the curves have total degree \(\le2D\). Apply \(\mathbf C_3\) in the slice (or embed its \(\mathbb P^3\) linearly in \(\mathbb P^4\)). Its boxes have size \(O(1+T_1)\), and conics cost \(R^{o(1)}\) by \(\mathbf P_2\). H3 bounds the number of \(c\)'s by \(O(1+T_4^2)\). Letting the curve-estimate slack decrease to zero gives \(E_{\rm sl}\), including the slices of size one. By ordering,
\[
 t_4+\tfrac14t_1\le\tfrac14\sum_i t_i+\tfrac14t_4
 \le\tfrac{15}{16}\xi+o(1).
\]
Equality in the width bound occurs at \(t_i=3\xi/4\).

Take the union of the two exceptional hyperplane families. The proper cuts and the cases \(j\le1\) cost at most \(R^{3\xi/4+o(1)}\). On the remaining parts take the smaller of the slicing and weighted estimates. Put \(b=65/226>1/4\). If \(t_2>0,\ v=t_4/t_2\), set
\[
 f(v)=\frac{1/4+\min(v,7\sqrt v/8)}{2(1+v)}.
\]
On \([0,49/64]\) it increases. On \([49/64,1]\) its derivative has the sign of \(7(1-v)-4\sqrt v\), which decreases from a negative value. Thus \(f(v)\le f(49/64)=65/226\). It follows that
\[
 \min(E_{\rm sl},E_{\rm w})
 \le (t_1-t_2)/4+2b(t_2+t_4)\le b\sum t_i .
\]
If \(t_2=0\) the left side is \(t_1/4\). The optimizing widths are \((64,64,49,49)3\xi/226\). Since \(3b=195/226>3/4\), this also absorbs the proper cuts and the \(j\le1\) cases. For the uniform exponents, \(\kappa<15/16\) follows from \(\sqrt{53}<8\). \(\square\)

[PROVED] \(\mathbf A.\) Write \(C_t(s)=\sup_x\#(D_t\cap B(x,s))\), \(D_t=\mathcal G_t k\) in the rotation action. For a per-packet exponent \(c\xi,\ c\in\{\kappa,195/226,15/16\}\), the corresponding saving in \(\log_N C_t(N^{-2/5})\) is
\[
 \tau(c,D)=\frac{(1-c)(D-1)}{20(D+2)},\qquad
 \tau(c,\infty)=\frac{1-c}{20}.
\]

*Proof.* Numerators at depth \(j\le t,\ j\equiv t\bmod 2\), multiplied by \((\sqrt2)^{(t-j)/2}\), have common norm \(n_t\), since that scalar square is \(2^{(t-j)/2}\). D0.4 gives exactly eight signed lifts per state. A packet of affine rank \(\le3\) lies in one real hyperplane (ranks agree by minors). In a full-rank packet, \(\mathbf P_1,\mathbf P_2,\mathbf D_1\)–\(\mathbf D_5,\mathbf L_3,\mathbf L_4,\mathbf S\) give \(O_D(1)\) hyperplanes and \(R^{c\xi+o(1)}\) other points with the indicated choice of estimate. All hyperplanes pull back by the invertible real affine change. For fixed \(D,\xi\) the constants in the bounds for boxes, degrees, minor heights, prime lists and graph counts are independent of the packet and cap centre. The choices of \(\epsilon,n\) in the proofs precede the upper limit in \(R\).
\[
 8 C_t(e)\ll R^{a-\xi+c\xi+o(1)}+R^{a-\xi/4+o(1)}
 \le R^{a-(1-c)\xi+o(1)}
\]
by \(\mathbf H\) and \(c\ge3/4\). Divide by \(\log_R N=4+O(1/\log R)\) in the exponent, take \(\limsup\), then \(\xi\uparrow(D-1)/(5(D+2))\). Taking the infimum of these upper bounds over fixed \(D\) proves the second formula. In particular,
\[
 \begin{array}{c|cc}
 c&\tau(c,2)&\tau(c,\infty)\\ \hline
 \kappa&(26-3\sqrt{53})/2560&(26-3\sqrt{53})/640\\
 15/16&1/1280&1/320\\
 195/226&31/18080&31/4520
 \end{array}
\]
The quartic here is a divisor of two quadrics (\(D=2\), intersection degree four, with multiplicities). The strict comparisons \(\tau(\kappa,2)>1/616,\ \tau(\kappa,\infty)>1/154\) both follow from \(1682^2-53\cdot231^2=991>0\). The strict margins absorb \(o(1)\) for large \(t\). \(\square\)

[PROVED] \(\mathbf R.\) If \(C_t(2^{-2t/5})\le 2^{(2/5-\tau)t+o(t)}\), \(0<\tau<2/5\), then
\[
 (0,\beta)\subseteq\mathfrak R_2,\qquad\beta=\tfrac52+\tfrac52\tau .
\]

*Proof.* Let \(J=2^{t/\beta}\), \(u=\lfloor(5/2)\log_2 J\rfloor\). Extend shorter parity words to tree walks of length \(t\) by backtracks, and cut after \(t-u\) steps. The supplied depth splitting gives \(D_t\subseteq\bigcup_{g\in\mathcal G_{t-u}}gD_u\) and \(\#\mathcal G_{t-u}\ll2^{t-u}\). By \(J^{-1}\le2^{-2u/5}\) and invariance under rotations,
\[
 C_t(J^{-1})\ll 2^{t-u}2^{(2/5-\tau)u+o(u)}
 =J^{\beta-5/2+1-5\tau/2+o(1)}=J^{1+o(1)} .
\]
Fixed multiplicative enlargements of the radius cost a bounded number of caps, by packing disjoint half-radius caps inside a fixed enlargement.

For \(1\le\alpha<\alpha'<\beta\), fix the suffix \(V\) in the two-round conditioning of D0.4 and Theorem \(\mathrm{rate52}\). On success \(VW\) lies within \(O(2^{-L})\) of a \(z\)-rotation, so \(\pi(W)\) lies within \(O(2^{-L})\) of \(V^{-1}kV\). Indeed quaternion conjugation of a unit vector is \(2\)-Lipschitz in the unit quaternion modulo sign. For \(s\le\alpha'L\) this radius is \(O(2^{-s/\beta})\). The two parities and the bounded stabilizer multiplicities in D0.4 therefore give cumulative good-word profile \(n(s)\ll 2^{s/\beta+o(s)}\), uniformly in the context, allowing \(n(0)\ge1\).

For grid alphabet size \(K_0\) with \(\log_2 K_0\le L+O(1)\), take \(s_*=\lceil\alpha\log_2 K_0\rceil\le\alpha'L\) for large \(L\). Then
\[
 \sum_{s\le s_*} n(s)2^{-s/\alpha}
 \ll 1+\sum_{s\ge1}2^{-(1/\alpha-1/\beta)s+o(s)}=O_\alpha(1).
\]
For the grid-tail version, \(\sum_{s>\alpha'L}2^{L-s/\alpha}=O_\alpha(2^{-(\alpha'/\alpha-1)L})\). The truncated Gibbs lemma gives \(I(A_j;W_j\mid{\rm good},\text{context})\le\alpha^{-1}\mathbb E[t_j\mid{\rm good},\text{context}]+O_\alpha(1)\). The conditional-error split contributes \(h_2(\delta_j)+\delta_j\log_2 K_0\). Averaging, using the conditional chain inequality of \(\mathrm{rate52}\) with \(m((1-\delta)\log_2K_0-h_2(\delta))\) on the left and memory \(S\), yields
\[
 \overline T_1\ge\alpha\big[(1-2\delta)m\log_2 K_0-2m h_2(\delta)-S-O_\alpha(m)\big].
\]
Smaller \(\alpha>0\) follow by \(\overline T_1\ge0\). At the limiting value \(\alpha=\beta\) the cutoff \(s_*\le\beta L+O(1)\) permits a constant enlargement of the counting radius, giving the truncated sum \(2^{o(L)}\). This gives an \(o(mL)\) additive loss at the endpoint. \(\square\)

[PROVED] \(\mathbf B.\) For the two positive controls of D0.4a along \(8\mid t\), let \(b_t=\sqrt N\) or \(b_t=1+3c\sqrt N/(t+3)\), \(0<c<1\). Every positive lift of the control mass at the pole satisfies
\[
 C_t^*(e)\ge b_t\ge N^{1/2-o(1)},\qquad
 \sum_F (a_F^*)^4\gg_c N^{4/5}(t+3)^{-4}.
\]

*Proof.* Write \(Q_s(2\sqrt2\cos\theta)=2^{s/2}\sum_{i=0}^s e^{(s-2i)\mathrm i\theta}\), \(B_s=Q_s-Q_{s-2}\) with negative subscripts zero. At \(\theta=\pi/4\), \(8\mid t\) gives \(Q_t(2)=\sqrt N\). For \(t\ge2\) the two endpoint Fourier coefficients of \(B_t/\sqrt N\) are one, the \(t-1\) internal coefficients are \(1/2\), hence \(\|B_t\|_{\infty,[-\sqrt8,\sqrt8]}=\sqrt N(t+3)/2\), attained at zero angle.

Use the root moment functional \(\int f\,d\mu_{\rm KM}=(f(A)\delta_o)(o)\) for the adjacency \(A\) of the degree-three tree. If \(b_s\) is its radius-\(s\) shell indicator, \(Ab_0=b_1,\ Ab_1=3b_0+b_2,\ Ab_s=2b_{s-1}+b_{s+1}\) for \(s\ge2\). The recurrence \(Q_s=XQ_{s-1}-2Q_{s-2}\), \(Q_0=1,\ Q_1=X\), thus gives \(B_s(A)\delta_o=b_s\). The disjoint shells have squared norms \(1\) at \(s=0\) and \(3\cdot2^{s-1}\) at \(s\ge1\). For even \(t\ge2\), \(Q_t=\sum_{i=0}^{t/2}B_{t-2i}\). The odd moments vanish by tree parity. Consequently the tilted control
\[
 d\rho_t=(1+c B_t/\|B_t\|_\infty)(1+X/3)d\mu_{\rm KM}
\]
satisfies \(\int Q_t\,d\rho_t=1+c\,3\cdot2^{t-1}/\|B_t\|_\infty=1+3c\sqrt N/(t+3)\). In state-count normalization the fixed-source measure for either multiplier \(b_t\) is
\[
 6(2N-1-b_t)\sigma+6b_t\,\omega_k,\qquad
 \omega_k=\tfrac16\sum_{v\in\{\pm i,\pm j,\pm k\}}\delta_v ,
\]
by applying the multiplier on the mean-zero part of the Clifford-averaged pole measure and \(2N-1\) on its constant part. It has pole mass \(b_t\). Since \(\#F\asymp N^{2/5}\), the lower bound follows by summing the nonnegative cell masses above its cap and applying \((\sum_F a_F^*)^4\le(\#F)^3\sum_F(a_F^*)^4\). The exponents \(1/2,4/5\) both exceed \(2/5\). \(\square\)
