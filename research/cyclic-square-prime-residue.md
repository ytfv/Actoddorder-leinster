# Prime-divisor residue obstruction for the cyclic-square core

The cyclic-square construction asks for a finite odd-order group B with

    |B| = N = r^2 + r + 1,
    D(B) = 2 r^2,

where D(B) is the sum of the orders of all normal subgroups.

This gives a useful condition at every prime divisor of N.

## 1. The p-free normal-subgroup sum

Fix a prime p dividing N, and define

    S_p = sum{|H| : H normal in B and p does not divide |H|}.

All other normal-subgroup orders are divisible by p.  Therefore

    S_p ≡ D(B) ≡ 2 r^2 (mod p).

Since p divides r^2+r+1, we also have r^2 ≡ -r-1 (mod p), so

    S_p ≡ -2(r+1) (mod p).                         (1)

In particular, if S_p=1, then p divides 2r^2-1.  Together with
p | r^2+r+1 this forces p=7.  The exact identities are

    2(r^2+r+1) - (2r^2-1) = 2r+3,

    4(r^2+r+1) - (2r+3)(2r-1) = 7.

Hence:

**For every prime p | N other than 7, B must have a nontrivial
normal subgroup whose order is coprime to p.**

This is a necessary structural condition on any candidate core, not
an existence result.

## 2. A useful bound when the p-free part is small

Write N=p^e M with p not dividing M.  Then S_p is bounded above by
the divisor sum σ(M), since each term is the order of a subgroup whose
order divides M (with multiplicities potentially present).

If σ(M)<p, equation (1) forces S_p to be the least positive residue
of 2r^2 modulo p.  Thus a candidate is impossible whenever

    2r^2 mod p > σ(M).

This test eliminates many small candidate orders.  It is only a
necessary test: when the residue is at most σ(M), the normal-subgroup
lattice still has to be analysed.

## 3. Formalisation

`Leinster/CyclicSquarePrimeResidue.lean` proves the arithmetic lemma
that a prime dividing both r^2+r+1 and 2r^2-1 must equal 7.
The group-theoretic interpretation of S_p remains a separate step.
