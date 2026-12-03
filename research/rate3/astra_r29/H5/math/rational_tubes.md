[PROVED] \(K=\mathbb Q(\sqrt2),\ O=\mathbb Z[\sqrt2],\ N=2^t,\ z=2w\in O^4,\ Q_t(z)=z\cdot z-4n_t=0\). Write \(R_\pm=2\sqrt{n_t^\pm}\asymp N^{1/4}\), \(q=z^+/R_+\), and \(S_t=\{2w:w\in\mathcal O,\ Q_t(2w)=0\}\). Let
\[
 E=E^{\mathsf T}=E^2\in M_4(K),\quad \operatorname{rank}E=2,\quad
 0\ne d\in O,\quad dE\in M_4(O),\quad H=|N_{K/\mathbb Q}d|\le N^C.
\]
For a based real two-plane \(\Pi\), an interval \(J\) of length \(\lambda\le 2\pi\), and \(0<e\le1/2\), put
\[
 Z_J=\{z\in S_t:|P_{\Pi^\perp}q|\le e,\ \arg(P_\Pi q)\in J\},\qquad
 T=(P_\Pi E^+)|_\Pi,\quad \beta^2=\lambda_{\max}(T),\quad
 \omega=\lambda_{\max}(T)-\lambda_{\min}(T).
\]
Uniformly in these data,
\[
 \# Z_J\ \le\ N^{o_C(1)}
 \big[1+HN\{e^2+\beta e+\omega\min(\lambda,1)\}\big].                 \tag{1}
\]
With \(m(z)=d z^{\mathsf T}Ez\) and \(B_J=\#m(Z_J)\), for every positive integer \(M\),
\[
 B_J\ll 1+HN\{e^2+\beta e+\omega\min(\lambda,1)\},\qquad
 P_J(X)=\prod_{m\in m(Z_J)}(dX^{\mathsf T}EX-m)^M\in O[X]\setminus(Q_t),
 \quad\deg P_J=2M B_J,\quad
 \operatorname{ord}_{z,Q_t} P_J\ge M\ (z\in Z_J).                       \tag{2}
\]
For \(E^+|_\Pi=0\), \(J\) may be the whole circle and \(B_J\ll1+HN e^2\).

*Proof.* Unit balancing gives \(|d^\pm|\asymp H^{1/2}\) after rescaling \(d\) by a unit. This rescaling preserves \(B_J\) and the polynomial up to a unit. For \(q=\sqrt{1-|y|^2}\,u+y\), \(u\in\Pi\cap S^3,\ y\in\Pi^\perp,\ |y|\le e\),
\[
 \big|q^{\mathsf T}E^+q-u^{\mathsf T}E^+u\big|\le2\beta e+2e^2,\qquad
 u^{\mathsf T}E^+u=\tfrac12\operatorname{tr}T+
          \tfrac12\omega\cos(2\arg u-\theta_0).
\]
In particular \(X^{\mathsf T}EX\) vanishes to order two on \(\ker E\). The values \(m\in O\) have first-place diameter \(\ll |d^+| R_+^2(e^2+\beta e+\omega\min(\lambda,1))\) and second-place diameter \(\le |d^-| R_-^2\), since \(E^-\) is an orthogonal projection. Distinct values satisfy \(|m_1^+-m_2^+|\,|m_1^--m_2^-|\ge1\), proving the estimate for \(B_J\).

On a fibre \(m(z)=m\), the map \(z\mapsto(U,V)=(dEz,d(I-E)z)\) is injective. Both vectors are integral, in complementary \(K\)-planes, and
\[
 U\cdot U=dm,\qquad V\cdot V=4d^2 n_t-dm,\qquad
 |U^\pm|+|V^\pm|\ll N^{1/4}H^{1/2}.
\]
For either vector the first-place locus in its plane is a circle or a singleton (or empty). Three distinct points span the plane affinely. With one of them as origin and two independent differences, the binary norm reduction of E5 has input heights \(N^{O_C(1)}\). Its completed norm has zero right side with at most one solution, or nonzero right side of absolute field norm \(\le N^{O_C(1)}\) with at most \(N^{o_C(1)}\) solutions by E5. Thus every fibre has at most \(N^{o_C(1)}\) points. Each quadratic factor of \(P_J\) restricts nontrivially to the sphere, since \(E^+\) has eigenvalues zero and one. The smooth quadric is integral, and the factor indexed by \(m(z)\) belongs to the maximal ideal at \(z\). This proves (1)–(2). \(\square\)

[PROVED] Fix \(k=(0,0,0,1)\) in the quaternion basis \(1,i,j,k\). Write \(p(q)=qk\bar q\) on \(S^3\), \(\Pi_x\cap S^3=p^{-1}(x)\), \(x\in S^2\). For \(x_0\in S^2(K)\) let \(E_0=(I+L_{x_0}R_k)/2\), with \(L,R\) denoting left and right quaternion multiplication. If \(dE_0\) is integral of denominator norm \(H=|N_{K/\mathbb Q}d|\le N^C\) and \(|x-x_0|=\rho\), then every packet over \(B(x,e)\), including the whole phase circle, satisfies
\[
 \#\{z\in S_t:p(z^+/R_+)\in B(x,e),\ \arg P_{\Pi_x}(z^+/R_+)\in J\}
 \le N^{o_C(1)}\big(1+HN e(e+\rho)\big).                             \tag{3}
\]
Here \(B\) is chordal. For \(e=N^{-a}\), \(\rho\le N^{-b+o(1)}\), \(H\le N^{h+o(1)}\) with \(a>0,\ b,h\ge0\), (3) gives the exponent
\[
 f_{h,b}(a)=\max\{0,1+h-a-\min(a,b)\}.
\]
At \(x=x_0\) one may take \(b=+\infty\). For \(0<a<1/2\) the phase choice \(\lambda\asymp N^{-a+\eta}\) permits all \(0\le\eta\le a\) in (3), using (3) once for the whole circle.

*Proof.* \(L_{x_0}R_k\) is a self-adjoint involution whose negative eigenspace is \(\Pi_{x_0}\) and whose positive eigenspace is its orthogonal complement (both have dimension two). For every unit \(q\),
\[
 q^{\mathsf T}E_0^+q=\tfrac12(1-x_0\cdot p(q))=\tfrac14|p(q)-x_0|^2 .
\]
Consequently \(\omega=0\) and \(\beta=\rho/2\) on \(\Pi_x\). The same identity for \(x\) gives \(|P_{\Pi_x^\perp}q|=|p(q)-x|/2\). Apply (1). At \(x=x_0=k\), \(8\mid t\), the pole masses of \(\widetilde A=2I,\rho_t\) are \(N^{1/2}\) and \(1+3cN^{1/2}/(t+3)\), \(0<c<1\), by the checked S4ga pole computation. Both violate (3) for fixed \(H\) and \(1/4<a<1/2\), since \(1-2a<1/2\). \(\square\)

[PROVED] Suppose a family of admissible conditional success tubes consists of Hopf caps as in (3), and, at every sufficiently large cost \(j\), every admissible centre has such an approximant with \(H\le 2^{hj+o(j)}\) and \(\rho\le2^{-bj+o(j)}\), uniformly. The cap Gibbs implication for this family admits every
\[
 0<\alpha<1/c_0,\qquad
 c_0=\max\{(1+h)/3,(1+h-b)/2\},\qquad 0<c_0<1.
\]
In particular \(1/c_0>8/3\) exactly when \(h<1/8\) and \(b-h>1/4\). For a family whose admissible cores in every round are kernels of exact \(K\)-projectors as in (1), \(H\le 2^{hj+o(j)}\), the restricted implication also holds with \(c_0=(1+h)/3<1\). Bounded denominator norms give \(c_0=1/3\).

*Proof.* \(f_{h,b}(c_0)\le c_0\). In a cap of chordal radius \(O(2^{-L})\), the number of projective words of cost \(j\le\alpha' L\), for \(\alpha<\alpha'<1/c_0\), is \(\ll 2^{c_0j+o(j)}\) by (3) at \(a=c_0\), Appendix E, and monotonicity in the radius. For an exact projector core, projective distance \(O(2^{-L})\) bounds the normal projection by \(O(2^{-L})\); the same word bound follows from (1) with \(\beta=\omega=0\). The shallow Gibbs sum is \(\ll_\alpha\sum_{j\ge0}2^{-(1/\alpha-c_0)j+o(j)}<\infty\). For \(j>\alpha'L\) the input alphabet has log cardinality \(\le L+O(1)\le j/\alpha\) for large \(L\). The indicator of the two cost ranges costs at most one bit. Apply the checked Gibbs lemma with this cutoff. \(\square\)

[PROVED] Let \(0<a\le3/8,\ e=N^{-a},\ C>0,\ \epsilon>0\). The area of centres \(x\in S^2\) for which there exist \(x_0\in S^2(K)\) and \(d\) as in (3) with
\[
 H\le N^C,\qquad HN e(e+|x-x_0|)\le N^{3/8-\epsilon}
\]
is \(\ll N^{-2(5/8-a+\epsilon)+o_C(1)}\). In particular (3) with this scalar comparison cannot give a uniform exponent \(<3/8\) at any such \(a\).

*Proof.* In each dyadic range \(D\le H<2D\), balance \(d\) by a unit. There are \(O(1+D)\) choices for \(d\) by (H3). Since \(2E_0-I=L_{x_0}R_k\), evaluation at \(1\) followed by multiplication by \(-k\) gives \(d x_0\in O^3\). For \(v=dx_0\), the bounds \(|v_i^\pm|\ll \sqrt D\) give \(O(1+D)\) choices for \(v_1\) by (H3). For every such choice, \(v_2^2+v_3^2=d^2-v_1^2\) has \((2+D)^{o(1)}\) solutions as \(D\to\infty\) by the binary norm argument of E5 in \(K(\sqrt{-1})\), including one solution for zero right side. Thus the number of possible \(x_0\) is \(\ll D^{2}N^{o_C(1)}\) uniformly for \(1\le D\le N^C\). Each contributes area \(\ll (N^{a-5/8-\epsilon}/D)^2\). Sum over \(O_C(\log N)\) dyadic ranges. \(\square\)
