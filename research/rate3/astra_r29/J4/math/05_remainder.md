[PROVED] Put \(s_\pm(w)=|\operatorname{Im}(w^\pm/R_\pm)|\) on the primitive norm shell of 01_trace_axes. For \(E\subseteq\mathcal W_n\) write \(\mu_E=M^{-1}\sum_{w\in E}\delta_w\). Use \(H_v,Z_v\) of 03_projected_spectrum. Uniformly over all \(v\), for \(Y_v=H_v,Z_v\),
\[
 \begin{aligned}
 E_0&=\{s_+\le N^{-1/5}\},&
 \|Y_v\mu_{E_0}\|_\infty+\|Y_v(I-P)\mu_{E_0}\|_\infty
       &\le N^{-1/12+o(1)},\\
 E_1&=\{s_+\le N^{-3/32}\}\cup\{s_-\le N^{-1/5}\},&
 \|Y_v\mu_{E_1}\|_8+\|Y_v(I-P)\mu_{E_1}\|_8
       &\le N^{71/2560+o(1)} .
 \end{aligned}                                                        \tag{1}
\]
In particular \(71/2560=1/32-9/2560\).

*Proof.* In 01_trace_axes (3), sum dyadically for \(S'\ll N^{-1/5}\). The three exponents in the count are at most \(1/8,\ 1/2-(5/3)/5=1/6,\ 3/16-1/30<1/6\). Divide by \(Mh^2\asymp N^{1/4}\) for \(H_v\), and use 03 (2) for \(Z_v\). Conjugating the measure rotates both source and target in the spherical kernels, so the uniform norm bound holds for the conjugation average as well.

For \(E_+=\{s_+\le N^{-3/32}\}\), 02_trace_windows (3)–(4) give total tube count at most \(N^{103/320+o(1)}\), since at \(a=3/32\) the exponent is \(1/2-19a/10\), decreasing up to \(1/8\), with the remaining count at most \(N^{21/80+o(1)}\). Furthermore
\[
 \mu(E_+)\ll N^{-1+o(1)}
       (1+\sqrt N\,N^{-6/32})(1+\sqrt N\,N^{-3/32})
       = N^{-9/32+o(1)}
\]
by trace spacing, one imaginary coordinate and E5. Both positive kernels have integral one. Hence
\[
 \|Y_v\mu_{E_+}\|_8\le
 \|Y_v\mu_{E_+}\|_\infty^{7/8}\mu(E_+)^{1/8}
 \le N^{(7/8)(23/320)-(1/8)(9/32)+o(1)}.
\]
For \(E_1\setminus E_+\), use 02 (5) and 03 (2) to obtain the sup norm exponent \(17/64-1/4=1/64\). Conjugation averaging and the triangle inequality give (1). \(\square\)

[PROVED] Let \(\mathcal V=\{k\}\) or \(S^2\), with \(\mathfrak R(\{k\})=\mathfrak R_2\), \(\mathfrak R(S^2)=\mathfrak R_{\rm all}\). For \(q=8,\infty\) use \(e_8=1/32,\ e_\infty=1/8\), and set
\[
 A_q^{\mathcal V}(n)=\sup_{v\in\mathcal V}\|H_v(\mu-P\mu)\|_q .
\]
For \(0<\varepsilon\le e_q\),
\[
 A_q^{\mathcal V}(n)\le N^{e_q-\varepsilon+o(1)}
 \quad\Longrightarrow\quad
 (0,8(1+\varepsilon)/3)\subseteq\mathfrak R(\mathcal V).
                                                                    \tag{2}
\]
The checked unconditional inclusions are \((0,171/67)\subseteq\mathfrak R_2\) and \((0,28/11)\subseteq\mathfrak R_{\rm all}\).

*Proof.* If a tube of radius \(r=N^{-3/8}\) over \(x_0\) has count \(U\), then for \(\angle(x,x_0)\le r/4\) all its words are within \(h/2\) of the fibre over \(x\), since the displacement of the fibre is at most half the angle. Thus \(H_v\mu(x)\gg U/(Mh^2)\) there. The cap has area \(\asymp r^2\). By 03 (3),
\[
 U\ll N^{1/4+3/(4q)}(A_q^{\mathcal V}(n)+N^{o(1)})
 \le N^{3/8-\varepsilon+o(1)} .
\]
For \(c=3/8,\ f=c-\varepsilon\), the checked G1 depth splitting and truncated Gibbs bound give reciprocal exponent
\(\max((1+\varepsilon)/c,\,3/(3c-\varepsilon))=8(1+\varepsilon)/3\), since \(\varepsilon(1/8-\varepsilon)\ge0\). Depth splitting on the left preserves \(v\). The unconditional intervals are F3 and G1 with S4al. \(\square\)

[PROVED] For \(0<\varepsilon\le1/8\) take \(G=G_{n,\infty}=\{s_+>N^{-1/20},\ s_->N^{-9/128}\}\). For \(0\le\theta\le\pi\) put \(b=\sin\theta,\ L=\lceil N^{1/4+\varepsilon}b\rceil+1\). For \(w\in\mathcal W_n\) put \(\vartheta_w=\angle(p_k(w),k)\) and let \(\phi_w\) be the longitude of \(p_k(w)\) off the poles. Define
\[
 S_j(\theta)=\sum_{\substack{w\in G,\ 0<\vartheta_w<\pi\\
                         |\vartheta_w-\theta|\le 3h}} e^{ij\phi_w}.
\]
Then
\[
 \sup_{\theta}\max_{1\le j\le L}|S_j(\theta)|\le N^{3/8-\varepsilon+o(1)}
 \quad\Longrightarrow\quad
 (0,8(1+\min(\varepsilon,1/160))/3)\subseteq\mathfrak R_2 .          \tag{3a}
\]
One has \(S_j=0\) for \(4\nmid j\). Each \(S_j\) is a sum over \(D=z_1^2+z_2^2\) of products of the two binary norm sums of 03a_pauli_azimuth, with at most \(O(1+Nh(b+h))\) distinct \(D\).

*Proof.* Since \(D^+/(4m_n^+)=\sin^2(\vartheta_w/2)\) has spacing \(\gg N^{-1}\), the angular strip has the asserted number of labels. By 01 (2a) each label costs \(N^{o(1)}\) words. This includes the poles. Write \(S_0\) for the nonpolar count. If \(b\le 10h\), the whole strip costs \(N^{1/4+o(1)}\). For \(b>10h\), any cap of angular radius \(3h\) at colatitude \(\theta\) lies in this strip and its longitudes occupy an interval \(I\) of length \(O(h/b)\), by the perpendicular coordinates in the equatorial plane.

Let \(F_L(u)=L^{-1}|\sum_{l=0}^{L-1}e^{ilu}|^2\) on \(\mathbb R/2\pi\mathbb Z\) with probability Haar measure. It has mass one and \(F_L(u)\gg L\) for \(|u|\le1/L\). For \(I'\) enlarged by \(1/L\) at both ends, \(F_L*\mathbf1_{I'}\gg\mathbf1_I\). Its constant coefficient is \(O(h/b+1/L)\) and its \(j\)-th coefficient is \(O(1/|j|)\) for \(0<|j|<L\), by integrating the exponential over the interval. Summing at the word longitudes bounds the cap count on \(G\) by
\[
 O\!\left((h/b+1/L)S_0+\log(2L)\max_{1\le j\le L}|S_j(\theta)|\right).
\]
The first term is \(\le N^{o(1)}(1+Nh^2+Nh/N^{1/4+\varepsilon})\). On the complement of \(G\), 03 (1) at \(b=1/20\) and 02 (5) at \(\delta=1/128\) bound every tube count by \(N^{3/8-1/160+o(1)}\). Since every \(r\)-tube maps into a cap of angular radius \(3h\), apply the final depth estimate in the proof of (2). \(\square\)

[CONDITIONAL: I8] For both choices of \(\mathcal V\),
\[
 A_\infty^{\mathcal V}(n)\le N^{13/88+o(1)},\qquad
 (0,80/31)\subseteq\mathfrak R(\mathcal V).
                                                                    \tag{3}
\]
*Proof.* I8, 05 (2)–(3), gives tube exponent \(35/88\) for every constant multiple of \(r\). Equation 01 (1) costs \(O((Mh^2)^{-1})\) per word and 03 (3) bounds the central part. Thus the exponent is \(35/88-1/4=13/88=1/8+1/44\). The rate uses the I8 fixed point \(31/80\). \(\square\)

[CONDITIONAL: Parzanchevski and Sarnak, Super-Golden-Gates for PU(2), Eq. (3.10)] \(\mathrm{(i)}\) With \(m=\lfloor h^{-1}\rfloor\), define
\[
\begin{array}{c|ccccc}
 q & b_q & d_q & \log_N L_q & e_q & \gamma_q\\ \hline
 \infty & 1/20 & 9/128 & 5/16-1/256 & 1/8 & 1/160\\
 8 & 1/11 & 1/5 & 17/56-1/224 & 1/32 & 1/220
\end{array}
\]
\[
 G_{n,q}=\{w\in\mathcal W_n:s_+(w)>N^{-b_q},\ s_-(w)>N^{-d_q}\},
 \qquad
 B_{n,v,q}=(I-V_{L_q}) Z_v\mu_{G_{n,q}} .
\]
Let \(T_J\) be the smooth azimuthal cutoff of 03a_pauli_azimuth about the target axis \(k\), and put
\[
 J_\infty=N^{15/128},\qquad J_8=N^{7/96},\qquad
 E_{n,v,q}^{\mathcal V}=
 \begin{cases}
 (I-T_{J_q}) B_{n,k,q},&\mathcal V=\{k\},\\
 B_{n,v,q},&\mathcal V=S^2.
 \end{cases}
\]
For each \(q\) and \(\mathcal V\),
\[
 \begin{aligned}
 A_q^{\mathcal V}(n)
    &\ll \sup_{v\in\mathcal V}\|E_{n,v,q}^{\mathcal V}\|_q+N^{e_q-\gamma_q+o(1)},\\
 \sup_{v\in\mathcal V}\|E_{n,v,q}^{\mathcal V}\|_q
    &\ll A_q^{\mathcal V}(n)+N^{e_q-\gamma_q+o(1)} .                \tag{4}
 \end{aligned}
\]
Explicitly, for Legendre polynomials \(P_\ell(1)=1\), put
\[
 j_{m,\ell}=\tfrac12\int_0^\pi J_m(u)P_\ell(\cos u)\sin u\,du .
\]
Then
\[
 B_{n,v,q}(x)=\frac1M
 \sum_{w\in G_{n,q}}
 \sum_{L_q<\ell+1/2\,,\ 0\le\ell\le2m-2}
 (1-\varphi((\ell+1/2)/L_q))(2\ell+1)j_{m,\ell}
 P_\ell\big(x\cdot p_v(w)\big).                                    \tag{5}
\]
The sum over \(w\) is 01 (1), (2a), with \(p_v(w)=X_v(t,b)\). For \(\mathcal V=\{k\}\) only azimuthal orders \(j\in4\mathbb Z,\ |j|>J_q\) survive in \(E\). Their sums at fixed latitude are the products of binary norm sums in 03a_pauli_azimuth. By (2) and (4), a bound \(N^{e_q-\delta+o(1)}\) for \(\|E_{n,v,q}^{\mathcal V}\|_q\) uniformly over \(v\in\mathcal V\) gives every rate \(0<\alpha<8(1+\min(\delta,\gamma_q))/3\).

*Proof.* By 03 (4), the degree cutoff for \(Z_v(\mu-P\mu)\) has \(L^q\) norm \(\le N^{e_q-1/128+o(1)}\) at both specified \(L_q\). For the complement of \(G_{n,\infty}\), \(s_+\le N^{-1/20}\) implies \(d(w,1)\le\sqrt2 N^{-1/20}\). Equations 03 (1)–(2) give a positive projected sup norm exponent
\[
 13/32-3/80-1/4=19/160 .
\]
For the remaining points with \(s_-\le N^{-9/128}\), 02 (5) at \(\delta=1/128\) gives \(23/64-1/4=7/64\).

For \(q=8\) put \(t=N^{-1/11}\). Then \(\mathbf1_{s_+\le t}\le\psi_t\le\mathbf1_{s_+\le4t}\), since \(s_+\le d(w,1)\le\sqrt2 s_+\) and \(\psi_t=1\) on \(B_{2t}\). On \(s_+\le4t\) the count per tube is \(\le N^{18/55+o(1)}\) by 02 (3)–(4), since \(1/2-19/(10\cdot11)=18/55\). Write \(\tau=\mu-P\mu\). Positivity, 03 (2)–(3) and \(0\le\psi_t\le1\) give \(\|Z_v(\psi_t\tau)\|_\infty\le N^{17/220+o(1)}\). Applying 03 (4) to the same weighted measure gives
\[
 \|Z_v(\psi_t\tau)\|_8\le
 N^{(3/4)(17/220)-(1/4)(1/8)+o(1)}
 =N^{1/32-1/220+o(1)} .
\]
Since \(Z_v\mu_{s_+\le t}\le Z_v(\psi_t\mu)\) and \(\|Z_v(\psi_tP\mu)\|_\infty\le N^{o(1)}\), the same bound holds for the positive restriction. For \(s_+>t,\ s_-\le N^{-1/5}\) the positive sup norm is \(\le N^{1/64+o(1)}\) by 02 (5) and 03 (2).

Now \(Z_v\tau-B_{n,v,q}\) equals \(V_{L_q}Z_v\tau+(I-V_{L_q})Z_v(\mu_{\mathcal W_n\setminus G_{n,q}}-P\mu)\). Use the uniform \(L^q\) operator norm in 03 and the preceding bounds. For \(v=k\), 03a_pauli_azimuth gives \(\|T_{J_q}Z_k\tau\|_q\le N^{e_q-1/128+o(1)}\) with exponent \(15/128\) for \(q=\infty\) and \(-1/32+(3/4)(7/96)=3/128\) for \(q=8\). Apply \(I-T_{J_q}\), bounded uniformly on \(L^q\), to \(Z_k\tau-B_{n,k,q}\) and add \(T_{J_q} Z_k\tau\). Finally (2) of 03 compares the positive ball and polynomial kernels, and their central parts both have norm \(N^{o(1)}\). The triangle inequality gives (4) in both directions. For (5) expand the polynomial \(J_m(\arccos z)\) in the orthogonal Legendre basis on \([-1,1]\) with measure \(dz/2\). The zonal polynomial \(P_\ell(x\cdot y)\) has spherical degree \(\ell\) by the Legendre equation. Apply \(I-V_{L_q}\) term by term. \(\square\)

[OPEN] \(\mathrm{(ii)}\) For \(\mathcal V=\{k\}\), and then for \(\mathcal V=S^2\), does the corresponding finite sum satisfy at least one of
\[
 \limsup_{n\to\infty}\log_N\!\left(1+\sup_{v\in\mathcal V}\|E_{n,v,\infty}^{\mathcal V}\|_\infty\right)<\frac18,
 \qquad
 \limsup_{n\to\infty}\log_N\!\left(1+\sup_{v\in\mathcal V}\|E_{n,v,8}^{\mathcal V}\|_8\right)<\frac1{32}\,?
\]

[PROVED] \(\mathrm{(iii)}\) Put \(b_n=\sup_{\pi\ne1}\|\widehat\mu(\pi)\|_{\rm op}\) over nontrivial irreducible unitary representations. Among probability measures with the true shell's joint labels \((w_0,w_3,w_1^2+w_2^2)\) at both real places (up to the projective sign), its individual words and axes on \(\min(s_+,s_-)<1/\sqrt2\), and nonconstant operator norms at most \(b_n+2\lfloor N^{3/8}\rfloor/M\), there exist \(\nu_n\) with
\[
 \|H_k(I-P)\nu_n\|_\infty\gg N^{1/8},\qquad
 \|H_k(I-P)\nu_n\|_8\gg N^{1/32}.
\]
In particular \(b_n\le N^{-1/2+o(1)}\) implies the same spectral upper exponent for these \(\nu_n\).

*Proof.* Equation 04_obstruction (1) gives the rational conjugates and both lower bounds with an operator perturbation \(O(N^{-5/8})\). Their moved numerators are outside \(\mathcal O\). By 04 (2), left Clifford invariance together with the scalar support would force integral coordinates. \(\square\)
