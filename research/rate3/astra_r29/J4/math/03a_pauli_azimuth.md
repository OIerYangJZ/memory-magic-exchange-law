[PROVED] Let \(O=\mathbb Z[\varpi],\ \varpi=\sqrt2,\ N=2^n,\ n\ge1,\ m_n=\varpi^n(1+\varpi)^{n\bmod2}\), and \(z=2w\) for either signed primitive numerator of a word in \(\mathcal W_n\). Put \(q=z^+/(2\sqrt{m_n^+}),\ x=p_k(q)=qk\bar q\),
\[
 \alpha=z_0+i z_3,\qquad \beta=z_1+i z_2,\qquad
 D=\beta\bar\beta,\qquad u_D=D^+/(4m_n^+).
\]
For \(x\ne\pm k\) write \(e^{i\phi(x)}=(x_1+ix_2)/|x_1+ix_2|\). Then
\[
 \alpha\bar\alpha=4m_n-D,\qquad x_3=1-2u_D,\qquad
 e^{i\phi(x)}=-i\,\frac{\alpha^+\beta^+}{|\alpha^+\beta^+|},\qquad
 |u_D-u_{D'}|\ge(16N)^{-1}\quad(D\ne D').
 \tag{1}
\]
Let \(M=|\mathcal W_n|\asymp N,\ \mu=M^{-1}\sum_{w\in\mathcal W_n}\delta_w,\ h=4N^{-3/8}\). Let \(\mathcal A\) average rotations of \(S^2\) about \(k\) with probability Haar measure. For the projected ball and polynomial kernels \(H_k,Z_k\) of 03_projected_spectrum (2),
\[
 \sup_{y\in S^2}(\mathcal A(p_k)_*\mu)(B(y,r))
       \ll N^{o(1)}r^2\qquad (N^{-1/2}\le r\le\pi),
 \qquad
 \|\mathcal A H_k\mu\|_\infty+\|\mathcal A Z_k\mu\|_\infty
       \le N^{o(1)} .
 \tag{2}
\]

*Proof.* Quaternion multiplication gives \(x_1+ix_2=-2i\alpha^+\beta^+/(4m_n^+)\). Since \(0\le D^\pm\le4m_n^\pm\), \(|\operatorname N(D-D')|\ge1\) gives (1). For a fixed \(D\) each of the two binary norm equations has \(N^{o(1)}\) solutions in \(O[i]\). Indeed if \(\gamma\bar\gamma=d\ne0\), then \((\gamma)\) divides \((d)\) in the integers of \(\mathbb Q(\sqrt2,i)\), and \(|\operatorname N_{\mathbb Q(\sqrt2)/\mathbb Q}d|\le16N\). E5's ideal-divisor bound gives \(N^{o(1)}\) possibilities. Generators of a given ideal with the same relative norm differ by a unit with all conjugates of modulus one, of which there are \(O(1)\) by the degree-four coefficient bounds. For \(d=0\) only \(\gamma=0\) occurs. Thus the atom at \(u_D\) of the latitude marginal has mass \(\le N^{-1+o(1)}\).

Use latitude \(u=(1-x_3)/2\), for which \(\sigma=du\,d\phi/(2\pi)\) is uniform spherical probability. After \(\mathcal A\), assign uniform azimuth also at each pole. Spread each latitude uniformly over \([u_D-(64N)^{-1},u_D+(64N)^{-1}]\cap[0,1]\), preserving azimuth. The intervals are disjoint, of lengths \(\gg N^{-1}\). The new measure has density \(\le N^{o(1)}\). The polar angle is \(2\arcsin\sqrt u\), with derivative \(1/\sqrt{u(1-u)}\). Its integral on an interval of length \(a\) is \(O(\sqrt a)\) by splitting at \(1/2\). Thus spreading displaces points by \(O(N^{-1/2})\), giving the cap bound in (2). The kernels commute with azimuthal averaging on the projected measure. The ball kernel is \(\ll h^{-2}\mathbf1_{\{\theta\le3h\}}\), and the polynomial kernel is \(\ll h^{-2}(1+\theta/h)^{-4}\) by 03_projected_spectrum (2). Dyadic summation gives (2). \(\square\)

[PROVED] Fix a real even \(\chi\in C_c^\infty((-2,2))\) equal to one on \([-1,1]\). For \(J\ge1,\ U_\gamma\) rotation about \(k\) by \(\gamma\), set
\[
 K_J(\gamma)=\sum_{b\in\mathbb Z}\chi(b/J)e^{ib\gamma},\qquad
 T_J f(y)=\int_{-\pi}^{\pi}K_J(\gamma)f(U_{-\gamma}y)\,\frac{d\gamma}{2\pi}.
\]
With \(P\mu\) conjugacy average and \(\tau=\mu-P\mu\),
\[
 \sup_{J\ge1,\ 1\le p\le\infty}\|T_J\|_{p\to p}\ll_\chi1,\qquad
 \|T_J Z_k\tau\|_\infty+\|T_J H_k\tau\|_\infty\ll_\chi N^{o(1)}J .
 \tag{3}
\]

*Proof.* Twice differencing the coefficients gives \(|K_J(\gamma)|\ll_\chi J(1+J|\gamma|)^{-2}\) on \([-\pi,\pi]\), by \(\sum_b|\Delta^2\chi(b/J)|\ll_\chi J^{-1}\) and the trivial \(O(J)\) bound. Integration gives the operator estimate. For \(f\ge0,\ |T_J f|\ll_\chi J\mathcal A f\). Apply (2) and 03_projected_spectrum (3) to the two positive parts. \(\square\)

[CONDITIONAL: Parzanchevski and Sarnak, Super-Golden-Gates for PU(2), Eq. (3.10)] Uniformly in \(J\ge1\),
\[
 \|T_J Z_k\tau\|_8+\|T_J H_k\tau\|_8
       \le N^{-1/32+o(1)}J^{3/4}.                                  \tag{4}
\]

*Proof.* For either kernel \(F=Z_k\tau,H_k\tau\), 03_projected_spectrum (4) and its ball-kernel estimate give \(\|F\|_2\ll(n+1)N^{-1/2}h^{-1}\). Apply (3) at \(p=2\) and \(\|T_JF\|_8\le\|T_JF\|_2^{1/4}\|T_JF\|_\infty^{3/4}\). \(\square\)

[PROVED] Let \(\mathcal R\subset (O/\varpi^3O)^4\) consist of the residues \(r\) for which
\[
 \left((r_0-r_1-r_2+r_3)/2,\ (r_1-r_3)/\varpi,\
       (r_2-r_3)/\varpi,\ r_3\right)\in O^4\setminus\varpi O^4
\]
on any lifts. For \(r\in\mathcal R\) define
\[
\begin{aligned}
 \mathcal B(d;a,b)
 &=\{c+if\in O[i]:c^2+f^2=d,\ (c,f)\equiv(a,b)\bmod\varpi^3O\},\\
 E_m(\gamma)&=(\gamma^+/|\gamma^+|)^m\quad(\gamma\ne0,\ m\in\mathbb Z).
\end{aligned}
\]
For integer \(m\ne0\), bounded functions \(F(D)\), \(V(z_0)\), and \(W_\pm=\{2w:w\in\mathcal O,\ w\bar w=m_n,\ w\notin\varpi\mathcal O\}\),
\[
\begin{aligned}
 &\frac{1}{2M}\sum_{\substack{z\in W_\pm\\p_k(q)\ne\pm k}}
    V(z_0)F(D)e^{im\phi(p_k(q))}\\
 &\quad=\frac{(-i)^m}{2M}
 \sum_{\substack{D\in O\\0<D^\pm<4m_n^\pm}}F(D)
 \sum_{r\in\mathcal R}
 \left(\sum_{\alpha\in\mathcal B(4m_n-D;r_0,r_3)}
            V(\Re\alpha)E_m(\alpha)\right)
 \left(\sum_{\beta\in\mathcal B(D;r_1,r_2)}E_m(\beta)\right).
\end{aligned}                                                       \tag{5}
\]
In (5) \(V\) may be any cut in \(s_\pm=(1-(z_0^\pm)^2/(4m_n^\pm))^{1/2}\). Both sides vanish if \(4\nmid m\).

*Proof.* The order-coordinate and primitivity tests of 01_trace_axes (1) depend only on \(z\bmod\varpi^3O\), since \(2=\varpi^2\). After both signs are included (1) separates the two Gaussian factors at fixed \(D,r\). Poles correspond precisely to \(D=0,4m_n\) and have zero nonzero-order azimuthal projection as point measures fixed by every \(U_\gamma\). These facts give (5). Conjugation by the Clifford unit \((1+k)/\varpi\) permutes \(W_\pm\), fixes \(z_0,z_3,D\), and adds \(\pi/2\) to \(\phi\) since the unit commutes with \(k\). Thus the sum equals \(i^m\) times itself. \(\square\)

[PROVED] For \(8\mid n\) and a probability normalization \(\nu_*\) of any positive lift of either \(\widetilde A=2I\) or \(\rho_n\),
\[
 \min\{(\mathcal A H_k\nu_*)(k),(\mathcal A Z_k\nu_*)(k)\}
       \gg N^{1/4}/(n+3).
\]
*Proof.* The checked pole mass gives \((p_k)_*\nu_*(\{k\})\gg N^{-1/2}/(n+3)\). Every \(U_\gamma\) fixes \(k\), and both kernels at angular separation zero are \(\gg h^{-2}\). \(\square\)
