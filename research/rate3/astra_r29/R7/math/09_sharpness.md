[PROVED] Let \(b_0\le\eta<2/5,\ \delta=\eta-b_0,\ k_0=2\delta/3,\ T=\{t_1\ge u\ge v\ge s\ge0:\ t_1+u+v+s\le3\eta\}\). Then
\[
 \exists\,\kappa>k_0:\quad
 \max_T\min\{v+s,\ 2\kappa+(u-\kappa)_+/4\}<3\eta/4
 \quad\Longleftrightarrow\quad \eta<28/335.                         \tag{19}
\]

*Proof.* On \(v+s\ge3\eta/4\) one has \(u\le9\eta/8\). At \(\kappa=k_0\) the second entry is at most the maximum in (12) without its error term. Below the endpoint both gaps are strictly positive. Increase \(\kappa\) slightly. Off this face the first entry is strictly smaller than \(3\eta/4\). The continuous minimum attains its maximum on \(T\), giving the strict inequality.

Conversely set \(X=(14k_0+3\eta)/9,\ v=s=X/2,\ t_1=u=(3\eta-X)/2\). Since \(0\le k_0<2\eta/3\), one has \(u\ge v\ge k_0\). Then
\[
 v+s=X=2k_0+(u-k_0)/4,\qquad
 X-3\eta/4=(56k_0-15\eta)/36=(67\eta-112b_0)/108 .
\]
The second entry is nondecreasing in \(\kappa\). At equality the width vector is \(\eta(9/8,9/8,3/8,3/8)\) and \((k_0,2k_0,(u-k_0)/4)=\eta(15/56,15/28,3/14)\). The formal counts \(\lfloor N^{2k_0}\rfloor\) classes with \(\lfloor N^{X-2k_0}\rfloor\) points attain the two exponents and \(X-2k_0=(v-k_0)+(s-k_0)\). These parameters belong to the optimization domain in (19). \(\square\)

[PROVED] In the separate real and local models on \(d+1\) hyperplanes, the column exponent \(I_d[(d+2)\delta+3b_0]\) and the local sum \(S_d\) from (5) are attained. At \(\kappa=2\delta/3\) their excess is
\[
 I_d[(d+2)\delta+3b_0]-\kappa S_d=I_d(\delta/3+3b_0)>0,\qquad d\ge1.  \tag{20}
\]

*Proof.* At the first place take \(d+1\) slices \(y=c_a\) of
\[
 \left(1-U,Bx,ey,ez\right),\qquad
 U=\frac{B^2x^2+e^2(y^2+z^2)}{1+\sqrt{1-B^2x^2-e^2(y^2+z^2)}},
\]
with distinct fixed \(c_a\) in a small interval. As \(N\to\infty,\ B\to0,\ e/B\to0\). The scaled chart columns \(U^\ell(Bx)^i(ey)^j(ez)^k/(B^{2\ell+i}e^{j+k})\), \(i=0,1\), tend to \(2^{-\ell}x^{2\ell+i}y^jz^k\). Their span has basis \(\lceil n/2\rceil+j+k\le d\) for the monomials \(x^ny^jz^k\). Divisibility by \(\prod_{a<m}(y-c_a)\) decreases the allowed \(y\)-degree by \(m\) separately for each pair \((n,k)\). At residual degree \(r=d-m\) the restriction basis is \(\{x^nz^k:0\le k\le r,\ 0\le n\le2(r-k)\}\), of size \((r+1)^2\). Choose that many evaluation points from an open square with full rank, since a polynomial vanishing on the square is zero. Successive restrictions give a nonzero limiting determinant. At the other real place use nonsingular sphere sections at distinct parallel offsets in \((-1,1)\). Division by the monic quadratic in one variable and evaluation on both real sheets over an open disc force the linear remainder of any vanishing polynomial to be zero. Thus the real section points are Zariski dense. Successive restrictions thus admit full evaluation blocks of the same sizes. Restoring \(R_\pm^{S_d}\) gives the exact exponent of (3) since the fixed-degree coordinate changes and inverses are bounded. These are independent row choices at the two embeddings.

Over \(\mathbb C[[\pi]]\) choose \(d+1\) constant smooth parallel sections of the sphere with distinct offsets. In the split chart on each take \(U=U_0+i\pi^k,\ V=V_0+j\pi^k,\ 0\le i,j\le r\), where the affine homogenizer at the base is a unit. Earlier section factors are units there, and the changes of basis on the restriction spaces have nonzero constant determinants. Dehomogenization costs units. The rectangle determinant is the Kronecker product determinant of two Vandermonde matrices, of valuation
\[
 2(r+1)\,k\binom{r+1}{2}=k r(r+1)^2.
\]
The calculation holds at a good split odd place whenever the offsets stay distinct and the digit differences and basis determinants are units. Summing yields \(kS_d\). Substitution of \(S_d/I_d=(3d+5)/2\) proves (20). \(\square\)

[PROVED] For \(8\mid t,\ 0<c<1,\ \mu\in\{\mu_{2I},\mu_{\rho_t}\}\) and every positive phase lift,
\[
 C_t^\mu(\mathbf k,e)\ge N^{1/2-o(1)},\qquad
 \sum_F(a_F^\mu)^4\ge N^{4/5-o(1)}.                                \tag{21}
\]

*Proof.* The supplied pole controls have pole masses \(b_t=\sqrt N\) and \(b_t=1+3c\sqrt N/(t+3)\), respectively. The cap contains the pole and its cell masses sum to at least \(b_t\). For \(\#F\asymp N^{2/5}\), Hölder gives
\[
 \sum_F(a_F^\mu)^4\ge b_t^4/(\#F)^3\gg_c (t+3)^{-4}N^{2-6/5}.
\]
Thus these positive measures violate both the exponent \(127/335\) and the input fourth-moment exponent \(2/5\). \(\square\)

[OPEN] For \(\eta=28/335\), \(\displaystyle
 \exists C<\infty:\quad
 \sup_{x,J:\,|J|\ll eN^\eta}\ \min_{\#\mathcal H\le C}
 \big|Z_J\setminus\bigcup_{H\in\mathcal H}H\big|\le N^{3\eta/4+o(1)}.\)

[OPEN] \(\displaystyle
 \exists\,\epsilon>0,\ C<\infty:\quad
 \sup_{\substack{0\le\eta\le28/335+\epsilon\\x,J:\,|J|\ll eN^\eta}}
 N^{-3\eta/4}\min_{\#\mathcal H\le C}
 \big|Z_J\setminus\bigcup_{H\in\mathcal H}H\big|\le N^{o(1)}.\)

[OPEN] \(\displaystyle
 \exists\,\epsilon>0:\quad C_t(2^{-2t/5})\le N^{127/335-\epsilon+o(1)}.\)
