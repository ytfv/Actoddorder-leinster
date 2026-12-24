# Additional structural results for the odd-order infinitude problem

This note records the additional results developed in the 2026-12-24 investigation. It separates proved reductions from the still-open arithmetic construction problem.

## 1. Abundancy notation and the coprime product reduction

For a finite group G, write

    D(G) = sum_{N normal in G} |N|,
    delta(G) = D(G)/|G|.

For a positive integer n, write I(n)=sigma(n)/n. If gcd(|A|,u)=1, then the normal-subgroup lattice of A x C_u splits, and

    D(A x C_u) = D(A) sigma(u),
    delta(A x C_u) = delta(A) I(u).

Thus the exact target is

    I(u) = 2/delta(A) = 2|A|/D(A),

with u odd and gcd(u,|A|)=1.

The coprime product theorem is formalised in the Lean files CoprimeProduct.lean and CoprimeNormalSum.lean. It must not be used when the factors share prime divisors unless a separate Goursat argument has been proved.

## 2. Quotient monotonicity

For every finite group G and normal subgroup K,

    delta(G/K) <= delta(G).

Indeed, each normal subgroup of G/K has a distinct normal preimage in G, and the preimage has order |K| times the quotient subgroup's order. Consequently

    D(G) >= |K| D(G/K).

In particular, if a nontrivial A occurs in a solution, then

    1 < delta(A) <= 2.

The upper bound follows from I(u)>=1 and delta(A) I(u)=2.

## 3. The exact 2-adic dichotomy

Suppose |A| and u are odd and D(A) sigma(u)=2|A|u. Then

    v_2(D(A)) + v_2(sigma(u)) = 1.

For an odd prime p and e>=1, sigma(p^e) is odd exactly when e is even. By multiplicativity of sigma, precisely one of the following holds:

* D(A) is odd and u=p^e m^2, where p is an odd prime, gcd(p,m)=1, p=1 mod 4, and e=1 mod 4;
* D(A)=2 mod 4 and u=m^2 is an odd square.

This is a necessary condition only; it does not construct u.

## 4. Excluding noncyclic nilpotent groups as the A-factor

If A is finite nilpotent and noncyclic, some Sylow subgroup P is noncyclic. Its Frattini quotient P/Phi(P) has elementary-abelian rank at least two, so A has a quotient C_p x C_p for some odd prime p (kill the other Sylow factors and, if needed, quotient P further).

The group C_p x C_p is abelian, hence all its subgroups are normal. It has p+1 subgroups of order p, so

    D(C_p x C_p) = 1 + p(p+1) + p^2,
    delta(C_p x C_p) = 2 + 1/p + 1/p^2 > 2.

Quotient monotonicity therefore gives delta(A)>2. Such an A cannot occur in a solution with I(u)>=1.

## 5. Explicit odd-order nonabelian groups with 1 < delta(A) < 2

Let p and q be distinct odd primes with p | q-1, and let A=C_q semidirect C_p with faithful action. The normal subgroups are exactly 1, C_q, and A. Hence

    D(A)=1+q+pq,
    delta(A)=1+1/p+1/(pq)<2.

For every fixed odd prime p, Dirichlet's theorem supplies infinitely many q congruent to 1 modulo p. This gives infinitely many nonabelian odd-order groups A with explicitly computable D(A), but it does not give Leinster groups: the correction equation I(u)=2pq/(1+q+pq) remains unsolved in general.

More generally, let k=ord_p(q), let V be the additive group of F_(q^k), and let C_p act by multiplication by an element of order p. This action is irreducible over F_q, so V is a minimal normal subgroup. The normal subgroups are exactly 1, V, and V semidirect C_p, giving

    D(V semidirect C_p)=1+q^k+pq^k,
    delta(V semidirect C_p)=1+1/p+1/(p q^k).

## 6. The rational abundancy denominator obstruction: corrected proof

A useful necessary condition is: if r/s is in the image of I and gcd(r,s)=1, then r>=sigma(s).

Proof. Let I(n)=r/s in lowest terms. From s sigma(n)=r n and gcd(r,s)=1, we get s|n, so n=ks for some positive integer k. Every divisor d of s gives a divisor kd of n. These are distinct, and their sum is

    sum_{d|s} kd = k sigma(s).

Therefore sigma(n)>=k sigma(s). Since sigma(n)=r n/s = r k, it follows that r k>=k sigma(s), hence r>=sigma(s).

Important correction: a tempting proof that compares reciprocal-divisor sums term-by-term using the divisors kd is invalid, because sum 1/(kd) = (1/k) sum 1/d. The proof above uses ordinary divisor sums and is valid.

For the Brunault example, the reduced target is 1778/1017 and sigma(1017)=1482<=1778, so this necessary condition is satisfied. It is not sufficient, and it does not guarantee an odd solution coprime to |A|.

## 7. What remains open

The tractable group-theoretic work supplies infinite families of A with 1<delta(A)<2. The missing step is an infinite family of exact odd integer preimages

    I(u)=2|A|/D(A),   gcd(u,|A|)=1.

Density of the image of I does not imply exact membership for any prescribed rational target. Nor does a finite search or a single additional example prove infinitude. Any claimed family must include (i) a complete normal-subgroup classification, (ii) an exact divisor-sum identity, and (iii) a proof that infinitely many resulting groups are pairwise non-isomorphic.

The known Brunault example remains a verified isolated starting point. No infinitude theorem is claimed in this repository note.
