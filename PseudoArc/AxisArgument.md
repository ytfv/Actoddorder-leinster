# Axis-overlap subargument for the drifting case

This note isolates the tree-geometric part of the proposed proof and makes
its numerical margins explicit. The remaining assumptions to verify are
identified below; no unproved geometric statement is inserted into Lean.

## 1. Tree-geometric overlap lemma

Let T be a simplicial tree, L and L' be bi-infinite geodesics, and let K be
a geodesic segment of L' of length D. Suppose K is contained in the closed
R-neighbourhood of L. If D > 2R, then L and L' intersect in a segment of
length at least D - 2R.

Proof. Let x,y be the endpoints of K and let x0,y0 be their nearest-point
projections to L. Since d(x,x0), d(y,y0) ≤ R, and the geodesic [x,y] contains
[x0,y0] whenever x0 ≠ y0, we have
d(x0,y0) ≥ d(x,y) - d(x,x0) - d(y,y0) ≥ D - 2R.
If x0=y0, then [x,y] lies in a component attached to L at x0 and has
length at most 2R, contrary to D>2R. Thus [x0,y0] is a non-degenerate
subsegment of K∩L. □

## 2. Applying it to the periodic path

Write z for the deck transformation satisfying h(t+P)=z h(t), and let L be
its axis, with translation length τ, where 1 ≤ τ ≤ P. Let I be the tent
interval with kδ in [c,c'] and c'-c=1/10. Assume:

1. h(I) contains a segment J of L of length at least Nτ, where N is the
   number of complete P-period blocks contained in I;
2. h(I') is contained in the 2P-neighbourhood of L;
3. for γ = γ_f^{-1}γ_g, the inclusion γ h(I) ⊆ h(I') holds.

Then γJ is a segment of γL of length at least Nτ contained in the
2P-neighbourhood of L. If Nτ>4P, the preceding lemma gives
length(L∩γL) ≥ Nτ-4P.

The interval I has length 1/(10δ) in tent-index units. A safe integer
estimate is N ≥ 1/(10δP)-2. From δP² ≤ 1/1000 and τ ≥ 1,
Nτ ≥ N ≥ 100P-2. Hence
Nτ-4P ≥ 96P-2 > 2P ≥ 2τ
for every integer P≥1. Thus the axes overlap in a segment strictly longer
than 2τ.

The estimate is intentionally wasteful. It leaves ample room for endpoint
rounding and the two incomplete period blocks.

## 3. Commutator step (standard tree fact)

Culler–Morgan, *Group actions on R-trees*, Proc. London Math. Soc. (3) 55
(1987), §1, Lemma 1.10, proves: if two hyperbolic isometries u,v have axes
whose intersection contains an arc of length Δ ≥ ℓ(u)+ℓ(v), and their
induced orientations agree on that arc, then [u,v] fixes a subarc of length
Δ-ℓ(u)-ℓ(v). In particular, if Δ is strictly larger than the sum, the
commutator fixes a non-degenerate arc.

Apply this to u=z and v=γzγ⁻¹ or γz⁻¹γ⁻¹, choosing the sign so the
orientations agree on the common segment. Both translation lengths are τ.
Since Δ>2τ, the commutator fixes a non-degenerate arc. An automorphism of a
simplicial tree fixing a non-degenerate arc fixes a vertex. If the deck action
has trivial vertex stabilizers, the commutator is the identity. Consequently
z commutes with γz^{±1}γ⁻¹, and uniqueness of the axis of a hyperbolic
isometry gives γL=L.

This proves the axis-overlap/commutator implication conditional on items 1–3
and trivial vertex stabilizers. It is not the source of the remaining
difficulty.

## 4. Low central letter: the discrete separator

Let q be the lower-height one of the one or two central letters, so
H_q < c-9ε. For every tent k in I', kδ ≥ c-8ε. If p_g(k)=q, height
fact (a) gives
H_q ≥ kδ-ε ≥ c-9ε,
a contradiction. Thus no walker occupies q anywhere on I'.

If the letters are linearly ordered along the track and the letter-index
walk p_g has steps in {-1,0,1}, it cannot pass from one side of q to the
other without occupying q. Its side is therefore constant throughout I'.
Partitioning the finite set of walkers by their side at the beginning of I'
gives a side S containing at least half the walkers. This is precisely the
abstract statement formalised in WalkerSeparation.lean, together with the
height-margin inequality.

The point that must be checked against the construction is that this q is
indeed a single separating letter in the common ordered track used to define
all p_g. If so, the earlier objection that the *other* central letter might
provide a route around q is irrelevant: a linearly ordered track has no route
around a forbidden index.

## 5. Orientation-preservation estimate

Assume the threshold-crossing estimates imply that the first time s_x at
which a walker reaches N(x) satisfies
x-2ε ≤ δs_x ≤ x+ε, for x=c,c'. For the two walkers g and f, let s_x and
s'_x be the corresponding first-crossing times. The matching-letter lift
identity gives
γ h(s_x)=h(s'_x), and the stated comparison estimate is
|s_x-s'_x| ≤ 3ε/δ.

For x=c,c', the first-crossing bounds imply
s_{c'}-s_c ≥ (c'-c-3ε)/δ = 0.07/δ.
The matching-time errors then give
s'_{c'}-s'_c ≥ (c'-c-9ε)/δ = 0.01/δ > 0.

Let ρ(t) be the signed coordinate of the projection of h(t) to L. The
periodicity relation gives ρ(t+P)=ρ(t)+τ. Since the path in one period has
length at most P, its projected coordinate varies by at most P within a
period. Consequently, whenever t₂-t₁ ≥ D,
ρ(t₂)-ρ(t₁) ≥ (D/P-1)τ-P.
The first time gap is at least 0.07/δ, so D/P ≥ 70P by
δP²≤1/1000; the matched time gap is at least 0.01/δ, so D/P ≥ 10P.
Using τ≥1 and P≥1, both projected coordinate differences are strictly
positive. Therefore both pairs of matched projections occur in forward
order on L. Since γ sends the first pair of projections to the second pair,
γ cannot reverse L.

This last paragraph is conditional on the first-crossing bounds and on the
within-period path-length estimate being stated for the same time parameter
as the periodicity relation. Those identifications should be made explicit
in the final proof.

## 6. Remaining obligations

- Derive item 1 in §2: each complete period block contributes a segment of
  L of length τ, and the segments concatenate in order.
- Derive item 2 in §2 with the explicit constant 2P from
  d(x,zx)=τ+2d(x,L) and the within-period path-length bound.
- Verify item 3 in §2 directly from the letter-inclusion statement (★).
- Check that the low central letter q is a separator in the exact common
  ordered letter track, and that the walker step bound applies across all
  of I'.
- Derive the first-crossing bounds in §5 from the definitions of N(x) and
  the two height facts.
- Prove that the deck group acts freely on vertices, and formalise the
  finite-tree centre stabilizer bound in the closed case.


## 7. High central letters and period doubling

Suppose both central letters have height greater than c'+9ε. For every
k in I', kδ≤c'+8ε. If a walker completely crossed either central letter
by tent k, height fact (b) would force its height to be at most
kδ+ε≤c'+9ε, a contradiction. Thus neither central letter can be crossed
during I'.

The remaining topological step is to use the fact that these two letters
bracket the central point on the ordered track: a walker trapped between
them stays in one of the two central letter components. Via the lift
identity this should imply that h(I') is contained in a set of at most two
vertices. This implication still needs to be written from the exact
definitions of letters and the lifted path.

Once h(I') is contained in a set S of at most two vertices, choose t so
that t,t+P,t+2P all lie in I' (the window is much longer than 2P under the
stated bound). The three vertices h(t), z h(t), z² h(t) all lie in S.
Since S has at most two elements, two of these three are equal. Because z
is invertible, this implies z fixes a vertex or z² fixes a vertex; in either
case z² fixes a vertex. Trivial vertex stabilizers imply z²=1. If z=1, this
is the closed case. Otherwise z is an edge inversion of order two and
h(t+2P)=h(t).

Doubling the period does not invalidate the numerical window argument.
Put Pbar=2P. The original hypothesis gives
δ Pbar² = 4δP² ≤ 1/250.
Consequently
1/(10δPbar) ≥ 25Pbar,
so a tent window of width 1/(10δ) still contains at least
25Pbar-2 complete Pbar-period blocks. The axis-overlap estimate then gives
an overlap of at least
(25Pbar-2)τ-4Pbar ≥ 21Pbar-2 > 2τ,
using 1≤τ≤Pbar and Pbar≥2. Thus the earlier objection that doubling
automatically violates the constants was too strong: the constants can be
recomputed, and there is ample margin.

## 8. Closed-periodic finite-tree conclusion

If z=1, the periodic lift has finite image on I and I'. Let T₀ be the
finite subtree spanned by that image. The inclusion (★) gives
γ_g T₀ ⊆ γ_f T₀. Since γ_g and γ_f are tree automorphisms, both finite
subtrees have the same number of vertices, so inclusion is equality.
Therefore γ_f⁻¹γ_g preserves T₀.

Every automorphism preserving a finite tree preserves its centre. The
centre is either a vertex or the midpoint of an edge. If deck
transformations have trivial vertex stabilizers, at most the identity can
fix a vertex centre; if the centre is an edge midpoint, at most the
identity and the edge inversion can preserve it. Thus the relative
stabilizer has order at most two. Combined with the half-sized set S,
this gives |G|≤4, which excludes A₅.

The centre/stabilizer argument is standard but still needs its actual
simplicial-tree hypotheses and the free-vertex action proved in the Lean
development.

The tree commutator lemma is established in the cited literature; the
remaining work is to verify the path/track hypotheses in this construction
and formalise the finite-tree action.


## 9. Avoiding the orientation-reversal gap for the A₅ target

The original argument tried to prove that every relative element
γ=γ_f⁻¹γ_g preserves the orientation of L, in order to place all of S in a
coset of the translation subgroup. That is stronger than needed to rule out
A₅. We can retain the full line stabilizer, including reflections.

Let DΓ be the stabilizer of L in Γ, and let D be its image in G under the
projection π from lifts to the original finite group. Let CΓ be the
orientation-preserving subgroup of DΓ, and let C=π(CΓ)≤D. Since L is a
simplicial line, its orientation-preserving isometry group is a subgroup of
the integer translations, hence cyclic. Therefore C is cyclic. The
orientation homomorphism DΓ→C₂ has kernel CΓ, so [D:C]≤2.

The commutator argument above proves γ_f⁻¹γ_g∈DΓ for all g∈S, with f fixed
in S. Applying π, every element of S lies in one coset of D. Thus
|S|≤|D|. Since |G|≤2|S|, we get [G:D]≤2.

Now specialize to G=A₅. If D is proper, it has index exactly two and is
normal, contradicting simplicity of A₅. Hence D=G. But then C≤A₅ is cyclic
and [A₅:C]=[D:C]≤2, also impossible: an index-two subgroup is normal, and
A₅ is nonabelian simple (while C=A₅ would make A₅ cyclic).

This proves the A₅ contradiction without proving that γ preserves the
orientation of L. It is a strictly weaker conclusion than the proposed
general theorem “G has a cyclic subgroup of index at most two”; the
weaker conclusion is enough for the stated A₅ nonexistence problem. The
first-crossing time comparison in §5 can therefore be removed from the
A₅ proof, although it would still be needed to establish the stronger
general cyclic-index theorem.


## 10. Closing the periodic-path estimates

Assume h is an edge path whose length on every period block of length P is
at most P, and h(t+P)=z h(t). If z is hyperbolic with axis L and translation
length τ, then τ≤P and Culler–Morgan Lemma 1.3 gives
d(h(t),z h(t))=τ+2d(h(t),L).
Since h(t+P)=z h(t) and the path from t to t+P has length at most P,
d(h(t),z h(t))≤P. Hence d(h(t),L)≤(P-τ)/2≤P/2.
For s∈[t,t+P], d(h(s),h(t))≤P, so
d(h(s),L)≤P+P/2=3P/2≤2P.
This proves the 2P-neighbourhood estimate in §2.

For a complete period block [t+jP,t+(j+1)P], the path h joins
z^j h(t) to z^{j+1}h(t). In a tree, the geodesic between these endpoints
contains the segment of L between their nearest-point projections, which
has length τ. A connected path between two points in a tree contains their
geodesic. These axis segments concatenate over consecutive period blocks,
because the right projection endpoint of one block is the left projection
endpoint of the next. Thus N complete blocks give the segment J of length
Nτ required in item 1 of §2.

The tent interval I has width 1/(10δ). The number N of complete P-blocks
inside it satisfies N≥1/(10δP)-2. From δP²≤1/1000 we obtain
1/(10δP)≥100P, so N≥100P-2. This verifies the count used in §2.
If the period is doubled, Pbar=2P and δPbar²≤1/250; then
Nbar≥1/(10δPbar)-2≥25Pbar-2, which still gives
Nbar τ-4Pbar>2τ for 1≤τ≤Pbar.

A finite-order isometry of a tree preserves the finite subtree spanned by
the orbit of any point, and hence fixes the centre of that subtree. If the
action has trivial vertex stabilizers, a nontrivial finite-order element can
only fix the midpoint of an edge and must invert that edge; its square is
the identity. Thus finite-order z has order at most two. Replacing P by 2P
is legitimate with the recomputed constant δ(2P)²≤1/250 above.

## 11. Explicit low-case letter bounds

For a walker staying on the right of the low separator, the two height facts
give the claimed sandwich. If p_g(k)=r, then fact (a) gives
H_r≥kδ-ε, so the first letter to the right with height at least kδ-ε
satisfies N(kδ-ε)≤r. If r>N(kδ+2ε), the walker must already have crossed
the letter N(kδ+2ε); fact (b) would force its height to be at most
kδ+ε, contradicting the defining lower bound H_{N(kδ+2ε)}≥kδ+2ε.
Therefore
N(kδ-ε)≤p_g(k)≤N(kδ+2ε).

For kδ∈[c,c'], this gives p_g(k)∈Q, where
Q=[N(c-ε),N(c'+2ε)]. At the left endpoint of I', where kδ=c-8ε,
the upper estimate gives p_g(k)≤N(c-6ε)≤N(c-ε). At the right endpoint,
where kδ=c'+8ε, the lower estimate gives
p_g(k)≥N(c'+7ε)≥N(c'+2ε). Since p_g changes by at most one letter at
each step, it visits every letter of Q. Thus Q⊆p_g(I'). If the actual
integer tent endpoints are rounded, the same inequalities must include
the corresponding ±δ endpoint errors; the hypothesis δP²≤1/1000 leaves
room, but those errors should be written explicitly in the final version.
Together these inclusions give (★).

The remaining geometric issue is now sharply localized: justify the
high-central-height implication that h(I') is contained in at most two
vertices, and check the common-track/separator identification in the
low case. The periodic-axis and finite-group reductions are otherwise
accounted for above.
