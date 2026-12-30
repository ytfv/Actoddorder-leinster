# Rationality of the local commensurator is redundant

Let v be a place of Q and Γ ≤ SL₂(Q) be Zariski dense. Set C=Comm_{SL₂(Q_v)}(Γ), and C_Q=C∩SL₂(Q).

**Proposition.** C is dense in SL₂(Q_v) if and only if C_Q is dense there. In fact every g∈C satisfies g²∈C_Q.

**Proof.** Fix g∈C. The subgroup Δ=Γ∩g⁻¹Γg has finite index in Γ, so it remains Zariski dense in SL₂ (the latter is connected). Its Q-linear span is M₂(Q): otherwise a nonzero rational linear functional on M₂ would vanish on Δ and hence on SL₂, whereas SL₂ contains a spanning set. Choose a Q-basis X₁,…,X₄ of M₂(Q) from Δ. All gXᵢg⁻¹ belong to Γ, and hence are rational matrices. Thus conjugation by g maps M₂(Q) into itself. It is an injective Q-linear map on this four-dimensional space, so is an automorphism of the Q-algebra M₂(Q). By Skolem–Noether there exists A∈GL₂(Q) inducing the same automorphism. The commutant of M₂(Q) inside M₂(Q_v) consists of scalars, hence g=aA for a∈Q_v×. Since det g=1, a²=1/det A. Therefore g²=A²/det A lies in SL₂(Q) and commensurates Γ. If C is dense, its squares approximate the square of every element of SL₂(Q_v), so the closure of C_Q contains every square. The elementary shears U(t) and L(t) are squares of U(t/2) and L(t/2) and generate all SL₂(Q_v). Thus C_Q is dense. The converse is immediate. ∎

In particular asking for a dense *rational* commensurator does not reduce the outstanding local Greenberg–Shalom-type problem for rational subgroups. The rationality of Γ itself remains a substantive extra condition. At a finite place any nonidentity unipotent u is incompatible with discreteness, since u^{p^n} tends to I. The corresponding cusp-existence assertion is thus an assertion of nonexistence of such discrete rational Γ, not established here.
