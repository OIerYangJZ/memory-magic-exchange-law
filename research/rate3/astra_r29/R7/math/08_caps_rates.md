[PROVED] For \(C_t(r)=\sup_x |D_t\cap B(x,r)|\), with \(D_t\) the depth-\(t\) parity orbit of the pole,
\[
 C_t(2^{-2t/5})\le 2^{(127/335+o(1))t},\qquad
 \tau<7/335\ \Longrightarrow\ C_t(N^{-2/5})\le N^{2/5-\tau}\quad(t\gg_\tau1).       \tag{17}
\]

*Proof.* Numerators of smaller depth \(j\equiv t\bmod2\) are brought to norm \(n_t\) by the central scalar \((\sqrt2)^{(t-j)/2}\). Each cap state admits a signed lift. Partition the phase circle into \(\asymp N^{2/5-\eta}\) equal intervals with fixed \(0<\eta<\eta_*\). Use (11) and then (13) on the inverse images under doubling of its hyperplanes, since \(\eta_*<2/15\). Uniformly in the centre,
\[
 C_t(e)\ll_\eta N^{2/5-\eta+3\eta/4+o(1)}+N^{2/5-\eta/4+o(1)} .
\]
Take \(\limsup_{t\to\infty}\log_N\), then \(\eta\uparrow\eta_*\). Here \(\eta_*/4=7/335>1/80,\ 2/5-7/335=127/335\). This limit uses only fixed-\(\eta\) hyperplane bounds. \(\square\)

[PROVED]
\[
 (0,171/67)\subseteq\mathfrak R_2.                                    \tag{18}
\]

*Proof.* Set \(v=127/335,\ \tau=2/5-v,\ \beta=1+(1-v)/(2/5)=171/67,\ J_0=2^{t/\beta}\). For fixed \(c>0\) choose \(j\equiv t\bmod2\) largest with \(cJ_0^{-1}\le 2^{-2j/5}\), \(0\le j\le t\), for large \(t\). Then \(j=(5/2)\log_2 J_0+O_c(1)\). A length-\(t\) walk, extended by backtracking for a shorter vertex of the same parity, splits at its first \(t-j\) steps. The degree-three tree has \(O(2^{t-j})\) possible intermediate vertices including bounded Clifford frames. Equivalently use the supplied S4be factorization (A1) with \(h=t-j\) even and \(m=1\). Rotation invariance and (17) give
\[
 C_t(cJ_0^{-1})\ll 2^{t-j} C_j(2^{-2j/5})\le J_0^{\,\beta-(5/2)(1-v)+o(1)}
 =J_0^{1+o(1)}.
\]
Fix \(1\le\alpha<\alpha'<\beta\). Conditional on the two-round snapshot and the future/tape, the remaining unitary on a coordinate is fixed. On success the committed word (or its inverse for the opposite product order) maps the pole to within \(O(2^{-L})\) of a fixed point. Indeed multiplication by the remaining unitary is an isometry and conjugation of a pole vector is \(2\)-Lipschitz in a unit quaternion modulo sign. The fixed number of projective lifts per state and the two parities give the good-word profile \(n(s)\ll1+C_s(c2^{-L})+C_{s-1}(c2^{-L})\le 2^{s/\beta+o(s)+O(1)}\) for \(s\le\alpha'L\). Here \(C_{-1}=0\), and inverse words preserve minimal cost.

For alphabet size \(K_0,\ \log_2 K_0\le L+O(1)\), the cutoff \(s_*=\lceil\alpha\log_2K_0\rceil\le\alpha'L\) gives
\[
 \sum_{s\le s_*}n(s)2^{-s/\alpha}\ll_\alpha 1+\sum_{s\ge1}2^{-s(1/\alpha-1/\beta)+o(s)}=O_\alpha(1).
\]
Above the cutoff the coordinate information is \(\le\log_2 K_0\le s_*/\alpha\). Equivalently, for decoded grid letters counted at their least realizing cost, the part beyond \(\alpha'L\) is bounded by \(\sum_{s>\alpha'L}K_0\,2^{-s/\alpha}=o(1)\). The supplied Gibbs lemma, on success, bounds information by \(\alpha^{-1}\mathbb E[t_j\mid{\rm success,context}]+O_\alpha(1)\). The binary success split costs \(h_2(\delta_j)+\delta_j\log_2 K_0\). The rate52 chain inequality for \(m\) independently uniform input coordinates, snapshot of entropy \(\le S\), and mean failure at most \(\delta\), now gives
\[
 \overline T_1\ge\alpha\big[(1-2\delta)m\log_2 K_0-2m h_2(\delta)-S-O_\alpha(m)\big].
\]
For \(0<\alpha<1\) use \(\overline T_1\ge0\) and the result at \(\alpha=1\). \(\square\)

[FALSE: \(\sum_{s>\alpha'L}2^{-2s/5}C_s(2^{-L})=\infty\)] \(\displaystyle
 \sum_{s>\alpha'L} C_s(2^{-L})\,2^{-s/\alpha}=O\!\left(\sum_{s>\alpha'L}2^{L-s/\alpha}\right)
 \quad(\alpha=5/2<\alpha'<171/67).\)

*Counterexample.* The normalized area of a chordal \(r\)-cap is \(r^2/4\). Averaging over centres gives \(C_s(r)\ge(12\cdot2^s-6)r^2/4\). The left series diverges for every fixed \(L\) and the right series converges. In (18) the infinite tail with \(K_0\) counts decoded letters, and the word-profile sum ends at \(s_*\). \(\square\)
