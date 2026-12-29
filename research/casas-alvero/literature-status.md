# Casas–Alvero research status

**Checked:** 29 December 2026.

The unrestricted characteristic-zero Casas–Alvero conjecture is still listed as open in the current Formal Conjectures catalogue. Degree 20 is described as the smallest unresolved degree in the recent degree-20 work.

## Important recent papers and their scope

- **Soham Ghosh, arXiv:2501.09272.** The original arXiv record still carries the title and abstract of the initial unconditional-looking version, but the current paper text is titled *A conditional proof of the Casas-Alvero conjecture* and is dated November 2026. Its Theorem A proves the conjecture assuming Hypothesis L, a uniform local Łojasiewicz estimate. Hypothesis L is stated separately as an assumption; Theorem A does not establish it. It should therefore not be cited as an unconditional resolution.
- **Vamshi Jandhyala, arXiv/Hexagon 2612.04894v1, 20 December 2026.** The degree-20 result bounds every root multiplicity of a hypothetical counterexample by six, using reductions at 2, 5, 17, and 19 and a finite computer-assisted case analysis. The paper reports two independent implementations and mutation tests. It does not claim to settle the degree-20 case or the conjecture, and the paper says its results are not formalized in a proof assistant.
- **Mohammad F. Marashdeh, arXiv:2608.14726, August 2026.** The support stratification shows that a counterexample in centred normal form must have at least three nonzero lower coefficients (four terms including the leading term), and handles support of size two.
- **Cesar Massri, arXiv:1806.09561.** In degree 20, a counterexample cannot have exactly three recycled roots. This gives the lower bound of four distinct recycled witness roots used in the degree-20 reductions.

## Project status

This branch adds an exact support-three exclusion, a p=5/p=19 common-coordinate reduction, and a finite marked-witness incidence verifier. These are partial advances toward degree 20. Support sizes four and above remain open in this project. None of these additions resolves degree 20 or the unrestricted conjecture.

## Sources

- [Ghosh, current arXiv paper text](https://arxiv.org/abs/2501.09272)
- [Jandhyala, degree-20 preprint](https://hexagonmath.org/2612.04894v1)
- [Jandhyala, code and data page](https://vamshij.com/research/casas-alvero-degree-twenty/)
- [Marashdeh, support reduction](https://arxiv.org/abs/2608.14726)
- [Massri, three recycled roots in degree 20](https://arxiv.org/abs/1806.09561)
- [Formal Conjectures: Casas–Alvero](https://google-deepmind.github.io/formal-conjectures/src/FormalConjectures/Paper/CasasAlvero/)
