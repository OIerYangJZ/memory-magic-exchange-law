[PROVED] Let \(B_0=251/96\), \((c_1,c_7)=(2/5,3/8)\), \((P_1,P_7)=(127/335,13/32)\), \((s_1,s_7)=(1721/4800,409/960)\), \((b_1,b_7)=(8917/32160,7/48)\). Fix \(\eta>0\). In the sets \(\mathcal Y_{j,t}(\kappa)\) of I2 (11), \(j=1,7\), retain precisely the septuples satisfying all of
\[
\begin{array}{ll}
 Q_{[7]}<N^{s_j},\qquad Q_I<N^{s_j+\eta}& (|I|=3),\\
 h_F>N^{1/240}&(F\text{ as in }\mathrm{forest\_grams}\,(2)),\\
 J(D_e,D_f)>N^{b_j}&(e,f\text{ vertex-disjoint}),\\
 \displaystyle\prod_{i\ {\rm marked}}H_i>N^{B_0-2+2c_j-(5-k)P_j}
       &(k=2,3,4;\ \text{all ordered pivots of }\mathrm{mixed\_minors}\,(4)).
\end{array}                                                            \tag{1}
\]
Here \(Q_I\) is the odd ideal norm in \(\mathrm{plucker}\,(5)\), \(h_F\) the primitive four-dimensional volume norm, \(J\) the mixed two-place minor, and \(H_i\) the primitive three-dimensional volume norm. Put \(\mathcal J_{j,t}^{\eta}(\kappa)\) equal to the image of the retained tuples under \(Y\mapsto H_{12}H_{23}H_{45}H_{67}\). With \(M_t=M_7(3/8)\), \(d_\eta=\min(\eta/4,7/4640)\),
\[
 \begin{split}
 \sum_{j=1,7}|\mathcal I_{j,t}(\kappa)\setminus\mathcal J_{j,t}^{\eta}(\kappa)|
 &\ll N^{B_0+o(1)}+N^{-d_\eta+o(1)}M_t,\\
 \#\{Y:\operatorname{rank}_K (\operatorname{Re}(\bar z_i z_l))_{i,l\le7}\le3\}
 &\ll N^{81/32+o(1)}
 \end{split}                                                           \tag{2}
\]
where the second count ranges over all coarse parents and ordered shell-state septuples in them, with one fixed lift per state.

*Proof.* Apply \(\mathrm{primitive\_sections}\,(4)\), \(\mathrm{forest\_grams}\,(2)\) and \(\mathrm{mixed\_minors}\,(3),(5)\) to the preimages of the difference. Apply \(\mathrm{rank\_three}\,(2)\) to the second assertion, using definiteness of the first embedding. \(\square\)

[CONDITIONAL: I2 endpoint reduction (12)] Put
\[
 \lambda=\limsup_{t\to\infty}\log_N M_t,\quad
 \psi_\eta=\lim_{\kappa\downarrow0}\limsup_{t\to\infty}
 \log_N(1+|\mathcal J_{1,t}^{\eta}(\kappa)|+|\mathcal J_{7,t}^{\eta}(\kappa)|).
\]
For each fixed \(\eta>0\),
\[
 \max(B_0,\psi_\eta)=\max(B_0,\lambda).
                                                                        \tag{3}
\]
If \(\psi_\eta\le21/8-\delta\), \(\delta>0\), then with \(\Delta=\min(\delta,1/96)\),
\[
 M_7(3/8)\le N^{21/8-\Delta+o(1)},\qquad
 (0,8/3+8\Delta/21)\subseteq\mathfrak R_2 .                            \tag{4}
\]

*Proof.* Let \(\chi\) be the corresponding exponent for the unreduced \(\mathcal I\). The images are nested in \(\kappa\); (2) and inclusion give
\[
 \psi_\eta\le\chi\le\max(B_0,\psi_\eta,\lambda-d_\eta).
\]
Use \(\max(B_0,\lambda)=\max(B_0,\chi)\). If \(\lambda>B_0\), then \(\lambda-d_\eta<\lambda\) forces \(\psi_\eta=\lambda\); otherwise both maxima are \(B_0\). At a fixed multiple of the parent radius, bounded covering and the seventh root give a cap exponent \(g=3/8-\Delta/7\). Set \(a=3/8\), \(\beta=1+(1-g)/a\); \(g\beta\le1\). At grid radius \(2^{-L}\), depths \(t\le L/a\) have counts \(\le2^{gt+o(t)}\). Beyond that depth, split a prefix leaving depth \(L/a+O(1)\) of the required parity. The count is \(\le2^{t-(1-g)L/a+o(t)}\) by the parity-ball split. For \(t\le\beta L+O(1)\) both bounds are \(\le2^{t/\beta+o(t)}\). At \(\alpha<\beta\) the Gibbs sum truncated at \(\lceil\alpha\log_2 K_{\rm grid}\rceil\le\alpha L+O(1)\) converges by its geometric gap. This proves (4). \(\square\)

[PROVED] For the extreme normal layer \(y=33/232\), \(p=31/116\), \(h_0=25/232\), let \(B_n^\Pi(\xi)\) count offsets with at least \(N^{p-\xi}\) shell points, as in \(\mathrm{offsets}\). At fixed balanced norm \(D=n\cdot n\),
\[
 \#\{n:\exists\Pi,\ |P_\Pi n^+|/|n^+|\le N^{-3/8+o(1)},\ B_n^\Pi(\xi)\ge N^{h_0-\delta}\}
 \ll N^{37/232+\xi+\delta+o(1)} .
                                                                        \tag{5}
\]
For such a normal, if \(h_0-\delta>4\xi\) and \(0\le\xi<p/4\), the projected integral rectangles of \(\mathrm{offset\_rectangles}\) have
\[
 R\gg N^{3/4-2\delta-4\xi-o(1)},\qquad
 \max_{0\ne v\in V^\perp\cap O^4} R(v)\gg N^{1/29-2\delta-5\xi-o(1)}.
\]
The checked unconditional rate bounds are \(\sup\mathfrak R_2\ge171/67\) and \(\sup\mathfrak R_{\rm all}\ge28/11\).

*Proof.* The scalar rectangle for each \(n\) is independent of \(\Pi\) at the indicated angle bound. Apply \(\mathrm{offsets}\,(3)\), then \(\mathrm{offset\_rectangles}\,(1),(4)\). The rate bounds are F3 and G1 with S4al. \(\square\)

[OPEN] With the order of limits in (3) and \(\mathrm{offset\_rectangles}\,(2)\),
\[
 \begin{split}
 &\exists\eta,\delta>0:\quad \psi_\eta\le21/8-\delta;\\
 &r_*<3/4\qquad (b_*<25/232);\\
 &\exists\,5/16<c\le3/8,\ \epsilon>0:\quad
 \sup_{v,x}\#\{g\in\mathcal W_j:|gv-x|\le 2^{-cj}\}\le2^{(3/8-\epsilon)j}
 \quad(j\gg1).
 \end{split}                                                           \tag{6}
\]

[PROVED] Let \(F_0=\{12,23,45,67\}\). Impose the common shell equation at both places, all scalar Gram minors of order five, all Plücker and quaternion cycle identities, and
\[
 z_i\in\mathbb H(A[1/2]),\qquad \bar z_i z_l\in\mathbb H(A[1/2])\quad(1\le i,l\le7).
\]
Impose integral-shell relative-word witnesses of levels \(S\le N\) on the four edges of \(F_0\) only. Even restricting to seven distinct Hopf images in one radius-\(N^{-2/5}\) cap, this system admits at least \(N^{24/5-o(1)}\) distinct products \(H_{12}H_{23}H_{45}H_{67}\). For genuine projective relative words \(q_{il}\) prescribed on *all* edges, with \(q_{ii}=1\), inverse symmetry, cycle identities, and even word distances, simultaneous realization by representatives of the depth-\(t\) parity ball up to common left translation is equivalent to
\[
                        \max_{i,l}d(o,q_{il}o)\le2t .                   \tag{7}
\]

*Proof.* At radius \(e/10\), \(e=N^{-2/5}\), the pool proof of \(\mathrm{models}\,(2)\) gives \(P=N^{6/5+o(1)}\) different integer labels with even relative words moving \(\mathbf k\) by at most \(e/10\). Replacing the covering radius by a fixed factor changes only constants in the pair lower bound and the level upper bound there. Take one witness per label. Its signed unit lift belongs to \(\mathbb H(A[1/2])\) since it has the form \(a/\sqrt{2^s}\) with \(2a\in A^4\). For prescribed unit pure directions \(v,w\) there are at most \(N^{o(1)}\) pool witnesses taking \(v\) to \(w\): the linear equation \(qv=wq\) cuts a real two-plane, and clearing \(2\sqrt{2^t}\) gives integral points of norm \(4N\) on that plane. Apply the binary norm argument of E5. A witness determines its level by its tree distance.

On \((1,2,3)\) start with \(1,q_{12},q_{12}q_{23}\). For fixed \(q_{12}\) at most \(N^{o(1)}\) choices of \(q_{23}\) repeat the first image, and both edge defects are nonzero. For each other component use \(u,uq_{il}\), where \(u\) is chosen from the same pool to avoid all coincidences with earlier images. Only a bounded union of the two-plane tests is excluded. Every resulting point moves the pole by at most \(e/5\). Multiply the seven unit lifts on the left by any one doubled integral norm-\(4n_t\) lift. This preserves the normalized relative rotations and carries the cap isometrically. The products and Gram matrices of these actual seven field vectors satisfy all the indicated identities. The construction permits \(\gg P^4\) ordered lists of forest labels. Every product has \(N^{o(1)}\) ordered factorizations by its polynomial height and the divisor bound. This proves the first assertion.

For (7) set \(g_i=q_{1i}\). Cycle closure gives \(q_{il}=g_i^{-1}g_l\). In the word tree the vertices \(g_i o\) have one parity. If their diameter is \(2s\le2t\), its midpoint \(m_0\) is a vertex at distance at most \(s\) from every one of them, by projection onto a diameter segment. All these distances have parity \(s\). For \(s\not\equiv t\pmod2\) move the centre to an adjacent vertex, permitted since \(s+1\le t\). Translate the resulting vertex to \(o\) by the transitive word action. Conversely any realization in that parity ball has pairwise distance at most \(2t\). Common left translation preserves all pair products and rotates all Hopf images together. \(\square\)
