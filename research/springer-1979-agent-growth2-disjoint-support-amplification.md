# Disjoint supports: amplification and the precise alignment obstacle

This note continues the p-open subgroup L with exterior q-unboundedness and the cofinite-joint-density theorem. It gives a genuine support-selection consequence if there is no finite hitting set, but not an integral-trace construction.

For an infinite-order x∈L let P_x={q:v_q(tr x)<0}. For a finite set P not containing p, put L(P)=L∩∏_{q∈P}SL₂(Z_q).

## 1. Avoidance of one finite set amplifies

Suppose b∈L has infinite order and P_b∩P=∅. Then:

* L(P) is jointly dense in its compact p×P target U_p×∏_{q∈P}SL₂(Z_q), by the cofinite-joint-density theorem applied to b, and is therefore Zariski-dense.
* L(P) is unbounded at every q outside P∪{p}. If q∈P_b, positive powers of b enter all the prescribed compact opens at P (simultaneous compact recurrence) and remain q-hyperbolic with unbounded lengths. If q∉P_b, the same cofinite-joint-density theorem for L on P∪{q} gives q-arbitrary elements while keeping the P coordinates integral.
* The simultaneous-hyperbolicity construction therefore applies within L(P): all factors can be powered simultaneously close to I at p and every prime of P, and the final multiplier can be prescribed in any nonempty joint compact-open patch there. At any additional finite list of exterior primes the resulting element is hyperbolic.

In particular, if L has no finite hitting set for the finite sets P_x (x infinite-order), then L(P) has no finite hitting set either. Indeed for any finite Q choose x with P_x disjoint from P∪Q, and power it into the compact opens at P.

**Consequence.** Under that no-hitting-set hypothesis one can construct an infinite sequence b_i∈L with pairwise disjoint **matrix denominator supports**, not just disjoint trace supports, and with each later b_i regular locally split and arbitrarily close to I at all earlier denominator primes. Inductively take P to be the finite union of the earlier matrix denominator supports, use the amplification above, prescribe regular split compact neighborhoods near I at p and P, and make the new element hyperbolic at some prime outside P∪{p}. Its matrix denominator support is finite, nonempty, and disjoint from P.

This is still asymmetric: the earlier eigenfields need not split at the newly introduced denominator primes.

## 2. If there is a finite hitting set

Under NIU, if P meets P_x for every infinite-order x∈L, the projection of L in ∏_{q∈P}SL₂(Q_q) is discrete. Its intersection with the product compact open consists only of torsion. A torsion subgroup of a characteristic-zero linear group is locally finite (Schur), and finite rational 2-dimensional subgroups have bounded order, so the compact intersection is finite. Shrinking the open neighborhood removes the remaining nonidentity torsion.

Conversely such discreteness excludes an infinite-order element bounded simultaneously in those places. Thus finite trace-support hitting sets are precisely the finite sets at which L has a discrete joint projection.

If P is inclusion-minimal, every proper subproduct has full dense projection by choosing an infinite x with P_x disjoint from that proper subset and applying the cofinite theorem. For |P|≥2 this is an irreducible discrete projection with every proper marginal full, not a contradiction to local density. It leads back to the open commensurator/finite-covolume branch.

## 3. Exact reciprocal-local alignment remains the obstacle

For q∈P_b, write b diagonally over Q_q with eigenvalue μ and |μ|_q=q^k, k>0. For a' in the same eigenbasis with off-diagonal entries v,w, the exact identity is
```
tr([a',b^n])−2 = −(μ^n−μ^(−n))² v w
```
(up to the immaterial commutator convention). Therefore q-integrality of this commutator trace requires
```
v_q(v w) ≥ 2nk.
```
If a has integral q-trace but nonsplit local eigenvalues, its off-diagonal product cannot be made arbitrarily small by conjugation: 4vw=Δ_a−(u−z)², where Δ_a=tr(a)²−4, and a nonsquare local Δ_a has a finite square-approximation depth. If a is locally split, an **ambient** conjugate can align its eigenlines to arbitrarily high precision, avoiding that local obstruction.

For disjoint trace supports, powers of b become close to I at P_a, while powers of a become close to I at P_b. But the reciprocal precision demanded at hyperbolic places grows linearly in the other exponent. Clearing new denominator primes introduced by a varying conjugator can therefore invalidate the finite-depth alignment already chosen. The support-amplification theorem does not prevent such new denominator primes.

In fact, in the no-integral-trace branch, a limited but exact obstruction holds. Suppose a,b have distinct rational eigenline fields (including the split versus nonsplit case). If g ranges over a fixed compact subset of the finite adeles and g∈L, there are only finitely many g (L is discrete there). For each such rational g, the off-diagonal product of gag⁻¹ in the q-eigenbasis of b is nonzero: sharing one quadratic eigenline would force equality of the corresponding eigenfield, by Galois conjugation, and a rational eigenline cannot equal an irrational one. Hence v_q(vw) is bounded over this finite set. Such controlled conjugators cannot make tr([gag⁻¹,b^n]) q-integral for unbounded n. Any approach using arbitrary powers to clear complementary primes must either permit denominator escape of the conjugators, or find a special exact common eigenline (which in the split partner setting is already the missing relation).

No finite hitting set has been excluded from full Springer uniqueness, and no globally integral infinite-order element or split/unipotent element is proved. The results are support-selection and exact arithmetic cancellation constraints in the actual hypothetical group.