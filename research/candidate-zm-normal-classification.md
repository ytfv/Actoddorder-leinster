# Normal-subgroup classification for the concrete ZM core

This note gives a short group-theoretic route for completing the formal
verification of the 38,886,939-order candidate.

## The core

Let

    G = C_1729 ⋊ C_27,

where a generator b of C_27 acts on a generator a of C_1729 by

    b a b⁻¹ = a^653.

The arithmetic certificates in `Leinster/CandidateZM.lean` verify

    1729 = 7·13·19,
    653^3 ≡ 1 (mod 1729),
    gcd(653-1,1729)=1.

Thus the action has exact order three and is fixed-point-free whenever
it is nontrivial. Its kernel in C_27 is the unique subgroup C_9.

Let H be the preimage of this action kernel. Then

    H ≅ C_1729 × C_9 ≅ C_15561,
    [G:H]=3.

In particular H is cyclic and normal. Every subgroup of H is
characteristic in H, hence normal in G.

## There are no other proper normal subgroups

The commutator subgroup of G is C_1729. Indeed, the quotient G/C_1729
is cyclic, while multiplication by 653−1=652 is invertible modulo
1729, so commutators with b generate all of C_1729.

Now let N be normal in G but not contained in H. Since G/H has prime
order three, NH=G. Hence G/N is a quotient of the cyclic group H and
is therefore abelian. Thus G'≤N, so C_1729≤N. Passing to G/C_1729
≅C_27, the subgroup N/C_1729 is not contained in C_9; the only such
subgroup is all of C_27. Therefore N=G.

Consequently the proper normal subgroups of G are exactly the
subgroups of H, together with G itself.

## Exact normal-subgroup sum

Since H is cyclic,

    D(H) = σ(15561)
         = σ(3²) σ(7) σ(13) σ(19)
         = 13·8·14·20
         = 29120.

Therefore

    D(G) = D(H)+|G|
         = 29120+46683
         = 75803.

## Quotient-center bound for Goursat splitting

For any normal N≤H, the quotient G/N has the form
(C_1729/(N∩C_1729)) ⋊ (C_27/D), with D≤C_9.
If the first factor is nontrivial, the induced scalar action remains
fixed-point-free because 652 is a unit modulo every divisor of 1729.
Hence its center has trivial intersection with that first factor and
embeds into the image of C_9. If the first factor is trivial, G/N is
a quotient of C_27. Thus in every case

    |Z(G/N)| divides 27.

The same holds for N=G trivially. Since gcd(27,833)=1, no nontrivial
common central quotient can occur between a quotient of G and a
quotient of C_833. Goursat's lemma therefore forces every normal
subgroup of G×C_833 to split coordinatewise.

Finally,

    D(C_833)=σ(833)=σ(7²)σ(17)=57·18=1026,

and

    75803·1026 = 2·46683·833 = 77773878.

So the product is an odd-order Leinster group of order 38,886,939.

This proves the candidate mathematically, conditional only on the
displayed normal-quotient center argument and the standard Goursat
splitting lemma. The remaining formal task is to encode the core
normal-subgroup classification and quotient-center bound in Lean.
