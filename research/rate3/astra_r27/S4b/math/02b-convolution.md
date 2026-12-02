[PROVED] Put \(s=(\sqrt2)^t,\ \epsilon_t=1\) for even \(t\) and \(\epsilon_t=1+\sqrt2\) for odd \(t\). Thus \(n=4n_t=4s\epsilon_t=n_{t+4}\). Define
\[
 \mathcal C_n=\{(z,w)/\sqrt n:z,w\in O,\ z\bar z+w\bar w=n\}.
\]
For \(a,b\in O/4O\) let \((a,b)\in\mathcal L\) mean
\[
 \bar a b+a\bar b=0,\qquad \bar a b-a\bar b=0,\qquad
 a\bar a-b\bar b=0\quad\text{in }O/4O .
\]
In the spinor chart of 01-duality,
\[
 \mathscr Q_t\subseteq\mathcal C_n\subseteq\mathscr Q_{t+4},\qquad
 \mathscr Q_t=\{(z,w)/\sqrt n\in\mathcal C_n:(z,w)\bmod4O\in\mathcal L\}.       \tag{15}
\]

*Proof.* The doubled numerator of each signed lift gives the first inclusion. For a point of \(\mathcal C_n\), put
\[
 (X,Y,Z)=(\bar z w+z\bar w,(\bar z w-z\bar w)/i,z\bar z-w\bar w)\in R^3,
 \qquad p=(X,Y,Z)/n .
\]
Here \(O\cap\mathbb Q(\sqrt2)=R\), and fixed signed permutations of the Bloch axes preserve \(R^3\). Since \(4s p\in R^3\) and \(|p|=1\), the integral-state identity of 24A F1 gives \(p\in D_{t+4}\). Choose a signed parity-ball lift of this state at depth \(t+4\) with undoubled spinor numerator \((z_0,w_0)\in(\tfrac12 R[i])^2\) of squared radius \(n_{t+4}=n\). The two lifts of \(p\) differ by right multiplication by
\[
 \lambda=(\bar z_0 z+\bar w_0w)/n\in O[1/2],\qquad\lambda\bar\lambda=1.
\]
Away from \(2\), both \(\lambda,\lambda^{-1}\) are integral. At the unique prime of \(O\) above \(2\), complex conjugation preserves valuation, so \(2v(\lambda)=0\). Hence \(\lambda\) is an \(O\)-unit of relative norm one, thus in \(\mu_8\) by the unit formula in 24A F2. Right multiplication by these phases acts by the signed Clifford stabilizer of the source. This proves the second inclusion.

The parity balls at \(t,t+4\) are nested and each has exactly eight signed lifts over each state it contains. Consequently membership in \(\mathscr Q_t\) inside \(\mathcal C_n\) is equivalent to \(p\in D_t\). By 24A F1 this means \(sp\in R^3\), or \((X,Y,Z)\in(4R)^3\). Since \(4O\cap R=4R\) and \(i\) is a unit, this is precisely the residue condition in (15). \(\square\)

[PROVED] For \(a\in O/4O,\ 0\ll d\in R,\ k\in\mathbb Z\) put
\[
 C_k(d,a)=\sum_{\substack{z\in O,\ z\bar z=d\\z\bmod4O=a}}
               (z/|z|)^k .
\]
Here \(0\ll d\) denotes positivity in both embeddings. If \(k=8v+b,\ 0\le b<8\), each term is \((z/|z|)^b\chi_v((z))\). For (9), and also for its positive-majorant version (12), there is the exact shifted convolution
\[
 V_h(x)=
 \sum_{\substack{|\ell|\le D\\\min(|\ell|,|8h-\ell|)>L}}
 \ \sum_{0\ll d\ll n}
 d_\ell(2d/n-1)
 \sum_{(a,b)\in\mathcal L} C_{8h-\ell}(d,a)\,C_\ell(n-d,b).          \tag{16}
\]
The range \(0\ll d\ll n\) requires total positivity of \(d,n-d\). Indeed \(\chi_h((z))e^{i\ell\phi}=(z/|z|)^{8h-\ell}(w/|w|)^\ell\) and \(y=2d/n-1\). At fixed \(d,a,b\) the two norm equations and the two residue conditions separate by (15). The bulk band omits zero coordinates.

[PROVED] Define
\[
 A_j(d)=\sum_{\substack{\mathfrak a\subset O\\
            {\rm N}_{\mathbb Q(\zeta_8)/\mathbb Q(\sqrt2)}\mathfrak a=(d)}}
            \chi_j(\mathfrak a).
\]
For \(J_0=\lceil N^{2/5}\rceil\) and the coefficients \(d^+_\ell\) of (12), put
\[
 B_{\kappa,h}(x)=64
 \sum_{\substack{8|j|<J_0\\\min(8|j|,8|h-j|)>L}}
 \ \sum_{0\ll d\ll n}
 d^+_{8j}(2d/n-1)\, A_{h-j}(d) A_j(n-d).                           \tag{17}
\]
If \(I_x(y)\ne\varnothing\), its longitude midpoint is \(\phi_x\) and its angular half-width is \(\tau_x(y)\), where
\[
 \cos\tau_x(y)=\frac{1-e^2/2-x_3 y}{\sqrt{1-x_3^2}\sqrt{1-y^2}} .
\]
On the range in (17),
\[
 d^+_{8j}(y)=(1-8|j|/J_0)e^{-8ij\phi_x}
              \frac{\sin(8j(\tau_x(y)+100/J_0))}{8\pi j},
\]
with coefficient zero for \(I_x(y)=\varnothing\). For \(0\le\kappa\le1/150\),
\[
 \sup_{x\in\mathcal R_t} U(x)\le N^{7/15-\kappa+o(1)}
 \quad\Longleftrightarrow\quad
 \sup_{x\in\mathcal R_t}\|B_\kappa(x)\|_H^2\le N^{7/15-\kappa+o(1)}.  \tag{18}
\]
The right-to-left implication also holds for \(1/150<\kappa\le1/50\).

*Proof.* On \(\mathcal C_n\) both coordinates can independently be multiplied by any eighth root of unity. Thus the full norm sums vanish unless \(8\mid\ell\). For \(\ell=8j\),
\[
 \sum_{w\bar w=d}(w/|w|)^{8j}=8 A_j(d).
\]
Indeed the ideal generators of relative norm \(d\) form one \(\mu_8\)-orbit per ideal of relative norm \((d)\), by 24A F2. Equivalently each such ideal is principal, and the totally positive unit relating its generator norm to \(d\) is a square of a real unit. This proves the product formula (17) for \(T_{\mathcal C_n}(W^+)\) after the two frequency deletions, with \(T_{\mathcal C_n}\) given by the definition of \(T\) over \(\mathcal C_n\). The explicit coefficient is the integral over the enlarged longitude interval.

Both deleted frequency strips still have norm \(O(N^{(7/15-\kappa)/2+o(1)})\) by (11) and its second-coordinate proof. Indeed separation in each of \(z/\sqrt n,w/\sqrt n\) follows from the nonzero absolute field norm in \(O\), and the complementary norm equation has \(N^{o(1)}\) solutions. By (15) and \(w_x\le2W^+\), pair-kernel positivity gives \(\|T(w_x)\|_H\le2\|T_{\mathcal C_n}(W^+)\|_H\). This proves sufficiency.

Conversely suppose the left side of (18) holds, and \(p=7/15-\kappa\ge23/50\). At depth \(t+4\) its bound and (5)–(7) bound the coarse squared phase occupancy by \(O(N^{p+o(1)})\) in every critical cap. For minor centres apply (6), and for the other centres use \(A\le (16N)^{39/100+o(1)}\) and (7). Phase bins and radii at \(t+4\) differ from those at \(t\) by bounded factors. Every \(102e\)-cap at bulk latitude is covered by \(O(1)\) depth-\((t+4)\) critical caps, with coarse \(\arg z\) occupancies comparable from above by the finer phase partition as in (3), (5). Every subset of \(\mathcal C_n\) above that \(102e\)-cap therefore obeys the same bound by (15). At each longitude shift the support of the enlarged interval lies in such a cap. Integrating its phase vector against the positive kernel of (12) gives \(\|T_{\mathcal C_n}(W^+)\|_H\ll N^{p/2+o(1)}\). The two strip estimates yield (18). \(\square\)

[PROVED] Write \(\mathcal S(\kappa)\) for the left side of (18) and
\(\mathcal Z(\kappa)\) for
\[
 \sup_{x\in\mathcal R_t}|B_{\kappa,0}(x)|\le N^{2/5-\kappa/2+o(1)}.
\]
Then, for \(0<\kappa\le1/50\),
\[
 \mathcal S(\kappa)\ \Longrightarrow\ \mathcal Z(\kappa)\
 \Longrightarrow\ \mathcal S(\kappa/3).                                \tag{19}
\]
The scalar in (19) is the real shifted convolution
\[
 128\!\!\sum_{L<8j<J_0}(1-8j/J_0)\cos(8j\phi_x)
 \sum_{\substack{0\ll d\ll n\\ I_x(y_d)\ne\varnothing}}
 \frac{\sin(8j(\tau_x(y_d)+100/J_0))}{8\pi j}
 A_j(d)A_j(n-d),\qquad y_d=2d/n-1.                                    \tag{20}
\]

*Proof.* Complex conjugation pairs the ideals of relative norm \((d)\) and conjugates their \(\chi_j\)-values. Thus \(A_{-j}(d)=A_j(d)\in\mathbb R\), giving (20) by pairing \(j,-j\) in (17). Let \(F_0=\sum_{q\in\mathcal C_n} W^+(q)\). At \(h=0\) the two deleted strips coincide, and the full bulk band has \(O(N^{3/5+o(1)})\) points by the annular-sector count in (11), summed over the bins. Hence
\[
 |F_0-B_{\kappa,0}(x)|\ll e L N^{3/5+o(1)}\le N^{2/5-\kappa/2+o(1)},
 \qquad A_x\le 2F_0 .
\]
Under \(\mathcal Z(\kappa)\), (7) now gives \(\mathcal S(\kappa/3)\). Conversely (8) under \(\mathcal S(\kappa)\) bounds the cap mass by \(N^{2/5-\kappa/2+o(1)}\) on the minor set. The major-centre bound \(N^{39/100+o(1)}\) has at most this exponent since \(\kappa\le1/50\). Apply this uniform cap bound at depth \(t+4\), use (15), and cover each rotated enlarged cap in the convolution defining \(W^+\) by \(O(1)\) critical caps at that depth. This bounds \(F_0\) and proves \(\mathcal Z(\kappa)\). \(\square\)
