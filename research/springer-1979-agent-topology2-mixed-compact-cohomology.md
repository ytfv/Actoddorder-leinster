# Compact-support duality of finite-stage mixed quotients and the end obstruction

This is complementary to the L² harmonic vanishing note. It is an ordinary compact-support statement, not an L² Betti computation. It further explains why compact-support Euler characteristic arguments need information about ends before they can force trace flexibility.

Let K be torsion-free and discrete in a finite product of real/finite SL₂ factors. Let X be the corresponding product of H² (if real) and the locally finite Bruhat–Tits trees. Its dimension d is twice the number of real factors plus the number of trees. In our rational problem at most one real factor occurs. For any finite-dimensional K-module V over a characteristic-zero field, the quotient has
```
H_c^k(K\X,V) ≅ H_(d−k)(K, D_X⊗V),
D_X=H_c^d(X,Q),
```
with the natural diagonal coefficient action (choose conventions for left/right modules).

Proof: use a locally finite K-equivariant CW decomposition of X with proper free cell action (equivariant triangulation of the product if needed). Compactly supported cellular cochains upstairs with coefficients V form a bounded complex of free K-modules (cell orbit decomposition, with the diagonal coefficient action untwisted on each free orbit). Its termwise coinvariants give precisely compactly supported cochains on the quotient with the corresponding flat local system, by summing over each cell orbit. Since the terms are projective, these also compute derived coinvariants. The derived tensor spectral sequence has terms Tor_p^{QK}(Q,H_c^q(X,V)), total degree q−p. Compact cohomology of H² is concentrated degree 2; for an infinite locally finite tree it is concentrated degree 1; compact-support Künneth gives concentration degree d in their finite product. Upstairs V is a constant coefficient vector space, H_c^d(X,V)=D_X⊗V equivariantly. The spectral sequence therefore collapses to the claimed identification. Finite torsion can be handled after Selberg finite-index passage or rational weighted cell conventions.

In particular if cd_Q(K)≤c, then H_c^k(K\X,V)=0 for k<d−c. For virtually free K after finite-index free passage, d≥3 (real plus at least one tree) gives H_c¹=0 for every symmetric power V_n, irrespective of trace flexibility of K itself. If d≥4, H_c² also vanishes. The exact sequence of compact support versus end germs
```
H_c^1(M,V) → H^1(M,V) → H^1_infinity(M,V) → H_c^2(M,V)
```
therefore injects ordinary degree-one cohomology into cohomology at infinity in the first case, and identifies them in the second. These end groups may be finite- or infinite-dimensional; local factor density does not determine them by this computation.

This shows even in a hypothetical virtually free minimal mixed discrete stage (which has ordinary trace-changing deformations), compact-support H¹ detects none of them. The entire degree-one issue can reside at infinity. Summing Euler characteristics of finite exhaustions or using compact-support duality cannot be substituted for an actual argument about restriction to end neighborhoods. The identification also uses the infinite-dimensional dualizing/Steinberg-type module D_X, not a finite-dimensional irreducible Sym^n. Springer uniqueness in finite-dimensional degrees does not by itself control its group homology.

No vanishing/nonvanishing of ordinary H¹ in the nonfree residual slices, and no finite-index membership conclusion, is established.
