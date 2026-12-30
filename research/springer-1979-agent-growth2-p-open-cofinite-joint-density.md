# Consequences of exterior unboundedness of the p-open subgroup

This note assumes the actual result that L=H∩U_p, for a compact open U_p≤SL₂(Q_p), is unbounded at every q≠p. We use H's local density and no-finite-quotients setup. It does not establish an actual split trace or integral infinite-order trace.

L is Zariski-dense: its connected Zariski closure is invariant under commensuration by H, hence normal in the Zariski-dense H; L is infinite by local p-density, so that connected closure is nontrivial and thus full SL₂. Its real image is unbounded, since a bounded subgroup of SL₂(R) lies in a conjugate of the abelian SO(2).

## 1. Cofinite joint local density, not merely marginal density

Fix any infinite-order a∈L. Its finite trace support is
```
P_a={q : v_q(tr a)<0}.
```
For every q∉P_a, the powers of a are bounded q-adically (unit eigenvalues, and the same assertion holds for Jordan powers). Hence for q≠p outside P_a the closure of L_q is nondiscrete. By Zariski density it is open: the Lie algebra of a nondiscrete closed subgroup is nonzero and invariant by the dense algebraic image, hence is all sl₂. It also contains q-unbounded elements, so it is full SL₂(Q_q). For example an open subgroup containing a hyperbolic element contains the entire two root groups by conjugating sufficiently small root elements by positive and negative powers of that element.

**Proposition.** For every finite Q disjoint from P_a∪{p},
```
closure of L in U_p × ∏_{q∈Q} SL₂(Q_q) = U_p × ∏_{q∈Q} SL₂(Q_q).
```

First omit U_p. The closure C in G_Q=∏_{q∈Q}SL₂(Q_q) has dense marginal projections, and is nondiscrete because the powers of a are infinite and bounded simultaneously at every selected q. Intersect C with a product of compact pro-q principal congruence subgroups. This closed subgroup decomposes into its prime-primary coordinate factors: CRT powers isolate each coordinate in each finite quotient, and closedness yields the assertion in the inverse limit. Since C is nondiscrete, some coordinate factor is infinite. Thus C∩SL₂(Q_q) is infinite for at least one q. It is closed and normalized by the dense q-projection of C, so normal in SL₂(Q_q); projective simplicity and perfectness imply it is the whole factor. Consequently C is the product of that factor and a closed subgroup in the remaining factors. The latter still has dense marginals and contains the infinite bounded powers of a, so repeat. This proves full joint exterior density; it does not use a Goursat inference from dense nonsurjective projections.

Now include U_p and let C' be the joint closure. Its G_Q projection is closed because U_p is compact, hence surjective by the preceding paragraph. Put M=C'∩U_p. This is closed normal in U_p by local p-density. For each g∈G_Q the p-coordinate of a lift in C' is unique modulo M, defining a homomorphism ψ:G_Q→U_p/M. Its graph is closed (quotienting by compact M is closed), and the target is compact, so ψ is continuous. Every continuous homomorphism of SL₂(Q_q) into a compact group is trivial: conjugation by diagonal powers contracts each root group in one direction, whereas a nontrivial compact-group conjugacy class is closed and cannot converge to the identity. The root groups generate SL₂(Q_q). Thus ψ is trivial, and C' contains G_Q; its p-projection is then closed and dense in U_p, proving the proposition.

In particular L has joint local density on a cofinite set of exterior primes together with its specified p-compact neighborhood. A potentially bad finite set Q must meet P_a for **every** infinite-order a∈L. If there is no finite hitting set for the trace supports of infinite-order elements, L is jointly dense on every finite exterior set. This still need not be density in the full restricted product (additional denominators can escape every finite set).

## 2. Arbitrary finite simultaneous hyperbolicity with prescribed p-limit

There is also a complementary construction that does not require the selected primes to avoid P_a.

**Proposition.** Given any finite set Q of primes other than p and any nonempty p-open set O⊂U_p, L contains an element in O simultaneously hyperbolic at each q∈Q and at the real place. In particular choose O inside a deep p-congruence subgroup and in the regular p-split locus.

Proof. For every requested place (including infinity) choose a_i∈L hyperbolic there. At q this is possible from the new unboundedness and Zariski density: all integral traces would give a bounded order by the usual trace Gram-basis argument. At infinity an unbounded non-elementary subgroup has a hyperbolic element; alternatively, if all traces bounded, the same Gram argument bounds the whole group.

Conjugate each a_i by a variable g_i∈L, arranged in a fixed product order. At each requested place mark the factors hyperbolic there. Choose g_i so that the cyclic product of their dominant rank-one spectral projections has nonzero trace: for each successive pair (including last-to-first) it suffices that the attracting eigenline of one is not the repelling eigenline of the other. This imposes finitely many algebraic nonvanishing conditions on the conjugators, each proper and simultaneously avoidable by the Zariski density of the product of the allowed L copies. If there is just one hyperbolic factor at a place its normalized projection already has trace one.

There is a sequence of common positive exponents N_j→∞ for which every factor's powers approach I at p and at all requested places where that factor is elliptic/bounded. Indeed collect those finitely many cyclic elements in a compact product and use recurrence of powers. (NIU excludes nontrivial real parabolics, including the negative sign; p-adic bounded powers include the unit-eigenvalue cases.) At each requested hyperbolic place, divide each hyperbolic factor's N_j-th power by its dominant eigenvalue to that power. The normalized total product converges to the specified rank-one product with nonzero trace, while the removed scalar product grows without bound. Thus the trace of the original total product is unbounded at each requested place, and the product tends to I at p.

Finally left multiply by fixed b∈L∩O whose trace pairing with each of the finitely many limiting rank-one products is nonzero. L∩O is Zariski-dense because its p-closure contains a nonempty p-open set (a nonzero polynomial cannot vanish there). Hence it avoids these proper linear hyperplanes. The resulting sequence tends to b at p, so lies in O eventually, and its traces are still unbounded at every requested hyperbolic place. This proves the proposition.

## 3. Arithmetic consequence if all eigenfields remain nonsplit

Assume provisionally no noncentral rationally split element of H. Iterating the preceding proposition yields a sequence a_i∈L, each regular p-split at any prescribed depth and real hyperbolic, with real quadratic eigenfields K_i satisfying:

* every K_i splits at p;
* K_i ramifies only at primes outside all ramification sets of preceding K_j;
* a_i is hyperbolic at every prime in the trace supports P_(a_j) for j<i.

To do this, include in Q all preceding ramification and trace-support primes (none of the latter equals p; none of the former equals p since the fields split there). Hyperbolicity at a finite prime makes the characteristic roots distinct in that local field: when |tr|>1 the discriminant is tr²(1−4/tr²), a local square, equivalently the local eigenvalues have opposite valuations. Thus the new eigenfield splits at each selected prime. Since it is real nonsplit over Q it must have a nonempty ramification set, giving pairwise disjoint ramification. This is stronger simultaneous arithmetic control than independent generic local approximations, and follows from the actual p-open unboundedness.

It does not imply eventual global splitting: new ramified primes may occur at unprescribed primes, and denominators can continue to escape. Nor does finite-coordinate joint density give an exact rational point on a trace-two hypersurface. The full Springer uniqueness hypothesis has not yet been converted into the needed global membership or denominator control.