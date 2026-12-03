[PROVED] Write \(z_i=a_i+b_i\sqrt2\) in coordinates \(i=0,1,2,3\), \(n_t=n_0'+n_1'\sqrt2\). The complete signed shell is given by
\[
 \begin{gathered}
 \sum(a_i^2+2b_i^2)=4n_0',\qquad \sum a_ib_i=2n_1',\\
 a_1\equiv a_2\equiv a_3\pmod2,\qquad
 z_0-z_1-z_2+z_3\in2O .
 \end{gathered}
 \]
*Proof.* The four coordinates of \(z/2\) in the order basis of Appendix E are
\(((z_0-z_1-z_2+z_3)/2,(z_1-z_3)/\sqrt2,(z_2-z_3)/\sqrt2,z_3)\). Comparing both coefficients of \(z\cdot z=4n_t\) gives the equalities. Pairing coordinates \(0,1\) with \(2,3\) at complementary sums exhausts the finite solutions. \(\square\)

[PROVED] With \(H=\langle e_0,e_3\rangle,\ G=\langle e_0,(3e_1+4e_2)/5\rangle\), let \(D_{\Pi},y_\Pi,V_\Pi\) be
\[
 (D_H,y_H,V_H)=(1,z_3,z_1^2+z_2^2),\qquad
 (D_G,y_G,V_G)=(5,3z_1+4z_2,(4z_1-3z_2)^2+25z_3^2).
 \]
Put \(\Pi(d)=\#\{w\in\mathcal S_t:|P_{\Pi^\perp}q|\le d\}\), \(\mathcal S_t=\{w\in\mathcal O:w\cdot w=n_t\}\). Then \(H\mathbf k=H,\ G\mathbf k\ne G\), and the exact tests in the plus embedding are
\[
 |P_{\Pi^\perp}q|^2=V_\Pi/(4D_\Pi^2n_t),\qquad
 \tan\theta=y_\Pi/(D_\Pi z_0)\quad(z_0>0).
 \]
*Proof.* Orthogonal projection in the indicated orthonormal bases gives both identities, and \(e_0\mathbf k=e_3\notin G\).
For the fixed-width sector take \(0\le y_\Pi<D_\Pi z_0,\ |P_{\Pi^\perp}q|\le1/4\). For a scaled packet replace the right side in the first inequality by \(N^{-a+\eta}D_\Pi z_0\) and the aperture by \(N^{-a}\). For a coordinate section \(z_j=b\), \(r^2=n_t^+-(b^+)^2/4\), hence \(r\le R/2\iff(b^+)^2\ge3n_t^+\). Maxima over these offsets give the two section columns of the count table. The ternary samples use \(z_1=0\) for \(H\), \(z_3=0\) for \(G\). Increasing lexicographic integer pairs and the first independent rows define the printed full minor. Deficiency gives \(\mathrm{null}\).

At \(n_t=1\), all \(a_i\) have the same parity. For \(\sum b_i^2=0,1,2\), the counts of signed solutions are respectively \(8+16,0,\binom42\,2^2\). Thus there are \(24\) projective units. The cube rotations give \(24\) Cliffords by the six images of one axis and four choices of the second. Appendix E embeds these in the shell. For the positive turn about axis \(j\), take the doubled numerator \(g_j=(2+\sqrt2)e_0+\sqrt2 e_j\), so \(g_j^+/(2\sqrt{n_1^+})\) has half-angle \(\pi/8\). On a doubled numerator \(z\) at depth \(t\) the next doubled numerator equals \(g_jz/2\) for even \(t\) and \((\sqrt2-1)g_jz/2\) for odd \(t\), by the ratio of shell norms. Ratios to the first nonzero coordinate identify projective classes at every depth. The commutation argument of \(04\) generates all minimum words after deleting previously represented classes. The \(H\)-state count uses \(z\mathbf k\bar z/(4n_t)\) and the projection aperture \(1/4\), equivalently chordal cap radius \(1/2\). \(\square\)

[PROVED] For a rational first-place block \(B\) and minus-place scalar \(R\), the squared length on \(z=a+b\sqrt2\) and the two-place covolume in \(K^d\) are
\[
 \|Bz^+\|^2+R^2\|z^-\|^2,\qquad (2\sqrt2)^dR^d|\det B|.
 \]
For the four test lattices put \(R=4,\ e=1/8,\ l=1/4,\ U=\frac15\left(\begin{smallmatrix}3&4\\-4&3\end{smallmatrix}\right)\). The plus blocks are
\[
 \begin{array}{c|c}
 H&(Rl^2)\oplus(Rl)\oplus(Re)\oplus(Re)\\
 G&(Rl^2)\oplus({\rm diag}(Rl,Re)U)\oplus(Re)\\
 {\rm ball}&(Re^2)\oplus(Re)I_3\\
 {\rm section}&(4Re^2/5)\oplus(Re)I_2
 \end{array}
 \]
where the section deletes coordinate \(1\) for normal \((3,4,0,0)/5\).
*Proof.* Use \(e_j,\sqrt2e_j\) as a \(\mathbb Z\)-basis and take the block determinant of the two embeddings. A squared cutoff \(C\) in a block suffices for all minima if it contains \(\epsilon_i e_i,\sqrt2\epsilon_i e_i\) for units \(\epsilon_i=(1+\sqrt2)^{j_i}\). One such cutoff is the ceiling of the largest, over \(i\), of the least larger squared length of these two vectors for \(|j_i|\le5\). If a vector has squared length \(\le C\), then
\[
 |a_i+b_i\sqrt2|\le P_i=\lceil\sqrt C\,\|(B^{-1})_{i,*}\|\rceil,\qquad
 |a_i-b_i\sqrt2|\le S=\lceil\sqrt C/R\rceil,
 \quad |a_i|,|b_i|\le(P_i+S)/2 .
 \]
Enumeration inside these integer limits is exhaustive. In increasing squared length the rank increments give the real minima using the rational coefficient pairs and the \(K\)-minima using the field coordinates. For orthogonal blocks the ordered union of the minima is exact because projections of short vectors lie in the corresponding short-vector spans and the separate short vectors embed in the sum. Field elements in the tables are ordered pairs \([a,b]\) denoting \(a+b\sqrt2\). \(\square\)

[PROVED] For \(m=e_3,\ n=\sqrt2(e_1-e_2),\ M=P_{m^\perp}(\mathcal O)\cap n^\perp\), the field Gram matrices of \(M,M^\vee\) in dual bases are
\[
 G_K=\begin{pmatrix}1/2&1/(2\sqrt2)\\1/(2\sqrt2)&3/4\end{pmatrix},\qquad
 G_K^{-1}=\begin{pmatrix}3&-\sqrt2\\-\sqrt2&2\end{pmatrix},\qquad
 {\rm covol}(M)=2,\quad {\rm covol}(M^\vee)=32 .
 \]
*Proof.* In order coordinates the \(n\)-pairings are \(0,1,-1,0\). Write \(b_j\) for the four order basis vectors, \(P=P_{m^\perp}\). Since \(P(b_1+b_2)-\sqrt2 Pb_3=e_0/\sqrt2\), the projected kernel has basis \(e_0/\sqrt2,(e_0+e_1+e_2)/2\). Taking dot products gives \(G_K\) and \(O\)-duality gives its inverse. For coefficients \(i+j\sqrt2,s+t\sqrt2\), the trace Gram matrices in the two blocks \((i,t),(j,s)\) are respectively
\[
 \left(\begin{pmatrix}1&1\\1&3\end{pmatrix},
 \begin{pmatrix}2&1\\1&3/2\end{pmatrix}\right),\qquad
 \left(\begin{pmatrix}6&-4\\-4&8\end{pmatrix},
 \begin{pmatrix}12&-4\\-4&4\end{pmatrix}\right).
 \]
Square roots of their determinant products are \(2,32\). For each block \(G\), \(x^TGx\le C=\max_iG_{ii}\) implies \(x_i^2\le C(G^{-1})_{ii}\), which gives exhaustive finite minima by rank increments. \(\square\)

[PROVED] The test curve
\[
 z=(mx,my,x^2-y^2,2xy),\qquad x,y\in O,\quad x^2+y^2=m^2
 \]
lies on \(z\cdot z=2m^4\). The fibre of \(l=z_3\) has at most four points. For odd \(p\nmid m\) with \(p\nmid{\rm N}(x^2-y^2)\), a four-row determinant on one \(p^kO^4\)-class with columns \(1,z_0,l,lz_0\) has norm divisible by \(p^{12k}\).

*Proof.* Squaring the four coordinates gives the norm identity. For \(l\ne0\), \(4x^2(m^2-x^2)=l^2,\ y=l/(2x)\). At \(l=0\) the four axis points exhaust the fibre. The Jacobian of \((x^2+y^2,2xy)\) is \(4(x^2-y^2)\). Since \(p\nmid m\), congruence of \(z\) implies congruence of \(x,y\). The one-parameter expansion of \(01\) gives \(2k\binom42=12k\) in the rational norm valuation. Enumerating \(a^2+2b^2\le m^2\) for \(x=a+b\sqrt2\) and pairing complementary field squares exhausts the displayed integral parameter set.

For the surface lift test use \(x_1^2+x_2^2+x_3^2=3,\ x_4=0\), at residue \((1,1,1,0)\). For the lifts modulo \(p^2\) the three \(O/pO\)-digits obey \(2(d_1+d_2+d_3)=0\), giving \(p^4\) lifts. For the rectangular block evaluate \(U^\alpha V^\beta,\ 0\le\alpha,\beta\le l\) at \((p^ki,p^kj)_{0\le i,j\le l}\). The Kronecker product of the two Vandermonde matrices gives
\[
 v_p(\det)=kl(l+1)^2+2(l+1)\sum_{j=0}^l v_p(j!).
 \quad\square
 \]

[NUMERICAL]
\[
 \begin{array}{c|r|r|r|r|r}
 t&|\mathcal S_t|&H(1/4)&G(1/4)&|\mathcal W_t|&
  |D_t\cap B_{\rm chord}(\mathbf k,1/2)|\\ \hline
 0&48&8&4&24&1\\
 1&144&8&6&72&1\\
 2&336&8&20&144&1\\
 3&720&8&50&288&1\\
 4&1488&72&64&576&9\\
 5&3024&200&214&1152&25\\
 6&6096&392&332&2304&49
 \end{array}
 \qquad
 \begin{array}{c|c}
 {\rm lattice}&{\rm covol}\\ \hline
 H&1024\\G&1024\\{\rm ball}&128\\{\rm section}&64\sqrt2/5
 \end{array}
 \]
\[
 \begin{array}{c|r|r|c}
 &\det G_{\rm tr}&{\rm covol}&(\lambda_1^2,\lambda_2^2,\lambda_3^2,\lambda_4^2)\\\hline
 M&4&2&(1,3/2,3/2,2)\\
 M^\vee&1024&32&(4,6,6,8)
 \end{array}
\]

[NUMERICAL]
\[
 \begin{array}{c|c|c|r|r|r|r|c}
 a&\eta&h&D_{\rm seed}&\#\Delta r&\#\Delta b&\max D_{\rm rich}
 & T/4-\max\,{\rm charge}\\ \hline
 73/200&1/500&1/20000&1249&201&40&1666&1/2500\\
 3/8&1/40&1/16000&999&1&400&1421&17/9600\\
 47/121&6/121&1/8000&1106&0&183&778&911057/177144000\\
 2/5&1/12&1/100000&14999&0&3335&10740&1484099/12006000000
 \end{array}
 \]
