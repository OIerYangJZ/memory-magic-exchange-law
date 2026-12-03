**1.** [PROVED] Let \(K=\mathbb Q(\sqrt2)\), \(O=\mathbb Z[\sqrt2]\), \(n\in O\) totally positive, \(Q(w)=\sum_{i=1}^4 w_i^2-n\), \(R_\sigma=\sqrt{n^\sigma}\), \(R_* =\max(1,R_+,R_-)\). Put
\[
 V_D=K[w]_{\le D}/((Q)\cap K[w]_{\le D}),\quad
 b=\dim V_D=\binom{D+3}{3}+\binom{D+2}{3},\quad D,M\ge1 .
\]
For \(s\) distinct \(p\in O^4\cap\{Q=0\}\), the conditions \(\operatorname{ord}_p(F|_Q)\ge M\) have a matrix over \(O\) of rank \(r\le s\binom{M+2}{3}\). If \(r<b\), their common kernel contains a nonzero section with integral normal-form coefficients \(c_\nu\) satisfying, for an absolute \(C\),
\[
 \max_{\nu,\sigma}|c_\nu^\sigma|\le C\big(C b(2D)^M R_*^D\big)^{r/(b-r)} .
\]

*Proof.* Monic division gives the basis \(w_1^{i_1}\cdots w_4^{i_4}\), \(i_1\le1,\ \sum i_h\le D\). At \(p\), choose \(p_l\ne0\). The three derivations \(X_i=w_l\partial_i-w_i\partial_l\), \(i\ne l\), annihilate \(Q\). In local coordinates \((w_i)_{i\ne l}\), each acts as \(w_l\partial_i\). Thus the ordered products \(X^\alpha\), \(|\alpha|<M\), give a triangular transformation of the jets, with order-\(j\) diagonal \(p_l^j\ne0\). The entries at either embedding are at most \((2D)^M R_*^D\) by successive differentiation of the basis monomials. Keep \(r\) independent rows. For coefficient vectors in \(\{a+b'\sqrt2:0\le a,b'\le H,\ a,b'\in\mathbb Z\}^{b}\) there are \((H+1)^{2b}\) inputs and at most \((Cb(2D)^M R_*^D H)^{2r}\) outputs, since both embeddings bound the two integer coordinates. Take \(H=\lfloor(Cb(2D)^M R_*^D)^{r/(b-r)}\rfloor+1\) and subtract two inputs of equal output. \(\square\)

**2.** [PROVED] For a nonzero section \(F\in V_D\) and five affinely independent real points \(P_i\) on a positive-radius three-sphere,
\[
                  \sum_{i=1}^5\operatorname{ord}_{P_i}(F|_Q)\le4D .
\]
The uniform bound \(M/D\le4/5\) is sharp.

*Proof.* Homogenize at degree \(D\) on \(\overline Q\subset\mathbb P^4\). The homogeneous vectors \((1,P_i)\) form a basis. Write the quadratic form in this basis as \(q(x)=\sum_{i<j}b_{ij}x_ix_j\). Here \(b_{ij}=-|P_i-P_j|^2\ne0\). Choose \(Z=[z]\in\overline Q(\mathbb C)\) with \(F(Z)\ne0\), all \(z_i\ne0\), and
\[
      L_C(z)=\sum_{i<j,\ i,j\in C} b_{ij}z_iz_j\ne0
              \qquad(2\le |C|\le4,\ C\subset\{1,\ldots,5\}).
\]
Indeed \(q\) is irreducible, and no \(L_C\) is a multiple of \(q\). Put \(w_{ij}=b_{ij}z_i z_j\), \(t_1=0\). In
\[
             H(s)=\sum_{i<j}w_{ij}\prod_{h\ne i,j}(s-t_h)
\]
the cubic coefficient is \(q(z)=0\). The remaining three coefficients are homogeneous forms of degrees \(1,2,3\) in \([t_2:t_3:t_4:t_5]\in\mathbb P^3\). They have a common complex projective zero. Indeed take a plane in the linear zero locus. If its quadratic restriction is zero or reducible, restrict the cubic to a line contained in the quadratic zero locus. Otherwise its conic is linearly equivalent over \(\mathbb C\) to \([u^2:uv:v^2]\), and the cubic restriction is a binary sextic. In each case a common zero exists.

At a collision \(t_h=\tau\) for precisely \(h\in C\), \(|C|\ge2\), the coefficient of \((s-\tau)^{|C|-2}\) in \(H\) is \(L_C(z)\prod_{h\notin C}(\tau-t_h)\). All five times cannot coincide since \(t_1=0\) and the other four define a projective point. Thus the five \(t_i\) are distinct. Homogenizing
\[
       \gamma_i(s)=z_i\prod_{j\ne i}(s-t_j),\qquad
       q(\gamma(s))=H(s)\prod_i(s-t_i)=0
\]
gives a morphism \(\mathbb P^1\to\overline Q\) without base points, through \(P_i\) at \(t_i\) and \(Z\) at infinity. The binary form \(F\circ\gamma\) of degree \(4D\) is nonzero and has orders at least \(\operatorname{ord}_{P_i}(F|_Q)\) at the five distinct times. For equality take five affinely independent rational points of the unit sphere, for instance \(e_1,-e_1,e_2,e_3,e_4\), and the product of the five rational hyperplane equations, each through four of the points. Every such hyperplane is transverse to the sphere at its incident points since a tangent hyperplane meets the real sphere in a singleton. Every point thus has order four for this degree-five section. \(\square\)

**3.** [PROVED] For distinct real shell points \(P_1,P_2\), a nonzero section of degree at most \(D\) satisfies \(m_1+m_2\le2D\), where \(m_i=\operatorname{ord}_{P_i}(F|_Q)\). For one real shell point \(P\) of order \(m>D\), \(F|_Q\) is divisible in the filtered shell ring by \((1-P\cdot w/|P|^2)^{m-D}\), with residual degree at most \(2D-m\).

*Proof.* Choose a real sphere point \(Z\) outside \(\{F=0\}\) and the line \(P_1P_2\), since real sphere points are Zariski dense by stereographic parametrization. The plane through these three points cuts the sphere in a positive-radius circle. Its projective parametrization by quadratics pulls \(F\) back to a nonzero binary form of degree \(2D\).

At a single point rotate and rescale to unit coordinates \((1-U,x,y,z)\). Modulo \(x^2=2U-U^2-y^2-z^2\), the degree-filtered monomials are \(x^iy^jz^kU^l\), \(i\le1\). Their initial Taylor forms at the origin are \(2^{-l}x^iy^jz^k(x^2+y^2+z^2)^l\), of degree \(i+j+k+2l\). They are linearly independent, by the largest power \(i+2l\) of \(x\), its parity, and independence of the \(y^jz^k\). Thus \(i+j+k+2l\ge m\) for every supported term, whereas \(i+j+k+l\le D\), giving \(l\ge m-D\). Here \(U=1-P\cdot w/|P|^2\). For \(P\in K^4\) the factorization descends to \(K\), since multiplication by this power on the filtered spaces is an injective \(K\)-linear map. The factor vanishes on the real sphere only at \(P\). \(\square\)

**4.** [PROVED] Let \(D\ge1\) be the actual degree of a nonzero integral normal-form section \(F\), and let
\[
        S_\sigma=\sup_{|w|=R_\sigma}|F^\sigma(w)| .
\]
If \(F\) has order \(\ge M\) at a first-place point \(p\) with \(1\le M\le2D\), then for \(0<\lambda<c_0\), with absolute constants,
\[
 \sup_{|w|=R_+,\ |w-p|\le R_+\lambda}|F^+(w)|
       \le C_1^D S_+\lambda^M,
 \qquad S_+S_-\ge (R_+R_-/C_2)^D .
\]
For \(R_+,R_-\asymp R\), \(\lambda=R^{-A+\xi}\), \(0\le\xi<A\), the two-place scalar Taylor majorant \(B=C_1^D S_+S_-\lambda^M\) for equal imposed orders at five affinely independent seeds satisfies
\[
  \frac{\log_R B}{D}\ge 2-\frac45(A-\xi)-O(1/\log R).
\]
At two distinct seeds the lower bound is \(2-(A-\xi)-O(1/\log R)\). In particular for \(A\le3/2\) both comparisons have strictly positive limiting exponent, uniformly in \(D\).

*Proof.* Write the integral normal form as \(f(y)+w_1 h(y)\), \(y=(w_2,w_3,w_4)\). On the unit cube \([-1/4,1/4]^3\), the evaluations at \(w_1=\pm R_\sigma\sqrt{1-|u|^2},\ y=R_\sigma u\) bound \(f^\sigma(R_\sigma u)\) and \(R_\sigma h^\sigma(R_\sigma u)\) by \(2S_\sigma\). For a degree-\(D\) polynomial on this cube every coefficient has modulus at most \(C^D\) times the supremum. Indeed its tensor Chebyshev expansion in \(T_j(4u_i)\) has coefficients bounded by eight times the supremum by cosine integration, and \(T_{j+1}=2xT_j-T_{j-1}\) bounds the coefficient sums of \(T_j(4u_i)\) by \(9^j\). Absorb the polynomial number of terms into \(C^D\). Choose one nonzero integral coefficient \(c\) of total degree \(D\). Then \(C^D S_\sigma\ge R_\sigma^D|c^\sigma|\). Multiply over the embeddings and use \(|\mathrm N(c)|\ge1\).

In a rotated unit chart \(q=(\sqrt{1-u\cdot u},u)\) centered at \(p/R_+\), substitution in the bounded-coefficient scaled polynomial gives complex supremum \(C^D S_+\) on a fixed small polydisk. Cauchy's coefficient bounds and summation from total order \(M\) give \(C_1^D S_+\lambda^M\) on \(|u|\le\lambda\), since \(M\le2D\). Apply **2** or **3**. \(\square\)

**5.** [PROVED] In the real unit packet \(q_1>0,\ |q_2|\le\lambda,\ |q_3|,|q_4|\le e\), \(0<e\le\lambda<c_0\), take \(F(w)=(w_1w_3-w_4^2)^m\), \(m\ge1\). The packet contains arbitrarily many distinct real order-\(m\) seeds with affine span four, whereas
\[
      \sup_{q\text{ in packet}}|F(R_+q)|\ge (c R_+^2e)^m,
      \qquad S_-\ge(c R_-^2)^m .
\]

*Proof.* Near \((1,0,0,0)\) the divisor \(q_3=q_4^2/q_1\) on the unit sphere is a smooth graph in \((q_2,q_4)\). A linear affine equation on its open patch restricts at \(q_4=0\) to an equation on a circular arc, so its constant and its \(q_1,q_2\) coefficients vanish. Varying \(q_4\) gives the vanishing of both remaining coefficients. Evaluate at \(q_2=q_4=0,\ q_3=e/2\) and at \(q_1=q_3=1/\sqrt2,\ q_2=q_4=0\), respectively. \(\square\)

**6.** [PROVED] Let \(z_0=g p\in Q(O)\), \(gO=\sum_i z_{0i}O\), \(m=\operatorname{ord}_{z_0} F\), \(D=\deg_V F\ge1\), \(k=(m-D)_+\), and \(F\) have integral normal form. For each fixed \(D\), in the notation of **4**,
\[
 S_+S_-\gg_D\frac{(R_+R_-)^{D+k}}{|N_{K/\mathbb Q}g|^k}.
 \tag{1}
\]
In particular \(gO=O,\ R_\pm\asymp R,\ \lambda=R^{-A+\xi}\) give the one-seed scalar Taylor majorant \(C_1^D S_+S_-\lambda^m\gg_D R^{2\max(D,m)-(A-\xi)m}\). For arbitrary \(g\) and a packet \(Z_J\) containing \(z_0\) of normalized diameter at most \(\lambda\),
\[
 (R_+R_-)^2\lambda^2<|\mathrm N g|\quad\Longrightarrow\quad Z_J=\{z_0\}. \tag{2}
\]

*Proof.* In \(B=K[X]/(\sum X_i^2)\) write \(F_D\) for the leading homogeneous class. By **3**,
\[
 F_D=(p\cdot X)^k G,\qquad 0\ne G\in B_{D-k}.
\]
Give each homogeneous piece the maximum coefficient norm in the monic basis, at each place. Away from the primes above 2 the reduction of \(\sum X_i^2\) has rank four and is irreducible, since a product of two linear forms has rank at most two. Since \(p\) is primitive and the reduced ring is a domain, multiplying by \((p\cdot X)^k\) preserves the least coefficient valuation of \(G\) (reduce after scaling \(G\) to have a unit coefficient). Hence \(G\) is integral there. At each prime above 2, on the unit spheres of the coefficient norms of \(p\) and \(G\) over the local field, \(\|(p\cdot X)^kG\|\) has a positive minimum. Indeed the sets are compact, multiplication is continuous, and the characteristic-zero rank-four quadratic is irreducible. Scaling gives \(2^{c_D}G\) integral globally for some fixed integer \(c_D\). One nonzero coefficient gives \(\|G^+\|\|G^-\|\gg_D1\).

By compactness on the real coefficient unit spheres, \(\|F_D^\sigma\|\gg_D |p^\sigma|^k\|G^\sigma\|\). The cube estimate in **4** bounds \(S_\sigma\) below by \(C^{-D}R_\sigma^D\|F_D^\sigma\|\). Since \(|p^\sigma|=R_\sigma/|g^\sigma|\), this gives (1). For \(z\in Z_J\) the integral value \(l=p\cdot(z-z_0)\) has
\[
 |l^+|=|z^+-z_0^+|^2/(2|g^+|)\le R_+^2\lambda^2/(2|g^+|),
 \qquad |l^-|\le 2R_-^2/|g^-|.
\]
Under (2) its norm is less than one, so \(l=0\) and \(z=z_0\). \(\square\)
