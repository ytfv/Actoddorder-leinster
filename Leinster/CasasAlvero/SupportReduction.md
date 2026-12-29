# Support and witness-root reduction

**Status:** literature-derived reduction; not a new theorem of this project.

## Source

Mohammad F. Marashdeh, [A descent-set obstruction for the Casas–Alvero conjecture](https://arxiv.org/abs/2608.14726), submitted 12 August 2026.

The abstract gives two reductions relevant to our approach:

1. In centred normal form, the common-root condition at derivative order (i) is automatic at the translated root when the coefficient of (x^i) is zero. Thus only indices corresponding to nonzero coefficients impose a nontrivial witness requirement.
2. Prescribing which root witnesses each surviving derivative order yields a unit lower-triangular system. In the one-recycled-root case, the remaining obstruction is MacMahon's determinant, equivalently the number of permutations with a prescribed descent set. Since every subset of ({1,ldots,d-1}) occurs as a descent set, this rules out that case. The paper concludes that a counterexample must use at least three recycled roots; its support analysis also settles two-element supports and gives the necessary condition that a counterexample in centred normal form has at least four nonzero terms.

The precise definitions and hypotheses should be checked against the full paper before using these statements in a proof. This note deliberately treats them as published input, not as independently reproved results.

## Why this matters for the resultant system

Our normal form is
[
P(x)=x^n+sum_{j=1}^{n-2}a_jx^j.
]
Let
[
S(P)={jin{1,ldots,n-2}:a_j
e0}.
]
For (i\notin S(P)), the Hasse derivative (D^{[i]}P) has zero constant term, so (0) is already a common root with (P), and the resultant (R_i) vanishes for this elementary reason. Only (i\in S(P)) require a nonzero common root.

Consequently, the resultant equations split into support strata. On a stratum with support (S), the nontrivial conditions are precisely those indexed by (S). This is a more economical system than treating all (n-2) resultants uniformly.

A necessary support-size restriction of at least three nonzero coefficients (equivalently at least four terms including (x^n)) is especially useful: it removes all coordinate strata of support size one or two from any hypothetical counterexample. It does not by itself settle support size three or larger.

## Concrete next attack

For each support (S\subseteq\{1,\ldots,n-2\}) with (|S|\ge3):

1. Restrict (P) to (x^n+\sum_{j\in S}a_jx^j).
2. For each (i\in S), introduce a witness variable (r_i) and impose
   [
   P(r_i)=0,\qquad D^{[i]}P(r_i)=0.
   ]
   The witness is nonzero on this support stratum.
3. Eliminate the (r_i) or exploit the triangular structure before taking a full resultant/Groebner basis.
4. Search for a support-uniform obstruction, rather than expanding every support separately.
5. For the smallest currently open degree, (n=20), combine support restrictions with the recent multiplicity bounds; do not assume those bounds alone imply the conjecture.

A key caution: the witness (r_i) can depend on (i). Any argument that silently assigns one common witness to several derivative orders needs a separate justification.

## Open gap

We do not yet have a proof that every support stratum with (|S|\ge3) is empty over characteristic zero. The triangular witness assignment and descent-set determinant are a promising structural handle, but the multiple-recycled-root case remains the obstruction.
