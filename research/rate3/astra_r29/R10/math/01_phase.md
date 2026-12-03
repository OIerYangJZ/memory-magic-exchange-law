[PROVED] \(\mathbf{P1}\).
\[
 K=\mathbb Q(\sqrt2),\quad O=\mathbb Z[\sqrt2],\quad
 x^\pm=\sigma_\pm x,\quad \sigma_\pm(\sqrt2)=\pm\sqrt2,\quad
 N=2^j>1,\quad R_\pm\asymp N^{1/4},\quad c_R=R_+R_- .
\]
\[
 0\le\eta<a,\quad e=N^{-a},\quad B=N^{-a+\eta},\quad
 \Pi=\langle p,r\rangle_{\mathbb R},\quad (p,r)^t(p,r)=I_2,\quad
 q=p\cos\theta+r\sin\theta,\quad s=q',\quad
 A_\theta=B^2P_q+BP_s+eP_{\Pi^\perp}.
\]
\[
 H_\theta(n)=c_R|A_\theta n^+|\,|n^-|,\qquad
 L_\theta(n)^2=R_+^2|A_\theta n^+|^2+R_-^2|n^-|^2 .
\]
For \(F=H_\theta,L_\theta\), let
\(m_i(F)=\inf\{b:\dim_K\langle n\in O^4:F(n)\le b\rangle_K\ge i\}\).
Put \(\mu_i=m_i(H_\theta),\ \lambda_i=m_i(L_\theta)\).
With \(b_i\) the eight real successive minima of the embedded length lattice,
\[
 2\mu_i\le\lambda_i^2\le 2\sqrt2\,\mu_i,\qquad
 \lambda_i\le b_{2i-1}\le b_{2i}\le\sqrt2\lambda_i,\qquad
 t_i=\log_N\mu_{5-i},\qquad
 \sum t_i=T+O(1/\log N),\quad T=2-5a+3\eta .
\]
Put
\[
 n_j=\begin{cases}2^{j/2},&2\mid j,\\(2+\sqrt2)2^{(j-1)/2},&2\nmid j,\end{cases}
 \qquad \mathcal S'_j=\{2w:w\in\mathcal O,\ w\bar w=n_j\},\qquad R_\pm=2\sqrt{n_j^\pm}
\]
for the doubled shell. In a full affine rank packet of angular length \(O(B)\), and transverse radius \(O(e)\),
\[
 t_1\ge t_2=u\ge t_3=v\ge t_4=w\ge-O(1/\log N),\qquad
 \exists M\in M_4(O)\cap {\rm GL}_4(K):\quad
 |[M(z-z_0)]_i^\pm|\ll N^{t_i/2}.
\]

*Proof.* For \(U=1+\sqrt2\), \(|U^-|=(U^+)^{-1}\). Multiplication by \(U^k\) leaves \(H\) unchanged and multiplies the ratio of the two length summands before squaring by \((U^+)^{2k}\). Choose the ratio in \([1/U^+,U^+]\). Its sum with its reciprocal is at most \(2\sqrt2\). Discreteness of the length lattice then gives attainment for both minima. A \(K\)-space of dimension \(i-1\) has embedded real span of dimension \(2i-2\). For \(K\)-independent \(n_1,\ldots,n_i\), the \(n_h,\sqrt2 n_h\) are real independent in the two-place embedding by the invertibility of \(\left(\begin{smallmatrix}1&\sqrt2\\1&-\sqrt2\end{smallmatrix}\right)\) and the full column rank at each place. This gives the three inequalities for \(b\).
\[
 D=\operatorname{covol}\{(R_+A_\theta n^+,R_-n^-):n\in O^4\}
 =(2\sqrt2)^4 c_R^4 B^3e^2 .
\]
In orthonormal coordinates adapted to a shortest independent flag, a vector with last nonzero coordinate \(i\) has length \(\ge b_i\). Division of coordinate \(j\) by \(b_j\) gives minimum \(\ge1\). Packing a half-unit ball gives \(\prod b_j\ll D\). The determinant of the flag gives \(D\le\prod b_j\). Hence \(\prod\mu_i\asymp D\). The same proof in \(K\)-dimension \(m\) gives \(\prod_{i\le m}\lambda_i^2\asymp_m D\) for a free embedded \(O\)-lattice scaled separately at the places.

For \(z^+/R_+=(\sqrt{1-|y|^2}\cos\phi,\sqrt{1-|y|^2}\sin\phi,y)\) in the midpoint frame, \(|y|\ll e,\ |\phi|\ll B\). Thus \(|R_+^{-1}A_\theta^{-1}(z-z_0)^+|\ll1\), \(|(z-z_0)^-|\le2R_-\).
For each \(0\ne n\in O^4\) full rank supplies a difference with \(n\cdot(z-z_0)\ne0\). Its absolute integral norm is between \(1\) and \(O(H_\theta(n))\). Choose independent rows successively at the four product minima, balance by units, and reverse their order. Their two evaluations satisfy the claimed bounds. In particular the forms are chosen in the fixed module \(O^4\) at the midpoint of each interval. \(\square\)

[PROVED] \(\mathbf{P2}\). In \(D_K=(-1,-1)_K\) put \(k=ij,\ E=K[k],\ \zeta=(1+k)/\sqrt2,\ u_l=(1+l)/\sqrt2,\ b=(1+i+j+k)/2\),
\[
 \mathcal O=O+O u_i+O u_j+O b,\qquad
 \mathcal O^*=\{x:x\cdot\mathcal O\subset O\}.
\]
\[
 2O^4\subset\mathcal O^*\subset O^4\subset\mathcal O\subset\tfrac12 O^4,
 \qquad \mathcal O\zeta=\mathcal O,\quad \mathcal O^*\zeta=\mathcal O^*,\quad
 \mathcal L\mathbb Z[\zeta]=\mathcal L\quad(\mathcal L=\mathcal O,\mathcal O^*).
\]
For \(q_\theta=g\exp(k\theta),\ |g|=1\), \(R_k:n\mapsto nk\) transports both norms at \(\theta\) to those at \(\theta+\pi/2\), and \(R_\zeta\) transports them to \(\theta+\pi/4\). The transports are lattice isometries for the two order lattices, and \(R_k\) is a lattice isometry on \(O^4\). On \(O^4\) the \(\pi/4\) minima agree up to absolute factors. For an \(R_k\)-invariant centered ball in an \(R_k\)-stable lattice its \(K\)-span has even dimension. Fixed-phase invariance of the length norm fails for \(B<1\).

*Proof.* \(i=\sqrt2u_i-1,\ j=\sqrt2u_j-1,\ k=2b-1-i-j\). Dualize the inclusions. Multiplication by 2 multiplies product heights by 4. Thus
\[
 \mu_i(O^4)/4\le\mu_i(\mathcal O)\le\mu_i(O^4)\le\mu_i(\mathcal O^*)\le4\mu_i(O^4).
\]
In the order,
\(\zeta=\sqrt2(1+b)-u_i-u_j,\ \zeta^2=k,\ \zeta^8=1,\ \zeta+\zeta^{-1}=\sqrt2\).
Right multiplication by \(\zeta\) is orthogonal at each place, hence preserves the dual pairing. For \(v=k,\zeta\), put \(\beta=\pi/2,\pi/4\), respectively. Then
\[
 R_v^+q_\theta=q_{\theta+\beta},\quad R_v^+s_\theta=s_{\theta+\beta},
 \quad A_{\theta+\beta}R_v^+=R_v^+ A_\theta,\quad |R_v^-n^-|=|n^-|.
\]
\(R_k\) is a signed permutation. \(R_\zeta=(I+R_k)/\sqrt2\), with \(R_\zeta(1)=(1+k)/\sqrt2\notin O^4\). At fixed phase \(|A_\theta q_\theta|=B^2<B=|A_\theta(q_\theta k)|\). An invariant span is a right \(E\)-space, so its \(K\)- and \(\mathbb Q\)-dimensions are multiples of 2 and 4. If all balls are invariant the successive \(K\)-minima occur in equal pairs. \(\square\)

[PROVED] \(\mathbf{P3}\). Let \(\mathcal S'_j=\{2z:z\in\mathcal O,\ z\bar z=n_j\}\), \(Z_J\subset\mathcal S'_j\) the signed tube packet in the frame of \(\mathbf{P2}\), \(\Gamma_J=\sum_{z,z'\in Z_J}O(z-z')\). For \(b'\in\mathbb Z\),
\[
 Z_{J+b'\pi/4}=Z_J\zeta^{b'},\qquad
 \Gamma_{J+b'\pi/4}=\Gamma_J\zeta^{b'} .
\]
Quaternion conjugation transports both modules and norms to the conjugate frame. Coefficient conjugation transports them to the exchanged places with the shell norm conjugated. For \(n=z_1+i z_2,\ m=y_1+i y_2,\ z_i,y_i\in O[k]\),
\[
 |\det_K(n,nk,m,mk)|_\pm=
 |\mathrm N_{E/K}(z_1y_2-z_2y_1)|_\pm .
\]
For invertible right \(E\)-linear \(M\), \(\det_K M=\mathrm N_{E/K}\det_E M\). At every odd prime ideal where \(-1\) is nonsquare this determinant has even valuation.

*Proof.* Right multiplication preserves the shell equation and transverse radius and adds \(b'\pi/4\) to the phase. Apply its inverse and take differences. Quaternion conjugation gives \((\bar u_l,\bar b)=(\sqrt2-u_l,1-b)\) and \(\bar q_\theta=\exp(-k\theta)\bar g\). Coefficient conjugation gives \((u_l^\bullet,b^\bullet)=(-u_l,b)\) and \((n^\bullet)^\pm=n^\mp\). Both maps preserve the order and dual, and
\[
 H_\theta(n^\bullet)=c_R|A_\theta n^-|\,|n^+|,\qquad
 L_\theta(n^\bullet)^2=R_+^2|A_\theta n^-|^2+R_-^2|n^+|^2 .
\]
For odd \(j\), \(n_j/n_j^\bullet=(1+\sqrt2)^2\), and for even \(j\) this ratio is 1. In the signed coordinate basis \((1,k,i,ik)\), the paired columns are the restriction of scalars of the two columns over \(E\). Base change to \(E\) splits the two conjugate blocks. For \(\det_E M=x+ky\), take out the common valuation of \(x,y\). A nonzero residue pair cannot have zero sum of squares. The valuation is \(2\min(v_{\mathfrak p}x,v_{\mathfrak p}y)\). \((n,m)=(1,i)\) gives absolute determinant 1. \(\square\)

[PROVED] \(\mathbf{P4}\). For normalized Lebesgue measure \(m\) on the phase circle, \(0<L<H\), and arbitrary \(\Pi\) on \(O^4\),
\[
 S=\{\theta:\mu_1(\theta)\le L,\ \mu_2(\theta)\ge H\},\qquad
 H\le c_R e/\sqrt2\quad\Longrightarrow\quad m(S)\ll L/H .
\]
On the Hopf planes of \(\mathbf{P2}\) the conclusion holds for every \(H\) on \(O^4\) and either order lattice.

*Proof.* Rounding the two coefficients in \(K\) gives a norm remainder \(|x^2-2y^2|\le1/2\) for \(|x|,|y|\le1/2\). Thus \(O\) is a PID. Each nonempty lattice line has a generator \(n\) with intersection \(On\). Its least height at every phase is \(H_\phi(n)\) since a nonzero integral scalar has absolute norm at least one. Write \(p_n=P_\Pi n^+,\ h_n=P_{\Pi^\perp}n^+,\ c_n=c_R|n^-|\). Directly,
\[
 H_\phi(n)^2=d_n^2+f_n^2\sin^2(\phi-\theta_n),\quad
 d_n^2=c_n^2(B^4|p_n|^2+e^2|h_n|^2),\quad f_n^2=c_n^2(B^2-B^4)|p_n|^2 ,
 \qquad \theta_n=\arg p_n\pmod\pi
\]
with arbitrary \(\theta_n\) when \(p_n=0\). On \(O^4\),
\(\max_\phi H_\phi(n)\ge c_Re|n^+||n^-|\ge c_Re\) by a nonzero integral coordinate. In the Hopf case a minimizing generator at \(\theta\in S\) satisfies
\(H_{\theta+\pi/2}(n)=H_\theta(nk)\ge H\), since \(nk\notin Kn\) by \(k^2=-1\).
Thus every line minimizing somewhere on \(S\) has \(d_n\le L,\ f_n^2\ge H^2-L^2\). Balancing a vector of height \(\le L\) and using \(\sup_\theta\|A_\theta^{-1}\|\le1/\min(B^2,e)\) puts representatives in a bounded lattice ball. Thus finitely many lines occur.

Assume \(L/H<1/100\). Otherwise use \(m(S)\le1\). Around the two minima of each such line take arcs \(I\) of radius \(H/(8f_n)\). The sublevel \(H_\phi(n)\le L\) is in these arcs since \(\arcsin(L/f_n)\le2L/f_n\). On \(3I\),
\[
 H_\phi(n)^2\le L^2+9H^2/64<H^2 .
\]
At \(\phi\in S\cap3I\), any line attaining \(\mu_1\le L\) must therefore be \(Kn\), hence
\( |S\cap3I|\ll L/f_n\ll (L/H)|I|\).
Retain disjoint arcs in decreasing order of length. A rejected arc lies in the triple of an intersecting retained arc of at least its length. Thus \(|S|\le\sum_{I\ {\rm retained}}|S\cap3I|\ll 2\pi L/H\). \(\square\)

[PROVED] \(\mathbf{P5}\). For phase intervals of lengths \(\asymp B\) forming a partition, or \(\gg B\)-separated test phases, and a bin of the ambient minima of mesh \(\Delta\) with lower endpoints \((v_0,w_0)\),
\[
 \#J_{\rm bin}\ll B^{-1}N^{-(\min(v_0,d)-w_0)_++\Delta},
 \qquad d=\tfrac12-a .
\]
For the Hopf lattices replace \(\min(v_0,d)\) by \(v_0\). At mesh \((\log N)^{-1/2}\) there are \(O((1+\sqrt{\log N})^4)=N^{o(1)}\) full-rank width bins.

*Proof.* For \(|\phi-\theta|\ll B\) the planar scaled rotation has diagonal entries \(\cos(\phi-\theta)\) and off-diagonal moduli \(B^{\pm1}|\sin(\phi-\theta)|\). It and its inverse are uniformly bounded. The transverse block is the identity. Thus \(C^{-1}\mu_i(\theta)\le\mu_i(\phi)\le C\mu_i(\theta)\). Thicken each counted phase by a disjoint arc of length \(cB\). Use \(L=C N^{w_0+\Delta}\), \(H=c' N^{\min(v_0,d)}\), with \(c'\) respecting both the comparison and \(c_Re/\sqrt2\). Apply \(\mathbf{P4}\) for \(L<H\) and the trivial measure bound otherwise. Use \(H=c'N^{v_0}\) in the Hopf case. In fact \(c_R\min(B^2,e)\le\mu_1\le\mu_4\le c_R B\) on \(O^4\), by a nonzero coordinate norm for the lower bound and the four coordinate rows for the upper bound. All four ambient exponents are bounded for fixed \(a,\eta\). \(\square\)

[PROVED] \(\mathbf{P6}\). For an embedded free \(O\)-lattice with \(O\)-basis \(v_1,\ldots,v_m\), write \(H_0=\max_i H_\theta(v_i)\). The ball \(L_\theta^2\le4\sqrt2 H_0\) contains representatives attaining all product, length and real successive minima. For the phase event of \(\mathbf{P4}\), define \(A_0=B^2P_\Pi+eP_{\Pi^\perp}\). A representative of every line with \(\min_\theta H_\theta\le H\) occurs in
\[
 R_+^2|A_0 n^+|^2+R_-^2|n^-|^2\le 2\sqrt2 H .
\]
Writing \(z_i=A_i+B_i\sqrt2\), the finite doubled-shell equations are
\[
 z\in\mathcal S'_j\quad\Longleftrightarrow\quad
 \begin{cases}
 A_i,B_i\in\mathbb Z,\quad z_1-z_3,\ z_2-z_3\in\sqrt2 O,\quad z_0-z_1-z_2+z_3\in2O,\\
 \sum_{i=0}^3(A_i^2+2B_i^2)+2\sqrt2\sum_{i=0}^3 A_iB_i=4n_j .
 \end{cases}
\]

*Proof.* \(\mu_m\le H_0\), \(b_{2m}^2\le2\lambda_m^2\le4\sqrt2 H_0\) by \(\mathbf{P1}\). Balance independent product-minimizing rows by units. The phase expansion in \(\mathbf{P4}\) gives \(\min_\theta H_\theta(n)=c_R|A_0 n^+||n^-|\), to which the same unit balancing applies. Finally \(2(a+b u_i+c u_j+d b_0)\), \(b_0=(1+i+j+k)/2\), has coordinates \((2a+\sqrt2(b+c)+d,\sqrt2 b+d,\sqrt2 c+d,d)\). Solving for \(a,b,c,d\in O\) gives the first line, and expanding \(z\cdot z\) gives the second. \(\square\)
