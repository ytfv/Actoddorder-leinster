# Kernel-prime Frobenius correction: a route around the center-chain obstruction

The p^4 core
\[
B_0=P\rtimes C_{p^4},\qquad P=\prod_i C_{q_i},
\]
has abelianization
\[
B_0^{\mathrm{ab}}\cong C_{p^4}.
\]
The module primes q_i lie in the derived subgroup: the complement acts
nontrivially on every one-dimensional module, so [P,C_(p^4)]=P.

This suggests a different correction from the now-ruled-out
\(C_u\rtimes C_{p^r}\) with p-complement. Use complements whose prime
divisors are among the q_i instead.

## 1. Goursat splitting despite shared primes

Let A be a finite p'-group. Every normal subgroup N of B_0×A has a
Goursat common quotient which is central in the relevant normal quotient
of B_0, hence a p-group. It is also a quotient of A, so its exponent
divides |A|, which is coprime to p. The common quotient is therefore
trivial. Thus every normal subgroup splits as a product of its two axis
kernels, and
\[
D(B_0\times A)=D(B_0)D(A).
\]

This does **not** require gcd(|B_0|,|A|)=1. In particular, A may share
the q_i primes with B_0, provided none of them is p. The Lean theorem
normal_subgroup_splits_of_coprime_powers packages the group-theoretic
kernel argument; NormalSumProduct.lean now formalises the resulting
multiplicativity of the normal-subgroup order sum.

## 2. Candidate correction factors

For each selected module prime q_i, choose a new prime u_i with
\[
q_i\mid u_i-1,
\]
and form the Frobenius group
\[
F_i=C_{u_i}\rtimes C_{q_i}.
\]
Its normal subgroups are 1, C_(u_i), and F_i, so
\[
D(F_i)=1+u_i(1+q_i),\qquad
\delta(F_i)=\frac{D(F_i)}{|F_i|}
=1+\frac1{q_i}+\frac1{u_iq_i}.
\]

Choose all q_i distinct and all u_i distinct, with no u_i equal to any
q_j. Then the F_i have pairwise coprime orders, and for
\(A=\prod_i F_i\),
\[
\delta(A)=\prod_i\left(1+\frac1{q_i}+\frac1{u_iq_i}\right).
\]
The desired Leinster equation reduces to the exact rational identity
\[
\prod_i\left(1+\frac1{q_i}+\frac1{u_iq_i}\right)
=\frac{2|B_0|}{D(B_0)}.
\]

The q_i can be chosen in the progression
\(q_i\equiv1+p^3\pmod{p^4}\), while Dirichlet gives primes
u_i≡1 mod q_i. The product of the leading factors (1+1/q_i) can be
made arbitrarily close to any target above 1 by using the divergence of
the reciprocal sum of primes in this progression. Taking u_i large makes
the extra terms 1/(u_iq_i) arbitrarily small.

## 3. The remaining obstruction

Approximation is not equality. The exact finite product equation above
is still an abundancy-index problem, now with much more freedom:
- q_i are already part of the core order, so denominator primes may be
  shared between B_0 and A;
- the correction factors have tunable u_i and q_i;
- Goursat splitting is controlled by abelianizations, not by coprime
  group orders.

No exact parameter family has been found yet. The next target is a
constructive exact-product lemma, or a counterexample showing that this
restricted product set misses the rational target. The p-complement
center-chain no-go does not apply to this kernel-prime construction.

## 4. Parity correction is necessary

There is a parity issue in the correction product as stated above. For odd
u_i and q_i,

    D(F_i)=1+u_i+u_i q_i

is odd. Thus a direct product of the F_i has odd normal-subgroup sum.
But D(B_0) and |B_0| are odd, so the target
2|B_0|/D(B_0) has 2-adic valuation exactly one in its numerator.
A product of the F_i alone cannot realise it.

Include one additional cyclic factor C_r, with r a new prime and
r ≡ 1 (mod 4). Then σ(r)=r+1 has 2-adic valuation exactly one, and the
corrected target equation is

    (r+1)/r · Π_i (1+1/q_i+1/(u_i q_i)) = 2|B_0|/D(B_0).

After removing (r+1)/r, the remaining target

    2|B_0|r / (D(B_0)(r+1))

has odd numerator and denominator after reduction. The cyclic factor does
not spoil Goursat splitting: its order is chosen coprime to p, so the full
correction group A remains a p'-group.

This repairs the parity obstruction, but does not solve the exact finite
product equation. The cyclic prime r and the Frobenius parameters must be
chosen together so that the remaining denominator is supported by the
correction order and the product is exact.
