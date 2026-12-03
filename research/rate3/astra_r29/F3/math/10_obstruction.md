[PROVED] For the degree comparison and point-count comparisons of \(\texttt{08_long_packets.md}\), the supremum of the packet exponents certified with fixed positive slack is \(28/335\). More precisely, set \(b_0=1/20\), \(b_0\le\eta<2/5\), \(\delta=\eta-b_0\). The following are equivalent:
\[
 \begin{split}
 &\eta<28/335;\\
 &\exists\kappa>2\delta/3:\quad
 \sup_{t_1\ge u\ge v\ge s\ge0,\ t_1+u+v+s\le3\eta}
 \min\{v+s,\ 2\kappa+(u-\kappa)_+/4\}<3\eta/4 .
 \end{split}                                                          \tag{1}
\]
At the limiting scale the equality model is
\[
 (t_1,u,v,s)=\eta(9/8,9/8,3/8,3/8),\quad
 \kappa=15\eta/56,quad
 2\kappa=15\eta/28,\quad
 (u-\kappa)/4=3\eta/14 .
\]

*Proof.* Below the endpoint choose \(\kappa>2\delta/3\) sufficiently close to \(2\delta/3\). On the compact face \(v+s\ge3\eta/4\) one has \(u\le9\eta/8\) and \(\max(2\kappa,7\kappa/4+9\eta/32)<3\eta/4\). This proves strict inequality on the whole compact simplex by continuity. Conversely put \(k_0=2\delta/3\) and
\[
 X=(14k_0+3\eta)/9,\qquad v=s=X/2,\qquad t_1=u=(3\eta-X)/2 .
\]
Here \(k_0<2\eta/3\), \(v\ge k_0\), \(u\ge v\), and the sum is \(3\eta\). Then \(v+s=X=2k_0+(u-k_0)/4\), and \(X\ge3\eta/4\) exactly for \(\eta\ge28/335\). Increasing \(\kappa\) cannot lower the second entry. In the counting model take \(\lfloor N^{2k_0}\rfloor\) classes with \(\lfloor N^{X-2k_0}\rfloor\) points per class. Their exponents meet both the proper-curve bound after division and the two-coordinate slicing bound; each class even meets \((v-k_0)+(s-k_0)=X-2k_0\). At \(\eta=28/335\) these give the displayed equality. This is a model of the inequalities in (1). \(\square\)

[PROVED] In the separate archimedean and local determinant estimates for a flag of \(d+1\) hyperplanes, the leading coefficients \(\delta/6\) and \(\kappa/4\) used in (1) are sharp in their respective local models. In particular at \(\kappa=2\delta/3\) the finite-degree comparison by these two estimates has positive archimedean excess at every \(d\ge1\).

*Proof.* At the first real place take unit rows
\[
 (1-U,Bx,ec_i,ez),\qquad
 1-U=\sqrt{1-B^2x^2-e^2(c_i^2+z^2)},\qquad B=eN^\eta,
\]
in \(d+1\) distinct parallel slices indexed by fixed \(c_i\) in a small interval, \(x,z\) in a small open square. The chart columns of degree \(\le d\) divided by their scales tend to \(2^{-l}x^{2l+i'}y^j z^k\), \(i'\in\{0,1\},\ l+i'+j+k\le d\), at \(y=c_i\). This space is the span of \(x^n y^j z^k\) with \(\lceil n/2\rceil+j+k\le d\). A function vanishing on earlier slices is divisible by their product \(\prod(y-c_i)\); monic division here subtracts the product degree from the filtration. At residual degree \(r\) restriction to the next slice therefore contributes dimension \((r+1)^2\). Select this many rows successively with independent evaluations on that quotient, possible since a nonzero polynomial cannot vanish on an open square. The limiting determinant is nonzero. At the other real place take independent sphere rows on distinct fixed nonsingular parallel sections, again \((r+1)^2\) at each step. On a sphere section the two real sheets of a monic quadratic chart imply that a polynomial vanishing on the whole real section vanishes modulo its equation. Restriction on each section thus attains its full dimension. Multiplication by the unnormalized radii and the invertible fixed-degree chart change gives the archimedean exponent exactly
\[
 I_d\big((d+2)\delta+3/20\big),\qquad I_d={d+2\choose3}.
\]

For the local model work over a discrete valuation ring with uniformizer \(\pi\) and residue field of characteristic zero, for instance \(\mathbb C[[\pi]]\). Use the unit sphere and parallel slices with distinct constant offsets different from \(\pm1\). Each projective section has a split Segre chart \((1,U,V,UV)\). Take a chart point with unit affine homogenizing coordinate. At residual degree \(r\) use the rectangular grid \(U=U_0+i\pi^k,\ V=V_0+j\pi^k\), \(0\le i,j\le r\), followed by dehomogenization. The chart factors are units. The preceding plane factors evaluate to units on this slice. The rectangular evaluation matrix is a tensor product of two Vandermonde matrices. Its valuation is \(k r(r+1)^2\). The adapted basis change and the changes on the individual restriction spaces have constant nonzero determinants. Thus the full valuation is exactly \(k S_d\), with
\[
 S_d=\sum_{r=0}^d r(r+1)^2=\frac{3d+5}{2}I_d .
\]
The same grid computation holds at a split good odd place with distinct residual grid parameters in each factor. At \(\kappa=2\delta/3\) the norm-exponent excess is
\[
 I_d\big((d+2)\delta+3/20\big)-\kappa S_d
 = I_d\big(\delta/3+3/20\big)>0 .
\]
The grids are local models at separate places; (1) asserts sharpness of the stated comparisons. \(\square\)

[OPEN] With one fixed bound on the number of hyperplanes independent of the exponent slack, does (3) of \(\texttt{08_long_packets.md}\) hold at \(\eta=28/335\), or throughout \(0\le\eta\le28/335+\epsilon\) for some \(\epsilon>0\)? Is \(C_t(N^{-2/5})\le N^{127/335-\epsilon+o(1)}\) for some \(\epsilon>0\)?
