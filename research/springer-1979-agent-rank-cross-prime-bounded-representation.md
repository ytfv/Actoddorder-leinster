# Cross-prime unboundedness and a full-Springer representation restriction

Status: actual unconditional local dichotomy (no assumption of finite-coordinate joint density), and a new restriction using all-dimensional uniqueness. No nontrivial compact analytic quotient produced, hence no unipotent.

Fix p and a torsion-free compact open pro-p subgroup U of G_p=SL₂(Q_p). Let L=H∩U, with H the hypothetical rational Springer image, dense at each local factor and having no finite quotient. L is p-dense and torsion-free. Let q≠p.

## 1. Mixed two-prime closure is discrete or full

Let D be the closure of diagonal H in G_p×G_q. Its projections are dense, but they are not assumed surjective; thus unrestricted Goursat arguments for D itself are invalid.

If D is nondiscrete, choose small torsion-free compact open pro-p and pro-q subgroups U_p,U_q in the two factors. The compact subgroup D∩(U_p×U_q) is nontrivial, because otherwise identity would be isolated in D. Apply Goursat to this compact subgroup and its two compact projections. The common quotient is simultaneously pro-p and pro-q, hence trivial. Thus D contains a nonidentity element lying entirely in one factor, and it is noncentral since the chosen compact opens are torsion-free.

The intersection D∩(G_p×1) is closed and normalized by the p-projection of H: conjugating by diagonal H preserves D and the first factor. Since that projection is dense, it is closed normal in G_p. The same holds for the other factor. A noncentral normal subgroup of SL₂(Q_r) must be all SL₂(Q_r) (abstract simplicity modulo center and perfectness). Therefore D contains a full factor; since the other projection is dense and D closed, D is the full product. This proves the discrete/full dichotomy.

If D is full, L is q-dense by intersecting H with U×V for any nonempty open V⊂G_q. If D is discrete, L is q-discrete: for any compact B⊂G_q its elements with q-image in B lie in the compact U×B, which meets the closed discrete D finitely. Thus L has locally finite image in G_q and is closed discrete there. In that case L acts on the q-tree with finite vertex stabilizers, trivial by torsion-freeness, and is an abstract free group (possibly infinite rank, in fact not finitely generated in the one-hyperbolic-generator branch). Hence for each distinct q:
- L is q-dense and mixed closure full; or
- L is q-discrete and free, and mixed closure discrete.

In particular L is q-unbounded in both cases: dense groups are unbounded, and infinite discrete groups cannot be contained in compact sets. L is infinite since p-dense in infinite U. This replaces any earlier invocation of joint density for proving unboundedness; discrete mixed projections cause no issue.

An independent compact-Goursat verification of just the unboundedness: if q-closure C of L were compact infinite, it is virtually pro-q. The compact joint closure of L in U×C has common quotient simultaneously pro-p and virtually pro-q, hence finite. Thus D contains {1}×C' for open infinite C'≤C, forcing D full by normality/marginal density, then L q-dense, contradiction.

Finally q-unbounded rational Zariski-dense L has an element l with nonintegral q-adic trace. Choose four matrices h_i∈L spanning M₂(Q_q), possible by Burnside (L is Zariski dense because p-dense). If all traces tr(l) were in Z_q, then the expansion of each l in this basis would have uniformly bounded coefficients: solve the fixed invertible trace Gram system using tr(h_i l)∈Z_q. This would bound L in M₂(Q_q), contrary to unboundedness.

## 2. Bounded cross-prime representations of H are trivial

Let K_q be a finite extension of Q_q, q≠p. Suppose φ:H→GL_d(K_q) is any abstract homomorphism whose image of L is bounded. Then φ is trivial.

Indeed choose a field embedding K_q↪C (characteristic zero, transcendence basis cardinal at most continuum); by full Springer uniqueness the composition factors of the resulting complex representation are precisely a multiset of symmetric powers of the natural degree-two rational inclusion, including Sym^0. Therefore for every h∈H its characteristic polynomial, over C, equals the product of those symmetric-power characteristic polynomials. They have rational coefficients, so injectivity of the field embedding yields the same identity over K_q.

Apply this to l∈L with nonintegral q-adic trace from section 1. The roots λ,λ⁻¹ of its natural characteristic polynomial have distinct opposite q-adic valuations; any nontrivial Sym^m factor contributes a nonunit eigenvalue λ^m or λ⁻m. But all eigenvalues of a bounded subgroup of GL_d(K_q) have absolute value one (powers and inverse powers bounded). Contradiction. Hence every composition factor is trivial. Then the complex image is conjugate into upper unitriangular matrices, a solvable group; perfectness of H forces trivial image. This proves the assertion without any continuity hypothesis on φ.

In particular every continuous finite-dimensional q-adic representation of the Reid localized profinite completion of H relative to L is trivial, since its compact open closure of L has bounded image. The key point uses *all-dimensional* Springer uniqueness, unlike the purely finite-quotient edge-density argument.

## 3. Consequence for compact kernels in localized completion

The localized profinite completion at a commensurated subgroup L (Reid, https://arxiv.org/abs/1208.3554) has compact open profinite completion of L, and H maps densely. It admits a continuous map onto G_p extending the given p-adic inclusion, with compact kernel K contained in the compact L closure (the kernel of that closure's map onto U). One can also use any intermediate tdlc completion with these properties.

Suppose K has an H-invariant continuous abelian pro-q quotient B which is topologically finitely generated and nonzero, where q is a good prime not dividing p(p²−1). The closed kernel is invariant also by the completion because H dense and conjugation continuous, so quotient gives an extension of G_p by B. As a finitely generated abelian pro-q group, B has finite torsion subgroup and torsion-free quotient B_tf≅Z_q^m. If m>0, conjugation by H on B_tf defines an abstract representation into GL_m(Q_q) bounded on L (indeed all automorphisms preserve the Z_q-lattice). Section 2 implies this action trivial. Hence the further quotient extension by B_tf is central and nontrivial. If m=0, B itself finite nontrivial, conjugation action is trivial because H has no finite quotient, so this extension is central as well.

Each such central extension by a nonzero finite abelian q-group or Z_q^m splits continuously: over the two compact vertex stabilizers and Iwahori in G_p, the kernel is pro-q and base profinite with all finite quotient orders prime to q. Profinite Schur–Zassenhaus supplies continuous complements unique when central; the sections agree on Iwahori and glue by the tree amalgam. The split projection onto the nonzero compact abelian kernel then maps the dense H onto its nontrivial finite quotients, contradiction.

Thus no such H-invariant finite-rank abelian pro-q quotient can exist. This does not prove the compact kernel is trivial; its nontrivial abelian quotients may all have infinite rank or mix primes, and invariant finite-rank analytic quotients have not been found. The earlier virtual mod-q module result is consistent: compact elementary abelian kernels from nonzero cyclic smooth modules must be infinite-rank and have no nonzero finite-dimensional invariant quotient.

More generally the same representation argument forbids any nontrivial H-action on a finite-dimensional q-adic Lie algebra quotient of K where conjugation by the compact L closure gives bounded operators. Turning that into a contradiction for nonabelian analytic quotients would require controlling the central/kernel extension and finding such a quotient in the first place.

## Conclusion

The 2-adic edge profinite-density property alone is actually automatic in every locally dense J (any finite-index subgroup remains dense in the simple local group), so it cannot prove the desired Springer contradiction. The genuinely Springer-specific restriction here is that finite-dimensional cross-prime representations cannot be bounded even on one compact-open core, and hence certain analytic compact-kernel quotients cannot occur. The missing step is an arithmetic mechanism producing a nonzero invariant finite-rank quotient (or a different representation detecting it). Neither such production nor the unipotent existence assertion is established.
