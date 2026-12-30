# Independent single-word adjunctions are locally open, even at critical points

This strengthens the relative-regularity obstruction for Springer 19.79. It excludes a chain of almost-law adjunctions of the form a=W(new independent variables), targeting nonidentity semisimple elements, as a mechanism to enforce uniqueness from a deformable core. No solution of Springer's problem is claimed.

## 1. Analytic word-map openness at a regular semisimple value

**Proposition.** Let w be any nontrivial word on m independent variables and W:SL₂(C)^m→SL₂(C) its word map. If W(X₀)=A₀ has trace not equal to ±2, then for every neighborhood O of X₀ the image W(O) contains a neighborhood of A₀. This does not require a surjective differential.

Proof. The scalar function f=tr∘W is holomorphic and nonconstant. The trivial tuple has trace 2, whereas a real Schottky realization of the free group has every nontrivial word hyperbolic. The domain SL₂(C)^m is connected, so by the identity theorem f is nowhere locally constant.

For any neighborhood of X₀, in a holomorphic chart centered there the first nonzero homogeneous Taylor term of f−f(X₀) has positive degree. Choose a complex line direction on which that term is nonzero. Restricting to a sufficiently small disk on that line gives a nonconstant holomorphic function; its image contains a neighborhood of f(X₀) by the one-variable open mapping theorem. Thus f is locally open even if its differential vanishes at X₀.

Now regular semisimple matrices M sufficiently near A₀ admit locally holomorphic ordered eigenbases S(M). Choose a branch of the square root of (tr M)²−4 near A₀, and the corresponding ordered eigenvalues λ₊(M),λ₋(M). Put

    P₊(M)=(M−λ₋(M)I)/(λ₊(M)−λ₋(M)),
    P₋(M)=(M−λ₊(M)I)/(λ₋(M)−λ₊(M)).

Fix eigenvectors v₊,v₋ of A₀ for the ordered eigenvalues. The columns P₊(M)v₊ and P₋(M)v₋ remain independent and eigenvectors, giving S(M) continuously near A₀. If A,B near A₀ have the same trace, their ordered eigenvalues coincide. Hence C(B,A)=S(B)S(A)⁻¹ conjugates A to B and tends to I as A,B→A₀. It can be normalized to determinant 1 by the local square root of its determinant, though GL₂ conjugation already preserves SL₂.

Choose O' sufficiently small around X₀ that W(O') lies in the above regular semisimple chart and simultaneous conjugation of tuples of O' by matrices in a chosen sufficiently small identity neighborhood stays in O. Shrink the matrix chart so C(B,A) is always in that identity neighborhood for A,B in the chart. Since f(O') contains a disk around tr A₀, for B sufficiently near A₀ we find X∈O' with tr W(X)=tr B. Simultaneous conjugation by C(B,W(X)) stays in O and sends its word value to B. This proves local openness. ∎

## 2. Local lifting for independent single-word adjunctions

Let K be a base group with representation ρ₀:K→SL₂(C), and adjoin independent new variables x₁,…,x_m with one relation

    a = w(x₁,…,x_m),   a∈K.

This means the universal quotient of K*F_m by that equality. Suppose the natural representation of this adjunction has tr ρ₀(a)≠±2 and new tuple X₀. Every sufficiently close old representation ρ of K extends to the adjunction with new tuple arbitrarily near X₀: ρ(a) varies continuously in the finitely many old matrices specifying a, so the proposition solves the new equation locally. No smoothness of the old representation variety is required.

Several equations a_i=w_i(X_i) can be imposed simultaneously if each target is an old word and the new variable blocks X_i are disjoint. Apply the proposition separately and intersect the finitely many old neighborhoods. This does not cover coupled equations reusing new variables.

For a finite chain, every sufficiently nearby core representation extends through the chain arbitrarily near its natural representation. To check the quantifiers, start with a final neighborhood, choose a small enough penultimate neighborhood by the lifting assertion, then successively choose smaller preceding neighborhoods back to the core. Every representation in the final chosen core neighborhood lifts through these neighborhoods. Its size may shrink with the finite chain length and no continuous global choice of lifts is asserted.

## 3. Consequence for Springer finite-stage contraction

Assume countable H is the increasing union of such adjunction stages starting from a finitely generated core K, with natural faithful inclusion in SL₂(C), and all adjunction targets regular semisimple. Suppose some core trace tr ρ(g), g∈K, is nonconstant on every neighborhood of the natural K-representation.

If H satisfied Springer uniqueness, it would be perfect and have only the trivial and natural irreducible determinant-one representations of dimension at most two, with t=tr(g) rational by field-automorphism invariance. Every homomorphism H→SL₂(C) would have tr(g)∈{2,t}.

This restriction already holds at a finite stage by the countable polynomial compactness argument. Impose determinant and group multiplication equations with the additional equation z(tr X_g−2)(tr X_g−t)=1. No complex solution exists, so the ideal over Q is the whole ring: any proper ideal gives a countable characteristic-zero residue field embeddable in C. A finite inconsistent subsystem uses finitely many group elements and equations, all available at a finite stage. Every representation of that stage therefore has tr(g)∈{2,t}.

However the finite-chain lifting property for that stage extends every sufficiently nearby core representation. Nonconstancy supplies one with trace outside {2,t}, contradiction.

Thus an independent-variable adjunction chain cannot force Springer uniqueness from a deformable core, even if each adjunction can be realized rationally without unipotents and even if a word-map derivative is singular. Independent simultaneous batches give no escape. Genuinely coupled constraints, central target equations, or another rigidity mechanism are necessary.

The generic almost-law cyclic amalgams and rational finite-pattern four-word witnesses in the companion notes fall under this obstruction. They additionally have surjective relative Jacobian at their generic points (one block is a generic point of a dominant word map, and the other fixed factors act by translations). The openness argument needs no such extra differential condition.
