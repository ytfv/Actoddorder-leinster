# Exact two-prime cluster/Pascal-budget model: why the coarse invariants do not yet close the gap

**Purpose:** A hostile exact model for the proposed strategy “intersect every prime-power cluster partition with the marked-witness Pascal budgets and derive a contradiction.” It is not a Casas--Alvero polynomial. It shows that the listed coarse necessary conditions can coexist for two prime powers in a nearly-squarefree multiplicity profile; the remaining obstruction is in the exact simultaneous Hasse equations.

## Root and multiplicity data

Take six distinct rational roots
\[
(\alpha,u,c,w,x,y)=(3,9,0,4,10,-44)
\]
with multiplicities
\[
(7,1,1,1,1,1).
\]
Then \(n=12\), \(M=7\), and \(\delta=5\). The weighted centroid is exactly the root \(c=0\), since
\[
7\cdot3+9+0+4+10-44=0.
\]
The real convex hull is the interval \([-44,10]\); its four interior root labels are \(\alpha,u,c,w\), and its two boundary labels are \(x,y\).

## Both exact prime-power cluster partitions occur

At \(p=2\), the exact prime-power divisor is \(q=4\). The two residue classes are
\[
A_2=\{\alpha,u\},\quad \mathrm{wt}(A_2)=8=n-q,
\qquad
B_2=\{c,w,x,y\},\quad \mathrm{wt}(B_2)=4=q.
\]
All differences within either block are even, and every cross-block difference is odd. Thus the normalized 2-adic diameter is one and this is precisely the two-block mass pattern from the new theorem.

For these degrees the cluster thresholds are strictly below one: at \(p=2\), testing \(j=2\) gives \(\lambda_2\le1/(12-2)=1/10\); at \(p=3\), testing \(j=1\) gives \(\lambda_1\le1/(12-1)=1/11\). Thus divisibility of within-block differences by the relevant prime puts them strictly inside the depth-threshold disks, while the cross-block unit differences separate the two blocks exactly.

At \(p=3\), the exact prime-power divisor is \(q=3\). The residue classes are
\[
A_3=\{\alpha,u,c\},\quad \mathrm{wt}(A_3)=9=n-q,
\qquad
B_3=\{w,x,y\},\quad \mathrm{wt}(B_3)=3=q.
\]
All differences within either block are divisible by 3, and every cross-block difference is a 3-adic unit. This is the corresponding two-block pattern at 3.

The two partitions are compatible: their intersection cells have weights
\[
\begin{array}{c|cc}
 & A_3 & B_3\\ \hline
A_2 & 8 & 0\\
B_2 & 1 & 3
\end{array}
\]
(the weight-1 cell is \(c\)). In particular, simultaneous clustering at two different primes does not force a contradiction at the level of partition masses.

## Marked high-derivative witnesses and Pascal budgets

For the five deficiency indices \(k=1,\ldots,5\), use the following abstract marked assignment:
\[
1\mapsto c,\quad
2\mapsto u,\quad
3\mapsto w,\quad
4\mapsto c,\quad
5\mapsto\alpha.
\]
Every assigned label is an interior root. The \(k=1\) witness is exactly the centroid. The order-\(q\) witness localization from the two-block theorem also holds at both primes:
- \(q=3\): the \(k=3\) witness \(w\) lies in \(B_3\);
- \(q=4\): the \(k=4\) witness \(c\) lies in \(B_2\).

The witness counts are
\[
(\kappa_\alpha,\kappa_u,\kappa_c,\kappa_w,\kappa_x,\kappa_y)
=(1,1,2,1,0,0).
\]
Therefore the loads \(m_i+\kappa_i\) are \((8,2,3,2,1,1)\). Every pair satisfies the all-label Pascal budget
\[
(m_i+\kappa_i)+(m_j+\kappa_j)\le12;
\]
the largest pair sum is \(8+3=11\). The complete marked set \(\{\alpha,u,c,w\}\) also meets both sides of each p-adic two-block partition, as required by the all-anchor witness-diameter statement.

Thus the multiplicities, centroid, convex-hull witness restriction, both prime-power cluster partitions, both marked order-\(q\) witness locations, all-label pairwise Pascal budgets, and the finite-place witness-diameter condition are simultaneously compatible.

## Exact coefficients show what is still missing

For this root data, compute \(g_{k,i}=[T^k]G_i(T)\) exactly. In root order \((\alpha,u,c,w,x,y)\), the first-, third-, and fourth-coefficient rows are
\[
(g_{1,i})_i=(36,108,0,48,120,-528),
\]
\[
(g_{3,i})_i=(734,89294,27734,-2106,137934,-18229626),
\]
\[
(g_{4,i})_i=(5655,1153371,-338568,-3984,2166492,1748328528).
\]
These exhibit the predicted residue pattern:
- at \(p=2\), \(g_{4,i}\) is odd on \(A_2\) and even on \(B_2\);
- at \(p=3\), \(g_{3,i}\equiv2\pmod3\) on \(A_3\) and \(g_{3,i}\equiv0\pmod3\) on \(B_3\).

But the small-block coefficients are only divisible by the relevant prime, not zero in characteristic zero. In fact \(Y_1=0\), whereas the exact products \(Y_2,Y_3,Y_4,Y_5\) are all nonzero (the accompanying script recomputes them). So this model is **not** a Casas--Alvero counterexample and does not challenge the conjecture.

## Conclusion of the hostile test

This is an exact countermodel to the *inference* that the coarse p-adic two-block partitions plus the marked-witness Pascal budgets (even with centroid and convex-hull information) must already be contradictory. The data survive at \(n=12\), with two distinct prime powers \(4\) and \(3\), and with the order-\(q\) witnesses in the required small blocks.

A successful continuation must use the actual lift-level equalities \(g_{q,\omega_q}=0\), and then couple them to further exact coefficients \(g_{k,\omega_k}=0\). Mod-\(p\) vanishing on a small block is not enough. This is consistent with the obstruction described in \`marked_dyadic_mod8_lift.md\`: residue marker constraints can persist while the next exact witness equations remain decisive.

No claim about a realizable CA polynomial is made.
\n## Reproducibility\n\nThe accompanying exact-integer script was executed at its recorded parameter values. It verifies the centroid, both residue partitions and their masses, the marked-witness locations, every pairwise Pascal inequality, and the coefficient rows above. It confirms \\(Y_1=0\\) but computes nonzero exact values for \\(Y_2,Y_3,Y_4,Y_5\\). This audit is a check of the hostile model, not a search over Casas--Alvero polynomials.\n

## Reproducibility

The accompanying exact-integer script was executed at its recorded parameter values. It verifies the centroid, both residue partitions and their masses, the marked-witness locations, every pairwise Pascal inequality, and the coefficient rows above. It confirms \(Y_1=0\) but computes nonzero exact values for \(Y_2,Y_3,Y_4,Y_5\). This audit is a check of the hostile model, not a search over Casas--Alvero polynomials.
