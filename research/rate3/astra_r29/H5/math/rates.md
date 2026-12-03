[PROVED] Let \(N=2^t,\ K=\mathbb Q(\sqrt2),\ O=\mathbb Z[\sqrt2]\),
\[
 n_t=\begin{cases}2^{t/2}&2\mid t,\\ (2+\sqrt2)2^{(t-1)/2}&2\nmid t,\end{cases}
 \qquad R_\pm=2\sqrt{n_t^\pm}\asymp N^{1/4}.
\]
In any real two-plane \(\Pi\) with based phase circle, let \(Z_J\) consist of the distinct integral doubled shell numerators \(z=2w,\ w\in\mathcal O,\ z\cdot z=4n_t\) for which \(z^+/R_+\) has normal projection of length \(O(e)\) and phase in \(J\). Put
\[
 5/16<a<1/2,\quad e=N^{-a},\quad |J|\ll\lambda=N^{-a+\eta},\quad
 0\le\eta\le a,\qquad
 \sigma_4=2-5a+3\eta,\qquad
 \sigma_3=\tfrac32-2a+\eta-\min(a,2a-2\eta).
\]
Uniformly in the plane and the packet, with \(k=\dim_K\operatorname{aff} Z_J\),
\[
 \# Z_J\le N^{p_k(a,\eta)+o(1)},\qquad
 p_4=[\sigma_4]_+/2,\quad p_3=[\sigma_3]_+/3,\quad p_0=p_1=p_2=0.
 \tag{1}
\]
For the fixed-degree comparison (1) of \(\texttt{jets.md}\) the uniform packet window and the bound off hyperplanes are
\[
 \begin{array}{c|c|c}
 a&\text{admissible }\eta\ge0& \#(Z_J\setminus\bigcup_{H\in\mathcal H_J}H)\\ \hline
 (5/16,3/8]&\varnothing&\\
 (3/8,1/2)&[0,2a-3/4)&\le N^{[\sigma_4]_+/4+o(1)},\quad
                         \#\mathcal H_J=O_{a,\eta}(1)
 \end{array}                                                    \tag{2}
\]
For the exact \(K\)-rational cores of \(\texttt{rational_tubes.md}\), with denominator norm \(H\le N^{h+o(1)}\), the whole-phase count (\(\eta=a\)) is \(\le N^{[1+h-2a]_++o(1)}\).

*Proof.* For \(k\le2\) apply E5 (at most two points unless three noncollinear points span a plane). For \(k=4\) take the integral coordinates of (3) of \(\texttt{interpolation.md}\), so \(\sum t_i\le\sigma_4+O(1/\log N)\). Fix the two smallest coordinates. Their number of value pairs is \(O(N^{t_3+t_4})\) by (H3), and each fibre lies in a plane. This gives (1) for \(k=4\), including exclusion of full rank if \(\sigma_4<0\) is fixed.

For \(k=3\) delete a coordinate with nonzero normal coefficient from its affine \(K\)-hyperplane. In the retained three integral coordinates the difference body at \(+\) is contained in a constant multiple of the projection of an ellipsoid of semiaxes \(R_+(\lambda,e,e,\lambda^2)\). The product of the three projected semiaxes is at most the product of the three largest original ones since the norm of the third exterior power of orthogonal projection is one. At \(-\) the widths are \(O(R_-)\). Scaling the two-place lattice of three integral linear-form coefficients by these dual pairing widths gives covolume
\[
 \ll (R_+R_-)^3\lambda e\max(e,\lambda^2)\ll N^{\sigma_3}.
\]
Its shortest nonzero vector has length \(\ll N^{\sigma_3/6}\) by disjoint-ball packing in six dimensions. Pairings with differences have both-place lengths \(O(N^{\sigma_3/6})\) and consequently at most \(O(1+N^{\sigma_3/3})\) values by (H3). Projection is injective on the hyperplane and every resulting fibre has dimension two there. Apply E5.

For (2) the all-simple jet determinant gives a degree-\(d\) proper section on the entire packet if \(\eta<2a-3/4-(a-1/4)/(d+2)\), since vanishing of every full minor over \(O\) follows from absolute norm \(<1\). If there are fewer than \(h_d\) points, the section follows by dimension. In either case a nonzero kernel vector of polynomial two-place height follows from maximal minors, using the monic basis. Formula (2) of \(\texttt{jets.md}\) gives the union of the windows. For \(k<4\) take one hyperplane. For \(k=4\) apply the checked S4al divisor and surface bounds to the transformed proper section and shell, using the positive definite quadratic parts, polynomial heights, E5, and the affine-component hypothesis in corrected (A2). Explicitly, for \(u=t_2,\ v=t_3,\ w'=t_4,\ T=2u+v+w'\le\sigma_4+O(1/\log N)\), the curve and quartic exponents are \(u/4\) and \((u+w')/2\). For a component of degree \(m\ge6\) the exponent is at most
\[
 \min\left\{w'+u/4,\ 
   \max\left((u+v)/\sqrt m,\ (u+v)/(2\sqrt m)+u/4\right)\right\}.
\]
The last entry of the maximum is \(\le T/4\) since \(2(u+v)/\sqrt m\le u+v\). If \(w'+u/4>T/4\), then \(3w'>u+v\) and \(T>(7u+4v)/3\ge 11(u+v)/6\ge4(u+v)/\sqrt6\). Thus all these exponents are \(\le T/4\), off at most \(d\) hyperplanes. The rational-core assertion follows from (1) of \(\texttt{rational_tubes.md}\) with \(\beta=\omega=0\). \(\square\)

[PROVED] For \(C_t(r)=\sup_x\#(D_t\cap B(x,r))\), the checked critical estimate and depth split give
\[
 \limsup_{t\to\infty}t^{-1}\log_2 C_t(2^{-at})\le
 \begin{cases}1-49a/32&0<a\le2/5,\\31/80&a\ge2/5.\end{cases}
 \qquad
 (0,81/32)\subset\mathfrak R_2,\quad (0,6000/2399)\subset\mathfrak R_{\rm all}.
\]

*Proof.* For \(a\le2/5\) take \(j\le 5at/2\) maximal of the same parity as \(t\). The checked critical bound is \(C_j(2^{-2j/5})\le 2^{(31/80+o(1))j}\) by S4al. The parity tree split of its rate proof bounds the cap count by \(O(2^{t-j})C_j(2^{-2j/5})\), giving \(1-(49/80)(5a/2)\). For \(a\ge2/5\) use inclusion of caps. The rates are the checked S4al and S4be rate implications. \(\square\)

[CONDITIONAL: G1] Let \(U_t\) be the supremum of the exact-cost projective-word count over all coset tubes. For \(5/16<a<1/2\) the profiles for both \(U_t\) and \(C_t\) satisfy
\[
 \limsup_{t\to\infty}\frac1t\log_2\max\{U_t(2^{-at}),C_t(2^{-at})\}
 \le f(a)=
 \begin{cases}
 1-19a/12,&a\le3/8,\\
 11/16-3a/4,&a\ge3/8 .
 \end{cases}
 \qquad (0,28/11)\subset\mathfrak R_{\rm all}.
 \tag{3}
\]
In (2) for \(\sigma_4>0,\ 0<\eta<2a-3/4\), each complete packet has count at most \(N^{(a-\eta+\sigma_4)/4+o(1)}\), and the sum over a phase partition of mesh \(\asymp\lambda\) is at most \(N^{a-\eta+\sigma_4/4+o(1)}\).

*Proof.* G1's hyperplane fourth moment for the selected sections is \(N^{a-\eta+\sigma_4+o(1)}\). Apply it to an individual section and use Hölder on the \(O_{a,\eta}(N^{a-\eta})\) pairs \((J,H)\) for their sum. Add (2). As \(\eta\uparrow2a-3/4\), \(\sigma_4\to a-1/4>0\), and \(a-\eta+\sigma_4/4\to11/16-3a/4\). For \(a\le3/8\) split at depth \(j=(a/c)t+O(1)\), \(3/8<c<1/2\), and let \(c\downarrow3/8\). The exponent is \(1-(a/c)(1-f(c))\to1-19a/12\). The parity counts are bounded by summing the corresponding exact-depth bounds using inclusion of radii. Bounded radius factors cost \(O(1)\) caps or tubes by G1. At \(a=11/28\), \(f(a)=a\), so apply the G1 Gibbs criterion. In particular \(f(3/8)=13/32\). \(\square\)

[PROVED] At \(a=3/8\) a partition into \(O(N^{3/8-\eta})\) packets with off-hyperplane allowance \(N^{\sigma_4/8+o(1)}\) as in (3) of \(\texttt{interpolation.md}\) has off-hyperplane sum at most
\[
 N^{3/8-(5\eta/8-1/64)+o(1)} .
\]
Its exponent is strictly below \(3/8\) exactly for \(\eta>1/40\). With the allowance \(N^{\sigma_4/4+o(1)}\) the analogous threshold is \(\eta>1/8\). For \(0<\tau\le1/8\), the G1 scalar expression at \(c=3/8,\ f(c)=3/8-\tau\) evaluates to
\[
 \ell_c=\min\{(3/8)/(1+\tau),\,3/8-\tau/3\}=(3/8)/(1+\tau).
\]

*Proof.* Substitute \(\sigma_4=1/8+3\eta\) and use \((1+\tau)/3\le3/8\). \(\square\)

[OPEN] For the unrestricted centres, in particular outside the approximation sets in \(\texttt{rational_tubes.md}\),
\[
 \exists\,5/16<c\le3/8,\ \varepsilon>0:\quad
 C_t(2^{-ct})\le 2^{(3/8-\varepsilon)t}\quad(t\gg1);
 \qquad U_t(2^{-ct})\le 2^{(3/8-\varepsilon)t}\quad(t\gg1).
\]
At \(c=3/8\) one sufficient unresolved system is, for some fixed \(1/40<\eta<3/8,\ D/2<M\le4D/5,\ \delta>0\), in every full-rank packet,
\[
 0\ne F_J\in V_D,\qquad \min_{z\in Z_J}\operatorname{ord}_zF_J\ge M,
 \qquad
 \sup_{\Pi}\sum_J\#(Z_J\cap H_J)\le N^{3/8-\delta+o(1)},
\]
where \(H_J\) is as in (3) of \(\texttt{interpolation.md}\) for full rank and contains \(Z_J\) otherwise. The resulting saving in the exponent would be \(\min(\delta,5\eta/8-1/64)\).

[PROVED] For every \(0<A\le3/2,\ 0\le\xi<A\), the intrinsic complete-block comparison of \(\texttt{jets.md}\) satisfies
\[
 E_d(A,\xi,W)=\frac{I+W}{2}
       +(3/2-A)(dh-3W)+\xi\big((d+2)I-W\big)\ \ge\ I/2>0 .
\]
Thus neither this comparison nor the ambient complete-block comparison (4) of \(\texttt{interpolation.md}\) opens a uniform packet window at these scales. For the full-rank scalar Taylor comparison of \(\texttt{zeros.md}\), the limiting lower exponent per degree there is at least \(4/5+4\xi/5\).

*Proof.* With \(u=M_i-1\), \((u+1)(u+2)(u+3)\le 6h=(d+1)(d+2)(2d+3)\). At \(u=4d/3\) the difference of the left and right sides is \(10d^3/27+5d^2/3+5d/3>0\). Hence \(W=\sum_i\mu_i(M_i-1)/4<dh/3\). Use \(4L+I=dh,\ (d+2)I=(dh+I)/2\) in the intrinsic determinant formula. The ambient exponent is nonnegative term by term in (4). The Taylor inequality gives \(2-4(A-\xi)/5\ge4/5+4\xi/5\). \(\square\)
