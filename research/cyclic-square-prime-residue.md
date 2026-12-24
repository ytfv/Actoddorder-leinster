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


## 5. Further reduction in the abelian C3-eigenspace family

Put a=|H0|, b=|H1||H2|, d0=S(H0), and
e=S(H1)S(H2)+3b.  The core equations become

    3ab = r^2+r+1,
    d0 e = 2r^2.

Since S(H1)S(H2) ≥ b, we have e ≥ 4b.  Also d0 ≥ a, and if
H0 is nontrivial then d0 ≥ 1+a ≥ 8 (all its prime divisors are
1 modulo 3).

As r is an odd prime, d0 divides 2r^2, so

    d0 ∈ {1, 2, r, 2r, r^2, 2r^2}.

The bound e≥4 excludes d0=r^2 and d0=2r^2; the nontriviality
bound excludes d0=2.  Thus only

    d0 = 1, r, or 2r

can occur.  If d0=1 then H0 is trivial.  If d0=r or 2r, multiplicativity
of subgroup-order sums over distinct Sylow factors forces H0 to be a
p-group: a product of two nontrivial odd p-group subgroup sums cannot
be r or 2r.

In the last two cases the moving order b must satisfy

    d0=r:   b ≤ r/2,
    d0=2r:  b ≤ r/4.

I ran the resulting exact p-power/type search for prime r ≤ 1,000,000:
there is no p^f | (r^2+r+1)/3 and no abelian p-group of order p^f
whose subgroup-order sum is r or 2r while satisfying the corresponding
bound on b.  This eliminates the nontrivial-H0 cases in that range
for this C3-eigenspace family.  It does not eliminate H0=1 or
nonabelian Hall complements.


## 6. Prime-parameter search for the remaining H0=1 case

The same script now has a `--r-limit` mode.  For H0=1, it
enumerates every split of each p-primary factor of
M=(r^2+r+1)/3 between the two nontrivial C3 characters and tests
whether the invariant-subgroup sum is exactly r^2-r-1.  This is the
full abelian fixed-point-free C3-module case, not just the scalar
subcase.

For H0 nontrivial, it checks every prime power p^f dividing M and
every abelian p-group type of that order against the necessary
D(H0)=r or 2r and b-bounds from Section 5.

The exact search through prime r ≤ 1,000,000 tested 39,231 primes
r ≡ 1 (mod 3) and found:
- no H0=1 fixed-point-free abelian C3-module core;
- no nontrivial H0 p-group satisfying the necessary conditions.

Thus the entire abelian-Hall-subgroup C3-eigenspace family is excluded
through this bound.  This is not a theorem for all r and does not
cover nonabelian Hall subgroups or complements other than C3.


## 7. General C3-complement formula for nonabelian Hall subgroups

The abelian search does not cover a general Hall 3'-subgroup H. There is
a useful formula that isolates what remains.

Let α be an automorphism of H of order dividing 3, with 3 not dividing
|H|, and put

    K = [H, α] = < h^{-1} α(h) : h in H >,
    Q = H/K.

Then α acts trivially on Q. Let S_α(H) be the sum of |L| over all
α-invariant normal subgroups L of H. For G=H⋊<α>, the normal subgroups
of G either lie in H or project onto C3. Those projecting onto C3 are
exactly L⋊C3 with L normal in H and K≤L: modulo L, the action is
trivial, and H/L has order coprime to 3, so there is no nontrivial
complement graph C3→H/L. These L correspond to normal subgroups of Q.

Consequently,

    D(G) = S_α(H) + 3 |K| D(Q).

This reduces the nonabelian C3-complement problem to the invariant
normal-subgroup sum S_α(H), the commutator subgroup K, and the quotient
Q. The core equations become

    3|H| = r^2+r+1,
    S_α(H) + 3|K|D(Q) = 2r^2.

This formula is not yet formalised in Lean. It is the next general
route beyond the abelian eigenspace search.


### In fact, the fixed part must vanish

There is a non-computational strengthening. The known general
restriction (recorded in `research/cyclic-square-correction.md`, based
on the literature theorem that any abelian quotient of a group with
D(G)≤2|G| is cyclic) says that the abelianization of a square core is
cyclic. This restriction is not yet formalised in Lean. In this
semidirect family,

    B_ab ≅ H0 × C3,

because [B,B]=H1×H2. Thus H0 is cyclic.

If H0 is nontrivial, the divisor argument above shows H0=C_{p^f}
for one prime p≡1 (mod 3), and

    σ(p^f) = r  or  2r.

But p divides r²+r+1. Reducing σ(p^f) modulo p gives 1.

- If σ(p^f)=r, then r≡1 (mod p), whence
  r²+r+1≡3 (mod p), impossible since p≥7.
- If σ(p^f)=2r, then 2r≡1 (mod p), whence
  4(r²+r+1)≡7 (mod p). Thus p=7. Now
  σ(7^f)=2r is even, so f is odd. Modulo 3 it gives
  f+1≡2 (mod 3), hence f≡1 (mod 6). Therefore
  7^(f+1)≡1 (mod 48), so
  σ(7^f)=(7^(f+1)-1)/6 is divisible by 8. This forces
  4|r, contradicting that r is an odd prime.

Therefore **H0=1 for every prime-parameter core in this abelian
C3-eigenspace family**. The only remaining case is a fixed-point-free
C3 action on the entire abelian Hall subgroup H. The bounded
prime-parameter search in Section 6 addresses precisely that case.
