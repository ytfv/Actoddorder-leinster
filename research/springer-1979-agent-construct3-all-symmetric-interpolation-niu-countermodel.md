# Simultaneous integral interpolation in every symmetric power does not detect unipotents

This note isolates a limitation of the group-ring route. It does NOT produce a Springer counterexample: the concrete group below is free and does not have the required representation uniqueness or absence of finite quotients.

## Algebraic theorem

Let H≤SL₂(Q) be Zariski-dense. Suppose for every prime p there is h_p∈H with v_p(tr h_p)<0. For every integer n≥1 the simultaneous map

  Z[H] → Z × ∏_{j=1}^n M_{j+1}(Q),
  h ↦ (1, Sym¹h, …, Symⁿh)

is surjective, without any perfectness hypothesis.

Proof. Let R denote its image and B the rational product algebra including the degree-zero factor Q. The rational span of R is B, by distinct irreducibility of the symmetric powers and simultaneous Burnside density. Hence for every matrix unit E_ab in an individual positive-degree factor, some positive integer multiple of E_ab lies in R, with zero components in all other factors including degree zero.

Fix p and a positive-degree factor j. Work with R_(p)=Z_(p)R inside B. The trace condition implies h_p has eigenvalues λ,λ^-1 in Q_p with |λ|_p>1: the discriminant is t²(1−4/t²), and the second factor has a square root in Q_p (also for p=2, where v_2(4/t²)>2). Thus Sym^j(h_p)^m has entries of unbounded absolute p-adic value as m→∞. Indeed conjugate over Q_p to a diagonal matrix whose λ^{jm} entry grows; bounded entries in a fixed rational basis would contradict this after a fixed basis change.

Choose one fixed integer d>0 clearing the denominators of all isolated rational matrix units in this factor. For any desired position (u,v), multiplication of a group element by isolated matrix units shows

  dE_{ua} · r(h_p^m) · dE_{bv}
  = d² (Sym^j(h_p)^m)_{ab} E_{uv} ∈ R.

For arbitrarily large n the rational coefficient has valuation below −n, by choosing m,a,b. Its p-adic unit part is invertible in Z_(p). Hence p^{-n}E_{uv}∈R_(p) for all n, and Q E_{uv}⊂R_(p). Thus all positive-degree factors occur independently in R_(p). Subtract these components from the identity to isolate the degree-zero coordinate 1, giving

  R_(p) = Z_(p) × ∏_{j=1}^n M_{j+1}(Q).

Finally membership in every localization implies membership in R itself. For x in the displayed target, the ideal {k∈Z : kx∈R} is nonzero since QR=B. Local membership at p says it contains a number not divisible by p. Since this holds for every prime the ideal is Z, so x∈R. QED.

## Explicit NIU countermodel to the interpolation-only implication

Enumerate the primes p_1,p_2,… . Choose pairwise disjoint small bounded closed intervals I_i^+,I_i^- of the real projective line, with rational interior points a_i^+,a_i^- and gaps between intervals. For example place all intervals in (0,1), using an infinite sequence of disjoint rational subintervals accumulating only at 0. Choose P_i∈GL₂(Q) sending the two coordinate lines to a_i^+,a_i^-.

For sufficiently large integer k_i set

  g_i = P_i diag(p_i^{k_i},p_i^{-k_i}) P_i^-1.

Its positive action maps the complement of I_i^- strictly into the interior of I_i^+, and its inverse maps the complement of I_i^+ strictly into I_i^-. This is the elementary north-south dynamics of a real hyperbolic matrix, and each exponent can be chosen separately because the two specified intervals alone determine its inclusion requirements.

The group H=〈g_i : i≥1〉 is a free group by ping-pong. More strongly every nonidentity cyclically reduced word is hyperbolic: it maps the appropriate attracting closed interval strictly into its own interior, and the inverse does the same on a disjoint repelling interval. Each interval supplies a real fixed point by the intermediate value theorem, and ping-pong rules out the identity; hence the two fixed points are distinct and the matrix is hyperbolic. Conjugating cyclically reduced words proves NIU for the whole group.

H is Zariski-dense because two generators have disjoint eigenline pairs and nontrivial infinite powers. A proper algebraic subgroup of SL₂ is finite, triangularizable, or contained in a torus normalizer; none contains these two hyperbolic generators. Finally

  tr g_i = p_i^{k_i}+p_i^{-k_i}

has p_i-valuation −k_i. All hypotheses of the algebraic theorem hold.

Consequently, for every U∈SL₂(Q), including a nontrivial rational unipotent absent from H, and every n, the entire exact tuple (1,U, Sym²U,…,SymⁿU) is realized by an integral linear combination of group elements of this NIU H. The coefficient identities at every finite level, not merely the degree-two linear span, are therefore insufficient to recover a group element.

The sparse interpolation bridge remains valid: the support of such interpolants must grow beyond 2n. This example shows why any upper support bound, coefficient-positivity argument, or other group-like conclusion must genuinely use additional hypotheses beyond Zariski density, every-prime unboundedness, and full simultaneous integral interpolation. No such bound from perfectness or full character uniqueness has been obtained here.
