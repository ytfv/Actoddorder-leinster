# Cross-prime constrained Gröbner exclusion for the six-root degree-20 profile

**Status:** all 24 constrained systems were independently checked over exact rationals in the coordinating pass; the committed script adds a reproducible Actions check. This is conditional on the five-prime residue-transfer and witness-label arguments, not a proof of the unrestricted conjecture.

## Witness-label restrictions

The surviving p=3/p=17 partition pair is the p=3 weight pattern \((2,18)\), with the centroid block \(\{C,A\}\), and the p=17 weight pattern \((3,17)\), with centroid block \(\{C,B\}\). The cross-prime checker intersects the root-label witness sets from p=2, 5, 19, 3 and 17. It also checks the swap of the two multiplicity-five roots.

For the four high Hasse orders used in the six-root Gröbner calculation, the common characteristic-zero witness must therefore have labels

| Hasse order | Allowed original root labels |
|---:|---|
| 18 | \(C\) |
| 17 | \(B,C\) |
| 16 | \(A,B,C\) |
| 15 | \(A,B,C,F\) |

The profile and label convention are
\[
(C,A,B,D,E,F),\qquad (1,1,2,5,5,6),
\]
where \(C\) is the simple centroid root. The two roots \(D,E\) of multiplicity five are exchanged by the p=5 normalization; the four displayed witness sets are unchanged by this exchange.

## Exact algebraic check

Set \(C=0\), scale \(A=1\), and write the remaining roots as \(u,v,w,z\), in multiplicity order \(2,5,5,6\). The centroid equation gives
\[
z=-\frac{1+2u+5v+5w}{6}.
\]
Thus every polynomial in the profile is represented by
\[
f(X)=X(X-1)(X-u)^2(X-v)^5(X-w)^5(X-z)^6.
\]

The witness restrictions leave exactly
\[
1\cdot2\cdot3\cdot4=24
\]
assignments for the four orders \(18,17,16,15\). For each assignment, the verifier constructs the four Hasse evaluation polynomials exactly, clears only nonzero rational denominators and integer contents, and computes a Gröbner basis over \(\mathbb Q[u,v,w]\) using SymPy's exact F5B implementation with graded reverse lexicographic order. Every reduced basis is \(\{1\}\).

A uniform local replay using the same graded reverse lexicographic order checked all 24 ideals and returned {1} in every case. The four-shard Actions job repeats that exact check on pushes to the research branch.\n\nA unit ideal rules out a common complex solution for that witness assignment. Since a Casas–Alvero polynomial would have to realize one of the 24 assignments, the profile is excluded under the stated residue and transfer inputs.

## Scope and reproducibility

Run:
```bash
python3 research/casas-alvero/degree20_six_root_crossprime_groebner.py
```

The main Casas-Alvero Lean certificates workflow runs this check after the cross-prime witness-label sieve. This 24-system check is a compact constrained cross-check; it does not replace the separate 776-system unrestricted-assignment calculation, and neither calculation formalizes the p-adic transfer or the external degree-20 multiplicity bound. Even together with the other current degree-20 reductions, this does not settle the unrestricted Casas–Alvero conjecture in all degrees.
