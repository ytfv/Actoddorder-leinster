# Degree-20 partial witness-incidence enumeration

**Status:** exact finite bookkeeping for four marked derivative orders. This is a necessary-condition refinement, not an exclusion of degree-20 counterexamples and not a proof of the Casas–Alvero conjecture.

## 1. Inputs

Assume a characteristic-zero Casas–Alvero counterexample of degree 20 exists. This computation combines the following conditional constraints already recorded in this repository:

- The centroid is a simple root and is the common root for derivative order 19, using the p-adic normalisation described in \`degree20_p19_simple_root.md\`.
- The p=5 transfer gives exactly the three quartics U1, U2, U3 in \`degree20_p5_low_multiplicity.md\`.
- The three residue classes have total characteristic-zero multiplicities (5,10,5), (5,5,10), and (10,5,5), respectively.
- Every characteristic-zero root has multiplicity at most six, and there are at least five distinct roots. These last two inputs are external results cited in \`Degree20CombinedConstraints.md\`; this script does not prove them.
- The p=5 gcd calculations constrain the residues of the witnesses for derivative orders 5, 10, and 15. The derivative-order-19 witness is the centroid, in residue class zero.

The residue data used by the script is:

| Reduction | Residues | Class masses | Orders 5 and 15 | Order 10 |
|---|---|---|---|---|
| U1 | 0, 1, 2 | 5, 10, 5 | class 1 | class 0 or 2 |
| U2 | 0, 1, 3 | 5, 5, 10 | class 2 | class 0 or 1 |
| U3 | 0, 1, 4 | 10, 5, 5 | class 0 | class 1 or 2 |

Here class 0 is the residue-zero class containing the simple centroid.

## 2. What is enumerated

For each residue class, the program enumerates every nondecreasing integer partition of its prescribed mass with parts at most six. Each part is the multiplicity of one distinct characteristic-zero root in that residue class.

It retains only profiles for which the residue-zero class contains a part equal to one (the centroid) and the total number of roots is at least five. This reproduces the 1,225, 1,225, and 1,274 profile counts already recorded in \`degree20_p5_multiplicity_profiles.md\`, for 3,724 profiles in total.

For every retained profile, it temporarily indexes the distinct roots within each residue class. It then independently chooses:

- the order-5 witness from its forced residue class;
- the order-10 witness from either of its two permitted residue classes;
- the order-15 witness from the same forced class as order 5; and
- the order-19 witness as the fixed simple centroid.

The order-5, order-10, and order-15 witness choices are ordered by derivative order and are allowed to coincide in characteristic zero. This is essential: equality of residue classes does not identify characteristic-zero roots, and different orders may also genuinely share a witness. The histogram is for these indexed partial assignments; it is not a count of orbits under permutations of equal-multiplicity roots.

## 3. Exact output

The script checks the following histogram. Each entry records the number of partial assignments with the stated number of distinct characteristic-zero witness roots among orders 5, 10, 15, and 19, and the number of p=5 residue classes those roots occupy.

| Distinct marked roots | Residue classes touched | U1 | U2 | U3 | Total |
|---:|---:|---:|---:|---:|---:|
| 2 | 2 | 6,125 | 6,125 | 7,280 | 19,530 |
| 3 | 2 | 43,610 | 43,610 | 100,800 | 188,020 |
| 3 | 3 | 17,500 | 17,500 | 0 | 35,000 |
| 4 | 2 | 69,384 | 69,384 | 143,920 | 282,688 |
| 4 | 3 | 82,600 | 82,600 | 0 | 165,200 |
| **All** |  | **219,219** | **219,219** | **252,000** | **690,438** |

Equivalently, across all three reductions:

- 19,530 partial assignments use exactly two distinct marked roots;
- 223,020 use exactly three;
- 447,888 use exactly four.

The degree-20 four-recycled-root constraint says that a counterexample would need at least four distinct witness roots overall. Consequently, among these partial assignments, the remaining 15 derivative orders (all orders other than 5, 10, 15, and 19) must introduce at least:

| Distinct roots already used by the four marked orders | Minimum additional distinct witness roots required from the other 15 orders |
|---:|---:|
| 2 | 2 |
| 3 | 1 |
| 4 | 0 |

This is a bookkeeping constraint only. It does not say that the remaining 15 witnesses can be chosen independently, nor does it assert that any listed assignment lifts to characteristic zero.

## 4. Reproducibility

Run:

\`\`\`sh
python research/casas-alvero/degree20_witness_incidence.py
\`\`\`

The program uses only the Python standard library. It verifies all three profile counts, each per-reduction incidence histogram, the combined histogram, and the total of 690,438 partial assignments.

## 5. What remains

The next mathematical step is to retain the full witness labels for the other 15 derivative orders and derive the local equations in the p=5, p=17, and p=19 normalisations without identifying roots merely because they have the same residue. This file does not yet encode those equations, eliminate any of the 3,724 profiles, or establish that any partial assignment is realisable.

The external lower bound of four distinct recycled witness roots is from Massri's degree-20 theorem. The p=5 transfer and multiplicity cap are taken from Jandhyala's preprint; the five-distinct-root and coefficient-support reductions are discussed in Marashdeh's preprint. Those inputs must remain clearly distinguished from the conclusions of this finite script.

## References

- A. Massri, [The Casas-Alvero conjecture for three recycled roots in degree 20](https://arxiv.org/abs/1806.09561).
- V. Jandhyala, [Root multiplicities of hypothetical Casas-Alvero counterexamples: degree twenty and the degrees 8p^a](https://hexagonmath.org/2612.04894v1), 20 December 2026.
- M. F. Marashdeh, [A descent-set obstruction for the Casas-Alvero conjecture](https://arxiv.org/abs/2608.14726), 2026.


## 6. Cross-check with the centroid-centred p=19 normalisation

The second p=19 normalisation in [degree20_p19_simple_root.md](degree20_p19_simple_root.md) shows that the centroid is the unique root reducing to 0; every other root reduces to 1. The order-19 witness is therefore in residue class 0, and any other characteristic-zero witness is in residue class 1.

The verifier now also counts how many of orders 5, 10, and 15 use the centroid itself (equivalently, have p=19 residue 0):

| Number of these three orders witnessed at the centroid | U1 | U2 | U3 | Total |
|---:|---:|---:|---:|---:|
| 0 | 184,184 | 184,184 | 177,520 | 545,888 |
| 1 | 35,035 | 35,035 | 67,200 | 137,270 |
| 2 | 0 | 0 | 7,280 | 7,280 |
| 3 | 0 | 0 | 0 | 0 |

In every one of the 690,438 assignments, at least one of orders 5, 10, or 15 is witnessed at a non-centroid root, so the four marked orders touch both p=19 residue classes. For U1 and U2, orders 5 and 15 are forced into a p=5 class different from the centroid class. For U3, order 10 is forced into a nonzero p=5 class. These are cross-checks on witness identity, not further exclusions.

The script checks this distribution and asserts that both p=19 residue classes occur in every partial assignment. The p=5 and p=19 labels are only joined through the characteristic-zero root token; residue labels from the two different normalisations are never equated.


## 7. The order-1 witness must be a non-centroid multiple root

The Casas–Alvero condition at order 1 says that \(f\) and \(f'\) have a common root, so at least one characteristic-zero root has multiplicity at least two. The centroid is simple, hence it cannot be this witness. For a fixed p=5 multiplicity profile, the order-1 witness can therefore be any non-centroid root token whose multiplicity is \(2,\ldots,6\).

Exactly one of the 1,225, 1,225, and 1,274 profiles in U1, U2, and U3, respectively, has all twenty roots simple. Those three profiles are incompatible with the order-1 Casas–Alvero condition. The verifier checks that the remaining counts are:

| Reduction | Profiles with an order-1 multiple-root candidate | Possible order-1 root tokens | Partial assignments for orders 1, 5, 10, 15, 19 |
|---|---:|---:|---:|
| U1 | 1,224 | 5,600 | 885,354 |
| U2 | 1,224 | 5,600 | 885,354 |
| U3 | 1,273 | 5,656 | 1,002,000 |
| **Total** | **3,721** | **16,856** | **2,772,708** |

The partial-assignment count independently chooses the order-1 multiple-root token, the order-5 and order-15 witnesses from their forced p=5 class, and the order-10 witness from either permitted class; order 19 remains fixed at the centroid. Witnesses may coincide. Grouped by the multiplicity of the chosen order-1 witness, the combined counts are:

| Multiplicity of order-1 witness | Partial assignments |
|---:|---:|
| 2 | 1,560,602 |
| 3 | 655,422 |
| 4 | 341,764 |
| 5 | 173,326 |
| 6 | 41,594 |

These are counts of available labels, not solutions of the derivative equations. Apart from removing the three all-simple profiles, they do not eliminate any of the remaining profiles.
