[PROVED] Fix \(0<A<2,\ e=R^{-A}\), and let \(\sigma\) be probability surface measure on \(S^3\). Put \(\mathcal T=\{|P_{\Pi^\perp}q|\le Ce\}\),
\(\mu=(\sigma|_{\mathcal T})\times\sigma/\sigma(\mathcal T)\). In a product cell use, at each place, an orthonormal chart \((\sqrt{1-|x|^2},x)\) with first coordinate \(\ge c_0>0,\ |x_i|\le C_0R^{-\beta_i}\), \(\beta_i\ge0\). If each cell meets the nonpositive norm-exponent requirement of G1.07 for some \(2\le D\le D_0\), the size of a cover satisfies
\[
 M\gg R^{\max(9/2-2A,\ 3-A)} .                                            \tag{1}
\]

\(\mathit{Proof.}\) Write \(B_\pm=\sum_i\beta_i^\pm,\ m_\pm=\min_i\beta_i^\pm,\ B=B_++B_-,\ m=m_++m_-\). The radial increment from \(1\) has width \(O(R^{-2m_\pm})\). With \(L_D=(D+1)I_D/2,\ I_D=\binom{D+2}{3}\), 01(1)'s column sums are \(I_D\) on the truncated axis and \(L_D\) on the other three. Truncating a smallest tangent exponent maximizes the saving in the stated width bound. Nonpositivity therefore requires
\[
 L_D(B+m)+I_Dm\ge6L_D+2I_D,\qquad 3m\le B,\qquad
 B\ge\frac{18L_D+6I_D}{4L_D+I_D}=\frac{9D+15}{2D+3}>\frac92 .
\]
For \(m\le2\) the determinant inequality gives \(B+m\ge6\), and for \(m>2\) this follows from \(B\ge3m\).

Parametrize \(q=(\sqrt{1-|y|^2}\cos\theta,\sqrt{1-|y|^2}\sin\theta,y)\).
The metric blocks are \(1-|y|^2\) and \(I+yy^T/(1-|y|^2)\), with determinant product one. Thus \(d\sigma=(2\pi^2)^{-1}d\theta\,d^2y\) and \(\sigma(\mathcal T)\asymp_C e^2\). The chart surface density is bounded by a constant times \(1/c_0\), so each relative product mass is \(O(R^{2A-B})\). The first-place chart box has diameter \(O(R^{-m_+})\) since the chart is Lipschitz on the stated subdomain. The normalized phase map is Lipschitz on \(\mathcal T\) for large \(R\), giving phase length \(O(R^{-m_+})\). This bounds the relative product mass also by \(O(R^{-m_+-B_-})\). Thus the saving \(v=\max(B-2A,m_++B_-)\) satisfies \(v\ge9/2-2A,\ v\ge m,\ 2v+2A\ge B+m\ge6\). Sum over the cover. \(\square\)

[PROVED] For any translated orthogonal ambient box \(D_\delta\) of side lengths \(1\ge\delta_1\ge\delta_2\ge\delta_3\ge\delta_4>0\), put \(D'=\delta_2\delta_3\delta_4\). Then
\[
 \sigma(S^3\cap D_\delta)\ll\min(\delta_1^3,(D')^{3/4}),\qquad
 \frac{\sigma(\mathcal T\cap D_\delta)}{\sigma(\mathcal T)}
       \ll_C e^{-1}(D')^{1/2}.                                                \tag{2}
\]
Equation (1) also holds using these ambient product boxes with their four side lengths in the determinant bound.

\(\mathit{Proof.}\) In the eight sign charts \(|q_j|\ge1/2\), in box axes about the sphere center, projection deleting \(j\) has bounded inverse Jacobian. This gives \(O(\delta_1^3)\) in every chart and \(O(D')\) for \(j=1\). For \(j\ne1\), let \(k,l\notin\{1,j\}\) satisfy \(\delta_k\ge\delta_l\). At fixed \(q_k,q_l\) the allowed \(q_1^2\) interval has length \(O(\delta_j)\), hence the allowed \(q_1\)-length is \(O(\sqrt{\delta_j})\). At fixed \(q_l\) the allowed \(q_1^2+q_k^2\) interval has length \(O(\delta_j)\), hence the allowed annular area is \(O(\delta_j)\). The two volume bounds have geometric mean
\(\delta_j^{3/4}\delta_k^{1/2}\delta_l\le(D')^{3/4}\).

On \(|q_1|\le\delta_2\) the portion of the box has diameter \(O(\delta_2)\). The marginal of \((q_3,q_4)\) is uniform on the disk by the preceding surface element, so its absolute mass is \(O(\delta_3\delta_4)\). Phase localization and division by \(\sigma(\mathcal T)\) give relative mass \(O_C(\min(\delta_2,\delta_3\delta_4/e^2))\le O_C(\sqrt{D'}/e)\). At \(\tau\le |q_1|\le2\tau,\ \tau=2^j\delta_2,\ j\ge0\), split by sign. The diameter is \(O(\tau)\) and the graph Jacobian is \(1/|q_1|\le1/\tau\). The remaining total relative mass is
\[
 O_C\!\left(\sum_{j\ge0}\min(\tau,D'/(e^2\tau))\right)\ll_C \sqrt{D'}/e
\]
by two geometric sums.

Write the exponents of the four sides as \(u_1^\pm\le\cdots\le u_4^\pm\) and \(U_\pm=\sum_{i=2}^4u_i^\pm,\ V_\pm=\max(3u_1^\pm,3U_\pm/4)\). Constant width factors are absorbed. At either place the column saving is at most \(I_Du_1^\pm+L_DU_\pm\le(I_D+4L_D)V_\pm/3\). Translation to the box center uses bounded affine coefficients on boxes meeting the sphere. Nonpositivity requires total saving at least \(6L_D+2I_D\). Hence \(V_++V_->9/2\), giving \(\mu({\rm cell})\ll R^{2A-9/2}\) by (2). The same requirement gives \(U_++U_-\ge6\) if \(u_1^++u_1^-\le2\), and \(U_\pm\ge3u_1^\pm\) gives it otherwise. The relative plus-place and absolute minus-place bounds in (2) give \(\mu({\rm cell})\ll R^{A-U_+/2-3U_-/4}\le R^{A-3}\). Summation proves (1). \(\square\)

[PROVED] For either stated product cover of \(\mathcal T\times S^3\), with allowance \(w_j\ge1\) on every cell and \(a=A/4\),
\[
 \liminf_{t\to\infty}\frac1t\log_2\sum_j w_j
 \ge k(a)=\max(9/8-2a,3/4-a)\ge1-5a/3 .
\]
On \(0<a\le3/8\), \(k(a)\ge3/8\) with equality only at \(3/8\). On \(3/8<a<1/2\), \(k(a)>1-5a/3\). The rate supremum of 04(3) from these bounds alone is at most \(8/3\).

\(\mathit{Proof.}\) Use \(\sum_jw_j\ge M,\ \log_2R=t/4+O(1)\). For fixed \(D_0\) the first branch even gives \(9/8-2a+3/(16D_0+24)\), since \((9D+15)/(2D+3)=9/2+3/(4D+6)\). The branches of \(k\) cross at \(3/8\), with differences from \(1-5a/3\) equal to \(1/8-a/3\) on the left and \(2a/3-1/4\) on the right. Apply 05(2) with \(s=3/8\). \(\square\)
