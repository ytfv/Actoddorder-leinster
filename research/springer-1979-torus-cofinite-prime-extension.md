# Cofinite-prime torus overgroup criterion (30 Dec 2026)

This strengthens the finite-index split-torus criterion of `springer-1979-agent-algebra.md` in the quotient branch. It is a multiplicative overgroup theorem, not a proof that the representation hypothesis forces the required torus.

**Theorem.** Let H≤SL₂(Q) be Zariski-dense, dense in every SL₂(Q_p), with no nontrivial finite quotients. Suppose H contains T(W)={diag(w,w⁻¹):w∈W} for a subgroup W≤Q×. For a finite set S of primes put

    U_S={r∈Q×: v_q(r)=0 for every q∈S}.

If W∩U_S has finite index in U_S, then H=SL₂(Q).

The finite-index torus theorem is the case S=∅; this result permits arbitrary finitely many exceptional prime coordinates, in which W may have infinite index. Local density is essential for the full conclusion: the proper group SL₂(Z[1/l:l∉S]) for nonempty S contains T(U_S) and does not satisfy local density at the omitted primes.

## Proof

Use the two-torus and elliptic twist construction of the quotient agent-algebra note. Thus choose A∈H with A(∞)=1 and A(0)=K∈Q×\{1}, after rational diagonal conjugation. Let f(z)=(z−1)/(z−K). For t∈W the element h(t)=AT(t⁻¹)A⁻¹ multiplies f by t². Choose d∈Q× so that the smooth genus-one curve E_d: w²=d(x²−1)(x²−K), with identity O=(1,0), has a rational point P of infinite order, using the argument in the existing note. Put η=w/(x²−K); then η²=d f(x²). Fix a prime p∉S.

### Mixed local limit sequence

For each q∈S∪{p}, choose a descending sequence V_(q,j) of open subgroups of the compact local elliptic group E_d(Q_q) forming a neighborhood basis at O, with V_(q,0)/V_(q,j) a finite q-group. Such subgroups exist in the formal group neighborhood of the identity. If M_q is the order of the image of P in the finite quotient E_d(Q_q)/V_(q,0), then the order of the image of P in E_d(Q_q)/V_(q,j) divides M_q q^(a_(q,j)) for suitable nonnegative integers a_(q,j).

Choose a nonzero multiple m of every M_q (over q∈S∪{p}) such that Q=mP has finite nonzero x,η and x²∉{0,1,K}. This is possible because only finitely many points are excluded, whereas P has infinite order. For each j impose the congruences

    n_j ≡ 0 mod M_p p^(a_(p,j)),
    n_j ≡ m mod M_q q^(a_(q,j))   (q∈S).

Congruences with q∈S have identical right-hand side. For the pair with p and q, the gcd of the two moduli divides lcm(M_p,M_q), since p≠q and any unbounded local prime-power factor in one modulus can intersect only the fixed factor in the other. Our choice of m thus satisfies all compatibility conditions. The generalized Chinese remainder theorem yields an arithmetic progression of solutions, from which choose n_j positive and strictly increasing.

The distinct points n_jP converge to O in E_d(Q_p) and to Q=mP in each E_d(Q_q), q∈S. Discard finitely many exceptional points and finitely many initial points. Their x,η coordinates have constant q-valuations for each q∈S, since both limits at Q are nonzero and finite, and x² tends to 1 at p. Fix one remaining point to normalize both coordinates; then all normalized x ratios and η ratios are in U_S. The finite index condition and infinite pigeonhole give an infinite subsequence with pairwise ratios in W∩U_S. 

### Extracting a root group

Fix one point (x,η_x) in this subsequence, and take infinitely many other points (y,η_y) with y² distinct. Put X=x², Y=y², s=y/x∈W, t=η_y/η_x∈W, r=s²≠1. Then t²=f(Y)/f(X), so B_y=T(s)⁻¹h(t)∈H fixes X. Exactly as in the quotient agent-algebra proof, the elements B_y are projectively nonidentity. If no nonidentity unipotent fixes X, then its stabilizer is abelian, and all B_y must fix a second rational projective point Z distinct from X,0,∞,1,K. This would force the rational polynomial identity

    (rZ−1)(Z−K)(rX−K)(X−1)
      = (rX−1)(X−K)(rZ−K)(Z−1)

for infinitely many distinct r. At r=1/X the right side is zero and the left side nonzero. Thus a nonidentity unipotent fixes X. In the rational basis with first vector v_X=(X,1), its root parameter is some c≠0. The eigenvalue of B_y on v_X satisfies the existing calculation

    λ_y²=[Y(X−1)(X−K)]/[X(Y−1)(Y−K)].

Since Y→1 in Q_p, the reduced denominator of λ_y² is divisible by arbitrarily large powers of p. Conjugating the unipotent by B_y supplies root parameters cλ_y²; together with c, these generate a noncyclic root subgroup. By the previously proved noncyclic-root criterion (translation branch `springer-1979-noncyclic-root-criterion.md`), the stated local-density/no-finite-quotient hypotheses imply H=SL₂(Q). This uses classical rank-one arithmeticity with infinitely many units, not Wang's newer preprint.

## Scope

This theorem removes the need for W to control every prime coordinate: finite index in the subgroup supported away from finitely many primes is enough. It does not apply merely to W containing all m-th powers of Q× for m>1, which remains an infinite-index subgroup even after finitely many coordinates are omitted. Neither the representation uniqueness hypothesis nor the group-ring interpolation result has been shown to imply the strengthened torus richness. No full solution is claimed.
