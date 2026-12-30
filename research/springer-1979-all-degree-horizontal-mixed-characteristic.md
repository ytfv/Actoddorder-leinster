# All-degree anchored integral horizontal representation schemes and mixed-characteristic obstruction

Let H be the rational Springer image satisfying the hypotheses recorded in the checkpoint: H ≤ SL₂(Q), Zariski dense, and each degree d>0 has exactly the expected absolutely irreducible complex representation S_d=Sym^{d−1} of the natural representation. Assume the previously established simultaneous integral augmentation-span lemma (commit 36c46e3d): for d≥2, span_Z{S_d(h)−I:h∈H}=M_d(Q).

This note extends the degree-two horizontal scheme result (0a359b4a) to every irreducible degree and gives a scheme-theoretic obstruction valid over arbitrary mixed-characteristic rings, rather than just characteristic-zero fields or congruence lifts of bounded matrix entries. It does **not** establish existence of a unipotent in H.

## 1. Anchored scheme and its exact horizontal quotient

Fix d≥2, and a tuple a=(a₁,…,a_{d²}) of elements of H for which S_d(a_i) are a Q-basis of M_d(Q). Such a tuple exists by Burnside's theorem. Write δ for the nonzero rational determinant of the d²×d² matrix whose columns are the vectorized S_d(a_i).

Let B_d be the universal integral coordinate ring for maps H→SL_d, with matrix coordinates X_h, the relations X_e=I, X_gX_h=X_{gh}, det X_h=1. Put Δ=det(vec X_{a₁},…,vec X_{a_{d²}}), and R=B_d[1/Δ]. More generally one may take any anchor tuple a, even if its natural δ is zero.

Let J be the kernel of the canonical composite R→R⊗Q→(R⊗Q)_red. Then

    J={r∈R : n r^m=0 for some n∈Z\{0}, m≥1}.

**Theorem.** If δ≠0 then

    R/J ≅ Q[PGL_d].

If δ=0 then R/J=0.

**Proof.** Over C, the Δ≠0 locus consists exactly of representations whose chosen matrices span the full matrix algebra. Every such representation is irreducible by the existence of invariant-subspace block-triangular matrices otherwise. By the hypothesis every one is conjugate to S_d. Conjugation on M_d has determinant 1: for P∈GL_d, left multiplication by P and right multiplication by P⁻¹ have determinants (det P)^d and (det P⁻¹)^d. Consequently all conjugates give Δ=δ. If δ=0 there are no complex points of Spec(R), whence R⊗Q is the zero ring: a nonzero such ring would have a maximal ideal, with countable residue field embedding into C (R is countably generated). If δ≠0, evaluation in the universal conjugated S_d gives a ring map F:R→Q[PGL_d]. Its kernel is J by the same countable-field argument applied after localization at a nonnilpotent function. Indeed every complex point comes from a conjugating PGL_d(C)-element, and the target is reduced and torsion-free.

To establish surjectivity *integrally*, write qI as an integer linear combination of S_d(h)−I for each q∈Q, using the integral augmentation-span lemma. Evaluating the corresponding universal combination gives qI, so every rational scalar is already in F(R). Likewise each rational matrix unit E_ij is such an integer combination. Evaluating yields all coefficients of the conjugates of E_ij. These generate Q[PGL_d], since the latter is the affine algebraic group Aut_Q-alg(M_d), a closed subvariety of GL(M_d), and inverse determinants on this image are identically 1. This proves surjectivity and the assertion.

In particular the horizontal quotient does not depend on the anchor once δ≠0, and is the *whole orbit scheme* rather than only its trace algebra.

## 2. Arbitrary commutative rings and finite certificates

If A is an arbitrary unital reduced Z-torsion-free ring, and ρ:H→SL_d(A) has Δ(ρ) invertible, then necessarily δ≠0 unless A is the zero ring; A must be a Q-algebra, and ρ is the conjugation of S_d by a PGL_d(A)-point (no lift to GL_d(A) is asserted). This follows by the universal factorization through R/J, since n r^m=0 implies r=0 in such A.

The conclusion that A is a Q-algebra remains true even without reducedness, provided A is Z-torsion-free. Indeed A_red is again Z-torsion-free: if n x is nilpotent then x is nilpotent. The reduction of Δ remains invertible. Thus each p becomes a unit in A_red and hence a unit in A, since an inverse modulo a nil ideal lifts to an actual inverse. Only the conjugation statement is made modulo the nilradical in this generality.

There is a stronger uniform bounded-characteristic conclusion in the opposite direction. Fix a prime p and an anchor tuple a.

**Claim.** There exists a finitely generated subgroup Γ≤H containing a and an integer k≥0 such that, for every local commutative ring A with p in its maximal ideal and every ρ:Γ→SL_d(A) satisfying Δ(ρ)∈A^×, one has p^k=0 in A. Thus in particular no such anchored representation exists over a characteristic-zero local ring with residue characteristic p, nor over Z/p^r for r>k.

If δ=0, the theorem gives 1∈J and hence an integer n≠0 with n=0 in R; apply the argument below without a factor pb−1. For δ≠0, choose b∈R mapping to 1/p under F. Then pb−1∈J, so for some nonzero integer n and m≥1,

    n (p b−1)^m = 0 in R.

Write n=p^k s, where p∤s. As b is a finite polynomial in the X_h coordinates and Δ⁻¹, the displayed identity is an actual ideal-membership identity involving finitely many of the defining multiplication, determinant, and Δ-inversion relations of R. Let Γ be generated by a and all the elements used in this finite derivation (including their products appearing in the relations). Every anchored representation of Γ in any A satisfies the same polynomial identity, by evaluating all those matrix coordinates and Δ⁻¹. At a local A with p in the maximal ideal, both s and pb−1 are units. Canceling them yields p^k=0. The proof applies unchanged to any algebra in which p belongs to the Jacobson radical and all integers prime to p are invertible, and does not require Noetherianity, completeness, domains, or any bound on entries.

Equivalently, in the universal anchored scheme every local ring at a point of residue characteristic p has bounded characteristic p^k, where k can be chosen uniformly in the point for a fixed p,d,anchor. Thus an absolutely irreducible characteristic-p representation of H, whose matrices span the full algebra (as occurs over algebraically closed fields by Burnside), always has a finite anchor and a finite-stage certificate obstructing its arbitrary-depth lifts even to ramified or non-Noetherian characteristic-zero coefficient rings. In contrast, local rings of a horizontal characteristic-zero point necessarily have all primes invertible once torsion-free.

## 3. Exact limitation

This gives a qualitative improvement in scope over the earlier trace-discrepancy obstruction (419aa01c and 6af55ea5): all-degree irreducible horizontal orbit rings and a finite characteristic bound over *arbitrary* local bases, including torsionful and nonreduced rings. It does not show that any irreducible characteristic-p map admits arbitrary-depth lifts. Indeed the vertical components may genuinely consist entirely of bounded characteristic. Nor does it produce rational root elements in H. All finite-dimensional representation identities obtained here are constraints on outgoing maps, not actual incoming rational matrix membership. A proof must still bridge that step or construct a full counterexample.