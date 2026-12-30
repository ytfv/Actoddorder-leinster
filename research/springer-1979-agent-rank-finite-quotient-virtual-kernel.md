# Invariant finite quotients of a p-open core

Status: exact finite-quotient obstruction in the actual p-open core branch; no invariant quotient has been found. This route needs neither free nor locally free L.

Let H be the hypothetical Springer image with no nontrivial finite quotient, dense in G=SL₂(Q_p). Let U≤G be a torsion-free compact open pro-p subgroup, L=H∩U, and a∈H p-hyperbolic. We use H=<L,a^m> for every nonzero m, established in f86cd7e263df0bcc38d73f7462a185f00bb4de71. For h∈H define E_h=L∩h⁻¹Lh; its two overlaps are congruence-open subgroups of L of p-power index.

## 1. A single virtual kernel compatibility propagates globally

Suppose N⊲L and Q=L/N is a nontrivial finite group of order coprime to p. Suppose for some nonzero m, conjugation by b=a^m satisfies
  b(N∩E_b)b⁻¹ = N∩bE_b b⁻¹.                 (1)
Conjugations by L preserve N. Since H=<L,b>, for every h∈H compose these conjugations on a sufficiently small congruence-open subgroup D≤E_h where all intermediate steps land in L. On D membership in N is preserved in both directions by h. This extends to E_h: every x∈E_h has a p-power x^{p^k}∈D, because D has p-power index in E_h and is the intersection with an open subgroup of a pro-p group. Since Q has p-prime order, x∈N iff x^{p^k}∈N; the same holds for hxh⁻¹∈L. Consequently for all h
  h(N∩E_h)h⁻¹=N∩hE_hh⁻¹,
equivalently
  L∩hNh⁻¹=N∩hLh⁻¹.                          (2)

N is p-dense in U: its closure has index dividing [L:N], because L is p-dense and L/N finite, but the index of an open subgroup of pro-p U is a p-power; hence its index is one.

## 2. Completion adds precisely the finite kernel Q

N is commensurated in H because finite-index in commensurated L. Take the Schlichting completion \tilde G of H acting on the discrete cosets H/N: closure of its image in the group of permutations with pointwise convergence. The map from H is injective since the core of N is contained in the core of L, which maps to a compact normal subgroup of G contained in torsion-free U; this must be trivial. For clarity, the intersection of all hUh⁻¹ equals the intersection of all gUg⁻¹ by density and closedness, and the compact normal subgroup of SL₂(Q_p) lies in its finite center.

The topology on H induced by the action has a basis at identity of finite intersections of conjugates of N. The topology on L induced by these is exactly the one from the embedding
  L → U×Q,  l ↦ (l,lN).
Indeed (2) identifies every basic subgroup with N intersected with finitely many hLh⁻¹. Finite intersections of conjugates hUh⁻¹ form a neighborhood basis of identity within U: the total intersection is trivial, and compactness of U allows a finite intersection inside each open neighborhood. Thus the topologies coincide. Because N is p-dense, the displayed image is dense in U×Q. Hence the compact open closure of L in \tilde G identifies with U×Q.

There is a natural continuous map \tilde G→G, induced by the H-equivariant projection H/N→H/L. More explicitly H/L=G/U by density, and the G-action on this discrete coset set is faithful with neighborhood basis from finite intersections of U conjugates. Its image in the permutation group is closed (a locally compact topologically embedded subgroup of a Hausdorff topological group is closed), so the corresponding action extends to \tilde G with image in G. The image contains H and the full U (from the closure of L), hence is onto G since G=HU. The preimage of U is exactly the closure of L, by the open coset stabilizer. On that closure the map is projection U×Q→U. We have an exact continuous extension
  1 → Q → \tilde G → SL₂(Q_p) → 1.           (3)
H embeds densely into \tilde G.

Conjugation by H on the finite normal kernel Q defines H→Aut(Q), a finite group, so it is trivial. By density H and continuity, Q is central in \tilde G. In particular Q is abelian. This already contradicts (1) if the proposed p-prime quotient was nonabelian.

## 3. The remaining abelian extension splits at good primes

Assume additionally gcd(|Q|,p²−1)=1. Let K₀,K₁ be the two compact vertex stabilizers of the standard edge in the Bruhat–Tits tree of G, and I their intersection. Each K_i has a pro-p open normal subgroup and finite quotient SL₂(F_p) of order p(p²−1); all its continuous finite quotients therefore have order prime to |Q| (and the same for I).

The inverse image \tilde K_i of K_i in (3) is compact profinite: it contains the compact open U×Q up to intersection at finite index, and a finite number of translates cover it; it is totally disconnected as a subgroup of the Schlichting completion. Choose an open normal subgroup M_i of \tilde K_i disjoint from Q (profinite Hausdorffness and finiteness of Q). Its image K'_i is open normal in K_i, and we obtain a finite extension
  1 → Q → \tilde K_i/M_i → K_i/K'_i → 1
with relatively prime kernel and quotient orders. Schur–Zassenhaus gives a complement. Its full preimage maps bijectively onto K_i (kernel intersects Q trivially), and by compactness this gives a continuous section of (3) over K_i. It is unique because Q is central and Hom_cont(K_i,Q)=0 by the coprime quotient-order property.

The restrictions of the two sections to I agree for the same uniqueness reason. The standard Bass–Serre decomposition SL₂(Q_p)=K₀ *_I K₁ (quotient of its tree is one edge, with no inversions) therefore glues them into a group section over all G; it is continuous because continuous on an open subgroup. Centrality now gives \tilde G≅G×Q topologically. Projecting dense H to Q is surjective since Q finite discrete, in contradiction with absence of finite quotients.

We have proved: no finite-index normal N⊲L with nontrivial p-prime quotient Q can satisfy (1) if either Q is nonabelian, or gcd(|Q|,p(p²−1))=1. It is enough to preserve the virtual kernel under any nonzero power of the single hyperbolic generator. For abelian Q having primes dividing p²−1 the argument yields a central extension, but does not prove that it splits; local metaplectic phenomena are an obstruction to extrapolating the coprime argument.

## 4. Virtual characters are Laurent-torsion-free at good primes

Choose a prime q not dividing p(p²−1). Let U_n be a descending cofinal sequence of open subgroups of U, L_n=H∩U_n, and
  V_q = colim_n Hom(L_n,F_q).
Restrictions are injective: if a character vanishes on finite-index congruence subgroup of p-power index, its image order divides that index and q, hence it vanishes. H acts by virtual conjugation, and each class represented on L_n is fixed by L_n, as an additive character is inner invariant.

Any nonzero class fixed by b=a^m for nonzero m is therefore fixed by H. More directly, replace L by L_n representing the class; fixedness says matching with b holds on some deep common p-open core. Since all indices are p-powers and q≠p, matching extends to E_b by the power argument in section 1. Its kernel is a forbidden N with Q=F_q by sections 1–3. Thus no nonzero virtual character is periodic under a.

This is equivalent to torsion-freeness of V_q as an F_q[t,t⁻¹]-module, where t acts by a: if a nonzero Laurent polynomial annihilates a nonzero vector, multiply by a power of t so its constant and top coefficients are nonzero. Then the cyclic span of the vector under positive and negative powers of t is finite-dimensional over F_q, hence a finite set, so the vector has finite orbit. Contradiction. In particular V_q^H=0, and if V_q is finite-dimensional over F_q it must be zero. If L were free, there are many nonzero characters, hence V_q must have infinite dimension and all its nonzero vectors must have infinite a-orbit.

This directly identifies a finite-quotient target: construct one periodic virtual additive character at a good prime, or a nonabelian p-prime finite quotient whose kernel is virtually preserved by a power of a. Characteristic cores over abstract finite-index subgroups do not automatically furnish these: conjugations are virtual, and restriction into deeper subgroup character spaces need not be onto. Fresh-prime reductions of finite-support subgroups likewise need not extend to L, which is unbounded at those primes. No such periodic character or invariant kernel is presently produced.
