# Local lifting obstruction: ramification-safe certificate

Let F_1,...,F_s be the integer polynomials of a normalized witness chart. Let b be a common zero over a finite residue field of characteristic p. Work over the ring of integers O of the unramified extension with that residue field. Choose lifts B of b.

Suppose some d equations (where d is the number of variables) have invertible d-by-d Jacobian at b. Multivariate Hensel gives a unique solution A in O reducing to b for these d equations. This uniqueness also holds in every finite ramified extension of O: if A and C are two solutions reducing to b, subtract their equations. The resulting matrix multiplying C-A reduces to the invertible Jacobian, so C=A.

Consequently if any remaining equation is nonzero at A modulo p^h, for any finite h, no characteristic-zero solution of the full system can reduce to b, even with arbitrarily ramified coordinates.

An explicit first test: solve J t = -F(B)/p modulo p for the chosen d equations. For each remaining equation check F_i(B)/p + grad F_i(B)*t modulo p. A nonzero value excludes the residue branch. Higher precision tests iterate the same correction.

This argument requires a full-column-rank Jacobian. Singular branches cannot be excluded by failure of ordinary mod-p^2 lifting: x^2-p=0 is a counterexample, since it has a ramified root. Thus rank-deficient branches require a different certificate (e.g. local ideal saturation or valuation analysis).

For the CA problem apply this to the homogeneous witness equations after choosing a unit coordinate and normalizing it to 1. The criterion is rigorous for each chart and each smooth isolated residue branch; it is not a proof that all CA branches have the required rank. In particular the Frobenius block reductions can be highly singular. No novelty or Lean verification is claimed.
