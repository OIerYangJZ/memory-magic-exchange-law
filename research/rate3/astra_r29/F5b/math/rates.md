[PROVED] Write \(a=2/5\), \(N=2^t\), \(p=31/80\), and let \(\mathfrak R_2,\mathfrak R_{\rm all}\) denote two-round and all-round exchange rates. For the complete unweighted orbit,
\[
 (0,81/32)\subseteq\mathfrak R_2,\qquad
 (0,141/56)\subseteq\mathfrak R_{\rm all},\qquad
 81/32-5/2=1/32,\quad 141/56-5/2=1/56.                         \tag{1}
\]
The cap estimate underlying (1), uniformly for fixed \(0<b\le a,\ c>0\), is
\[
 C_t(cN^{-b})\le N^{1-49b/32+o(1)} .                            \tag{2}
\]
Indeed S4al's packet and integral section estimates give \(C_j(O(2^{-aj}))\le2^{pj+o(j)}\). Choose \(j=bt/a+O(1)\) with \(j\le t\) and \(t-j\) even. The positive word cut gives \(C_t(cN^{-b})\ll 2^{t-j}C_j(cN^{-b})\), and \((1-p)/a=49/32\). At \(b=32/81\) the exponent in (2) equals \(b\). At cost \(k\le\alpha L+O(1)\), with \(\alpha<81/32\), a cap of radius \(O(2^{-L})\) has at most \(2^{(32/81)k+o(k)}\) states by inclusion at this one scale. The truncated Gibbs sum converges by comparison with \(\sum_{k\ge1}2^{-k(1/\alpha-32/81)+o(k)}\). For all pre-final rounds use (5) and the word cut of tubes.md. In particular \(141/56-6000/2399=2259/134344>0\).

For \(8\mid t\), either fixed-source control of D0.4a gives pole mass \(m_*\gg \sqrt N/(t+3)\). Any positive lift to the critical tube at the pole obeys
\[
 \sum_F a_F^4\ge (\#F)^{-3}m_*^4\gg N^{4/5}/(t+3)^4,\qquad \#F\asymp N^{2/5},
\]
contradicting the \(N^{2/5+o(1)}\) fourth moment used in the integral section estimates.

[OPEN] For \(D_t\) with coefficients identically one, with \(E_t(J;z,x)\) of A1.2, \(P_j^*\) of G3, \(R_t^*,\mathcal M_t\) of R1,R4, and \(\sigma(S^2)=1\), determine the truth of
\[
 \begin{gathered}
 \exists\delta\in(1/32,1/2],\ B,C<\infty\quad
 \forall t,\ J\ge2:\quad
 \sup_x E_t(J;z,x)\le C(1+t+\log(2+J))^B(J^2+NJ^{3/2-\delta}),\\
 J=N^{5/13}:\quad \max_j(P_j^*-B_j^2/H)\le N^{10/13+o(1)},\\
 J=N^{4/11}:\quad \sup_{x\notin\mathcal M_t}(R_t^*(x)-(2N-1)^2)\le N^{16/11+o(1)},\\
 \exists\epsilon>0:\quad C_t(N^{-2/5})\le N^{31/80-\epsilon+o(1)},\\
 b_e^{-1}\int \#(D_t\cap B(x,e))^4\,d\sigma(x)\le N^{8/5+o(1)},\qquad e=N^{-2/5},\quad b_e=e^2/4 .
 \end{gathered}                                                     \tag{3}
\]
The two-round rate suprema implied by the first three bounds are at least \(5/2+\delta,13/5,11/4\), respectively, by the stated square-function and pair criteria. The critical fourth-moment interpolation exponent still exceeds its target by \(7/40\). At the two pair meshes (2) gives cap exponents \(171/416\) and \(39/88\), exceeding \(5/13\) and \(4/11\) by \(11/416\) and \(7/88\).

[PROVED] Let \(\mathscr P\) consist of marked configurations with the numerical critical packet, section and fourth-moment inequalities at each depth and the positive depth-cut inequality \(C_t(h)\ll 2^{t-j}C_j(h)\) for the cap suprema; \(C_j\) may be the supremum over all nodes of size parameter \(2^j\). Then the supremum of the \(\beta\) for which these estimates force \(C_t(N^{-1/\beta})\le N^{1/\beta+o(1)}\) is exactly \(81/32\). More precisely, the optimal exponent in (2) on this class is \(1-49b/32\) for every fixed \(4/11\le b\le2/5\). It is attainable after removing any fixed number of hyperplanes per packet at a common admissible scale \(\eta=1/25\) from a bounded-overlap covering by critical Hopf caps.

*Proof.* The proof of (2) uses just the indicated estimates. For \(b=a\), the central cluster and hyperplane deletion bound of s4.md give \(N^{p-o(1)}\). For \(4/11\le b<a\), in the marked tree construction of s4.md take
\[
 r=N^{-b},\quad v=p,\quad u=1-(1-p)b/a=1-49b/32,\quad s_N=e\log(2N),\quad k\asymp(r/s_N)^2 .
\]
Use the central torus of probability \(N^{p-1}\), the \(k\) outer tori of total probability \(N^{u-1}\), and Haar background outside \(B(x,2r)\). For \(M\le N,\ E=M^{-a}\), their projected probabilities on a cap of radius \(CE\) sum to at most a constant times
\[
 E^2+N^{p-1}+\min\{N^{u-1},N^{u-1}(s_N^2+E^2)/r^2\}\ll_C M^{p-1}.
\]
Indeed \(N^{u-1}s_N^2/r^2=N^{-2a+(2-(1-p)/a)b+o(1)}\ll N^{p-1}\) by \(b<a\). For \(M\le N^{b/a}\), use \(N^{u-1}\le M^{p-1}\). For \(M\ge N^{b/a}\), \(N^{u-1}E^2/r^2=N^{(15/32)b}M^{-2a}\le M^{p-1}\). Thus (4) of s4.md holds at every node with the same exponent. The independent-label and bad-ancestor deletion estimates there apply with means \(32N^p,32N^u\) for the two planted parts. The root retains \(\gg N^u\) states in \(B(x,r)\), has the quadratic and hyperplane properties there, and at each cut there are at most \(2^{t-j}\) nodes with size parameter \(2^j\). At every node the absolute hyperplane mass is \(O(1)\); each occupied Hopf packet of the root meeting a torus lies on that torus's quadratic. The deleted mass in the chosen cap after the packet sections are excised is at most
\[
 O_d((r/e)^2 N^{a-\eta})=O_d(N^{3a-2b-\eta})=o(N^u),\qquad
 3a-2b-u=1/5-15b/32\le13/440<1/25.
\]
The bounded-overlap cover has \(O((r/e)^2)\) caps meeting \(B(x,r)\) by area. Some fixed degree \(d\) has \((d-1)/(20(d+2))>1/25\). For each \(\beta>81/32\), take the model at \(b=32/81\). Its mass in \(B(x,N^{-1/\beta})\) is \(\gg N^{32/81}\), exceeding \(N^{1/\beta+o(1)}\). This proves the supremum assertion. The quadratic models allow varying denominators in \(\mathbb Q(\sqrt2)\).

For the stronger requirement of support on genuine integral numerators, the full-support perturbation in joint.md (1) at \(\gamma=1/52\) preserves every vanishing equation, the original total and band mass, the numerical section and fourth-moment bounds and the critical \(L^2\) upper bound. It simultaneously violates G5, R6 and uniform \(\mathrm{SF}(0)\) with respective lower exponents \(21/26,19/13,19/13\), the last at \(K=N^{1/4+o(1)}\). The unit-mass subset there has the same three violations with its own exact constant terms. Within this hereditary class even \(\mathrm{SF}(0)\) does not follow. Imposing all of \(E\subset D_t\), simple unit masses and \(|E|=12N-6\) gives \(E=D_t\) by cardinality. The cap-criterion ceiling for \(\mathscr P\) gives no upper inequality for the exchange rate of that complete integral orbit. \(\square\)
