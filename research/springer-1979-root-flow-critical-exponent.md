# Root-flow ergodicity and the single-prime growth threshold (19.79)
30 December 2026, 04:36 GMT. This is a necessary condition for the existing two-prime ergodicity route, not the final bridge.

Let H≤SL₂(Q) be the rational image, dense in every local factor and in SL₂(R), and suppose H is discrete in P=SL₂(A_f). Put Γ_p=H∩SL₂(Z[1/p]) and let U_p be the supported upper root group in P. We prove:

**If U_p acts ergodically on P/H then Γ_p is infinite, its action on Q_p²\{0} is ergodic, and its Bruhat–Tits critical exponent δ_p satisfies δ_p > (log p)/2.**

Proof. Write P=G_p×P^{(p)}, G_p=SL₂(Q_p), and K^{(p)}=∏_{q≠p}SL₂(Z_q). Quotienting P/H on the left by K^{(p)} commutes with the supported U_p action. The quotient decomposes over the discrete double-coset space K^{(p)}\P^{(p)}/π^{(p)}(H). The orbit labelled by the identity double coset is nonempty and clopen, thus positive measure for the natural quotient measure class; it identifies with G_p/Γ_p via g↦K^{(p)}(g,1)H. If U_p acts ergodically on the original space, this component is conull and its U_p action is ergodic. The identification respects natural measure classes (obtained by restricting product Haar measure to G_p×K^{(p)}). By standard homogeneous-space duality, U_p ergodicity there means Γ_p ergodicity on G_p/U_p≃Q_p²\{0}, with Haar/Lebesgue measure class (first column map). A finite Γ_p cannot act ergodically on this nonatomic space.

The group Γ_p is discrete in G_p because its remaining coordinates are contained in compact K^{(p)} and H is closed discrete in P: if infinitely many distinct elements accumulate in G_p, pass to a subsequence converging in K^{(p)} and take differences, contradicting H discreteness. It is commensurated by H because SL₂(Z[1/p]) is commensurated by SL₂(Q) (equivalently, the compact-open K^{(p)} is commensurated in P^{(p)}). Its connected Zariski closure is therefore normalized by H and, by infinitude and density, equals SL₂.

Normalize additive Haar measure m on Q_p² so that the integral unit square has mass one. Let A={v:||v||_p=1} (max norm). For γ∈Γ_p, Cartan decomposition γ=k diag(p^n,p^(−n))k' with k,k'∈SL₂(Z_p), n≥0, gives d(o,γo)=2n on the Bruhat–Tits tree. Both compact factors preserve norm and m. Membership of v and γv in A forces one of the k'v coordinates into p^n Z_p, hence m(A∩γ^(-1)A)≤p^(−n)=p^(−d(o,γo)/2).

A countable ergodic measure-preserving action on a nonatomic standard space has infinitely many returns to any positive-measure set A for almost every point of A. Indeed, if a positive-measure subset has only finitely many returning group elements, then it meets each orbit in finitely many points. Using a Borel linear order (on a standard Borel model), choose one representative per such finite intersection. The measurable representative set has positive measure since its countably many translates cover that subset. Partition it into two positive-measure disjoint pieces by nonatomicity; their disjoint invariant saturations contradict ergodicity. Applying Tonelli to the annulus above proves

    ∑_{γ∈Γ_p} p^(−d(o,γo)/2) = ∞.

In particular δ_p≥(log p)/2. But by the previously verified Burger–Mozes divergence-group commensurator argument (springer-1979-divergence-obstruction.md, Corollary 0.3 of https://people.math.ethz.ch/~burger/pub/1996_CAT_-1_-spaces.pdf), an infinite, discrete, Zariski-dense Γ_p commensurated by H cannot be divergence type: the real inclusion would extend continuously across the p-adic completion. Hence equality at the threshold is impossible, proving δ_p>(log p)/2.

The necessary exponent inequality does not by itself imply ergodicity, and none of the current representation-uniqueness arguments forces it at any prime. No proof or disproof is asserted.
