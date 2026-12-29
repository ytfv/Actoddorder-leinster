# Casas–Alvero investigation

This directory is an isolated research workspace for the Casas–Alvero conjecture. It does not alter or reinterpret the existing odd-order Leinster-group development in the parent directory.

## Conjecture

Let \(P\in\mathbb C[x]\) be a nonconstant polynomial of degree \(n\). Suppose that for every \(i=1,\ldots,n-1\), the polynomials \(P\) and \(P^{(i)}\) have a common root (the common root may depend on \(i\)). The Casas–Alvero conjecture says that
\[
P(x)=c(x-a)^n
\]
for some \(a,c\in\mathbb C\), with \(c\ne0\).

The unrestricted characteristic-zero conjecture is open. This workspace records verifiable reductions and proof attempts; no claim of a proof is made.

## Normalisation

Work over an algebraically closed field of characteristic zero.

1. Divide by the leading coefficient, so that \(P\) is monic.
2. The condition for \(i=n-1\) says that \(P\) and its \((n-1)\)-st derivative share a root. Since the latter is a nonconstant linear polynomial, translate that common root to \(0\).
3. In this coordinate, \(P(0)=0\) and the coefficient of \(x^{n-1}\) is zero. Thus
   \[
   P(x)=x^n+a_{n-2}x^{n-2}+\cdots+a_2x^2+a_1x.
   \]
4. The desired conclusion is now exactly \(a_1=\cdots=a_{n-2}=0\).

Use Hasse derivatives
\[
D^{[i]}P(x)=\sum_{j=i}^n {j\choose i}a_jx^{j-i},
\]
where \(a_n=1\), \(a_{n-1}=a_0=0\). In characteristic zero, \(P^{(i)}=i!D^{[i]}P\), so the common-root condition is unchanged.

## Resultant formulation

For \(1\le i\le n-2\), define
\[
R_i(a_1,\ldots,a_{n-2})
=\operatorname{Res}_x(P,D^{[i]}P).
\]
Because \(P\) is monic, \(R_i=0\) if and only if \(P\) and \(D^{[i]}P\) have a common root over the algebraic closure. The \(i=n-1\) condition has already been built into the normalisation.

Consequently, the conjecture in degree \(n\) is equivalent to the assertion that the common zero locus of \(R_1,\ldots,R_{n-2}\) in affine \((n-2)\)-space is just the origin. Equivalently, by the Nullstellensatz,
\[
\sqrt{(R_1,\ldots,R_{n-2})}
=(a_1,\ldots,a_{n-2}).
\]
This is a precise algebraic target, not yet a proof. In particular, merely showing that the ideal has height \(n-2\) would suffice: the resultant equations are weighted-homogeneous under the natural scaling, so a nonzero common zero would generate a positive-dimensional scaling orbit. This height claim must itself be established, not assumed.

## Initial research programme

- Verify the normalisation and resultant equivalence symbolically in small degrees.
- Compute and factor the first resultant systems for small \(n\), retaining exact arithmetic.
- Identify structural relations among the \(R_i\), rather than treating them as unrelated equations.
- Compare any proposed height/regular-sequence argument with the known partial resultant-ideal methods; explicitly test every claimed independence or non-containment.
- Keep characteristic-zero arguments separate from reductions modulo primes. A modular obstruction is not automatically a characteristic-zero proof.
- Record every lemma with hypotheses, proof, and a list of dependencies. Failed approaches and counterexamples to intermediate claims belong here too.

## Literature checkpoints

These are starting points for verification, not endorsements of any claimed solution:

- Graf von Bothmer, Labs, Schicho, and van de Woestijne (2007), *The Casas-Alvero conjecture*, Journal of Algebra. Establishes important families, including prime-power degrees and twice prime-power degrees.
- Schaub and Spivakovsky, *A note on the Casas-Alvero Conjecture*, arXiv:2312.08742. Studies a resultant-ideal/height approach.
- Ghosh, *A conditional proof of the Casas-Alvero conjecture*, arXiv:2501.09272 (revised 2026). The result is conditional; it is not an unconditional resolution.
- Marashdeh, *A descent-set obstruction for the Casas-Alvero conjecture*, arXiv:2608.14726 (2026). Develops constraints using centred forms, supports, and descent-set determinants.
- *Root multiplicities of hypothetical Casas-Alvero counterexamples: degree twenty and the degrees 8p^a*, arXiv:2612.04894 (2026). Records recent multiplicity restrictions.

## Research log

Add dated entries below. Distinguish proved statements, computational evidence, conjectural heuristics, and open gaps.

### 2026-12-29 — Workspace created

- Added this isolated directory under `Leinster/`.
- No existing Leinster-group source files were changed.
- Initial algebraic target: prove the resultant ideal above has radical equal to the homogeneous maximal ideal, or find a stronger structural reduction.


## Degree-20 four-root obstruction

A new exact, reproducible calculation rules out the case of a degree-20
Casas–Alvero polynomial with exactly four distinct roots, conditional on the
published multiplicity bound of 6 for every root of a hypothetical
degree-20 counterexample. It checks all five possible multiplicity patterns
and all 320 choices of witness roots for derivative orders 17, 18, and 19.

See [the proof note](degree20_four_root_obstruction.md) and
[the exact SymPy script](degree20_four_root_obstruction.py). Running the script
writes the full univariate-resultant certificate CSV. This is a restricted
computer-assisted result only; cases with five or more distinct roots remain
untreated, so no claim of a degree-20 or general solution is made.
