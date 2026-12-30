# Quantitative prime threshold for counterexample trace patches

30 Dec 2026. Necessary finite-stage condition, not a solution.

Let H be a proposed proper Zariski-dense Springer subgroup, and choose an anchor h in H with rational trace t>2 (replace a hyperbolic element by its square if needed). Suppose finitely generated K≤H contains h and is a degree-d trace patch: every complex d-dimensional representation of K has character at h among the sums of symmetric-power characters allowed by the dimension partitions.

**Claim.** For each prime p and each integer k≥1 such that
```
p^(k−1)(p+1)−1 ≤ d,
```
if K is relatively compact at p, then
```
v_p(t²−4) ≥ 2k.
```
In particular, K must have unbounded projection at every prime p≤d for which v_p(t²−4)<2.

Proof. A relatively compact subgroup of SL2(Q_p) preserves a Z_p-lattice: for instance, sum the translates of a fixed lattice, a sum lying in a bounded lattice and containing the fixed lattice. In a lattice basis, reduce K modulo p^k to act by permutations on the primitive rank-one direct summands P¹(Z/p^k). The cardinality is N=p^(k−1)(p+1). Over C the associated permutation module splits as the constant line plus an (N−1)-dimensional complement. Pad the complement by trivial modules to dimension d.

The resulting character at h equals d minus the number of projective points moved by h, hence is at most d. On the other hand the two real eigenvalues of h are λ,λ^(-1), λ>1. Each symmetric-power character of degree s+1 is Σ_{j=0}^s λ^(s−2j), which is ≥s+1, strictly so for s>0 (pair reciprocal terms). Thus the only allowed partition character ≤d is d itself. Every projective point is fixed by the reduction of h. A matrix fixing every direct summand must be scalar modulo p^k, by considering the spans of e1,e2,e1+e2. For the lattice-basis entries a,b,c,e of h, one has p^k | b,c,a−e. Since det h=1, t²−4=(a−e)²+4bc is divisible by p^(2k). QED.

**Consequence for construction.** Choose the least k_p≥1 with 2k_p>v_p(t²−4), for each prime with integral t (nonintegral trace already implies unboundedness). Any finite degree-d patch must have unbounded p-projection as soon as d≥p^(k_p−1)(p+1)−1. For all but finitely many primes k_p=1, so every p≤d except for a fixed finite exceptional set must occur in the denominator support of a generating set for K. Indeed if the generators were all integral at p in the original rational basis, the whole K would lie in SL2(Z_p).

This is a quantitative obstruction, rather than merely requiring eventual p-unboundedness of the union. The projective permutation argument accounts for arbitrary preserved lattices, and needs no lifting theorem for modular irreducibles. It still permits stages to invert progressively more primes. It gives no construction of finite patches in the necessary unipotent-free nondiscrete groups and no contradiction to such stages existing.
