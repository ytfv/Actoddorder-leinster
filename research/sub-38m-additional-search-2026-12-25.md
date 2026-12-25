# Sub-38-million odd-order search: additional product and ZM families

Date: 2026-12-25

## Objective and baseline

The target is an odd-order Leinster group of order strictly less than
38,000,000. The current repository candidate has order 38,886,939, so this
search is intended to beat it.

All arithmetic below uses an exact divisor-sum sieve through 38,000,000.
A hit is accepted only when the exact integer equality holds and the
coprimality conditions needed for the normal-subgroup product formula hold.
No search below is a universal nonexistence result.

## 1. Products of two and three odd Frobenius groups

For distinct odd primes p<q with p | (q-1), let
F(p,q) = C_q ⋊ C_p with faithful action. Its normal subgroups are
1, C_q, and F, so
D(F)=1+q+pq.

For a direct product of such factors, with pairwise disjoint prime supports,
D is multiplicative. A further cyclic factor C_n splits by Goursat if n
avoids the complement primes: the centers of the relevant normal quotients
of F(p,q) are p-groups. Thus the exact correction condition is
sigma(n)/n = 2 product_i(p_i q_i) / product_i(1+q_i+p_i q_i),
with n odd and gcd(n, product_i p_i)=1. Prime divisors q_i may occur in n.

Two-factor screen:
- enumerated all F(p,q) with p q <= 38,000,000/21;
- checked every pair with disjoint prime supports and total core order below
  38,000,000;
- checked every admissible odd cyclic correction n by exact sigma equality;
- found no hits.

Three-factor screen:
- enumerated all F(p,q) with p q <= 38,000,000/441, which is a safe
  bound because each of the other two factors has order at least 21;
- checked every triple with pairwise disjoint prime supports and every
  admissible odd cyclic correction;
- 2,302 triples passed the core-order and disjoint-support checks;
- found no hits.

## 2. Rank-two modules combined with Frobenius factors

### 2a. Fixed-point-free scalar module

For H=(C_q)^2 ⋊ C_p, with p,q odd primes, p | (q-1), and scalar
action of exact order p, every subspace of (C_q)^2 is invariant. Hence
D(H)=1+q+2q^2+p q^2.

The search enumerated 928 admissible rank-two cores and combined them with
Frobenius factors C_s ⋊ C_r, requiring disjoint prime supports and total
core order below 38,000,000. It checked exact cyclic corrections with the
Goursat-required exclusion of the complement primes. There were 7,619
admissible core pairs; no hit was found.

### 2b. Split-eigenspace module (a different action)

Let H=(C_q)^2 ⋊ C_p, where the action is diagonal with eigenvalues 1 and
lambda, with lambda of exact order p. The invariant subspaces of the
module are exactly 0, the two eigenspaces, and the whole module. The
normal subgroups projecting onto C_p contribute one additional subgroup
of order p q, namely the nontrivial eigenspace extended by the complement.
Thus
D(H)=1+2q+q^2+p q+p q^2.

An exact screen of 518 such cores, with odd cyclic corrections coprime to
p q and total order below 38,000,000, found no hit. Combining these cores
with Frobenius factors produced 7,619 admissible core pairs and no hit.
The correction was required to avoid p and q for this split-eigenspace
case because the fixed eigenspace can survive in centers of normal
quotients.

A pair of split-eigenspace cores produced no denominator-admissible
correction under the same order bound.

## 3. Arbitrary action order for a prime cyclic kernel

This extends the prime-image search. Let q be an odd prime, let n be odd
with gcd(q,n)=1, and choose an automorphism of C_q of exact order d>1,
where d | (q-1) and d | n. Put h=n/d. The action is fixed-point-free.
The normal subgroups are:
- W x K for W <= C_q and K <= C_h;
- C_q semidirect K for subgroups K <= C_n not contained in C_h.

Therefore
D(C_q ⋊ C_n)
 = (q+1)sigma(h) + q(sigma(n)-sigma(h))
 = sigma(h) + q sigma(n).

If a cyclic correction C_k has gcd(k,qn)=1, Goursat gives splitting and
the exact equation is
sigma(k)/k = 2 q n / (sigma(h)+q sigma(n)).

The exact search covered:
- 9,091,794 core parameter cases (q,d,h) with q n < 38,000,000;
- all odd d>1 dividing q-1 and all odd h in range;
- 1,548 cases whose reduced target denominator allowed a correction k
  within the order bound;
- every such odd k satisfying gcd(k,qn)=1.

It found zero hits.

Two apparent arithmetic hits before imposing gcd(k,qn)=1 were rejected:
their correction shared a prime with the complement, so the cyclic-product
normal-subgroup formula was inapplicable. This is precisely the kind of
Goursat issue that must not be ignored.

## Conclusion

No odd-order Leinster group below 38,000,000 was found in these additional
families. This does not prove that none exists. The current repository
candidate of order 38,886,939 remains the best verified arithmetic
candidate in this search record, with its full group-theoretic
normal-subgroup proof still a separate formalisation obligation.
