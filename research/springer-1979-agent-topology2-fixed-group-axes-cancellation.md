# Fixed-group NIU cancellation model: all five factors long at both real and inside-p places

This note gives a strong countermodel to trying to turn the exact trace-congruence lower cost into a contradiction by local axes placement, bounded width, or Nielsen cancellation alone. It sharpens the previously constructed cofinite-dense p-Schottky free group (growth2 c09e287). The same *fixed* rational NIU group accommodates exact long-factor cancellation for every depth M and every length threshold, even with pairwise distinct fixed endpoints at both places. It lacks the two crucial Springer features: density at the reserved prime and absence of finite quotients.

## 1. Construct one free group with uniform comparison of real and reserved-p translation lengths

Fix p and ε>0. In the p-reserved construction of c09e287, enumerate a countable basis of the restricted product away from p, including the real place, taking each basic open to have relatively compact real projection. For the ith target open O_i choose an archimedean bound C_i≥1 on the Euclidean operator norms of matrices in O_i and their inverses. (For determinant-one real 2×2 matrices the inverse has the same Euclidean operator norm.) Before choosing its p-expansion weight L_i, require

    log C_i ≤ ε (log p) L_i.

The earlier elementary double-shear construction makes L_i arbitrarily large while remaining in O_i, so this poses no restriction. As before choose all attracting/repelling balls pairwise disjoint in a proper subset of P¹(Q_p), all L_i≥1. The rational matrices g_i freely generate F, jointly dense at the real place and all finite places except p, p-discrete, and with every nonidentity element p-hyperbolic (hence no unipotents).

We now have an exact uniform comparison for *all* elements of this one F:

    **ℓ∞(w) ≤ ε (log p) ℓ_p(w).**

Indeed translation lengths are conjugacy-invariant, so conjugate a nonempty reduced word to a cyclically reduced word v=g_{i1}^{σ1}...g_{im}^{σm}. The powers v^n remain reduced and the prior p-ping-pong expansion inequality gives

    ||v^n||_p ≥ p^(n Σ_j L_ij).

In the type-preserving Bruhat–Tits action, d(o,v^n o)=2 log_p||v^n||_p, so dividing by n and taking the stable displacement gives ℓ_p(v)≥2 Σ_j L_ij. At the real place, submultiplicativity and the generator bounds give

    ℓ∞(v) ≤ 2 log ||v||∞ ≤ 2 Σ_j log C_ij
            ≤ 2 ε (log p) Σ_j L_ij ≤ ε (log p) ℓ_p(v).

Thus the same inequality holds for every conjugate w. No claim of subadditivity of stable translation length is used; the upper bound is through ordinary operator norms on a cyclically reduced representative, and the lower bound through its powers.

Let A=F∩SL₂(Z[1/p]). This residual is infinite rank in the fixed model: infinitely many basis open sets can be taken inside the real product with the full complementary integral compact K, and their assigned distinct free generators then lie in A. Those generators are a free subset independent of all the others, so A cannot be finitely generated (it contains an infinite subset of the given free basis). More formally, the abelianization of F maps these basis elements to linearly independent generators; the image of any finitely generated subgroup would be finitely generated. The mixed group F is discrete in SL₂(Q_p)×G just as in the residual branch, locally discrete already at the first factor.

For a complementary integer M, let U(M)≤K be the product congruence-open subgroup with principal depth v_q(M) at q|M, and B(M)=F∩U(M)≤A. The quadratic trace congruence cost (4521611) under NIU gives

    ℓ∞(b)+(log p)ℓ_p(b) ≥ 4log M−2log4

for every b∈B(M) nonidentity. Our uniform comparison therefore strengthens this to an actual inside-p lower bound:

    ℓ_p(b) ≥ (4log M−2log4)/((1+ε)log p).

The depth alone forces the p-translation length of every nonidentity inner factor to diverge in this fixed model; it cannot be hidden in archimedean growth.

## 2. Exact product of five arbitrarily long conjugates, simultaneously real and p-adic

Fix one nonidentity h∈F forever. Since F is torsion-free, tr(h)≠0 (a determinant-one trace-zero matrix has fourth power I), so at least one diagonal entry of h is nonzero.

Given arbitrary M and desired real length threshold R, complementary density supplies the universal four-factor decomposition of h in the complementary restricted product G=∏'_{q≠p} SL₂(Q_q):

    h_G = ∏_{j=1}^4 k_j u_j k_j⁻¹,  u_j∈U(M).

This is exactly the elementary/root decomposition of growth2's ad74be6, not using absence of finite quotients. Identity factors can pad it to four.

We independently prescribe real targets. Choose a large T and D=diag(e^T,e^-T), or its inverse. Take the four provisional conjugator targets to be I and all four inner targets to be D. Then their product is D^4. Choose the sign of T so that

    C₅ = D^-4 h_R

has one exponentially growing diagonal trace term from a nonzero diagonal entry of h. For sufficiently large |T| all five real matrices D,D,D,D,C₅ are hyperbolic of translation lengths greater than R+1. In fact each of the first four has length 2|T| and the last has length asymptotic to 8|T|.

We can and do perturb the four real targets to C₁,...,C₄ arbitrarily close to D so that C₅=(C₁...C₄)⁻¹ h_R remains long hyperbolic, and the five hyperbolics have pairwise disjoint real fixed-point pairs. Here is an exact genericity justification at the real place, not rational specialization. In the open neighborhood of the four-tuple where all five lengths exceed R+1, equality of any two fixed points of a pair of hyperbolics is a closed condition. For two of the first four, holding one fixed and varying the other locally, the bad set is a union of two line-stabilizer Borels, each with empty interior. For C₅ and C_j, hold C_j fixed and vary some C_l with l≠j; the resulting C₅ ranges over an open neighborhood by the inversion/multiplication diffeomorphism of SL₂(R), so again the bad set has empty interior. The finite union of all these closed nowhere-dense conditions cannot exhaust the open neighborhood. This proves the simultaneous perturbation claim.

Use the **joint density of the fixed F at real and complementary places** to choose actual rational conjugators k'_j∈F approximating k_j in G and I in SL₂(R), and actual inner elements b_j∈F∩U(M)=B(M) approximating u_j in G and C_j in SL₂(R). U(M) is open, so the latter membership holds throughout a sufficiently small approximating neighborhood. Let

    P = ∏_{j=1}^4 k'_j b_j (k'_j)⁻¹.

The complementary approximations may be chosen accurately enough that P⁻¹ h lies in U(M), since the exact complementary product was h_G and U(M) is open. Independently the archimedean approximations may be chosen accurately enough that the four conjugated factors and the final correction

    b₅ = P⁻¹ h

are all hyperbolic with real translation lengths greater than R and pairwise disjoint real fixed-point pairs. This uses only openness of the chosen archimedean properties and continuity of multiplication/inversion, even though the required accuracy may be exponentially small in |T|. The given joint density supplies it without any denominator-cost assertion.

We have obtained the *exact rational identity in the same fixed F*

    **h = (k'_1 b₁ (k'_1)⁻¹) ... (k'_4 b₄ (k'_4)⁻¹) b₅,**

where all five b_j are nonidentity elements of B(M). All five conjugated factors have real translation lengths greater than R, and reserved-p translation lengths at least

    (4log M−2log4)/((1+ε)log p).

Indeed the inside-p bound is conjugacy invariant. The uniform comparison of §1 also implies the p-length exceeds R/(ε log p), so the two thresholds can be arbitrarily large even with fixed M if desired. Every parameter uses one prechosen F, one fixed h.

## 3. Distinct endpoints at the p-place as well

The real perturbation above guarantees no two of the five hyperbolic rational factors commute, since commuting real hyperbolics have the same fixed-point pair. In an NIU subgroup of SL₂(Q), two noncommuting elements cannot share an eigenline over any completion if they are semisimple with distinct eigenvalues and split in that completion:

- If the shared eigenline is rational, put it in triangular form in a rational basis. The commutator is then upper triangular with both diagonal entries 1, hence unipotent. NIU forces it to be the identity.
- If the shared eigenline is nonrational, its affine coordinate lies in a quadratic extension of Q (it solves the characteristic fixed-line quadratic). The other Galois conjugate is therefore also fixed by both rational matrices. They diagonalize in the same pair of lines, so commute.

Thus the five rational hyperbolics in the exact product have pairwise disjoint fixed-point pairs at the reserved p too. Their arbitrary long cancellation does not rely on sharing an axis or a fixed endpoint. Their axes can have long finite common segments, of course; the arithmetic constructions supply no uniform upper bound on such overlap.

## 4. Consequences and limits

This proves that, even in a **fixed** rational NIU group with:
- joint real and complementary finite-adelic density,
- inside-p discreteness, infinite-rank residual A, and mixed discreteness,
- uniform congruence normal-generation width five,
- the exact quadratic trace-congruence lower bound and even uniform real-length domination by p-length,
- pairwise distinct fixed endpoints at both inside-p and real places,

a bounded product of conjugates of arbitrarily long deep-congruence elements can equal a fixed nonidentity h. Actual long simultaneous cancellation is unavoidable in this model; local axes placement and ordinary reduced-word estimates do not exclude it.

This complements (rather than reproduces) the growth2 exact finite Schottky configuration, which attains the sharp complementary conjugator-cost lower bound by a two-factor explicit matrix identity. Here we obtain global fixed-group uniformity over all M and any length threshold, but no optimization of the complementary conjugator denominators beyond existence.

The model still fails inside-p density (its entire F, not only A, is p-discrete), and as a free group it has many finite quotients and nonstandard finite-dimensional representations. Those omissions are essential: the model gives no counterexample to Springer, and does not disprove a possible cancellation restriction using full uniqueness/absence of finite quotients *together with* inside-p density of H. It establishes that NIU, distinct endpoints, simultaneous length growth, mixed properness and bounded normal width alone cannot be the decisive new ingredient.
