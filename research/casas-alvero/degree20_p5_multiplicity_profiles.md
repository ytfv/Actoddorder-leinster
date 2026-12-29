# Degree 20: centroid-root multiplicity profiles over the three p=5 residue roots

**Status:** exact finite combinatorial reduction of a hypothetical counterexample. This is not an exclusion of the remaining cases and is not a proof of the degree-20 case.

## 1. Select the centroid

The p=19 argument in [degree20_p19_simple_root.md](degree20_p19_simple_root.md) proves that the centroid of any hypothetical degree-20 counterexample is a simple root. We translate this centroid to \(0\) before applying the p=5 transfer lemma. The root selected for the p=5 transfer therefore has characteristic-zero multiplicity exactly \(1\), and it is the witness for derivative order \(19\).

We also use two established structural inputs:
- every root of a hypothetical degree-20 counterexample has multiplicity at most \(6\), by Jandhyala's computer-assisted result;
- a hypothetical counterexample has at least \(5\) distinct roots, by the structural theorem recalled by Marashdeh.

These are external results, not theorem statements proved by this enumerator.

## 2. The p=5 transfer and its three quartics

Jandhyala's transfer lemma gives
\[
\bar f(X)=U(X^5),
\]
where \(U\in\mathbb F_5[T]\) is monic of degree four, Hasse–Casas–Alvero, and has roots \(0\) and \(1\).

The exact resultant/Gröbner calculation in [degree20_p5_low_multiplicity.md](degree20_p5_low_multiplicity.md) gives exactly three possibilities:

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

The last column follows from \(X^5-r=(X-r)^5\) for \(r\in\mathbb F_5\). Thus the characteristic-zero roots, grouped by their reductions modulo the chosen prime above \(5\), must split into three residue classes whose total multiplicities are the three numbers in that column.

The selected centroid is simple and lies in the residue-zero class. Hence the multiplicity partition of that class must contain a part equal to \(1\).

## 3. Exact finite partition filter

For each residue class of total mass \(s\in\{5,10\}\), list the nondecreasing integer partitions of \(s\) whose parts lie in \(\{1,2,3,4,5,6\}\). Each part is the multiplicity of one distinct characteristic-zero root reducing to that residue.

The allowed partitions are finite:
- mass \(5\): \(7\) partitions;
- mass \(10\): \(35\) partitions.

For each candidate \(U_j\), form every triple of class partitions with the required masses. Retain a triple only if:
1. the residue-zero partition contains the selected centroid, a part equal to \(1\);
2. every part is at most \(6\);
3. the total number of parts is at least \(5\).

The resulting number of unordered marked profiles is:

| Reduction | Compatible profiles |
|---|---:|
| \(U_1\) | **1,225** |
| \(U_2\) | **1,225** |
| \(U_3\) | **1,274** |
| **Total** | **3,724** |

The selected centroid is marked by its multiplicity and residue class; permuting equal-multiplicity roots within one residue class does not produce a new profile type. These are necessary combinatorial possibilities only. They are not claimed to be realisable by a Casas–Alvero polynomial.

## 4. Witness residues retained by the p=5 reduction

The gcd table in the preceding p=5 classification records the possible residue classes for the witnesses to original derivative orders \(5,10,15\). In characteristic five,

\[
D^{[5k]}(U(X^5))=(D^{[k]}U)(X^5),
\]

so the reduced witnesses are common roots of \(U\) and its first three Hasse derivatives.

| Reduction | Order \(5\) witness residue | Order \(10\) witness residue(s) | Order \(15\) witness residue | Order \(19\) centroid residue |
|---|---|---|---|---|
| \(U_1\) | \(1\) | \(0\) or \(2\) | \(1\) | \(0\) |
| \(U_2\) | \(3\) | \(0\) or \(1\) | \(3\) | \(0\) |
| \(U_3\) | \(0\) | \(1\) or \(4\) | \(0\) | \(0\) |

The order-19 witness is the centroid itself, translated to zero. The p=5 calculation alone does not identify the characteristic-zero witnesses for the other orders; roots with the same residue need not be equal.

## 5. Reproducibility

Run:

\`\`\`sh
python research/casas-alvero/degree20_p5_multiplicity_profiles.py
\`\`\`

The script uses only the Python standard library. Its internal checks verify the partition counts, all cluster sums, the multiplicity cap, the selected simple centroid, and the five-root lower bound. It also checks that the recorded witness residues lie among the roots of the corresponding quartic.

## 6. Exact scope and next gap

This reduction does not yet use the complete order-by-order witness assignment or derive the necessary high-precision local equations for the centroid/simple-root branch. Jandhyala's degree-20 witness-label tables in Sections 5–9 are for a selected root of exact multiplicity \(m\ge7\), so they cannot be applied verbatim here. The p=19 argument in [degree20_p19_simple_root.md](degree20_p19_simple_root.md) uses only the integrality part of his Lemma 2.1.

The next substantive step is to derive and combine the witness equations appropriate to a centroid-normalised simple root, retaining all derivative-order labels. Roots with the same residue need not be equal in characteristic zero, and an argument must not identify their witnesses merely from residue equality.

## References

- V. Jandhyala, [*Root multiplicities of hypothetical Casas–Alvero counterexamples: degree twenty and the degrees \(8p^a\)*](https://arxiv.org/abs/2612.04894), December 2026, especially Lemmas 2.1–2.2 and the scope of Section 5.
- M. F. Marashdeh, [*A descent-set obstruction for the Casas–Alvero conjecture*](https://arxiv.org/abs/2608.14726), August 2026.
