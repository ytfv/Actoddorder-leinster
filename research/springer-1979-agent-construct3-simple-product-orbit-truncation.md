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


## 5. Exact character matching on the p-open overlap cannot balance an infinite orbit

Let C₀=L∩g⁻¹Lg for a p-hyperbolic g∈H, with L=H∩U as in the cross-prime note. Its closure in E is π⁻¹(U∩g⁻¹Ug), which contains K: this preimage is open, and its intersection with the dense H is exactly C₀.

Suppose a finite-dimensional bounded representation ψ of L extends continuously to the compact L closure, and that ψ|C₀ and ψ∘Ad_g|C₀ are intertwined by one invertible matrix T. By continuity the matching equality extends to K. Thus conjugation by g on K is intertwined on ψ(K) by T.

If ψ|K factors nontrivially through the simple product B, this would make its finite factor support invariant under g. As g has no finite coordinate orbit, such support must be empty. Hence balancing multiplicities of finitely many coordinate representations does not solve the exact overlap equations.

More generally suppose ψ(K) is compact q-adic analytic of positive dimension. It is topologically finitely generated and has a descending characteristic open subgroup basis. Pull each member of that basis back to an open normal subgroup N_j of K. The g-intertwining implies each N_j is g-invariant. Its normalizer in E projects to an open subgroup of G_p (by the compactness-continuity argument for finite-index kernels), containing the p-hyperbolic g. It is therefore all G_p by the open-unbounded subgroup fact. The intersection of the N_j is ker(ψ|K), so this kernel is H-invariant. The rank agent's cross-prime theorem now forbids the positive-dimensional quotient ψ(K).

This concerns the actual p-open overlap and continuous L representations. Arbitrary virtual matching on an extra noncongruence finite-index core need not contain K in its closure, and could simply annihilate finite coordinate representations. Neither case gives a construction of the required nontrivial virtual q-adic class.
