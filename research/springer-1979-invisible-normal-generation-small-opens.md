# Canonical normally generated invisible core inside N

Continue the **conditional** full rational commensurator NIU branch of c1e31538 and 3f6f2034, in projective notation. Thus G=PSL₂(Q) is dense in C, C=ND, N is compactly generated non-discrete closed normal, P=N∩D compact open in N and normal in D, A=D/P is the restricted product of local projective groups, and H=G∩D is dense in D with no nontrivial finite quotient. C=B×A_out with finite active S, and all finite central kernel quotients of D_B have order bounded by M_S from df00ba70. The argument below concerns **all discrete quotients of N carrying the C-action**, not just compact P quotients, and provides a precise abstract normal-generation consequence.

## 1. D has no nontrivial continuous discrete quotient

Let f:D→Q be a continuous homomorphism into a discrete group (replace Q by its image). The image f(P) is compact discrete and therefore finite normal. The induced map A=D/P→Q/f(P) is continuous and surjective. Every pure local PSL₂(Q_p) factor is abstractly simple nondiscrete; its homomorphism into a discrete target must be trivial because an injective continuous homomorphism into a discrete group would force the factor discrete. Finite-support pure factors generate a dense subgroup of A. Thus Q/f(P)=1. Consequently Q is finite. Its restriction to dense H is trivial by hypothesis, and continuity then gives Q=1.

## 2. Every C-invariant discrete quotient of N is bounded finite central

Let K be open and normal in N, invariant under D (equivalently normal in C). The quotient L=N/K is discrete and finitely generated, because a compact generating set of N maps to a finite generating set in a discrete quotient. The conjugation action D→Aut(L) is continuous for the pointwise topology. Since L is finitely generated, Aut(L) is discrete in that topology: fixing finitely many generators is an open identity subgroup and forces the identity. Section 1 implies that D acts trivially on L. In particular P maps into Z(L).

In C/K, the images of N and D commute, and D's image is normal (also open, since C/D=N/P is discrete). Quotienting by that image gives a discrete quotient canonically identified with
[
  (C/K)/(DK/K) cong N/(KP)= L/ar P.
]
It is finitely generated. The dense rational G maps onto any discrete quotient of C; since projective G is abstractly simple, a nontrivial such quotient would be isomorphic to G. But G=PSL₂(Q) is not finitely generated: any finitely generated rational matrix subgroup has a finite denominator prime support, and elementary matrices with fresh prime denominator escape its integral places (the same argument applies modulo the scalar center). Thus this quotient must be trivial. Therefore N=KP, and L=\bar P is finite central in C/K.

Moreover C/K is the finite-central extension D/(K∩P) of A. The inactive factors centralize N and the finite kernel lies in D_B, so df00ba70 bounds |N/K|≤M_S (equivalently apply the bound to P/(K∩P)). This is independent of the chosen K.

## 3. Canonical finite residue and normal generation by arbitrarily small open subgroups

Choose a C-invariant open normal subgroup K_*⊲N for which |N/K_*| is maximal. The family is nonempty (contains N) and bounded by M_S. For every other K of that family, K_*∩K is again in the family. Maximality yields K_*∩K=K_*, hence K_*⊂K. Thus K_* is the intersection of **all** C-invariant open normal subgroups of N; it is itself open, finite index, and N/K_* is central in C/K_*.

Furthermore, if W is any open subgroup of K_* (or any open identity neighborhood in K_*), the abstract normal closure of W in C is precisely K_*. Indeed that normal closure lies inside K_*, contains an identity neighborhood in N, and so is an open subgroup of N (automatically closed in N), normal in C. By minimality it contains K_*; equality follows. In particular K_* is compactly generated, noncompact, nondiscrete and generated normally in C by arbitrarily small compact open subgroups W. Also K_*∩P contains the canonical U_* of 3f6f2034 because this intersection is D-invariant open normal in P. This does not claim that arbitrary open subgroups of P are D-invariant, or that K_*∩P=U_*.

This gives a direct constraint on the invisible kernel's discrete and finite equivariant quotients: after one bounded finite residue, there is no nontrivial C-equivariant discrete quotient, even by tiny open normal generators. It does not settle the modular or simple-product infinite orbit cases of P, does not furnish a bounded-dimensional detector on the actual rational H, and does not establish a trace-two witness. It is conditional on the original full-commensurator branch.
