# Exact cyclic-square correction route

This route replaces an approximate abundance correction by an exact divisibility
identity. It is a construction target, not yet a proof of existence.

## 1. Choose the cyclic correction first

Let p be an odd prime with p ≡ 1 (mod 3). Then X^2+X+1 has two simple
roots modulo p. By Hensel lifting, choose a residue class a modulo p^5
such that

    a^2 + a + 1 ≡ 0 (mod p^4),
    a^2 + a + 1 ≢ 0 (mod p^5).

The class is coprime to p, so Dirichlet gives primes r in this class.
For such a prime r,

    v_p(r^2+r+1) = 4.

Set u=r^2. Then u is odd, p ∤ u, and

    σ(u) = σ(r^2) = r^2+r+1.

Write

    σ(u) = p^4 * Q,

where Q is odd and p-coprime. The correction group C_u has order r^2,
and gcd(r^2, σ(u))=1 because gcd(r,r^2+r+1)=1.

## 2. The exact reduction

Suppose there is a nonabelian odd-order group B with

    |B| = σ(u) = r^2+r+1,
    D(B) = 2r^2,

where D(B) is the sum of the orders of all normal subgroups of B.

Since |B| and u=r^2 are coprime, normal subgroups of B×C_u split, and

    D(B × C_u) = D(B) σ(u)
               = 2r^2 (r^2+r+1)
               = 2 |B| |C_u|.

Thus B×C_{r^2} is Leinster. It is nonabelian and has odd order.

This is an exact construction target: no rational abundance approximation
or denominator-clearing step remains. The entire problem is to construct B
of the prescribed order and normal-subgroup sum.

## 3. A possible semidirect-product model for B

Factor Q=∏ q_i^{e_i}. Try B=P⋊C_{p^4}, with |P|=Q. For each q_i,
one may use an F_{q_i}-representation of C_{p^4}. If q_i∤p, an irreducible
module of conductor p^s has dimension

    d_{i,s} = ord_{p^s}(q_i),

the multiplicative order of q_i modulo p^s. The available irreducible
modules of conductor p^s are Frobenius orbits of primitive p^s-th roots,
so there are φ(p^s)/d_{i,s} pairwise non-isomorphic choices.

A mixture of modules of conductors p, p^2, p^3, and p^4 gives a
normal-subgroup sum that can be computed by tracking which modules are
trivial on each subgroup C_{p^k} of the complement. If the chosen modules
are pairwise non-isomorphic, their invariant-submodule lattice is
Boolean; trivial constituents, if needed to fill a dimension remainder,
must instead be handled by their full vector-subspace lattice.

The module dimensions must add to e_i for every q_i, so that |P|=Q
exactly. The prime p is already supplied by the complement C_{p^4}.

## 4. Why this may help

- The correction numerator σ(r^2) is exactly the desired order of B, so
  global divisibility is automatic.
- The correction group C_{r^2} is coprime to B, so the elementary
  coprime-product splitting theorem applies.
- The condition v_p(σ(r^2))=4 is built in by the Hensel/Dirichlet choice.
- The remaining task becomes an exact normal-subgroup-sum problem for B,
  rather than an approximate abundance problem.

## 5. The unresolved obstacle

There is no proof yet that, for infinitely many such r, the factorization
Q=(r^2+r+1)/p^4 admits a module decomposition for which

    D(P⋊C_{p^4}) = 2r^2.

The multiplicities of irreducible modules and any trivial constituents
must satisfy both the exact dimension equations and the exact normal-sum
equation. The factorization of r^2+r+1 is not controlled by Dirichlet alone.
This is the next Diophantine construction problem; it must not be described
as solved.


For a multiplicity-free collection of pairwise non-isomorphic simple
constituents V_j, write |V_j|=q_j^{d_j} and let s_j be the conductor
exponent: the action of a generator of C_{p^4} on V_j has exact order
p^{s_j}, with 0≤s_j≤4 (s_j=0 denotes a trivial constituent). For
D_k=C_{p^k}, a constituent is trivial on D_k exactly when s_j≤4-k.
Consequently the normal-subgroup sum is

    D(B) = Σ_{k=0}^4 p^k A_k,

    A_k = (∏_{s_j≤4-k} (1+q_j^{d_j}))
          (∏_{s_j>4-k} q_j^{d_j}).

This follows because a normal subgroup projecting to D_k must contain
every constituent on which D_k acts nontrivially, while it may include
or omit each constituent on which D_k acts trivially. The coprime
orders of P and D_k rule out nontrivial graph subgroups.

For each q≠p, the available simple constituents of conductor p^s have
dimension d_s=ord_{p^s}(q), and there are φ(p^s)/d_s distinct
Frobenius orbits. Thus the exact order condition |P|=Q becomes a
bounded coin problem: for every q_i^{e_i}||Q, choose distinct module
constituents whose dimensions sum to e_i. If this cannot be done with
nontrivial constituents alone, trivial constituents or repeated
isotypic components require a separate submodule-sum calculation; they
cannot simply be treated as independent Boolean choices.
