# Degree 20: simple-root multiplicity profiles over the three p=5 residue roots

**Status:** exact finite combinatorial reduction of a hypothetical counterexample. This is not an exclusion of the remaining profiles and is not a proof of the degree-20 case.

## 1. Select the order-19 centroid

The p=19 argument in degree20_p19_simple_root.md proves that the unique root of the nineteenth Hasse derivative—the centroid—is a simple root of any hypothetical degree-20 counterexample. We translate this root to \(0\) before applying the p=5 transfer lemma. Thus the selected root in the p=5 transfer has characteristic-zero multiplicity exactly \(1\).

We also use two established external constraints:
- Jandhyala's computer-assisted degree-20 result gives multiplicity at most \(6\) for each root.
- Laterveer and Ounaïes prove that any hypothetical Casas–Alvero counterexample has at least \(5\) distinct roots.

These are external results, not theorems proved by this enumerator.

## 2. The p=5 transfer and its three quartics

Jandhyala's transfer lemma gives
\[
\bar f(X)=U(X^5),
\]
where \(U\in\mathbb F_5[T]\) is monic of degree four, Hasse–Casas–Alvero, and has roots \(0\) and \(1\).

The exact resultant/Gröbner calculation in degree20_p5_low_multiplicity.md gives exactly three possibilities:
\[
\begin{aligned}
U_1(T)&=T(T-1)^2(T-2),\\
U_2(T)&=T(T-1)(T-3)^2,\\
U_3(T)&=T^2(T-1)(T+1).
\end{aligned}
\]

Their roots and multiplicities are:

| Reduction | Residue roots | Multiplicities in \(U\) | Multiplicities in \(\bar f=U(X^5)\) |
|---|---|---|---|
| \(U_1\) | \(0,1,2\) | \(1,2,1\) | \(5,10,5\) |
| \(U_2\) | \(0,1,3\) | \(1,1,2\) | \(5,5,10\) |
| \(U_3\) | \(0,1,4\) | \(2,1,1\) | \(10,5,5\) |

The last column uses \(X^5-r=(X-r)^5\) for \(r\in\mathbb F_5\). Therefore the characteristic-zero root multiplicities, grouped by residue class, must sum to the three cluster masses in the final column.

The selected centroid is in residue class zero and has multiplicity one. Hence the residue-zero partition contains a part equal to \(1\).

## 3. Exact finite partition filter

For each residue class of total mass \(5\) or \(10\), enumerate the nondecreasing integer partitions with all parts in \(\{1,2,3,4,5,6\}\). Every part represents one characteristic-zero root multiplicity in that residue class.

The mass-5 class has 7 allowed partitions and the mass-10 class has 35. For each quartic \(U_j\), retain every triple of class partitions satisfying:
1. the residue-zero partition contains a part \(1\) for the selected centroid;
2. each part is at most \(6\);
3. there are at least \(5\) parts in total.

The resulting numbers of unordered profile types are:

| Reduction | Compatible profiles |
|---|---:|
| \(U_1\) | **1,225** |
| \(U_2\) | **1,225** |
| \(U_3\) | **1,274** |
| **Total** | **3,724** |

Equal-multiplicity roots within each residue class are treated as indistinguishable. These are necessary combinatorial profiles, not known lifts and not excluded cases. The profile filter uses the five-distinct-root lower bound, but it does not yet encode the separate recycled-root constraint: in degree 20, Marashdeh's general lower bound of three together with Massri's exclusion of exactly three forces at least four distinct roots to occur among the derivative witnesses.

## 4. Reduced witness residues

The p=5 Hasse-derivative calculation gives the following possible residue classes for witnesses to original derivative orders \(5,10,15\):

| Reduction | Order 5 | Order 10 | Order 15 |
|---|---|---|---|
| \(U_1\) | \(1\) | \(0\) or \(2\) | \(1\) |
| \(U_2\) | \(3\) | \(0\) or \(1\) | \(3\) |
| \(U_3\) | \(0\) | \(1\) or \(4\) | \(0\) |

In characteristic five,
\[
D^{[5k]}(U(X^5))=(D^{[k]}U)(X^5).
\]
These are residue classes of witnesses, not identifications of characteristic-zero roots. Roots with the same residue may be distinct.

## 5. Reproducibility

Run:
~~~sh
python research/casas-alvero/degree20_p5_multiplicity_profiles.py
~~~

The script checks the partition counts, cluster sums, multiplicity cap, selected simple root, and lower bound of five distinct roots using only the Python standard library.

## 6. Exact scope and next gap

The profile sieve does not yet encode the complete labelled witness assignment or derive the local equations for the simple-centroid branch. Jandhyala's detailed degree-20 witness tables in Sections 5–9 are for a selected root of multiplicity at least seven, so they cannot be applied verbatim to the centroid branch with multiplicity one.

A genuine continuation must derive the witness equations for the simple-centroid normalisation, preserve all derivative-order labels, enforce that at least four distinct polynomial roots occur among the 19 derivative witnesses, and avoid identifying distinct roots merely because their reductions agree.

## References

- V. Jandhyala, *Root multiplicities of hypothetical Casas–Alvero counterexamples: degree twenty and the degrees \(8p^a\)*, December 2026.
- D. Laterveer and A. Ounaïes, *Constraints on hypothetical counterexamples to the Casas–Alvero conjecture*, for the five-distinct-root lower bound.
- M. F. Marashdeh, *A descent-set obstruction for the Casas–Alvero conjecture*, for the general lower bound on recycled roots and support restrictions.
- C. Massri, *The Casas-Alvero conjecture for three recycled roots in degree 20*, arXiv:1806.09561, excluding the three-recycled-root case in degree 20.
