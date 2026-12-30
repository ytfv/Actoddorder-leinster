# Degree 20: simple-root multiplicity profiles over the three p=5 residue roots

**Status:** exact finite combinatorial reduction of a hypothetical counterexample. This is not an exclusion of the remaining cases and is not a proof of the degree-20 case.

## 1. Select a simple root

The p=19 argument in [degree20_p19_simple_root.md](degree20_p19_simple_root.md) proves that every hypothetical degree-20 counterexample has a simple root. We choose that simple root and translate it to \(0\). Thus the root selected for the p=5 transfer has characteristic-zero multiplicity exactly \(1\).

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

The selected simple root lies in the residue-zero class. Hence the multiplicity partition of that class must contain a part equal to \(1\).

## 3. Exact finite partition filter

For each residue class of total mass \(s\in\{5,10\}\), list the nondecreasing integer partitions of \(s\) whose parts lie in \(\{1,2,3,4,5,6\}\). Each part is the multiplicity of one distinct characteristic-zero root reducing to that residue.

The allowed partitions are finite:
- mass \(5\): \(7\) partitions;
- mass \(10\): \(35\) partitions.

For each candidate \(U_j\), form every triple of class partitions with the required masses. Retain a triple only if:
1. the residue-zero partition contains the selected simple root, a part equal to \(1\);
2. every part is at most \(6\);
3. the total number of parts is at least \(5\).

The resulting number of unordered residue-cluster profiles is:

| Reduction | Compatible profiles |
|---|---:|
| \(U_1\) | **1,225** |
| \(U_2\) | **1,225** |
| \(U_3\) | **1,274** |
| **Total** | **3,724** |

Equal-multiplicity roots within a single residue class are treated as indistinguishable. These are necessary combinatorial possibilities only. They are not claimed to be realisable by a Casas–Alvero polynomial.

## 4. Witness residues retained by the p=5 reduction

The gcd table in the preceding p=5 classification records the possible residue classes for the witnesses to original derivative orders \(5,10,15\). In characteristic five,
\[
D^{[5k]}(U(X^5))=(D^{[k]}U)(X^5),
\]
so the reduced witnesses are common roots of \(U\) and its first three Hasse derivatives.

| Reduction | Order \(5\) witness residue | Order \(10\) witness residue(s) | Order \(15\) witness residue |
|---|---|---|---|
| \(U_1\) | \(1\) | \(0\) or \(2\) | \(1\) |
| \(U_2\) | \(3\) | \(0\) or \(1\) | \(3\) |
| \(U_3\) | \(0\) | \(1\) or \(4\) | \(0\) |

Thus each candidate leaves two residue choices for the order-10 witness, while the order-5 and order-15 witnesses are forced into the same residue class. This is a statement about reductions of witnesses; it does **not** say that the corresponding characteristic-zero witnesses are equal.

## 5. Reproducibility

Run:
\`\`\`sh
python research/casas-alvero/degree20_p5_multiplicity_profiles.py
\`\`\`

The script uses only the Python standard library. Its internal checks verify the partition counts, all cluster sums, the multiplicity cap, the selected simple root, and the five-root lower bound. It also checks that the recorded witness residues lie among the roots of the corresponding quartic.

## 6. Exact scope and next gap

This reduction does not yet use the complete order-by-order witness assignment or derive the necessary high-precision local equations for the selected-simple-root branch. Jandhyala's degree-20 witness-label tables in Sections 5–9 are for a selected root of exact multiplicity \(m\ge7\), so they cannot be applied verbatim here. The argument in [degree20_p19_simple_root.md](degree20_p19_simple_root.md) uses only the integrality part of his Lemma 2.1.

The next substantive step is to derive and combine the witness equations appropriate to a simple root, retaining all derivative-order labels. Roots with the same residue need not be equal in characteristic zero, and an argument must not identify their witnesses merely from residue equality.

## References

- V. Jandhyala, [*Root multiplicities of hypothetical Casas–Alvero counterexamples: degree twenty and the degrees \(8p^a\)*](https://hexagonmath.org/2612.04894v1), 20 December 2026, especially Lemmas 2.1–2.2 and the scope of Section 5.
- M. F. Marashdeh, [*A descent-set obstruction for the Casas–Alvero conjecture*](https://arxiv.org/abs/2608.14726), August 2026.


## 7. Labelled order-5, order-10, and order-15 witnesses

The profile count above deliberately forgets which actual characteristic-zero root witnesses each of the three derivative orders. The residue gcd table nevertheless retains exact necessary classes. In every one of \(U_1,U_2,U_3\), the order-5 and order-15 witnesses reduce to the same residue, while the order-10 witness reduces to one of two different residues. Consequently the order-10 witness is always a different characteristic-zero root from both order-5 and order-15 witnesses. The latter two may coincide, but equality is not forced by equality of residues.

The new standard-library enumerator degree20_p5_labelled_witness_profiles.py makes roots distinct by their position within each residue cluster, marks one simple root in the residue-zero cluster as the centroid, and enumerates every ordered witness choice compatible with the residue table. It does not identify distinct roots merely because they have the same residue or multiplicity.

| Reduction | Profiles | Ordered \((w_5,w_{10},w_{15})\) choices | \(w_5=w_{15}\) | \(w_5\) has multiplicity 6 | Centroid used as an active witness |
|---|---:|---:|---:|---:|---:|
| \(U_1\) | 1,225 | 219,219 | 38,325 | 3,723 | 35,035 |
| \(U_2\) | 1,225 | 219,219 | 38,325 | 3,723 | 35,035 |
| \(U_3\) | 1,274 | 252,000 | 40,880 | 3,360 | 74,480 |
| **Total** | **3,724** | **690,438** | **117,530** | **10,806** | **144,550** |

The equality column counts assignments in which the order-5 and order-15 witnesses are the very same characteristic-zero root. In all remaining assignments they are distinct, so there are exactly three distinct roots among these three witnesses; otherwise there are exactly two. The order-10 witness is always distinct from both because its residue class is different.

A multiplicity-six order-5 witness automatically annihilates the fifth Hasse derivative at that root: if \((X-r)^6\mid f\), then \((X-r)\mid D^{[5]}f\). This accounts for 10,806 of the ordered choices. Orders 10 and 15 are never automatic under the external multiplicity cap of six.

This is a more faithful finite encoding of the p=5 witness information, but it is still only a necessary residue-level enumeration. It does not use higher 5-adic digits, the full remaining witness word, or the independent 17- and 19-adic constraints, and none of the 690,438 choices is claimed to lift.

Run python research/casas-alvero/degree20_p5_labelled_witness_profiles.py --csv /tmp/degree20-p5-labelled-witness-profiles.csv to reproduce the counts and emit one row per profile. A dedicated GitHub Actions workflow runs its regression tests and uploads the CSV artifact.


### Why the five-root filter is valid

The condition MIN_DISTINCT_ROOTS = 5 is justified by a short combination of two structural results, rather than assumed independently. The centroid is a simple root by the p=19 argument in degree20_p19_simple_root.md. Jandhyala's degree-20 theorem bounds every root multiplicity by six. If there were at most four distinct roots, the simple centroid would contribute multiplicity one and the other at most three roots would contribute at most six each, giving degree at most \(1+3\cdot6=19\), impossible for a degree-20 polynomial. Hence at least five distinct roots are necessary.

This filter is conditional on the cited multiplicity theorem and the centroid-simple proposition. It does not assert that every profile in the enumeration lifts to a counterexample.
