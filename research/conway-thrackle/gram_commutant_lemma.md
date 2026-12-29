# Mixed Gram commutant: an exact consequence of the full projection system

**Status (29 December 2026):** verified necessary lemma; not a closing argument. This note derives a further constraint from the *full* block idempotence equations. It does not use the parity-only relaxation and does not claim that the conjecture is settled.

Work over $\mathbb F_2$. For a proposed rooted figure-eight crossing order, write the symmetric matrix
\[
B=\begin{pmatrix}
X&0&U\\
0&Y&V\\
U^T&V^T&L
\end{pmatrix},
\qquad B^2=B,
\]
with the self-A, self-B, and mixed crossing coordinates in that order. The complete block equations are
\[
\begin{aligned}
X^2+UU^T&=X,&Y^2+VV^T&=Y,&UV^T&=0,\\
XU+UL&=U,&YV+VL&=V,\\
U^TU+V^TV+L^2&=L.
\end{aligned}
\]
Here $X,Y,L$ are symmetric. These equations are exactly the blocks of $B^2=B$, not a weaker truncation.

## Lemma (mixed Gram commutant)

Set
\[
G=U^TU,\qquad H=V^TV,\qquad F=L^2+L.
\]
Every solution of the full block equations satisfies
\[
\boxed{GL=LG,\quad HL=LH,\quad GH=0,\quad G+H=F.}
\]
Consequently
\[
G^2=GF,\qquad H^2=HF,
\]
and
\[
U^TXU+V^TYV=L^3+L.
\]

### Proof

The A-cross equation gives $XU=U(I+L)$. Hence
\[
U^TXU=U^TU(I+L)=G(I+L).
\]
The left-hand side is symmetric because $X=X^T$. Since $G$ and $L$ are symmetric, transposing the right-hand side gives $(I+L)G$. Therefore $G(I+L)=(I+L)G$, which is $GL=LG$. The same argument applied to $YV+VL=V$ gives $HL=LH$.

Next,
\[
GH=U^TU V^TV=U^T(UV^T)V=0
\]
by the cross-block equation $UV^T=0$. The mixed diagonal block equation says $G+H=L^2+L=F$. Thus
\[
GF=G(G+H)=G^2+GH=G^2,
\]
and similarly $HF=H^2$. Finally,
\[
\begin{aligned}
U^TXU+V^TYV
&=G(I+L)+H(I+L)\\
&=(G+H)(I+L)\\
&=(L^2+L)(I+L)=L^3+L.
\end{aligned}
\]
All identities are over $\mathbb F_2$. $\square$

## Fitting split: what the lemma actually says

Because $G,H$ commute with $L$, they commute with $F=L(L+I)$. On the stable invertible part
\[
M_{\mathrm{inv}}=\operatorname{im}(F^N)
\]
for any sufficiently large $N$, the restriction of $F$ is invertible. There
\[
P=F^{-1}G
\]
is an idempotent:
\[
P^2=F^{-2}G^2=F^{-2}GF=F^{-1}G=P.
\]
Moreover $F^{-1}H=I+P$, since $G+H=F$. Thus the A- and B-Gram contributions split the stable invertible part into complementary $L$-invariant summands. This is a genuine extra structural restriction on a putative full solution.

On the complementary $F$-nilpotent part, $G$ and $H$ are themselves nilpotent (from $G^2=GF$, $H^2=HF$); they need not vanish. For example, over $\mathbb F_2$, the nonzero symmetric matrix
\[
\begin{pmatrix}1&1\\1&1\end{pmatrix}
\]
has square zero and is a Gram matrix $[1\;1]^T[1\;1]$. So it would be invalid to infer $G=H=0$ merely from nilpotence.

## Independent finite algebra audit

Run:

~~~sh
cd research/conway-thrackle
python3 gram_commutant_block_audit.py
~~~

The dependency-free script enumerates every symmetric idempotent matrix through size 5, every contiguous three-block partition, retains partitions whose A–B block is zero, reconstructs all six block equations, and checks the commutant, orthogonality, sum, and cubic identities exactly over GF(2). Expected counts are:
- size 3: 10 symmetric idempotents, 10 partition instances, 8 with zero A–B block;
- size 4: 38 symmetric idempotents, 114 partition instances, 66 with zero A–B block;
- size 5: 194 symmetric idempotents, 1,164 partition instances, 518 with zero A–B block.

This audit checks the block algebra and the proof's matrix identities; it is not a search over figure-eight crossing orders and not evidence of a uniform exclusion.

## What remains open

The interval-order information has not yet been used to show that this commutant split is impossible. The next precise target is to combine:

1. $U,V$ are interval-incidence matrices in their respective mixed-crossing orders;
2. their rows are the intervals between the two visits of the same-lobe crossing symbols;
3. $UV^T=0$;
4. $G,H$ separately centralize the mixed interlacement matrix $L$;
5. $G+H=L^2+L$.

Neither the commutant lemma nor the Fitting split alone proves that no such matrices exist. No counterexample or plane realization is produced here.

## Immediate rank obstruction from the same identity

The identity (G+H=F) gives a cheap exact filter for a proposed mixed crossing order:
[
\operatorname{rank}(L^2+L)
=\operatorname{rank}(G+H)
\leq \operatorname{rank}G+\operatorname{rank}H
\leq \operatorname{rank}U+\operatorname{rank}V
\leq \frac{p(p-3)}2+\frac{q(q-3)}2.
]
The last two terms count all self-crossing symbols in the two lobes, so the estimate uses the actual block dimensions, not a numerical approximation. Here L is the mixed block of B=A+D; for a fixed crossing order its diagonal is fixed by the root-kernel condition (L\mathbf 1=0). Thus a strict reverse inequality for one mixed order certifies that no choice of the self-crossing orders or remaining diagonal entries can complete that order to a plane figure-eight.

This is a necessary filter only. It has not been proved that the reverse inequality holds for every legal mixed order, and no uniform lower bound for (operatorname{rank}(L^2+L)) is claimed. It should be used as a pruning test alongside, not instead of, the interval-order and signed-cycle constraints.
