[PROVED] For \(8\mid t\), both pole controls \(\widetilde A=2I,\rho_t\) violate moments (7), and violate the lossless fifth and sixth moments throughout \(s\ge1/2\).
*Proof.* A cap containing the pole has mass at least \(c\sqrt N/(t+3)\) for the two controls by D0.4a, giving exponent at least \(k/2\) in each raw sum. One has \(5/2>75/32,\ 3>437/160\) and \(k/2>1\) for \(k=5,6\). \(\square\)

[PROVED] At \(s=2/5\) the unrestricted transversal sums \(T_k\) of moments (8) satisfy
\[
 M_k\le N^{(k+4)/5+o(1)}
 \quad\Longleftrightarrow\quad T_k\le N^{(k+4)/5+o(1)}
 \qquad(k\ge2).
 \tag{1}
\]
Moreover,
\[
 \sup\mathfrak R_2\ge28/11,\qquad
 M_5(s)=N^{1+o(1)}\ (s\ge19/30),\qquad
 M_6(s)=N^{1+o(1)}\ (s\ge193/300).
\]
The exponents in the proved upper bounds for \(M_5,M_6\) exceed the respective targets at this scale by \(87/160,117/160\).
*Proof.* Absorb the last term of moments (8), and use \(T_k\le M_k\). Apply rate (3) and moments (1), (5), (6).
\[
 75/32-9/5=87/160,\qquad 437/160-2=117/160 .
\]
\(\square\)

[OPEN] For the common integral parity-ball shell, with \(E_k(s)=\max(1,k-2(k-1)s)\), prove either row of
\[
\begin{array}{c|c|c|c}
 k & s\text{ remaining in the Gibbs range} & \text{required upper bound} &\sup\mathfrak R_2\text{ resulting lower bound}\\\hline
 5 & 5/13\le s<19/30 & M_5(s)\le N^{E_5(s)+o(1)} & 13/5\\
 6 & 3/8\le s<193/300 & M_6(s)\le N^{E_6(s)+o(1)} & 8/3
\end{array}
\]
with uniform subpower loss on the required scales. For the rate alone, rate (1) needs only the corresponding endpoint inequality
\[
 M_5(5/13)\le N^{25/13+o(1)},\qquad M_6(3/8)\le N^{9/4+o(1)} .
\]
At \(s=2/5\) the exact missing inequalities reduce to \(T_5\le N^{9/5+o(1)}\) or \(T_6\le N^{2+o(1)}\) for tuples from distinct packets of one cap.

[PROVED] For the numerical packet occupancy inequalities at \(s=2/5\), including every \(0\le\eta\le1/20\), the per-cap quartic phase bound, and (2) of moments, a single cap can contribute
\[
 T_5\ge N^{31/16+o(1)},\qquad T_6\ge N^{93/40+o(1)}.
 \tag{2}
\]
The excess exponents over \(9/5,2\) are \(11/80,13/40\). The local bounded-degree incidence and bounded affine-plane counts in this example can also be realized by \(K\)-rational points of the unit quaternion sphere.

*Proof.* Use \(\lfloor N^{31/80}\rfloor\) lifts with phases separated comparably to \(N^{-31/80}\) on a fixed short arc. Each phase interval of length \(O(N^{-2/5+\eta})\) contains \(O(1+N^{\eta-1/80})=O(N^{3\eta/4})\) points for every indicated \(\eta\); each fine cell contains \(O(1)\). The quartic fine sum is \(O(N^{31/80})\). The total fraction of tuples with any repeated packet is \(O_k((1+N^{3/80})N^{-31/80})=o(1)\). The layer with one such cap obeys (2) of moments since \(6/5-2(31/80)-3/160>0\). A background of \(\asymp N^{4/5}\) bins of size \(\asymp N^{1/5}\) satisfies the same layer inequalities and gives total \(\asymp N\). The one rich bin also costs \(O(N^{31/40})\) in squared deviation from the background.

For the local incidence realization use unit quaternions in coordinates \((1,\mathbf i,\mathbf j,\mathbf k)\) given by
\[
 q(u,v)=\frac{(1-u^2-v^2-u^2v^2,\ 2v,\ 2uv,\ 2u)}
                    {(1+u^2)(1+v^2)} .
\]
They satisfy \((1+q_0)q_2=q_1q_3\), a quadratic equation independent of the sphere equation. At \(v=0\) the core phase is \(2\arctan u\), and \(|v|\ll N^{-2/5}\) puts the Bloch point in the pole cap. Each of the separated phase windows has a nonempty open parameter patch. No affine hyperplane contains an open patch, by the constant, \(u^2v^2,u,v,uv\) coefficients after clearing denominators. Choose rational parameter pairs successively in the patches avoiding the affine spans of all sets of at most four previously chosen rows, and their Hopf fibres. This is possible by polynomial nonvanishing and density. Each hyperplane then contains at most four selected rows; bounded lists of hyperplanes obey the assigned-section inequalities. A left unit translation moves the construction to another core, preserving the incidence statements (over \(K\) for a rational unit). The rational construction allows unrestricted denominators. Thus (2) holds in the model of the numerical estimates and bounded-degree incidence. \(\square\)

[PROVED] At each fixed \(1/2\le s<3/4\), the next order \(k=K(s)+1\) in moments (6) cannot follow from the numerical pointwise and layer bounds (4) there, the total cardinality, and the number of caps. At each fixed \(3/8\le s<1/2\), the analogous bounds (2) there alone do not force the order-three Poisson estimate.
 
*Proof.* In the first range let \(A=P',\ B=U',\ C=A+B\) from moments (4), and assign
\[
 \lfloor N^{2-2s-2C-B}\rfloor\ \text{bins of size}\ \lfloor N^C\rfloor .
\]
The bin count exponent \(2-2s-2A-3B\) is positive: for \(s\le2/3\) it equals \(2s-2/3-1/10\); for \(s\ge2/3\) it equals \(2-2s-3(3-4s)/10\). Their total size is at most \(N\). Fill with singleton and empty bins to totals \(\asymp N\) points, \(\asymp N^{2s}\) bins. This obeys the bounds in (4) and contributes \(N^{2-2s+(k-2)A+(k-3)B+o(1)}\) at each fixed \(k\). In the second range take \(A=P, B=U, C=A+B\) from moments (2), and
\[
 \lfloor N^{2-2s-2C-B/2}\rfloor\ \text{bins of size}\ \lfloor N^C\rfloor ,
\]
with \(\asymp N^{2s}\) background bins of size \(\asymp N^{1-2s}\). Here \(0<2-2s-2C-B/2<2s\) and \(1-2s<C-B/2\), by the two formulas for \(\eta_*\). Since \(1-2s\le A\), the background satisfies (2) with exponent \(2s\) for its bin count. The heavy bins satisfy (2) and give exponent \(2-2s+C-B/2>3-4s\) at order three. In the second range, equally spaced phases in a heavy bin satisfy the per-packet bound since
\[
 C-s+\eta\le(2-5s+3\eta)/4\qquad(\eta\le\eta_*).
\]
These are fixed-scale arrays for the stated inequalities. \(\square\)
