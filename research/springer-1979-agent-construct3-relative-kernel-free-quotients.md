# Actual quotients of the relative compact kernel in the mixed-discrete branch

Let p≠q, U≤SL₂(Q_p) a torsionfree compact open pro-p group, L=H∩U, and E the localized profinite completion of H relative to L. Write π:E→G_p=SL₂(Q_p), with compact open closure of L identified with its abstract profinite completion \hat L and compact normal kernel K=ker π. The rank agent's cross-prime result forbids H-invariant positive-dimensional compact q-adic analytic quotients of K. The following supplies actual quotients, and describes the obstruction to invariance.

## 1. In the mixed-discrete branch K has abundant non-invariant analytic quotients

Suppose the closure of diagonal H in G_p×G_q is discrete. As in the rank note, L is q-discrete and torsionfree, hence free. In the infinite-rank case write a free basis as (x_i). The finite-rank case already gives some finite nonabelian simple quotients when the free rank is at least two, as explained below.

U is a finitely generated pro-p group. Since the images of the x_i generate U densely, finitely many of them, say x₁,…,x_r, topologically generate it (their images span the finite Frattini quotient). Their free factor F_r has profinite closure \hat F_r in \hat L, and π maps that closure onto U.

For every remaining basis element x_i choose w_i∈\hat F_r with π(w_i)=π(x_i). The assignment

  x_j ↦ x_j for j≤r,   x_i ↦ x_i w_i⁻¹ for i>r

extends to a continuous automorphism of \hat L, by the universal property of the abstract free group followed by profinite completion. The inverse fixes x₁,…,x_r and sends x_i↦x_i w_i. Both maps fix \hat F_r pointwise, so they are indeed inverse. This argument uses the actual profinite completion of the discrete free group and does not require a convention about convergent bases of infinitely generated free profinite groups.

In the modified basis y_i=x_i w_i⁻¹ for i>r, every y_i belongs to K. Killing the finite basis x₁,…,x_r gives a quotient of \hat L onto the profinite completion of the abstract free group on the remaining y_i. The restriction of this quotient to K is surjective, since K contains all y_i and its image is compact and contains their dense subgroup.

Consequently K surjects onto every topologically countably generated profinite group, by mapping that free basis to a countable set of topological generators. In particular K has compact positive-dimensional q-adic analytic quotients, such as SL₂(Z_q), for every q. The actual missing step is not existence of analytic quotients, but existence of an H-invariant one.

Even if the free basis is finite of rank≥2, any surjection \hat L→S onto a two-generated finite nonabelian simple group has K mapping onto S: its image is normal in S, and if trivial then S would be a quotient of the pro-p group U, impossible.

## 2. An actual H-invariant quotient, necessarily infinite-rank

Suppose K has any finite nonabelian simple quotient S. This applies in the mixed-discrete branch by §1. Fix an open normal subgroup N⊴K with K/N≅S.

Conjugation on the normal subgroups of K factors through G_p=E/K because K's inner conjugations preserve them. The stabilizer C of N in G_p is open: continuity of conjugation and compactness of N allow a common neighborhood of 1 in E mapping N into itself; use a symmetric neighborhood for equality. This open stabilizer in E contains K.

The stabilizer C is proper. If N were invariant under all H, conjugation would define a homomorphism H→Aut(S). Its target is finite, so H's no-finite-quotient property makes the action trivial. By density the E action would also be trivial, contradicting the nontrivial inner action of the nonabelian simple quotient K/N≅S.

A proper open subgroup of SL₂(Q_p) is bounded (the rank-one open-unbounded subgroup fact) and closed because open, hence compact. Thus C is compact open. Its G_p orbit I=G_p/C is infinite and countable. Write N_i for the distinct conjugate kernels in this orbit.

The diagonal map

  K → ∏_{i∈I} K/N_i

is surjective. For every finite subset of I the image is a subdirect product of simple groups with distinct coordinate kernels, so it is the full product: induct using Goursat, since a nontrivial common simple quotient of S^m and S must factor through one coordinate and would identify two kernels. For the infinite product, finite-coordinate surjectivity gives density and the image of compact K is closed.

Therefore K has the actual invariant quotient

  B ≅ ∏_{i∈G_p/C} S,

on whose simple factors H acts transitively by conjugation. The kernel of this product map is invariant under E. This is a nontrivial compact quotient, but it is an infinite product, not an analytic q-adic group.

## 3. Why this does not produce the required representation

More generally, an analytic quotient of K as in §1 cannot have kernel with a finite H orbit. Otherwise intersect the finitely many conjugate kernels; the resulting invariant quotient embeds as a closed subgroup of a finite product of compact q-adic analytic groups, and surjects onto one positive-dimensional factor, so it is itself positive-dimensional q-adic analytic. This contradicts the rank agent's full-Springer restriction.

Thus every analytic quotient in §1 has infinitely many H-conjugate kernels. The actual invariant simple-product quotient in §2 exhibits the alternative infinite permutation-orbit behavior. Selecting finitely many of its factors cannot give an invariant detector, since the action is transitive on the infinite orbit. Indeed any bounded homomorphism from that exponent-bounded product into a finite-dimensional characteristic-zero local linear group has finite image. For a continuous quotient with H-invariant kernel, conjugation on that finite image is trivial for H by absence of finite quotients, then trivial for E by density; the inner action of the finite image is therefore trivial. As the product is perfect (the fixed finite simple group has bounded commutator width), its abelian quotient is trivial.

No mechanism reducing these infinite orbits to a nonzero finite-rank analytic quotient, or producing a nontrivial q-adic representation of H bounded on L, has been found. The mixed-full closure branch may lack even the initial free-factor argument. Problem 19.79 remains open.
