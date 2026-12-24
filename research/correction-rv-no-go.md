# No-go for the proposed one-prime correction factor

This note isolates a decisive obstruction to the proposed correction
construction in the cyclic p^4 module route.

## Statement

Let p be an odd prime, let q_1,...,q_m be primes satisfying

    q_i ≡ 1+p^3 (mod p^4),

and put Q=∏_i q_i, with m≥1. In particular q_i>p^4 for every i.
The proposed base group has order

    |B| = p^4 Q^(p+1).

Suppose the cyclic correction has the proposed form u=rv, where

- r is an odd prime;
- v is odd and gcd(r,vQp)=1;
- r ≡ 1 (mod 4Qv);
- v_p(r+1)=4.

Then no such correction can make B×C_u a Leinster group, regardless
of the detailed profile value D(B).

## Proof

Because gcd(r,v)=1 and u=rv,

    σ(u) = σ(r)σ(v) = (r+1)σ(v).

The exact Leinster equation would be

    D(B)(r+1)σ(v) = 2p^4 Q^(p+1) r v.

Thus r+1 divides 2p^4 Q^(p+1)rv. But r≡1 (mod Qv), so

    gcd(r+1,Qv)=gcd(2,Qv)=1,

as Qv is odd. Also gcd(r+1,r)=1. Hence

    r+1 | 2p^4.

Since r is odd, r+1 is even; since v_p(r+1)=4, the only possibility
is

    r+1 = 2p^4,
    r = 2p^4-1.

On the other hand r≡1 (mod Q), so Q divides

    r-1 = 2(p^4-1).

Every q_i is an odd prime greater than p^4, whereas no such prime can
divide 2(p^4-1). This is a contradiction.

Therefore the proposed one-prime correction u=rv, with r≡1 mod Qv,
cannot satisfy the exact equation whenever there is at least one module
prime q_i.

## Consequence

The approximation and p-adic congruence construction for u=rv is not
merely incomplete: its coprimality congruence makes exact divisibility
impossible. The correction must be redesigned so that the prime-power
factors of σ(u) are supported on primes already available in
2|B|u, or so that σ(u) has a different factorisation pattern.

The parity requirement v_2(σ(u))=1 remains necessary because D(B) and
|B| are odd. The exact correction problem must satisfy parity, p-adic
conditions, and global divisibility simultaneously.
