# At least two interior root labels in every nontrivial CA polynomial

**Status:** arbitrary-degree characteristic-zero geometric consequence of the convex-hull witness lemma and the Newton–Vandermonde obstruction. This is not a proof of the unrestricted conjecture.

## Theorem

Every nontrivial monic characteristic-zero Casas–Alvero polynomial has at least two distinct root labels in the relative interior of the convex hull of its distinct root labels.

## Proof

Let the distinct roots be \(a_1,\ldots,a_r\), with positive multiplicities \(m_i\), and let \(M=\max_i m_i\). Since the polynomial is nontrivial, \(r\ge2\), so \(\delta=n-M\ge1\).

For each \(1\le k\le\delta\), the Casas–Alvero property supplies a root of \(f\) which is also a root of \(f^{(n-k)}\). The derivative order satisfies \(n-k\ge M\).

By the convex-hull witness lemma used in [one_interior_newton_vandermonde_bound.md](one_interior_newton_vandermonde_bound.md), a boundary root of multiplicity at most \(M\) cannot be a common root of \(f\) and a derivative of order at least \(M\). Every root label has multiplicity at most \(M\). Therefore every one of these \(\delta\) derivative orders must have an interior root label as its witness. In particular, there is at least one interior root label.

The one-interior-root Newton–Vandermonde theorem in the cited note rules out exactly one interior root label: if there were exactly one, it would witness all orders \(n-1,\ldots,M\), forcing the first \(r-1\) weighted power sums of the distinct nonzero root offsets to vanish, contrary to the nonzero Vandermonde determinant.

Thus the number of distinct interior root labels is at least two. QED.

## Consequence for the unrestricted attack

The geometric cases are no longer “zero or at least two”: the zero-interior case is already excluded by the same high-derivative convex-hull witness lemma, and the one-interior case is excluded by the Newton–Vandermonde argument. Any hypothetical nontrivial counterexample must have at least two distinct interior root labels.

For each \(1\le k\le\delta\), at least one of those interior labels witnesses \(f^{(n-k)}\). The unresolved problem is to control this moving assignment across all \(k\). The proof above does not bound the number of interior labels or show that one label must recur often enough to recover the one-label Vandermonde contradiction.

No new computational or Lean claim is made. The only imported inputs are the repository's convex-hull witness lemma and the exact arbitrary-degree argument in the cited note.
