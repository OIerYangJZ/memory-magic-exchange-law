[PROVED] In the fixed-degree determinant and bounded-divisor pruning comparisons (1)–(7), (C2), the nonnegative longitudinal base stops at \(a=3/8\); the refined base with the assigned worst-case leaf allowances has positive window exactly for \(a>51/140\) on \(a\le3/8\). For every \(a>51/140\), (4) is the supremal strict window of these comparisons with packet target \([T]_+/4\).

*Proof.* At \(b=0,\ a=3/8\), (1) has exponent \(I/8>0\); at \(b\ge0,\ a<3/8\) it is larger. At \(a=3/8,\ b<0\) it equals \(bL+I/8\), negative as soon as \(b<-1/(4(D+1))\). For \(b<0,\ a\le3/8\) the exact finite-degree condition is \(b<4a-3/2-(1-2a)/(D+1)\). Thus the failure at \(3/8\) concerns only the unrefined base.

For the refined base, at the two embeddings let the three tangent exponents of a bounded-slope spherical product chart be \(\beta_i^\pm\ge0\), \(B=\sum\beta_i^\pm,\ m=\sum_\pm\min_i\beta_i^\pm\). With the radial width from the square of the largest tangent width, the greatest column saving truncates a tangent of minimum exponent at each place. A nonpositive shell determinant exponent requires
\[
 (B+m)L+mI\ge(3L+I)/2,\quad m\le B/3,\quad
 B\ge(9L+3I)/(8L+2I)>9/8.
\]
The cell covolume exponent in (2) is \(T_\ell=2-B-2m\) by multiplying the eight widths. In the numerical width simplex the worst proper-cut exponent (C2) at \(\kappa=0\) is \([T_\ell]_+/10\) for nonnegative \(T_\ell\), attained at \((t_1,u,v,w_4)=T_\ell(4,4,2,0)/10\); arbitrarily small positive perturbations of the fourth width give the same supremum. For negative \(T_\ell\) the scalar allowance per cell is at least one. Hence the infimum of the geometric subdivision cost plus this local loss satisfies
\[
 B+[2-B-2m]_+/10\ge 1/5+9B/10-m/5
 \ge 1/5+5B/6\ge91/80 .
\]
Isotropic first-place widths with exponent \(r\downarrow3/8\) and unrestricted conjugate width attain the infimum. In a full parent the volume is \(\asymp N^{\eta-3a}\); a product cell has normalized two-place surface measure \(O(N^{-B})\). Therefore the sum of these assigned allowances over any such cover has exponent at least \(\eta-3a+91/80\), by summing the cell measures. With the parent bound allowed as well, the worst parent cut penalty on \(v+w_4\ge T/4\) is \(3T/32\), approached at \(t_1=u=3T/8,\ v=3T/16,\ w_4=T/16\); the strengthened \(v/2\) entry gives the same value. Taking the smaller of the parent and leaf penalties in this comparison changes the least allowance exponent to
\[
 \eta+3(3/8-a)+\min(1/80,3T/32).
\]
Indeed \(B\ge9/8\) separately bounds the parent alternative, and the isotropic limiting subdivision attains both lower bounds. This is the scalar comparison with separately maximized parent and leaf widths. Its strict inequality against \(T/4\) requires
\[
 \eta<\max\{7a-51/20,(71a-26)/17\}.
\]
For \(a\le51/140\) both entries are nonpositive, and on \(51/140<a\le3/8\) the first is larger. The equality base at \(a=51/140,\ \eta=0\) has local loss \(1/80\), subdivision exponent \(3/8\cdot3-3a=9/280\), and target \(T/4=5/112\). Their sum is \(5/112\). These lower bounds concern the sum of assigned allowances; (7) realizes it through the intervening levels.

For the outer comparison put \(\delta=\eta-b_0\ge0,\ k=2\delta/3,\ q_*=T/4>0\). For a width vector in (2) omit its \(o(1)\), and use \(D_\kappa=d'_\kappa\) of (C2). Then
\[
 \exists\kappa>k:\quad
 \max_{\sum t_i\le T}\min\{v+w_4,\,2\kappa+D_\kappa\}<q_*
 \quad\Longleftrightarrow\quad k<5T/56 .                            \tag{14}
\]
For sufficiency take \(\kappa<5T/56\). On \(v+w_4\ge q_*\) one has \(u\le3T/8\) so that both \(2\kappa\) and \(7\kappa/4+u/4\) are \(<q_*\); compactness gives strict inequality also in the maximum. At \(k_*=5T/56\) take
\[
 (t_1,u,v,w_4)=(21,21,13,1)T/56,\quad
 v+w_4=q_*,\quad D_{k_*}=T/14,\quad 2k_*+D_{k_*}=q_*.
\]
The function \(2\kappa+D_\kappa\) is nondecreasing, since each entry defining \(D_\kappa\) has slopes at least \(-2\). This proves necessity. By (6), (14) is equivalent to \(\eta<d(a)\). The finite-degree comparison of the two leading bounds becomes equal at \(\kappa=2\delta/3\); even for a flag of hyperplanes the rectangular local exponent is \(\kappa\sum_{l=0}^D l(l+1)^2=\kappa(3D+5)I/2\), while the archimedean exponent (1) is \(I[(D+2)\delta+a-1/4]\). Their difference at equality is \(I(\delta/3+a-1/4)>0\) for \(a>1/4\). Together with \(\eta<a\), (7) and (14) give (4) for the prescribed comparisons. \(\square\)

[PROVED] Allowing a larger discard exponent beyond the outer window in (14), while retaining the F3 residue, slicing and nonlinear-surface allowances, cannot increase the rate \(121/47\). In particular a finer seed at \(a=3/8\) cannot produce a rate above \(8/3\) by these comparisons.

*Proof.* For \(k=2(\eta-b_0)/3\ge 5T/56,\ T>0\), one has \(T-4k=(a+\eta)/3>0\). Set \(X=(T+14k)/9\), and write \(V=v+w_4\). If \(V\ge X\), then \(u\le(T-X)/2\) gives \(2k+(u-k)_+/4\le X\). Equality in the width maximum is attained by
\[
 V=X,\qquad t_1=u=(T-X)/2,\qquad
 v=\max(X/2,(u+k)/2),\qquad w_4=X-v .
\]
Indeed \(T/13\le k<T/4\) implies \(X\le T/2,\ X\ge(u+k)/2,\ u\ge k,\ u\ge v\). Also
\[
 (v-k)_+/2\ge(u-k)/4,\qquad
 (v-k)_++(w_4-k)_+\ge X-2k=(u-k)/4 .
\]
Thus \(2k+D_k=X\). For \(\eta<d(a)\) the assigned exponent per packet is at least \(T/4\) where \(T\ge0\), and at least \(0\) otherwise. The total assignment \(a-\eta+[T]_+/4\) decreases in \(\eta\). Beyond \(d(a)\) the discard assignment gives \(a-\eta+X\) with slope
\[
 -1+(3+28/3)/9=10/27>0.
\]
For \(0<a<27/41\) the two affine functions \(a-\eta+T/4\) and \(a-\eta+X\) meet algebraically at \(\eta=d(a)\), where their common value is \(g(a)=(47-54a)/67\). If \(d(a)<0\), every admissible \(\eta\ge0\) is already on the increasing branch. For \(a\ge27/41\) the constraint \(\eta\le a\) gives the lower allowance \((1-a)_+/2\ge g(a)\). These inequalities are for the assigned exponents in the comparison.

In particular the best possible outer comparison at \(a=3/8\) has \(\eta=15/536,\ T/4=7/134\) and total \(107/268=3/8+13/536\). For \(5/16<a\le3/8\) it gives at least \(g(a)\ge107/268\). For \(a>3/8\), \(g(a)-(1-5a/3)=(173a/3-20)/67>0\). Thus even zero initial subdivision loss leaves the terminal F3 pruning comparison above \(F_{3/8}\). The optimizer of (12) is \(47/121\), and \(8/3-121/47=13/141>0\). \(\square\)

[OPEN] For \(s=3/8\), \(F_s(c)=s\) on \(0<c\le s\), \(F_s(c)=1-5c/3\) on \(s<c<1\), determine whether
\[
 \exists\,c\in(5/16,1),\ \epsilon>0:\quad
 \limsup_{j\to\infty}j^{-1}\log_2\max(1,C_j(2^{-cj}))\le F_s(c)-\epsilon ,
\]
and whether the same inequality holds for \(U_j\), uniformly over all coset tubes. At \(c=3/8\) the required further saving over (12) is \(13/536+\epsilon\) in the exponent. A strict improvement of the actual exchange rate beyond \(8/3\) for \(r=2\), and for all \(r\ge2\), remains open.
