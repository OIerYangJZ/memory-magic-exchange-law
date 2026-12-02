[PROVED] Use the bulk chart and signed shell of (3). For \(z=u(q)\) or \(v(q)\) let \(g_z=\gcd_R(\Re z,\Im z)\) up to a unit, and put
\[
 (\alpha_z,\beta_z)=(\Re z,\Im z)/g_z,\quad
 H_z=|(\alpha_z,\beta_z)|\,|(\alpha_z^\bullet,\beta_z^\bullet)|,\quad
 d(z,w)=\big|{\rm N}_{\mathbb Q(\sqrt2)/\mathbb Q}
             (\alpha_z\Im w-\beta_z\Re w)\big|.
\]
Both \(H_z,d(z,w)\) are independent of the generating associate. For \(T\ge1\), the number of ordered pairs \((q_*,v_*)\in S_x^2\) in the same \(s_x\)-interval with
\[
 \min_{\substack{(q_1,q_2)\in\{(q_*,v_*),(v_*,q_*)\}\\ Z\in\{u,v\}}}
              d(Z(q_1),Z(q_2))\le T
\]
is \(\ll N^{2/5+o(1)}(1+T)\), uniformly in \(x\). The determinant is the sine numerator of the relative ideal phase,
\[
 |\sin(\arg w-\arg z)|=\frac{|\alpha_z\Im w-\beta_z\Re w|}
 {|(\alpha_z,\beta_z)|\,|w|}.
\]

*Proof.* Work with either coordinate \(Z\). Its modulus on the cap is \(\asymp r_1\), in an interval of width \(O(r_1e)\). Its argument differs from \(s_x\) by a constant depending on \(x,g,Z\) and an error \(O(e)\), by the proof of (3). The ring \(R\) is norm Euclidean since rounding both coefficients of \(a+b\sqrt2\in\mathbb Q(\sqrt2)\) to nearest integers gives an error of absolute norm at most \(1/2\). Choose a balanced associate of the primitive vector, so both embedding lengths are \(\asymp\sqrt{H_z}\). There are \(O((1+Y)^2)\) such possible vectors of height \(\le Y\), by lattice counting in dimension four. Their heights are all \(\ll r_1r_2\), since \(|{\rm N}(g_z)|\ge1\).

For \(H_z\le N^{1/10}\) the possible arguments of \(z\) therefore occupy \(O(N^{1/5})\) fine \(s_x\)-cells, including both signs and the phase error \(O(e)\). Hölder and the fourth moment give at most \(N^{(1/5)(3/4)+(2/5)/4+o(1)}=N^{1/4+o(1)}\) first lifts. Each coarse cell has at most \(N^{(1/15)(3/4)+(2/5)/4+o(1)}=N^{3/20+o(1)}\) lifts. The pairs with such a first coordinate contribute \(N^{2/5+o(1)}\).

Fix the first lift with \(H_z>N^{1/10}\) and put \(D=\alpha_z\Im w-\beta_z\Re w\). Its two embeddings have polynomial height. For \(|{\rm N}(D)|\le T\) there are \(O((1+T)N^{o(1)})\) choices, since each possible nonzero integer norm has \(N^{o(1)}\) ideal divisors at polynomial height and each ideal \(O(1+\log N)\) generators in the height box, by multiplication by units. Include \(D=0\). At fixed \(D\), all differences between pairs \((\Re w,\Im w)\) equal \(\lambda(\alpha_z,\beta_z)\) for \(\lambda\in R\) by primitivity. Since \(|\arg w-\arg z|_{2\pi}\ll1/m\), the projection of \(w\) along the first direction lies in an interval of width \(O(r_1(e+m^{-2}))=O(r_1e)\). The conjugate projection has width \(O(r_2)\). The spacing by the norm of \(\lambda\) thus gives
\[
 \#\{w:D\ \mathrm{fixed}\}\ll 1+\frac{r_1r_2e}{H_z}\ll1 .
\]
Each \(w\) has \(N^{o(1)}\) complementary norm completions. Sum over \(A_x\le N^{2/5+o(1)}\) first lifts, both coordinate choices and both pair orientations. \(\square\)

[PROVED] Let \(0\le\kappa\le1/50,\ p=7/15-\kappa\). For each retained pair let \(Z'=\langle q',v'\rangle\) in the complex coordinates of (4). In \(P_t\) one may simultaneously delete the pairs in the preceding determinant bound with \(T=N^{1/15-\kappa}\), the pairs with \(|Z'|\le N^{-1/5-\kappa/2}\), and those with \(1-|Z'|^2\le N^{-2/5-\kappa}\), at a total cost \(O(N^{p+o(1)})\). The first cost follows from \(2/5+1/15-\kappa=p\). For the others the disk and the annulus have areas \(O(N^{-2/5-\kappa})\), so the vertical-section estimate in 03-conjugate gives \(O(N^{2/5+o(1)}+N^{13/15-2/5-\kappa+o(1)})\).
