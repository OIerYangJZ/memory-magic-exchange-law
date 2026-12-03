[PROVED] For the product-cell column comparison of (1) and the separately maximized leaf and parent allowances of (3),(7), the limiting fine-seed charge at \(a\le3/8\) is
\[
 \eta+9/8-3a+\min(1/80,3T/32).
                                                               \tag{14a}
\]
Its strict inequality against \(T/4\) gives a positive \(\eta\)-window exactly when \(a>51/140\) on this range.

*Proof.* At \(a=3/8,\ b=0,\ U_D=I/8\). At \(a=3/8,\ b<0,\ U_D=bL+I/8\), strictly negative exactly at \(b<-1/(4(D+1))\). For a product cell with independent tangent exponents \(\beta_i^\pm\ge0\), let \(B=\sum_{\pm,i}\beta_i^\pm,\ m=\sum_\pm\min_i\beta_i^\pm\). At each place the radial width exponent is twice the minimum. In the monic test truncation assigns \(I\) instead of \(L\) to one tangent exponent, so its maximal saving is obtained at the minimum. A nonpositive right side requires
\[
 (B+m)L+mI\ge(3L+I)/2,\qquad m\le B/3,\qquad
 B\ge(9L+3I)/(8L+2I)>9/8 \quad(D\ge1).
 \]
The form covolume exponent is \(T_\ell=2-B-2m\). On the ordered nonnegative width simplex \(\sum t_i\le T_\ell\), \(D_0\le T_\ell/10\), with equality on \(T_\ell(4,4,2,0)/10\) for \(T_\ell\ge0\). For negative \(T_\ell\) the unit allowance has exponent zero. Thus
\[
 B+[2-B-2m]_+/10\ge1/5+9B/10-m/5
 \ge1/5+5B/6\ge91/80.
 \]
The parent maximum of \(D_0\) on \(v+w_4\ge T/4\) is \(3T/32\), by \(u\le3T/8\) and the witness \(T(6,6,3,1)/16\). Open width conditions give the same suprema by perturbation. A cell has normalized two-place surface measure \(\ll N^{-B}\). The full parent times the conjugate sphere has measure \(\asymp N^{\eta-3a}\). Each cell's assigned cost per unit measure has exponent at least
\(\min(91/80,9/8+3T/32)\), including when the smaller of the parent and leaf penalties is used cell by cell. Summing the measures gives (14a) as a lower allowance. Isotropic plus widths \(r\downarrow3/8\) with unrestricted minus place attain the infimum, since \(B=3r,\ m=r\). (7) controls the intermediate levels. Strict comparison is
\[
 \eta<\max\big(7a-51/20,(71a-26)/17\big).
 \]
Both terms are nonpositive at \(a\le51/140\). The first dominates on \(51/140<a\le3/8\). At the boundary \(\eta=0,\ a=51/140\) the computation is \(9/280+1/80=5/112=T/4\). \(\square\)

[PROVED] On the width simplex \(\mathcal T_T=\{t_1\ge u\ge v\ge w_4\ge0,\ t_1+u+v+w_4\le T\}\) let
\[
 M_T(\kappa)=\max_{\mathcal T_T}\min(v+w_4,2\kappa+D_\kappa).
 \]
For \(T>0,\ k=\tfrac23(\eta-b_0)\ge0\),
\[
 \exists\kappa>k:\ M_T(\kappa)<T/4\ \Longleftrightarrow\ k<5T/56.
                                                               \tag{14}
\]
Consequently (4) of H1.02 is the supremal strict window for the prescribed comparisons (6), (7), (14), with \(\eta<a\).

*Proof.* On \(v+w_4\ge T/4\) one has \(u\le3T/8\), giving \(2\kappa+D_\kappa\le\max(2\kappa,7\kappa/4+3T/32)<T/4\) for \(\kappa<5T/56\). Else the slicing entry is strictly smaller. Continuity and compactness give a strict maximum. At \(\kappa_*=5T/56\) take \(t=T(21,21,13,1)/56\). The three class entries in (3) are \(T(4,4,8)/56\). Slicing and \(2\kappa_*+D_{\kappa_*}\) both equal \(T/4\). Adding \(2\kappa\) to every class entry makes each nondecreasing in \(\kappa\). This proves both directions, including equality. Also \(D_0\le2\kappa+D_\kappa\).

For a flag of linear divisors the local rectangular allowance is \(\kappa S_D\). With \(\delta=\eta-b_0\ge0,\ U_D=I[(D+2)\delta+a-1/4]\),
\[
 U_D-(2\delta/3)S_D=I(\delta/3+a-1/4)>0\qquad(a>1/4,\ D\ge1).
 \]
Thus taking finite \(D\) cannot lower the limiting \(\kappa\) in this comparison. Equations (6) and (14a) give the two window constraints, with \(b_0>0\) permitting a longitudinal seed directly. \(\square\)

[PROVED] In the scalar F3 comparison with class allowance \(2k+D_k\), slicing allowance \(v+w_4\) and nonlinear-surface allowance \(T/4\),
\[
 M_T(k)=\begin{cases}
 (T+17k)/10&0\le k\le T/13,\\
 (T+14k)/9&T/13\le k\le T/4,\\
 T/2&k\ge T/4 .
 \end{cases}
 \]
Enlarging the discard exponent beyond (14) cannot increase the scalar rate supremum past \(121/47\), or reach \(8/3\).

*Proof.* For \(k\le T/13\), put \(d=(T-3k)/10\ge k\). The node inequality \(3k+10D_k\le T\) when \(D_k>0\) gives \(M_T(k)\le2k+d\). Take \(t_1=u=k+4d,\ v=k+2d,\ w_4=0\). Then \(D_k=d,\ v+w_4\ge 2k+d\), giving equality. For \(k\ge T/4\), \(v+w_4\le T/2\) with equality at all widths \(T/4\), and \(2k\ge T/2\). For \(T/13\le k<T/4\) let \(X=(T+14k)/9\), \(V=v+w_4\). If \(V<X\), slicing gives \(<X\). If \(V\ge X\), then \(u\le(T-X)/2,\ 2k+(u-k)_+/4\le X\), using \(2k\le X\). For the reverse bound take
\[
 t_1=u=(T-X)/2,\qquad v=\max(X/2,(u+k)/2),\qquad w_4=X-v .
 \]
Here \(k\ge T/13\) gives \(X\ge(u+k)/2\), and \(k<T/4\) gives \(X\le T/2,\ u\ge k,\ v\le u\). The third entry of (3) is \(\ge X-2k=(u-k)/4\), and the second is \(\ge(u-k)/4\). Therefore \(M_T(k)=X\). For the packet parameters \(T-4k=(a+\eta)/3>0\) when \(k=2(\eta-b_0)/3\). Below the outer crossing the stipulated nonlinear allowance is \([T]_+/4\) (at isotropic widths the quartic exponent is \(T/4\) for \(T\ge0\)). Above it the discard allowance is at least \(X\) by (14), even with an arbitrarily fine seed. The two total exponents
\[
 a-\eta+[T]_+/4,\qquad a-\eta+X
 \]
are decreasing and increasing, respectively, the latter with slope \(10/27\). For \(1/4<a<27/41\) the untruncated affine lines meet at \(\eta=d(a)\) with \(T(d(a))=28(4a-1)/67>0\) and value \(g(a)\). If \(d(a)<0\), the increasing line alone on \(\eta\ge0\) is \(\ge g(a)\), also for \(a\le1/4\) by affine continuation. For \(a\ge27/41\), the minimum of the decreasing allowance under \(\eta\le a\) is \((1-a)_+/2\ge g(a)\). Hence the assigned total exponent is \(\ge g(a)\) on every scale, before depth splitting or covering.

For \(s=47/121,\ a\le s\), \(g(a)\ge g(s)=s\). For \(a>s\), \(g(a)-F_s(a)=(74/47-54/67)(a-s)>0\). By the crossing computation of \(04\), no such scalar assignment gives \(\inf\ell_c<s\). At the critical scale
\[
 (a,\eta,T,k)=(47/121,7/121,28/121,5/242),\qquad
 (t_1,u,v,w_4)=(21,21,13,1)/242,\qquad
 v+w_4=2k+D_k=T/4=7/121 .
 \]
Equality for (12) gives the claimed supremum. At \(a=3/8\),
\[
 (\eta,T/4,a-\eta+T/4)=(15/536,7/134,107/268),\qquad
 107/268-3/8=13/536 .
 \]
For \(5/16<a\le3/8\), \(g(a)\ge107/268\). Above \(3/8\), \(g(a)-F_{3/8}(a)=(173a/3-20)/67>0\). Also \(8/3-121/47=13/141\). \(\square\)

[OPEN] For \(X=C,U\) separately, with \(F_s\) of \(04\),
\[
 \exists c\in(5/16,1),\ \epsilon>0:\quad
 \limsup_{j\to\infty}j^{-1}\log_2\max(1,X_j(2^{-cj}))
 \le F_{3/8}(c)-\epsilon .
 \]
At \(c=3/8\) this inequality requires a saving \(\ge13/536+\epsilon\) from (12). The witnesses for \(M_T(k)\) belong to the real simplex \(\mathcal T_T\). An arithmetic lower bound would require a sequence of occupied shell packets with a lower bound on their cardinalities.
