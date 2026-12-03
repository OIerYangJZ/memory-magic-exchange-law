[PROVED] \(\mathbf{R1}\).
\[
 \mathcal P_T=\{t_1\ge u\ge v\ge w\ge0:t_1+u+v+w\le T\},\quad
 T>0,\quad 0\le k\le T/4,\quad \delta=v-w .
\]
\[
 \max_{\mathcal P_T}\{\min(v+w,\,2k+D_k)-\delta\}=(T+20k)/12 .
\]
*Proof.* For \(D_k>0\), \(u\ge k+4D_k,\ v\ge k+2D_k\), whence
\[
 4k+12D_k\le2u+2v\le T+\delta,\qquad
 2k+D_k-\delta\le(T+20k-11\delta)/12 .
\]
For \(D_k=0\) use \(4k\le T\). Take \(t_1=u=(T-k)/3,\ v=w=(T+2k)/6\). Then \(D_k=(T-4k)/12\) and \(2v-(2k+D_k)=(T-4k)/4\ge0\). Strict comparison with \(T/4\) is equivalent to \(k<T/10\). At equality \(D_k>0,\ \delta=0,\ t_1=u,\ u=k+4D_k,\ v=k+2D_k\) are necessary, giving \((3,3,2,2)T/10\). For \(\mathbf{M4}\), in units of \(1/536\), \((T,k,D_k,v+w,2k+D_k,\delta)=(112,10,8,28,28,24)\). The bin contribution exponent for the terminal \(28/536\) is \((186+28-24)/536=95/268\). \(\square\)

[PROVED] \(\mathbf{R2}\) (I8.05 (4)–(6)). Put
\[
 a_0=381/1040,\quad a_1=27/64,\quad a_2=9/20,\quad
 a_0\le a<a_2,\quad b_0=2a-3/4,\quad \eta_\#=(25a-9)/11,\quad
 \eta_*=\min(\eta_\#,a/3).
\]
For \(\max(0,b_0)<\eta<\eta_*\), \(k=2(\eta-b_0)/3\),
\[
 0<T=2-5a+3\eta<4d,\quad 3\eta<a,\quad
 k<T/10\ \Longleftrightarrow\ \eta<\eta_\#,\quad d=1/2-a.
                                                                    \tag{4}
\]
For \(a\le3/8\),
\[
 \eta_\#\le7a-51/20,\qquad E=\eta+3(3/8-a)+1/80<T/4.             \tag{5}
\]
For any width bin of mesh \((\log N)^{-1/2}\) with representative \((v,w)\),
\[
 \#J_{\rm bin}\le N^{a-\eta-\delta_d+o(1)},\qquad
 \delta_d=(\min(v,d)-w)_+,\qquad 2k+D_k-\delta_d\le T/4+o(1).
                                                                    \tag{6}
\]

*Proof.* \(\eta_\#-b_0=3(a-1/4)/11>0,\ a/3-b_0=3/4-5a/3>0,\ \eta_\#>0\).
At \(\max(0,b_0)\) the width sum is \(2-5a\) for \(a\le3/8\) and \(a-1/4\) otherwise, both positive. Direct subtraction gives
\[
 T-10k=(25a-9-11\eta)/3,\qquad 4d-T=a-3\eta,\qquad
 (7a-51/20)-\eta_\#=(1040a-381)/220,\qquad
 T/4-E=(7a-51/20-\eta)/4\quad(a\le3/8).
\]
The interval count follows from \(\mathbf{P5}\) including \(v>d\). Only bounded constants in \(H,L\) and the mesh error are lost. Truncating each \(t_i\) below at zero costs \(O(1/\log N)\). Suppress these errors. If \(v\le d\), use the upper bound on \(2k+D_k-\delta\) from \(\mathbf{R1}\). If \(v>d\) and \(D_k>0\), then
\[
 3k+10D_k+w\le 2u+v+w\le T,\quad
 2k+D_k\le T/10+17k/10-w/10\le T/4+(T/5-w)/10
 \le T/4+(d-w)_+ .
\]
Indeed \(T/5<d\). For \(D_k=0\) use \(2k<T/5\). \(\square\)

[PROVED] \(\mathbf{R3}\). Let \(C_j(\rho)=\sup_x\#(D_j\cap B(x,\rho))\) for the parity-ball states of depth \(j\), and \(U_j(\rho)=\sup_{G_1,G_2}\#\{W:t_{\min}(W)=j,\ d_{\rm proj}(W,G_1 H G_2)\le\rho\}\) for the projective rotation subgroup \(H\). For each fixed \(a,c>0\),
\[
 \max(1,C_j(cN^{-a}),U_j(cN^{-a}))\le N^{f(a)+o(1)},\quad
 f(a)=\begin{cases}
 1-619a/381,&0<a\le381/1040,\\
 (31-36a)/44,&381/1040\le a\le27/64,\\
 1/2-a/3,&27/64\le a\le9/20,\\
 11/16-3a/4,&9/20\le a\le1/2,\\
 5/16,&1/2\le a\le3/2,\\
 0,&a>3/2.
 \end{cases}
\]
\[
 f(3/8)=35/88=3/8+1/44=107/268-9/5896,\qquad
 f(31/80)=31/80,\qquad f(2/5)=83/220=2/5-1/44.
\]

*Proof.* For \(a_0\le a<a_2\), fix \(\eta\) as in \(\mathbf{R2}\) and partition the phase circle of any based real plane at scale \(B\). Each full-rank bin contributes off the selected hyperplanes at most
\[
 N^{a-\eta-\delta_d+\max(T/4,\,2k+D_k,\,E)+O(h)+o(1)}
 \le N^{a-\eta+T/4+O(h)+o(1)}
\]
by \(\mathbf{C5},\mathbf{R2}\). There are \(N^{o(1)}\) bins. Every deficient packet is assigned one hyperplane. At fixed \(h\) all hyperplanes together contribute \(N^{a-\eta+T/4+o(1)}\) by \(\mathbf{S5}\). Rescaling each equation by doubling the numerators preserves its count. Take \(\limsup_{j\to\infty}\log_N\), then \(h\downarrow0\), then \(\eta\uparrow\eta_*\). The exponent is
\[
 a-\eta_*+(2-5a+3\eta_*)/4=1/2-a/4-\eta_*/4 .
\]
The equality \((25a-9)/11=a/3\) is \(64a=27\), yielding the two middle branches up to \(a_2\). By the signed lifting in Appendix E and F3, each cap state has a representative \(q\) with \(qk\bar q\) in that cap. For center \(gk\bar g\) and fibre plane \(\Pi=g\langle1,k\rangle\), \(2|P_{\Pi^\perp}q|=|qk\bar q-gk\bar g|\) by decomposing \(\bar gq\) in \(\langle1,k\rangle\oplus\langle i,j\rangle\). For a projective coset use the two-sided lift \(g_1\exp(k\mathbb R)g_2\). Projective distance \(\le cN^{-a}\) implies transverse distance \(\le cN^{-a}\). Distinct states or distinct words have disjoint representing lifts within the respective count.

At \(a_0\) the exponent is \(421/1040\). At smaller \(a\) take \(m=(a/a_0)j+O(1)\), \(m\equiv j\bmod2\), \(a_0m\le aj\). F3 cap depth splitting and G1 coset depth splitting cost \(O(2^{j-m})\) times the uniform depth-\(m\) count at the larger aperture \(c2^{-a_0m}\). This gives \(1-(1-421/1040)a/a_0\). On \([a_2,1/2)\) the supplied G1.03 estimate with the supplied S4al gives \(11/16-3a/4\) for the signed tube. The two expressions at \(a_2\) equal \(7/20\). Aperture nesting and the limit from below at \(1/2\) give \(5/16\) for \(a\ge1/2\). For \(a>3/2\), every three-fold wedge of differences of doubled numerators in a common full tube has first-place norm \(O(R_+^3N^{-a})\) since the term with three factors in \(\Pi\) vanishes. The conjugate norm is \(O(R_-^3)\). Every minor has absolute integral norm \(O(N^{3/2-a})<1\) eventually, so the sample lies in one real affine two-plane and E5 applies. Substitution gives the special values. \(\square\)

[PROVED] \(\mathbf{R4}\). In the canonical-sharing model of \(\mathrm{thm{:}rate52}\), put
\[
 K_0=Q-1,\quad L=\log_2(1/\varepsilon),\quad
 \mathcal B=(1-2\delta)m\log_2 K_0-2m h_2(\delta)-S,\qquad s=31/80 .
\]
For every \(0<\alpha<80/31\), uniformly in all \(r\ge2\) and \(1\le i<r\), for \(L\ge L_\alpha\),
\[
 \bar T_i\ge\alpha(\mathcal B-m A_\alpha),\quad A_\alpha=O_\alpha(1),\qquad
 \bar T_{\rm pre}\ge (r-1)\alpha(\mathcal B-m A_\alpha).
\]
At \(\alpha=80/31\) the same bounds hold with \(A(L)=o(L)\).

*Proof.* \(f(s)=s\). For \(\lambda=1/\alpha\ge s\) take \(j_*=\lceil\lambda^{-1}\log_2 K_0\rceil\). The grid condition gives \(\log_2 K_0\le L+O(1)\). For \(j\le j_*\), \(sj\le L+O(1)\). Uniformly for each successful conditioned round context, the support is in a single coset tube by F1/G1. Its cumulative count through depth \(j\) is bounded by
\[
 n(j)\le1+\sum_{b=0}^j U_b(C2^{-sb})\le 2^{sj+o(j)+O(1)}
\]
using \(\mathbf{R3}\). The truncated Gibbs sum satisfies
\[
 Z_\lambda=\sum_{j=0}^{j_*}n(j)2^{-\lambda j}
 \ll_\lambda 1\quad(\lambda>s),\qquad
 \log_2 Z_s\le O(1)+\log_2(j_*+1)+\max_{j\le j_*}|o(j)|=o(L).
\]
Writing \(k=t_{\min}(W)\), on the upper branch of positive probability,
\[
 I(A;W\mid k>j_*)\le\log_2 K_0\le\lambda j_*\le\lambda\mathbb E[k\mid k>j_*].
\]
On the lower branch the entropy bound follows by normalizing the weights \(2^{-\lambda t_{\min}(W)}\). Split with one indicator bit. Thus \(I(A;W)\le\lambda\mathbb E t_{\min}(W)+1+\log_2 Z_\lambda\) in the successful context. The checked round implication G1.04 (or the Gibbs and snapshot inequalities of \(\mathrm{thm{:}rate52}\)) then gives \(\mathcal B\le\lambda\bar T_i+m(1+\log_2 Z_\lambda)\). Sum over \(i\). When \(r=2\), \(\bar T_{\rm pre}=\bar T_1\). \(\square\)

[PROVED] \(\mathbf{R5}\). For the scalar Gibbs, depth, nesting and codimension-two covering comparisons applied to \(f\), the rate supremum for caps and for cosets is \(80/31\). For the scalar packet comparison with base charge \(T_+/4\), discarded charge \(\min(v+w,2k+D_k)\), and phase deduction \(v-w\) on discards, the optimized exponent over \(0\le\eta\le a\) is \(\ge g(a)=(31-36a)/44\), even at zero seed cost. Equality holds at \(a=3/8,31/80\) with zero seed cost, and the resulting rate supremum with the indicated comparisons is \(80/31\).

*Proof.* For \(k'=2(\eta-2a+3/4)/3,\ k=(k')_+\) one has \(T-4k'=(a+\eta)/3\). For \(T\ge0\), \(k\le T/4\), and \(\mathbf{R1}\) gives total charge
\[
 a-\eta+\max\{T/4,(T+20k)/12\}.
\]
For \(T<0\) the base charge gives \(a-\eta\) and \(k'<0\). In either case the charge is at least
\[
 \max\{1/2-a/4-\eta/4,\ 1-59a/36+13\eta/36\}.
\]
The two affine functions intersect at \(\eta=(25a-9)/11\) with value \(g(a)\). Their slopes have opposite signs. At the two specified scales \(k=T/10\), and \(\mathbf{M6}\) realizes the maximizing widths to \(o(1)\) on a proportion \(1-o(1)\) of form-lattice phases.

Let \(s=31/80\). On \((0,1)\), \(f(c)\ge g(c)\) by the branch endpoints and slopes. For \(c\le s\), \(g(c)\ge s\). For \(s<c<1\),
\[
 g(c)-[1-(1/s-1)c]=(49/31-9/11)(c-s)>0 .
\]
Thus the strict improvement test in G1.05 (2) fails for both profiles. For \(c\ge1\), the two candidates from depth and covering at \(s\) are at least \(1-s\) and \(2(1-s)\), both \(>s\).

Explicitly, put
\[
 M(n,L)=\max\{1,2^{n-2L},2^{31n/44-9L/11}\},\qquad n,L\ge0 .
\]
Its depth slopes lie in \([0,1]\), its aperture slopes in \([-2,0]\). Thus \(M(n,L)\le2^{n-j}M(j,L)\) for \(0\le j\le n\), and \(M(n,L)\le2^{2(L'-L)_+}M(n,L')\). All branches of \(f\) dominate \(0,1-2c,g(c)\). The scalar packet charge does also, since it is nonnegative and its increasing affine entry is \(\ge1-59c/36\). Hence \(M\) satisfies every profile constraint and every iteration of the comparisons. At \(L=\lfloor ns\rfloor\), \(M(n,L)\ge2^L\). At this scale give one symbol cost 0 and \(2^L-1\) symbols cost \(n\). All cumulative counts obey \(M\). For uniform identical input and output, \(I=L\) and \(\mathbb E k=n(1-2^{-L})\). An inequality \(I\le\mathbb E k/\alpha+O_\alpha(1)\) forces \(\alpha\le1/s\). The opposite supremum inequality follows from \(\mathbf{R4}\) and equality of the packet charge at \(s\).
\[
 80/31-121/47=9/1457,\qquad 8/3-80/31=8/93 .
\]
\(\square\)

[PROVED] \(\mathbf{R6}\). For \(8\mid j\), the two supplied positive controls and every positive phase lift satisfy
\[
 \mu(\{k\})\in\{\sqrt N,\ 1+3c'\sqrt N/(j+3)\},\quad 0<c'<1,\qquad
 \widetilde\mu(\langle1,k\rangle_{\mathbb R}\cap S^3)=\mu(\{k\})\ge N^{1/2-o(1)}.
\]
*Proof.* Use the given F3 pole masses and \(qk\bar q=k\iff qk=kq\iff q\in\langle1,k\rangle\) on \(S^3\). A cap containing the pole and a tube containing its fibre have these lower bounds. Both \(f(3/8),f(31/80)<1/2\). \(\square\)

[OPEN] \(\mathbf{R7}\). For each \(X=C,U\), decide
\[
 \exists c\in(5/16,1),\ \epsilon>0:\quad
 \limsup_{j\to\infty}j^{-1}\log_2\max(1,X_j(2^{-cj}))
 \le\begin{cases}3/8-\epsilon,&c\le3/8,\\1-5c/3-\epsilon,&c>3/8.\end{cases}
\]

[PROVED] \(\mathbf{R8}\). At \(c=3/8\) the additional exponent saving in \(\mathbf{R7}\) is \(f(3/8)-(3/8-\epsilon)=1/44+\epsilon\). \(\square\)
