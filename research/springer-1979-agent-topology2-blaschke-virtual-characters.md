# Blaschke obstruction to absolute continuity and virtual Green characters

This note answers the proposed stationary-walk route negatively under the established real critical convergence. It also analyzes precisely what character-automorphic Green functions contribute under commensuration. No proof of Springer is claimed.

## 1. Exact characterization of the ambient-exponent divergence condition by AC harmonic measures

**Theorem.** For a nonelementary discrete Fuchsian group A, the following are equivalent:

1. The ambient-exponent series Σ_{a∈A} exp(−d(o,a o)) diverges.
2. There exists a probability measure μ generating A as a semigroup whose hitting/stationary measure on S¹ is the normalized visual Lebesgue measure at o.
3. There exists such a generating μ whose hitting measure has a nonzero absolutely continuous part relative to visual Lebesgue.

There is no moment or entropy assumption in the negative direction 3⇒1.

Proof. Choose the disk model with o=0, generic with trivial stabilizer (finite stabilizers can instead be removed projectively). Suppose the series converges. The orbit points z_a=a o form a Blaschke sequence, since 1−|z_a| is comparable to exp(−d(o,z_a)). Form the nonconstant bounded holomorphic Blaschke product
```
B(z)=∏_{w∈A o} b_w(z),
```
including the factor z for w=o; |b_w(z)| is the pseudohyperbolic distance between z and w. The product converges by the Blaschke condition. Since a∈A permutes the orbit and preserves pseudohyperbolic distance, |B(a z)|=|B(z)| on the disk. Their ratio extends across zeros and has constant unit modulus, giving
```
B(a z)=χ(a) B(z),   χ:A→S¹ a character.
```
This is the classical character-automorphic Green product (Pommerenke, *On the Green's function of Fuchsian groups*, 1976, https://www.acadsci.fi/mathematica/Vol02/vol02pp409-427.pdf). B has unimodular nontangential boundary values B* Lebesgue-a.e., and Möbius maps preserve nontangential convergence and visual measure class, so B*(a ξ)=χ(a)B*(ξ) a.e. Each level set of B* has Lebesgue measure zero by boundary uniqueness for nonconstant bounded analytic functions.

For a generating law μ, its non-elementary real random walk has a unique stationary hitting measure ν on S¹ and this measured boundary is a μ-boundary (Maher–Tiozzo, arXiv:1410.4173, boundary convergence/uniqueness and proximality, no moment assumptions). Since every a is Lebesgue-nonsingular, Lebesgue decomposition of the stationary equation shows its normalized AC component, if nonzero, is itself stationary. Uniqueness then gives ν≪Lebesgue. But B* pushes this μ-boundary to a μ-boundary of the compact rotations χ(A) on S¹, by equivariance. A compact rotation action has no nondirac proximal probability: all translates of any probability form a compact orbit in weak topology, and a Dirac measure can lie in this orbit only if the original is Dirac. Hence B*_*ν must be Dirac. This contradicts the Lebesgue-null level sets. Thus ν is singular for every generating law.

In particular exact Lebesgue stationarity can be disproved even without boundary theory: remove the factor at o and take a bounded Blaschke product C with C(o)≠0 vanishing on the rest of the orbit. If Lebesgue at o is μ-stationary, Poisson integration gives C(o)=Σ_a μ(a) C(a o)=μ(Stab(o)) C(o); thus μ is supported on the stabilizer.

Conversely divergence at exponent 1 makes the Brownian quotient recurrent by the Green-periodization criterion (Green kernel ∼exp(−distance)). Lyons–Sullivan discretization on the recurrent separated orbit supplies a generating law realizing visual circle as its Poisson boundary (Ballmann–Ledrappier 1996, main theorem and orbit paragraph, https://smf.emath.fr/publications/discretization-positive-harmonic-functions-riemannian-manifolds-and-martin-boundary). This proves 1⇒2⇒3. No finite first moment is claimed in that general recurrence construction.

**Literature route:** Connell–Muchnik, *Harmonicity of quasiconformal measures and Poisson boundaries of hyperbolic spaces*, arXiv:math/0408355, require the chosen continuous quasiconformal measure to give full measure to the radial limit set; in cocompact CAT(-1) setting they additionally obtain finite first moment. The needed visual full radial measure fails for convergence-type Fuchsian groups by Hopf–Tsuji–Sullivan (or the direct shadow covering estimate and Borel–Cantelli). Their spike construction cannot bypass the exact Blaschke obstruction. The Gibbs variant arXiv:math/0507033 is not a theorem giving visual stationary walks on arbitrary infinitely generated first-kind convergence groups. First-kind limit set alone does not imply radial full measure.

Consequently the proposed AC random-walk route cannot succeed for the actual real-discrete commensurated core unless one first disproves its established critical convergence. This also strengthens our previous harmonic singularity result by eliminating finite entropy/first moment assumptions and the need for outside local density in the singularity proof itself.

## 2. Exact basepoint and finite-index transfer covariance

Now assume A is the real-discrete commensurated rational core, with convergence at exponent 1. Pass to torsionfree finite index if necessary. For any finite-index B≤A and w∈H², let B_{B,w}(z) be the Blaschke product with zero orbit B w; its modulus is exp(−G_{B\H²}(z,w)), with Green kernel normalized to have logarithmic singularity. Write χ_{B,w}:B→S¹ for its automorphic character. This does not depend on multiplying B_{B,w} by a unit scalar.

For C≤B of finite index,
```
B_{B,w}=unit scalar × ∏_{r∈C\B} B_{C,rw},
χ_{B,w}|_C = ∏_{r∈C\B} χ_{C,rw}.              (1)
```
The orbit decomposes as a disjoint union of C-orbits; multiply the corresponding modulus products and use the constant-modulus ratio. Convergence persists under finite-index passage. For h∈Comm(A),
```
χ_{hBh^-1,h w}(h b h^-1)=χ_{B,w}(b).         (2)
```
This is exact from invariance of pseudohyperbolic distance/Green kernel under simultaneous isometry.

Let V_virt be the restriction direct limit of Hom(B,R) over finite-index B≤A (for circle-valued characters use the analogous abelian direct limit; torsion characters become trivial virtually). H acts by conjugation and restriction to common finite-index cores. Equations (1),(2) express **transfer sums over basepoints**, not equality of individual rays. For h∈H and C=B∩hBh^-1,
```
(hχ_{B,w})|_C = ∏_{r∈C\hBh^-1} χ_{C,r h w},
χ_{B,w}|_C = ∏_{r∈C\B} χ_{C,r w}.
```
The two multisets of points need not coincide. Dense commensuration does not imply pointwise invariance of these characters, and averaging over the full real orbit would require an invariant finite measure not available on the plane or infinite-volume quotient. Projective continuity of the conformal cone cannot be substituted: here the operation is transfer of products across differing finite covers.

## 3. The Green-character period map realizes intersection pairing

Let S=B\H² be torsionfree and Greenian. At each w∈S, the character χ_w can be regarded as a homomorphism on H_1(S,Z). For a smooth closed loop α, it is given by a Green-conjugate period
```
χ_w(α)=exp(i ∮_α d_z^c (−G_S(z,w))).
```
The integral is defined as a real number for w off α; the exponent extends smoothly as w crosses α. To verify the crossing behavior, in an oriented local holomorphic coordinate the singular part of −G_S(z,w) is log|z−w|, whose conjugate differential is d arg(z−w). On a short arc of α approximated by an oriented straight line from −r to r, taking w=i y gives integral of y/(x²+y²) dx, with limits ±π on opposite sides. Thus the real period jumps by ±2π at a transverse crossing; the regular Green part is continuous. The exponent removes the jump (locally the exponent of the singular arc integral is the ratio of endpoint directions, smooth away from arc endpoints). Consequently the circle-valued function χ_.(α) has an unambiguous smooth differential d arg χ_.(α), and for a transverse closed loop β,
```
(1/2π) ∮_β d arg χ_w(α) = ± I(α,β),          (3)
```
where I is algebraic intersection, global sign depending only on d^c convention. Indeed the uncorrected real integral is single-valued off α, so the continuous lift around β accumulates exactly the negative sum of crossing jumps.

In particular let V_B be the real span in Hom(B,R) of all differential tangent vectors of w↦χ_w, i.e. w-point tangent v paired with α↦d(arg χ_w(α))(v). Whenever S has an embedded compact genus-g subsurface, choose α_1,...,α_{2g} and β_1,...,β_{2g} with nondegenerate intersection matrix. The evaluation of V_B on these α_j has rank at least 2g: integrated tangent vectors along the β-loops have full-rank period matrix by (3). Formally, if the evaluated span were smaller, its finite-dimensional orthogonal complement would give a nonzero relation among all tangent evaluations and then among all their integrals, impossible. Hence dim V_B≥2g.

Restriction of real characters to a finite-index subgroup is injective (every b has a positive power in that subgroup). Thus this lower bound survives in V_virt.

## 4. Unbounded virtual rank from finite covers, even if original genus is finite

The actual rational A has a torsionfree finite-index subgroup A_0. For clarity, projective elliptic orders in SL2(Q) are only 2 and 3 by rational trace; the infinite-area noncompact orientable quotient orbifold has fundamental group a free product of elliptic cyclic factors and a free group (standard compact subsurface exhaustion). Map each elliptic cyclic factor injectively to C6 and the free generators trivially. All torsion is conjugate to a factor, so the kernel is torsionfree finite index. Its quotient S_0 is a noncompact orientable surface, and A_0 is free (possibly infinite rank). Non-elementarity gives an embedded incompressible compact subsurface C of negative Euler characteristic, which can be taken to be a pair of pants or one-holed torus (choose a compact core with essential curves; distinguish planar and positive-genus cases).

Let P=π1(C)≤A_0, a finitely generated free subgroup. By Marshall Hall's theorem it is a virtual retract: P lies in a finite-rank free factor of A_0, is a free factor in some finite-index subgroup of that factor, and the preimage under the free-factor retraction gives a finite-index A_1≤A_0 containing P with a retraction r:A_1→P. The compact surface C lifts embedded to A_1\H². For any finite-index P'≤P, B=r^-1(P') is finite index in A_1 and B∩P=P'; the corresponding lifted component of C is the finite cover prescribed by P'. These compact embedded covers can have arbitrarily large genus:

- Pair of pants: for odd n use a cyclic degree-n cover with two boundary loop monodromies +1,+1 and third −2 in Z/n. All three boundary monodromies are n-cycles, so the cover has three boundary components and Euler characteristic −n, giving genus (n−1)/2.
- One-holed torus: for odd n represent its two free generators by the permutations a:x↦x+1 and b:x↦2x on Z/n. This is transitive and their commutator (up to inverse/conjugacy) is the n-cycle a, so the covering has one boundary component and Euler characteristic −n, giving genus (n+1)/2.

Every B remains Greenian by finite-index convergence. Applying §3 with these covers shows that the real span in V_virt of the derivatives of ALL virtual Green-character families (all finite-index cores, all basepoints) is infinite-dimensional. By (2) and restriction/direct-limit definitions this full virtual derivative span is H-invariant: a conjugated core is commensurable, and to realize its character family as a direction from a core of A, restrict via (1), obtaining sums of derivative directions (including the appropriate tangent images) from a finite-index intersection.

This is an exact obstruction to a finite-dimensional invariant-span strategy using all Green characters. It does not assert that derivatives from the original A family alone always have infinite rank (if its surface genus is finite, §3 only gives the corresponding lower bound). Nor does infinite rank preclude an invariant line or another smaller finite-dimensional submodule by other arguments. No such nontrivial invariant virtual character has emerged from the covariance formulas; the transfer is intrinsically many-basepoint and the cone/family cannot be reduced wholesale to a finite-dimensional object. If one uses already established hypotheses excluding H-invariant virtual characters, that excludes a fixed vector but supplies no fixed-vector existence in this infinite-dimensional module.
