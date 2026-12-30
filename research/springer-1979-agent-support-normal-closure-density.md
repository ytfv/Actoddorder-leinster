# Support normal closures, dense integral decomposition, and the virtual-index bound

Status: removes the normal-generation/simplicity hypothesis for the original integral-intersection subgroup, and for all its conjugate copies in the maximal NIU normal closure. Also gives an exact index bound on a stronger virtual-commutant hypothesis. No contradiction for the final enlarged maximal H is established.

Write G=PSL₂(Q), H₀ for the original faithful full-Springer NIU subgroup, Γ for PSL₂(Z), and Λ=H₀∩Γ in the full-Comm residual branch. Thus Λ is Zariski dense and commensurated by all G. Use the established finite-adelic density of H₀ and H. As in the previous maximality result enlarge H₀ to a maximal full-Springer NIU H, normal in a maximal NIU M, with pair-generation outside M. The fixed Λ need not equal A=H∩Γ.

Suppose φ is H-central and its Λ-restriction τ is nonregular; in the previous support theorem assume virtual irreducibility
\[
A_\tau\cap\pi_\tau(L)'=\mathbb C \quad(L\le_f\Lambda),
\]
where \(A_\tau=\pi_\tau(\Lambda)''\). The support subgroup \(K_\tau\) contains Λ and every g with φ(g)≠0. It is proper by projective character rigidity of G on the nontrivial tail block.

## 1. Every noncentral normal closure in a faithful Springer group is jointly adelically dense

Let J be H or any rational conjugate of H₀, and take any nonidentity λ∈J. Write N for its normal closure in J. The normal subgroup N is Zariski dense: its algebraic closure is a nontrivial normal subgroup of the connected simple projective algebraic group. More directly N contains λ; its projective local closure in each SL₂(Q_p)/center is nontrivial.

Let C be the closure of N in the projective finite restricted adelic product. This is normal in the full adelic product because N is normal in the dense J. For any p choose the local element x supported on p which does not commute with λ_p. The commutator [x,λ] belongs to C, is supported on p, and is nonidentity. Since C∩G_p is a nontrivial closed normal subgroup of the simple local projective group, it contains G_p. All finite-support local elements belong to C, and they are dense in the restricted product (basic neighborhoods restrict only finitely many factors, with integral outside them). Thus C is the whole finite adelic product. This upgrades individual local density to the joint density needed for factorization; mere independent density is not enough.

The compact-open product of local integral groups has rational intersection Γ, so density gives
\[
G=N\Gamma,\qquad J=N (J\cap\Gamma).
\]
Here one can work in SL₂ rather than PSL₂ for the compact-open argument, or use the projective quotient of the local products; a rational SL₂ matrix integral up to sign locally is integral.

**Finite-index improvement.** For every finite-index subgroup B₀≤J∩Γ,
\[
J=N B_0.
\]
Indeed J/N has no nontrivial finite quotient (as a quotient of J). The image of B₀ has finite index in J/N by the preceding factorization, hence must be all of J/N: a proper finite-index subgroup would give a nontrivial finite permutation quotient. No assumption that B₀ is congruence-open is needed. In particular no claim that N itself has no finite quotients is used.

## 2. Kτ contains H₀, in fact the full normal closure of H₀ in M

First choose λ∈Λ∖{e} with τ(λ)≠0. H-centrality implies φ(jλj⁻¹)≠0 for every j∈H₀. Thus Kτ contains the normal closure N of λ inside H₀. Since Λ=H₀∩Γ and Λ≤Kτ, the preceding density argument gives
\[
H_0=N\Lambda\le K_\tau.
\]
This removes the assumption that H₀ is simple or that λ normally generates H₀. It uses nontriviality of the trace value only to put its normal closure inside Kτ, not to claim the normal closure is H₀.

There is a useful strengthening even though H was enlarged. For every m∈M let
\[
J_m=mH_0m^{-1}\le H,\qquad L_m=\Lambda\cap m\Lambda m^{-1}.
\]
Both subgroup containments use normality of H in M. The group L_m is finite-index in both Λ and mΛm⁻¹ by the preserved full commensuration. It also has finite index in \(J_m\cap\Gamma\): this last group and mΛm⁻¹ are the intersections of J_m with commensurable arithmetic subgroups Γ and mΓm⁻¹, so are commensurable, and L_m is contained in both.

The restriction τ|L_m cannot be regular: the earlier relative trace extension lemma applied in ambient Λ to the finite-index Zariski-dense L_m would force τ to vanish off L_m if regular there, and hence be regular on Λ. Thus choose a nonidentity λ_m∈L_m with φ(λ_m)≠0. H-centrality gives that the normal closure N_m of λ_m in J_m belongs to Kτ. By §1,
\[
J_m=N_m L_m\le K_\tau.
\]
Consequently
\[
P=\langle mH_0m^{-1}:m\in M\rangle\le K_\tau.
\]
This P is normal in M, itself has full Springer uniqueness by the preceding all-representation overlap theorem, and is adelically dense. It is not assumed equal to the globally maximal H. Accordingly \(G=P\Gamma\) and any overgroup of P, including Kτ, is determined at the set level by its integral intersection. In particular
\[
K_\tau=P(K_\tau\cap\Gamma),\qquad H=P(H\cap\Gamma).
\]

**Consequence and exact remaining issue.** If H=P (or equivalently the enlarged integral intersection is contained in Kτ by another argument), then H≤Kτ≤M: for g∈Kτ∖M, pair-generation would give G=⟨H,gHg⁻¹⟩≤Kτ, contradiction. For the actual maximal enlarged H, its quotient H/P has no nontrivial finite-dimensional complex irreducible representation, since every such pullback would be a nontrivial prescribed symmetric power, nontrivial already on P. But that only says it is algebraically invisible, not that it is trivial. Its integral form is a quotient of the virtually free H∩Γ, and no known step excludes an infinite invisible quotient. One must not identify H with the normal closure P just because both have full uniqueness and P is normal in M. The prior Zorn choice only makes the larger H maximal.

For the original H₀ setting with Λ=H₀∩Γ, H₀⊂Kτ follows unconditionally from the support theorem's hypotheses; no enlargement required for that inclusion.

## 3. Strong virtual irreducibility yields a commensurated subgroup and explicit index bound

The following concerns an H-trace directly rather than requiring an extension to G. Suppose σ is a tracial state on H with factor Nσ, and assume the stronger condition
\[
\tag{SVI}
N_\sigma\cap\pi_\sigma(L)'=\mathbb C\quad(L\le_f\Lambda).
\]
Put A=πσ(Λ)''⊂Nσ and define
\[
P_A=\{h\in H:\pi_\sigma(h)\in A\}.
\]
It is a subgroup containing Λ. Write E_A for the trace-preserving conditional expectation.

For k∈Λ∩hΛh⁻¹, \(E_A(\pi_\sigma(h))\) satisfies the same intertwining relation as the compression in the earlier support lemma, now by bimodularity of E_A. If nonzero, it is a scalar multiple of a unitary v∈A by (SVI) (or (VI) within A). The implementing relation shows \(v^*\pi_\sigma(h)\) commutes with πσ(L) for a finite-index L≤Λ, so (SVI) in Nσ forces it scalar. Thus
\[
E_A(\pi_\sigma(h))=
\begin{cases}
\pi_\sigma(h)&h\in P_A,\\
0&h\notin P_A .
\end{cases}
\]
The same dichotomy holds for A_h=πσ(h)Aπσ(h)⁻¹ and its group preimage hP_Ah⁻¹.

For each h∈H put L=Λ∩hΛh⁻¹ and A_L=πσ(L)''. This is a factor under (SVI). The right A_L-module L²(A) is generated by at most [Λ:L] unitary group vectors, using a finite set of group coset representatives of Λ/L. Hence its Murray-von Neumann module dimension is at most [Λ:L] (equivalently the Jones index is at most that group index). To see this directly the corresponding finite sum of copies of the standard A_L-right module maps densely into L²(A) by multiplying these unitaries; dimension of the image cannot exceed the sum of dimensions.

Now choose distinct representatives r_i of cosets of \(P_A\cap hP_A h^{-1}\) in P_A. The vectors πσ(r_i) lie in A and satisfy
\[
E_{A_h}(\pi_\sigma(r_i)^*\pi_\sigma(r_j))=0\quad(i\ne j)
\]
by the dichotomy, since \(r_i^{-1}r_j\notin hP_Ah^{-1}\). As A_L⊂A_h the same holds for E_{A_L}. Thus the right A_L-modules πσ(r_i)L²(A_L) are pairwise orthogonal within L²(A), each of dimension 1. The dimension bound gives
\[
\boxed{
[P_A:P_A\cap hP_Ah^{-1}]
\le[\Lambda:\Lambda\cap h\Lambda h^{-1}]
<\infty .
}
\]
Apply the argument with h⁻¹ for the opposite index. Thus P_A is commensurated by H. Moreover σ is supported on P_A since σ(h)=tr(E_A(πσ(h))), and nonregularity on Λ puts a nontrivial adelically dense normal closure of H in the core of P_A. For any such normal subgroup N, \(H/P_A\) as a coset action factors through H/N; H/N has no nontrivial finite quotient or finite-dimensional irreducible representation.

The factor trace inclusion under (SVI) is therefore not an arbitrary operator-algebraic support construction: it yields an actual commensurated subgroup of H, with explicit virtual-index bounds from the original rational integral group. If its coset action were continuous for the finite adelic topology, the dense N in its kernel would force triviality, giving P_A=H. Noncongruence smooth topology remains a real obstruction. (Continuity in the possibly finer Schlichting topology of Λ is automatic when P_A contains Λ; this does not give adelic continuity.)

## Remaining gap

The density argument removes an unnecessary normal-generation hypothesis and gives concrete information about all original conjugate copies of H₀ in the maximal group. It also shows exactly where the invisible quotient H/P enters. Neither (VI) nor the stronger (SVI) has been deduced from the singular norm-tail hypothesis. Nor does this establish the character dichotomy for equivariant virtual-commutant actions in noncongruence completions. No solution to the original NIU existence problem is claimed.
