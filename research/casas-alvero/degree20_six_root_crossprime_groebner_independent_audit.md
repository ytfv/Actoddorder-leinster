# Independent direct-normalization audit of the final six-root profile

**Independent check:** the profile \\(1,1,2,5,5,6\\) is excluded by 24 exact rational witness systems, conditional on the upstream residue-profile reductions and the characteristic-zero-to-p-adic transfer. The direct-normalization Gröbner computation is separate from the compact homogeneous-ideal certificate in `degree20_six_root_crossprime_groebner_exclusion.py`. Its residue-label table is now recomputed by a second implementation using Taylor-shift Horner evaluation, without importing the primary binomial-form sieve; regression tests compare both implementations. It is not a proof of the unrestricted Casas–Alvero conjecture.

## Cross-prime witness restrictions

Label the characteristic-zero roots \(C,A,B,D,E,F\), with multiplicities \(1,1,2,5,5,6\). The simple root \(C\) is the centroid root. The p=2,5,19,3,17 residue models are those specified in [degree20_six_root_crossprime_witness_sieve.md](degree20_six_root_crossprime_witness_sieve.md).

A common root of a Hasse derivative has one fixed original root label. Under each of the five embeddings of the same algebraic root configuration into the relevant algebraic closures, that labelled root reduces into one of the residue blocks where the corresponding Hasse derivative vanishes. Intersecting the five block-label sets gives, in the sole compatible p=3 / p=17 configuration,

| Hasse order | Possible original root labels |
|---:|:---|
| 18 | C |
| 17 | B, C |
| 16 | A, B, C |
| 15 | A, B, C, F |

The raw p=3 centroid census has an additional (11,9) pattern, excluded at Hasse order 11; the raw p=17 census has an additional (1,1,18) pattern, which retains the centroid label C as an order-19 witness but has no order-18 witness. Among the two remaining p=3 and two remaining p=17 patterns, three of the four combinations have an empty common label set (at order 18, or at orders 10 and 18). The script recomputes these finite-field intersections rather than taking the table as an unchecked input.

The order-15 set is **A, B, C, F**; omitting F would incorrectly discard a possible witness. The correct Cartesian product therefore has \(1\cdot2\cdot3\cdot4=24\) assignments.

## Exact characteristic-zero witness systems

Normalize \(C=0\) and \(A=1\). Write the remaining roots as \(B=u,D=v,E=w,F=z\). The centroid equation is

\[
1+2u+5v+5w+6z=0,
\qquad
z=-\frac{1+2u+5v+5w}{6}.
\]

For each of the 24 allowed assignments of witnesses to the Hasse derivatives of orders 18, 17, 16, and 15, form the four equations

\[
f^{[18]}(a_{i_{18}})
=f^{[17]}(a_{i_{17}})
=f^{[16]}(a_{i_{16}})
=f^{[15]}(a_{i_{15}})=0,
\]

where \((a_0,\ldots,a_5)=(0,1,u,v,w,z)\) and

\[
f(X)=X(X-1)(X-u)^2(X-v)^5(X-w)^5(X-z)^6.
\]

The script computes the Hasse derivatives from their coefficient formula, clears rational denominators and integer content, and calculates reduced Gröbner bases over \(\mathbb Q[u,v,w]\) using SymPy's exact F5B implementation. **All 24 bases are \(\{1\}\)**. Thus none of the 24 witness systems has a solution over the algebraic closure of \(\mathbb Q\), and the profile is impossible once the cross-prime witness restrictions apply.

Reproduce with:

```bash
python3 research/casas-alvero/degree20_six_root_crossprime_groebner_exclusion.py
```

The independent script has its own Actions workflow, so its characteristic-zero calculation is checked separately. It is an exact computer-algebra certificate, not a Lean proof.

## Scope and remaining hypotheses

This excludes the six-root profile only after the following upstream facts are established:

1. the degree-20 maximum root-multiplicity bound \(M\le6\);
2. the characteristic-zero algebraic-point / p-adic integral-model transfer preserving the six original root labels;
3. the p=2,3,5,17,19 residue-profile classifications and their stated centroid constraints.

Those are separate mathematical dependencies. Even with this finite profile excluded, the unrestricted degree-20 case and the full Casas–Alvero conjecture are not claimed solved.
