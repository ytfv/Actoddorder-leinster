# A finite-index split-torus pivot via van der Waerden

30 December 2026. In the rational-image reduction of Springer 19.79, the Wang theorem, if accepted, reduces the gap to finding a nonidentity unipotent. The following finite-index torus criterion is independent of Wang's theorem.

Let H≤SL₂(Q) contain T(W) = {diag(t,t⁻¹):t∈W} for a finite-index subgroup W≤Q×. Suppose some A∈H has all four entries nonzero, and

    a=A11 A22,  b=A12 A21,  a−b=1,   a/b=k²

for a nonzero rational k. Replace k by its positive choice, k=m/n for positive coprime integers m,n. Necessarily k≠1.

**Claim:** H contains a nonidentity trace-two element.

Because Q×/W is finite, color the positive integers by their cosets. Van der Waerden's theorem supplies a monochromatic arithmetic progression x,x+d,…,x+(m+n)d with d>0. Put z=x, r=x+(m+n)d. Both r,z are of the same color, as are the two intermediate terms x+md and x+nd. Therefore

    t=r/z ∈ W,   t>1,
    s=(z+k r)/(r+k z)=(x+md)/(x+nd) ∈ W.

These parameters satisfy s=(1+kt)/(t+k), so ts−1=k(t−s). Direct expansion gives

    det(A T(t) − T(s) A)
      = (−a(t−s)²+b(ts−1)²)/(ts)
      = 0.

Since t−s=(t²−1)/(t+k) is nonzero and A11≠0, the matrices A T(t) and T(s) A are distinct. Both are determinant-one members of H. Consequently their quotient has determinant one, trace two (use det(I−B)=2−tr B for determinant-one B) and is not I.

This verifies the claim constructively, with the only external input the classical van der Waerden theorem. No assumption of continuity, congruence origin, or any distribution of the multiplicative characters of W is required.

The square condition is precisely an algebraic condition on the two paired rational directions of the split torus and their A-images. It is not a conclusion of local/Zariski density. In particular this does not establish the finite-index torus premise itself or the existence of an A with square a/b. The known unipotent-free finite-vector-orbit reduction gives a finite-index torus; this new argument shows that such a branch necessarily excludes all matrices with nonzero entries and square a/b in that torus basis. The unconditional existence gap in 19.79 remains open.