# Geometric obstruction
Let z_1,...,z_n be roots counted with multiplicity, centered so sum z_i=0. The CA condition at order n-1 forces 0 to be a root. At order n-2 the normalized derivative is x^2 - sum z_i^2/[n(n-1)]. Thus a root w satisfies n(n-1)w^2=sum z_i^2.

If R=max |z_i|>0 then |w|<=R/sqrt(n-1). If all nonzero roots have modulus at least r>R/sqrt(n-1), necessarily w=0 and sum z_i^2=0. More generally if the squared roots lie in a common open half-plane, ignoring zero, their sum cannot vanish; hence a nonzero root must lie within R/sqrt(n-1). This gives a necessary radial spread for such configurations.

For real roots with exactly three distinct values 0,a,b, let multiplicities be c,A,B. Centering gives Aa+Bb=0. Then sum z_i^2=A(A+B)a^2/B. If w=a, n(n-1)=A(A+B)/B <= (n-1)(n-2), impossible since B>=1 and A+B<=n-1. Similarly w=b is impossible; w=0 is impossible by positivity. This argument also holds for complex collinear roots by rotation. Known special case, no novelty claim.

## Literature and next target
Marashdeh https://arxiv.org/abs/2608.14726 excludes fewer than three recycled roots via descent sets. Need arbitrary witness assignments; neither the radial estimate nor descent-set positivity alone handles complex cancellations. The full conjecture remains open. No Lean verification.
