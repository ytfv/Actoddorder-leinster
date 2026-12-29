# Attack 14 — witness-case-dependent primes in the six-root descent

## 1. Refining the prime quantifier

The whole-profile runner in Attack 12 searches for a prime
\\[
\\exists p_m>15\\;\\forall\\text{ charts }C\\;\\forall\\text{ valid witness assignments }J,
\\qquad I_{C,J}\\otimes\\mathbb F_{p_m}=(1).
\\]
This is a strong sufficient condition. It is not the weakest condition justified by the p-adic argument.

A hypothetical Casas--Alvero polynomial fixes a unique centroid root: the order-19 Hasse derivative is linear and its zero must be a root of the polynomial. It also supplies at least one witness root for each of the four orders 18, 17, 16 and 15. Choose one witness for each order before choosing an auxiliary prime. These are finite discrete choices.

After fixing the centroid root and the unordered multiplicity profile, label the other five roots temporarily. A witness assignment is
\\[
J=(j_{18},j_{17},j_{16},j_{15})\\in\\{0,1,2,3,4,5\\}^4.
\\]
Assignments related by a permutation of equal-multiplicity non-centroid roots represent the same case. Let A be one orbit under this finite permutation group.

For a fixed case A, the prime may depend on A. The required condition is:
\\[
\\forall A\\;\\exists p_{m,A}>15\\;
\\forall r\\;\\forall J'\\in\\operatorname{Charts}(A,r),
\\qquad I_{r,J'}\\otimes\\mathbb F_{p_{m,A}}=(1).
\\]
Here r ranges over the possible valuation-minimal non-centroid roots, and Charts(A,r) is the set of normalized chart witness assignments induced by all members of A after choosing r and quotienting only by the residual equal-multiplicity permutations among the other four roots.

The same prime is required across every chart assignment in this fixed case because the minimum-valuation root is selected only after that prime is fixed. But there is no reason to require the prime to be the same for two different witness-assignment cases. A proof by cases permits p_{m,A} to vary with A.

Thus:
- one prime per whole multiplicity profile is sufficient, but stronger than necessary;
- one prime per centroid/witness-assignment orbit, common across all induced minimum-root charts, is sufficient;
- one prime per individual chart or chart-assignment is not enough to justify the valuation choice.

## 2. Why the case-dependent choice is legitimate

Assume a counterexample exists, and fix its centroid root and one witness root for each of the four Hasse orders. This fixes one case A. The prime p_{m,A} supplied by the finite computation depends only on the profile and this discrete case, not on the unknown root coordinates.

For completeness, the passage to a number field can be made after fixing the case. Translate the centroid to zero and scale any fixed non-centroid root to one. The root-difference equations, centroid relation, and witness conditions form a polynomial system over Q. The assumed complex configuration is a point of this system, so its ideal is proper. By the weak Nullstellensatz it has a point over Qbar, preserving the fixed labels and witness assignment. The auxiliary algebraic point need not retain pairwise distinct roots: the later unit-ideal obstruction does not require distinctness, and the fixed root at one remains nonzero.

Let K be a number field containing the coordinates of this algebraic point. Choose a place above p_{m,A}. Among the five non-centroid root coordinates, choose one of minimum valuation and divide all coordinates by it. This root becomes one; all other coordinates become integral. The centroid equation and the four Hasse root-difference equations are homogeneous, so they remain valid. The new minimum-root choice gives one of the charts in Charts(A,r), with the witness assignment transported from the original member of A.

Reduction modulo the chosen place therefore gives a common zero of one of the chart ideals over an algebraic extension of F_{p_{m,A}}. This contradicts that ideal being the unit ideal over F_{p_{m,A}}. The bound p>15 ensures all multiplicity denominators used in eliminating a root from the weighted-centroid relation are units.

This justifies the refined quantifier. The proof still depends on the exact correctness of the chart equations, the complete orbit grouping, and the algebraic-number-field transfer.

## 3. Exact orbit grouping

The new implementation, degree20_six_root_assignmentwise_prime.py, starts before the valuation-minimal root is distinguished:

1. Fix the centroid multiplicity and sort the five remaining multiplicities.
2. Enumerate all four-witness assignments and quotient by equal-multiplicity permutations among those five roots.
3. For each possible multiplicity of the valuation-minimal root, transport every raw member of the original witness orbit into that normalized chart.
4. Quotient the chart assignments by the residual equal-multiplicity permutations among the four unmarked roots.
5. Verify that these induced groups are disjoint and exhaust the chart systems enumerated by the original runner.

The regression suite checks all 90 unordered six-part profiles. The valid chart/witness systems partition into disjoint case groups, covering exactly 745,427 systems. It also checks the positive control (10,2,2,2,2,2): 203 witness cases cover its 673 chart systems, and the common prime 19 certifies every case.

## 4. Scope and next experiment

This is a quantifier and indexing improvement, not a new exclusion theorem on its own. The next experiment is to run the assignment-wise prime search over all 90 profiles and compare it with the whole-profile search. A profile is excluded only if every one of its witness cases obtains a prime common across that case's entire induced chart family.

The Gröbner computations remain computer-assisted. They are not Lean-checked Buchberger certificates, and the number-field/valuation transfer still deserves specialist review. Seven-or-more-root cases are not addressed.
