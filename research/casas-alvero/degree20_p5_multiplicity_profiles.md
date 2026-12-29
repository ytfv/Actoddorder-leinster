# Degree 20: multiplicity profiles over the three p=5 residue roots

**Status:** exact finite combinatorial reduction of a hypothetical counterexample. This is not an exclusion of the remaining cases and is not a proof of the degree-20 case.

## 1. Inputs

Assume a characteristic-zero Casas–Alvero counterexample of degree 20 and choose the root used in the p-adic transfer at \(p=5\) to be \(0\), with a distinct root scaled to \(1\). The transfer lemma in Jandhyala's December 2026 preprint gives

\[
\bar f(X)=U(X^5),
\]

where \(U\in\overline{\mathbb F}_5[T]\) is monic of degree four, Hasse–Casas–Alvero, and has roots \(0\) and \(1\).

The exact resultant/Gröbner calculation in [degree20_p5_low_multiplicity.md](degree20_p5_low_multiplicity.md) gives only

\[
\begin{aligned}
U_1(T)&=T(T-1)^2(T-2),\\
U_2(T)&=T(T-1)(T-3)^2,\\
U_3(T)&=T^2(T-1)(T+1).
\end{aligned}
\]

The roots of these three polynomials all lie in \(\mathbb F_5\). Their root multiplicities, in increasing order of residue, are

| Reduction | Residue roots | Multiplicities in \(U\) | Multiplicities in \(\bar f=U(X^5)\) |
|---|---|---|---|
| \(U_1\) | \(0,1,2\) | \(1,2,1\) | \(5,10,5\) |
| \(U_2\) | \(0,1,3\) | \(1,1,2\) | \(5,5,10\) |
| \(U_3\) | \(0,1,4\) | \(2,1,1\) | \(10,5,5\) |

The last column follows from \(X^5-r=(X-r)^5\) for \(r\in\mathbb F_5\). Thus the roots of the characteristic-zero polynomial, grouped by their reductions modulo the chosen prime above \(5\), must split into three residue classes whose total multiplicities are the three numbers in that column.

We now use two published constraints:

- Jandhyala's degree-20 result gives multiplicity at most \(6\) for each root of a hypothetical degree-20 counterexample. The result is computer-assisted and is used here as an external input, not silently claimed as a Lean theorem.
- Marashdeh's structural reductions imply at least \(5\) distinct roots for a hypothetical counterexample. This is stronger than the elementary consequence of the multiplicity cap alone.

For this low-multiplicity branch, the chosen root in the residue-zero class has characteristic-zero multiplicity \(M\le5\).

## 2. Exact partition problem

For each residue class of total mass \(s\in\{5,10\}\), list the nondecreasing integer partitions of \(s\) whose parts lie in \(\{1,2,3,4,5,6\}\). Each part is the multiplicity of one distinct characteristic-zero root reducing to that residue.

The allowed partitions are finite:
- mass \(5\): \(7\) partitions;
- mass \(10\): \(35\) partitions.

For each candidate \(U_j\), form every triple of class partitions with the required masses. Retain a triple only if it has at least \(5\) parts in total. In the residue-zero class, mark one part \(M\le5\) for the selected root. Equal parts are marked only once, since choosing between equal-multiplicity roots gives the same marked multiplicity profile.

The resulting number of marked profiles is:

| Reduction | \(M=1\) | \(M=2\) | \(M=3\) | \(M=4\) | \(M=5\) | Total |
|---|---:|---:|---:|---:|---:|---:|
| \(U_1\) | 1,225 | 735 | 490 | 245 | 243 | **2,938** |
| \(U_2\) | 1,225 | 735 | 490 | 245 | 243 | **2,938** |
| \(U_3\) | 1,274 | 980 | 686 | 538 | 342 | **3,820** |

These are all multiplicity profiles compatible with the stated p=5 cluster masses, the bound \(m_i\le6\), the lower bound of five distinct roots, and the selected-root restriction \(M\le5\). They are not claimed to be realizable by a Casas–Alvero polynomial.

## 3. Witness residues retained by the p=5 reduction

The gcd table in the preceding p=5 classification also records the possible residue classes for the witnesses to the original derivative orders \(5,10,15\). In characteristic five,

\[
D^{[5k]}(U(X^5))=(D^{[k]}U)(X^5),
\]

so the witnesses reduce to common roots of \(U\) and its first three Hasse derivatives.

| Reduction | Order \(5\) witness residue | Order \(10\) witness residue(s) | Order \(15\) witness residue |
|---|---|---|---|
| \(U_1\) | \(1\) | \(0\) or \(2\) | \(1\) |
| \(U_2\) | \(3\) | \(0\) or \(1\) | \(3\) |
| \(U_3\) | \(0\) | \(1\) or \(4\) | \(0\) |

Thus each candidate leaves two residue choices for the order-10 witness, while the order-5 and order-15 witnesses are forced into the same residue class. This is a statement about reductions of witnesses; it does **not** say that the corresponding characteristic-zero witnesses are equal.

## 4. Reproducibility

Run:

\`\`\`sh
python research/casas-alvero/degree20_p5_multiplicity_profiles.py
\`\`\`

The script uses only the Python standard library. Its internal checks verify the partition counts, all cluster sums, the multiplicity cap, the selected-root multiplicity, and the five-root lower bound. It also checks the recorded witness residues lie among the roots of the corresponding quartic.

## 5. Exact scope and next gap

This reduction does not yet use the full order-by-order witness assignment, the requirement of at least three distinct recycled roots, or the independent \(17\)- and \(19\)-adic restrictions. It does not produce a characteristic-zero lift, and it does not exclude any of the \(2{,}938+2{,}938+3{,}820\) marked profiles.

The next substantive step is to couple each surviving marked profile to the p=17 and p=19 transfer equations, retaining the witness labels for all derivative orders. In particular, any argument that identifies two characteristic-zero witnesses merely because their residues agree would be invalid; residue equality only places them in the same cluster.

## References

- V. Jandhyala, [*Root multiplicities of hypothetical Casas–Alvero counterexamples: degree twenty and the degrees \(8p^a\)*](https://arxiv.org/abs/2612.04894), December 2026.
- M. F. Marashdeh, [*A descent-set obstruction for the Casas–Alvero conjecture*](https://arxiv.org/abs/2608.14726), August 2026.
