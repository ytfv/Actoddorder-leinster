# Degree-20 frontier audit: coefficient support versus root multiplicity

**Status:** scope correction for the degree-20 Casas–Alvero investigation, 29 December 2026. This is an audit of what is established, what is imported from the literature, and what remains open; it is not a new exclusion theorem.

## 1. Two different parameters

In the centred form
[
f(X)=X^{20}+sum_{min S}a_mX^{20-m},
]
the support size `|S|` counts nonzero nonleading coefficients. A root multiplicity `M` is the multiplicity of one particular root of `f`. These are independent stratifications and must not be conflated.

**Correction to the earlier version of this note:** the statement that the existing exact support work excludes `|S| ≤ 5` was not supported by the cited files and is withdrawn. The earlier [Degree20SupportExperiments.md](../../Leinster/CasasAlvero/Degree20SupportExperiments.md) recorded six individual degree-20 support-triple computations, not an exhaustive exclusion of all support sizes three, four, or five. A finite list of successful sample ideals cannot be extrapolated to all supports of those sizes.

## 2. Current coefficient-support status

- Support sizes one and two are excluded by the published support reductions cited in [SupportReduction.md](../../Leinster/CasasAlvero/SupportReduction.md).
- The open [PR #66](https://github.com/ytfv/Actoddorder-leinster/pull/66) contains a proposed exhaustive exclusion of **all 816 support triples** in degree 20. Its two-nonzero-witness part uses exact rational-polynomial gcd calculations; its three-nonzero-witness part uses finite-field quotient-algebra certificates. The PR's own statement correctly limits the conclusion to support size three.
- The same PR also adds an exact modular scan of **all 21,420 support-size-four assignments with exactly two distinct nonzero witnesses**: 3,060 supports, seven onto assignments each, no uncertified case, largest prime 37. The per-case polynomial and prime certificates are exported by the companion script.
- Support size four with three or four distinct nonzero witnesses remains open, as do support sizes five through eighteen.

The PR #66 computations are a finite degree-20 result, not an all-degree result. Until its latest CI run and review are complete, describe them as a proposed result on the PR branch rather than as a merged, repository-wide theorem.

## 3. What the December 2026 multiplicity theorem gives

Jandhyala, *Root multiplicities of hypothetical Casas–Alvero counterexamples: degree twenty and the degrees (8p^a)*, arXiv:2612.04894v1 (December 2026), proves that every root of a hypothetical degree-20 counterexample has multiplicity at most six. The degree-20 part is computer-assisted and uses reductions at the primes 2, 5, 17, and 19.

Thus no root of a hypothetical degree-20 counterexample can have multiplicity seven or more. The possible maximum multiplicities still include (2,3,4,5,6); the theorem does not show that a root of multiplicity six must exist. Excluding the (M=6) case alone would therefore not settle degree 20.

## 4. Relationship to the p=5 branches

The p=5 transfer and quartic calculation are a separate stratification by the multiplicity of a selected root and by its residue class. The current low-multiplicity branch records three possible quartics and enumerates necessary marked multiplicity profiles for a selected root of multiplicity at most five. Those profile counts are necessary-condition filters only: they do not prove that a profile lifts to characteristic zero or exclude the surviving profiles.

The p=5 calculation must retain all three quartic branches. The branch (U=T^2(T-1)(T+1)) is not a substitute for the (U=T(T-1)^2(T-2)) and (U=T(T-1)(T-3)^2) cases when the selected root has multiplicity at most five.

## 5. Required coverage matrix

| Stratification | Established / proposed exclusions | Still required |
|---|---|---|
| Coefficient support (|S|) | Sizes 1 and 2: published reductions. Size 3: proposed exhaustive degree-20 calculation in PR #66. | Sizes 4 through 18 in degree 20; all remaining supports in other degrees. |
| Maximum root multiplicity (M) | (Mge7): excluded by Jandhyala's degree-20 theorem. | (M=2,3,4,5,6), unless a separate argument covers their union. |
| p=5 selected-root branch | Three residue quartics classified; the (Mle5) branch has a finite necessary-profile enumeration. | Exclude the surviving marked profiles or prove they cannot lift, retaining witness labels and the p=17 and p=19 constraints. |

These rows overlap. Any combined proof must show that every remaining intersection is covered; one row cannot be used as a substitute for the other.

## 6. Immediate mathematical target

For degree 20, after the proposed support-size-three and support-size-four/two-witness exclusions in PR #66, the immediate coefficient-support target is support size four with three or four distinct nonzero witnesses, followed by support sizes five through eighteen. In parallel, the p=5 (Mle5) profiles and the (M=6) branch require separate treatment unless a single argument covers them together.

Use the p-adic transfer only after checking its hypotheses for the selected root and valuation. A residue solution is a necessary condition, not a characteristic-zero example; a modular survivor is not evidence that a characteristic-zero counterexample exists. All finite enumerations should retain exact arithmetic, explicit coverage counts, and reproducible certificate output.

## References

- M. F. Marashdeh, [*A descent-set obstruction for the Casas–Alvero conjecture*](https://arxiv.org/abs/2608.14726), 2026.
- V. Jandhyala, [*Root multiplicities of hypothetical Casas–Alvero counterexamples: degree twenty and the degrees (8p^a)*](https://arxiv.org/abs/2612.04894), December 2026.
- [PR #66: Eliminate degree-20 Casas–Alvero supports of size three](https://github.com/ytfv/Actoddorder-leinster/pull/66), finite computation and formal research note in review.


## Additional witness-pattern exclusion

The repository also contains a separate written exclusion for three consecutive witness blocks when the middle block has length one or two, for arbitrary outer block lengths. Its auxiliary real inequalities are in `Leinster/CasasAlvero/ThreeBlockAuxiliary.lean`; the precise theorem statement and the portions not formalised are recorded in [attack-05-three-block-exclusion.md](../../research/casas-alvero/attack-05-three-block-exclusion.md). This restriction does not cover arbitrary witness assignments and does not close the degree-20 support-size-four frontier.
