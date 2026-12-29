# Degree-20 frontier audit: coefficient support and root multiplicity

**Status: corrected scope audit.** This note separates two independent restrictions and records exactly what the current repository has, and has not, excluded. It is not a degree-20 proof.

## 1. Coefficient-support restriction

After the standard centred normalisation, write

    f(X) = X^20 + sum_{j=1}^{18} a_j X^j,
    S = {j in {1,...,18} : a_j != 0}.

The literature-derived support reduction in SupportReduction.md rules out support sizes one and two. Thus a hypothetical degree-20 counterexample must have |S| >= 3. It does **not** rule out support sizes three, four, or five.

The present support-size-three experiment has

    binomial(18,3) = 816

possible supports. Degree20SupportExperiments.md records six individual supports for which the exact SymPy Groebner computation reported the unit ideal:

- {1,2,3}
- {1,5,10}
- {4,9,15}
- {1,2,4}
- {1,3,5}
- {2,3,4}

The computation for {8,12,18} timed out and is not an exclusion. Consequently, 809 of the 816 supports have not been run in the recorded batch, and one additional support remains unresolved after a timeout. No support of size four or larger has been covered by a complete support-by-support classification in the current log.

**Correction to earlier wording:** the statement that the existing exact support work excludes |S| <= 5, or that support size six is the first remaining case, is unsupported and false as a description of the current files. The verified literature reduction only gives |S| >= 3; the repository has six reported support-three computations, not an exclusion of all support-three strata.

The six reported unit-ideal outcomes should be rerun from support_stratum.py and recorded with reproducible output (ideally explicit Groebner or ideal-membership certificates) before being treated as a durable proof package. A timeout is neither a positive solution nor a negative result. Even a non-unit ideal needs further analysis to determine whether it has a point on the coefficient torus satisfying the original equations.

## 2. Root-multiplicity restriction

The December 2026 preprint by Vamshi Jandhyala, *Root multiplicities of hypothetical Casas-Alvero counterexamples: degree twenty and the degrees 8p^a*, gives a computer-assisted upper bound of six on every root multiplicity of a hypothetical degree-20 counterexample. The paper uses reductions at several primes and two independent implementations. This is published/preprint input, not a theorem formalised in this repository.

The classical lower bound recalled in the Marashdeh support paper is that a counterexample has at least five distinct roots. Thus a degree-20 counterexample would have a multiplicity partition of 20 with at least five parts, each part at most six. Since the order-one derivative condition forces a repeated root, the maximum root multiplicity lies between two and six.

Keep this parameter distinct from coefficient-support size. A bound on the multiplicity of each root does not imply a bound on the number of nonzero coefficients in the centred form, and a support calculation does not by itself eliminate a multiplicity partition.

There is also a separate recycled-root restriction: the Marashdeh reduction rules out a counterexample using only one or two recycled roots, so at least three distinct roots must occur as derivative witnesses. This witness count must not be conflated with the total number of distinct roots or with the number of parts in the root-multiplicity partition.

## 3. What a degree-20 proof still has to cover

A proof must cover every intersection of the remaining strata, not just one convenient slice:

- coefficient supports of sizes 3 through 18;
- root-multiplicity profiles with at least five parts and all parts at most six (with at least one repeated root);
- derivative-witness assignments using at least three recycled roots, including repeated and non-injective assignments.

The support and multiplicity restrictions may interact, but the project must prove the interaction it uses. In particular, it is not valid to eliminate the maximum-multiplicity-six case and infer degree 20 unless the cases with maximum multiplicity two through five are also covered.

## 4. Immediate reproducible targets

1. Complete the 816-case support-three classification, with exact per-support status and independently checkable certificates for every claimed unit-ideal case.
2. Extend the computation to support sizes four and above, or find a structural theorem that handles them uniformly.
3. Build exact witness-assignment systems that retain the root-multiplicity equations and the three-recycled-root constraint. Do not assume witnesses are distinct unless a separate argument proves it.
4. Check every local-to-global or modular lifting step: a residue-field classification is only a necessary condition unless the relevant characteristic-zero lifting argument is proved.

Relevant repository files:
- SupportReduction.md — literature-derived support and recycled-root constraints.
- Degree20SupportExperiments.md — the six reported support-three unit-ideal calculations and one timeout.
- Degree20CombinedConstraints.md — an initial proposal for combining root and coefficient constraints.
- degree20_p5_low_multiplicity.py — exact classification of the degree-four Hasse-CA reductions in characteristic five.

None of these items establishes degree 20, let alone the unrestricted conjecture.
