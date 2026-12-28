# Distinct-character elementary-abelian kernels: exact screen (2026-12-28)

## New group family

Let p,q be distinct odd primes with p | (q-1), let 2 <= k <= p-1, and choose k distinct nontrivial characters of C_p into F_q^*. Equivalently, choose distinct exponents e_1,...,e_k in {1,...,p-1} modulo p. Let V=(C_q)^k and let a generator c of C_p act diagonally by
  c(v_1,...,v_k) = (lambda^{e_1}v_1,...,lambda^{e_k}v_k),
where lambda in F_q^* has order p. Put H=V semidirect C_p.

The action is faithful, semisimple, and fixed-point-free: every eigenvalue has exact order p and is not 1.

## Exact normal-subgroup classification

For N normal in H, put W=N intersect V. Then W is C_p-invariant. Since the k eigenvalues are pairwise distinct, every invariant F_q-subspace is a sum of eigenspaces: the spectral projection onto each eigenspace is a polynomial in the diagonal action operator, so it preserves W. Hence W is exactly one of the coordinate subspaces, with order q^j for some subset of j coordinates.

The image of N in H/V ~= C_p is either trivial or all of C_p. If it is trivial, N=W. If it is all of C_p, choose x in N mapping to c. For every v in V, normality gives [v,x] in W. Modulo W, conjugation by x induces the same action as c, so (c-1)V is contained in W. Since no eigenvalue is 1, c-1 is invertible on V; hence W=V and N=H. Thus the full normal-subgroup list is: all 2^k coordinate subspaces of V, plus H.

Consequently,
  |H| = p q^k,
  s(H) = (1+q)^k + p q^k.

This also confirms there are no omitted graph-type normal subgroups.

## Cyclic correction and exact equation

If n is odd and gcd(n,pq)=1, then gcd(n,|H|)=1. Goursat's lemma therefore gives
  s(H x C_n) = s(H) sigma(n),
  |H x C_n| = p q^k n.
The exact Leinster equation is
  ((1+q)^k + p q^k) sigma(n) = 2 p q^k n,
or
  sigma(n)/n = 2 p q^k / ((1+q)^k + p q^k).

No approximation or floating-point arithmetic is involved.

## Bounded exhaustive search

Search bounds: p,q odd primes below 2,000; k in {2,3}; k <= p-1; p divides q-1; p q^k <= 38,000,000. For each admissible (p,q,k), every odd n with 1 <= n <= floor(38,000,000/(p q^k)) and gcd(n,pq)=1 was checked.

Exact implementation method: construct sigma(n) for all n up to 258,503 by the divisor-sum sieve sigma(n)=sum_{d|n}d, then compare the two integer sides directly. The largest possible n-bound is 258,503, attained at (p,q,k)=(3,7,2).

Results:
- admissible parameter triples: 412;
- correction integers tested after oddness and gcd filtering: 168,337;
- largest correction bound: 258,503;
- exact Leinster identities: 0.

This is exhaustive only for the stated prime and k ranges and the total-order cutoff. It is not a universal nonexistence result.

## Mathematical obstruction and next step

The normal-subgroup calculation is clean, but the one-complement cyclic correction equation had no solutions in the tested box. This is materially different from the earlier one-character scalar action: the kernel has several distinct nontrivial eigenspaces and its invariant-subspace lattice has 2^k members.

Next, investigate complements E=(C_p)^r acting through several independent characters on V=(C_q)^k, or iterated semidirect products in which a second complement acts on the first module. The main issue will be to classify invariant subspaces and normal subgroups when character multiplicities or kernels overlap; do not use a product formula until that classification is proved.
