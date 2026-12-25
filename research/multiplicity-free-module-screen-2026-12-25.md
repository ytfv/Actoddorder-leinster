# Multiplicity-free irreducible module screen (2026-12-25)

## Structural family

Let q,m be distinct odd primes with q ≡ -1 (mod m). Over F_q, the nontrivial characters of C_m occur in Frobenius-conjugate pairs {a,-a}; each pair gives a two-dimensional irreducible module. There are exactly (m-1)/2 such pairwise non-isomorphic modules.

Choose r distinct modules U_1,...,U_r, with 1 ≤ r ≤ (m-1)/2, and put
V = U_1 ⊕ ... ⊕ U_r ≅ (C_q)^(2r),
H = V ⋊ C_m.

The action is faithful because m is prime and every chosen character is nontrivial.

Since the F_q[C_m]-module V is semisimple and multiplicity-free, its submodules are exactly the direct sums of subsets of the U_i. Thus the C_m-invariant subspaces have orders q^(2j), with multiplicity binomial(r,j).

For N normal in H, if its image in C_m is trivial then N is one of these invariant subspaces. If its image is nontrivial, it is all of C_m. For a lift x of a nontrivial element of C_m, [x,V]=(c-1)V=V because no U_i has a fixed vector. Hence V ≤ N and N=H. Therefore the complete normal-subgroup order sum is

  s(H) = sum_{j=0}^r binomial(r,j) q^(2j) + m q^(2r)
       = (1+q^2)^r + m q^(2r).

The cyclic correction C_n must satisfy gcd(n,mq)=1 and

  sigma(n)/n = 2 m q^(2r) / ((1+q^2)^r + m q^(2r)).

This is a parameterised structural family of cores. It is not an infinite family of Leinster groups unless infinitely many exact cyclic corrections are found.

## Exact bounded search

An exact divisor-sum sieve was run through N=5,000,000. The parameter ranges were:

- m prime, m ≤ 31;
- q prime, q ≤ 500, q > m, q ≡ -1 (mod m);
- every admissible r = 1,...,(m-1)/2;
- only targets whose reduced denominator B was at most N.

For each target, write the reduced fraction as A/B. The search used the necessary condition B | n and checked every n ≤ N satisfying:

- n odd;
- gcd(n,mq)=1;
- B | n.

The equality was tested exactly as B*sigma(n)=A*n using an integer divisor-sum sieve. There were 121 eligible reduced targets. No exact cyclic correction was found in this search box.

This includes the previously discussed (q,m,r)=(19,5,2) target, whose reduced correction target is 1303210/782649. Its denominator is 3^3*7*41*101. No n ≤ 5,000,000 meeting the conditions gives this ratio.

This is a finite computational result only. It proves neither nonexistence beyond the bound nor nonexistence for any fixed target.

## Reproducibility / arithmetic details

The sieve stores sigma(n)=sum_{d|n}d for every n ≤ 5,000,000 by adding each divisor d to its multiples. No floating-point arithmetic is used. For each target, the search iterates over multiples of B and checks the exact cross-multiplied identity.

A future Lean certificate could formalise:
1. the Gaussian-binomial/character decomposition giving the invariant-subspace lattice;
2. the normal-subgroup classification above;
3. the exact formula for s(H);
4. the finite sieve or a compact certificate of the screened range.

## Research status

- Structural core family: proved under the stated representation hypotheses.
- Exact cyclic correction: none found in the bounded screen.
- Isolated new Leinster group: none.
- Infinite family: not proved.

Next mathematical direction: vary the core by combining distinct irreducible module blocks and/or use nontrivial iterated actions, while searching exact rational abundancy preimages. Do not infer infinitude from the existence of infinitely many cores.


## 2-adic restriction on odd cyclic corrections

For the explicit (q,m,r)=(19,5,2) target, the reduced numerator is
1303210 = 2*5*19^4, so v_2(1303210)=1. If an odd n satisfies
sigma(n)/n=1303210/782649, then v_2(sigma(n))=1 because n and the
denominator are odd.

For odd n=product p_i^(e_i), multiplicativity gives
sigma(n)=product sigma(p_i^(e_i)). The local sum sigma(p^e) is even
exactly when e is odd. Thus exactly one prime exponent e is odd, and
its local divisor sum has 2-adic valuation exactly one. By LTE, for
odd p and odd e,

  v_2(sigma(p^e)) = v_2(p+1) + v_2(e+1) - 1.

Equality to one forces p ≡ 1 (mod 4) and e ≡ 1 (mod 4).
Consequently every hypothetical correction has the shape

  n = p^(4a+1) * z^2,

where p is prime, p ≡ 1 (mod 4), and gcd(z,p)=1. The denominator
782649 must divide n, so its prime factors 3,7,41,101 must occur
among p and the prime factors of z.

This is a rigorous necessary condition, not a nonexistence proof. It
provides a sharper next search: enumerate the exceptional prime p
and square part z under the exact abundance equation, instead of
searching arbitrary exponent vectors.
