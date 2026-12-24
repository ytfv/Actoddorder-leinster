# Proof dossier: an odd-order Leinster group candidate

This note records a complete group-theoretic argument for the candidate. The
Lean file Leinster/Candidate.lean currently checks the numerical identities;
the structural lemmas below are the next formalisation target.

## Construction

Let
\[
V=C_7\times C_{13}\times C_{19},\qquad K=C_{27}=\langle y\rangle.
\]
Let y act on the three cyclic coordinates by multiplication by 2 modulo 7,
3 modulo 13, and 7 modulo 19, respectively. Each scalar has exact order 3:
\[
2^3\equiv1\pmod7,\quad 3^3\equiv1\pmod{13},\quad
7^3\equiv1\pmod{19},
\]
and none is 1. Thus the action factors through K/C9 ≅ C3. Put
\[
H=V\rtimes K,\qquad A=C_{833},\qquad G=H\times A.
\]
All groups have odd order. H is nonabelian.

## 1. Normal subgroups of H

Write L=⟨y^3⟩≅C9, the kernel of the action K→Aut(V).

Every subgroup W≤V is a product of a subset of the three prime-order
coordinates: V is cyclic of squarefree order 7·13·19, so its subgroup
lattice is the divisor lattice. In particular every W is invariant under K.

Let N◁H, and let W=N∩V. Let D be the image of N under the quotient map
H→H/V≅K. Since K is cyclic of order 27, either D≤L or D=K.

If D≤L, then N≤V×L because L acts trivially on V. The orders of V and L
are coprime, so every subgroup of V×L is the product of its intersections
with the two factors. Consequently N=W×D.

If D=K, choose n∈N whose K-coordinate is y. Conjugation by n on V is the
given scalar action. Since each scalar minus 1 is invertible on its
coordinate,
\[
[V,n]=(\alpha-1)V=V.
\]
Normality of N gives [V,n]≤N∩V=W, hence W=V. As N also maps onto K,
N=H.

Therefore the complete list is
\[
N=W\times D\quad(W\le V,\ D\le L),\qquad\text{or }N=H.
\]
It follows that
\[
\begin{aligned}
D(H)
&=\sum_{W\le V}\sum_{D\le L}|W||D|+|H|\\
&=(1+7)(1+13)(1+19)(1+3+9)+27\cdot7\cdot13\cdot19\\
&=13\cdot2240+46683=75803.
\end{aligned}
\]

## 2. Centers of all normal quotients of H

We need a stronger fact than the abelianisation of H, because H and A
share the prime 7.

For every K₀◁H, the classification above says either K₀=H or
K₀=W×D with W≤V and D≤L. In the latter case
\[
H/K₀\cong(V/W)\rtimes(K/D).
\]
If W=V, this quotient is a 3-group. If W<V, the induced action of y on
V/W has no nonzero fixed points: on each surviving coordinate it is
multiplication by a scalar λ with λ−1 invertible. A central element of
the semidirect product must have its K-coordinate in L/D (to centralise
V/W), and its V/W-coordinate fixed by y (hence zero). Thus its center
is contained in L/D. In all cases,
\[
|Z(H/K₀)|\text{ is a power of }3.
\]

## 3. Normal subgroups of H×A split

Let N◁H×A, and define
\[
P=\pi_H(N),\quad Q=\pi_A(N),\quad
K_H=\{h:(h,1)\in N\},\quad
K_A=\{a:(1,a)\in N\}.
\]
The Goursat correspondence gives an isomorphism
\[
P/K_H\cong Q/K_A.
\]
Because A is abelian, Q/K_A is abelian. Moreover, normality of N forces
P/K_H to be central in H/K_H: if (p,a)∈N and h∈H, then both
(hph⁻¹,a) and (p,a) lie in N, so their quotient
(hph⁻¹p⁻¹,1) lies in N. Hence
\[
P/K_H\le Z(H/K_H).
\]
By Section 2 this is a 3-group. But Q/K_A is a quotient of a subgroup of
A=C833, so its order divides 833=7²·17. Since gcd(27,833)=1, the common
quotient is trivial. Thus P=K_H and Q=K_A, and
\[
N=K_H\times K_A.
\]
So every normal subgroup of H×A splits, despite the two factor orders
having a common factor 7. Consequently
\[
D(G)=D(H)D(A).
\]

## 4. Final exact calculation

Since A is cyclic of order 833=7²·17,
\[
D(A)=\sigma(833)=(1+7+49)(1+17)=57\cdot18=1026.
\]
Also
\[
|H|=7\cdot13\cdot19\cdot27=46683,\qquad
|G|=46683\cdot833=38886939.
\]
Therefore
\[
D(G)=75803\cdot1026=77773878=2\cdot38886939=2|G|.
\]
This gives a nonabelian odd-order Leinster group of order 38,886,939.

This is one group, not an infinitude proof. The immediate Lean goal is to
formalise Sections 1–3, especially the Goursat/central-quotient splitting
argument, then seek a parameterised version.
