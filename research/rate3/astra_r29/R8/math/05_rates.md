[PROVED] Let \(\mathfrak R_{\rm all}\) consist of the positive \(\alpha\) satisfying 04(4) with \(A_\alpha,L_\alpha\) independent of grid, round and process. Then
\[
 (0,1548/613)\subseteq\mathfrak R_{\rm all},\qquad
 \bar T_i\ge(1548/613)(B-m\,o(L))\quad(1\le i<r).
\]

\(\mathit{Proof.}\) Set \(P=(3-b)/4,\ q=1-b,\ s_b=P/(1+q)\). For \(b=65/226\),
\[
 3/8<s_b=613/1548<2/5,\qquad g_b(s_b)=s_b .
\]
Apply 03(1) at this fixed scale, then 04(4). \(\square\)

[CONDITIONAL: S4al] \(\displaystyle (0,28/11)\subseteq\mathfrak R_{\rm all},\qquad
 \bar T_i\ge(28/11)(B-m\,o(L))\quad(1\le i<r).\)

\(\mathit{Proof.}\) At \(b=1/4,\ g_b(a)=11/16-3a/4\), the diagonal is \(a=11/28\in(3/8,2/5)\). Apply the S4al implication in 03 and 04(4). \(\square\)

[PROVED] For \(0\le b<1/3\) let \(f_b(c)=1-(5-b)c/3\) on \(0<c\le3/8\) and \(f_b(c)=P-qc\) on \(3/8<c<1/2\). The supremum for the scalar cost-information deduction from these exponents, nesting, depth splitting and covers is
\[
 \frac1{s_b}=\frac{4(2-b)}{3-b}\le\frac83 .                         \tag{1}
\]

\(\mathit{Proof.}\) At \(c=s_b\in[3/8,2/5)\), \(f_b(c)=c\), including \(b=0\) on the lower branch. This gives all strict rates by 04. For the reverse inequality let
\[
 M(n,L)=\max\{1,2^{n-2L},2^{Pn-qL}\},\qquad n\in\mathbb N_0,\quad L\ge0 .
\]
Its three depth slopes belong to \([0,1]\) and its aperture slopes to \([-2,0]\). Thus \(M(n,0)=2^n\), it satisfies both monotonicities, and
\[
 M(n,L)\le 2^{n-j}M(j,L),\qquad M(n,L)\le 2^{2(L'-L)_+}M(n,L') .
\]
At \(c\ge3/8,\ P-qc-(1-2c)=(1+b)(c-1/4)>0\). At \(c\le3/8\) the lower branch meets \(P-qc\) at \(3/8\) and has smaller slope, while \((5-b)/3<2\). Hence \(M(n,cn)\le2^{nf_b(c)}\). Set \(L=\lfloor s_b n\rfloor\). At this aperture use one zero-cost symbol and \(2^L-1\) symbols of cost \(n\). Their cumulative counts at every depth \(j\) are \(\le M(j,L)\), since \(Pn-qL\ge L\). For the uniform symbol \(A=W\),
\[
 I(A;W)=L,\qquad \mathbb E k=n(1-2^{-L}),\qquad
 I\le\alpha^{-1}\mathbb E k+O_\alpha(1)\ \Longrightarrow\ s_b\le1/\alpha .
\]
Constant factors in scalar bounds do not affect this construction or its limiting slope. Finally \(8/3-1/s_b=4b/(3(3-b))\). \(\square\)

[PROVED] For \(1/3<s<1\), the criterion 04(3) on a nonempty family of exponents yields a strict rate \(>1/s\) exactly when
\[
 \exists c\in I:\ f(c)<F_s(c),\qquad
 F_s(c)=\begin{cases}s&c\le s,\\1+c-c/s&c>s.\end{cases}             \tag{2}
\]
The exact-shell bound gives
\[
 \#\mathcal W_n\ge3\cdot2^{n-1}\ (n\ge1),\quad
 U_n(r)\ge3\cdot2^{n-1}m(r),\quad f(c)\ge1-2c .
\]
In particular \(f(c)<3/8,\ c\le3/8\) requires \(c>5/16\).

\(\mathit{Proof.}\) The condition is \(\inf_c\ell_c<s\), equivalently \(H_c(s)<s\) at some \(c\). At \(c\le s\) this is \(f(c)<s\). At \(c>s\) the threshold is \(\max(1+c-c/s,3s-2c)=1+c-c/s\), since the difference is \((c-s)(3-1/s)>0\).

In the Pauli rotation representation let \(A_i=R_i(\pi/4)\), \(v_i=(1,1,1)^T-e_i\). The \(2\)-by-\(2\) rotation block gives \(\sqrt2 A_i\equiv v_i v_i^T\bmod(\sqrt2)\) over \(O/(\sqrt2)=\mathbb F_2\). Distinct axes have \(v_i^T v_j=1\) there. For any sequence with consecutive axes distinct,
\[
 (\sqrt2)^n A_{i_1}\cdots A_{i_n}\equiv v_{i_1}v_{i_n}^T\ne0 .
\]
The unique zero row identifies the first axis. Cancel and iterate to recover the sequence. A representation with fewer than \(n\) costly gates has zero residue at this scaling, as the intermediate Cliffords are signed permutations. The \(3\cdot2^{n-1}\) sequences thus represent distinct words of minimum cost \(n\). For Haar \(g\), every fixed word is in \(gT_r(H)\) with probability \(m(r)\). The maximum is at least the mean. At \(r=2^{-cn}\) take logarithms, divide by \(n\) and pass to the limit, using 04(1). \(\square\)

[PROVED] For the array of (1), \(M(n,0)=2^n<(3/2)2^nm(1)=(9/8)2^n\), whereas
\[
 \widehat M(n,L)=\tfrac32 M(n,L)\ge3\cdot2^{n-1}m(2^{-L})\qquad(L\ge0,\ n\ge1).
\]

\(\mathit{Proof.}\) Use \(M(n,L)\ge2^{n-2L}\) and \(m(r)\le r^2\). Multiplication by \(3/2\) preserves the two homogeneous comparisons and changes \(n^{-1}\log_2 M\) by \(n^{-1}\log_2(3/2)\). \(\square\)
