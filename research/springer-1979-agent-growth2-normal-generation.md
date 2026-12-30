# Finite-index residual subgroups boundedly normally generate H

2026-12-30. This is a new use of the **absence of finite quotients** of a hypothetical H, distinct from the earlier height and Hecke arguments. It establishes explicit bounded normal generation by every finite-index subgroup of the minimal residual group A, and quantitative complementary-denominator costs for congruence variants. It does not prove NIU impossible.

In the finite-adelically-discrete branch, let S be a minimal finite infinite denominator support, A=H∩SL₂(Z[1/S]); use complementary density of 3c7bd91:

G=∏'_{q∉S} SL₂(Q_q), K=∏_{q∉S} SL₂(Z_q), closure(H)=G, A=H∩K, closure(A)=K

in the complementary projection. In this note H is identified with its faithful rational projection to G. Assume H has no nontrivial finite quotient. A is commensurated by H and discrete in each inside-S factor.

## 1. Compact-kernel coset completions

Let B≤A have finite index d=[A:B]. Then B is commensurated by H as well. Let G_C, for C=A or B, denote the closure of the permutation image of H on the countable set H/C in the pointwise topology (the usual Schlichting completion). The kernel of H→G_C is contained in C, and the stabilizer of the base coset is the compact open closure of C: compactness follows because every C-orbit in H/C is finite by commensuration (embed into a product of its finite permutation groups).

Likewise closure(A) in G_B is compact, since each A-orbit on H/B is finite: [A:A∩hBh⁻¹] is finite. The map H/B→H/A is a partition into finite blocks of size d. The full permutation closure G_B preserves that partition (both a permutation and its inverse preserve the block relation, as is true before closure). Thus it acts continuously on the block set, giving

π:G_B→G_A.

The stabilizer of the base block is the compact open closure of A (the open-and-closed stabilizer intersects dense H in A). Image of this compact open subgroup is compact and equals the base stabilizer in G_A by density of A there. The whole image of π is surjective: it contains dense H, and if g∈G_A, approximate in its open left coset of the base stabilizer by an image of H, then multiply by an element of that stabilizer, which is already in the image. The kernel N of π is compact, lying inside closure(A). Also

[N:N∩closure(B)]≤d,

because [closure(A):closure(B)]=d (same finite base block).

By complementary density H/A identifies with G/K, and the permutation closure G_A is the image of G acting on G/K (equivalently its quotient by the compact action kernel contained in K). To see the image is closed, if a permutation lies in its closure, choose an image element agreeing at the base coset, so after translation it lies in closure of the image of the compact base stabilizer K; this image is compact and closed. Thus all statements about continuous discrete quotients and bounded normal generation of G pass to G_A.

In particular G_A has no nontrivial continuous discrete quotient. Indeed any kernel of such a quotient is open and normal, hence contains in each supported local factor a neighborhood of identity. In SL₂(Q_q) its intersection with each additive elementary root group contains a neighborhood of zero; diagonal conjugations shrink/enlarge any root parameter into that neighborhood. Therefore the kernel contains both root groups and all of the factor. Finite-supported factors are dense in the restricted product, and the kernel is closed, so the quotient is trivial.

## 2. Normal generation (including noncongruence finite-index subgroups)

Let D=H/normalClosure_H(B), with the discrete topology. This quotient extends to a continuous surjective homomorphism G_B→D: it is continuous on H for the permutation topology because its kernel contains B, the preimage of the open base stabilizer, and thus extends to the closure (a convergent sequence/net in G_B from H has eventually constant D-image, since differences approach identity; independence and multiplicativity follow similarly). Any kernel of H→G_B lies in B, so there is no ambiguity from using the permutation image.

The compact kernel N of π has finite image F in the discrete D, and F is normal. The quotient D/F factors continuously through G_A. For precision, π is a quotient map: it maps the compact open base-block stabilizer onto the compact open base stabilizer; the restricted surjection of compact groups is a quotient and open (quotient by a closed normal subgroup), and translating gives openness on the whole group. As G_A has no continuous nontrivial discrete quotient, D/F is trivial. Hence D=F is finite, and H having no finite quotients gives D=1.

**Therefore every finite-index B≤A normally generates H**, even when B is not open in the congruence topology induced by G.

Without the no-finite-quotients hypothesis, what has been proved is still that H/normalClosure_H(B) is finite. This distinction matters: the real-reserved free model 775f109 is not asserted to satisfy the conclusion for arbitrary B.

## 3. Explicit bounded normal-generation width

In fact every h∈H is a product of at most **9d−3 conjugates of elements of B**, with d=[A:B]. Here inverses do not count separately since B is a subgroup.

First, G is boundedly normally generated, in ≤4 factors, by any compact open subgroup U≤K. Such U contains all K_q outside a finite set and principal congruence subgroups at the remaining primes. At a local factor every determinant-one matrix with nonzero lower-left entry c has Gauss decomposition E((a−1)/c)F(c)E((d−1)/c), and if c=0 multiply by F(1) first to get a nonzero lower-left entry, using at most four elementary factors. Any elementary root matrix belongs to a conjugate of any prescribed local principal congruence subgroup, by diagonal scaling. For finitely many exceptional primes combine these four factors and conjugators across primes. At every remaining prime g_q is integral and K_q is allowed, so put g_q itself in the first factor and use identity for the other three. All conjugators lie in the restricted product and the four inner factors in U. This proves the bound and transfers to G_A. The image π(closure(B)) is compact open in G_A because closure(B) is of finite index in closure(A) and its image finite index in the compact open base stabilizer. Equivalently its preimage in G is an open compact subgroup of K. Thus the same ≤4 bound applies to this image.

Let W_m⊂G_B denote products of at most m conjugates of closure(B) by arbitrary elements of G_B. The union W_∞ is an open subgroup (contains the open closure(B)); it is also closed as an open subgroup. It contains dense H by §2, so W_∞=G_B. Moreover π(W_4)=G_A by the preceding paragraph, lifting conjugators.

Set D_N=N∩W_9 and C=N∩closure(B); C has index ≤d in N. Then D_N generates N. Indeed write any n∈N as x₁...x_l with x_i∈W₁. For each partial product choose s_i∈W₄ with π(s_i)=π(x₁...x_i), using s₀=s_l=1. Each s_(i−1)x_i s_i⁻¹ belongs to N∩W₉, and their product telescopes to n. The generating set D_N is symmetric and contains C.

The finite Schreier graph of C\N under right multiplication by D_N is connected and has ≤d vertices. Any n∈N is thus c times a product of at most d−1 members of D_N (follow a shortest path to Cn). Consequently

N⊂W_(1+9(d−1)).

Since π(W₄)=G_A, every element of G_B belongs to W_(4+1+9(d−1)). To transfer to H, approximate the finitely many conjugators by elements of H and the inner closure(B) elements by elements of B; the resulting product in H can be made to agree with the target modulo the open base stabilizer closure(B). The remaining error in H lies in B, giving one extra factor. Total width ≤4+1+9(d−1)+1=9d−3.

This proof does not assume finite generation of A or B. No finite quotient of H is used exactly to pass from §2 to W_∞=G_B; without that step no general such bound is claimed.

A sharper special case needs **no** finite-quotients assumption: if B=A∩U where U≤K is compact open, then H is boundedly normally generated by B in **≤5 factors**. Apply the ≤4 product in G itself and approximate inner U-elements by B (dense in U) and conjugators by H (dense in G). The last error lands in U∩H=B. In particular any arbitrarily deep simultaneous congruence subgroup of A normally generates H with this uniform width.

## 4. Quantitative complementary cost for deep-congruence normal generation

Let M=∏_{q∉S}q^(n_q) be a finite integer supported outside S, and B(M)=A∩∏_{q|M}K_q(n_q), with other outside factors integral. By §3 every h∈H has a representation

h=∏_{j=1}^r g_j b_j g_j⁻¹,  b_j∈B(M), r≤5.

Fix h≠1; take all q|M outside its denominator support as well. Let e_q=v_q(h−I) be the minimum of the four entry valuations of h−I (zeros assigned +∞), a nonnegative finite integer. Only finitely many such q have e_q>0. Put k_{j,q}=log_q||g_j||_q≥0. Then

v_q(g_j b_j g_j⁻¹−I)≥n_q−2k_{j,q}.

If all 2k_{j,q}<n_q−e_q, every factor is congruent to I modulo q^(e_q+1), and so is their product, contrary to the choice of e_q. Thus at least one conjugator at each q has k_{j,q}≥(n_q−e_q)/2 (if positive). Summing gives

**∏_{j=1}^r D_out(g_j) ≥ (M/C_h)^(1/2),**

where C_h is the fixed product ∏_{q∉S, h integral at q} q^e_q. In particular one of the at most five conjugators must have D_out≥(M/C_h)^(1/10). Bounded normal width does not mean bounded arithmetic cost independent of congruence depth.

There is also an honest upper cost using the constructive local decompositions. For each fixed h and M as above, at every q|M, h is integral. An integral SL₂ matrix has a decomposition into at most four integral elementary root matrices: if its lower-left entry is a unit use the three-factor formula; otherwise its upper-left entry is a unit, and pre-multiplication by F(1) makes the lower-left entry a unit (nonunit+unit is unit), then undo that factor. Each integral elementary parameter can be conjugated into K_q(n_q) via diag(q^l,q^(−l)) or its inverse with l=ceil(n_q/2). At primes of h's fixed denominator use a fixed local decomposition and conjugators independent of M; elsewhere put h_q itself in the first integral factor. Combine across primes as before. The four adelic conjugators have complementary denominator ≤C'_h∏_{q|M}q^ceil(n_q/2). By H-density approximate those conjugators sufficiently closely to preserve their exact local norms (including integrality outside the finite support), and approximate the four inner factors by elements of B(M). The last correction is in B(M) with identity conjugator. Thus there is such a ≤5-factor decomposition with each conjugator satisfying

**D_out(g_j) ≤ C'_h sqrt(M·squarefreeParityPart(M)).**

The lower and upper costs are compatible. Neither controls norms at the minimal-support primes or real height. In particular one cannot infer that the conjugators are p-small in a fixed residual tree, or that p-small approximants have unexpectedly low complementary denominators. These are still necessary new inputs.

## 5. Status

This proves a strong bounded-normal-generation property specifically from absence of finite quotients, and gives a direct arithmetic cost accounting for normal words through deep congruence subgroups. It does not assert that A has finite-index congruence subgroup property: arbitrary B may have a nontrivial compact completion kernel, and the proof explicitly accommodates it.

The residual p-discrete A can have large p-norms inside deep congruence subgroups, and conjugation preserves p-translation length; bounded products of conjugates can nevertheless have cancellations. No quantitative bound excluding such cancellations has been proved. Thus the width theorem has not yet been turned into an NIU contradiction or an upper-cost approximation theorem in the residual p-direction.
