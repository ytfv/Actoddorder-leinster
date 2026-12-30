# Integral cyclic-coset interpolation implies exact membership

30 December 2026. Partial unconditional criterion for the interpolation route, not a solution to 19.79.

**Proposition.** Let H≤SL₂(Q), h∈H infinite-order semisimple, g∈H fixed, and X∈SL₂(Q). Suppose that for arbitrarily large positive integers N there exists a finitely supported integer family (c_k) indexed by k∈Z such that

    Σ_k c_k=1,
    Σ_k c_k Sym^j(g h^k)=Sym^j(X) for every 1≤j≤N.

Then X∈g<h>⊆H. No bound on support size is needed.

**Proof.** Multiply each equality on the left by Sym^j(g^-1). In degree 1, g^-1 X is in the linear span of powers of h and hence commutes with h. Over the at-most-quadratic eigenvalue field F of h, use one basis simultaneously diagonalizing h and g^-1 X: these become diag(u,u^-1) and diag(v,v^-1), with u,v∈F^×. This is possible because h has distinct eigenvalues; semisimple infinite order excludes a repeated ±1 eigenvalue. Taking highest-weight entries of Sym^j gives Σ_k c_k u^(kj)=v^j.

Exclude finitely many prime ideals P of F where u or v is not a unit. This finite set depends only on h and X, not N or its support or coefficients, as u,v fixed and coefficients integral. Fix any remaining P and any positive n with u^n=1 in the residue field. Choose an available N≥n and its interpolant with all coefficients integral. Reduce the scalar identity at j=n; there is no need to reduce the change-of-basis matrix. Every power u^(kn) is 1 mod P, including negative k, so augmentation one gives v^n=1 mod P. Consequently for every positive n and every good P, u^n≡1 mod P implies v^n≡1 mod P.

Theorem 1 of C. Corrales-Rodrigáñez and R. Schoof, *The Support Problem and Its Elliptic Analogue*, Journal of Number Theory 64 (1997), 276–290, proves exactly that for nonzero elements of a number field this implication for all n and almost all P forces v to be an integral power of u. Primary article: https://blogs.mat.ucm.es/ccorrale/wp-content/uploads/sites/60/2021/05/support.pdf . Thus v=u^m for some integer m, hence g^-1 X=h^m and X∈H. QED.

This pinpoints why the rational sharpness example in research/springer-1979-sparse-interpolation-sharpness.md does not transfer to integer coefficients: all its interpolants lie in one fixed coset of one fixed cyclic group, so arbitrary-degree integral interpolation there would yield its excluded unipotent. The full group-ring span theorem only guarantees integral interpolants with unrestricted support. To close via this result, one needs to extract a fixed cyclic coset supporting interpolation in unbounded degree. Nothing established so far forces such localization, and this criterion is not a full proof.