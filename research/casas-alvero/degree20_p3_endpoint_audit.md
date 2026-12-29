# Characteristic-three two-endpoint formula audit

**Status:** exact finite calculation, with a kernel-checked Lean implementation. This corrects an endpoint criterion; it is not a degree-20 or unrestricted Casas–Alvero proof.

For \(f(X)=X^a(X-1)^b\), let \(H_k f(x)\) be the coefficient of \(T^k\) in \(f(x+T)\). Expanding at the two roots gives
\[
f(T)=T^a(T-1)^b,\qquad f(1+T)=(1+T)^aT^b.
\]
Hence, in characteristic three,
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
The common-root condition at order \(k\) is that at least one endpoint value vanishes. The unshifted test using \(\binom ak\) and \(\binom bk\) does not represent these endpoint expansions.

For \((a,b)=(11,9)\), order \(k=11\) gives
\[
H_{11}f(0)=(-1)^9\binom90=2,\qquad
H_{11}f(1)=\binom{11}{2}=55=1\pmod3.
\]
Thus \(X^{11}(X-1)^9\) is not Hasse–CA.

For \((a,b)=(2,18)\), the corrected exact check verifies that every proper order \(1\le k\le19\) vanishes at at least one endpoint. This is only a surviving modular reduction, not a characteristic-zero counterexample.

The implementation is in \`Leinster/CasasAlvero/P3CentroidSieve.lean\` and \`degree20_p3_endpoint_check.py\`. The Lean file is imported by the aggregate \`Leinster.CasasAlvero\` module, so \`lake build Leinster\` compiles it. The Python verifier runs in the full-library GitHub Actions job and checks the closed formulas against direct polynomial expansion.

## Scope still open

The centroid partition sieve eliminates six of the seven listed p=17 multiplicity profiles via the \((11,9)\) obstruction. The remaining profile \((1,1,2,5,5,6)\) admits the \((2,18)\) residue reduction, so this particular characteristic-three sieve does not eliminate it. The p-adic transfer hypotheses and upstream p=17 survivor census remain separate dependencies. Neither this note nor these formal certificates prove degree 20.
