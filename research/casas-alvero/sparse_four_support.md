# Degree-20 four-index support exclusion

**Result of this research:** Every nontrivial degree-20 centered Casas–Alvero polynomial must have at least five nonleading nonzero coefficients (at least six terms). This is a finite subclass exclusion, not the full degree-20 conjecture. Novelty is not certified.

Use the coefficient recurrence and valuation normalization established in RESEARCH.md. A stronger binomial-support pruning follows: for every prime \(p\), \(a_m\) reduces to zero if \(\binom{20}{m}\equiv0\pmod p\). Induct in \(m\): each earlier coefficient either vanishes by induction, or \(\binom{20}{i}\) is a unit, in which case the integer identity
\[
\binom{20}{i}\binom{20-i}{m-i}=\binom{20}{m}\binom mi
\]
forces its recurrence multiplier to vanish. The reduced polynomial remains nontrivial, so at least one coefficient survives.

Suppose \(S\subseteq\{2,\ldots,19\}\) has cardinality four. For \(p=2\), Lucas pruning means \(S\) contains 4 or 16. For \(p=19\), it contains 19. For \(p=17\), it must meet \(\{2,3,17,18\}\), because if only 19 survives the reduced binomial is impossible (\(\binom{20}{19}\not\equiv1\pmod{17}\)). For \(p=5\), the only surviving indices are among 5, 10, 15; a singleton 5 or 15 is impossible, so \(S\) contains 10 or both 5 and 15. These necessary requirements leave eight supports by exact enumeration.

For a reduced support \(\{a,b\}\), write \(A=\binom{20}{a}\), \(B=\binom{20}{b}\), \(K=\binom ba\) in the residue field. Normalize the first nonzero witness to 1. The normalized coefficient at \(b\) is \(v=(A-1)/B\), since the parent polynomial vanishes at 1. If \(y\) is the witness at \(b\), put \(t=y^{b-a}\) and \(u=y^b\). The derivative and parent equations imply
\[
(K-A)t=v-A+1,\qquad u=At-A+1.
\]
Actual two-index support requires \(v\ne0\), \(t,u\ne0\). When \(K-A\) is nonzero, compute \(t,u\); it is necessary that \(t^{b/g}=u^{(b-a)/g}\) for \(g=\gcd(b,b-a)\). When the coefficient \(K-A\) is zero, the checker conservatively accepts only if the right side is also zero. Applying these tests at \(p=17\) leaves exactly
\[
\{3,4,10,19\},\quad\{3,10,16,19\},\quad\{4,10,17,19\},\quad\{10,16,17,19\}.
\]

At \(p=13\), 10 vanishes in each support. Thus the residual support must be a nonempty subset of, respectively, \(\{3,4,19\},\{3,16,19\},\{4,17,19\},\{16,17,19\}\). Singletons and pairs all fail the above exact conditions.

For each possible triple, use the polynomial equations \(X,Q,F_y\) established in sparse_three_support.md directly over the algebraic closure of \(\mathbb F_{13}\). There is no need to demonstrate integrality here because the reduction has already been justified. Compute the squarefree radical of \(F_y\), taking a polynomial \(13\)-th root recursively whenever its derivative is zero. The same Euclidean gcd/splitting verifier rejects all four triples. Removing the factor \(y\) is safe because the witness for a coefficient in actual support is nonzero. The checker returns success on all four cases.

The self-contained program [sparse_four_support.js](sparse_four_support.js) independently returned all eight initial supports, the four survivors after reduction at 17, and four successful exclusions at 13. Run it with Node.js. All arithmetic is integer or exact finite-field arithmetic. No claim of full degree-20 resolution follows.
