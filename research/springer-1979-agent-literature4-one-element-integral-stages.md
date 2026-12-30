# One bounded element: integral-character input and explicit short-presentation stages

This follows rank's [one-bounded-element criterion](https://github.com/ytfv/Actoddorder-leinster/commit/edc994d7): for a fixed exterior prime \(q\), a fixed \(l\in H\) having nonintegral q-adic trace, a fixed \(g\in H\), and fixed degree \(d\), every sufficiently large finitely generated stage has no degree-d q-adic representation in which \(l\) has unit eigenvalues and \(g\) is nonidentity.

We record two genuine sufficient classes of stages, including a new explicit positive family of representations in the short-presentation case. No argument forces actual stages into these classes.

## 1. Trace flexibility implies the local bounded-element test

Let J be finitely generated, and \(l,g\in J\). Suppose a component of \(\operatorname{Hom}(J,\mathrm{SL}_2)\) over \(\overline{\mathbb Q}\) has nonconstant \(\operatorname{tr}\rho(l)\), and contains at least one point with \(\rho(g)\ne I\). No finite presentation hypothesis on J is needed for this representation scheme: finitely many generator matrix coordinates and Noetherianity suffice to cut out all relation equations.

The nonempty open subset where \(\rho(g)\ne I\) still has dominant image under the nonconstant trace map. By Chevalley its image contains a nonempty Zariski-open subset of the affine line. Choose a rational integer \(t\) in this image; a nonempty fiber defined over \(\overline{\mathbb Q}\) has an algebraic point. All entries of this point generate a finite number field, which embeds into a finite extension of \(\mathbb Q_q\) for every q. The image of l has characteristic polynomial \(X^2-tX+1\), so both roots are q-adic units. The selected representation detects g. The same reasoning works projectively with \(s(\rho(l))=\operatorname{tr}^2/\det\), then composing with the degree-three adjoint representation; preserve \(s(\rho(g))\ne4\) if g is noncentral and nonunipotent in a chosen natural point.

Thus cofinal *fixed-element trace flexibility* is enough, and one does not need analytic continuity of any deformation over a fixed q-adic field. Conversely rank's finite-stage criterion implies that on every irreducible SL2-representation component containing a point which detects g, the trace of l must eventually be constant and nonintegral at q (after embedding the constant field appropriately). A generic local-deformation theorem at other elements would not by itself assert this required flexibility.

## 2. Orbifold extension of the integral-character criterion

A relevant new primary result is [Coccia–Litt, *Density of integral points in the Betti moduli of quasi-projective varieties*, arXiv:2507.00167, Theorem 1.1.2](https://arxiv.org/html/2507.00167v1). For smooth quasiprojective Y with simple-normal-crossings compactification and fixed algebraic integral boundary values in the adjoint quotient of \(\mathrm{SL}_2\) or \(\mathrm{PGL}_2\), the relative character variety has potentially Zariski-dense integral points.

This yields a conditional criterion somewhat beyond requiring the stages themselves to be smooth geometric fundamental groups. Suppose a projective image \(\overline J\) of an actual rational stage J has a presentation as an orbifold quotient
\[
\pi_1(Y)/\langle\!\langle c_i^{m_i}\ (i\in I)\rangle\!\rangle,
\]
where the \(c_i\) are boundary meridians in such a compactification. Suppose the natural projective representation maps each filled \(c_i\) to nonidentity finite order dividing \(m_i\), and has algebraic integral \(s(c_j)\) values for the unfilled meridians. If some meridian is mapped to the identity in the faithful projective natural representation, one may instead permit filling it geometrically by adding the corresponding divisor to Y (with remaining boundary removed), so that its meridian is killed in the ambient smooth fundamental group; do not merely impose \(s=4\) in the relative character variety, which would permit unipotent monodromy.

Fix each boundary value of \(s=\operatorname{tr}^2/\det\) to its natural value and apply Coccia–Litt for PGL2. For each filled \(c_i\) the prescribed nonidentity finite order forces \(s(c_i)\ne4\); every projective matrix with that value is semisimple with the same eigenvalue ratio up to inversion, hence has the required order dividing \(m_i\). Therefore every resulting relative representation descends to \(\overline J\). For a fixed \(g\) with \(s(\bar g)\ne4\) in the natural point, integral-character density yields a character with \(s(\rho(\bar g))\ne4\), as this is a nonempty open condition. Choose a semisimple representative over an algebraic number field extension using the GIT character point (finite type equations and algebraic closed fibers). The associated 3-dimensional adjoint representation has characteristic polynomial at \(l\) with eigenvalues \(1,\lambda,\lambda^{-1}\), where \(\lambda+\lambda^{-1}=s(\rho(\bar l))-2\) is an algebraic integer. Hence these eigenvalues are units at every prime, and the adjoint representation detects g. Composing with \(J\to\overline J\) gives the required rank-three representation.

In the actual NIU setting any noncentral g with \(\operatorname{tr}(g)^2\ne4\) suffices. A cofinal family of these orbifold-origin stages with the stated boundary condition would contradict rank's criterion. This theorem does not show such a family exists. It cannot be applied to arbitrary singular algebraic group realizations or arbitrary quotients of smooth groups.

For comparison, [de Jong–Esnault, *Integrality of the Betti moduli space*, arXiv:2211.03857, Theorem 1.3](https://arxiv.org/pdf/2211.03857) gives weak integrality for \(\pi_1\) of a smooth quasiprojective variety: existence of an absolutely irreducible integral q-adic representation of fixed degree and torsion determinant when a complex one exists. It does not in this form guarantee detection of a **fixed** g on varying stages. Their arithmetic density result with variable primes is likewise not a fixed-q detection theorem for arbitrary boundary data. Coccia–Litt's integral-boundary hypotheses are what supply the open-condition control above.

## 3. Short-presentation stages: elementary construction of integral alternatives

Here is a positive nongeometric sufficient class. Assume \(J=\langle A,B\rangle\leq\mathrm{SL}_2(\mathbb Q)\) is Zariski dense and NIU, and it has a defining presentation in these two actual determinant-one generators in which all relators are powers of individual generators or four alternating powers
\[
A^r B^s A^t B^u=I,\qquad r,s,t,u\in\mathbb Z.
\]
There may be arbitrarily many such relators. Then for every fixed noncentral \(g\in J\), every \(l\in J\), and every prime q, there is a degree-three representation over a finite extension of \(\mathbb Q_q\) with unit eigenvalues at \(l\) and nonidentity at g.

It suffices to construct a projective representation by satisfying the stated relators modulo scalars, then take the adjoint. We consider all possible actual generator orders.

### Both A and B have infinite order

Both are semisimple with distinct eigenvalues by NIU. If one exponent of a four-block relator is zero, reduction implies commuting powers or a trivial identity, since no nonzero power of either generator is scalar. Here and below commuting nontrivial powers of two infinite-order semisimple matrices imply the matrices share a torus and contradict Zariski density.

Otherwise rewrite \(A^r B^s A^t=B^{-u}\) and diagonalize A with eigenvalues \(\alpha,\alpha^{-1}\). Both off-diagonal entries of B in this basis are nonzero, since otherwise the pair preserves a line. Cayley–Hamilton expresses \(B^s,B^{-u}\) as nonzero scalar multiples of B plus scalar matrices, because those powers are nonscalar. Comparing their two off-diagonal entries gives \(\alpha^{2(r-t)}=1\), hence \(r=t\). Interchanging the roles by cycling the relation gives \(s=u\). Therefore \((A^rB^s)^2=I\). In determinant one and characteristic zero a matrix whose square is I is scalar, so this forces commuting tori, contradiction. Notice that this step needs the *actual SL2 relator equal to I*, not just a projective relator, where square \(-I\) could occur.

Thus there are no nontrivial relators of the indicated forms and J is free on A,B. Vary their images freely in \(\mathrm{SL}_2(\mathbb Z)\) (Zariski dense in SL2), avoiding the closed condition that the projective image of g is identity; the natural point ensures this condition is proper. This gives integral images at all primes.

### Both have finite projective order

A nonidentity rational finite-order SL2 element has integral trace \(0,\pm1,\pm2\); a nonscalar finite-order projective element has order only 2 or 3. Neither generator is scalar by Zariski density.

After reducing modulo these orders, four-block relators with collapsed blocks are trivial or force a cyclic group. If all blocks survive and one generator has order 2, the relation forces it to normalize the cyclic subgroup of the other. This yields a finite group. If both have order 3, each exponent is \(\pm1\). Opposite exponents for both generators give commutation; opposite exponents for just one give a conjugation inverting a cyclic subgroup, impossible for an order-three conjugator unless the conjugated element is trivial. Equal exponents in both pairs give the finite spherical triangle relation \((a^{\pm1}b^{\pm1})^2=1\) of type \((3,3,2)\). All contradict Zariski density.

Hence nontrivial four-block relators reduce to identities in the free product of the two finite projective cyclics. Choose determinant-one integral representatives \(A_0,B_0\) of the required projective orders (e.g. standard modular order-two and order-three elements), and replace \(B_0\) by \(P B_0P^{-1}\) with \(P\in\mathrm{SL}_2(\mathbb Z)\). Over \(\overline{\mathbb Q}\) this family contains the natural projective pair up to simultaneous conjugation, since conjugacy classes of fixed nontrivial projective orders 2 and 3 are unique (order three inverse conjugate). Consequently we can avoid the finitely many algebraic closed conditions needed to keep a chosen g nonidentity projectively by Zariski density of SL2(Z). All the indicated relators hold projectively and all matrices integral.

### One finite projective order, the other infinite

After interchanging names, let \(a=\bar A\) have order \(m=2\) or 3 and \(b=\bar B\) infinite. Reduce the relator modulo \(m\). Collapsed-block cases are trivial in \(C_m*\mathbb Z\), or force a finite power of b (impossible). Otherwise work in a B-eigenbasis. The powers of A at the surviving a-blocks are nonscalar, and their off-diagonal entries are nonzero because A and B are irreducible together. The same off-diagonal comparison as above, allowing a scalar sign from projective equality, gives \(s=u\), since the eigenvalue of B is not a root of unity.

The a-exponents are either the same or opposite modulo m. If opposite, the relation says \(a^r b^s a^{-r}=b^{-s}\), so the pair normalizes the torus centralizing \(b^s\), contradiction. (This is also the case when m=2.) Hence a surviving relation in the Zariski-dense case requires \(m=3\) and has form \((a^\epsilon b^s)^2=1\) with \(\epsilon=\pm1\), \(s\ne0\).

Normalize the sign of the lift A so that \(\operatorname{tr}A=1\). The relation means \(\operatorname{tr}(A^\epsilon B^s)=0\). Since \(\operatorname{tr}(A^{-1}B^s)=\operatorname{tr}(A B^{-s})\), normalize to \(\epsilon=1\) by changing the exponent \(s\). There cannot be two distinct such exponents \(s,r\): in the B-eigenbasis, the equations are
\[
A_{11}\beta^s + A_{22}\beta^{-s}=0,\qquad
A_{11}\beta^r + A_{22}\beta^{-r}=0.
\]
Their determinant is nonzero because \(\beta\) has infinite order and \(r\ne s\). This would give \(A_{11}=A_{22}=0\), contrary to trace 1. Thus every nontrivial four-block relator reduces to the same single product-involution relation, up to inversion and cyclic rotation.

If none remains, use the integral order-m representative and vary the other generator freely in SL2(Z), as in the previous case, detecting g by density. Otherwise denote the single exponent by \(r\ne0\). The following rational matrix family satisfies all relators projectively:
\[
B(t)=\operatorname{diag}(t,t^{-1}),\qquad
A(t)=
\begin{pmatrix}
(1-t^{2r})^{-1}&1\\
-1-t^{2r}(1-t^{2r})^{-2}&-t^{2r}(1-t^{2r})^{-1}
\end{pmatrix}.
\]
Indeed \(A(t)\) has trace 1 and determinant one, so its projective order is 3, and \(\operatorname{tr}(A(t)B(t)^r)=0\), so their product has projective order 2. The natural pair is in this family projectively up to conjugation: take \(t=\beta\), use the trace 1 and trace-zero conditions to solve for the two diagonal entries of A, and normalize its nonzero upper-right entry to 1 by diagonal conjugation in the B-eigenbasis. The determinant-one relation supplies the lower-left entry.

Consequently the condition that a fixed word for g evaluate projectively to identity is a proper algebraic condition on t, hence holds at only finitely many parameter values. Choose t to be a root of unity of order prime to q not dividing \(2r\), avoiding those finitely many exceptions. In a finite q-adic extension t is a unit and its reduction retains its order (prime-to-q torsion is injective under reduction), so \(1-t^{2r}\) is a unit. Every entry and inverse entry of \(A(t),B(t)\) is integral. This gives a representation projectively bounded on **all of J**, detecting g, and the adjoint completes the asserted test. \(\square\)

The class here restricts the actual defining relators; it is not a claim about any group that merely satisfies one short relation. In particular extra longer relators can eliminate the whole explicit parameter family. Nor does this theorem for actual SL2 presentations extend without adjustment to arbitrary *projective* four-block presentations in the both-infinite case.

## 4. Audit of recent explicit weak-integrality failures

[Church–García-Cortés, *SL2-character varieties of 2-generated groups and failure of weak integrality*, arXiv:2410.23233v2, Theorems 1–3](https://arxiv.org/pdf/2410.23233) classify components of the SL2-character varieties for a single four-block relator via Chebyshev polynomial formulas, and construct specific families
\[
\Gamma_{\ell^k}=\langle a,b\mid a^{\ell^k(\ell^k-1)}ba^{-\ell^k}b^{-2}=1\rangle
\]
which fail weak integrality at exactly \(\ell\). These are particularly relevant potential counterexamples to an unrestricted fixed-element flexibility claim, but Proposition 6 in that paper shows every irreducible characteristic-zero representation in this family gives a finite order to \(a\) of at least 8 (if \(\ell=2\)) or at least 9 (odd \(\ell\)), and gives \(\operatorname{tr}(b)=\pm1\). Such an \(a\) cannot be a rational determinant-one matrix (possible nonscalar finite orders only 3,4,6). In particular these concrete nonintegrality families do not produce split-rational Zariski-dense NIU stages of the required kind, even without asking whether their representations are faithful.

The restricted four-block presentation argument in §3 is consistent with their character-variety classification and uses only elementary calculation for the rational NIU hypothesis. It gives a fully explicit local-unit construction, rather than merely weak integrality (which would not automatically detect the fixed g). The arbitrary nongeneric stage still need not admit a presentation of this kind.

## 5. Uniform bounded S-integrality would also suffice (bad primes may vary)

The fixed-q pinning criterion has a finite-prime strengthening that does not require knowing the good prime in advance.

Fix any \(k\ge0\), \(k+1\) distinct primes \(q_1,\ldots,q_{k+1}\), and elements \(l_i\in H\) with nonintegral \(q_i\)-adic trace (one may use rank's exterior-unboundedness theorem to choose them all in the same p-compact L when \(q_i\ne p\)). Fix \(d,g\). Take the union of the \(k+1\) finite pinning data and enlarge to a single initial finitely generated stage. Then no degree-d determinant-one representation of any later stage, defined over a number field and detecting g, can have \(l_i\) with integral characteristic polynomial at even one place of its coefficient field above \(q_i\). Otherwise determinant one and integrality make all eigenvalues units (their product is one), giving the forbidden representation over the corresponding finite local extension.

In particular, there cannot be cofinally such stages admitting a degree-d representation detecting g which is integral outside at most \(k\) rational primes. The set of exceptional primes may vary arbitrarily from stage to stage, as may the coefficient field. Among the fixed \(k+1\) primes at least one would be outside its exceptional set, yielding the contradiction. Equivalently, every fixed-degree detected algebraic representation at sufficiently late stages has prescribed bad behavior at **every** member of any specified finite list of rational primes.

This makes a uniformly bounded number of bad primes sufficient even when one has no globally integral character. Standard S-integrality existence for each individual finite-type representation variety does not achieve this: the number of exceptional primes can grow with the stage. Nor does the existence of one integral representation with fixed rank but with only a varying detected generator meet the fixed-g requirement.

## 6. One locally integral point on the correct component suffices

A weaker geometric sufficient condition than the trace-flexibility criterion in §1: a geometrically irreducible component of a fixed degree representation/character variety may contain an algebraic q-integral point even when the trace of \(l\) is constant there. If the component also has a point detecting g, there is an algebraic q-integral point detecting g.

Indeed over \(\overline{\mathbb Q}_q\), every nonempty Zariski-open subset of an irreducible variety meets every q-adic neighborhood of any point of the variety. For a singular point use an integral algebraic curve through the point meeting the Zariski-open subset, then a branch of its normalization; after a finite extension the branch point is rational and smooth, and its local étale coordinate gives points arbitrarily near it, outside the finite excluded subset. All data for a chosen specialization lie in a finite extension of \(\mathbb Q_q\). (Zero-dimensional irreducible components are immediate.) Integral matrix entries form a q-adically open set. More economically, on the SL2 character variety integrality of the trace of \(l\) alone is open; for the PGL2 version use \(s(l)\in\overline{\mathbb Z}_q\), and for detection impose the open character condition \(s(g)\ne4\) when it holds at the natural point. Any resulting character is represented over an algebraic extension by a semisimple representation.

In particular a single geometric irreducible component containing both the trivial representation and a point detecting g meets the bounded-element criterion for every q. Likewise weak integrality is sufficient if one can show that the particular component containing a detected point is one admitting local integral points (irreducibility of the relevant character variety is one way to ensure this). Mere connectedness of the whole variety, or an integral point on an unrelated component, is not enough.

[Rumely, *Arithmetic over the ring of all algebraic integers*, Theorem 1 and density theorem](https://math.uchicago.edu/~shmuel/lg-readings/Rumley.pdf) further gives a local-global principle for integral points on affine geometrically irreducible varieties, with approximation at finitely many specified places. This can assemble simultaneous local integral points on the SAME component to a global algebraic S-integral point over some number field (inverting places where no integrality is imposed); it does not create the missing local integral points. Thus a uniform bound on the set of local-integrality obstructions of a detected component would suffice by §5. The natural point need not itself be integral, but its component must admit an integral specialization at some appropriate prime. No theorem establishing this bounded obstruction set for the actual rational NIU stages was found.

## Remaining gap

No theorem was found which forces sufficiently late finitely generated subgroups of the actual Springer H into the above orbifold class, the short-presentation class, or any class with the required fixed-element trace flexibility. The positive constructions apply upon those extra hypotheses, not unconditionally. Problem 19.79 remains open in this research.
