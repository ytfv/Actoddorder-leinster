# Six-root degree-20: cross-prime reduction to 24 exact witness ideals

**Status:** local exact calculation passes all 24 reduced systems; the new four-shard GitHub Actions replay is the acceptance check. This is a conditional exclusion of one six-root multiplicity profile, not an unconditional degree-20 proof.

## 1. Profile and normalization

The profile is
\[
(1,1,2,5,5,6).
\]
Write its labelled roots as \(C,A,B,D,E,F\), in that order, with \(C\) the simple centroid root. Translate \(C\) to zero and scale \(A\) to one. The coordinates are
\[
(C,A,B,D,E,F)=(0,1,u,v,w,z),
\qquad
z=-\frac{1+2u+5v+5w}{6}.
\]
The polynomial is therefore
\[
f(X)=X(X-1)(X-u)^2(X-v)^5(X-w)^5(X-z)^6.
\]

## 2. Cross-prime witness intersections

The exact residue-label checker \`degree20_six_root_crossprime_witness_sieve.py\` computes the common-root labels of all Hasse orders \(1,\ldots,19\) in the \(p=2,5,19,3,17\) reductions. It checks the four possible combinations of the two \(p=3\) and two \(p=17\) centroid-compatible block patterns. Three combinations have an empty witness-label intersection (at order 18 or at orders 10 and 18).

For the unique compatible pair of block patterns, the intersection table is:

| Hasse order | Possible original root labels |
|---:|:---|
| 18 | \(C\) |
| 17 | \(B,C\) |
| 16 | \(A,B,C\) |
| 15 | \(A,B,C,F\) |

Thus only \(1\cdot2\cdot3\cdot4=24\) labelled assignments remain for the four necessary Hasse conditions. This step is not a heuristic: the script computes each reduced Hasse derivative at each residue-block root exactly in its finite field and intersects the resulting original-label sets.

## 3. Characteristic-zero ideals

For each remaining assignment \((i_{18},i_{17},i_{16},i_{15})\), form
\[
I=(f^{[18]}(\alpha_{i_{18}}),
   f^{[17]}(\alpha_{i_{17}}),
   f^{[16]}(\alpha_{i_{16}}),
   f^{[15]}(\alpha_{i_{15}}))
   \subseteq \mathbb Q[u,v,w].
\]
The Hasse evaluations are built from the exact coefficient formula, with rational denominators cleared and integer content removed. The checker computes a reduced Gröbner basis using SymPy's exact F5B implementation over \(\mathbb Q\), with graded reverse lexicographic order. A basis equal to \(\{1\}\) certifies that the fixed witness assignment has no common zero over \(\overline{\mathbb Q}\), hence none over \(\mathbb C\).

The development run checked all 24 systems: 22 returned \(\{1\}\) in graded lexicographic order, and the two systems which exceeded the local execution window returned \(\{1\}\) in graded reverse lexicographic order. The dedicated CI workflow reruns all 24 uniformly in graded reverse lexicographic order, in four deterministic shards. Do not mark the repository certificate accepted until every shard for the same commit passes.

Reproduce locally with:

\`\`\`bash
python -m pip install "sympy==1.14.0"
python research/casas-alvero/degree20_six_root_crossprime_groebner.py
\`\`\`

For the same partition used by CI, add \`--shard 0 --shards 4\` (or shard 1, 2, or 3).

## 4. Dependencies and scope

The argument from a characteristic-zero six-root polynomial to the listed residue-block configurations uses the p-adic integral-model transfer and the upstream root-multiplicity-six input recorded in \`degree20_six_root_crossprime_witness_sieve.md\` and \`degree20_six_root_groebner_exclusion.md\`. The repository's literature audit explicitly marks the December 2026 Jandhyala multiplicity-six preprint as AI-generated and not independently verified. Those inputs must be audited before treating this as an unconditional exclusion.

This calculation addresses only the profile \((1,1,2,5,5,6)\). It does not exclude all six-root profiles without those upstream reductions, does not treat seven-or-more-root cases, and does not solve degree 20 or the unrestricted Casas–Alvero conjecture. No Lean theorem is added here.
