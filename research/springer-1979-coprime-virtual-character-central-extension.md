# Coprime virtual characters and finite central completion extensions (30 Dec 2026)

Work in the fully rational commensurated truncation L=H_S in G=PSL₂(Q), with compactly generated B=G//L, canonical core-free compact open V, and L real-discrete NIU (6e5a264d). This note gives a finite-prime restriction on commensuration exponents and a new interpretation of invariant characteristic-q virtual characters. It does not establish their existence or absence.

## 1. Uniform prime support in rational conjugation overlap indices

Choose a connected locally finite Cayley–Abels graph for B with vertex stabilizer V (finite compact generating double cosets suffice), so the action is faithful because V is core-free. If its maximum valency is d, the rooted automorphism groups of its finite-radius balls have order divisible only by primes at most max(d,2): induct on radius using permutations of at most d neighboring vertices for each vertex, or the rooted graph exploration tree. V embeds as a closed subgroup of their profinite inverse limit. In particular V is pro-Π for the finite set Π of primes up to max(d,2). Every conjugate V and finite intersection of conjugates is pro-Π, and every finite index between these opens is a Π-number. Pulling back to dense rational G preserves such indices because each open coset meets G.

Consequently, for any a∈L and any finite list g_i∈G, there exists a positive Π-smooth exponent n such that all g_i a^n g_i⁻¹ belong to L: take the orbit length of a on cosets of the finite-index intersection L∩⋂g_i⁻¹ L g_i. That permutation action extends to V, with finite image of Π-order. Every multiple of n also works, in particular arbitrarily large Π-smooth exponents. The previous finite conjugate power Schottky obstruction f0e400eb is still compatible with this restriction.

Also, if a is rational and lies in some conjugate of L, its compact cyclic closure is pro-Π. If a^m∈L and gcd(m,∏Π)=1, then a belongs to the closure of ⟨a^m⟩, hence to V∩G=L. This is coprime power saturation **only among elements lying in a conjugate of L**; an arbitrary element with a power in V need not have pro-Π cyclic closure.

## 2. Virtual cohomology at q outside Π

Fix prime q∉Π. For a finite intersection W of conjugates of V, put L_W=G∩W. All restriction maps H^j(L_W,F_q)→H^j(L_W',F_q) for W'≤W are injective, by the restriction/corestriction identity cor∘res=[L_W:L_W'] id and the coprime index. The directed limit E^j over these finite intersections therefore contains each stage. Rational conjugation gives a G-module, and each class is fixed by its open defining subgroup L_W by triviality of inner automorphisms on cohomology. Thus this action extends uniquely to a smooth B-module: to define the action of b on one vector fixed by L_W, choose rational g in bW. The definition is independent of g; to verify multiplication take rational approximations satisfying the finitely many open stabilizer conditions. Every vector has open stabilizer. Averaging over compact opens is well-defined in F_q because their finite quotients are Π-groups.

For j=1, a class χ represented on L_W can be projected to H^1(L,F_q) by first restricting to intersection with L and applying corestriction divided by its index in L. This is well-defined under further refinements and equals the V-average: after passing to an L-normal finite-index refinement use the usual res∘cor coset sum. In particular V-invariant virtual characters have actual representatives on L. General vector spaces E^j can be infinite-dimensional; the ordinary complex Springer representation uniqueness alone does not constrain these smooth positive-characteristic modules.

## 3. Exact central-extension correspondence in degree one

Given a nonzero G-invariant class in E^1, its V-average gives a nonzero representative χ:L→F_q. For every g∈G, χ and the conjugated character agree on L∩gLg⁻¹ (they agree on a further open intersection by virtual invariance, and restriction is injective by §2). Let L0=ker χ, a normal subgroup of index q in L. Since L is commensurated by G, so is L0. Set B0=G//L0. The map to B is the continuous surjective Schlichting projection (finite-index subgroup), with compact kernel Z and compact open W0=closure(L0). The preimage V0 of V is closure(L) and V0/W0≅F_q. For clarity V0 is compact: closure(L) is a finite union of W0 cosets; it maps onto V and is exactly the preimage of V because the kernel is contained there. These facts also follow directly from the equivariant map G/L0→G/L and the proper action on finite fibers (see Schlichting finite-index descent in earlier notes).

The image of W0 in V has index dividing q, hence all of V because V is pro-Π. Thus Z maps onto V0/W0, and the character χ extends continuously to V0. Its conjugated versions agree on rational intersections, hence on the entire open intersections of conjugate V0s (dense rational G intersects open sets densely). Since Z is in all conjugates of V0, the character's restriction to Z is invariant under G conjugation. Therefore Z∩W0 is a closed G-normal, hence B0-normal, subgroup contained in the core-free W0. It is trivial. So Z≅F_q, and conjugation by G on Z is trivial; density makes Z central in B0.

We have constructed an exact sequence

  1 → F_q → B0 → B → 1

with a dense rational lift of G that maps isomorphically to the original rational subgroup of B. It splits over V because the coprime pro-Π group V has zero positive continuous cohomology with finite trivial q-primary coefficients (averaging finite quotients); equivalently use profinite Schur–Zassenhaus. Its complement in V0 is unique since central and Hom_cont(V,F_q)=0, and it is precisely W0.

Conversely, any such central F_q extension of B with an injective dense rational lift of G yields a nonzero G-invariant virtual character on L. The preimage of V is compact and is canonically F_q×V by coprime splitting. Restrict its central coordinate to dense rational L, giving nonzero χ. For any conjugate of V the splitting is again unique; on intersections the two splittings coincide, since these are pro-Π. Thus χ is conjugation-compatible. The resulting kernel L0 reconstructs the extension by its coset action: the stabilizer W0 is compact open and its normal core is trivial (normal core projects into core V and intersects the central kernel trivially). The dense rational action realizes the Schlichting completion. In particular no arbitrary central extensions with no dense split rational lift are included in the correspondence.

## 4. Limitation

This identifies a possible new bridge: rule out (or exploit) characteristic-q compatible virtual characters by classifying finite central extensions of B which split on rational G. Neither ordinary complex representation rigidity nor no finite quotient of G eliminates a central finite kernel of such a completion. A proof needs actual local/global structure of the nonlinear B. No U constructed.
