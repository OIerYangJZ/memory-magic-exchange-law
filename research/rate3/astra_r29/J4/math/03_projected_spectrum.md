[PROVED] Put \(N=2^n,\ r=N^{-3/8},\ h=4r,\ M=|\mathcal W_n|\asymp N\). Use the projective chordal metric on \(G=S^3/\{\pm1\}\), Haar probability \(m_G\), and surface probability \(\sigma\) on \(S^2\). For \(v\in S^2\) put \(p_v(w)=wvw^{-1}\), \(C_{v,x}=p_v^{-1}(x)\). Uniformly in \(x,v,y\), for fixed \(0\le b\le3/8\) and fixed \(D>0\),
\[
 \#\bigl(\mathcal W_n\cap T_{Dr}(C_{v,x})\cap B_G(y,DN^{-b})\bigr)
 \le N^{13/32-3b/4+o(1)}.                                      \tag{1}
\]

*Proof.* Fix small \(d>0\), \(c=3/8+d,\ e=N^{-c},\ \eta=d\). The tube is covered by \(O_D(N^{2d})\) tubes of radius \(O(e)\) with source \(v\), by a net on the target cap. At \(R\asymp N^{1/4}\) take \(A=4c,\ \xi=4\eta<2A-3\). The checked G1, 01 (4) with S4al, and 02 (2) at \(k=4\), give for the packet counts \(m_J\) in each narrower tube
\[
 |J|\asymp N^{-c+\eta},\qquad
 \sum_J m_J^4\le N^{c-\eta+2-5c+3\eta+o_d(1)} .
\]
Indeed the fourth powers off the bounded hyperplane lists cost at most \(N^{2-5c+3\eta+o_d(1)}\) per packet, and the fourth powers on the lists satisfy 02 (2). These bounds use the integral norm shell at both real places. For any nonempty intersection with the ball, its nearest core points have mutual chordal distance \(O_D(N^{-b}+e)\), hence occupy \(O_D(1+N^{c-\eta-b})\) packets. This follows by parametrizing the projective circle by arclength modulo \(\pi\). Hölder bounds the restricted count by the three-quarter power of this packet number times \((\sum_Jm_J^4)^{1/4}\). The exponent after the cover is
\[
 2d+\tfrac34(3/8-b)+\tfrac14(1/2-2d)
 =13/32-3b/4+3d/2 .
\]
Take the uniform upper limit and then \(d\downarrow0\). \(\square\)

[PROVED] For a finite signed measure \(\nu\) on \(G\) define functions on \(S^2\) by
\[
 H_v\nu(p_v(g))=P_v(\nu*K_h)(g),\qquad
 Z_v\nu(x)=\int_G J_m(\angle(x,p_v(w)))\,d\nu(w),
 \qquad m=\lfloor h^{-1}\rfloor ,
\]
\[
 J_m(\theta)=a_m\left|\sum_{j=0}^{m-1} e^{ij\theta}\right|^4,\qquad
 \int_{S^2}J_m(\angle(x,v))\,d\sigma(x)=1 .
\]
For \(n\) large, \(1\le q\le\infty\) and \(\nu\ge0\),
\[
 \|H_v\nu\|_q\asymp\|Z_v\nu\|_q
 \asymp\|h^{-2}(p_v)_*\nu(B_{S^2}(\,\cdot\,,h/4))\|_q .          \tag{2}
\]
Here \(B_{S^2}\) uses angular radius. With \(\mu=M^{-1}\sum_{w\in\mathcal W_n}\delta_w\) and \(P\) conjugation average,
\[
 \sup_v(\|H_vP\mu\|_\infty+\|Z_vP\mu\|_\infty)\le N^{o(1)},\qquad
 \sup_v\|H_v(\mu-P\mu)\|_\infty\le N^{5/32+o(1)}.             \tag{3}
\]

*Proof.* The angle on the quotient is twice the least spherical angle in \(S^3\) to the fibre. The arc fraction in an \(h\)-ball is \(O(h)\), is \(\gg h\) for quotient angle \(\le h/4\), and vanishes at angle \(>3h\). Divide by \(m_G(B_h)\asymp h^3\). For \(0\le\theta\le\pi\) the geometric sum has modulus \(\le\min(m,C/\theta)\) and is \(\gg m\) for \(\theta\le1/(2m)\). Integration against \(\tfrac12\sin\theta\,d\theta\) gives \(a_m\asymp m^{-2}\). Thus \(J_m\ll h^{-2}(1+\theta/h)^{-4}\) and \(J_m\gg h^{-2}\) on \(\theta\le h/4\). For \(t=h/4,\ R\ge t\), put \(B_R(x)=B_{S^2}(x,\min(R,\pi))\). For \(\zeta\ge0\), Fubini gives
\[
 \sigma(B_t)\zeta(B_R(x))
 \le\int_{B_{R+t}(x)}\zeta(B_t(y))\,d\sigma(y).
\]
The normalized cap-averaging operator contracts every \(L^q\) by Jensen and rotation invariance. Hence the norm of \(\zeta(B_R(\cdot))\) is at most \(O((R/t)^2)\) times its radius-\(t\) norm. Dyadic summation proves (2). Apply the central estimate of 01_trace_axes to \(H_vP\mu\). Equation (1) with \(b=0\), or a bounded cover by constant-radius balls, bounds \(H_v\mu\) by \(O(N^{13/32+o(1)}/(Nh^2))\). This proves (3). \(\square\)

[PROVED] Let \(Q_\ell\) be orthogonal projection on degree-\(\ell\) spherical harmonics on \(S^2\), \(\varphi\in C_c^\infty((-2,2))\) even, identically one on \([-1,1]\), \(0\le\varphi\le1\), and let
\[
 V_L=\sum_{\ell\ge0}\varphi((\ell+1/2)/L)Q_\ell,\qquad L\ge1.
\]
Then \(\sup_{L,q}\|V_L\|_{q\to q}<\infty\) for \(1\le q\le\infty\), and \(Z_v\nu\) has degrees at most \(2m-2\).

*Proof.* \(J_m\) is an even trigonometric polynomial of degree \(2m-2\), hence a polynomial in \(\cos\theta\) of that degree. For rotation angle \(u\in[0,\pi]\) put \(\chi_\ell(u)=\sin((\ell+1/2)u)/\sin(u/2)\). The central rotation kernel for \(V_L\) is
\[
 K_L(u)=\sum_{\ell\ge0}(2\ell+1)\varphi((\ell+1/2)/L)\chi_\ell(u).
\]
Indeed the degree-\(\ell\) harmonics have the azimuthal weights \(-\ell,\ldots,\ell\), each once, giving the displayed character. Character orthogonality gives the multiplier on each irreducible degree. Extending the numerator sum to the half-integers by oddness, its absolute value is \(O_j(L^2(1+Lu)^{-j})\). For \(Lu\le1\) sum the absolute coefficients. For \(Lu>1\) take \(j\) finite differences of \(2s\varphi(s/L)\), whose \(\ell^1\) norm is \(O_j(L^{2-j})\), and divide by \(|1-e^{iu}|^j\). Haar angle density is \((2/\pi)\sin^2(u/2)\,du\) by the unit quaternion coordinates. Consequently \(\|K_L\|_1\ll L^2\int_0^\pi u(1+Lu)^{-4}\,du\ll1\). Integration of rotations proves the norm bound. \(\square\)

[CONDITIONAL: Parzanchevski and Sarnak, Super-Golden-Gates for PU(2), Eq. (3.10)] Write \(\tau=\mu-P\mu\), \(B_t=B_G(1,t)\), and for \(0<t<1/16\) put
\[
 \psi_t(w)=m_G(wB_t\cap B_{3t})/m_G(B_t).
\]
For \(f=1,\psi_t,1-\psi_t\), uniformly in \(v,t,L\), for \(2\le q\le\infty\),
\[
 \|Z_v(f\tau)\|_2\ll(n+1)N^{-1/2}m,\qquad
 \|V_L Z_v(f\tau)\|_q\ll_q(n+1)N^{-1/2}(1+L)^{2-2/q}.        \tag{4}
\]
In particular \(A_8^{S^2}(n)\le N^{11/128+o(1)}\).

*Proof.* Let \(\lambda\) denote left translation on \(L^2(G)\). On constants \(\lambda(\tau)=0\). The probability shell operator factors on both sides through averaging over the Clifford group \(U\). On its left-invariant mean-zero subspace it is the tree-sphere counting operator divided by \(3\cdot2^{n-1}\). Equation (3.10) gives norm \(O((n+1)N^{-1/2})\) there. Averaging unitary conjugates gives the same bound for \(\lambda(P\mu)\) on mean-zero functions, hence \(\|\lambda(\tau)\|\ll(n+1)N^{-1/2}\) on all of \(L^2(G)\).

The function \(\psi_t\) is the matrix coefficient of \(\lambda(w)\) on \(\mathbf1_{B_t},\mathbf1_{B_{3t}}\), divided by \(m_G(B_t)\). The product of the normalized vector norms is \((m_G(B_{3t})/m_G(B_t))^{1/2}=O(1)\). By the change of variables \((x,y)\mapsto(x,x^{-1}y)\), the diagonal left action \(\lambda\otimes\lambda\) is equivalent to \(\lambda\otimes I\). Taking the coefficient on the second factor proves \(\|\lambda(f\tau)\|\ll(n+1)N^{-1/2}\) in all three cases. The action on \(S^2=G/H_v\) embeds isometrically by pullback, and \(Z_v(f\tau)=\lambda(f\tau)J_m(\angle(\cdot,v))\) there.

The input has \(L^2\) norm \(O(m)\) by (2)'s kernel estimates. The reproducing kernel of degrees \(\ell\le 2L\) has constant diagonal \(D=(\lfloor 2L\rfloor+1)^2\) by rotation invariance and integration of the diagonal. Its modulus is at most \(D\) by Cauchy–Schwarz. The \(L^2\) norm of the projection of the probability density \(J_m\) is at most \(\sqrt D\), integrating the kernel columns of norm \(\sqrt D\). A function in these degrees has sup norm at most \(\sqrt D\) times its \(L^2\) norm. Apply the commuting multipliers before and after \(\lambda(f\tau)\), and interpolate to obtain (4). For the original ball kernel, \(H_v\tau=\lambda(\tau)H_v\delta_1\) and \(\|H_v\delta_1\|_2\ll h^{-1}\) by its pointwise bound and mass one. Thus interpolation with (3) gives \((3/4)(5/32)-(1/4)(1/8)=11/128\). \(\square\)
