# Fixed-length conjugacy criterion for the real-discrete slice

This is a weaker sufficient geometric condition in a restricted case, not a proof of the single-place cusp lemma. The missing implications from full Springer uniqueness are made explicit.

Let H≤SL₂(Q) be the hypothetical actual group, S a finite prime set, Λ=H∩SL₂(Z[1/S]) infinite Zariski-dense and real-discrete. Assume the complementary projection H→G^S=∏'_{q∉S}SL₂(Q_q) is dense (restricted product at SL₂(Z_q)). This is the actual minimal-support complementary-density condition, not merely density in each finite local factor. Λ is the preimage of K^S=∏_{q∉S}SL₂(Z_q).

Fix a real hyperbolic λ∈Λ and suppose that the elements of its H-conjugacy class which lie in Λ form finitely many Λ-conjugacy classes. For example this holds if injectivity radius on Λ\H² is proper (tends to infinity outside compact subsets): every closed geodesic of length ≤ℓ(λ) lies entirely in the compact sublevel set of injectivity radius ≤ℓ(λ)/2, and choosing an axis point over that compact set puts a conjugate in a bounded displacement set, finite by discreteness. This criterion does not follow from real discreteness alone.

## 1. Exact exterior centralizer consequence

Write T=C_{SL₂}(λ), a rational one-dimensional torus, and W=H∩T(Q). For every t∈T(Q), its exterior left coset K^S t is open in G^S. Choose actual h_t∈H projecting into it. Since t centralizes λ and λ is exterior integral, h_t λ h_t⁻¹∈Λ.

By the finite conjugacy assumption there are finitely many such representatives h_j, with exterior h_j∈K^S t_j, such that for each t
```
h_t λ h_t⁻¹ = γ h_j λ h_j⁻¹ γ⁻¹,    γ∈Λ.
```
Thus h_t=γ h_j w with w∈W, and exterior K^S t=K^S t_j w. Both t and t_j w lie in T; their quotient belongs K^S∩T. Hence the exterior valuation image of T(Q) is covered by finitely many translates of the valuation image of W.

This argument is unaffected by a rational change of eigenbasis: use conjugated compact opens M⁻¹ SL₂(Z_q) M. Any diagonal matrix in such a compact group has unit eigenvalues, and outside finitely many primes the compact opens are standard. There is no need to omit these finitely many additional primes from the valuation quotient, although omitting them gives weaker statements.

## 2. Split λ: finite projection index, not automatically finite torus index

If λ is rational split, diagonalize it and write W⁺ for its positive eigenvalue subgroup (index at most two in the eigenvalue group W). The preceding proof gives π_out(W⁺) finite index in the direct sum Z over q∉S (every valuation vector realized by a positive rational t). Put U_S=positive rational units supported on S. W⁺∩U_S is exactly the positive diagonal centralizer subgroup in Λ (with the conjugated exterior compact opens; those compact-open unit conditions can remove only finite index from U_S). Thus it has rank one: discreteness of Λ means its log eigenvalues form a discrete subgroup of R, and the infinite-order λ² gives a nontrivial subgroup. More precisely any needed compact-open condition at finitely many exterior primes on rational diagonals with unit eigenvalues has finite index in U_S, so the rank statement still holds for W⁺∩U_S.

The exact sequence
```
0 → U_S/(W⁺∩U_S) → Q_{>0}*/W⁺ → (⊕_{q∉S} Z)/π_out(W⁺) → 0
```
shows Q_{>0}*/W⁺ is finitely generated of rank |S|−1.

**If |S|=1**, the quotient is finite, so H contains a finite-index subgroup of the full positive rational split torus. The earlier unconditional finite-index torus/mixing-matrix theorem (or the finite-index super-sparse theorem with P empty) gives a nonidentity unipotent in H, contradicting NIU. This is a precise one-prime conditional cusp bridge. If |S|=0 no infinite-order rational split λ can be integral at all primes.

**For larger S**, this gives only a finite-corank torus, not the cofinite-prime full unit subgroup required by the earlier theorem. In particular W⁺ can be a graph of arbitrary weights on the exterior valuation lattice into the omitted coordinates. One must not silently replace finite index of the projection by finite index of W⁺∩U_out.

The gap is genuine at the elementary multiplicative level: fix a prime p₀ and choose integer weights w_p recursively with w_(p₀)=1 so W=ker(Σw_p v_p) projects isomorphically onto all outside-p₀ valuations but contains no positive x,y with x+y=1. At each finite prime stage S, the nondegenerate positive S-unit equation has finitely many solutions by Evertse–Schlickewei–Schmidt. For newly supported solutions at least one of the newly assigned prime's valuations is nonzero, hence simultaneous weight-zero for x,y forbids at most one integer choice for that weight. Avoid the finite set. Earlier solutions remain excluded and every rational solution has finite support. This example only refutes a naive finite-corank additive/pigeonhole inference, not a full torus-generation theorem.

## 3. Nonsplit λ

If λ has real quadratic eigenfield L, then T(Q)=L^{(1)}=norm-one elements. Exterior valuations are indexed by split rational primes q∉S, with opposite valuations at the two primes of L. Inert or ramified torus factors are compact. The valuation image of T(Q) has finite index in the full direct sum over split exterior primes: by Hilbert 90, α=u/ū realizes the difference of the two valuations of any u∈L*, and principal fractional ideals have finite index in the full ideal group (class number finite). Thus the same finite-conjugacy proof gives W virtually surjective on that exterior split valuation lattice.

Its kernel is contained in the norm-one S-unit group, rank 1+#split primes in S by the S-unit theorem, up to finite compact-open conditions. Λ's real-discrete centralizer kernel has rank one. Consequently T(Q)/W has finite-free rank #split primes in S (up to finite torsion), in particular W has finite index in the full norm-one torus if none of S splits.

This still does NOT imply unipotents by the known split-torus argument: a real quadratic anisotropic Q-torus has no rational eigenline, and its two eigenlines are automatically Galois paired. The rational projective partner-map contradiction used for the split torus cannot just be transplanted. A separate generation theorem for sufficiently large norm-one tori, or another finite-index criterion, would be needed.

## 4. Why finite conjugacy is still missing

Full Springer uniqueness controls finite-dimensional abstract H representations. The permutation module of the H-conjugacy class of λ is infinite-dimensional; its Λ-invariant class functions encode the relevant Λ-conjugacy orbits. There is no reason from uniqueness alone for this module to be a direct sum of finite-dimensional modules. Virtual representations of Λ distinguishing its classes need not extend to H. A finite number of bounded-length geodesics follows from proper injectivity radius, but real-discrete infinite-type first-kind surfaces can have infinitely many equal-length geodesics, and dense commensuration does not presently establish properness of injectivity radius.

Thus even the above finite-conjugacy condition is additional, and for general S or nonsplit λ its torus consequence needs more. No unconditional rational single-place cusp lemma proved.
