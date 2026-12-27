# Coprime products of two Frobenius blocks: exact screen (2026-12-27)

## Structural family

For odd primes p<q with p | (q-1), choose a faithful embedding C_p -> Aut(C_q), and put F(p,q)=C_q semidirect C_p.

Because the action is faithful and both factors have prime order, the normal subgroups are exactly 1, C_q, and F(p,q): if N intersect C_q is trivial, its projection to C_p either is trivial or gives a graph C_p -> C_q, and the latter homomorphism is trivial since p != q; if N contains C_q, its image in F/C_q ~= C_p is either trivial or all. Hence
  |F(p,q)|=pq,  s(F(p,q))=1+q+pq.

For two such blocks F1,F2 with gcd(p1 q1,p2 q2)=1, every normal subgroup of F1 x F2 splits. Indeed Goursat's common quotient is a quotient of both factors; any nontrivial quotient of F(p,q) has order p, q, or pq, so the two blocks have no common nontrivial quotient when their orders are coprime. Thus
  s(F1 x F2)=s(F1)s(F2),
  |F1 x F2|=p1q1p2q2.

Appending a cyclic C_n with gcd(n,p1q1p2q2)=1 gives the exact equation
  sigma(n)/n = 2 p1q1p2q2 / ((1+q1+p1q1)(1+q2+p2q2)).

## Exact bounded search

Enumerated every pair of odd primes p<q<2000 with p|(q-1): 271 Frobenius blocks. Considered every unordered pair of blocks whose orders are coprime: 31,629 pairs. For each pair, tested every odd n>=3 with n <= floor(38,000,000/(p1q1p2q2)) and gcd(n,p1q1p2q2)=1. The largest n-bound was 32,900; total odd correction values scanned before the coprimality filter was 369,590.

For each candidate, computed sigma(n) by an exact divisor-sum sieve and compared reduced fractions by integer cross multiplication. **No exact identities** were found. The search is exhaustive for this specified prime box and total-order cutoff, not beyond it.

## Benchmark cross-check

Also paired the already-known Brunault block A=C_127 semidirect C_7 (order 889, s=1017) with each eligible F(p,q) in the same prime range, requiring coprime block orders. This gave 482 possible blocks and 4,937 odd correction integers in the corresponding order-bounded ranges. No exact cyclic correction identity was found. This is only a cross-check; the Brunault example is not a discovery here.

## Status and obstruction

This route gives a clean coprime-product theorem for two prime-by-prime Frobenius blocks, but no new example. The exact abundancy targets for the tested pairs did not occur among the admissible cyclic abundancies. No infinitude mechanism emerges: even a successful isolated pair would still need a repeatable block construction and a proof that all later factors remain coprime and preserve the exact ratio.

Next materially different avenue: search products of richer blocks whose normal-subgroup sums are not just 1+q+pq (for example rank-two elementary-abelian kernels with irreducible/completely reducible complement actions), then test whether two block ratios or one block plus an odd cyclic correction can multiply to 2. The higher-module normal-subgroup classification must be derived before using its arithmetic.
