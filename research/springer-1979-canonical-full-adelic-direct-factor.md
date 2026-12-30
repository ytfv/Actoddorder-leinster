# Canonical finite-support decomposition of the full Schlichting completion

30 Dec 2026. In the full rational commensurator branch use G=PSL₂(Q), C=G//Λ, U=closure Λ (core-free compact open), q:C→A=∏'_p PSL₂(Q_p), N=ker q, D=closure H, P=D∩N=N∩U. The previous results b0887e6c and cc9344d prove N compactly generated, noncompact and non-discrete, P compact open in N and normal in D, C=ND and D/P=A. The finite-prime graph argument of cc9344d acts on N/P. We strengthen it to a canonical full restricted-product decomposition (not just a finite-prime enlargement).

**Theorem.** There is a canonical finite nonempty active set S of primes such that

    C = B × Z,   B=q⁻¹(∏_{p∈S} G_p),   Z=C_D(N),
    Z ≅ A_{outside S} topologically via q,
    D=(D∩B)×Z,   B ≅ G//H_S,
    H_S={h∈H: h_p∈K_p for all p∈S}.

Here B is compactly generated, N⊂B. Moreover

    C_C(N)=Z(N)×Z,   C_B(N)=Z(N),

where Z(N) is a discrete closed group (not asserted trivial). The notation Z denotes an actual closed subgroup of C centralizing N, not a formal quotient. The active set is precisely the support of the rational-adelic action on N modulo Inn(P), and every active support of a canonical simple quotient T of the invisible kernel is a subset of S.

## Proof

The normal core of P in N is trivial. It is closed and normal in N, invariant under D (which normalizes P), and hence normal in C=ND. Since it lies in P⊂U and U is core-free in C, it is trivial.

Consequently the continuous permutation action of N on N/P is faithful. The D-action on N/P is by normalizing automorphisms; if a member of D acts trivially on this set, then its conjugation fixes every left N-translation and hence every element of N. Thus the permutation kernel in D is exactly Z=C_D(N).

Let ρ:D→Aut(N) be the actual conjugation homomorphism; ρ(P)=Inn(P) is compact and normal in the image. There is a continuous abstract action map

    f:A=D/P→ρ(D)/ρ(P)

where the target has its quotient topology from the Hausdorff Braconnier topology on Aut(N). This quotient is Hausdorff since ρ(P) is compact. The finite-prime graph argument (or the proof of fa0c3bf3 applied to N and P, using the core-free property just proved instead of simplicity) shows that f kills the pure local factors outside a finite set. Explicitly one takes a finite set of P-double cosets generating N, the open subgroup D₀ preserving their adjacency, and obtains its action on a connected locally finite Cayley–Abels graph; the compact vertex stabilizer has only finitely many prime constituents, so the pro-p-root-generated group K_p for sufficiently large p is killed modulo ρ(P). Simplicity then kills G_p as before. Continuity and density of finite support factors kill the complementary restricted product. Set S equal to those primes for which f on G_p is nontrivial. On the finite product over S, f is injective: commute any kernel element with arbitrary elements of a pure factor, use injectivity there and trivial center. Therefore ker f is exactly the pure complementary restricted product A_{outside S} (not just containing it).

If S were empty, ρ(D)=ρ(P) would be compact, and the no-compact-image property of D proved in d630bdf8 would force ρ(D)=1. In particular P would centralize N, making P lie in its own normal core in N. Thus P=1, contradicting that P is open in nondiscrete N. This proves S nonempty.

The restriction q:Z→A is injective, because Z∩P consists of central elements of N in P, all lying in core_N(P)=1. Its image is precisely ker f: for a coset in ker f, choose a D-lift; its automorphism differs from trivial by ρ(p) for some p∈P, so correction by p gives a lift in Z. Conversely any element of Z projects into ker f. Since Z is closed in D, it is locally compact second countable; the continuous bijective homomorphism q|_Z onto A_{outside S} is an isomorphism by the sigma-compact open mapping theorem.

Z is normal in C: normal under D and centralizes N, and C=ND. Let B=q⁻¹(A_{S}^{pure}), with A_S^{pure}=∏_{p∈S}G_p embedded with identity complementary coordinates. B is closed normal in C. Since q is injective on Z, B∩Z=1. For b∈B,z∈Z their commutator lies in Z by normality and maps to identity under q (pure disjoint supports), so they commute. Every c∈C can be multiplied by the inverse of the unique element of Z matching its complementary q-coordinates to land in B. Thus C=B×Z abstractly, and the inverse product map is continuous by the continuous inverse of q|_Z on the projected complementary coordinates. The same correction gives D=(D∩B)×Z, since Z≤D. D∩B is compact-by-finite-local-product with compact kernel P, hence compactly generated. Finally B=N(D∩B) is compactly generated since N and D∩B are.

The equality U=D∩q⁻¹(K), with K the full integral product, gives U=(U∩B)×(q|_Z)⁻¹(∏_{p∉S}K_p). The compact open U_B=U∩B is core-free in B: its core would be normal in C=B×Z and contained in U, hence trivial. Projecting dense rational G to B yields a dense injective subgroup, injective because S is nonempty and rational G injects into every pure local G_p coordinate. The preimage of U_B is exactly H_S: projecting g to U_B implies g∈U_B Z⊂D and thus g∈H (G∩D=H), and gives the specified integral S-coordinates. Conversely an h∈H_S projects to (D∩B)∩q⁻¹(∏_S K_p)=U_B. The coset action on B/U_B (compact open core-free stabilizer, dense rational orbit) realizes B as the Schlichting completion G//H_S.

## Exact centralizer

Let E=ρ(D)⊂Aut(N) and K₀=ρ(P)=Inn(P). The inner subgroup I=E∩Inn(N) is normal in E, and its projection to E/K₀ is countable: an implementing element of N normalizes P (all D automorphisms preserve P) and N_N(P)/P is countable by openness of P and second countability. Since E/K₀=f(A) is abstractly the finite product ∏_S G_p of uncountable centreless abstractly simple groups, it has no nontrivial countable normal subgroup: a nontrivial coordinate yields by commutation a nontrivial element of that factor in the normal subgroup, hence the entire uncountable factor. Therefore I⊂K₀ (indeed equality).

If c=n d∈C centralizes N, then ρ(d)=Ad(n⁻¹)|_N, so ρ(d)∈I=K₀. Choose p∈P correcting this inner action, giving d∈PZ. It follows c∈NZ, and because Z centralizes N its N-component must be in Z(N). Thus C_C(N)=Z(N)×Z; intersecting with B gives C_B(N)=Z(N). Since any central element of N in P lies in core_N(P)=1, the closed subgroup Z(N) is discrete. No assertion of triviality of that discrete center is needed.

For each canonical simple quotient T=M/J of N considered in fa0c3bf3, the inactive complementary pure factors lift to Z centralizing all of N and therefore act trivially on T. Hence the canonical finite active support for that outer action lies inside S.

## Limitation

This replaces finite-prime enlargement formulas by a canonical full direct factor on the complementary adelic product. In particular the only invisible defect is in the compactly generated finite-support group B. The construction does not force its kernel N compact, elementary, locally linear or trivial. The earlier impossibility criteria for B (infinite flat rank, real-discrete rational pullback etc.) still apply, and the canonical simple quotient reduction to the locally compact Schreier question remains conditional. No nonidentity rational unipotent has been obtained.
