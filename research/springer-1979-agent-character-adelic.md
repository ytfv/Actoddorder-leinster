# Finite-adelic discreteness and vertical trace deformations

Partial work; no solution of Springer 19.79 is claimed.

Suppose H is the rational candidate supplied by the reduction, and is discrete in the finite adeles. Then every infinite-order element h in H has nonintegral trace. Indeed if tr(h) is integral, Cayley–Hamilton expresses every power h^n (positive and negative) as an integral linear combination of I,h. These powers are uniformly bounded at every finite prime and integral outside the denominator primes of h, so lie in a single compact subset of SL₂(A_f). Discreteness makes their set finite.

For each finitely generated K≤H, there is a finite set S of primes containing the denominators of its generators. Its diagonal representation in ∏_{p∈S} SL₂(Q_p) is discrete: intersect the chosen neighborhood witnessing finite-adelic discreteness with this product and with the compact standard groups at the remaining primes. Thus K acts properly on the finite product of Bruhat–Tits trees. This does not assert cocompactness or a discrete projection to one factor.

## Tropical criterion

Fix a finite trace-coordinate embedding of the affine SL₂-character variety X(K) in A^n over Q, including the trace τ_h of a fixed infinite-order h∈K. Let I be its defining ideal. Fix a prime p at which tr(h) is nonintegral. The natural rational point gives a weight vector w=(v_p τ_i), with w_h<0.

For simplicity first choose the chart where the trace coordinates nonzero at this point are invertible, and set the remaining zero coordinates identically zero, taking the corresponding locally closed character subvariety. The weight vector on the nonzero coordinates is finite. Let I' be the ideal in the Laurent coordinate ring of this chart.

**Sufficient condition.** Suppose I' over trivially valued C admits a tropical basis over Q all of whose nonzero coefficients are p-adic units. Then the natural character is not pinned on h in X(K).

Indeed, evaluate each basis polynomial at the natural rational point. The sum is zero. Because every nonzero coefficient is a p-adic unit, the minimum among the valuations of monomials is precisely the minimum of their weight dot products with w. Nonarchimedean cancellation forces that minimum to occur at least twice. Therefore w lies in every trivially valued tropical hypersurface of the chosen basis, and hence in Trop(X').

By the fundamental theorem of tropical geometry, rational weights in this tropicalization are realized as valuations of a point over the algebraic closure of the Laurent series field C((t)) (equivalently the complex Puiseux series field). The trace τ_h has negative valuation at that point, so is not a constant complex number. If the core irreducibility tests are desired as additional invertible coordinates, include them in the chart; they are polynomial expressions over Q and can be incorporated by adjoining their graph equations.

For the immediate contradiction none of that is necessary: a trace pinned to the two values 2,tr(h) satisfies (τ_h−2)(τ_h−tr(h))=0 on the whole reduced complex character variety, including all Laurent charts and all characteristic-zero extension points. Either root has t-adic valuation zero because tr(h)≠0 (if trace zero in SL₂, order divides four). This contradicts w_h<0.

Thus finite-stage character rigidity forces a genuine mixed-characteristic obstruction: every rational tropical basis of the relevant trace chart contains a polynomial having a nonunit coefficient at p. Simply observing that the elementary trace identities have coefficients ±1 does not show they form a tropical basis; elimination can create coefficients divisible by p.

## Why the criterion does not close the problem

A p-adic representation at an omitted prime is a *vertical* degeneration over the integers, not necessarily a point at infinity of the complex character variety. In particular a zero-dimensional rational character with denominator p can have such a vertical pole while all complex trace functions remain constant. One needs a mechanism excluding this coefficient obstruction using both the split rational algebra and the absence of unipotents.

No-integral-trace by itself cannot provide such a mechanism in the broader quaternion setting. Consider a definite quaternion division algebra over Q split at two finite primes, and its S-arithmetic norm-one group at those primes. Its real norm-one group is compact, so a rational integral reduced trace belongs to {−2,−1,0,1,2}. In a division quaternion algebra, such an element has finite order (the repeated-root cases ±2 are scalar), and every infinite-order element has nonintegral reduced trace. Yet the irreducible uniform arithmetic lattice in the product of the split finite factors is representation rigid by the usual higher-rank arithmetic superrigidity theory. This example has a **nonsplit** rational trace algebra, so is not a counterexample to Springer 19.79. It explains why the split condition must enter any proof of horizontal deformation.

The literature on proper actions of surface groups on products of locally finite trees also indicates the depth of the tree route: D. Fisher, M. Larsen, R. Spatzier, M. Stover, *Character varieties and actions on products of trees*, https://arxiv.org/abs/1605.05163, develops generic trace and positive-characteristic constructions, but does not establish a general implication from characteristic-zero p-adic vertex-free models to flexible complex characters. The missing tropical/unit-coefficient assertion above has not been established.
