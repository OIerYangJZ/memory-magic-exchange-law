[PROVED] Let \(K=\mathbb Q(\sqrt2)\), \(O=\mathbb Z[\sqrt2]\), \(\sigma_\pm(\sqrt2)=\pm\sqrt2\), \(N=2^j\), \(R_\pm\asymp N^{1/4}\), \(e=N^{-a}\), \(B=N^{-a+\eta}\), \(0\le\eta<a\). For an oriented real two-plane \(\Pi\subset\mathbb R^4\) with orthonormal basis \(p,r\), put
\[
 q_\theta=p\cos\theta+r\sin\theta,\quad s_\theta=\partial_\theta q_\theta,\quad
 A_\theta=B^2P_{q_\theta}+BP_{s_\theta}+eP_{\Pi^\perp},\qquad
 T=2-5a+3\eta .
\]
Here \(P_x\) projects onto \(\mathbb R x\). For \(0\ne n\in O^4\) put
\[
 H_\theta(n)=R_+R_-|A_\theta n^+|\,|n^-|,\qquad
 L_\theta(n)^2=R_+^2|A_\theta n^+|^2+R_-^2|n^-|^2 .
\]
Let \(\mu_i,\lambda_i\) be the least thresholds for \(H_\theta,L_\theta\), respectively, at which the \(K\)-span has dimension at least \(i\). Then
\[
 2\mu_i\le\lambda_i^2\ll\mu_i,\qquad
 t_i=\log_N\mu_{5-i},\quad t_1\ge t_2=u\ge t_3=v\ge t_4=w,\qquad
 \sum t_i=T+O(1/\log N).
 \tag{1}
\]
For the eight real successive minima \(b_1,\ldots,b_8\) of the lattice in the \(L_\theta\)-norm,
\[
 \lambda_i\le b_{2i-1}\le b_{2i}\le\sqrt2\,\lambda_i\qquad(1\le i\le4).
\]
For a packet of full affine rank on the doubled integral shell, \(R_\pm=2\sqrt{\sigma_\pm n_j}\), the \(t_i\) are bounded below by \(-O(1/\log N)\) and give two-place coordinate widths \(O(N^{t_i/2})\).

*Proof.* Multiplication by \(\epsilon^l=(1+\sqrt2)^l\) preserves \(O^4\) and \(H_\theta\). Choose \(l\) so that the ratio \(R_+|A_\theta(\epsilon^ln)^+|/(R_-|(\epsilon^ln)^-|)\) belongs to \([1,\epsilon^2)\). Then \(2H_\theta(n)\le L_\theta(\epsilon^ln)^2\le(\epsilon^2+1)H_\theta(n)\). Bounded product-height vectors thereby have representatives in a bounded Euclidean lattice ball, which also proves attainment.

The lattice of the pairs \((R_+A_\theta n^+,R_- n^-)\) has covolume \((2\sqrt2)^4(R_+R_-)^4B^3e^2\asymp N^T\). A shortest independent flag has in an adapted orthonormal basis the property that every lattice vector with last nonzero coordinate \(i\) has length at least \(b_i\). Scaling coordinate \(i\) by \(1/b_i\) gives minimum at least one. Disjoint half-unit balls modulo this lattice yield \(\prod b_i\ll N^T\). Since \(2i-1\) real independent vectors have \(K\)-rank at least \(i\), \(\lambda_i\le b_{2i-1}\), giving \(\prod\mu_i\ll N^T\). The vectors of \(i\) independent \(K\)-rows and their \(\sqrt2\)-multiples are \(2i\) real independent two-place vectors since at the two embeddings each set of \(i\) rows has rank \(i\), and the multipliers are \(\sqrt2,-\sqrt2\). Thus \(b_{2i}\le\sqrt2\,\lambda_i\). Conversely take independent rows \(n_i\) realizing the \(\mu_i\). The two Hadamard inequalities give
\[
 \prod_i H_\theta(n_i)\ge (R_+R_-)^4 B^3e^2\,
 |\mathrm N_{K/\mathbb Q}\det(n_i)|\gg N^T .
\]
In a packet of first-place phase length \(O(B)\), transverse radius \(O(e)\), the first-place differences have widths \(O(R_+B^2,R_+B,R_+e,R_+e)\) by the unit-sphere equation, and the conjugate differences have length \(O(R_-)\). Thus \(|\mathrm N(n\cdot(z-z_0))|\ll H_\theta(n)\). In full affine rank some such integer is nonzero for each \(n\ne0\). The balanced rows give the asserted coordinate widths. \(\square\)

[PROVED] Write \(D=(-1,-1)_K\), \(k=ij\), \(\zeta=(1+k)/\sqrt2\), \(E=K[k]\). For the order
\[
 \mathcal O=O+O u_i+O u_j+O b,\qquad
 u_l=(1+l)/\sqrt2,\qquad b=(1+i+j+k)/2,
\]
its coordinate-dot-product \(O\)-dual \(\mathcal O^*\) and \(\mathcal O\) are right \(\mathbb Z[\zeta]\)-modules. The inclusions
\[
 2O^4\subseteq\mathcal O^*\subseteq O^4\subseteq\mathcal O\subseteq\tfrac12O^4
\]
give the same four width exponents up to \(O(1/\log N)\) on all three lattices. Both order lattices are invariant under quaternion conjugation and coefficientwise \(\sqrt2\mapsto-\sqrt2\). For a ball of a two-place norm on either lattice invariant under \(R_k:n\mapsto nk\), the dimension of its \(K\)-span belongs to \(\{0,2,4\}\), and the \(\mathbb Q\)-dimension of that span is divisible by four. The \(K\)-successive minima for that norm satisfy \(\lambda_1=\lambda_2,\ \lambda_3=\lambda_4\). For an \(E\)-linear endomorphism \(M\) of \(D\) regarded as a right \(E\)-space, \(\det_K M=\mathrm N_{E/K}(\det_E M)\). For invertible \(M\) and any odd prime ideal \(\mathfrak p\) of \(O\) with \(-1\) nonsquare in \(O/\mathfrak p\), \(v_{\mathfrak p}(\det_K M)\in2\mathbb Z\).

*Proof.* The displayed basis has coordinates in \(\tfrac12 O^4\), and \(i=\sqrt2u_i-1,\ j=\sqrt2u_j-1,\ k=2b-1-i-j\) give \(O^4\subseteq\mathcal O\). Taking the integral dot-product dual reverses these inclusions. Multiplying by \(2\) changes product height by \(4\). Also \(\zeta=\sqrt2(1+b)-u_i-u_j\in\mathcal O\), \(\zeta^2=k,\ \zeta^8=1,\ \zeta+\zeta^{-1}=\sqrt2\). Norm one at both places makes \(R_\zeta\) orthogonal, hence it preserves the dual as well. Quaternion conjugation sends \(u_l\) to \(\sqrt2-u_l\) and \(b\) to \(1-b\). Coefficient conjugation sends \(u_l\) to \(-u_l\) and \(b\) to \(b\). Both respect the integral dual pairing. If a ball is \(R_k\)-invariant its \(K\)-span is a right \(E\)-space, and \([E:K]=2\). For the determinant identity, tensor with \(E\) over \(K\). The two \(K\)-embeddings identify \(E\otimes_K E=E\oplus E\), and the two blocks of the endomorphism have conjugate determinants. Writing \(\det_E M=x+yk\) gives \(\det_K M=x^2+y^2\). After division of \(x,y\) by the common uniformizer power \(\min(v_{\mathfrak p}x,v_{\mathfrak p}y)\), the sum of the residue squares is nonzero. \(\square\)

[PROVED] In a Hopf plane \(\Pi=g\langle1,k\rangle_{\mathbb R}\) take \(q_\theta=g\exp(k\theta)\), \(|g|=1\). Then \(R_k\) transports the \(\theta\)-norm to the \((\theta+\pi/2)\)-norm, and \(R_\zeta\) transports it to the \((\theta+\pi/4)\)-norm on the order and its dual. On \(O^4\) the first transport is exact and the second holds up to fixed commensurability. Quaternion conjugation transports the norms to the conjugate frame. Coefficient conjugation interchanges the weighted and isotropic places under simultaneous exchange of the parameters. Fixed-phase invariance of the norm under \(R_k\) fails for \(B<1\).

*Proof.* \(q_\theta k=s_\theta\), \(s_\theta k=-q_\theta\), \(\Pi^\perp k=\Pi^\perp\). The first-place rotation induced by \(\zeta\) has angle \(\pi/4\) in \(\Pi\). In the conjugate embedding both right actions preserve length. The coordinate matrix of \(R_k\) is a signed permutation, and \(R_\zeta=(I+R_k)/\sqrt2\). Quaternion conjugation is orthogonal and maps \(g\exp(k\theta)\) to \(\exp(-k\theta)\bar g\). Coefficient conjugation interchanges \(n^+,n^-\). If \(\widetilde H_\theta(n)=R_-R_+|A_\theta n^-|\,|n^+|\), then \(H_\theta(n^\bullet)=\widetilde H_\theta(n)\). Finally \(|A_\theta q_\theta|=B^2\) and \(|A_\theta(q_\theta k)|=B\). \(\square\)

[PROVED] Let \(\mathcal S_j=\{z=2w:w\in\mathcal O,\ w\bar w=n_j\}\). For a Hopf plane fix an orientation \(q_\theta=g\exp(k\theta)\), and let \(Z_J\) consist of the elements of \(\mathcal S_j\) whose first-place normalized transverse projection is at most \(Ce\) in length and whose phase belongs to \(J\). Define the difference module
\[
 \Gamma_J=\sum_{z,z'\in Z_J}O(z-z') .
\]
For \(b\in\mathbb Z\),
\[
 Z_J\zeta^b=Z_{J+b\pi/4},\qquad
 \Gamma_J\zeta^b=\Gamma_{J+b\pi/4}.
\]
Quaternion conjugation sends \(\Gamma_J\) to the difference module of the packet with conjugate frame. Coefficient conjugation sends it to the module for the shell \(n_j^-\) with the cap and phase conditions in the other embedding. The four heights in (1) are minima on the ambient integral forms, with \(Z_J\) entering their lower bounds through \(\Gamma_J\).

For \(n,m\in O^4\), write \(n=z_1+i z_2,\ m=y_1+i y_2\), with \(z_i,y_i\in O[k]\). Then
\[
 |\det_K(n,nk,m,mk)|_\pm
   =|\mathrm N_{E/K}(z_1y_2-z_2y_1)|_\pm .
\]
At every prime ideal \(\mathfrak p\) of odd residue characteristic where \(X^2+1\) is irreducible over \(O/\mathfrak p\), a nonzero such determinant has even \(\mathfrak p\)-valuation. The determinant of these four integral rows can be a unit.

*Proof.* The shell order is closed under right multiplication by \(\zeta^{\pm1}\), which preserves the norm, transverse radius and the rotated interval. Subtracting pairs gives the module identities. Both conjugations are additive bijections on the order, with the actions on the frame and places computed above. For odd \(j\) one can restore the shell norm after coefficient conjugation by multiplying by the central unit \(1+\sqrt2\), since \(n_j^+/n_j^-=(1+\sqrt2)^2\), and for even \(j\) this ratio is one. In the \(K\)-basis \(1,k,i,ik\), the four columns of the paired determinant are the restriction of scalars of the two-by-two matrix with columns \((z_1,z_2),(y_1,y_2)\). This basis is a signed permutation of the coordinate basis. Write its \(E\)-determinant as \(A+kB\). After extracting the common \(\mathfrak p\)-power of \(A,B\) in the local ring, irreducibility gives nonzero reduction of their sum of squares. The valuation of \(A^2+B^2\) is therefore \(2\min(v_\mathfrak p A,v_\mathfrak p B)\). The choice \(n=1,m=i\) gives a unit. \(\square\)

[PROVED] Let \(m\) denote normalized phase measure on \(\mathbb R/2\pi\mathbb Z\). Uniformly in \(\Pi,N,0<L<H\),
\[
 m\{\theta:\mu_1(\theta)\le L,\ \mu_2(\theta)\ge H\}
       \ll L/H,\qquad H\le R_+R_-e/\sqrt2 .
 \tag{2}
\]
For Hopf planes with \(O^4\) or an \(R_k\)-stable order lattice the bound holds for every \(H\). For \(B\)-separated midpoints and the parameters of (1), a bin
\[
 w\in[w_0,w_0+\delta],\qquad v\in[v_0,v_0+\delta],\qquad
 N^{v_0}\le R_+R_-e/\sqrt2
\]
contains \(O(B^{-1}N^{-(v_0-w_0)+\delta})\) midpoints. In the Hopf case the height restriction again drops.

*Proof.* \(O\) is norm-Euclidean. Rounding each coefficient of \(x+y\sqrt2\in K\) leaves coefficients in \([-1/2,1/2]\), whose norm has absolute value at most \(1/2\). For each \(K\)-line meeting the lattice nontrivially, the scalar multipliers parametrizing its intersection form a fractional ideal. Choose a generator and write the intersection as \(On\). Thus \(H_\theta(n)\) is the least product height on that line, since \(H_\theta(\alpha n)=|\mathrm N\alpha|H_\theta(n)\). This also applies to the order lattices.

Write \(\theta_n=\arg P_\Pi n^+\) when the projection is nonzero. Direct expansion gives
\[
 H_\phi(n)^2=d_n^2+f_n^2\sin^2(\phi-\theta_n),\qquad
 (d_n^2,f_n^2)=(R_+R_-|n^-|)^2
 \big(B^4|P_\Pi n^+|^2+e^2|P_{\Pi^\perp}n^+|^2,\,
 (B^2-B^4)|P_\Pi n^+|^2\big).
 \tag{3}
\]
With zero projection take \(f_n=0\). For \(n\in O^4\setminus\{0\}\), a nonzero coordinate has absolute integral norm at least one, hence \(|n^+||n^-|\ge1\). Since \(B\ge e\), \(\max_\phi H_\phi(n)\ge R_+R_- e |n^+||n^-|\ge H\) under (2)'s restriction. In the Hopf case, for the generator of a minimizing line at a phase of the event, \(H_{\theta+\pi/2}(n)=H_\theta(nk)\ge H\) because \(n,nk\) are \(K\)-independent.

It suffices to take \(L/H<1/100\). Denote the event in (2) by \(S\). Each line minimizing somewhere on \(S\) has \(d_n\le L\), \(f_n\ge\sqrt{H^2-L^2}\). Around each of its two minimum phases form an arc \(I\) of radius \(H/(8f_n)\). The sublevel \(H_\phi(n)\le L\) lies in these arcs and in them has total length \(O(L/f_n)\), by (3). On \(3I\), (3) gives \(H_\phi(n)<H\). Every point of \(S\cap3I\) consequently has this same minimizing line, as two independent lines of height \(<H\) contradict \(\mu_2\ge H\). Hence \(|S\cap3I|\ll (L/H)|I|\). The set of lines is finite since balancing at a phase with height at most \(L\) bounds both embedded vectors there, and \(\|A_\phi^{-1}\|\) is uniformly bounded in \(\phi\) at fixed \(N\). Choose arcs in decreasing length, retaining those disjoint from earlier retained arcs. Their triple dilates cover all the arcs, so summation proves (2).

For \(|\phi-\theta|\le B\), \(\|A_\phi A_\theta^{-1}\|\ll1\) since on \(\Pi\) the rotation off-diagonal entries after scaling are bounded by \(B^{-1}|\sin(\phi-\theta)|\) and on \(\Pi^\perp\) the operator is the identity. The inverse obeys the same bound. Thus \(H_\phi\asymp H_\theta\), \(\mu_i(\phi)\asymp\mu_i(\theta)\). Thicken each midpoint to a disjoint arc of radius \(B/4\) and apply (2) with \(L=C N^{w_0+\delta}\), \(H=C^{-1}N^{v_0}\). For \(L\ge H/100\) the trivial arc count gives the same estimate up to a constant. \(\square\)
