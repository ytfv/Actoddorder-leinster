# Three consecutive witness blocks: scope and proof audit

**Status:** a written characteristic-zero exclusion for one structured family of derivative-witness assignments, with auxiliary inequalities now placed in a dedicated Lean build target. The full polynomial argument is not yet formalised in Lean, and this result does not prove the general Casas-Alvero conjecture.

Source note: [Magicalliuning, “Three consecutive witness blocks for Casas-Alvero polynomials”](https://gist.github.com/Magicalliuning/aec207f6fcae1458193e9125d0472d7b/783eb9b55aa8c3b61b0fb76485c4036ac139c42c), dated 12 December 2026.

## 1. Exact statement of the restricted theorem

Let m >= 2, v in {1,2}, w >= 1, and n = m+v+w. Let P be monic of degree n over a characteristic-zero field. Suppose there are roots c,a,b of P, possibly equal, such that the common-root witnesses for the derivatives have this block pattern:

| Derivative orders | Common root of P and the derivative |
|---|---|
| 1,...,m-1 | c |
| m,...,m+v-1 | a |
| m+v,...,n-1 | b |

Then the claimed conclusion is

    P(X) = (X-c)^n.

The outer block lengths m-1 and w are unrestricted apart from the stated lower bounds. The theorem only treats a three-block word with a middle block of length one or two. It does not treat arbitrary witness words on three labels, words that return to an earlier witness, or a middle block of length at least three.

## 2. Proof architecture in the written argument

The source note reduces the problem by repeated integration. Put N = v+w and normalize the m-th derivative to a monic polynomial Q of degree N. Since the first block says that P vanishes to order at least m at c, repeated integration expresses P as a weighted integral of Q.

If a=b, the Taylor constraints force Q=(X-b)^N, and the endpoint condition forces c=b.

Otherwise an affine change of variable normalizes b=0, a=1, and c=z. The top block and middle block determine Q explicitly:

- for v=1, Q(y)=y^N-1;
- for v=2, Q(y)=y^N-Ny+N-1.

The endpoint conditions become two integral equations. The source converts them into algebraic equations using a finite binomial sum.

For v=1, the equations force |z|>1 and a polynomial with positive nondecreasing coefficients to vanish at z, which is impossible by a leading-term domination argument.

For v=2, the written proof first excludes real z. For nonreal z, it sets u=1/z, so |u|<1, and derives two algebraic identities. It then treats the remaining cases:

- m=2: elimination gives a real quadratic with positive discriminant, contradicting nonreality of u;
- N=3: a direct factorization of the endpoint integral forces z to be real;
- m>=3 and N>=4: a binomial sequence is shown to be convex and decreasing. Radial damping preserves the needed convexity, and a positive triangularly weighted sine sum makes the imaginary part have a strict sign, contradicting the endpoint identity.

These are the main mathematical ingredients claimed in the source note. Each endpoint identity, sign assertion, and normalization step still needs to be checked in a full proof review; this file is a scope record, not a substitute for that audit.

## 3. What is formalised in this repository

Leinster/CasasAlvero/ThreeBlockAuxiliary.lean contains Lean statements and proofs for auxiliary real/algebraic ingredients:

- discrete summation by parts for the second forward difference;
- a closed form for the triangular sine sum;
- a strict sine bound and positivity of the triangular sine sum;
- positivity of a sine sum against a convex nonnegative weight sequence;
- preservation of convexity under radial damping;
- the parameter inequality used in the binomial convexity estimate;
- the algebraic elimination used in the m=2 branch.

This module does **not** formalise the repeated-integration representation, the derivation of the endpoint equations, the construction of Q, the full case split, or the conclusion P=(X-c)^n. The independent endpoint-polynomial regression fixtures mentioned by the source gist are also not yet included in this repository.

The module is now intended to be compiled by the isolated Lake library target CasasAlvero; see the CI changes in this branch. A successful build will certify these auxiliary Lean declarations, not the entire written theorem.

## 4. Mathematical boundary

Even if the restricted three-block theorem is completely correct, the Casas-Alvero conjecture assigns a common-root witness separately to every derivative order. A general assignment need not consist of three consecutive blocks. It may use more labels, return to a label after another label intervenes, or have a middle run of length three or more. The source note explicitly leaves these patterns open.

Thus this result is a useful exclusion rule for one family of witness assignments, not a proof of all degrees and not a resolution of the unrestricted conjecture.
