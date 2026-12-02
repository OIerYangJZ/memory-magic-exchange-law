[NUMERICAL] **G2.1.** With \(c=3,5\) denoting \(\kappa=1/3,2/5\), respectively, the depth sets and cutoffs are
\[
 \begin{split}
 T_3&=\{3d:4\le d\le16\},\qquad
 T_5=\bigcup_{d=4}^{16}\{\lfloor5d/2\rfloor,\lceil5d/2\rceil\},\\
 J&=2^{\kappa t},\qquad n=2\lfloor J/2\rfloor .
 \end{split}
\]
The odd dyadic exponents on curve 5 lie between the two selected integer depths. The normalization uses the real \(J\) in each row. Coordinates for the scanned maxima are sorted absolute unit coordinates. The axis indices use increasing height through 12, then lexicographically increasing integer numerator triples \(((a_i,b_i))_{i=1}^3\), as in B1.2, with \(p_i=(a_i+b_i\sqrt2)/\varpi^h\). For each reported endpoint \(p\), \((i,h,a_1,a_2,a_3,Jd)\) gives the nearest representative \(a\in D_{12}^{\downarrow}\), \(h=H(a)\), \(d=2\arcsin(\|p^\downarrow-a\|/2)\). For \(p\notin\Gamma z\), the unrestricted nearest-axis set is empty by B3. The last six columns of \(\texttt{maxima.csv}\) give the nearest sampled periodic axis, its first word cost, and the scaled distance for each endpoint. The shell cardinalities for \(h=0,\ldots,12\) are \((1,1,1,1,2,4,8,16,32,64,128,256,512)\).

[NUMERICAL] **G2.2.** For a Cartesian unit vector \(a\), put \(i=\min\arg\min_i|a_i|\), \(u=(a\times e_i)/\|a\times e_i\|\), \(v=a\times u\), and
\[
 r(a,K,\phi)=a\cos(K/J)+(u\cos\phi+v\sin\phi)\sin(K/J).
\]
Before folding, \(d(a,r(a,K,\phi))=\arccos(\cos(K/J))=K/J\) for \(K\le\pi J\), including all the radii at \(J\ge1024\).
The families in \(\texttt{slice.csv}\) are
\[
 \begin{array}{c|l}
 0 & D_{12}^{\downarrow}\\
 1 &r(a,2^s,\phi),\ a\in D_{12}^{\downarrow},\ -2\le s\le6,\ s\in\mathbb Z,\ 
       \phi\in\{.173,1.037\}\ (n\le16384),\quad \phi=.173\ (n>16384)\\
 2 &\text{all 1,722 round-21 axes}\\
 3 &r(a,2^s,\phi),\ a\in D_{12}^{\downarrow},\ -2\le s\le6,\ s\in\mathbb Z,\ 
      \phi\in\{\pi+.173,3\pi/2+.31\}\\
 3 &r(a,2^{s/2}/4,(l+.31)\pi/4),\ a\in D_8^{\downarrow},\ 0\le s\le16,\ 0\le l<8 .
 \end{array}
\]
All rows sum all even degrees. At distance \(r<.15\) from a coordinate pole the synthesis uses that pole as polar axis and retains \(k=m/4\le\min(\lfloor n/4\rfloor,\lfloor\lceil2enr+64\rceil/4\rfloor)\), with just \(k=0\) at coincidence. The tail bound is G1.4. Elsewhere the polar coordinate is the smallest absolute component. The degree recurrence rescales the sectoral seed and its two iterates by powers of \(2^{500}\).

[NUMERICAL] **G2.3.** In \(\texttt{mesh.csv}\), designs \(0,1,2\) have the rectangle of G1.9 with the displayed \((b,f)\). Design 0 sums every degree. Design 1 samples two degrees without replacement in each of \(48\) consecutive equal-count strata up to \(n=16384\), or \(32\) strata above it, for \(J>2400\). The stratum boundaries in even-degree index are \(\lfloor i(n/2)/s\rfloor\). The PCG64 seed is \(732001+113c+t\). Each latitude row retains the maximum in each of eight consecutive azimuth bins. Among the top 500 retained nodes, the first 16 with pairwise folded chord distances greater than \(.30/J\), or all eligible earlier nodes at exhaustion, receive full-degree evaluations. Design 2 uses the residual-checked full-degree calculation of G1.10. Design 3 uses its product gnomonic mesh. For designs \(4,5,6,7\) the fixed latitudes are \(0,1/J,8/J,\arcsin(1/\sqrt3)\), with the whole-degree sum on each circle. With \(f=2^{\lceil\log_2(4n)\rceil}\) each such circle has \(f+1\) azimuths modulo symmetry. Its cosine coefficients are obtained by squaring the real Fourier synthesis for each degree on a periodic grid of size \(>4\lfloor j/4\rfloor\) and transforming back before summing degrees. The last evaluation at its winning node uses the independent degree recurrence. The reported factor is G1.8 for the indicated statistic and domain, with \(\rho=\pi/(8f)\) in the azimuth parameter on a circle. A blank factor denotes \(n\rho\ge\sqrt2\). Design 8 sums all degrees on a second full rectangle with \(f=4096\) and \(b=1024,512,384\) for \(n\le16384,\ 16384<n\le38000,\ n>38000\), respectively. It aliases the cosine orders onto a length-\(2f\) Fourier grid within each degree and checks the largest value in each of 16 azimuth bins by G1.3. Only design 2 and design 3 have the outward-rounded continuum bounds in \(\texttt{certificate.csv}\).

[NUMERICAL] **G2.4.** In \(\texttt{pairs.csv}\) the first thirteen families and their indices are those of the round-21 \(\texttt{pairs.csv}\). For \(n\le1024\) all 5,297 are included. At larger \(n\) retain all of families \(0,3,4,6,10\). In each of \(1,2,5,9\) retain zero-based rows of stride \(\max(1,\lfloor m/10\rfloor)\) among the \(m\) rows of that family. In each remaining family retain the indices \(\lfloor (m-1)i/(u-1)\rfloor\), \(0\le i<u=\min(m,12)\). Additional families are
\[
 \begin{array}{c|l}
 13 &(a,r(a,K,.223)),\ a\in D_8^\downarrow,\quad K\in\{0,1/4,1/2,1,2,4,8,16,32,64\}\\
 14 &32\ \text{independent Gaussian-normalized pairs, PCG64}(230023)\\
 15,16,17 &(a_h,x),\ h=1,2,3,\quad\text{G1.5 at every degree}\\
 18 &(y_i,x_d),\quad\text{fixed source and target blocks at every degree}.
 \end{array}
\]
For \(15,16,17\), \(x\) traverses \(D_8^\downarrow\), 24 folded Gaussian directions from PCG64(420023), \((1,1,1)/\sqrt3\), and all nine nonzero radii of family 13 about \(a_h\) at angles \(.223,1.037\). For 18 the eight sources are \(a_1\), the first height-four axis, the last height-eight axis, the body diagonal, the first endpoints of the first three round-21 generic pairs, and \(r(a_1,.002J,.223)\). The targets include the pole, height-\(\le8\) axes, the body diagonal, both endpoints of the three generic pairs, and displacements of the face diagonal and last height-eight axis. Each output row gives both actual endpoints. For \(j\le24576\) the block uses the binary64 forward recurrence. Above 24576 it retains targets shared with these sources, the pole, target indices 3 and 4, and the last five targets. It uses binary32 matrix products, binary64 construction and final scalar products, and the bilinear identities
\[
 q_{2s}=\langle v_s(x),v_s(y)\rangle-\langle v_{s-1}(x),v_{s-1}(y)\rangle,\qquad
 q_{2s+1}=\langle v_s(x),v_{s+1}(y)-v_{s-1}(y)\rangle
\]
with the degree index suppressed. These follow from Chebyshev fusion. Only full-degree entries of this fixed block are tabulated.

[NUMERICAL] **G2.5.** Families \(0,\ldots,14\) sum every even degree through \(J=16384\). Above that cutoff the first design takes two uniform degrees per stratum in 48 consecutive strata at seed \(23000000+100c+t\). For the second design write \(u_j=(2j+1)q_{j,t}(z,z)^2/J\). Split the degree indices into eight consecutive nearly equal bands (earlier bands receive the remainder), order each band by \(u_j\), take its largest two with certainty and two independent uniform-without-replacement indices in each of six equal-count subgroups of the remainder. The seed is \(930023+100c+t\). With \(\beta=\widehat F_1(x,y)/\widehat F_1(z,z)\), the second estimate uses the control in G1.12 and 112 degrees. The two standard-error columns use G1.12. In \(\texttt{screen.csv}\), methods \(0,1\) are the first twelve pairs by each respective estimate, with full-degree reevaluations. Method 2 contains the spatial screen of G2.3. Sampled-degree maxima do not enter the fits.

[NUMERICAL] **G2.6.** In \(\texttt{local.csv}\), method 0 uses full-degree finite-difference Newton steps in geodesic tangent coordinates scaled by \(1/J\), with a backtracking step along the gradient for indefinite curvature. Starts are the best separated mesh, arithmetic and displaced candidates, including the best of family 3. Method 1 uses all four tangent coordinates with centered differences, diagonal Hessian scaling and line search. Starts are the slice mesh winner paired with the pole, the best mixed candidate, the best arithmetic pair with both pole chord distances above \(2/J\), and a best candidate at scaled product chord distance in \((.1,1.8)\) from the latter when present. A pole-pole start uses G1.6. Otherwise the objective uses all degrees through \(J=1024\), 48 stratified degrees for \(1024<J\le18000\), or 20 at higher cutoffs, with seed \(6400023+53t+c\). Method 2 uses the full-degree local kernel
\[
 (\langle Pe_{4k},U_t(A/\sqrt8)Pe_{4l}\rangle)_{0\le k,l\le6}
\]
and G1.4 in the two pole charts. The four scaled tangent coordinates range over \([-2,2]^4\). L-BFGS-B uses three-point gradients on the explicit expression. At each endpoint the hypergeometric terms with \(0\le k\le18\) are retained. Here \(j(j+1)\sin^2(\theta/2)\le 2(1+1/j)\le3\); the omitted series is bounded by \(3^{19}/(19!)^2\,(1-3/400)^{-1}\) before its prefactor. Starts include the origin, two prescribed joint displacements and the best available mixed pair with both scaled radial coordinates in \((.09,1.99)\).

[NUMERICAL] **G2.7.** In \(\texttt{maxima.csv}\), scopes \(0,2,3\) denote pole, slice and general pairs. \(L\) is the largest full-degree value from the applicable designs, finalists and optimizations. The reported representative is the pole when its value differs from \(L\) by at most \(10^{-5}\max(1,L)\); both floating values are retained. In \(\texttt{fits.csv}\) the observation is the representative's value. For models \(0,1,2\) let \(X=t,J,\log_2J\), respectively. The coefficient and exponent minimize \(\sum_{\rm train}(\log F-\log a-b\log X)^2\). The test rows have \(J=65536\). The training endpoints are inclusive with \(J<65536\). Curve 0 pools both curves, with a single common coefficient and exponent. On each individual curve \((\log_2J)^b=\kappa^b t^b\) exactly.

[NUMERICAL] **G2.8.** In \(\texttt{validation.csv}\), method 0 is the worst absolute error on all common round-21 energy rows at the indicated depth and cutoff. Methods 1 and 2 compare the pole with the round-22 spectral and norm-fibre sums. Method 3 recomputes Matsumoto–Amano words and checks their integer count \(24(2^{t+1}-1)\). Method 4 compares mixed moments with the supplied eigensystem. Method 6 compares G1.5 with coincident direct-block pairs. In \(\texttt{precision.csv}\), methods 0 and 1 compare the two pole block constructions degreewise (worst degree) and after summing energy. Method 2 gives the worst fixed-pair moment discrepancy among the selected comparison degrees and controls against a full-time binary64 recurrence.

[NUMERICAL] **G2.9.** For \(s=0,\ldots,6\), enumerate \(T^e B_1\cdots B_{s-e}C\), \(e=0,1,\ e\le s\), \(B_i\in\{HT,SHT\}\), \(C\) a rotational signed permutation. For each nonidentity rotation \(g\) take the unit top eigenvector of \((g+g^\top)/2\), fold, set magnitudes below \(2\cdot10^{-13}\) to zero, normalize and deduplicate at 11 decimal places. The numbers of new axes are \((3,3,3,8,11,28,43)\). \(\texttt{periodic_axes.csv}\) gives witnesses. The low bit in \(\texttt{bits}\) specifies \(B_1\). The Clifford indices follow lexicographic permutation order then sign tuples in \(\{-1,1\}^3\) with determinant one. Slice family 4 contains these 99 axes and both tangent rays \(.223,2.37\) at all nine dyadic radii. In \(\texttt{periodic.csv}\) the families are
\[
 \begin{array}{c|l}
 0 &(p,p)\\
 1 &(p,r(p,K,.613)),\quad K=.5,2,8\\
 2 &(p_i,p_j),\ i\le j,\quad s(p_i),s(p_j)\le3\\
 3,4,5 &(p,x),\ s(p)\le3,\quad x\in\{(T_{i_l}\cdots T_{i_1}p)^\downarrow\},\quad l=1,2,3\\
 6 &(p_i,p_j),\ 0\le i\le j<12,\quad\text{all even degrees}.
 \end{array}
\]
For 6 the indices in the 99-axis catalogue are \((2,1,0,3,4,5,7,8,10,11,12,16)\). These 78 pairs use the binary32 half-time recurrence with binary64 geometry, scalar products and energy sums. Families 0–5 use all even degrees for \(J\le2400\), then two uniform degrees per stratum with 36 strata through \(J=16384\) and 24 above it, at seed \(260023+100c+t\). Method 3 in \(\texttt{screen.csv}\) verifies the winning periodic pair with all degrees. In \(\texttt{orbit_checks.csv}\), method 0 tests the full pole total, 1 the full diagonal totals against independent binary64 mixed recurrences when available, and 2 the indicated individual mixed moments. The first coordinate-axis pole and the height-one face diagonal occur in both inventories.

[NUMERICAL] **G2.10.** Local method 3 starts from the product-net winner when available and the strongest periodic pair with both pole chord distances above \(1/J\). It also tests the \(HT\) diagonal and a displaced periodic pair when distinct starts are available, with the four-parameter objective and degree schedule of method 1. Method 4 recomputes the resulting point with all degrees for \(J\le4200\). In G2.3 the factor in design 1 bounds the positive weighted degree subsample in exact arithmetic. In designs 4–7 it bounds the supremum along that circle.

[NUMERICAL] **G2.10a.** Every endpoint pair returned by methods 1 and 3 of \(\texttt{local.csv}\) also has a full-degree evaluation. Methods 5 and 6 supply these evaluations for the partial-degree rows of methods 1 and 3, respectively, beyond those already evaluated by method 4. At one of the first four arithmetic axes within chord distance \(5\cdot10^{-15}\), the evaluation uses G1.1 or G1.5. At the remaining pairs it uses the bilinear identities of G2.4 with binary32 matrix products, binary64 geometric coefficients, scalar products and energy sums. For each applicable \((t,J)\), \(\texttt{polish\_checks.csv}\) gives the largest discrepancy against independent full-time binary64 moments at each of \(j=n,2\lfloor n/4\rfloor\).

[NUMERICAL] **G2.11a.** Method 7 in \(\texttt{validation.csv}\) uses \(t=30,J=32\), the pole pair, the \(HT\) diagonal and the first round-21 Gaussian pair. For \(s=14,15\), all \(24(2^{s+1}-1)\) words are enumerated:
\[
 w_{j,s}(u)=\frac1{24\sqrt{2^s}}\sum_{g\in\mathcal G_s}e_{gu},
 \qquad q_{j,30}(x,y)=w_{j,15}(x)^\top w_{j,15}(y)-w_{j,14}(x)^\top w_{j,14}(y).
\]
Here the sum is already Clifford invariant. The cosine amplitudes use \(\Re((x_1+ix_2)^m)\) in the sectoral seed of G1.3. Left multiplication by \(T\) multiplies its order-\(4k\) component by \((-1)^k\).
