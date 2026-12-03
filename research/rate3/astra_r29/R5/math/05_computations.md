[PROVED] Let \((e_0,e_1,e_2,e_3)=(1,i,j,k)\), \(s=\sqrt2\), \(l\) a positive odd integer, \(h=1+l^2,\ f=-l e_1+e_2\). For \(M=P_{m^\perp}\mathcal O\cap n^\perp\),
\[
 \begin{array}{c|c|c|c|c|c}
 &m& n& A\text{-basis }B\text{ of }M &\Delta(M)&\Delta(M^\vee)\\ \hline
 1&e_3&s(l e_1-e_2)& e_0/s,\ (l e_0+e_1+l e_2)/2&h&64/h\\
 2&e_1+l e_2&2e_0&(f/h+e_3)/s,\ e_3&4/h&16h
 \end{array} \tag{C1}
\]

*Proof.* Write the order basis as \(E=(e_0,(e_0+e_1)/s,(e_0+e_2)/s,(e_0+e_1+e_2+e_3)/2)\). Pairings of \(n\) with \(E\) are \((0,l,-1,(l-1)/s)\) and \((2,s,s,1)\) respectively, giving primitivity. For family 1, eliminate the coefficient of \(E_2\) in \(n\cdot w=0\). The projected generators are \(e_0,\ ((1+l)e_0+e_1+l e_2)/s,\ b=(l e_0+e_1+l e_2)/2\). The second minus \(sb\) equals \(e_0/s\). For family 2, zero scalar part gives generators \(e_1+e_2+e_3,(e_2+e_3)/s,(e_1+e_3)/s\), up to signs. Their projections are \(s(1-l)b+l e_3,\ b,\ -l b+(1+l)e_3/s\), with \(b=(f/h+e_3)/s\). Since \(s(1+l)/s-l=1\), these generate \(Ab+Ae_3\). At both places the basis areas are \(\sqrt h/(2\sqrt2)\) and \(1/\sqrt{2h}\), respectively. Multiplication of their products by \((2s)^2\) yields the displayed covolumes. Equivalently, the dual basis matrix is \(B(B^{\mathsf T}B)^{-1}\) and for either matrix \(C\)
\[
 \Delta(CA^2)^2=\det\big(\operatorname{Tr}(v_i\cdot v_j)\big)_{v_i,v_j\in(C,sC)} .
\]
\(\square\)

[PROVED] Put \(p=(1,2,3,4),\ v=(1,1,-1,0),\ \Pi=\langle p,v\rangle_{\mathbb R}\), and
\[
 \mathcal B_d=\{n\in\mathcal O^*:|P_\Pi n^+|^2\le4,\ |P_{\Pi^\perp}n^+|^2\le d,\ |n^-|^2\le4\}.
\]
For \(d\le15/16\), its nonzero points are obtained by imposing
\[
 4-(p\cdot n^+)^2/30-(v\cdot n^+)^2/3\le d
\]
on the 48 vectors \(\pm2e_j,\ (\pm1,\pm1,\pm1,\pm1),\ s(\pm e_i\pm e_j)\ (i<j)\).

*Proof.* Write \(n=a+sb,\ a,b\in\mathbb Z^4\). The pairings with \(E\) give \(a_0\equiv a_1\equiv a_2\equiv a_3\bmod 2\) and \(\sum b_i\equiv0\bmod 2\). Also \(|a|^2+2|b|^2=(|n^+|^2+|n^-|^2)/2\le4+15/32<5\). If \(b\ne0\), the parity condition forces two entries \(\pm1\) and \(a=0\). Otherwise the parity of \(a\) gives exactly the two remaining families. All have squared length four at both places, and \(p\perp v\). \(\square\)

[NUMERICAL] \(\displaystyle
 \begin{array}{c|rrrr}
 d&1/8&3/8&1/2&15/16\\ \hline
 \#((\mathcal B_d\setminus0)/\{\pm1\})&1&2&4&6\\
 \dim_K\langle\mathcal B_d\rangle_K&1&2&3&4
 \end{array}\ .\)

[PROVED] For the squared successive minima in the two-place lattice of (T2) take \(R_-=R\), \(W=(R\lambda^2,R\lambda,Re,Re)\). The axial frame gives four single-coordinate blocks. The tilted frame gives the two blocks on \((e_0,e_1),(e_2,e_3)\) with row frames
\[
 (1,l),\,(-l,1)\quad\text{divided by }\sqrt{1+l^2},\qquad
 (l;W_\parallel,W_\perp)=(2;W_1,W_3),\ (3;W_2,W_4).
\]
For a block energy \(D(x)=|\operatorname{diag}(W_{\rm block})U_{\rm block}x^+|^2+R^2|x^-|^2\), its real and \(K\)-minima are obtained by exact rank increments in the finite list \(0<D(x)\le B\), ordered in the \(+\) embedding, whenever that list contains a real spanning set. The full lists are the sorted unions.

*Proof.* The scalar components \(a+sb\) satisfy
\[
 |a+sb|\le L_+=\lceil\sqrt B/\min W_{\rm block}\rceil,\qquad
 |a-sb|\le L_-=\lceil\sqrt B/R\rceil .
\]
Thus \(|a|,|b|\le(L_++L_-)/2\) and \(|a-sb|\le L_-\) gives finite integer intervals. In a single coordinate \(u=(1+s)^j,su\) are real independent in the two embeddings and have energies \(D(u),2D(u)\). The smallest dyadic upper bound for \(2D((1+s)^j)\) among \(0\le j<10\) suffices. In a two-coordinate block, use \(e_i,se_i\) and \(B=2(\max W_{\rm block}^2+R^2)\). In either field of scalars the span of all vectors of energy \(\le b\) in the orthogonal sum is the direct sum of the spans from its blocks, by projection and by zero extension. Real rank is the rational rank of the integer coefficient tuples, since the embedding and scaling maps are invertible real linear maps. In the tables \([a,b]=a+b\sqrt2\). For \(ab<0\) its sign is \(\operatorname{sgn}(a)\operatorname{sgn}(a^2-2b^2)\). \(\square\)

[PROVED] For \(z=2w,\ z_j=a_j+sb_j\in A\), membership in \(\mathcal S_t\) is equivalent to
\[
 \begin{gathered}
 \sum(a_j^2+2b_j^2)+s\sum 2a_j b_j=4n_t,\qquad
 z_1-z_3,\ z_2-z_3\in sA,\qquad z_0-z_1-z_2+z_3\in2A .
 \end{gathered} \tag{C2}
\]
For the exact-word recursion let \(\widehat T_j=(2+s)e_0+s e_j,\ j=1,2,3\). Prepending \(R_j(\pi/4)\) to a word with normalized doubled numerator \(z\) at depth \(t\) has doubled representative
\[
 z'=(s-1)^{t\bmod2}\widehat T_j z/2 \qquad (\text{norm } z'\cdot z'=4n_{t+1}). \tag{C3}
\]

*Proof.* In order coordinates \(c_i\in A\), one has
\[
 z=(2c_0+s(c_1+c_2)+c_3,\ sc_1+c_3,\ sc_2+c_3,\ c_3).
\]
Back substitution and the norm give (C2). Pair sums \((a_j^2+2b_j^2,2a_jb_j)\) for two coordinates can be matched with complementary sums for the other two. Each rational component is bounded by the rational component of \(4n_t\). For (C3), the normalized unit of \(\widehat T_j\) is \(\cos(\pi/8)+e_j\sin(\pi/8)\), and \(\sqrt{n_{t+1}/(n_t n_1)}=(s-1)^{t\bmod2}\) at \(+\). Projective signs are identified. The 24 depth-zero representatives are the 48 doubled Clifford lifts in the preceding finite body computation before the perpendicular constraint, modulo sign, since their normalized units are coordinate units, signed half-coordinate sums, and signed coordinate pairs divided by \(s\), all of which permute the signed Pauli axes by conjugation. Distinct normalized representatives give distinct projective elements. Equation (X1) permits precisely the prependings with next axis different from the preceding first axis for a new exact-depth word. Multiplying all smaller same-parity lifts by \(s\) raises the norm parameter from \(n_{t-2}\) to \(n_t\). \(\square\)

[NUMERICAL] \(\displaystyle
 \begin{array}{c|rrrrrrr}
 t&0&1&2&3&4&5&6\\ \hline
 \#\mathcal W_t&24&72&144&288&576&1152&2304\\
 \#\mathcal S_t&48&144&336&720&1488&3024&6096
 \end{array}
 \qquad
 2\#\mathcal W_t+\mathbf1_{t\ge2}\#\mathcal S_{t-2}=\#\mathcal S_t\quad(0\le t\le6)
 \)
with \(\mathcal S_{-1}=\mathcal S_{-2}=\varnothing\).

[PROVED] For the two test planes
\[
 \Pi_0=\langle e_0,e_3\rangle_{\mathbb R},\qquad
 \Pi_1=\langle e_0+2e_1,e_2+3e_3\rangle_{\mathbb R},
\]
put \(h^+/d=|P_{\Pi^\perp}z^+|^2\), where the pairs \((h,d)\) are
\[
 (z_1^2+z_2^2,1),\qquad
 (2(z_1-2z_0)^2+(z_3-3z_2)^2,10).
\]
The chordal radius \(1/4\) and the critical transverse radius \(R^{-8/5}\) have exact tests
\[
 1024h^+\le 63(4d)n_t^+,\qquad (h^5 n_t^3)^+\le(4d)^5 ,
\]
respectively.

*Proof.* Divide by \(|z^+|^2=4n_t^+\). For the first test use (T6) and \((1/4)^2(1-(1/4)^2/4)=63/1024\). For the second take the fifth power in \(|P_{\Pi^\perp}q|^2\le(n_t^+)^{-8/5}\). At the projective radius \(N^{-2/5}\) the exact-word test is \(h^+/(4dn_t^+)\le x-x^2/4,\ x=N^{-4/5}\). Enclose \(x\) by dyadics of denominator \(2^{64}\) using \(x^5 N^4=1\). Since \(x-x^2/4\) increases on \([0,1]\), comparisons resolved at either end are exact. The enclosing signed-shell transverse test is \((h^5N^4)^+\le(4dn_t^+)^5\).

For both planes the cell index for \(b\) cells is \(\lfloor b\theta/(2\pi)+1/7\rfloor\bmod b\). The fine and coarse moments use \(b=\lceil2\pi R^{8/5}\rceil,\lceil2\pi R^{7/5}\rceil\), respectively, for \(t\ge1\). The bin-edge gap is \(\operatorname{dist}(b\theta/(2\pi)+1/7,\mathbb Z)\). The selected coarse section in each occupied cell maximizes the number with one value of \(z_1-z_2\). The three depth-split summands count \(W\in\mathcal W_n\) with \(D_jW\in T_{1/4}([\Pi\cap S^3])\), including cancellations. \(\square\)

[NUMERICAL] With \(\Pi=\Pi_1,\ t=6\), the chordal count in \(\mathcal W_6\), its three depth-split summands for \(u=1,\ n=5\), the signed critical count and the fine fourth moment are
\[
 (168,\ (112,64,64),\ 216,\ 120816).
\]

[PROVED] For the finite rational exponent table use coordinates \((\xi,u,g,p)\), \(0\le\xi\le1/5,\ p\ge3\xi/4\), and the closed polytopes
\[
 \begin{array}{ll}
 g\le a:&0\le u\le\xi,\quad0\le g\le a-2u,\quad 3p\le g-2/5+3u,\quad
                 a-g-u-\xi\gtreqless0,\\
 g\ge a:&u=0,\quad a\le g\le2,\quad p\le2-g .
 \end{array}
\]
The table maximizes the rank-wise fourth-power upper exponents minus \(a+2\xi\) on the first two polytopes and minus \(a\) on the third, with the \(P_d\) bounds of (S5)–(S6). Its unrestricted \(\xi\) entry is \(\mathrm{null}\).

*Proof.* In each polytope the tested functions are affine. A nonempty maximizing face of a bounded polytope contains a vertex, by successively maximizing independent coordinate functionals on the face. Each vertex in \(\mathbb R^4\) has four independent active rows, since otherwise a common null vector permits displacement in both directions. Four-row solves and the remaining rational inequalities suffice, also on fixed-\(\xi\) slices. \(\square\)

[NUMERICAL] For \(p=1009,\ y\in\{-3,\ldots,3\}^3\) in lexicographic order, take the first \(h_D\) independent ordinary evaluation rows modulo \(p\) at
\[
 q=\frac{(1-|y|^2,2y)}{1+|y|^2},\qquad
 (r,s_1,u,v)=
 ((3q_0+4q_1)/5-1,\ (5q_2+12q_3)/13,\ (-4q_0+3q_1)/5,\ (-12q_2+5q_3)/13).
\]
With \(\alpha=(i,j,k,l),\ j\le1,\ |\alpha|\le D\), columns in lexicographic \((j,i,k,l)\) order and the same selected rows,
\[
 \begin{array}{c|r|r|r}
 D&h_D&\det(q^\alpha)\bmod p&\det((r,s_1,u,v)^\alpha)\bmod p\\\hline
 2&14&278&278\\
 3&30&597&597
 \end{array}.
\]
