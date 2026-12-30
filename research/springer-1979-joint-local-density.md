# Joint local and finite-adelic closure dichotomies
30 December 2026. Partial unconditional reduction after the rational-image and local-density steps of springer-1979-quotient.md.

Let H⊂SL2(Q) be dense in SL2(Q_p) at every prime, Zariski dense, and have no nontrivial finite quotient.

## 1. Finite joint local closures split
For a finite set S of distinct primes, let C_S be the closure of diagonal H in the product G_S=∏_{p∈S}SL2(Q_p). Then there is a partition S=S_full ⊔ S_disc such that

    C_S = (∏_{p∈S_full}SL2(Q_p)) × D,

with D a discrete closed subgroup of the product on S_disc, whose projection onto each remaining local factor is dense. In particular S_disc is either empty or has at least two primes.

Proof. Choose compact open pro-p principal congruence subgroups P_p of each local factor. The intersection P=C_S∩∏ P_p is a closed subgroup of a finite product of pro-p groups of pairwise distinct prime types. For any x∈P and any chosen p, take integers n_j congruent to 1 modulo p^j and 0 modulo q^j for every other q∈S. Then x^{n_j} converges to the tuple having x_p at p and identities at all other places, by the definition of pro-p topology. Closedness proves that P is the direct product of its one-place intersections. If C_S is nondiscrete, P is infinite (otherwise a sufficiently small neighborhood of identity in P contains only identity), so one of these intersections is infinite. The group of all supported elements of C_S at this p is a closed normal subgroup of SL2(Q_p): it is normalized by the dense H projection, hence by continuity by all SL2(Q_p). Its infinite intersection with P_p is not central; topological simplicity modulo center, together with perfectness of SL2(Q_p), gives the whole SL2(Q_p). Hence C_S contains the full supported factor, and it splits as a product of that factor and a closed subgroup of the remaining factors (intersect with all coordinates at the extracted factor equal to identity). Iterate until the remainder is discrete. A single remaining prime cannot occur by local density.

This method does not assume the projection of a closed subgroup of a product is closed. In particular joint density at every finite S follows if diagonal H is nondiscrete in every nonempty finite product, but the latter has not been established.

## 2. Exact finite-adelic dichotomy
Let C_f be the closure of H in the restricted product of all finite local groups, K_f=∏ SL2(Z_p), Γ=H∩SL2(Z). Since K_f is open,

    C_f ∩ K_f = closure(Γ).

If Γ is finite, the identity is isolated in C_f∩K_f and hence in C_f; C_f is discrete and H=C_f because H is dense there. If Γ is infinite, its identity-component Zariski closure is normalized by H, since every rational matrix commensurates SL2(Z) and therefore H commensurates Γ. Simplicity gives Γ Zariski dense. Strong approximation for the simply connected SL2, applied to a finitely generated Zariski-dense subgroup of Γ, gives that the closure of Γ in K_f contains an open subgroup. Thus C_f contains supported nontrivial compact-open pieces at every prime; local density and the same normality argument as §1 gives every full supported local group, whose finite-support product is dense in the restricted product. Hence C_f is the entire finite adelic group. This uses the strong approximation input already in springer-1979-growth.md.

Consequently the finite-adelic closure is exactly either discrete (Γ finite) or full (Γ infinite). In the full case every finite joint projection is dense. No arithmeticity conclusion follows from full finite-adelic closure alone. The growth argument in the prior note still requires an integral height exponent >1.

## 3. The discrete finite-adelic case
If Γ finite, every compact open subgroup K of the finite adele group meets H in a finite subgroup, since H is closed discrete. Every finite subgroup of SL2(Q) is cyclic of order at most 6: real averaging conjugates it into SO(2), and rational traces of finite-order matrices restrict eigenvalue orders to 1,2,3,4,6. In particular each left or right K_f coset meets H in at most 6 elements (if nonempty, divide by a fixed representative and use H∩K_f). For an element of H whose denominator is supported on a prescribed finite S, a tuple of its forward tree vertices at these primes therefore specifies it up to at most 6 choices, independent of real height. This provides bounded multiplicity but no positive integral growth. Also any nonidentity unipotent U in H would have infinitely many integral powers: U=I+N with N rational, N²=0, and taking an integer multiple of the denominator gives integral I+kN. Thus this discrete case is necessarily unipotent-free.

Every finitely generated subgroup K⊂H has denominators in a finite set S. Its action on the corresponding product of Bruhat–Tits trees has finite stabilizers, because a stabilizer in the product together with integrality at all other primes gives a compact open subgroup of the finite adelic group. Hence K acts properly. For |S|=1, K is virtually free (as in the prior note); a finite trace-rigidity witness must thus involve at least two denominator primes in this discrete case. Proper action of a finitely generated group on a product of trees does not imply cocompactness or virtual freeness, and is not a closure lemma.

## 4. Limits
The discrete finite-adelic case cannot be dismissed by an open-mapping argument: a closed subgroup of a noncompact × compact product can project only densely into the compact factor (a graph of a discrete arithmetic subgroup and its dense congruence image is a basic mechanism). Section 1 uses only the prime-separated compact open pro-p group and does not have this defect.

## 5. Include the real place

The finite-product splitting of §1 extends to any finite set of places including infinity. Let C be a joint closure in SL2(R)×∏_{p∈S}SL2(Q_p). Its identity component C^0 projects trivially to all totally disconnected factors, and hence is supported in the real factor. If C^0 is nontrivial it is a closed connected normal subgroup of SL2(R), because conjugation by the dense real H projection preserves it. The only such nontrivial subgroup is the full factor (SL2(R) is connected and simple modulo its finite center). Split it off as before.

Otherwise C is totally disconnected and locally compact. By van Dantzig's theorem it has a compact open subgroup U. The continuous real image of U is a compact quotient of a profinite group, hence profinite. A profinite subgroup of a real Lie group is finite by no small subgroups: an open subgroup inside a sufficiently small neighborhood must be trivial. Consequently the kernel of the real projection on U is open. If C is nondiscrete, this kernel is infinite; intersecting it with the product of pro-p principal congruence subgroups still gives an infinite compact open subgroup. The distinct-prime power argument from §1 extracts a noncentral infinite supported p-adic subgroup, and normality under dense H splits off its full local factor. Iterating proves a product of supported full factors and a discrete remnant (if nonempty, the remnant has at least two places by individual local density). This reduction rules out some mixed closed graph possibilities but does not eliminate a discrete remnant across several places.
