[PROVED] Put \(c=3/8,\ N=2^j\). For \(P\) in a fixed \(O(N^{-c})\) tube of restriction (1), let \(M=|P|\), \(0\le\delta<7/160,\ M\ge N^{c-\delta}\). For a tuple \(\mathbf z=(z_1,\ldots,z_k)\in P^k\) set
\[
 L(\mathbf z)=\sum_{i=2}^k O(z_i-z_1),\qquad
 V_6(\mathbf z)=\sum_{i=2}^7\mathbb Q(z_i-z_1).
\]
Set \(\kappa_\delta=(1+32\delta)/11,\ \eta_\delta=3\kappa_\delta/8\). Fix \(\gamma>0\) and
\[
 0\le b<3/56-3\delta/7,\quad
 \beta=\min\{\gamma/4,\ (7/10)\min(\eta_\delta,1/16)-\delta\}>0,\quad
 k\ge7,\quad (k-1)\beta>5 .
\]
Let \(T_{k,j}(P;b,\delta,\gamma)\) count ordered tuples satisfying
\[
\begin{gathered}
 \dim_\mathbb Q V_6=6,\quad K V_6=K^4,\quad
 {\rm covol}(V_6\cap O^4)>N^b,\\
 {\rm rk}_O L(\mathbf z)=4,\qquad
 [O^4:L(\mathbf z)]\le N^{\kappa_\delta+\gamma}.
\end{gathered}                                                       \tag{1}
\]
Uniformly for every real core plane,
\[
 T_{k,j}=M^k\big(1-O(N^{-\lambda+o(1)})\big),\quad
 \lambda=\min\{7/160-\delta,\ 3/4-14b-6\delta,\ (k-1)\beta-5\}>0.      \tag{2}
\]
For the whole set of differences, \([O^4:\sum O(P-P)]\le N^{\kappa_\delta+o(1)}\). Equivalently the ideal of its order-four minors has absolute norm at most \(N^{\kappa_\delta+o(1)}\). In every rank-six case the ordinary difference covolume \(H\) and this index \(I\) obey
\[
            1/4-2\delta-o(1)\le \log_N(H/I),\qquad
            \log_N H\le113/160+3\delta+o(1).                         \tag{3}
\]

*Proof.* The first line of (1) costs at most the exceptional fraction in restriction (7). For any full \(K\)-rank tuple, four independent differences in \(L(\mathbf z)\) have determinant \(\Delta\) satisfying \(|{\rm N}\Delta|\ll R_+^4 R_-^4 N^{-2c}\ll N^{5/4}\), by the two transverse widths in the whole tube. Its lattice index is thus at most \(D=C_0N^{5/4}\). There are \(O(D^4)\) full \(O\)-sublattices of \(O^4\) of index at most \(D\). Indeed the number of ideals of norm \(\le D\) is \(O(D)\) by checked F3, 01_global_determinant (1), proof by unit balancing. Induct on the ambient rank \(l\). Project a lattice onto its last coordinate ideal \(\mathfrak a\); the kernel has index \(I'\le D/{\rm N}\mathfrak a\) in \(O^{l-1}\). After fixing a generator of \(\mathfrak a\) there are \(I'\) choices of its lifted coset modulo the kernel. For \(l\ge2\) summation of \(O((D/{\rm N}\mathfrak a)^l)\) costs \(O_l(D^l)\), by the ideal bound and dyadic summation.

Fix \(z_1\). For each candidate lattice of index exceeding \(N^{\kappa_\delta+\gamma}\), general_index (2) at \(\eta_\delta\) bounds the number of choices in \(P\cap(z_1+\Lambda)\) by \(N^{c-\delta-\beta+o(1)}\). The determinant window has fixed slack \(\gamma\). Non-spanning tuples already fail the first line of (1). The exceptional probability for a full-rank tuple is therefore \(\ll D^4N^{-(k-1)\beta+o(1)}\). This proves (2). General_index (1) gives the whole-set index. In any \(O\)-basis of the full difference module the coordinate columns of a generating family have a right inverse over the PID \(O\), so their four-minors generate the unit ideal by Cauchy–Binet. Changing back multiplies that ideal by the basis determinant. Formula (3) follows from quotient (1) and restriction (4). \(\square\)

[PROVED] For \(\delta=1/200,\ \gamma=1/100,\ b=1/25,\ k=2017\), (1)–(3) give
\[
 \beta=1/400,\quad \lambda=31/800,\quad
 \kappa_\delta=29/275,\quad \kappa_\delta+\gamma=127/1100 .
\]
For \(M\ge N^{37/100}\) all the following bounds hold simultaneously:
\[
\begin{array}{c|c}
 {\rm rk}_{\mathbb Z}\sum\mathbb Z(P-P) &\log_N H\\ \hline
 6 &[\log_N I+6/25-o(1),\ 577/800+o(1)]\\
 7 &\le291/400+o(1)\\
 8 &\le329/500+o(1)
\end{array}
\qquad
 \log_N I\le29/275+o(1).
                                                                    \tag{4}
\]
In rank six, \(D((V\cap\sqrt2V)\cap O^4)\ge N^{11/100-o(1)}\) by quotient (2), and the normalized quotient map of hyperplanes (2) satisfies \(\log_N^+\|A\|\ge17/200-o(1)\), where \(\log_N^+t=\max(0,\log_N t)\).

*Proof.* In (2), \(3/4-14b-6\delta=4/25,\ (k-1)\beta-5=1/25,\ 7/160-\delta=31/800\). Substitute in restriction (4),(6) and (3). \(\square\)

[PROVED] Let \(\mathcal B\) be any union of the following sets in one tube, with the listed bounds on the number of sets, allowing uniform \(N^{o(1)}\) factors:
\[
\begin{array}{l|c}
\text{sets}&\text{number}\\ \hline
 \mathbb Q\text{-affine five-flats}&N^{31/800}\\
 \mathbb Q\text{-affine four-flats}&N^{267/1600}\\
 \text{translates of rational quaternion subalgebras, or multiplicative double translates thereof}
    &N^{49/200}\\
 \text{affine translates of }gEh,\quad [E:K]=2,\ E\subset\mathbb H(K),\
                         g,h\in\mathbb H(K)^\times & N^{37/100}\\
 z_*+\Lambda,\quad \Lambda\text{ an }O\text{-module},\
                   [O^4:\Lambda]\ge N^{3/25}&N^{1/200}.
\end{array}
\qquad |P\cap\mathcal B|\le N^{37/100+o(1)}.                         \tag{5}
\]
In the third row a rational quaternion subalgebra is a unital central quaternion algebra over \(\mathbb Q\) embedded in \(\mathbb H(K)\); its additive translate is arbitrary, and its multiplicative double translate is \(gBh\). Suborders are included by containment.

*Proof.* The first two rows follow from restriction (2). On \(B\) the ambient reduced norm is the rational reduced norm: for a noncentral element its quadratic minimal polynomial over \(\mathbb Q\) is its reduced characteristic polynomial there and remains its reduced characteristic polynomial in \(\mathbb H(K)\). Indeed a noncentral element of \(B\) cannot become a scalar, and the ambient polynomial of degree two is then unique over \(K\). Scalars satisfy the identity directly. The two Euclidean lengths agree on \(B\), hence on differences in any additive translate. On \(gBh\) their ratio is constant by norm multiplicativity, and equals \(R_-/R_+\) on any nonempty fixed shell. Polarization gives a similarity between the two real difference spans (equality of Gram matrices up to this constant squared). The triple-wedge proof of restriction (2) yields \(N^{1/8+o(1)}\) per set. Each \(gEh\) has \(K\)-dimension two, so E5 applies; this also covers imaginary quadratic subfields over \(\mathbb Q\) by taking their \(K\)-span. For the last row take \(\eta\uparrow9/200\) in general_index (2) at \(\kappa\ge3/25\). The limiting saving is \((11(3/25)-1)/32=1/100<(7/10)(9/200)\). Addition of the listed number exponents proves (5). \(\square\)

[PROVED] In either family take \(P_{j,F}\) to consist of one doubled signed numerator per observed state in the cap (source \(\mathbf k\)), or per distinct projective unitary of exact cost \(j\) in the coset tube (arbitrary source), with multiplicative aperture constants fixed. For the corresponding suprema, at the fixed \(c=3/8\),
\[
\begin{aligned}
 \sup_F |P_{j,F}|\le N^{c-\delta+o(1)}
 &\iff \sup_F T_{k,j}(P_{j,F};b,\delta,\gamma)
                 \le N^{k(c-\delta)+o(1)},\\
 \sup_F |P_{j,F}|\le N^{c-\delta+o(1)}
 &\ \Longrightarrow\
 \left(0,\frac{8(1+\delta)}3\right)\subset\mathfrak R .
\end{aligned}                                                        \tag{6}
\]
The tuple supremum on the right can be restricted to frames with \(D_xD_v>N^{-5/8-\delta}\) in the notation of frames (1), equivalently \(D_x>N^{-1/4-\delta}\) at \(v=\mathbf k\). Here the parameters in the first line are those of (1)–(2) and \(\mathfrak R=\mathfrak R_2\) or \(\mathfrak R_{\rm all}\) respectively. At \(\delta=1/200\), either the tuple upper bound of (6), or a cover as in (5) outside \(\le N^{37/100+o(1)}\) points uniformly in the family, gives every \(\alpha<67/25\). The unconditional inclusions used here are \((0,171/67)\subset\mathfrak R_2,\ (0,28/11)\subset\mathfrak R_{\rm all}\).

*Proof.* Appendix E gives the shell lifts. For the forward implication use \(T_{k,j}\le |P_{j,F}|^k\). For the converse apply (2) on every set reaching the richness threshold. The excluded frames have \(|P_{j,F}|\le N^{c-\delta+o(1)}\) by frames (1). The second line follows by setting \(s=c/(1+\delta)\), splitting at depth \(i=sj/c+O(1)\) with parity respected for caps, and bounding the count at aperture \(O(2^{-sj})\) by \(O(2^{j-i})\,2^{(c-\delta)i+o(j)}=2^{sj+o(j)}\), using S4al and F1 prefix splitting. Bounded aperture factors cost boundedly many caps or coset tubes by checked G1, 04_exchange (1). Apply the checked F4 Gibbs criterion with the cost tail truncated at its cutoff. Equivalently G1 gives \(\ell_c=\min(c/(1+\delta),c-\delta/3)=c/(1+\delta)\) since \(\delta<1/8\). The unconditional intervals are checked F3 and checked G1 with checked S4al. \(\square\)

[OPEN] For some fixed \(0<\delta<7/160\), do the all-integral tuples (1), with exponents and arity as in (2), satisfy
\[
 \sup_F T_{k,j}(P_{j,F};b,\delta,\gamma)\le 2^{\,k(3/8-\delta)j+o(j)}
\]
on \(D_x>N^{-1/4-\delta}\) for Hopf planes and on \(D_xD_v>N^{-5/8-\delta}\) for all core planes? In particular the \((b,\delta,\gamma,k)=(1/25,1/200,1/100,2017)\) remainder is the exponent \(2017\cdot37/100\) on these tuples. The uniform exclusion of the rich configurations in (3)–(4) remains open.

[PROVED] Let \(\mathfrak p\nmid(2)\) be a prime ideal of \(O\), \(q={\rm N}\mathfrak p\), and cover the entire reduced shell \(S=\{v\in\mathbb F_q^4:\sum v_i^2=4n_j\bmod\mathfrak p\}\) by affine subspaces of codimensions \(d_i\). For their inverse images of indices \(I_i=q^{d_i}\),
\[
        \sum_i I_i^{-2/3}\gg1.                                      \tag{7}
\]
Charging each such coset by the packet allowance of general_index (2) or hopf_index (2), even with an unrestricted allowance \(N^c\) added as an alternative in each coset, cannot yield \(N^{c-\epsilon}\) for any fixed \(\epsilon>0\) by summation alone.

*Proof.* The norm of \(4n_j\) is \(16N\), hence its reduction \(m\) is nonzero. For a nontrivial additive character \(\psi\) and \(u\ne0\), \(|\sum_{x\in\mathbb F_q}\psi(u x^2)|=\sqrt q\) by squaring the modulus and changing variables to difference and sum. Character orthogonality gives \(\#S=q^3+O(q^2)\), with absolute error \(\le(q-1)q\). An affine flat \(v+W\) contained in \(S\) has \(W\subset W^\perp,\ v\in W^\perp\), by polarization. Dimension at least two forces \(\dim W=2,\ W=W^\perp\), contradicting \(v\cdot v=m\ne0\). In dimensions three and two the restricted polynomial is therefore nonzero of degree at most two. Induction in variables by its leading coefficient bounds its zeros by \(2q^{\dim W-1}\). In dimensions one and zero use \(q,1\). For \(d=0,1,2,3,4\) the respective fractions are \(O(1),O(q^{-1}),O(q^{-2}),O(q^{-2}),O(q^{-3})\), each \(O(q^{-2d/3})\), giving (7).

Write \(I=N^\kappa\). The allowance exponent for an admissible packet parameter is at least \(c-\eta+(h+3\eta-\kappa)_+/4\), \(h=1/8,\ 0\le\eta\le 3\kappa/8\). Its saving from \(c\) is at most \((\eta+\kappa-h)/4\le11\kappa/32\). The alternative \(N^c\) satisfies the same lower bound. Thus the sum of these scalar allowances is at least \(N^c\sum_i I_i^{-11/32}\gg N^c\). This conclusion concerns covers of all local residues before testing occupancy in the integral tube. \(\square\)
