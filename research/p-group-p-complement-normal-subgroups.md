# Normal subgroups of a p-group-by-p'-group semidirect product

Let (P) be a finite (p)-group, let (H) be a finite group with
(p\nmid |H|), and let (G=P\rtimes H). For (N\triangleleft G), put
\[
U=N\cap P,\qquad K=\pi_H(N).
\]
Then (U\triangleleft P) is (H)-invariant and (K\triangleleft H).

The key point is that there are **no twisted complements** in this
situation. More precisely,
\[
N=U\rtimes K
\]
inside (P\rtimes H), and this happens exactly when (K) acts trivially
on (P/U), equivalently ([P,K]\le U).

## Proof that the graph cocycle vanishes

Pass to (G/U=(P/U)\rtimes H). The subgroup (N/U) is normal, has
trivial intersection with (P/U), and projects onto (K). Thus it is a
graph over (K): for each (k\in K), there is a unique (f(k)\in P/U)
such that ((f(k),k)\in N/U).

Because both (N/U) and (P/U) are normal in (G/U),
\[
[N/U,P/U]\le (N/U)\cap(P/U)=1.
\]
So every ((f(k),k)) centralizes (P/U). Consequently the automorphism
of (P/U) induced by (k) is inner, implemented by (f(k)^{-1}).
Therefore the image of (K) in
\[
\operatorname{Aut}(P/U)
\]
lies in (\operatorname{Inn}(P/U)).

But (\operatorname{Inn}(P/U)\cong(P/U)/Z(P/U)) is a (p)-group,
whereas the image of (K) is a quotient of the (p')-group (K).
Their intersection is trivial. Hence (K) acts trivially on (P/U).

With this action trivial, the graph map (f:K\to P/U) is an ordinary
group homomorphism and, since the graph centralizes (P/U), its image
lies in (Z(P/U)). Its image is simultaneously a quotient of a
(p')-group and a subgroup of a (p)-group, so it is trivial. Thus
(f=1) and (N/U=K), proving (N=U\rtimes K).

Conversely, if (U\triangleleft P) is (H)-invariant, (K\triangleleft H),
and (K) acts trivially on (P/U), then (U\rtimes K\triangleleft G).

## Exact normal-subgroup sum formula

Let (mathcal U) be the set of (H)-invariant normal subgroups of (P).
Then
\[
D(P\rtimes H)
=
\sum_{K\triangleleft H}
\ \sum_{\substack{U\in\mathcal U\\ [P,K]\le U}}
|U|\,|K|.
\]
This is the correct formula for the odd-order class-two construction.
It replaces any count that assumes only (U\rtimes K) without first
proving the graph-cocycle vanishing. The (p')-hypothesis supplies that
proof, even when (P/U) is nonabelian.

## The (p=3), (H=C_{13}\rtimes C_3) Heisenberg test case

Take (U\) to be a 3-dimensional irreducible (mathbb F_3H)-module,
and take its dual (U^*). Let
\[
V=U\oplus U^*,\qquad
\omega((u,f),(v,g))=g(u)-f(v).
\]
The symplectic Heisenberg group
\[
P=V\times\mathbb F_3,
\quad
(v,z)(w,t)=(v+w,z+t+2\omega(v,w))
\]
has order (3^7=2187), exponent 3, and centre/derived subgroup
(Z=\mathbb F_3). The action (U\oplus U^*) preserves \(\omega\),
so (H) acts on (P) and fixes (Z).

Assuming the two 3-dimensional modules are irreducible and
nonisomorphic, the (H)-invariant normal subgroups of (P) are exactly
\[
1,\quad Z,\quad ZU,\quad ZU^*,\quad P,
\]
of orders (1,3,81,81,2187). Their sum is
\[
S_0=1+3+81+81+2187=2353.
\]
The action of (C_{13}) on both (U) and (U^*) is nontrivial, so
([P,C_{13}]=P); likewise ([P,H]=P). Therefore the only admissible
(U) for (K=C_{13}) or (K=H) is (U=P). The exact sum is
\[
D(P\rtimes H)
=2353+13\cdot2187+39\cdot2187
=116077.
\]
The group order is (39\cdot2187=85293), so this test case is
under-abundant:
\[
\frac{D(B)}{|B|}=\frac{116077}{85293}=\frac{8929}{6561},
\qquad
\frac{2|B|}{D(B)}=\frac{13122}{8929}.
\]

This test case is useful for validating the normal-subgroup formula, but
it is not by itself a Leinster group. A correction factor would have to
realise the exact ratio (13122/8929), with order coprime to 3 for the
coprime-quotient product argument. The earlier reported partner equations
for the separate (p=7) example are inconsistent and must not be reused.
