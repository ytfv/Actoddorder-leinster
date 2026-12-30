# Comparing residual modules for two minimal supports

Status: exact structural comparison and limited detector transfer; no proof of Springer 19.79.

Assume the finite-adelically discrete NIU setup and all preceding complementary density/compact-chain results. For each minimal-cardinality infinite support S, write Z_S=Z_c(V;S), W_S=Z_S^∨, with V=Sym^n(C²), n≥1. The support-exchange criterion in research/springer-1979-agent-rank-compact-hecke-support.md says an admissible submodule of Z_S forces almost all single-prime replacements of S to be infinite. It does **not** by itself transfer that detector to the replacement support (different complementary groups); hence one cannot recursively deduce pairwise disjoint supports from this condition alone, save the singleton case.

## 1. Common discrete ambient for any two distinct minimal supports

Let S,S' be distinct minimal-cardinality infinite supports (disjoint is allowed). Put

    R = S∩S',   P = ∏_{p∈S\R} SL₂(Q_p),
    Q = ∏_{q∈S'\R} SL₂(Q_q),
    C = G^{S∪S'},
    G^R = P × Q × C.

H_R is finite by strict smaller cardinality. Thus H embeds as a closed discrete subgroup of G^R: intersection with the standard compact open is finite, yielding an isolated identity. It is dense under projection to Q×C=G^S and to P×C=G^{S'}, by the complementary density theorem for the respective minimal supports. No density of its whole diagonal image in P×Q, or of other products containing omitted primes, is asserted.

For a one-prime replacement, P and Q are individual p-adic factors. The group H_{S∪S'} embeds discretely in their product and is dense in each individually. Stabilizers of product-tree vertices are finite (commensurable with H_R); stabilizers on either individual factor are commensurable with the corresponding minimal infinite-support group, virtually free of infinite rank in the established setup. This is the precise product-only discrete situation, not an arithmetic lattice conclusion.

## 2. Exact common compact induction and shifted homology comparison

Define the actual smooth module

    M = cInd_H^{P×Q×C} V*

(compact support modulo the discrete H). Then

    H_j^sm(P,M) = { Z_S if j=1; 0 otherwise },
    H_j^sm(Q,M) = { Z_S' if j=1; 0 otherwise },

as smooth modules of the remaining complementary factors.

Proof for P. Fix a compact open U in Q×C, contained in its standard compact. Density of H in Q×C gives exactly one double coset H\(P×Q×C)/(P×U). Let D=H∩(P×U), i.e. the preimage of U, a finite-index subgroup of A=H_S. Its projection to P is discrete (because H is discrete in the entire product and U compact). Restriction of smooth compact-induced functions to P identifies

    M^U ≅ cInd_D^P V*.

Compact support modulo H and U is equivalent to compact support modulo D in P by this one-double-coset identification. The local product-of-trees cellular resolution computes homological Shapiro

    H_j^sm(P,M^U) ≅ H_j(D,V*).

D has complex homological dimension ≤1 by minimal-support discreteness in a single p-tree and finite stabilizers. H₀(D,V*)=0 by nontrivial irreducibility and Zariski density. Hence only j=1 survives. When U shrinks, the corresponding finite-index homology transition is transfer; rescale the identification by vol(U) (equivalently inverse index in the standard compact) to obtain the normalized transfer used in the canonical Z_c colimit. Since compact-open invariants in the other factors commute with the P cellular homology computation (exact averaging) and filtered unions are exact, this yields H₁(P,M)=Z_S with the stated equivariant action. This argument works for the whole finite product P, not just one prime. The proof for Q is symmetric. ∎

Now use the double complex of product-tree projective resolutions of P and Q, taking coinvariants (or the two Grothendieck homology spectral sequences). Each order has only the shifted homological row j=1. Thus for every i≥0 there are natural isomorphisms of smooth C-modules

    H_i^sm(Q,Z_S)
        ≅ H_{i+1}^sm(P×Q,M)
        ≅ H_i^sm(P,Z_S').                  (1)

This is an exact comparison of different residual blocks, including disjoint blocks. It does NOT imply additive shifts by the number of blocks: after taking homology in one block, the new coefficient module is Z_S and can have degree-zero or degree-one coinvariants quite different from M. In particular

    (Z_S)_Q ≅ (Z_S')_P

is compatible with both sides being nonzero. The previously proved absence of local coinvariants for W_S concerns the DUAL module, not Z_S, and cannot be substituted here.

For the full group, taking homology of M over all G^R gives ordinary H_*(H,V*) by homological Shapiro (finite-stabilizer cell chains). Thus (1) agrees with the two previous global shifted reductions and introduces no conflicting cohomology degree.

## 3. Limited admissible detector transfer via top-degree Steinberg

Let π⊂Z_S be irreducible admissible. By restricted tensor factorization write its local factors π_q, q∉S. Let d=|S'\R|=|S\R|.

**Transfer theorem.** If π_q is Steinberg for every q∈S'\R (the block Q), then Z_S' contains an admissible irreducible submodule

    ( ⊗_{p∈S\R} St_p ) ⊗ π_C,

where π_C is π's remaining restricted tensor component.

Proof. For each rank-one group G_q, top smooth homology of St_q is one-dimensional: tree chain boundary on Iwahori-fixed vectors has zero vertex averages. Tensoring the finite tree complexes gives

    H_d^sm(Q,π) ≅ π_C.

This maps injectively into H_d^sm(Q,Z_S) because Q has smooth homological dimension ≤d (product-tree compact-projective resolution); in the long exact homology sequence of π⊂Z_S, the preceding H_{d+1} of the quotient vanishes. By (1) this gives an injection π_C→H_d^sm(P,Z_S').

Top homology for a product of d rank-one tree groups is the simultaneous kernel of the face averages on the product-Iwahori invariant space. Equivalently

    H_d^sm(P,Z_S') = Hom_P(⊗_{p∈S\R} St_p, Z_S').

Indeed compactly supported top cohomology of one tree is the Steinberg cokernel of C_c^0→C_c^1; tensor these compact chain resolutions to get the product's top cokernel. Applying Hom_P into the coefficient module identifies maps out of that cokernel with the common face-kernel. Compact stabilizer averaging is the same map as in the homology complex. Evaluation of the injected π_C now gives a nonzero P×C-equivariant map from the displayed restricted tensor product to Z_S', injective by irreducibility. ∎

There is an important automatic applicability condition for one-prime Steinberg swaps. If π_q is Steinberg for a complementary q and p∈S, then H_{S−p+q} must be infinite. Otherwise H_{S∪q} would be p-discrete, and the compact-support local block theorem of the preceding note forces π_q supercuspidal, contradiction (Steinberg is not supercuspidal). Since the replacement has the same minimal cardinality, transfer applies.

Let R_st denote the finite set of complementary primes where a given π is Steinberg. By successively exchanging a prime in S for one in R_st, and transferring the detector (the removed old prime becomes Steinberg at the new complementary side), we obtain:

* every |S|-subset T of the finite set S∪R_st is a minimal infinite support;
* Z_T contains an irreducible admissible detector Steinberg on (S∪R_st)\T, with unchanged representation on the other primes.

In particular if |R_st|≥|S|, this yields two disjoint minimal supports carrying detectors. It is a finite permutation mechanism, not an induction producing infinitely many pairwise disjoint supports (R_st is finite).

If the exchanged q is instead a generic nontrivial spherical local factor, its smooth homology in degrees 0 and 1 is zero (local Hecke trivial/sign tests). Thus that detector is not forced to survive the comparison (1). This is the precise obstacle to transferring detectors along the almost-all single-prime replacements from the previous note.

## 4. Conditional actual finite-stage top homology nonvanishing

Suppose π⊂Z_S is irreducible admissible, with t≥1 complementary Steinberg primes R_st. Top homology along the product of those t factors injects π on the remaining factors into

    H_t^sm(G_{R_st}, Z_S).

Choose a compact open C' in the remaining complementary factors such that the surviving π component has nonzero fixed vectors, with C'≤standard compact. Taking fixed vectors and the finite-stage tree resolution identifies that nonzero space with a subspace of

    H_{t+1}( H∩(G_{R_st}×C'), V* ).

The preimage here is a finite-index subgroup of H_{S∪R_st}. It acts on the product of t trees with stabilizers commensurable with A, hence complex cohomological dimension ≤t+1. Thus the detector forces nonvanishing in the maximal possible degree of such a finite-index stage. In particular that stage is not locally virtually free.

For disjoint transferred supports of size k, one can take just the k Steinberg swaps and conclude nonzero H_{k+1} of a finite-index subgroup of H_{S∪S'}, compatible with its proper action on 2k trees (dimension bound 2k). For k=1 this is a substantive finite-support H₂ class in a product-of-two-trees stage. It does not imply the class survives in full H (later stages can kill it).

No arithmetic contradiction to these top classes has been shown. The local compact-chain obstruction to finite-length quotient detectors and the finite-support nature of these homology classes do not automatically turn them into finite-dimensional exotic H-representations.

## Conclusion

Different minimal supports admit a common actual compact-induced model, and their shifted homologies are related by (1). Steinberg places permit genuine transfer of an admissible detector, but only within a finite set of primes; generic spherical places do not. Therefore recursive disjoint supports from a single arbitrary detector are not justified. Even when disjoint supports exist, the comparison yields compatible shifted homologies rather than inconsistent degrees, and no general H¹/H² vanishing has been established. Springer 19.79 remains unresolved.
