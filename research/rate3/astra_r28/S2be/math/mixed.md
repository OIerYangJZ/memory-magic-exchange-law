[PROVED] Let \(F=\mathbb Q(\sqrt2)\), \(S=\mathbb Z[\sqrt2]\), \(n\in S\) totally positive, \(V=|\mathrm N_{F/\mathbb Q} n|\), \(z=k=ij\), \(R_\gamma z=\sigma_1(\gamma)z\sigma_1(\gamma)^{-1}\), and \(\tau=1/1280\). Uniformly in \(n\),
\[
 \mathcal C(n,V^{-2/5})
 :=\sup_{x\in S^2}\#\{\gamma\in\mathcal O:\operatorname{nrd}\gamma=n,\
                        |R_\gamma z-x|\le V^{-2/5}\}
 \le V^{2/5-\tau+o(1)}.                                             \tag{1}
\]

*Proof.* The map \(\gamma\mapsto 2\gamma\) injects the shell into \(Z(n)\) of \(\mathrm{packets.md}\). Balance the radii by \(\mathrm{lattice.md}\). Put \(a=2/5\), fix \(0<\eta<1/80\), and partition the phase circle into \(\asymp V^{a-\eta}\) packets of length \(\asymp V^{-a+\eta}\), subdivided into fine intervals of length \(\asymp V^{-a}\). Off the two hyperplanes in each packet, (1) of \(\mathrm{packets.md}\) gives total
\[
 \ll V^{a-\eta}V^{15\eta/16+o(1)}=V^{a-\eta/16+o(1)} .
\]
On the hyperplanes (1) of \(\mathrm{sections.md}\) gives the same bound. Consequently
\[
 \limsup_{V\to\infty}\frac{\log(1+\mathcal C(n,V^{-a}))}{\log V}
 \le\inf_{0<\eta<1/80}(a-\eta/16)=a-\frac1{1280}.
\]
\(\square\)

[PROVED] Let \(N=2^t=J^{5/2+d}\), \(r=J^{-1}\), \(L=J^{d/4}\), \(0<d\le1/10\), and
\[
 n_t=(\sqrt2)^t(1+\sqrt2)^{t\bmod2},\qquad
 n=n_t m,\qquad M=|\mathrm N m|,\qquad V=NM.
\]
Here \(m\gg0\) generates the unit ideal or a product of at most two odd prime ideals of norms in \([L,2L]\), with repetition allowed. For the full shell, including points imprimitive at these primes,
\[
 \mathcal C(n_t m,3r)
 \le J^{o(1)}\min\left\{J^{-2}V^{6/5-1/1280},\
                    M J^{1+d-1/512}\right\}.                         \tag{2}
\]
In particular the first majorant alone gives \(\mathcal C(n_t m,3r)\le J^{1+o(1)}\) for \(0<d\le1/921\), and the second gives it for \(0<d\le1/768\).

*Proof.* Write \(\mathcal C(n,s)\) for the supremum in (1) with radius \(s\). Put \(e=V^{-2/5}\le r\). A maximal chord-\(e\)-separated set in the chord-\(3r\) cap covers it by chord-\(e\) caps. Its chord-\(e/2\) caps have disjoint interiors in a chord-\((3r+e/2)\) cap. A chord-\(h\) cap on \(S^2\) has probability area \(h^2/4\) by integration in the axial coordinate. Thus the covering uses \(O((r/e)^2)\) caps. Applying (1) on the shell of norm \(n_t m\) gives the first bound in (2). Applying (2) of \(\mathrm{amplifier.md}\) to (1) gives the second. Since \(M\le4J^{d/2}\), the respective exponents of \(J\) are at most
\[
 1-\tfrac1{512}+(\tfrac95-\tfrac3{2560})d+o(1),\qquad
 1-\tfrac1{512}+\tfrac32 d+o(1).
\]
Here \((9/5-3/2560)/921=(3/2)/768=1/512\). \(\square\)

[PROVED] For the centered amplified coefficient \(a_t(x)\) and the nonresonant set \(\mathcal R\) of \(\mathrm{amplifier.md}\), put
\[
 D_x(r)=\inf_{0\ne v\in\mathbb Z[\sqrt2]^3}|\sigma_1v|\,|\sigma_2v|
                 \left(r+\frac{|\sigma_1 v\times x|}{|\sigma_1 v|}\right),
 \qquad \mathcal U_t=\{x\in\mathcal R:D_x(r)>J^{-1/2-3d/2}\},
\]
Then
\[
 \sup_x K_t(x)\le J^{1+3d/2-1/512+o(1)},\qquad
 \sup_{x\in\mathcal U_t}a_t(x)\le\sup_{x\in\mathcal R}a_t(x)
                \le J^{-1/4+d-1/512+o(1)}.
\]
Hence
\[
 \begin{split}
 0<d<1/768&\ \Longrightarrow\
       \sup_{x\in\mathcal R}a_t(x)\le J^{-1/4-d/2}
       \quad(t\text{ sufficiently large}),\\
 d=1/768&\ \Longrightarrow\
       \sup_{x\in\mathcal R}a_t(x)\le J^{-1/4-d/2+o(1)},\\
 (0,5/2+1/768)&\subseteq\{\text{two-round exchange rates}\}.
 \end{split}                                                        \tag{3}
\]

*Proof.* Apply (3) of \(\mathrm{amplifier.md}\) with (1). The saving beyond \(-1/4-d/2\) is \(1/512-3d/2\), positive for \(d<1/768\). At \(d=1/768\) apply the verified two-round implication 24B P4. \(\square\)
