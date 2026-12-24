# Candidate core normal-subgroup classification

This note isolates the remaining group-theoretic step for the proposed
odd-order candidate.

Let
[
G=V\rtimes_\varphi K,
\qquad V\cong C_{1729},\quad K\cong C_{27},
]
and let (L=\ker(\varphi)\le K). The construction has
(|L|=9), so the preimage
[
H=V\rtimes L
]
is cyclic of order (1729\cdot9=15561).

## Expected classification

The intended statement is
[
N\trianglelefteq G
\quad\Longleftrightarrow\quad
N\le H\;\text{ or }\;N=G.
]

The forward direction is the only difficult part. The reverse direction
uses that (H\trianglelefteq G) and that (H) is cyclic: every subgroup
of a cyclic group is characteristic, hence every subgroup of (H) is
normal in (G).

For the forward direction, suppose (N\trianglelefteq G) and
(N\not\le H). Choose (x=(v,k)\in N) with (k\notin L).

1. The action of (k) on (V) is fixed-point-free. Consequently the
   commutator map
   [
   c_k(w)=\varphi(k)(w)w^{-1}
   ]
   is surjective on (V).
2. For every (w\in V), the commutator
   [
   x\,(w,1)\,x^{-1}\,(w,1)^{-1}
   ]
   belongs to (N), by normality, and its (V)-coordinate is (c_k(w)).
   Surjectivity therefore gives (V\le N).
3. Since (K\cong C_{27}) and (L\le K) has order (9), (L) is
   the unique maximal subgroup of (K). Every element outside (L)
   generates (K). Thus (k) generates (K).
4. As (V\le N) and (x\in N), multiplying (x) by the inverse of
   its (V)-coordinate gives ((1,k)\in N). Since (k) generates
   (K), this gives (1\rtimes K\le N), hence (N=G).

The Lean development already has the ingredients for steps 1 and 2:
the fixed-point-free scalar lemma and the surjectivity theorem for the
commutator homomorphism. The remaining formal bridge is the cyclic
(C_{27}) fact that an element outside its order-(9) subgroup
generates the whole complement, followed by the semidirect-product
commutator calculation for a general (x=(v,k)).

## Consequence if classification is completed

The subgroup (H\) is cyclic, so the sum of its subgroup orders is
[
\sigma(15561)=\sigma(3^2\cdot7\cdot13\cdot19)=29120.
]
The classification would therefore give
[
D(G)=29120+46683=75803.
]

The proposed correction factor is (C_{833}), with
[
833=7^2\cdot17,\qquad \sigma(833)=1026.
]
The separate quotient-centre/Goursat argument is intended to prove that
normal subgroups of (G\times C_{833}) split, despite the common factor
(7) in the group orders. If that splitting lemma and the classification
above are both completed, then
[
D(G\times C_{833})=75803\cdot1026
=2\cdot(46683\cdot833),
]
and the order is (38,886,939).

This verifies at most one group. It does not supply an infinite family;
the infinitude theorem still needs a repeatable construction with the
same exact normal-subgroup-sum identity.
