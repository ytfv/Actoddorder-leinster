# Tame projective root tower integral-stage criterion

Let q be a fixed rational prime, L=algebraic closure of Q_q, and O its valuation ring. A projective matrix is called locally integral if it can be represented by a GL2(O) matrix. This is a subgroup PGL2(O) of PGL2(L). No finite extension degree bound is needed below.

## 1. Exact tame projective root lemma

If A in GL2(O) and m>=1 is prime to q, there exists B in GL2(O) with B^m=A.

Its eigenvalues lambda_1, lambda_2 are O-units: the characteristic polynomial is monic integral and the determinant is a unit. If the eigenvalues differ, select m-th roots mu_i of lambda_i as follows. When their residues differ, select any roots. When their residues coincide, select roots with the SAME residue (the reduction of each root set bijects with the roots of the common nonzero residue equation since m is prime to q; equivalently lift a shared simple residue root by Hensel). All mu_i are units. In the different-residue case the divided difference c=(mu_1-mu_2)/(lambda_1-lambda_2) is integral because its denominator is a unit. In the same-residue case,
lambda_1-lambda_2=(mu_1-mu_2) sum_{j=0}^{m-1} mu_1^{m-1-j}mu_2^j.
The sum reduces to m*mu_bar^(m-1), a unit, so c is again integral.
Set B=mu_2 I+c(A-lambda_2 I). By the two eigenlines B^m=A and det B=mu_1 mu_2 is a unit, so B in GL2(O).

For a repeated eigenvalue lambda, A=lambda I+N with N^2=0. Pick any mu^m=lambda and set B=mu I+(mu/(m lambda))N. The coefficient is integral and the binomial expansion gives B^m=A, with unit determinant. Includes N=0.

Consequently every element of PGL2(O) admits an m-th root in PGL2(O) for q-coprime m. This avoids a real determinant-one obstruction: for an SL2 integral A with both eigenvalues near -1 at odd q, a determinant-one square root may require opposite-residue eigenvalues and divided differences with negative valuation. An integral GL2 representative suffices for the projective root, with no such issue.

## 2. Arbitrarily long finite tame root towers

Let J_0 be any group and rho_0:J_0 -> PGL2(O) any homomorphism detecting a prescribed g in J_0. Construct J_i from J_(i-1) by adjoining a generator x_i and imposing exactly x_i^{m_i}=a_i for an existing a_i, with q not dividing m_i. This is the abstract presentation extension, not an assumption that a natural rational matrix subgroup automatically has this presentation. The universal property extends rho_i by any locally integral projective m_i-th root of rho_(i-1)(a_i) from the lemma. Arbitrarily large exponents and arbitrarily long finite towers are allowed. One may also adjoin generators with only centralizer constraints (commutation with any specified old elements), sending each such generator to identity. The original g remains detected. No new relation beyond the indicated ones can be ignored.

After any finite tower, the projective representation can be composed with adjoint conjugation on the tracezero matrix space sl2(L), a degree-three determinant-one representation. Its entries are integral because GL2(O) and its inverse preserve the tracezero O-lattice with basis diag(1,-1), E_12, E_21. The adjoint projective representation is faithful over characteristic zero, so g still survives. The images of every element have integral traces and characteristic-polynomial coefficients; all entries can be taken in a finite extension of Q_q for a finite alphabet and finite tower, provided the base representation was algebraic (by our definition of L).

## 3. Consequence for actual Springer stages (conditional)

Fix a noncentral g and q with an l in H of nonintegral natural q-adic trace. The existing degree-three finite-stage characteristic-polynomial pinning says that, eventually, no representation of the stage detecting g can have the l-image locally integral: nontrivial natural symmetric-power factors have nonunit q-eigenvalues. This applies equally to representations of projective stages pulled back to H stages. Thus cofinal actual stages admitting the above honest tame root-tower presentations over locally integral detecting base cores are impossible, even if the root exponents are unbounded and the tower lengths increase without bound.

For instance if the base groups are free on a finite alphabet and g remains nontrivial, they admit such detecting PGL2(O) representations: SL2^r is an irreducible variety, the word map is not identically scalar (free Schottky model), and any q-adic open integral neighborhood of the identity tuple is Zariski dense in SL2^r, so a tuple in it detects g. Equivalently this follows by polynomial nonvanishing on the smooth big cell with local coordinates in O. The chosen g must belong to the base core; a representation extending it detects g, irrespective of the behavior of new root generators.

This is stronger in exponent uniformity than the earlier finite-index-centralizer-amalgam bending criterion: no bound on m_i, and fixed degree three, though it applies only to actual cyclic root-adjunction/centralizer towers with q-free exponents and the fixed g in a detectable base. It does not require assembling all local points in one horizontal component or controlling their coefficient extensions. It does not yet prove actual stages have such presentations; p-tree integral edge matching can impose additional relations and cannot be silently replaced by these towers. Wild exponents divisible by q can genuinely break this explicit root-integrality proof (the divided difference denominator need not be a unit). No general U existence or counterexample follows.
