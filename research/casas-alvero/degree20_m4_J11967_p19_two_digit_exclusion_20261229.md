# Degree 20, maximum root multiplicity 4: exact exclusion of mask \(J=11967\)

**Status:** this one residual witness mask is excluded. This is not an exclusion of all maximum-multiplicity-four cases and is not a degree-20 proof.

Reproduction:

\`\`\`sh
node research/casas-alvero/degree20_m4_J11967_p19_two_digit_exclusion_20261229.js
\`\`\`

The verifier has no external dependencies. It recomputes the residue recurrence, enumerates every phase assignment, computes the \(q^2\) coefficient in the truncated formal recurrence, and replays the final branch over \(\mathbb Z\).

## 1. Why this is an unresolved mask

The branch checkpoint \`degree20_m4_crossprime_checkpoint_1004.json\` contains
\[
(J,r,\texttt{p5ok},\texttt{p2ok})=(11967,4,\mathrm{true},\mathrm{true}).
\]
The same mask is in \`degree20_m4_p19_p17_first_masks.json\`; among its six p17 projected types it survives only the triple type (544 exact labels). Thus it had passed the extant p19/p17/p2/p5 mask filters.

Use the M=4 bit convention
\[
J=\sum_{i=4}^{18}\epsilon_i2^{i-4},\qquad
\epsilon_i=1\Longleftrightarrow y_i\text{ is the p=19 centroid witness}.
\]
For \(J=11967\),
\[
\{i:\epsilon_i=1\}=\{4,5,6,7,8,9,11,13,14,15,17\},
\]
and the free indices are
\[
F=\{10,12,16,18\}.
\]
I use no additional p17, p5, or p2 restrictions below: all p19 phase choices at the four free indices are allowed. This makes the exclusion independent of any possible tightening of those cross-prime filters.

## 2. Residue baseline and the Newton polygon

Normalize the fourfold root to \(0\) and the unique light/centroid root to \(1\). Then \(b_0=\cdots=b_3=0\), \(b_{19}=-1\), \(b_{20}=1\), and
\[
b_i=-\sum_{j=i+1}^{20}\binom{20-i}{j-i}b_jy_i^{\,j-i}.
\]
For the residue mask, \(y_i=1\) at marked indices and \(y_i=0\) at free indices. Descending in \(i\) gives
\[
(B_4,\ldots,B_{18})=
(3,4,7,16,6,8,0,13,0,16,4,3,0,2,0)\pmod {19}.
\]
In particular \(B_4=3\) and \(B_5=4\) are units.

Put \(A_i=\binom{20}{i}/19\), an integer for \(4\leq i\leq18\), and \(g(X)=f(X)/X^4\). Its constant coefficient is \(19A_4b_4\), of 19-adic valuation exactly one. For \(1\leq k\leq14\), its \(X^k\)-coefficient is \(19A_{4+k}b_{4+k}\), so has valuation at least one. Its \(X^{15}\)-coefficient is
\[
\binom{20}{19}b_{19}=-20,
\]
a unit, and its \(X^{16}\)-coefficient is \(1\). The lower Newton polygon therefore has vertices \((0,1),(15,0),(16,0)\). Consequently \(g\) has fifteen roots of valuation \(1/15\) and one unit root. The latter is the centroid \(1\): modulo 19, \(\bar g=X^{15}(X-1)\), and the root \(1\) is simple. The other fifteen roots are all the nonzero roots in the heavy residue disk. There are no additional nonzero roots of greater valuation in that disk.

Choose \(q\) with
\[
q^{15}=\frac{19A_4b_4}{20}.
\]
For a nonzero heavy root \(y=qz\), the equation \(g(qz)=0\), divided by \(19A_4b_4\), is
\[
1-z^{15}
+q\left(\frac{z^{16}}{20}
       +\frac{A_5b_5}{A_4b_4}z\right)+O(q^2)=0.
\]
At \(q=0\), the phase \(\alpha=\bar z\) satisfies \(\alpha^{15}=1\). Since \(15\) is prime to 19, every such phase is simple. The fifteen phases all lie in
\[
\mathbb F_{19^2}=\mathbb F_{19}[u]/(u^2-2),
\]
because \(2\) is a nonsquare modulo 19 and \(15\mid(19^2-1)\).

At the residue baseline,
\[
A_4=255\equiv8,\quad A_5=816\equiv18,\quad
B_4=3,\quad B_5=4\pmod {19},
\]
so
\[
\rho=\frac{A_5B_5}{A_4B_4}\equiv3,\qquad
\kappa=\frac{\rho+20^{-1}}{15}\equiv18\pmod {19}.
\]
Hensel expansion of the simple phase root gives
\[
z(q)=\alpha+\kappa\alpha^2q+O(q^2)
=\alpha+18\alpha^2q+O(q^2).
\]
A free witness is therefore either the exact root \(0\), or one of the fifteen nonzero phases with this forced first correction. The zero phase is exact zero, since the Newton polygon accounts for all fifteen nonzero heavy roots at valuation \(1/15\).

## 3. The necessary equation and its first digit

Because \(f(1)=0\) and \(b_{19}=-1,b_{20}=1\),
\[
0=f(1)=-19+\sum_{i=4}^{18}\binom{20}{i}b_i.
\]
Equivalently, the exact characteristic-zero equation is
\[
E:=-1+\sum_{i=4}^{18}A_ib_i=0. \tag{1}
\]
At the residue baseline \(E\equiv0\pmod {19}\).

Differentiating the descending recurrence with respect to a free \(y_i=qz_i\), and propagating through the lower marked rows, gives the effective weights
\[
W_i=A_i-\sum_{\substack{4\leq j<i\\j\in J}}
             \binom{20-j}{i-j}W_j\pmod {19},
\qquad
L_i=-(20-i)W_iB_{i+1}.
\]
For the four free indices, the exact values are
\[
(W_{10},W_{12},W_{16},W_{18})=(6,2,17,7),
\]
\[
(L_{10},L_{12},L_{16},L_{18})=(18,10,16,14).
\]
Thus the first \(q\)-coefficient of (1) is
\[
E_1=18\alpha_{10}+10\alpha_{12}
       +16\alpha_{16}+14\alpha_{18}=0
       \quad\text{in }\mathbb F_{19^2}, \tag{2}
\]
where each \(\alpha_i\in\{0\}\cup\mu_{15}\).

The verifier enumerates \(\mathbb F_{19^2}\) directly and finds all fifteen roots of \(Z^{15}-1\). It exhausts all
\[
16^4=65,536
\]
assignments in \((\{0\}\cup\mu_{15})^4\). Exactly **181** satisfy (2).

## 4. The second digit eliminates 180 of those 181 assignments

For each of the 181 first-digit solutions, substitute
\[
y_i(q)=
\begin{cases}
1,&i\in J,\\
0,&i\notin J,\ \alpha_i=0,\\
q\alpha_i+18q^2\alpha_i^2,&i\notin J,\ \alpha_i\ne0,
\end{cases}
\]
into the full descending recurrence, in
\(\mathbb F_{19^2}[q]/(q^3)\). Compute \(b_i(q)\) from \(i=18\) down to \(4\), then compute \(E(q)\) from (1). This includes both the quadratic terms of the coefficient recurrence and the Hensel correction of every nonzero witness root; it is not merely the quadratic part of \(E\) with uncorrected phases.

Exactly **one** of the 181 assignments has \(E_2=0\), namely
\[
(\alpha_{10},\alpha_{12},\alpha_{16},\alpha_{18})=(0,0,0,0).
\]
The program also checks the four entries of the first-order gradient independently by substituting one nonzero phase at a time into the full series recurrence.

Why are the \(q\)- and \(q^2\)-coefficients necessary? The constant residue of \(E\) is divisible by 19, while \(q^{15}\) is 19 times a unit. Hence the constant carry has \(q\)-order at least 15 and cannot cancel a nonzero coefficient of \(q\) or \(q^2\). Since the exact equation is \(E=0\), both of these lower coefficients must vanish.

## 5. Exact elimination of the sole remaining branch

All four zero phases mean that the corresponding witnesses are the exact root \(0\), not merely roots of positive valuation. Thus every witness is now exactly \(y_i=1\) on \(J\) and \(y_i=0\) off \(J\). The recurrence can be replayed over \(\mathbb Z\), with no reduction modulo 19:
\[
(b_4,\ldots,b_{20})=
\begin{aligned}[t]
(&104192203,-38555803,12577475,-3457091,735439,\\
 &-97120,0,2312,0,-155,61,-16,0,2,0,-1,1).
\end{aligned}
\]
Substitution in the exact equation (1) gives
\[
E=10,697,931,190\ne0,
\]
contradicting \(f(1)=0\).

Therefore the residual mask \(J=11967\) is impossible in characteristic zero.

## Scope and remaining gap

This closes one previously surviving M=4 mask, not the whole M=4 stratum. In the cited cross-prime checkpoint, 801 M=4 masks survived the existing p17/p2/p5 filters; this certificate removes \(J=11967\), leaving 800 in that checkpoint. The M=5 exceptional \(r=6\) masks, the higher M=5 layers, and the M=2/M=3 branches also remain. The degree-20 Casas–Alvero conjecture is **not** settled by this certificate.
