# Direct determinant equations for transvection synthesis

Status: exact algebraic conditions for a short root-word collision, no solution under actual H. This follows the requested direct determinant/Bezout attempt.

Write v=v_n=(1,n)^T and T_u(k)z=z+k det(u,z)u for any nonzero rational vector u. If u=fv for f in the fixed alphabet subgroup F, then T_u(k)=f W_n(k) f⁻¹. The same applies to any evaluated short coset representative u=Xv, with coefficient radius controlled under a bounded number of products. Nontrivial relations in these conjugate root groups yield actual short alternating relations after expansion and cyclic reduction.

## 1. Exact two-variable integer determinant equation

For rational vectors u,w set
  a=det(v,u), b=det(v,w), c=det(u,w).
Direct expansion gives
  det(v,T_u(k) T_w(l) v)=−(a²k+b²l+abc kl).
Thus a collision after two transvections with integer parameters k,l requires
  (ac k+b)(bc l+a)=ab.                            (1)
This factorization is exact over Q. After clearing denominators it is a divisor/congruence equation in integers, rather than just a linear Bezout problem.

For example if a,b,c are nonzero and |ac|≥2|b|, |bc|≥2|a|, |c|>2, then (1) has no solution with nonzero integer k,l: the absolute left hand side is at least |ab|c²/4>|ab|. This gives an elementary obstruction in the large-determinant regime. In a full short F-block relation one needs a more general word, but the two-variable shortcut is already obstructed even when a,b are relatively prime.

More generally an r-root product has the precise multiaffine expansion
  det(v,T_(u_r)(k_r)⋯T_(u_1)(k_1)v)
  = Σ_{∅≠I={i₁<⋯<i_s}}
      (∏_{i∈I} k_i) det(v,u_(i_s))
        det(u_(i_s),u_(i_{s−1}))⋯det(u_(i₁),v).
Its linear part is −Σ k_i det(v,u_i)^2. A Bezout relation among the determinant levels does not solve the higher cross terms, which are products of intermediate pairwise determinants. Omitting them is not justified by arbitrary choice of large integer parameters.

Conjugating a root vector by another root operation gives the elementary determinant update
  det(v,T_w(l)u)=a−lbc.
This is the relevant integer Euclidean-type move. It is not ordinary addition by b: the available increment is the product bc, and when the pair determinants are large every nonzero such move can increase size. Distinct-vector Bezout alone therefore supplies no descent.

## 2. A single reciprocal-unit determinant pair would suffice

If two distinct formal projective cosets with short representatives evaluate to nonparallel u,w such that det(u,w)=±1/M for an integer M≥1, then there is already a nontrivial short relation. In the determinant-one basis (u,w/det(u,w)), the root elements T_u(1), T_w(M²) become U(1),V(−1). Their product has order six:
  (T_u(1) T_w(M²))^6=I.
In the abstract free product F*Z, the two underlying conjugates of the infinite cyclic factor have distinct fixed vertices in its Bass–Serre tree (distinct cosets, with normalizer of the cyclic factor itself). Nonidentity elements in those conjugate cyclic groups generate their free product by tree ping-pong because the edge stabilizers are trivial. Thus the displayed product-power of nonzero conjugate powers is a nontrivial formal kernel word. Expansion and cyclic reduction grow maximum F-syllable length by at most a fixed factor.

This is a concrete root-synthesis target, but no such reciprocal-unit determinant pair is constructed. For fixed short F matrices, pair determinants are quadratic in n, or linear when the relative matrix is lower triangular; NIU excludes the nontrivial constant case. Multiple-layer words remain the unresolved part. The signed-rank criterion is substantially more flexible because it can use arbitrary finite levels, not merely a reciprocal unit.

## 3. Full Springer supplies an exact linear identity but not yet a word operation

The established Z[H]=M₂(Q) gives finitely many f_i∈H and integers c_i with
  Σ c_i f_i=E₂₁.
Choose one fixed F containing them. Uniformly for every integer n,
  Σ c_i f_i v_n=e₂,
  Σ c_i det(v_n,f_i v_n)=1.
The same matrix-span argument applies to each fixed Sym^d(H): the rational absolutely irreducible representation, no finite quotient and divisibility yield Z[Sym^d(H)]=M_{d+1}(Q). Thus for finitely many selected degrees one can get analogous fixed signed tensor-moment identities, even spanning e₂^⊗d from f_i v_n tensors.

But the identities are sums of vectors or operators, not group products. In particular the exact two-root formula (1) shows why an additive cancellation of determinant coefficients does not by itself annihilate the higher mixed terms from a root product. Higher-degree tensor identities remain linear identities in the representation algebra; powers of one unipotent do not realize arbitrary polynomial combinations of its nilpotent powers as group elements. Prior all-degree integral interpolation countermodels in free NIU groups also rule out relying on the span property alone.

Full uniqueness gives finite trace pinning for actual H-word tuples, but no equation currently identifies the needed mixed determinant products of external-shear words with those pinned traces. The projective stabilizer/valuation cocycles likewise do not provide integer parameters solving these multiaffine determinant equations. A genuine extra commutator or group-word identity forcing such a solution remains missing; no collision or unipotent is claimed.
