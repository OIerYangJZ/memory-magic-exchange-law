[PROVED] \(\mathbf P_1.\) Put \(K=\mathbb Q(\sqrt2)\), \(O=\mathbb Z[\sqrt2]\), \(\sigma_\pm(\sqrt2)=\pm\sqrt2\), \(N=2^t\), \(R=\sqrt{\sigma_+(n_t)}\asymp N^{1/4}\), \(a=8/5\), \(e=N^{-2/5}\), \(\lambda=R^{-a+\xi}\). Let \(Z_J=\{2w:\ |\pi(w)-x|\le e,\ \theta(w)\in J\}\) in the signed parity-ball shell of D0.3, \(|J|\ll\lambda\). For \(D\ge2,\ 0<\xi<(D-1)/(5(D+2))\),
\[
 Z_J\subset V(Q,P_D),\quad Q=Z\cdot Z-4n_t,\quad
 P_D\in O[Z]_{\le D}\setminus(Q),\quad
 \max_{\gamma,\sigma}|[Z^\gamma]P_D^\sigma|\ll_D R^{D(h-1)},\quad
 h=\binom{D+3}{3}+\binom{D+2}{3}.
\]

*Proof.* In the two embeddings set \(R_\sigma=2\sqrt{\sigma(n_t)}\asymp R\), \(q_\sigma=z^\sigma/R_\sigma\). Then \(q_\sigma\cdot q_\sigma=1\). For \(x=\pi(g)\), \(|g|=1\), \(\Pi=g\langle 1,k\rangle_{\mathbb R}\), D0.2–D0.3 give \(2|P_{\Pi^\perp}q_+|=|\pi(w)-x|\). In an orthonormal frame \(U\) at the midpoint of \(J\), write \(Uq_+=(1+r,s,u,v)\). With \(|\theta-\theta_J|\ll\lambda\),
\[
 1+r=\sqrt{1-u^2-v^2}\cos(\theta-\theta_J),\qquad
 |r|\ll\lambda^2,\quad |s|\ll\lambda,\quad |u|+|v|\ll e .
\]
Use \(\mathcal M_D=\{X^\gamma:|\gamma|\le D,\ \gamma_2<2\}\). Division in \(X_2\) by \(Q\) preserves the degree bound. Uniqueness of the monic remainder gives independence, including over \(K\). For each of the three unrestricted variables the sum of its exponents in the three-variable simplex of degree \(m\) is \(\sum_{j=1}^m\binom{m-j+3}{3}=\binom{m+3}{4}\). Thus the four sums and their total are
\[
 (A,B,A,A),\quad B=\binom{D+2}{3},\quad
 A=\binom{D+3}{4}+\binom{D+2}{4}=\frac{D+1}{2}B,\qquad S=3A+B .
\]
In normalized coordinates define two maps on normal forms, with \(Y=(r,s,u,v)\), \(e_1=(1,0,0,0)\),
\[
 f\longmapsto {\rm rem}_{s}\, f(U^{\mathsf T}(Y+e_1)),\qquad
 g\longmapsto {\rm rem}_{q_2}\,g(Uq-e_1).
\]
The divisors are \(s^2+2r+r^2+u^2+v^2\) and \(q_2^2+q_1^2+q_3^2+q_4^2-1\). Substitution takes each relation to the other. Each composition is the identity by uniqueness of remainders. The expansion uses at most \(D\) linear factors of coefficients \(\le1\) in modulus and at most \(\lfloor D/2\rfloor\) successive square replacements along each term. Both matrices and both determinants are \(O_D(1)\).

For any \(h\) rows put \(\Delta=\det(z^\gamma)\in O\). Extracting \(R_\sigma^{|\gamma|}\) from each column, using the preceding map at \(+\), and expanding at each place gives
\[
 |\Delta^-|\ll_D R_-^S,\quad
 |\Delta^+|\ll_D R_+^S\lambda^{2A+B}e^{2A},\qquad
 2S-(a-\xi)(2A+B)-2aA
 =B\left((D+2)\xi-\frac{D-1}{5}\right)<0.
\]
Hence \(|N_{K/\mathbb Q}\Delta|<1\) for large \(R\), so \(\Delta=0\). At rank \(m<h\), choose \(m\) rows and \(m\) columns giving a nonzero minor, append any unused column, and take the alternating maximal minors. They vanish against the chosen rows and hence against every row. They have both-place height \(O_D(R^{Dm})\). For \(m=0\) the set is empty and \(P_D=1\) suffices. In all cases a nonzero normal form gives \(P_D\notin(Q)\). For \(0<\xi<1/5\), any \(D>(1+10\xi)/(1-5\xi)\) suffices. \(\square\)

[CONDITIONAL: base quadric lemma] \(\displaystyle D=2,\ \xi=1/100\ \Longrightarrow\ Z_J\subset V(Q,G),\quad \deg G\le2,\quad G\notin KQ\qquad\text{(round 27, coarse, first block).}\)

[PROVED] \(\mathbf P_2.\) Suppose \(0<\xi\le1/5\) and \({\rm aff}_K Z_J=K^4\). There are \(z_0\in Z_J,\ U_0\in{\rm Mat}_4(O)\cap{\rm GL}_4(K)\) and \(t_1\ge t_2\ge t_3\ge t_4\ge0\) with
\[
 x=U_0(z-z_0)\in O^4,\quad |x_i^\sigma|\ll T_i=R^{t_i/2},
 \qquad \sum_i t_i\le3\xi+O(1/\log R).
\]
The transformed shell has an integral equation \(F=0\) with nonsingular projective closure and positive definite leading part at both places. An integral \(P\notin(Q)\) of bounded degree and both-place height \(R^{O(1)}\) gives such a polynomial \(G\notin(F)\) with \(\deg G\le\deg P\). Every first-place affine plane has at most \(R^{o(1)}\) packet points in either coordinate system.

*Proof.* The two-place widths of differences are \(O(W_i)\) in the first frame, \(O(R)\) in the second, where \(W=(R\lambda^2,R\lambda,Re,Re)\). Embed \(n\in O^4\) as \(({\rm diag}(W)U n^+,Rn^-)\). The resulting real rank-eight lattice \(\Lambda\) has
\[
 {\rm covol}\,\Lambda=(2\sqrt2)^4 R^8\lambda^3e^2\asymp R^{3\xi}.
\]
Successively choose shortest lattice vectors outside the preceding real span, of lengths \(b_1\le\cdots\le b_8\). In orthonormal coordinates adapted to the flag, divide coordinate \(i\) by \(b_i\). A lattice vector with last nonzero coordinate \(i\) originally has length at least \(b_i\), so its new length is at least one. A ball of radius \(1/2\) injects modulo the new lattice up to its boundary. Thus \(\prod b_i\ll{\rm covol}\,\Lambda\). In the analogous greedy choice outside \(K\)-spans the \(i\)-th length is at most \(b_{2i-1}\), since a \(K\)-space of dimension \(i-1\) embeds into a real space of dimension \(2i-2\). The four integral rows so obtained have lengths \(L_i\), in decreasing order, with \(\prod L_i^2\le\prod b_i\). Cauchy–Schwarz gives \(|(n_i\cdot(z-z_0))^\sigma|\ll L_i\). For each \(i\) some such pairing is nonzero by affine rank, so its absolute integer norm gives \(L_i\gg1\). Take \(t_i=2\log_R\max(1,L_i)\).

All entries of \(U_0=(n_i)\) at both places are \(R^{O(1)}\), since every width is \(\ge R^{-O(1)}\). For \(d=\det U_0\ne0\), \(|1/d^\sigma|\le|d^{\sigma'}|\) at the opposite place. Thus \(U_0^{-1}={\rm adj}(U_0)/d\) has the same type of height bound. Set
\[
 F(x)=d^2 Q(z_0+U_0^{-1}x),\qquad
 G(x)=d^{\deg P}P(z_0+U_0^{-1}x).
\]
The substitution is invertible over \(K\), the multipliers clear all denominators, and \(d^2>0\) at both places. The homogenized change is invertible also at infinity. A real affine plane pulls back to a real affine plane. Three distinct points on the original sphere span their plane if they lie in one, since a line has at most two sphere points. The fixed-norm circle bound E5 then gives \(R^{o(1)}\), uniformly. \(\square\)
