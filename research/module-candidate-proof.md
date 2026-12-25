# A third odd-order nonabelian Leinster construction

This is a mathematical proof dossier for the elementary-module example.
The numerical identities are also checked in
`Leinster/ModuleKernelArithmetic.lean`. The full group construction
and subgroup classification have not yet been formalised in Lean.

## 1. The module and the action

Let
[
V=(C_7)^2	imes C_{13}	imes C_{19}.
]
Define an automorphism (alpha) of (V) by scalar multiplication on
the four cyclic coordinates:
[
alpha(x_1,x_2,y,z)=(2x_1,2x_2,3y,7z).
]
The scalar congruences are
[
2^3equiv1pmod7,qquad
3^3equiv1pmod{13},qquad
7^3equiv1pmod{19},
]
and none of the three scalars is 1 in its respective field. Hence
(alpha) has exact order 3.

Moreover, (alpha-1) is an automorphism of (V): its coordinate
scalars are (1,1,2,6), all units in their respective cyclic groups.
In particular, (alpha) has no nonzero fixed point, and
[
{alpha(v)-v:vin V}=V.
]

Let
[
H=Vtimes_{alpha} C_3.
]
Then (|V|=7^2cdot13cdot19=12103) and (|H|=36309).

## 2. Complete normal-subgroup classification of H

Every subgroup (Wle V) is invariant under (alpha). Indeed, the
automorphism is multiplication by a unit on each primary component;
equivalently, it is multiplication by one integer modulo the exponent
of (V). A subgroup is closed under integer multiples, and the inverse
scalar is also an integer modulo that exponent. Thus every (Wle V)
is normal in (H).

Now let (N	riangleleft H). Its projection to (C_3) is either
trivial or all of (C_3).

- If the projection is trivial, then (Nle V), so (N=W) for an
  arbitrary subgroup (Wle V).
- If the projection is all of (C_3), choose (xin N) projecting to
  a generator of (C_3). For every (vin V), normality gives
  ([v,x]in Ncap V). These commutators run through all of (V),
  because their module coordinates are (alpha(v)-v) and
  (alpha-1) is surjective. Hence (Vle N), and then (N=H).

Therefore the normal subgroups of (H) are exactly all subgroups of
(V), together with (H) itself. Consequently
[
D(H)=D(V)+|H|.
]

## 3. Computing D(V)

The three primary components have pairwise coprime orders, so every
subgroup of their direct product splits into its primary components.
Thus their subgroup-order sums multiply.

For ((C_7)^2), the subgroups are the zero subgroup, the whole group,
and the eight one-dimensional subspaces. Therefore
[
D((C_7)^2)=1+8cdot7+49=106.
]
Also (D(C_{13})=1+13=14) and (D(C_{19})=1+19=20). Hence
[
D(V)=106cdot14cdot20=29680,
]
and
[
D(H)=29680+36309=65989.
]

## 4. The cyclic correction and the final group

Set
[
n=103697=11^2cdot857.
]
The number 857 is prime, so the divisor sum of the cyclic group is
[
D(C_n)=sigma(n)
=(1+11+11^2)(1+857)
=133cdot858
=114114.
]
The orders (36309=3cdot7^2cdot13cdot19) and
(n=11^2cdot857) are coprime. For finite groups of coprime orders,
every subgroup of the direct product splits into the product of its
projections, so the normal-subgroup order sum is multiplicative.

Define
[
G=H	imes C_{103697}.
]
Then
[
|G|=36309cdot103697=3765134373,
]
and
[
egin{aligned}
D(G)
&=D(H)D(C_n)\
&=65989cdot114114\
&=7530268746\
&=2cdot3765134373\
&=2|G|.
end{aligned}
]
Thus (G) is a nonabelian odd-order Leinster group.

## 5. What this does and does not establish

This is a third concrete odd-order nonabelian Leinster group, not merely
an unexplained numerical ratio. Its order is 3,765,134,373. The
group-theoretic proof above is complete on paper, while the Lean
formalisation currently checks the exact factorisations and final
integer identity but does not yet define this semidirect product or
formalise the subgroup classification of (H).

It does not prove infinitude. The finite searches over abelian kernels
have found only three parameter matches in their stated bounds.
