[PROVED] Let \(T>0,\ 0\le k\le T/4\), and put
\[
 \mathcal P_T=\{t_1\ge u\ge v\ge w\ge0:t_1+u+v+w\le T\},\quad
 D_k=\min\{(u-k)_+/4,(v-k)_+/2\},\quad \delta=v-w.
\]
The phase-weighted terminal comparison has exact value
\[
 \max_{\mathcal P_T}\big(\min(v+w,\,2k+D_k)-\delta\big)
 =\frac{T+20k}{12}.
 \tag{1}
\]
Consequently its strict discard window for an allowance \(T/4\) is \(k<T/10\).

*Proof.* For \(D_k>0\), \(u\ge k+4D_k,\ v\ge k+2D_k\). Thus \(4k+12D_k\le2u+2v\le T+\delta\). For \(D_k=0\) one has \(2k\le(T+20k)/12\). In particular,
\[
 2k+D_k-\delta\le (T+20k)/12.
\]
Take \(t_1=u=(T-k)/3,\ v=w=(T+2k)/6\). Then \(D_k=(T-4k)/12\) and \(2v-(2k+D_k)=(T-4k)/4\ge0\). This proves (1), including equality in the window test at \(k=T/10\). At this endpoint the maximizing widths are \((3,3,2,2)T/10\). By 04_models they occur, to \(o(1)\), at a proportion \(1-o(1)\) of phases of an integral-form Hopf lattice at each of the two parameter pairs \((a,\eta)=(3/8,3/88),(31/80,1/16)\).

At the former H1 endpoint \((a,\eta)=(3/8,15/536)\) the H1 and H2 terminal vector \((42,42,26,2)/536\) has \(\delta=24/536\). Its unsummed terminal allowance is \(T/4\), whereas its contribution after summing the width bin has exponent at most \(a-\eta+T/4-24/536\). By 01_phase and 04_models the exceptional phase proportion \(N^{-24/536+o(1)}\) is attained by the form lattices. The equality concerns counts of frames. \(\square\)

[PROVED] Set \(N=2^j\), \(C_j(e)=\sup_x\#(D_j\cap B(x,e))\). Let \(U_j(e)\) denote the supremum, over all projective rotation cosets \(G_1HG_2\), of the number of words of minimum cost \(j\) at distance at most \(e\) from the coset. For every fixed \(a>0,\ d_0>0\), uniformly over the respective centres,
\[
 \max\big(1,C_j(d_0N^{-a}),U_j(d_0N^{-a})\big)\le N^{f(a)+o(1)},
 \qquad
 f(a)=
 \begin{cases}
 1-619a/381,&0<a\le381/1040,\\
 (31-36a)/44,&381/1040\le a\le27/64,\\
 1/2-a/3,&27/64\le a\le9/20,\\
 11/16-3a/4,&9/20\le a\le1/2,\\
 5/16,&1/2\le a\le3/2,\\
 0,&a>3/2 .
 \end{cases}                                                     \tag{2}
\]
In particular
\[
 f(3/8)=35/88=3/8+1/44=107/268-9/5896,\qquad
 f(31/80)=31/80,\qquad f(2/5)=83/220=2/5-1/44.
 \tag{3}
\]

*Proof.* For \(381/1040\le a<9/20\) put
\[
 \eta_\#=(25a-9)/11,\quad \eta_*=\min(\eta_\#,a/3),\quad
 d=1/2-a,\quad b_0=2a-3/4,\quad k=\tfrac23(\eta-b_0)_+,\quad
 T=2-5a+3\eta .
\]
Here \(\eta_*>\max(0,b_0)\), since \(\eta_\#-b_0=3(a-1/4)/11>0\), \(a/3>b_0\), and \(\eta_\#>0\). Fix \(\max(0,b_0)<\eta<\eta_*\) sufficiently close to \(\eta_*\). Then \(T>0\), and
\[
 k<T/10\ \Longleftrightarrow\ \eta<\eta_\#,\qquad
 T<2-4a=4d,\qquad 3\eta<a .
 \tag{4}
\]
Since \(T\) increases in \(\eta\), positivity follows already at \(\max(0,b_0)\), where \(T=2-5a>0\) if \(b_0\le0\) and \(T=a-1/4>0\) otherwise. For \(381/1040\le a\le3/8\),
\[
 \eta_\#\le 7a-51/20,\qquad
 \eta+3(3/8-a)+1/80<T/4.
 \tag{5}
\]

Consider the doubled signed integral shell of 02_packets over an arbitrary tube. Partition phase into equal intervals of lengths \(\asymp N^{-a+\eta}\). All constant aperture and length factors only change the width bounds by fixed factors. In the full-rank packets bin the four exponents with mesh \((\log N)^{-1/2}\). There are \(N^{o(1)}\) bins by 01_phase, (1). Within a bin omit \(o(1)\) errors. By 01_phase, (2), its number of intervals is
\[
 \le N^{a-\eta-\delta_d+o(1)},\qquad
 \delta_d=(\min(v,d)-w)_+ .                                       \tag{6}
\]
Indeed use \(H\) a fixed small multiple of \(N^{\min(v,d)-o(1)}\), \(L\) a fixed large multiple of \(N^{w+o(1)}\). Counting all intervals suffices when \(L\) is comparable to or larger than \(H\). The nonnegative truncations of the row exponents change their sum by \(O(1/\log N)\).

For \(v\le d\), (1)'s upper-bound proof, even without taking the two-coordinate minimum, gives \(2k+D_k-\delta_d\le T/4\) by (4). For \(v>d\) and \(D_k>0\), use \(2u+v+w\le T\) to get \(10D_k+3k+w\le T\). Hence
\[
 2k+D_k\le T/10+17k/10-w/10
 \le T/4+(T/5-w)/10
 \le T/4+(d-w)_+ .
\]
Here \(T/5\le d\) by (4). For \(D_k=0\), \(2k\le T/5\). Thus (2) of 02_packets, (5) and (6) bound the total outside the chosen hyperplanes by
\[
 N^{a-\eta+T/4+O(h)+o(1)}.
\]
Each deficient packet contributes only its containing hyperplane. For the hyperplanes of all packets together apply (1) of 03_sections with \(A=4a,\ \xi=4\eta,\ R=\sqrt{n_j^+}\asymp N^{1/4}\). Its hypotheses follow from (4), and \((8-5A+3\xi)/4=T\). At fixed mesh \(h\) the list size per interval is bounded independently of \(j\). The section sum is \(N^{a-\eta+T/4+o(1)}\). Take \(\limsup_{j\to\infty}\log_N\) before \(h\downarrow0\), then let \(\eta\uparrow\eta_*\). This proves the shell bound with exponent
\[
 a-\eta_*+(2-5a+3\eta_*)/4
 =1/2-a/4-\eta_*/4 .
\]
The two choices in \(\eta_*\) cross at \(27/64\). Every cap state has a signed shell lift by Appendix E and the checked F3 lifting in 09_rate. Every projective coset has a great-circle lift by G1, 04_exchange, (1), and distance \(O(d_0 N^{-a})\) gives transverse projection \(O(d_0 N^{-a})\). Distinct projective words have disjoint pairs of signed representatives. This proves both estimates on the two indicated branches.

At \(a_0=381/1040\) the exponent equals \(421/1040\). For \(a<a_0\), split at depth \(m=aj/a_0+O(1)\), \(a_0m\le aj\), of the required parity. The checked F3 depth split for \(C_j\) and G1, 04_exchange, (2) for \(U_j\) cost \(O(2^{j-m})\) translated or rotated counts at aperture \(d_0 2^{-a_0m}\). This gives \(1-(1-421/1040)a/a_0\). For \(9/20\le a<1/2\) use checked G1, 03_profile with checked S4al, giving \(11/16-3a/4\) on the entire signed tube. Aperture nesting and \(a\uparrow1/2\) give \(5/16\) at and beyond \(1/2\). For \(a>3/2\), any three differences of doubled numerators in the full tube have first-place three-fold wedge norm \(O(R_+^3 N^{-a})\), since the core has dimension two. Its conjugate has norm \(O(R_-^3)\). Each minor has integral norm \(O(N^{3/2-a})<1\), so every such wedge vanishes. The full tube sample has affine rank at most two, and E5 gives \(N^{o(1)}\). Substitution gives (3). \(\square\)

[PROVED] In the canonical-sharing model of Theorem \(\mathrm{rate52}\) every \(0<\alpha<80/31\) is an exchange rate for \(r=2\) and uniformly for \(r\ge2\). The supremum of the rates certified by (2) with the checked scalar Gibbs, depth and covering comparisons of G1 is exactly \(80/31\).

*Proof.* Put \(s=31/80\), so \(g(a)=(31-36a)/44\) has \(g(s)=s\). Apply checked G1, 04_exchange, (4)–(5) with \(c=s\). Explicitly, for \(\alpha<1/s\), truncate the Gibbs sum at \(j_*=\lceil\alpha\log_2(Q-1)\rceil\). For \(j\le j_*\) and sufficiently large \(L\), \(2^{-L}\ll 2^{-sj}\). Cumulative counts at this scale are \(\le2^{sj+o(j)}\) by summing (2) at smaller depths. The cost-weighted sum through \(j_*\) is \(O_\alpha(1+\sum_{j\ge1}2^{-(1/\alpha-s)j+o(j)})\). Above \(j_*\), alphabet information is at most \(\log_2(Q-1)\le j/\alpha\). The branch indicator costs at most one bit. The checked Gibbs implication gives the assertion in every round. For the converse within these comparisons, (2) has \(f(a)\ge g(a)\) on \(0<a<1\) by its affine branches. For \(a\le s\), \(g(a)\ge s\), and for \(a>s\), \(g(a)>1-(1/s-1)a\) since \(36/44<49/31\). Apply checked G1, 05_rates, (2). For \(c\ge1\) the two candidates at \(s\) in the depth and covering formula are at least \(1-s\) and \(2(1-s)\), respectively, both greater than \(s\). In particular
\[
 \frac{80}{31}-\frac{121}{47}=\frac{9}{1457},\qquad
 \frac83-\frac{80}{31}=\frac{8}{93}.
\]
For \(8\mid j\), the pole masses of \(\widetilde A=2I\) and \(\rho_j\) are \(N^{1/2}\) and \(1+3c'N^{1/2}/(j+3)\), respectively, with \(0<c'<1\), by checked F3, 09_rate. A cap at the pole and, for every positive lift, the tube about its full Hopf fibre contain these masses. The fibre lies in the real two-plane \(\langle1,k\rangle\), so each lifted mass violates the \(N^{o(1)}\) two-plane occupancy used in 02_packets and 03_sections. Both violate (2) at \(3/8\) and at \(31/80\). \(\square\)

[OPEN] Put \(F_{3/8}(c)=3/8\) for \(0<c\le3/8\), \(F_{3/8}(c)=1-5c/3\) for \(3/8<c<1\). For \(X=C\), and for \(X=U\), determine whether
\[
 \exists\,c\in(5/16,1),\ \epsilon>0:\quad
 \limsup_{j\to\infty}j^{-1}\log_2\max\{1,X_j(2^{-cj})\}
 \le F_{3/8}(c)-\epsilon .
\]
At \(c=3/8\) the additional exponent saving over (2) required by this inequality is \(1/44+\epsilon\).

[PROVED] Consider the scalar comparison that charges \(T_+/4\) per packet in exponent for its terminal surface and section allowance, uses the integral two-coordinate and proper-curve allowances in (1) for the discarded points, and subtracts \(v-w\) from their exponent for phase frequency. Over \(\eta\in[0,a]\), even with zero seed cost, its optimized total exponent is at least \(g(a)=(31-36a)/44\). At \(a=3/8\) and \(a=31/80\) this lower assignment is attained. Its rate supremum with G1, 05_rates, (2) is \(80/31\).

*Proof.* Write \(k'=\frac23(\eta-2a+3/4)\), \(k=(k')_+\), so \(T-4k'=(a+\eta)/3\). For \(T\ge0\) one has \(k\le T/4\). By (1) the worst terminal charge including discards and the phase count is
\[
 a-\eta+\max(T/4,(T+20k)/12).
\]
When \(k'=0\) or \(k'<0\), the surface and section charge already dominates the discard entry. For \(T<0\) the charge is \(a-\eta\), and \(T,k'<0\). In either case a lower bound is
\[
 \max\{1/2-a/4-\eta/4,\ 1-59a/36+13\eta/36\}.
\]
The entries decrease and increase, respectively, with \(\eta\). They agree at \(\eta=(25a-9)/11\), where they equal \(g(a)\). This calculation allows even the unrestricted Hopf phase saving for every two-plane. The two equality cases have the positive-density width realizations of 04_models, independently of shell occupancy. The Gibbs comparison follows from the preceding proof and (2). \(\square\)
