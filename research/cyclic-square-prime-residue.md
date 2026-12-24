# Prime-divisor residue obstruction for the cyclic-square core

The cyclic-square construction asks for a finite odd-order group B with

    |B| = N = r^2 + r + 1,
    D(B) = 2 r^2,

where D(B) is the sum of the orders of all normal subgroups.

This gives a useful condition at every prime divisor of N.

## 1. The p-free normal-subgroup sum

Fix a prime p dividing N, and define

    S_p = sum{|H| : H normal in B and p does not divide |H|}.

All other normal-subgroup orders are divisible by p. Therefore

    S_p ≡ D(B) ≡ 2 r^2 (mod p).

Since p divides r^2+r+1, we also have r^2 ≡ -r-1 (mod p), so

    S_p ≡ -2(r+1) (mod p).                         (1)

In particular, if S_p=1, then p divides 2r^2-1. Together with
p | r^2+r+1 this forces p=7. The exact identities are

    2(r^2+r+1) - (2r^2-1) = 2r+3,

    4(r^2+r+1) - (2r+3)(2r-1) = 7.

Hence:

**For every prime p | N other than 7, B must have a nontrivial
normal subgroup whose order is coprime to p.**

This is a necessary structural condition on any candidate core, not
an existence result.

## 2. When a divisor-sum bound is valid

Write N=p^e M with p not dividing M. The p-coprime normal subgroups
have orders dividing M. However, in general there can be several
normal subgroups of the same order, so one must NOT automatically
bound S_p by the ordinary divisor sum σ(M).

There are two useful cases where the bound is valid:

- If the p-coprime normal subgroups have at most one subgroup of each
  possible order (in particular, if the p'-core is cyclic), then
  S_p ≤ σ(M).
- If M is squarefree, there is at most one normal subgroup of B of
  each order dividing M. Indeed, two distinct normal subgroups H,K
  of the same order d would have HK normal and
  |HK|=d²/|H∩K|; since H∩K is proper in H, some prime square would
  divide |HK|, contradicting squarefreeness of M.

In either case, S_p is a subset sum of divisors of M. Thus if the
least positive residue of 2r² modulo p is not a subset sum of the
divisors of M, the proposed core is impossible. The simpler inequality
2r² mod p > σ(M) is one sufficient obstruction in these cases.

Without one of these multiplicity hypotheses, the subset-sum and
σ(M) tests are not justified.

## 3. Formalisation

`Leinster/CyclicSquarePrimeResidue.lean` proves the arithmetic lemma
that a prime dividing both r^2+r+1 and 2r^2-1 must equal 7.
The group-theoretic interpretation of S_p remains a separate step.


## 4. A broader C3-eigenspace search

I also added `research/search_c3_eigenspace_core.py`. It searches
cores of the form

    B = (H0 × H1 × H2) ⋊ C3,

where the three Hi are finite abelian groups, C3 acts trivially on H0,
and acts by the two nontrivial scalar characters on H1 and H2. All
prime divisors of the Hi are required to be 1 modulo 3, so these
order-three scalar actions exist.

Writing S(H) for the sum of the orders of all subgroups of an
abelian group H, the invariant-subgroup decomposition gives

    |B| = 3 |H0| |H1| |H2|,
    D(B) = S(H0) [ S(H1) S(H2) + 3 |H1| |H2| ].

The script enumerates all abelian p-primary types and all ways of
splitting them among the three C3-eigenspaces. The exact search found
no core in this family with |H0||H1||H2| ≤ 1,000,000 (so |B| ≤
3,000,000). This is only a bounded exclusion of this specific
semidirect-product family; it says nothing about nonabelian Hall
subgroups or more general complements.
