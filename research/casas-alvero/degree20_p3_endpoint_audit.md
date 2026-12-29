# Characteristic-three centroid and Hasse-endpoint audit

**Status:** exact finite calculations, with kernel-checked Lean implementations. These are necessary residue conditions, not a degree-20 or unrestricted Casas–Alvero proof.

For \(f(X)=X^a(X-1)^b\), let \(H_k f(x)\) be the coefficient of \(T^k\) in \(f(x+T)\). The endpoint expansions are
\[
f(T)=T^a(T-1)^b,\qquad f(1+T)=(1+T)^aT^b.
\]
Thus
\[
H_kf(0)=
\begin{cases}
0,&k<a,\\
(-1)^{b-k+a}\binom b{k-a},&k\ge a,
\end{cases}
\qquad
H_kf(1)=
\begin{cases}
0,&k<b,\\
\binom a{k-b},&k\ge b.
\end{cases}
\]
The common-root condition at order \(k\) is that at least one endpoint value vanishes. The unshifted test using \(\binom ak\) and \(\binom bk\) is not the correct endpoint expansion.

For \((a,b)=(11,9)\), order \(k=11\) gives
\[
H_{11}f(0)=(-1)^9\binom90=2,\qquad
H_{11}f(1)=\binom{11}{2}=55=1\pmod3.
\]
Therefore \(X^{11}(X-1)^9\) is not Hasse–CA.

For \((a,b)=(2,18)\), every proper order \(1\le k\le19\) vanishes at at least one of the two endpoints. This is a surviving modular reduction, not a characteristic-zero counterexample.

## The three-block survivor

The last p=17 multiplicity profile \((1,1,2,5,5,6)\) also admits the centroid-compatible block masses \((1,9,10)\), with the centroid in the block of mass \(9\). In characteristic three, the centroid relation for the other two blocks is
\[
1\cdot \alpha+10\cdot\beta=0,
\]
so after scaling the two distinct residue roots can be taken as \(\alpha=1\), \(\beta=2=-1\). The resulting reduction is
\[
G(X)=X^9(X-1)(X-2)^{10}\in\mathbb F_3[X].
\]
An exact expansion at each of its three roots verifies that, for every proper Hasse order \(1\le k\le19\), at least one root is a common-root witness. The chosen witness roots by order are recorded by \`degree20_p3_endpoint_check.py\`; the full finite statement is kernel-checked in \`Leinster/CasasAlvero/P3CentroidSieve.lean\`.

Thus the p=3 sieve has two surviving patterns for this multiplicity profile: the two-block pattern \((2,18)\) and the three-block pattern \((1,9,10)\). The \((9,11)\) pattern is excluded. The two surviving finite-field polynomials are not characteristic-zero counterexamples.

## Scope still open

The partition calculation eliminates six of the seven listed p=17 multiplicity profiles through the \((11,9)\) obstruction. The last profile has the two modular survivors above. The p-adic transfer hypotheses and upstream p=17 survivor census remain separate dependencies. Neither this note nor the formal certificates prove degree 20.
