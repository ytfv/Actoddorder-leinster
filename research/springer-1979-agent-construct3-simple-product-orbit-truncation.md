# Finite-orbit truncation of the invariant simple-product kernel

This follows the actual invariant quotient B=∏_{i∈I}S, I=G_p/C, constructed in springer-1979-agent-construct3-relative-kernel-free-quotients.md. Here S is a fixed finite nonabelian simple group, C compact open in G_p, and H acts transitively on the simple factors through its dense p-image. We seek a nontrivial finite-dimensional q-adic representation of H bounded on L; none is obtained below.

## 1. A p-hyperbolic element has no finite coordinate orbit

Fix g∈H hyperbolic at p. If g^k fixed a coordinate i=hC for some positive k, then h⁻¹g^kh∈C. A compact subgroup cannot contain a p-hyperbolic element or a nonzero power of one. Therefore every g-orbit on I is infinite, isomorphic to Z.

In particular, any literal truncation of the coordinate/permutation action that retains a g-path of length r must retain at least r+1 distinct coordinate blocks. No cyclic boundary closure agrees with the actual orbit. Although a compact L has finite local orbits on I, adjoining g destroys any finite invariant orbit.

This is relevant when trying to satisfy increasing finite systems of multiplication equations with a fixed representation dimension. If one takes a block representation on a longer and longer g-chain, the number of blocks must grow. Full Springer uniqueness gives separate constraints in each dimension; it does not provide a single finite-stage constraint valid in every growing dimension. Indeed every finitely generated rational stage is residually finite and can detect a specified nonidentity element by some finite-dimensional finite-image representation, whose dimension may grow.

## 2. A continuous finite-dimensional detector cannot select a finite set of factors

Suppose a continuous finite-dimensional local linear representation of an extension E' with compact normal kernel B is nontrivial on B. Its restriction to B is compact and has exponent dividing the fixed exponent of S. A compact local linear group has a torsionfree open subgroup in characteristic zero; hence a compact group of bounded exponent has finite image. By continuity the kernel includes the full tail product outside finitely many coordinates.

On the other hand, conjugation by H permutes the simple factors transitively. If the restriction is nontrivial on one simple factor, it must be nontrivial on all of them, contradicting the finite-tail assertion. Equivalently, the finite set of nontrivially represented simple-factor types cannot be invariant under the infinite transitive orbit. Thus every such continuous detector kills B.

This assertion does not cover arbitrary abstract homomorphisms of H that do not extend continuously to E' or to B. Such a discontinuous construction would need new input.

## 3. No invariant ultrafilter evaluation

An alternative attempt is to evaluate product coordinates through an H-invariant ultrafilter on I. This would turn every constant-factor finite group product into a single S quotient compatible with conjugation. But no such ultrafilter exists.

Partition each g-orbit (a copy of Z by §1) into even and odd positions, choosing one origin on each orbit. Their unions give a two-part partition I=I_even ⊔ I_odd, and g interchanges the two parts. An ultrafilter must contain exactly one of these parts. It therefore cannot be g-invariant, let alone H-invariant.

The same issue affects choosing a sequence of coordinates on which all elements of a growing finite set eventually fix the coordinate: once g belongs to the set, there is no fixed coordinate at all.

One could consider cocycle values on coordinates and attempt a nonliteral periodic compression of those values, without matching the coordinates themselves. For finitely many relations repeated finite patterns can give a periodic candidate, but no period bound independent of the finite constraints follows. A periodicity length tending to infinity does not supply a bounded-dimensional representation. Moreover every individual finite-image representation of L is trivial as a virtual representation after restriction to its finite-index kernel; it alone cannot furnish the nontrivial virtual characteristic-zero class needed for extension.

## 4. Remaining input

The infinite simple-product quotient is an actual structural theorem about the compact kernel, but neither selecting finite coordinate orbits, taking an invariant ultrafilter, nor increasing induced truncations produces the required fixed-dimensional q-adic representation. A mechanism would have to match characters across conjugates at a bounded rank without literal coordinate equivariance, or use a different quotient/action altogether. No such mechanism is established here.
