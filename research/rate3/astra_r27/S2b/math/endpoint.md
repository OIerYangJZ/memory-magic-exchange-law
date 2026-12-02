[PROVED] **1.** Use (1)–(4) of \(\texttt{mixed.md}\). Put
\[
 \begin{split}
 D_x(h)&=\inf_{a\in R^3\setminus0}|a_1||a_2|
                     (h+|a_1\times x|/|a_1|),\\
 \mathcal R&=\{x:|R_{w_1}x-x|>4r\quad
       (w\in\mathcal O\setminus F,\ {\rm N}\operatorname{nrd}w\le4L^2)\},\\
 \mathcal U_t&=\{x\in\mathcal R:D_x(r)>J^{-1/2-3d/2}\}.
 \end{split}
\]
In every nonempty \(S_{\mathfrak m}(x)=\{v\in X(\mathfrak m):y_1(v)\in B(x,3r)\}\) choose \(\alpha_{\mathfrak m}\in S_{\mathfrak m}(x)\).
For \(v\in S_{\mathfrak m}(x)\) let \((c)\) be the content ideal of \(\bar\alpha_{\mathfrak m}v\) in the free \(R\)-module \(\mathcal O\), and \(T_c={\rm N}((n)/(c))\).
Choose a rectifiable arc \(C_{\mathfrak m}\subset S^2\) of length at most \(1\), and, for each content, an interval \(I_{\mathfrak m,c}\subset[0,4]\) of length at most \(J^3/T_c^2\). Allow empty intervals. Set
\[
 \begin{split}
 E_{\mathfrak m}&=\{v\in S_{\mathfrak m}(x):
     {\rm dist}(y_2(v),C_{\mathfrak m})>J^{-1/2-9d/2},\
     |y_2(v)-y_2(\alpha_{\mathfrak m})|^2\notin I_{\mathfrak m,c}\},\\
 W_t(x)&=\inf_{\alpha,C,I}K_t(x;E),\qquad E_{\mathfrak m}=\varnothing\quad
                (S_{\mathfrak m}(x)=\varnothing).
 \end{split}
\]
Then, uniformly in \(x\),
\[
 \begin{gathered}
 0\le K_t(x)-W_t(x)\le J^{1+o(1)},\qquad
 K_t(x)\le J^{o(1)}(1+NL^2rD_x(r)),\\
 \sup_{x\in\mathcal R}a_t(x)\le J^{-1/4-d/2+o(1)}
 \quad\Longleftrightarrow\quad
 \sup_{x\in\mathcal U_t} W_t(x)\le J^{1+o(1)}.
 \tag{1}
 \end{gathered}
\]
For the contribution supported at conjugate distance \(\le J^{-7/8-9d/8}\) from the chosen arcs, (1) of \(\texttt{mixed.md}\) gives
\[
 N^{-1/2}K_t(x;\{{\rm dist}(y_2,C_{\mathfrak m})\le J^{-7/8-9d/8}\})
 \le J^{-1/4-d/2-(1-9d)/8+o(1)} .
 \tag{2}
\]

*Proof.* The discarded conjugate neighborhoods cost at most \(J^{1+o(1)}\) by (4) of \(\texttt{mixed.md}\).
For each shell and fixed anchor, (1) of \(\texttt{quotients.md}\) bounds the number in the discarded annuli by
\[
 V^{o(1)}\sum_{(c)\mid(n)}(1+36r^2 T_c^2 |I_{\mathfrak m,c}|)
 \le J^{1+o(1)}
\]
since \((n)=\mathfrak P^t\mathfrak m\) has at most \(4(t+1)\) divisors. Use \(\sum c_{\mathfrak m}\ll b\). This holds for every choice, hence also for the infimum. To bound the full kernel cover the conjugate sphere by \(O(1)\) balls of radius \(1\). In (2) of \(\texttt{mixed.md}\) use \(D_{x,y}(3r,1)\le6D_x(r)\). Then \(\sup_{\mathcal R\setminus\mathcal U_t}K_t\le J^{1+o(1)}\).

The checked normalization of 24B L4–L5, with \(q_t=2N-1\), is
\[
 K_t(x)=q_t b m_{2r}+c_x\sqrt N\,a_t(x),\quad
 c_x=1/6+o(1)\quad (x\in\mathcal R),\qquad
 q_t b m_{2r}\ll J^{1/2+3d/2}.
\]
Here \(a_t\) is the matrix coefficient between the unit normalizations of \((I-P_0)A\Pi_C\mathbf1_{B(x,2r)}\) and \((I-P_0)A\Pi_C\mathbf1_{B(k,r)}\) for \(U_t(H_{\mathfrak P}/\sqrt8)\); \(P_0\) and \(\Pi_C\) average over the sphere and the rotational Clifford group \(C\), respectively. Since \(J/\sqrt N=J^{-1/4-d/2}\), this proves (1). The first bound of (4) of \(\texttt{mixed.md}\) gives (2). \(\square\)

[PROVED] **2.** At \(8\mid t\) let \(S^*=\lambda_t I+(q_t-\lambda_t)P_0\) on Clifford invariants, with
\[
 \lambda_t=\sqrt N\quad(\widetilde A=2I),\qquad
 \lambda_t=1+3u\sqrt N/(t+3)\quad(\rho_t,\ 0<u<1).
\]
With \(K_t[S^*]\) obtained by substituting \(S^*\) for \(S_t\) in the cap matrix element,
\[
 \frac{K_t[S^*](k)}{1+NL^2 rD_k(r)}
 \gg_u \frac{J^{3/4-d}}{1+t}.
 \tag{3}
\]
*Proof.* These are the two scalar compressions of 24B P2 and 26Z, with mass \(q_t\) on constants. Both \(S^*-\lambda_t I\) and \(A^2-bI\) preserve nonnegativity. The six Clifford images of \(k\) give a self-overlap of \(m_r/6\) between its two averaged caps for large \(J\). Thus \(K_t[S^*](k)\ge\lambda_t/6\). For nonzero \(a\in R^3\), \(H(a)\ge1\) by the integral norm of a nonzero coordinate, so \(D_k(r)=r\) by \(a=k\). Now \(NL^2r^2=J^{1/2+3d/2}\). \(\square\)

[PROVED] **3.** For \(0<d\le1/10\), with the preceding definitions,
\[
 \begin{gathered}
 \gamma=(7+9d)/8,\qquad
 G_{\mathfrak m}=\{v\in S_{\mathfrak m}(x):
    {\rm dist}(y_2(v),C_{\mathfrak m})\le J^{-\gamma}
    \ \lor\ |y_2(v)-y_2(\alpha_{\mathfrak m})|^2\in I_{\mathfrak m,c}\},\\
 |I_{\mathfrak m,c}|\le J^{2+\gamma}/T_c^2
 \ \Longrightarrow\
 \sup_x K_t(x;G)\le J^{\gamma+o(1)},\qquad
 \gamma=1-(1-9d)/8<1,\\
 \sup_{\mathcal U_t}W_t\le J^{1+3d/2+o(1)},\qquad
 \sup_{\mathcal U_t}W_t\le J^{1+o(1)}
 \ \Longrightarrow\ (0,5/2+d)\subseteq\mathfrak R_2 .
 \end{gathered}
 \tag{4}
\]
Here \(\mathfrak R_2\) is the set of two-round rates.

*Proof.* Apply (2) and the same annular count as in (1) with \(r^2J^{2+\gamma}=J^\gamma\). The supplied critical-depth estimate (26Z (1)) is \(\sup_{\mathcal R}a_t\le J^{-1/4+d+o(1)}\). Multiply by \(\sqrt N=J^{5/4+d/2}\) in the checked normalization and use \(W_t\le K_t\). The checked S2 reduction (24B P4) is \(\sup_{\mathcal R}a_t\le J^{1-(5/2+d)/2+o(1)}\Rightarrow (0,5/2+d)\subseteq\mathfrak R_2\); apply (1). \(\square\)

[OPEN] **4.**
\[
 \exists\, d\in(0,1/10]:\qquad
 \limsup_{t\to\infty}\frac{\log\!\left(1+\sup_{x\in\mathcal U_t}W_t(x)\right)}
                              {\log J}\le1,\qquad \sup\varnothing=0 .
\]

[PROVED] **5.** There exist finite positive measures on the records
\[
 (\alpha,u,v)\in X(\mathfrak m)\times S^2\times S^2
\]
with unit mass per true label \(\alpha\), its true relative content \(\mathfrak c_{\alpha\beta}=\operatorname{cont}_{\mathcal O}(\bar\alpha\beta)\) for every other label, satisfying the two-embedding cap bounds of \(\texttt{mixed.md}\), (2), and all the per-content anchored annular bounds of \(\texttt{quotients.md}\), (1), with \(J^{o(1)}\) losses. Keeping the shell weights of (1) of \(\texttt{mixed.md}\), there is a fixed \(x_*\in\mathcal U_t\) for all large \(t\) such that the corresponding kernels satisfy
\[
 W_t^{\rm model}(x_*)=J^{1+3d/2+o(1)},\qquad
 \sup_x K_t^{\rm model}(x)=J^{1+3d/2+o(1)}.
 \tag{5}
\]
Every record admits local quaternion coordinates of exact norm \(n_t m\) at both real places and every finite place. On the arithmetic orbit the angular coordinates of label \(\alpha\) are prescribed by \((u,v)=(y_1(\alpha),y_2(\alpha))\).

*Proof.* Take the measures \(\mu_\alpha\) of \(\texttt{model.md}\), (1)–(2). For the two real coordinates take \(\sqrt{n_i}\,g_i\), where the unit quaternions \(g_i\) carry \(k\) to \(u,v\) respectively. At each finite place take \(\alpha\). Let \(x_*=(b_0^2-1,b_0,1)/|(b_0^2-1,b_0,1)|\), \(b_0^3-b_0-1=0\), \(b_0\in\mathbb R\). Equation (3) of \(\texttt{local.md}\) gives \(x_*\in\mathcal U_t\).
For the infimum defining \(W_t^{\rm model}\), choose an anchor record of first coordinate in \(B(x,3r)\) in each nonempty shell. Formula (1) of \(\texttt{model.md}\) bounds all deleted annuli, for each shell, by
\[
 O\left(\sum_{\mathfrak c\mid(n)}(\log J+36r^2 J^3)\right)=J^{1+o(1)} .
\]
The product-cap bound there and the arclength covering in \(\texttt{mixed.md}\), (4), bound every deleted conjugate neighborhood by \(J^{1+o(1)}\). Thus \(K_t^{\rm model}-W_t^{\rm model}\le J^{1+o(1)}\). Subtract this from \(K_t^{\rm model}(x_*)\asymp J^{1+3d/2}\) at fixed \(d>0\) to obtain (5). For any fractional product-cap cover of \(B(x_*,r)\times S^2\), integrating its covering inequality against \(\mu_{\mathfrak m}\) gives a cost at least \(\mu_{\mathfrak m}(B(x_*,r)\times S^2)\gg NM J^{1+3d/2}/(q_t b)\) by the last estimate of \(\texttt{model.md}\). Summing with the shell weights gives the same baseline exponent. \(\square\)
