[PROVED] With \(B=(1-2\delta)m\log_2(Q-1)-2m h_2(\delta)-S\), define
\[
 \mathfrak R_{\rm all}=\{\alpha>0:\exists A_\alpha,L_\alpha<\infty,\
 \forall L\ge L_\alpha,\ \forall r\ge2,\ \forall\,1\le i<r,\
 \bar T_i\ge\alpha(B-mA_\alpha)\}
\]
in the canonical-sharing model of \(\mathrm{thm{:}rate52}\). Then
\[
 (0,1548/613)\subseteq\mathfrak R_{\rm all},\qquad
 \bar T_i\ge\frac{1548}{613}\big(B-m\,o(L)\big)
 \quad(1\le i<r).
\]

*Proof.* The fixed point of \(g_b\) is \(s_b=(3-b)/(4(2-b))\).
For \(b=65/226\), \(3/8<s_b=613/1548<2/5\).
By \(03\), (1), \(U_j(2^{-s_b j})\le 2^{s_b j+o(j)}\). The last implication of \(04\) gives both inequalities. \(\square\)

[CONDITIONAL: S4al] In the same model,
\[
 (0,28/11)\subseteq\mathfrak R_{\rm all},\qquad
 \bar T_i\ge\frac{28}{11}\big(B-m\,o(L)\big)
 \quad(1\le i<r).
\]

*Proof.* The S4al bound in \(03\) gives \(g_{1/4}(a)=11/16-3a/4\). Take \(3/8<s_{1/4}=11/28<2/5\) in \(04\). \(\square\)

[PROVED] For \(0\le b<1/3,\ P=(3-b)/4,\ Q'=1-b\), let
\[
 I=(0,1/2),\qquad
 f_b(c)=
 \begin{cases}
  1-(5-b)c/3,&0<c\le3/8,\\
  P-Q'c,&3/8<c<1/2 .
 \end{cases}
\]
The rate supremum in the scalar cost-information inequality from \(f_b\), tube nesting, depth splitting and codimension-two covers is
\[
 \frac1{s_b}=\frac{4(2-b)}{3-b}\le\frac83 .                             \tag{1}
\]

*Proof.* Since \(s_b\in[3/8,2/5)\) and \(f_b(s_b)=s_b\), apply \(04\) with \(c=s_b\). Conversely set, for integer \(n\ge0,\ L\ge0\),
\[
 M(n,L)=\max\{1,\,2^{n-2L},\,2^{Pn-Q'L}\}.
\]
It is nondecreasing in \(n\), nonincreasing in \(L\), equals \(2^n\) at \(L=0\), and satisfies
\[
 M(n,L)\le 2^{n-j}M(j,L),\qquad
 M(n,L)\le 2^{2(L'-L)_+}M(n,L')\qquad(0\le j\le n).
\]
These follow term by term from the depth slopes \(0,1,P\in[0,1]\) and aperture slopes \(0,-2,-Q'\in[-2,0]\). On \(I\),
\[
 0,\ 1-2c,\ P-Q'c\ \le f_b(c).
\]
Indeed for \(c\ge3/8\), \(P-Q'c-(1-2c)=(1+b)(c-1/4)>0\); for \(c\le3/8\), \(f_b\) meets \(P-Q'c\) at \(3/8\) with smaller slope, and \((5-b)/3<2\).
Thus \(M(n,cn)\le2^{nf_b(c)}\). For \(L=\lfloor n s_b\rfloor\), \(M(n,L)\ge2^L\).
Give one symbol cost zero and \(2^L-1\) symbols cost \(n\). At this \(L\) all cumulative counts are bounded by \(M(j,L)\) for every depth \(j\). With the uniform symbol as both input and output,
\[
 I=L=ns_b+O(1),\qquad \mathbb E k=n(1-2^{-L}).
\]
Any deduction \(I\le\alpha^{-1}\mathbb E k+O_\alpha(1)\) from these scalar bounds forces \(s_b\le1/\alpha\). Finally \(8/3-1/s_b=4b/(3(3-b))\). \(\square\)

[PROVED] Fix \(1/3<s<1\) and define
\[
 F_s(c)=
 \begin{cases}
  s,&0<c\le s,\\
  1-(1/s-1)c,&s<c<1 .
 \end{cases}
\]
For a nonempty set of additional tube-exponent bounds \(f(c)\) as in \(04\), its criterion gives a rate strictly above \(1/s\) if and only if
\[
 \exists c:\ f(c)<F_s(c).                                                \tag{2}
\]
In particular the condition for \(s=3/8\) at a coarser scale is \(f(c)<3/8\) for some \(c\le3/8\); the exact-shell word counts permit this only at \(c>5/16\).

*Proof.* By \(04\), \(\ell_c<s\) is equivalent to \(H_c(s)<s\). For \(c\le s\) this is \(f(c)<s\). For \(c>s\) the two affine candidates in \(H_c(s)\) give
\[
 f(c)<\max\{1+c-c/s,\,3s-2c\}=1+c-c/s,
\]
since their difference is \((c-s)(3-1/s)>0\). Taking the infimum in \(c\) proves (2).
For the volume lower bound take the rotations \(A_i=R_i(\pi/4)\) about the three Pauli axes. Each costs one \(T\). In the Pauli frame and modulo \((\sqrt2)\subset\mathbb Z[\sqrt2]\),
\[
 \sqrt2 A_i\equiv v_i v_i^{\mathsf T},\qquad
 v_i=(1,1,1)^{\mathsf T}-e_i\in\mathbb F_2^3,
\]
by the two-by-two rotation block. For adjacent distinct indices \(v_i^{\mathsf T}v_j=1\), so
\[
 (\sqrt2)^n A_{i_1}\cdots A_{i_n}\equiv v_{i_1}v_{i_n}^{\mathsf T}\ne0 .
\]
The zero row determines \(i_1\); cancel \(A_{i_1}\) and iterate. The \(3\cdot2^{n-1}\) products at length \(n\ge1\) are distinct. Every product of fewer than \(n\) costly gates has zero residue after this scaling, since Cliffords are signed permutation matrices and \(\sqrt2 A_z\) is integral. Thus \(\#\mathcal W_n\ge3\cdot2^{n-1}\). Averaging \(T_{2^{-cn}}(G H)\) over Haar \(G\) and using the mass formula of \(04\) gives \(U_n(2^{-cn})\gg2^{(1-2c)n}\). Consequently \(f(c)\ge 1-2c\); \(1-2c<3/8\) requires \(c>5/16\). \(\square\)
