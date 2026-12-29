# Exact six-root degree-20 witness-system exclusion

**Status: submitted to four-shard exact-arithmetic CI; do not treat as closed until all four shards pass.** This calculation is conditional on the upstream degree-20 multiplicity bound, the characteristic-zero-to-p-adic transfer, and the p=2,5,19,17,3 residue-profile reductions. It is not a Lean formalization of those inputs.

## Profile covered by this certificate

The joint p=2, p=5, p=19 residue-fibre census has 13 six-root multiplicity profiles. The p=17 centroid-fibre argument narrows these to seven; the subsequent p=3 centroid-fibre argument excludes six of those, leaving exactly one profile. The p=3 partition enumeration is documented in [degree20_six_root_p3_centroid_sieve.md](degree20_six_root_p3_centroid_sieve.md). This Gröbner certificate treats that remaining profile
\[
(1,1,2,5,5,6),
\]
which is the sole survivor having two simple roots. The other six surviving profiles have only one simple root and are not covered by the normalisation below.

For this profile, the centroid root is the simple root singled out by the unique root of the Hasse derivative of order 19. Fix it at \(0\), and scale the other simple root to \(1\). With the remaining roots \(u,v,w,z\), in multiplicity order \(2,5,5,6\), the centroid relation is
\[
1+2u+5v+5w+6z=0,
\qquad
z=-\frac{1+2u+5v+5w}{6}.
\]
Thus every polynomial in this profile is represented within the three-variable family
\[
f(X)=X(X-1)(X-u)^2(X-v)^5(X-w)^5(X-z)^6.
\]
No distinctness restrictions are imposed in the algebraic exclusion, so proving emptiness in the full affine parameter space is stronger than excluding only distinct-root configurations.

## Four necessary Hasse conditions

For a Casas–Alvero polynomial of degree 20, each Hasse derivative \(f^{[k]}\), \(1\le k\le19\), must vanish at at least one root of \(f\). It is enough for a contradiction to use the four orders
\[
k=18,\ 17,\ 16,\ 15.
\]
For every assignment \((i_{18},i_{17},i_{16},i_{15})\in\{0,1,2,3,4,5\}^4\), form the four equations
\[
f^{[18]}(a_{i_{18}})=
f^{[17]}(a_{i_{17}})=
f^{[16]}(a_{i_{16}})=
f^{[15]}(a_{i_{15}})=0,
\]
where \((a_0,\ldots,a_5)=(0,1,u,v,w,z)\). The Hasse derivatives are computed exactly from
\[
f^{[k]}(X)=\sum_{j\ge k}\binom jk c_jX^{j-k}
\quad\text{when}\quad f(X)=\sum_jc_jX^j.
\]

The verifier degree20_six_root_groebner_exclusion.py clears denominators, removes integer content, and computes a reduced Gröbner basis over \(\mathbb Q[u,v,w]\) with SymPy's exact F5B implementation. The two multiplicity-5 roots may be interchanged, so simultaneous swapping of witness labels 3 and 4 identifies equivalent assignments. This leaves 776 exact systems, partitioned deterministically into four CI shards of 194 systems each. Each system must have reduced Gröbner basis exactly \(\{1\}\).

A unit ideal proves that the corresponding four Hasse equations have no common zero over the algebraic closure of \(\mathbb Q\), hence over \(\mathbb C\). If all 776 systems pass, no degree-20 CA polynomial with profile (1,1,2,5,5,6) exists. This excludes only that one of the seven profiles. The other six p=17 survivors require separate witness-system analyses, with a different normalisation because they have only one simple root.

## Verification status and scope

The 42 preliminary systems sampled during development all returned the unit ideal; the full 776-system run is delegated to the four independent Actions shards. The result must not be marked complete until all four shards for the same workflow commit succeed. The check is exact computer algebra, but the new calculation is not yet Lean-formalized and the characteristic-zero/p-adic transfer is a separate proof obligation.

Even if this one profile is excluded, six-distinct-root degree-20 cases remain open until the other six profiles are handled. This does not settle the unrestricted Casas–Alvero conjecture in all degrees.
