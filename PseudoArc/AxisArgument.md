# Axis-overlap subargument for the drifting case

This note isolates the part of the proposed proof that can be made rigorous
from the stated periodicity and neighbourhood estimates. It is not a proof of
the full periodic-word theorem: the hypotheses connecting the walker times to
the ordered axis positions, and the low-letter separation step, still need to
be proved from the definitions of the sawtooth model.

## Tree-geometric lemma

Let T be a simplicial tree, L and L' be bi-infinite geodesics, and let K be
a geodesic segment of L' of length D. Suppose K is contained in the closed
R-neighbourhood of L. If D > 2R, then L and L' intersect in a segment of
length at least D - 2R.

Proof. Let x,y be the endpoints of K and let x0,y0 be their nearest-point
projections to L. Since d(x,x0), d(y,y0) ≤ R, and the geodesic [x,y] contains
[x0,y0] whenever x0 ≠ y0, we have
d(x0,y0) ≥ d(x,y) - d(x,x0) - d(y,y0) ≥ D - 2R.
If x0=y0, then [x,y] lies in a single component attached to L at x0 and has
length at most 2R, contrary to D>2R. Thus [x0,y0] is a non-degenerate
subsegment of K∩L. □

## Applying it to the periodic path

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

## Commutator step (standard tree fact)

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

This supplies the quantitative axis-overlap/commutator part, conditional on
items 1–3 and trivial vertex stabilizers. It does not by itself show that γ
preserves the orientation of L.

## Remaining obligations

- Derive item 1 from the exact definition of the lifted path and the
  projection to L. The endpoint identity h(t+P)=z h(t) implies that the
  geodesic joining h(t) to h(t+P) contains the segment between their
  projections to L, of length τ; the chosen time interval must contain enough
  complete period blocks for these segments to concatenate.
- Derive item 2 with an explicit constant from
  d(x,zx)=τ+2d(x,L) and the within-period path-length bound. The earlier
  sketch says 2P; this must be checked against the exact parameterisation.
- Verify item 3 from the letter-inclusion statement (★), not from an informal
  picture.
- Prove the ordered-time matching lemma needed to exclude an orientation
  reversal. In particular, the estimates |s_i-s_i'|≤3ε/δ alone are not enough:
  one must show that the projections of h(s_1),h(s_2) occur in the forward
  order on L.
- Prove the low-central-letter separation lemma that yields a set S of at
  least half the group with (★).

The last two items remain genuine gaps in the current proof.
