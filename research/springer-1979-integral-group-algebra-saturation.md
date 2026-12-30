# Integral group algebra saturation for a hypothetical counterexample
30 Dec 2026. Unconditional structural consequence of the rational-image reduction; no proof of UnitPair claimed.

Let H ≤ SL₂(Q) be Zariski dense with no nontrivial finite quotient. Put R=∑_{h∈H} Z h ⊂ M₂(Q), where sums are finite. Then

    R = M₂(Q), and ∑_{h∈H} Z(h−I)=M₂(Q).

Proof: R is a unital subring, torsion-free of additive rank at most four. For any prime p and n≥1, R/p^n R is finite. Indeed if elements x_1,...,x_k are independent in R/pR over F_p then they are Q-linearly independent: a rational dependence can be cleared to a primitive integral relation, with at least one coefficient nonzero mod p. Thus dim R/pR≤4. The successive quotients p^i R/p^{i+1}R are isomorphic to R/pR by torsion-freeness, proving |R/p^nR|≤p^{4n}.

The reduction H→(R/p^nR)^× has finite image, even if the quotient ring is zero. Hence h−I ∈ p^nR for every h,n. Let J=∑ Z(h−I). It is a two-sided ideal of R, since multiplying h−I by any k∈H gives difference of two group elements, itself in J. By Zariski density Q R=M₂(Q): the linear span of SL₂(Q) is all matrices. The nonzero rational span Q J is therefore a two-sided ideal of M₂(Q), so equals M₂(Q). In particular mI∈J for some positive integer m.

For each p, choose n>v_p(m). Then mI/p^n∈R. Writing m=p^v m' with gcd(m',p)=1, multiplying by p^{n-v-1} gives (m'/p)I∈R. Bézout with m',p gives (1/p)I∈R. For every prime this holds, so R is a Q-algebra and R=Q R=M₂(Q). Its ideal J is nonzero and hence all of R, proving both assertions.

## Consequences for the finite-pair obstruction

For any nonidentity h∈H and any rational number r there exist finitely many elements a_i∈H and integers n_i such that

    r = ∑_i n_i (tr(h a_i)−tr(a_i)).

Indeed the nonzero Q-linear functional X↦tr((h−I)X) on M₂(Q) is onto, and every X is an integral linear combination of H. Thus if a unipotent u exists, its possible trace differences generate the entire additive Q, rather than merely a localization or a dense proper additive subgroup. More generally this holds for every h≠I, not just trace two.

**Unresolved gap.** The criterion UnitPair asks for a SINGLE a with trace difference 1 and a SINGLE nonidentity unipotent u. Integer combinations of trace differences are not trace differences of a group element in general; neither additive saturation nor Q-linear span implies existence of a trace-two nonidentity. This result supplies an exactly proved ring-level obstruction to a proper H but does not solve 19.79. One still needs a multiplicative mechanism recovering a group member from the integral span; arbitrary formal group-ring units are not elements of H.
