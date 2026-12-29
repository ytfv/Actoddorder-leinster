# Casas–Alvero: active research checkpoint

**Status: OPEN. No full proof or characteristic-zero counterexample has been established by this project.**
This branch isolates conjecture research from the repository's existing main work.

## Latest verified status (29 December 2026)

**M5 r6 mask 467 closure (29 December 2026):** The local special mask J=467 is now fully excluded in characteristic zero. Its nonzero-active c0=13 branch is covered by the exact E2/Sylvester-resultant and F19 Bezout certificate [proof](degree20_m5_r6_mask467_nonzero_phase_E2_resultant_20261229.md), including all five inactive mixed phases. In the all-zero-active c0=0 branch, exact recurrence coefficients E2 through E5 force alpha7=alpha17=alpha16=alpha15=alpha14=0 as outer phases; the remaining eight free witnesses are each exactly 0 or the unique deeper root t. The exact 256-assignment certificate has 255 degree-preserving modular Bezout identities (primes 5,7,11,13,17,23,29) and E_empty(0)=-8818498367. See [full mask proof](degree20_m5_r6_mask467_full_exclusion_E2_E5_20261229.md), [E2--E5 verifier](degree20_m5_r6_mask467_mixed_phase_E2_E5_20261229.py), and [deeper-root verifier](degree20_m5_r6_mask467_deeper_branch_bezout_20261229.js). The hostile [phase-coverage audit](degree20_m5_r6_mask467_phase_coverage_audit_20261229.md) correctly identified omissions in the earlier restricted scripts; the E2 resultant and E2--E5/deeper-root lift now close those omissions. This is one local M5 mask, not a degree-20 proof.

**10:12 UTC checkpoint:** Ollie narrowed project to **full degree 20 only**, then Conway's thrackle. All nine residual m6 masks provisionally CLOSED: 6594/7456/7040, [5280](degree20_5280_final_triple_branches_certificate_ghosh.md), [1824/3680](r11_k5_giant_high_certificate.md) [independent giant replay](r11_k5_giant_high_independent_replay_ghosh.md), [3776](degree20_m6_3776_triple_full_audit.md), 6592/6400 [paired inner](degree20_p17_s12_paired_inner_arithmetic_checkpoint_0945.md) and [independent generic outer](degree20_m6_independent_singular_and_r12_interpolation_audit.md) exact joint degree6541 gcd, all nine factors D-zero only/empty. Prior stages 340-mask accumulated audits remain before declaring m6 theorem. **Degree20 OPEN** because M2..5 still under work. [M5 exact census](degree20_m5_initial_frontier_1008.md) 528 masks, first68 r5 excluded, [remaining119 r5 exact full lift](degree20_m5_r5_full_lift_certificate.md) all excluded; hence whole r5 187/187 provisional. r6 167/167 nonspecial closed by geometry; local special mask 467 is now fully excluded by the E2-resultant plus E2--E5/deeper-root certificates. Four centroid-y5 specials remain (1043, 1555, 10375, 10907); for 1555 the nonzero-active subbranch is excluded but the all-zero/deeper-root branch remains open. Higher r M5 work continues. M4 initial p19+p5/p2 masks 828, arithmetic pursuing p17; M3/M2 remain active as below. M4 initial p19+p5/p2 masks828, arithmetic pursuing p17. M3/M2 initial p19 counts1640/3125; [M3 r3 E2 checkpoint](degree20_m23_p19_first_E2_checkpoint.json): proportional branch 248/768 r3 excluded, hostile nonproportional branch44/231 r3 excluded. [Nonproportional p17 a0 classification](degree20_p17_nonproportional_a0_classification.md) only hostile triple, a≠0 classification r3audit active. [Low heavy mark lemma](near_prime_low_heavy_mark_carry_lemma.md) justifies p17 first-carry for M3 proportional and M2 with y2 heavy; M3 r3 proportional cube/double census running. [Uniform carry theorem](near_prime_two_light_orders_carry_obstruction.md) independent ghosh audit; [p5 quartic lift](contracted_quartic_first_digit_lift.md). Existing fixed-root Lean theorem verified locally; focused CI queued id52487994577. No all-degree claim.

**09:44 UTC checkpoint:** [handoff](research_handoff_0944.md). Fourth provisional whole m6 mask5280 excluded by specialist ([proof](degree20_m6_5280_full_p17_provisional.md), independent whole cubic audit complete, final triple audit pending). Remaining five masks1824,3680,3776,6592,6400. [All 11 low-heavy r9 double 1824 and20 cross-prime capacity cases](degree20_1824_p17_double_r9_lowheavy.md) independently verified, leaving five p17 patterns; first two outer centroid closed. [Complete exact p19 generic k5 factorization](r11_k5_final_factor_backsubstitution.md) giant degree13809 irreducible by discriminant parity and DDF; original multiplicity1. [Dual resultants](r11_k5_resultant_dual_derivatives_base19.txt) two degree32697 exact, no alias, erasures125, final field back-substitution ongoing. Paired 6592/6400 all-inner and simple outer specialist closed separately with different p constants, final repeated generic outer interpolation pending (runtime reset, rerun). General [p+3 precision theorem](near_prime_double_shadow_precision.md) all-root-count double-shadow p-adic closeness. Unrestricted CA, Hyp L, degree20 OPEN; no proof percentage.

**09:15 UTC checkpoint:** [handoff](research_handoff_0915.md). Three of nine provisional m6 masks now COMPLETELY EXCLUDED via p17, independently replayed: [6594 and7456](degree20_m6_6594_7456_full_p17_proof.md) (unified finite script exact local exit0), [7040](degree20_m6_7040_full_p17_proof.md). Six remain (1824,3680,5280,3776,6592,6400), unrestricted conjecture, Hypothesis L, degree20 OPEN. [Combined 2097-line fixed-root finiteness theorem](EffectiveFixedRootDegreeBound.lean) actual char-zero factorized hypotheses **kernel compiled exit0** commit2941656, only propext/Classical.choice/Quot.sound; [centered cluster mass binomial theorem](NearPrimeClusterBound.lean) kernel compiled da564754. [Focused CI](../../.github/workflows/casas-alvero-fixed-root.yml) added. New p17 signed gradient and q² lift proof eliminates >90 exact patterns across masks, including all 7456/6594; [unified certificate](degree20_m6_p17_triple_lift_certificate.py) verified local exit0, no external dependencies. [5280 cube proof](degree20_5280_p17_cube_full_proof.md) all317 cube records excluded (223 r6,53 r7,29 r8,2 light-y6,10 r9 incl final characteristic-zero t=1 carry unit ideal); 5280 only two triple patterns 000110011,000001011 remain specialist count. [5280 pure-light digit](degree20_5280_p17_triple_pure_light.md). 6592/6400 only paired p17 singleton r12 remains after specialist/independent eliminations (b0/repeated/inner remaining). 3776 all p17 centroid-exterior excluded; only two triple patterns r10 andr11 remain (all-low-inner r10 closed, r11 finite multiscales). 3680 triple r11 plus two exterior r12 remain. 1824 triple all patterns excluded, nontriple patterns remain. At p19, all r11 k6 k≤4 partitions 1824/3680 eliminated; k5 generic exact resultant degree32842, radical19673, DDF through2144 remainder13809; two small valid low tuple fields3,112 high excluded all four masks; larger factors under work. 6400 sparse k4 q^5 carry corrected and re-eliminated. No full proof or percentage claim.

**08:47 UTC checkpoint:** [handoff](research_handoff_0847.md). Unrestricted CA, Hypothesis L and degree20 OPEN. Nine provisional m6 masks. [Lean verified](NearPrimeClusterBound.lean) both pointwise residue multiplicity≤u for nonproportional X^p A+B and full binomial-support condition for actual Hasse CA systems, standard axioms only (4d1431e6); [all-prime depth digit submasks](padic_cluster_depths.md), [exact degree p+3 classification](near_prime_arbitrary_CA_multiplicity_surplus.md) independently audited (including hostile nonproportional triple shape), [vector-field identities](hypothesis_L_polynomial_vector_fields.md) not uniform proof. [All-nine p17 labels](degree20_m6_all_p17_projected_labels.md) exact independent pattern replay. [New p17 lift](degree20_7040_p17_single_light_lift.md) eliminates sole-light00100000; independent audit in progress, reduces 7040 generic phase systems. [r10 independent structural audit](degree20_r10_r9_independent_lift_audit_0702.md) complete for all eight lowfree masks, not all giant arithmetic blocks. r11 k7/k8/k10 independent, k9 specialist and most independent closed; all four all-low-inner specialist closed. k6 k5 [resultant](r11_k5_resultant_base19.txt) degree32842 computed exactly GF19⁴ FFT interpolation (6b219a54), determinant0 separate specialist closed; factoring and backsubstitution still open. [Resultant setup](r11_k5_resultant_checkpoint_0844.md). k4 exact interpolation engine ongoing. **Correction:** r14 6400 sparse k4 previous carry closure reopened: q^6 inherited from r13, should q^5. Arithmetic reruns, rational simple non-diagonal unaffected. Combined fixed-root Lean file first compile parser collision 0<m (Matroid notation), repaired explicit binder and spaces, V2 running locally; component proofs remain kernel verified. No global proof percentage or success claimed.

**08:15 UTC:** [Consolidated proof so far](consolidated_proof_0814.md) given to user. Unrestricted CA and Hypothesis L remain OPEN. [New arbitrary-root near-prime dichotomy](near_prime_arbitrary_CA_multiplicity_surplus.md) proves n−r≤2(n−p)−3 or one residue cluster of mass≥p, and exact n=p+2 shadow classification X^p(X²−1) or X²(X−1)^p; no lift contradiction. All-low-inner 1824/3680/5280 branches specialist excluded (some final double audit ongoing), mixed low k10 all three closed; generic k9 all three mostly excluded, a0/a10 special under work. 6400 simple non-diagonal outer all F19-phase subclass eliminated including singular/fractional and exact carry, extensions/repeated/inner remain. 6594 generic simple common b, arithmetic progression distinct nonzero a,b,h closed, including exceptional pivot-collision and later-pivot cases, residual zero/repeated progressions remain. 7040 simple anchor β1/4,1/5 closed including deeper simple-zero, β1/3 ongoing. Nine provisional masks still remain; no degree20 proof. Combined effective fixed-root Lean compile still running; component proofs verified. [Independent structural audit](degree20_r10_r9_independent_lift_audit_0702.md) now includes lowfree r10 mixed-y9-only-outer and τ bound. Keep valuation/audit qualifications.

**08:07 UTC checkpoint:** unrestricted CA, Hypothesis L, degree20 remain OPEN. Actual characteristic-zero prime-power normalization and deficiency theorem `factorized_CA_prime_power_bound` now kernel verified with valuation-ring construction, scaled root factors and residue-field Hasse transport ([PrimePowerResidue](PrimePowerResidue.lean), 8886d3c). Coordinate-free split fixed-root deficiency theorem compiled ([CACompanionStateBound](CACompanionStateBound.lean), 340a40c6). Combined explicit fixed-root-count degree theorem compiling locally. Nine provisional multiplicity-six masks remain: r11 1824/3680/5280/7456, r12 3776/6592/6594, r13 7040, r14 6400. [High-r frontier](degree20_m6_high_r_frontier_0800.md), [final r10 generic audit](degree20_m6_r10_final_generic_checkpoint.md). Independent finite arithmetic of all requested r9/r10 major lifts replayed; valuation and structural exhaustiveness audit still ongoing. No full degree20 proof. Native specialists continue, no global completion estimate.

**07:42 UTC checkpoint:** [latest handoff](research_handoff_0742.md). Unrestricted Hyp L/CA and degree20 OPEN. [LacunaryRepeatedFactorBound](LacunaryRepeatedFactorBound.lean) exact characteristic-zero Wronskian repeated-factor degree bound now kernel checked, removes prime restrictions on arbitrary lower binary switch families; [PrimePowerResidue](PrimePowerResidue.lean) kernel checked all nonmultiple residue coefficient vanishing + Lucas contraction (actual p-adic normalization separate). Both no sorry or added axioms. Earlier actual Hasse-input fixed-root-count theorem fully kernel checked. [Geometric cluster-annulus exclusion](annulus_grace_walsh_exclusion.md) applies arbitrary root counts with explicit radial separation. [Near-prime residue degree and n=p+2](hypothesis_L_near_prime_residue_degree.md) excludes nonproportional branches plus some height-two proportional cases; explicit char71 hostile square-shaped contraction recorded. [Low-residue three-label lift](hypothesis_L_three_label_low_residue_lift.md) and binary weighted Newton projections additional restricted results. Degree20 **11 provisional m6 masks remain**: last r10 lowfree3280,5552 and nine higher; prior [48/80](degree20_m6_mask48_lowfree_checkpoint.md), [5232/6320/3312/6352](degree20_m6_lowfree_5232_6320_checkpoint.md) specialist-closed, independent huge shared resultant and generic plus singular 48/80 replay verified. [5560](degree20_m6_mask5560_checkpoint.md) all major finite arithmetic independently replayed; valuation exhaustiveness still pending. [Independent audit](degree20_r10_r9_independent_lift_audit_0702.md) updated. Native swarm running. No full proof, no completion estimate.


**07:19 UTC checkpoint:** read [latest handoff](research_handoff_0719.md). Main fixed-distinct-root-count deficiency theorem is completely Lean kernel verified from real Hasse root-witness hypotheses, [CACompanionStateBound](CACompanionStateBound.lean), commit880c25ff (1416 lines, exit0, only standard axioms). Uniform growth in r remains open. New all-degree three-label adjacent-form nondivisibility (both reducible necessary, n16 both-reducible hostile example gcd1), [exact binary local pencil excess](hypothesis_L_binary_pencil_local_length.md), [first-digit/Hensel all-digit inertia bounds](hypothesis_L_frobenius_first_digit_squarefree.md), [near-prime n=p+1 v_p(f'(1))≤2 squarefreeness](hypothesis_L_binary_real_repeated_root_bound.md), [arbitrary lower-word Wronskian and descent](hypothesis_L_multi_run_wronskian_descent.md), multiplicity-weighted collinear odd-run theorem. All restricted, unrestricted Hyp L/CA OPEN. Degree20 [5560 provisional exclusion](degree20_m6_mask5560_checkpoint.md) now independently replayed generic final q lifts and lambda1 entire leading classification/lifts; earlier branch audits still ongoing. 17 provisional m6 masks remain and all68 seven-support cases independently excluded. Lowfree r10 masks48/80 generic exact elimination nearly complete with small exceptional branches left. [Independent audit](degree20_r10_r9_independent_lift_audit_0702.md) details 4601 repair and r9/r10 replay. No full degree20. Ghosh v3 conditional. Continue active attacks. 


**06:58 UTC checkpoint:** unrestricted Hypothesis L and CA remain OPEN. Proved [collinear odd-run obstruction](hypothesis_L_collinear_odd_run_bound.md), at least r−1 odd supported derivative runs for every assignment, and [Frobenius first-digit Hasse/Nevton polygon obstruction](hypothesis_L_frobenius_first_digit_squarefree.md) for arbitrary integral binary words; both primes5,11 eliminate prior n55 integrality hostile word. First-digit filter alone fails on some degree20 words; quantitative contraction restricts repeated roots to smaller residue clusters. [Paired-Wronskian higher lift](hypothesis_L_two_switch_higher_lift.md) bounds repeated factor degree by d+k−2 throughout 3≤d<p, d≤k<Q exact prime part of m, complementing earlier k<d result; still restricted. Independent audit of 5556/5564 finite classifications and actual Hensel residuals ongoing, full column rank verified. 5560 specialist branches narrowed to three distinct nonzero outer high phases; not eliminated yet. 18 provisional m6 masks remain overall. [CACompanionStateBound](CACompanionStateBound.lean) integrated logarithmic_zero_cover_bound kernel compiled with propext, Classical.choice, Quot.sound only (commit2911757); genuine Hasse root-factor specialization being elaborated. Ghosh v3 remains conditional as verified at06:52; no unrestricted result or progress percentage claimed.


**06:44 UTC checkpoint:** unrestricted Casas–Alvero and Hypothesis L OPEN. All one-break words proved ([reciprocal irreducibility and p-adic proof](hypothesis_L_one_break_word.md)); arbitrary binary words whose constant is not divisible by degree excluded ([integer filter](hypothesis_L_binary_word_integrality_filter.md)); alternating maximal-switch even and odd 3 mod4 words proved ([alternating](hypothesis_L_alternating_words.md)). Two-switch a,b,a restricted family m=L p^a, k<d=n−m<p^a has polynomial degree bound n<1001d² and p|d impossible ([lacunary](hypothesis_L_two_switch_lacunary_degree_bound.md)); moderate ratio, fixed cofactor and finite-prime cycle exclusions [here](hypothesis_L_two_switch_integrality_extension.md). Arbitrary words remain. Degree20 independent all68 seven-support cases; 18 provisional m6 masks (9 r10 incl5560 and 8 outer-y6,4 r11,3 r12,1 r13,1 r14) after [5564](degree20_m6_mask5564_checkpoint.md), [5556](degree20_m6_mask5556_checkpoint.md); independent full r9/r10 lift audits pending. [CACompanionStateBound](CACompanionStateBound.lean) compiled locally with standard axioms only; complete abstract coefficient recurrence/tensor theorem; not full CA formalization. CI certificates frequently cancelled/coalesced, latest formalization job queued. [Degree20 binary high witness enumeration](degree20_binary_higher_witness_exact_check.md) independently verifies 131072 words, reproducing part of known three-recycled-root theorem (not novel). Maintain unrestricted Hypothesis L attacks; read current handoff.


**06:08 UTC update:** unrestricted CA and degree20 still open. All 68 seven-support masks independently audited. Every r9 m6 mask now specialist-excluded; 20 provisional higher-index masks remain (11 r10,4 r11,3 r12,1 r13,1 r14); earlier lowfree r9 and exceptional 4601,7481,1962 require independent audits. Stronger residue-two and residue-three general deficiency bounds independently verified (see [r2](residue_two_sixfold_deficiency_bound.md), [r3](residue_three_sixfold_deficiency_bound.md), [general cubic](general_residue_cubic_sieve.md)); [ResidueTwoCertificate](ResidueTwoCertificate.lean), [BackwardRows](BackwardRows.lean), [PolynomialRecurrenceBound](PolynomialRecurrenceBound.lean) kernel compile with no sorry or native axioms. [Exact degree20 two-shadow depth obstruction and hostile CRT model](degree20_two_shadow_depth_and_hostile_model.md) show two first-order residue partitions with actual witness labels do not force contradiction. User specifically requests attack on [Hypothesis L](hypothesis_L_exact_gap_0607.md), uniform special-grid isolation under Q1-isolated premise, not circular assertion of isolated leading forms.  Ghosh Theorem5.2 establishes equivalence with leading homogeneous common-zero exclusion. The new [blow-up/first-order obstruction audit](hypothesis_L_blowup_first_order_obstruction.md) derives the exact weighted Jacobian identity at a homogeneous zero and gives an abstract two-variable model with isolated all-ones fibre but a nonzero arc at the degree-four grid point. The model is not realised by the elementary-symmetric family, so it is an audit of insufficient generic arguments, not a counterexample to Hypothesis L. Continue active all-degree L attack plus finite m6 lifting; no full proof.


**The unrestricted conjecture is OPEN.** Prioritize all-degree gaps. Read [05:34 handoff](research_handoff_0534.md) and [A6 final certificate](degree20_seven_A6_final_certificate.md).

- Degree20: all nonleading coefficient supports ≤6 independently excluded; **all 68 remaining seven-support masks independently excluded**, including A6 by [independent exact FFT audit](degree20_seven_A6_independent_fft_audit.md). Any degree20 counterexample requires ≥8 nonleading coefficients (≥9 terms). Higher supports remain; degree20 not proved.
- Multiplicity6: all49 r8 masks independently verified; 13 r9 lowfree masks provisionally excluded by specialist, independent audit pending. 23 provisional masks remain (3 r9 exceptions and 20 r≥10). Earlier r6/r7 specialist exclusions not all independently audited.
- All-degree structural theorem [effective tensor bound](effective_deficiency_bound.md) proves fixed-distinct-root finiteness; bound grows with r. Exact [TaylorCoeff](TaylorCoeff.lean), [CompanionCertificate](CompanionCertificate.lean), [TensorCertificate](TensorCertificate.lean), [ObservabilityCertificate](ObservabilityCertificate.lean), [SpecializationCertificate](SpecializationCertificate.lean), [RationalObservationRows](RationalObservationRows.lean), [MinorCertificate](MinorCertificate.lean), [ClearedMinorCertificate](ClearedMinorCertificate.lean), [ObservabilityBound](ObservabilityBound.lean) compile locally without sorryAx. Main tensor bound assembly and improvement uniform in growing r remain open.
- New [reduced Euler–beta witness-capacity lemma](reduced_euler_beta_witness_capacity.md): after anchoring a maximum root, write \(f=X^M Q\) and \(R=H_Mf\). For every nonzero root \(\alpha\) of \(Q\) of multiplicity \(m\), at least \(m\) of \(H_jR(\alpha)\), \(0\le j<\delta\), are nonzero. The proof uses the beta-integral inverse and a strictly positive Pascal minor, equivalently a Schur dimension. Thus each such label can witness at most \(\delta-m\) reduced orders; for an interior maximum root this forces \(s-1\le\sum_i(\delta-m_i)\), where \(s\) is the number of nonzero Taylor coefficients of \(Q\). The hook-content formula gives exact p-adic valuations of the extremal minors. A cluster-jet estimate now gives \(v(H_iQ(\alpha))\ge(W-i)t\) at any nonzero p-adic cluster of mass \(W\) and depth \(t\); the inverse beta transform expresses these coefficients as Pascal-weighted sums of the same \(H_jR(\alpha)\). The plain unit-jet-count version of a block inequality is false: the exact [cluster jet counterexample](cluster_jet_capacity_counterexample.md) has a genuine Hasse–CA Frobenius quotient and cluster mass (q=2), but only one lower jet survives common 2-adic normalization. Any block inequality must retain the full valuation vector and marked zeros, not just support size. The bound still fails to control a growing number of interior labels; no uniform-\(r\) contradiction is claimed.
- [Frobenius cluster quotient and marked-witness descent](frobenius_cluster_witness_descent.md), read alongside [unbounded-root-count quotient/load bounds](unbounded_root_count_quotient_and_load_bounds.md) and [Frobenius contraction of marked witnesses](frobenius_contraction_marked_witnesses.md): the quotient is a nontrivial characteristic-\(p\) Hasse–CA polynomial of degree \(n/q\), and every original witness at a q-divisible index descends to its quotient derivative root. The synthesis note also proves the exact binary descent-number valuation at \(\delta=q\), but that endpoint is already excluded by the stronger critical-witness lift below; it is a strategy obstruction, not a new CA exclusion.

- New [critical-witness coefficient lift bound](critical_witness_coefficient_lift.md): for every exact prime power \(q=p^a\parallel n\), a hypothetical nontrivial CA polynomial must satisfy \(\delta\ge2q\). In the exceptional quotient case \(N=n/q\equiv1\pmod p\), the same marked order-\((n-q)\) witness in \(f=0\) and \(f^{[n-q]}=0\) gives an exact coefficient identity; retaining the factor \(N-1\) in \(\binom n{q+r}\) shows every higher-index term has valuation strictly larger than the leading term when \(q\le\delta<2q\), a contradiction. The finite choose identities are in [CriticalWitnessLift.lean](CriticalWitnessLift.lean); the p-adic valuation and quotient assembly remain paper proofs. This is uniform in the distinct-root count and doubles the old p-adic lower bound, but it remains a lower bound and leaves the unbounded-root-count upper-bound gap open.
- New [cross-prime quotient and Hermite-Hall refinement](cross_prime_and_hermite_hall_refinement.md): in the deficiency-one quotient \(X^{N-1}(X-1)\) with \(N\equiv1\pmod p\), every derivative of order \(N-\ell\) for \(\ell\ge2\), \(p\nmid\ell\), is either zero or a scalar multiple of \(X^{\ell-1}(X-1)\); hence common-index conditions from a different prime power allow both residue classes and give no cross-prime label restriction. The note also proves a rank-independent heavy-cluster Hall deficit: at least \(\max(0,\delta-2e)\) rows of any confluent-Hermite perfect matching from a cluster of mass \(n-e\) must use shifts \(>e\). It records why cluster-mass divisibility alone may leave this deficit zero, and combines \(\delta\ge2q\) for every exact prime power with the tensor bound to sharpen the fixed-interior-count degree estimate to \(n\le\operatorname{lcm}(1,\ldots,\lfloor B_t/2\rfloor)\). The unbounded-interior-root-count case remains open; no proof claimed. This note also records the maximal-root-count positive-characteristic family \(F_p=X^2(1+X^2+\cdots+X^{p-3})\): it is Hasse–CA exactly when \(p-1\) is a power of two, and then has \(p-2\) distinct roots; in particular \(F_{257}\) is a degree-256 Hasse–CA polynomial over \(\mathbb F_{257}\) with 255 distinct roots. This defeats residue-only monomiality/root-count shortcuts, but is not a characteristic-zero lift or counterexample.
- New [unbounded-root-count two-term near-CA obstruction](unbounded_root_count_two_term_near_ca_obstruction.md): for fixed \(p\), \(H=X^{p^{b+1}}(X^{p^b+1}-1)\) is a nonmonomial Hasse–CA quotient over \(\overline{\mathbb F}_p\), of degree prime to \(p\), with \(p^b+2\) distinct roots. Its Frobenius powers are the first residues of exact characteristic-zero two-term lifts \(F=X^n-\binom nD X^{n-D}\), which fail exactly the single complementary derivative \(D\); every other derivative has a common root at zero. The complete first-residue Appell cover still holds. For \(p=2,e=1,b\ge7,b\equiv1\pmod3\), the family has unbounded root count and clears all current \(2Q\) prime-power bounds and applicable \(3Q\) quotient bounds, with \(m=3\cdot2^b+1\) proved not a pure 7-power. This is an exact hostile near-CA family, not a characteristic-zero CA example; it shows first-residue plus the current deficiency bounds cannot alone close the gap. The accompanying lift audit is important: an arbitrary lift with the same polynomial reduction can have nonzero normalized coefficients \(b_i\) in the binomial kernel \(p\mid\binom ni\); these change the low-index Appell polynomials, so the explicit \(P_k=X^k\) pattern cannot be imposed on a general lift. The exact quotient markers at \(\ell=1,p^b\) also force the witnesses for complementary indices \(q,qp^b\) into the sole heavy residue root, yielding exact lift identities \(b_q=b_{qp^b}=0\); the critical witness at \(D\) reduces to a nonzero residue root.


- Independent [critical-witness lift audit](critical_witness_lift_independent_audit.md): checks the unit-witness normalization, the exact two-equation coefficient subtraction, and all three \(p\)-adic valuation estimates in the \(\delta\ge2q\) proof. It also proves that for the exceptional quotient \(S=X^{N-1}(X-1)\), \(H_{N-\ell}S\) is identically zero whenever \(\ell\bmod p\in\{2,\ldots,p-1\}\); the first guaranteed later nonzero derivative is at \(\ell=p^s\), where \(s=v_p(N-1)\), and equals \(uX^{p^s}\) for \(N-1=p^su\). If \(qp^s\le\delta\), its original witness is forced into the heavy cluster. At that index the witness-at-zero case gives the exact coefficient zero \(q_{\delta-qp^s}=0\); a nonzero witness gives a heavy-cluster Pascal tail-cancellation equation. Coupling either with the light-cluster critical identity is the next unresolved step. This is not a stronger deficiency theorem.
- New [confluent Hermite witness matrix](confluent_hermite_witness_matrix.md): the complementary Hasse derivatives form one Appell chain \(Q_k'=Q_{k-1}\), and their full confluent jet matrix has an explicit nonzero Vandermonde determinant. The witness cover gives shifted diagonal zero bands, Hall inequalities, and a p-adic determinant inequality equivalent to a minimum base-\(p\)-carry cost over support matchings; cluster blocks add a further valuation penalty. The Appell chain also gives a zero-run/root-multiplicity budget \(\sum_i d_i(k)\le k\) for every \(k\), with at least one positive term for each \(k\le\delta\), and the exact cross-root shift identity \(A_\ell(z)\equiv e^{(a_\ell-a_i)z}A_i(z)\pmod{z^{n+1}}\), coupling all root-row supports. The reduced Euler–beta/Pascal-minor theorem adds the row-density constraint \(|S_i\cap[1,\delta]|\ge m_i\) at every non-maximum root. The unique first witness is the weighted centroid root (\(Q_1=X-c\)). Exact tests refute a raw total-zero-incidence bound and show that even centroid-aware abstract support/Hall/carry conditions, strengthened by the zero-run budget and beta-Pascal row-density condition, can have zero carry cost; the latter pattern is ruled out in its small multiplicity profile by the actual Appell polynomial identity for \(Q_2\). This is a rank-independent necessary-condition framework, not a proof: the general algebraic support restriction and matching-loss/product-formula step remain open.
- New [near-critical two-cluster/marked-descent obstruction](two_cluster_marked_descent_obstruction.md): if \(q=p^a\parallel n\) and \(q\le\delta<2q\), the p-adic clusters have weights \(n-q,q\), the order-\((n-q)\) witness is forced into the q-cluster, and odd \(p\) forces \(n/q\equiv1\pmod p\). The full marked binary witness word also has a quantitative descent-number divisibility constraint. This is uniform in the root count, but the exact example \(n=24,T=\{8\}\) shows the first coarse constraint does not force \(p^a\)-divisibility; the unrestricted gap remains.
- General [Frobenius radical bound](bivariate_frobenius_radical_bound.md), [cluster-depth/height](padic_cluster_depths.md), [marked cross-prime constraints](cross_prime_marked_witness_sieve.md), [rotational gcd restriction](rotational_symmetry_pruning.md), [marked dyadic mod8 lift](marked_dyadic_mod8_lift.md) narrow candidates without general contradiction. Ghosh November 2026 remains conditional; Jandhyala December 2026 excludes multiplicity≥7 degree20 and strengthens prime-power deficiency lower bound. No unrestricted proof.

**Research instructions:** choose independent route targeting the unrestricted gap; preserve exact witness identities, test candidate lemmas, distinguish mathematical applicability from computational certificates, and commit only to this branch in this repository. Avoid concurrent overwrites and never use sorry or conjecture-as-axiom.

## Target
For a monic polynomial (f) of degree (n\ge2) over a characteristic-zero field, if (f) has a common root with every proper nonzero-order derivative, prove (f=(x-a)^n), or produce an exact counterexample. Work over the algebraic closure; use ordinary or Hasse derivatives equivalently in characteristic zero.

## Research queue (two rotating waves)
These are research tracks, not a claim that fourteen separate agents are running simultaneously.

Wave A: six specialist agents plus coordinator:
1. Ghosh's uniform local hypothesis and unused-root obstruction.
2. Algebraic elimination, resultants, projective witness schemes.
3. Root geometry, Gauss–Lucas, moment and centroid inequalities.
4. Valuations, ramification, characteristic-p reduction.
5. Exact computation and counterexample/certificate search.
6. Independent witness-support combinatorics and interpolation.
7. Coordinator: proof audit, reproducible witness recurrence and synthesis.

Wave B: queued/rotating as capacity opens:
8. Local intersection multiplicity and flat degeneration (started).
9. Newton polygons and finite-field liftability.
10. Scenario partitions and descent-set obstructions.
11. Higher derivative root geometry and inequalities.
12. Apolarity/Abel–Goncharov interpolation.
13. Lean formalization of verified reductions and finite certificates.
14. Hostile counterexample and dependency audit; integrate only verified steps.

## A verified algebraic reduction
Let (f(x)=\sum_{j=0}^n\binom nj b_j x^{n-j}), (b_0=1). Translating to the centroid sets (b_1=0), and the CA condition forces (f(0)=0), hence (b_n=0). Put (S=\{j:1\le j<n,\ b_j\ne0\}). For each (m\in S), a nonzero witness (r_m) is a common root of (f) and its derivative of order (n-m). The normalized derivative is
[
F_m(x)=\sum_{j=0}^m\binom mj b_jx^{m-j}.
]
Thus
[
b_m=-\sum_{j\in\{0\}\cup S,\ j<m}\binom mj b_jr_m^{m-j}.
]
This is exact, triangular, and polynomial in the witnesses.

### Collision/descent-set obstruction
Consider any ring homomorphism from the witness/coefficient ring to a ring in which all chosen nonzero witnesses map to either zero or a common unit (w). Assume at least one maps to (w). Let (T=\{m\in S:r_m\mapsto w\}). The recurrence gives (b_m\mapsto0) for (m\notin T) and (b_m\mapsto z_m w^m) for (m\in T), with (z_0=1) and (z_m=-\sum_{j\in\{0\}\cup T, j<m}\binom mj z_j). Evaluation of (f) at the unit witness gives
[
0=\sum_{m\in\{0\}\cup T}\binom nm z_m=(-1)^{|T|}\beta_n(T).
]
Here (\beta_n(T)) counts permutations of (n) with descent set exactly (T). To see the identity, expand the recurrence as a sum over chains of indices in (T), yielding the alternating sum of multinomial coefficients for all subsets of (T). Inclusion–exclusion on the set of permitted descents gives the asserted sign and count.

In particular, if the chosen nonzero witnesses comprise exactly two rational values proportional to coprime nonzero integers (u,v), with (u\ne v), partition (S=A\sqcup B) by witness (u) or (v). After scaling the roots by a common factor, the recurrence has integral coefficients (b_j). Reduction modulo (|u|), (|v|), and (|u-v|) respectively gives
[
 |u|\mid \beta_n(B),\qquad |v|\mid \beta_n(A),\qquad |u-v|\mid\beta_n(S).
]
In the first ring (v) is a unit; in the second (u) is a unit; in the third they are equal units. Modulus one gives a vacuous condition. Each descent count is a positive finite integer, so each fixed scenario admits a finite exact search of rational ratios. This is a necessary filter, not a proof for arbitrary algebraic witnesses. Novelty relative to existing literature is not claimed.

## Ghosh route
[Ghosh's November 2026 revision](https://arxiv.org/html/2501.09272v3) proves a conditional theorem; it must not be cited as an unconditional solution. Hypothesis L is equivalent, in the relevant slice, to exclusion of nonzero homogeneous solutions.

A useful next attack is the sharp local intersection multiplicity equality at the specialization with all coefficient parameters equal to one. If the system (Q) has an isolated zero at zero, local Bezout gives multiplicity at least the product of its initial-form degrees, ((n-2)!); equality requires regularity of the initial forms. Proving equality uniformly for the required words is still open in this research. Verify the exact hypotheses before relying on the reformulation.

A naive downward characteristic-p shortcut is false. For any prime (p\ge5), set (n=p-1) and work over characteristic (p). The polynomial (x^n-x^{n-2}) shares root zero with every derivative except the Hasse derivative of order (n-2), which vanishes at the root 1 because (\binom{p-1}{2}\equiv1\pmod p). It is not a power of a linear polynomial. This example does not refute the characteristic-zero conjecture.

## Sources and open next steps
- Ghosh, [A conditional proof of the Casas–Alvero conjecture, revision 3](https://arxiv.org/html/2501.09272v3).
- Graf von Bothmer et al., [The Casas–Alvero conjecture for prime powers](https://arxiv.org/abs/math/0605090).
- Castryck, Laterveer and Ounaïes, [Arithmetic exploration](https://arxiv.org/abs/1208.5404).
- Marashdeh, [recent support/witness elimination approach](https://arxiv.org/abs/2608.14726).

Next: independently audit the local multiplicity reformulation, pursue genuinely stronger constraints on multiple nonzero witnesses, reproduce exact modular census results, and test score-based witness selection without mistaking partial arithmetic obstructions for the complete theorem. All claims should be documented with proofs or exact reproducible certificates.


## Degree 20: coefficient support exclusion

This is a proved mathematical reduction coupled with a finite certificate; the full conjecture remains open.

Let a nontrivial centered characteristic-zero Casas–Alvero polynomial have degree 20. After centering, both its degree-19 coefficient and constant coefficient vanish, because the derivative of order 19 has unique root at the centroid, which is also a root of the polynomial. Write
\[
 f(X)=X^{20}+\sum_{m\in S} a_m X^{20-m},\quad S\subseteq\{2,\ldots,19\}.
\]
Each \(a_m\ne0\) for \(m\in S\). If \(w_m\) is a common root of \(f\) and its derivative of order \(20-m\), its Hasse derivative gives
\[
 a_m=-\sum_{i\in\{0\}\cup S,\ i<m}\binom{20-i}{m-i}a_i w_m^{m-i},\qquad a_0=1.
\]

For any prime \(p\), one can choose an algebraic-number realization of the complex witness system: include the roots and their derivative-witness identities, impose nonzero specified coefficients using auxiliary inverse variables, and use the weak Nullstellensatz over \(\overline{\mathbb Q}\). Embed its field into \(\overline{\mathbb Q}_p\) and scale all roots by a root of minimum valuation. All roots, coefficients and witnesses are then integral and at least one root is a unit. The reduction is not \(X^{20}\) (a unit root would contradict that), so at least one nonleading coefficient is a unit. Centering and the support are preserved by scaling.

Starting with \(a_0=1\), scan \(S\) in increasing order and mark an index \(m\) possible if there is an earlier possible index \(i\), or \(i=0\), with \(\binom{20-i}{m-i}\not\equiv0\pmod p\). Induction in the displayed recurrence shows that all unmarked coefficients vanish in the residue field. If no index is marked, the reduction is impossible. If the marked set is a singleton \(m\), the reduced polynomial has form \(X^{20}+\bar a_m X^{20-m}\) with \(\bar a_m\ne0\). Its common witness for the derivative of order \(20-m\) cannot be zero, since the derivative has nonzero constant term. At that witness, the polynomial implies \(\bar w_m^m=-\bar a_m\), while the derivative implies \(\binom{20}{m}\bar w_m^m+\bar a_m=0\). Thus \(\binom{20}{m}\equiv1\pmod p\) is necessary.

For supports of size at most three, the above filter gives exactly:
- after \(p=19\): 154 supports;
- after \(p=2\): 33;
- after \(p=5\): two, namely \(\{4,10,19\}\) and \(\{10,16,19\}\);
- after \(p=17\): none.

The finite enumeration is independently evaluated with exact integer arithmetic and encoded in [SupportSieve.lean](SupportSieve.lean). The GitHub compiler workflow was launched; compilation status is separate from the mathematical argument. It checks the finite filter, not yet the reduction from arbitrary complex polynomials.

Consequently every nontrivial centered degree-20 CA polynomial must have at least four nonleading nonzero coefficients. This is a limited but unconditional necessary condition, and publication novelty is not certified. Work next on extending the sieve to arbitrary support sizes and formalizing the field/reduction bridge. No proof of degree 20 or of the unrestricted conjecture is claimed.


## Prime-plus-one degrees: all-support obstruction

The all-support argument is recorded in [degree20-linear-coefficient-obstruction.md](degree20-linear-coefficient-obstruction.md). More generally, for every prime $p$, a nontrivial centered characteristic-zero Casas–Alvero polynomial of degree $p+1$ must have a nonzero coefficient of $X$. The key divisibility is $p\\mid\\binom{p+1}{m}$ for $2\\le m\\le p-1$. After valuation-normalized reduction modulo $p$, the triangular Hasse-derivative recurrence forces every coefficient below index $p$ to vanish if index $p$ is absent, leaving $X^{p+1}$, which cannot have a unit root. The algebraic-point and valuation-scaling bridge remains to be formalized in Lean.

## Degree 20: support-size-four exclusion and next frontier

The elementary modular support filter leaves eight intermediate four-index supports; their exact census is recorded in [degree20-four-support-candidates.md](degree20-four-support-candidates.md) and reproduced by [degree20-four-support-census.py](degree20-four-support-census.py). The stronger argument in [sparse_four_support.md](sparse_four_support.md), with its exact finite-field checker [sparse_four_support.js](sparse_four_support.js), excludes all eight. Consequently every nontrivial centered degree-20 CA polynomial must have at least five nonleading nonzero coefficients. The next support size to attack is five. This is still a finite subclass exclusion, not a degree-20 solution.


## Candidate theorem: bounded distinct-root finiteness

[bounded_distinct_root_finiteness.md](bounded_distinct_root_finiteness.md) records a proposed theorem that, for each fixed $R$, nontrivial complex Casas–Alvero polynomials with at most $R$ distinct roots occur in only finitely many degrees. The proof combines a finite-cover obstruction for Appell polynomial sequences with a multiscale normalization of root clusters, then treats the one-divergent-multiplicity case by a constructibility argument. This is a potentially substantial asymptotic restriction, but it is not a solution of the unrestricted conjecture. Treat it as a candidate theorem pending hostile line-by-line audit, external literature/priority checking, and formalization; the document explicitly does not claim external peer review.


## Session handoff: 29 December 2026

- **Kernel-checked:** [SupportSieve.lean](SupportSieve.lean), exact finite degree-20 support sieve, [successful GitHub Actions run](https://github.com/ytfv/Actoddorder-leinster/actions/runs/52439492281), \`#print axioms\` reports only propext and Classical.choice.
- **Kernel-checked:** [ModularSupport.lean](ModularSupport.lean), arbitrary-field coefficient vanishing when the corresponding binomial coefficient vanishes; validated on [GitHub Actions](https://github.com/ytfv/Actoddorder-leinster/actions/runs/52439858792) with only standard Lean axioms. New Lucas and monomial corollaries added, awaiting compiler verification. Do not use native_decide or enable trustEvalAsAxioms.
- **Exact reproducible finite calculations:** [three-index supports](sparse_three_support.md) excluded in degree 20 and 24, using Node checker; [four-index supports](sparse_four_support.md) all excluded in degree 20, independently reproduced on the cloud shell. Do not infer a full degree-20 theorem.
- **Proved all-degree special witness family:** [two-endpoint witness obstruction](two_endpoint_witness_obstruction.md).
- **Major candidate theorem:** [bounded-distinct-root finiteness](bounded_distinct_root_finiteness.md), complete argument recorded and independent hostile audit found no flaw so far. It appears to address and strengthen the real-rooted 2015 Chellali surmise; verify novelty and continue independent audit. It does not settle unrestricted CA. Key open bridge: uniform control as the number of distinct roots grows, or a way to amplify one hypothetical counterexample into unbounded degrees. Simple powers fail: for any fixed nontrivial polynomial centered at its centroid, the first nonzero power sum of order s gives a normalized degree-s derivative for its m-th power with all roots of nonzero radius tending to zero as m→∞. They cannot meet the fixed nonzero root labels.
- **Next exact obstacle:** degree-20 supports of size five. The committed first-stage modular filter reproducibly leaves 54 supports. A subsequent script reports five, but its second-stage recurrence currently assumes a common witness-residue normalization that has not been derived from the independent-witness equations; see [size-five filter audit](size5_filter_audit.md). Treat the five as exploratory, not as a necessary candidate list. Continue from the full independent-witness recurrence, and do not claim support-size-five exclusion until every residue/valuation case is proved and independently checked.
- **Ghosh route:** continue attempting universal sharp local intersection multiplicity. Abstract complete-intersection regularity alone is insufficient; genuine elementary-symmetric structure is needed.

The project is running sustained active research every 30 minutes, using available concurrent specialist tracks in rotating waves and continuing compiler checks. Stop research only on a complete unconditional proof or exact counterexample after independent verification, or a user stop instruction.


## Later handoff (03:25 UTC)

- The [general support/Frobenius/Lucas Lean checks](https://github.com/ytfv/Actoddorder-leinster/actions/runs/52440126670) all compiled; \`#print axioms\` reports standard axioms only. Both the finite and general arithmetic work are kernel verified.
- [Effective deficiency bound](effective_deficiency_bound.md): independently audited shorter tensor-recursion proof implies explicit degree bound \(n\mid\operatorname{lcm}(1,\ldots,B_r)\), \(B_r=r((r-1)^r)((r-1)^r-1)/2-r+2\). This would establish the bounded-root surmise effectively. Novelty and external review still outstanding. It does not settle unbounded root count.
- [Five-index supports](sparse_five_support.md): all excluded in degree 20 by exact filters, gcd certificates and p19 Taylor/Newton arguments; the coordinator independently executed both size-five scripts and two agents audited the p-adic argument. The degree-20 theorem remains open. Preliminary size-six work now has four hard supports with both low-order coefficients vanishing; no final exclusion there.
- [Multiplicity-six lifting attack](degree20_m6_lifting_checkpoint.md): specialist reported conservative mask count reduced from 340 to at most 172, including 4117 further excluded (3422 assignments; all fail through q^7). Independently reconstruct full verifier and audit before definitive claims. Masks 3585 and 4225 had capped enumeration and are unresolved.
- Next run: prioritize (i) attack the actual unrestricted theorem by seeking a stronger root-count/observability bound or new invariant; (ii) formalize the tensor proof and prime-power bound in Lean; (iii) attack the four remaining size-six supports and complete exact multiplicity-six certificates; (iv) explore Ghosh sharp multiplicity and the three-witness classes without recycling disproved shortcuts. Run GitHub CI on every Lean change, repair failures and inspect #print axioms.


## Independent tensor-observability audit (03:26 UTC)

- Added [tensor_observability_audit.md](tensor_observability_audit.md), independently re-deriving the root-indexed generating functions, companion recurrence, determinant threshold, observability row-span argument, and backward specialization. No gap was found in that central finite-dimensional argument during this pass.
- The concrete quantitative bottleneck is now explicit: the bound uses only the ambient tensor dimension \(D=(r-1)^r\). The observability rows are decomposable tensors with all factors driven by the same shift and built from the same root-difference data. Seek a structural bound on their span dimension or a lower-degree nonzero minor.
- The unrestricted obstruction remains unchanged: fixed-root-count families are controlled, but no mechanism converts an arbitrary single CA counterexample into an unbounded-degree family with bounded root count. Do not describe the tensor result as a proof of the conjecture.


## Correction: degree-20 support size five, 29 December 2026

A simple-root Hensel argument resolves the apparent witness-residue gap in the degree-20 five-support sieve. Modulo 19 the normalized polynomial is \(X(X-1)^{19}\). Since zero is a simple residue root and \(f(0)=0\) exactly, Hensel uniqueness forces any root reducing to zero to equal zero. A support-index derivative witness cannot equal zero because its derivative equation would force the corresponding nonzero coefficient to vanish. Therefore every support-index witness reduces to one; see [size5-first-order-audit.md](size5-first-order-audit.md).

The first-order all-unit recurrence, independently checked by [size5_first_order_audit.py](size5_first_order_audit.py) and the all-prime sieve in [size5_filter.js](size5_filter.js) / [size5_residue_filter.py](size5_residue_filter.py), leaves **five** degree-20 support-size-five candidates:
\[
\{3,4,10,18,19\},\ \{3,10,16,17,19\},\ \{4,5,10,17,19\},\
\{4,10,12,17,19\},\ \{8,10,16,17,19\}.
\]
The earlier 28-case computation was an over-relaxation that allowed impossible residue-zero witnesses; it is superseded. These five supports remain only necessary-condition survivors. The subsequent Taylor and Hensel-lifting eliminations are still exploratory, and no degree-20 or unrestricted proof is claimed.


## Audit correction: the five-support p=19 residue fibre (03:31 UTC)

The preceding 03:29 correction over-enumerates witness residues. It is correct
to distinguish the witnesses as independent algebraic roots, and their
higher-order 19-adic lifts need not coincide. It is not correct to allow a
support-index witness to reduce to 0 once the p=19 reduction has been
established.

Here is the missing root-fibre argument. In the valuation-normalized
realization, all roots are integral, and the coefficient-vanishing lemma
forces every coefficient of X^2,...,X^18 to vanish modulo 19. The degree-20
prime-plus-one obstruction forces the coefficient a_19 of X to be a unit;
otherwise the reduction would be X^20, contradicting the existence of a
unit root. After scaling by a nonzero root, the reduction is
\[
\bar f(X)=X(X-1)^{19}.
\]
Write f=XQ. Then Q(0)=a_19 is a unit. If a nonzero root r of f reduced to
0, then Q(r)=0 while Q(r) is congruent to Q(0), a unit, modulo the maximal
ideal. This is impossible. Equivalently, the simple residue root 0 of f is
already occupied by the exact root 0, so no other root can lie in that
residue class. Thus every nonzero root of f reduces to 1. For each m in the
support, the witness r_m is nonzero because
D^[20-m]f(0)=a_m != 0. Therefore every support-index witness reduces to 1.

This does **not** identify the witnesses with one another: it fixes only
their residue, not their higher 19-adic digits. The all-unit first-order
recurrence uses only this common residue and is therefore compatible with
independent witnesses. The exact all-unit filter leaves the five supports
listed in sparse_five_support.md. The 28-support count from enumerating all
16 formal 0/1 patterns is a conservative superset containing patterns that
cannot arise from actual nonzero roots; it must not replace the sharper
five-support necessary filter.

The current size5_filter.js and size5_residue_filter.py both use the
root-fibre-forced all-unit recurrence and independently return the same five
supports. The temporary 28-pattern enumeration was an overinclusive audit
variant and has been superseded.
The separate Taylor/Newton exclusion of those five supports remains a
candidate proof requiring hostile audit; this residue correction alone does
not settle the degree-20 case.


## Degree-20 low-multiplicity p=5 reduction (03:34 UTC)

- Added [degree20_p5_low_multiplicity.md](degree20_p5_low_multiplicity.md) and the exact SymPy verifier [degree20_p5_low_multiplicity.py](degree20_p5_low_multiplicity.py). The transfer to degree four over \(\overline{\mathbb F}_5\), followed by an exact resultant/Gröbner calculation, leaves precisely \(T(T-1)^2(T-2)\), \(T(T-1)(T-3)^2\), and \(T^2(T-1)(T+1)\).
- This fills in the low-multiplicity p=5 residue classification; it does not exclude any branch. For chosen root multiplicity \(m\ge6\), the reduction is divisible by \(T^2\), forcing the third branch. For \(m\le5\), the two additional branches must be handled.
- Added [degree20_frontier_audit.md](degree20_frontier_audit.md) to distinguish support size from root multiplicity and to record that eliminating \(M=6\) alone still leaves \(M=2,3,4,5\).


## Degree 20: support-size-six frontier (29 December 2026)

After the support-size-five candidate proof, the exact necessary-condition sieve for six-element supports starts with \(\binom{18}{6}=18,564\) possibilities. The universal prime filters leave 348; the \(p=19\) Hensel-justified all-unit first-order condition leaves **14**. The JavaScript and independent Python enumerations, with exact expected lists and CI checks, are in [size6_frontier.md](size6_frontier.md).

The 14 supports are a new frontier, not excluded cases. Next investigate their reductions at 13 and 17 and develop higher-order \(19\)-adic compatibility equations with independent witness lifts. No degree-20 proof is claimed.


## Joint low-multiplicity reductions at 2 and 5 (03:36 UTC)

- [degree20_p5_low_multiplicity.md](degree20_p5_low_multiplicity.md) classifies the degree-four Hasse-CA reduction at 5: exactly \(U_1=T(T-1)^2(T-2)\), \(U_2=T(T-1)(T-3)^2\), and \(U_3=T^2(T-1)(T+1)\).
- [degree20_p2_low_multiplicity.py](degree20_p2_low_multiplicity.py) exhaustively classifies the degree-five Hasse-CA reduction at 2: exactly \(V_0=T(T+1)^4\) and \(V_1=T^4(T+1)\). For chosen root multiplicity \(m\ge5\), only \(V_1\) is compatible with divisibility by \(X^m\).
- The joint residue fibres of the twenty roots must therefore satisfy a \(2\times3\) contingency-matrix constraint with p=2 row sums \((4,16)\) or \((16,4)\), p=5 column sums \((5,10,5)\), \((5,5,10)\), or \((10,5,5)\), and the \\(0,0\\) cell at least \(m\). This is a necessary condition only; it does not yet align derivative witnesses across the two primes or exclude any remaining case.


The 14 size-six survivors also pass a further exact local exclusion: all 434 assignments in which the five witnesses other than \(r_{19}=1\) take at most one additional common value \(x\) are ruled out by modular gcd certificates. The verifier is [size6_two_value.py](size6_two_value.py): 433 certificates use modulus 1009 and one uses 1013. Thus any remaining degree-20 candidate in this frontier must use at least two distinct non-1 witness values among those five derivatives. This is not yet a contradiction.


## Sharp joint-fibre root-count bounds (03:39 UTC)

- The (p=2) and (p=5) residue partitions can be paired root-by-root in a common splitting field. For maximum root multiplicity (M), each nonempty joint residue cell of total multiplicity (q) contains at least \(\lceil q/M\rceil\) distinct roots; the chosen root of multiplicity (M) lies in cell \((0,0)\).
- Exact enumeration of all compatible \(2\times3\) integer matrices, in [degree20_joint_fibre_root_count.py](degree20_joint_fibre_root_count.py), gives lower bounds on the number of distinct roots: \(M=2\Rightarrow r\ge11\), \(M=3\Rightarrow r\ge8\), \(M=4\Rightarrow r\ge7\), \(M=5\Rightarrow r\ge5\), \(M=6\Rightarrow r\ge4\). The proof and sharpness-for-the-marginal-constraints qualification are in [degree20_frontier_audit.md](degree20_frontier_audit.md).
- In particular, the low multiplicity cases \(M\le4\) have at least seven distinct roots. This is a stronger necessary condition than \(\lceil20/M\rceil\), but no contradiction or degree-20 resolution follows yet.


## Three-prime root-count refinement (03:42 UTC)

- The (p=19) centered reduction has a unique simple root, the centroid, in its zero residue fibre; all other nineteen roots reduce to the other residue class. Pair this distinguished root with the joint (p=2,p=5) residue matrix.
- [degree20_joint_three_prime_root_count.py](degree20_joint_three_prime_root_count.py) exhaustively checks every allowed (2\times3) matrix and every possible cell containing the centroid. The refined lower bounds are (M=2\Rightarrow r\ge11), (M=3\Rightarrow r\ge8), (M=4\Rightarrow r\ge7), (M=5\Rightarrow r\ge5), and (M=6\Rightarrow r\ge5). In particular every hypothetical degree-20 counterexample has at least five distinct roots, and the (M\le4) strata have at least seven.
- This uses the prime-plus-one reduction as well as the two residue classifications. It is a sharp bound for the three-prime marginal constraints only, not a realization or a contradiction.


The nine supports with \(H_2(1)/19\ne0\) are excluded by [size6_h2_unit_exclusion.py](size6_h2_unit_exclusion.py), justified by the group-diagonal Hensel lemma in [size6_group_diagonal_hensel_lemma.md](size6_group_diagonal_hensel_lemma.md). Nonzero leading \(\mu_{17}\)-residues have unique Hensel lifts, while zero leading residues are exact zero by valuation dominance. Thus all corrections remain in the same group-diagonal subspace, and the first nonzero homogeneous component of the restricted \(G=f(1)/19\) cannot be cancelled by corrections. The verifier checks all nine supports over \(\mathbb F_{19^8}\), including the two cubic restricted cases. This restores the nine H2-unit exclusions, conditional on the p-adic transfer and the two-distinct-non-1-witness restriction.

## Five-root multiplicity-pattern sieve (03:44 UTC)

- With the simple centroid root and Jandhyala's bound (M\le6), an exactly five-root degree-20 counterexample can have only six multiplicity patterns. The joint (p=2,p=5) residue marginals, together with the (p=19) centroid singleton, exclude three of them.
- [degree20_five_root_multiplicity_patterns.py](degree20_five_root_multiplicity_patterns.py) checks every assignment of the five root multiplicities to the six joint residue cells. The only surviving patterns are \((1,3,5,5,6)\), \((1,4,4,5,6)\), and \((1,4,5,5,5)\). Compatible residue-cell assignments exist for these three, so the result is a narrowing of the five-root case, not an exclusion.


## Independent coordinator audit: degree-20 support size five (03:47 UTC)

- Independently checked the p=19 all-active witness normalization: the reduction is X(X−1)^19; zero is a simple residue root already occupied by the exact root zero, so every nonzero support-index witness reduces to 1. The exact first-order sieve leaves the five sets listed above.
- Reproduced the restricted two-value gcd certificates: all 75 nonempty assignments of the four lower-index witnesses to {1,1+t} fail (74 modulo 1009, one modulo 101); the all-1 assignment fails by its exact nonzero G0 value. This supplies the required at-least-three-witness-root condition for the four ordinary Newton cases.
- Independently recomputed the μ17 leading-residue enumeration. It eliminates (4,10,12,17) and (8,10,16,17) at first order, and forces the unique partitions for (3,10,16,17) and (4,5,10,17). Their second-order forms, respectively 12+14ζ+12ζ² and 2, exclude both.
- Independently derived the exceptional U=(3,4,10,18) case split and checked its exact polynomial identities. The key identities are H=tH1 with H1≡2, J≡12, G linear part 4u+17w+17t, and the two finite-field gcds for P(X)=5X^17+12X+2. The t=0 and t≠0 cases both contradict the exact parent-root equation. See [size5-exceptional-case.md](size5-exceptional-case.md) and [size5_exceptional_case.py](size5_exceptional_case.py).
- **Conclusion:** all degree-20 supports of size at most five are excluded. Together with the four-support result, a hypothetical degree-20 counterexample must have at least six nonleading nonzero binomial coefficients. The existing exact size-six frontier has 14 candidates; it remains unresolved.
- This is not a degree-20 proof or a solution of the unrestricted conjecture. The p-adic algebraic-realization bridge and the finite certificates still need Lean formalization and independent external review. No novelty claim is made.

## Independent degree-20 six-support audit additions (29 December 2026)

The 14-support frontier has been sharpened as follows:

- The p=19 all-unit normalization is justified by the simple-root fibre argument: modulo 19 the centered polynomial is (X(X-1)^{19}), and the exact root 0 is the unique root reducing to 0. Every nonzero support-index witness therefore reduces to 1.
- The candidate ((3,4,9,10,12,19)) is excluded by a **direct characteristic-13** three-index calculation. Its binomial-basis reduction has surviving indices ((3,4,19)); [degree20_p13_three_support_exclusion.js](degree20_p13_three_support_exclusion.js) uses exact integer binomial coefficients and checks the algebraic gcd system over (mathbb F_{13}). This is not an application of the large-prime characteristic-zero reduction theorem at p=13.
- The two H3-unit cases ((2,4,10,12,18,19)) and ((3,4,10,13,18,19)) have independent exact finite-field Hensel arithmetic checks in [degree20-six-support-hensel-audit.py](degree20-six-support-hensel-audit.py), cross-checked by [degree20_six_support_residue_audit.py](degree20_six_support_residue_audit.py). The 49/289 residue-tuple counts, double-root sign conditions, and zero second-order survivors are reproduced. The valuation/Newton-polygon bridge still needs a consolidated proof.
- Case C with (e=0,d\ne0) is independently excluded in [degree20_caseC_e0d1_audit.py](degree20_caseC_e0d1_audit.py): the factor degrees (1,4,5,6), irreducibility checks, factor-field enumerations, and mixed-degree argument leave only ((a,b,c)=(1,1,1)), contradicting the exact two-value exclusion.
- Case C with (d=0,e\ne0) has a separate exact audit in [degree20_caseC_d0e1_audit.py](degree20_caseC_d0e1_audit.py). Case C with (d=e=0) and (d,e\ne0) remains to be independently closed.
- The final case-D checkpoint reports exclusions of all its valuation branches, and the generic quotient-ring calculation has been independently reproduced by the coordinator. The earlier branch calculations and the full applicability bridge still need a consolidated hostile audit; do not yet promote this to a completed formal exclusion.

The nine \(H_2\)-unit supports are now restored as exclusions by the group-diagonal Hensel argument: equal nonzero leading residues have identical full lifts by simple-root uniqueness, and zero leading residues are exact zero. Therefore the Taylor calculation is performed on an invariant group-diagonal subspace, so the first nonzero restricted homogeneous term is not altered by higher corrections. See [size6_group_diagonal_hensel_lemma.md](size6_group_diagonal_hensel_lemma.md). Together with the direct characteristic-13 exclusion and the case-specific audits, this leaves the four difficult supports described below. The global size-six case is not yet closed.

The CI workflow has been extended to execute the new direct-p13, Taylor, Hensel, and case-C factor-field audit scripts. The unrestricted Casas–Alvero conjecture remains open; no degree-20 proof is claimed.


## Latest handoff: independent D-branch arithmetic (29 December 2026)

The six-support frontier remains the active degree-20 target. The 14 candidates have been reduced to four difficult supports: two H3-unit cases, case C with two exceptional-shift subbranches, and case D.

New independent work:
- [size6_two_value.py](size6_two_value.py) checks all 434 one-parameter assignments over 29 explicit primes, plus the all-witnesses-equal-1 cases. This forces at least two distinct non-1 witness values among the five support-index witnesses for every six-support candidate.
- [degree20-six-support-h3unit-verifier.py](degree20-six-support-h3unit-verifier.py) is a second exact \\(\\mathbb F_{19^{10}}\\) construction for the two H3-unit cases. It independently reproduces the 49/289 first-order tuple counts, double-root branch counts, and zero second-order survivors.
- [degree20-six-support-d-generic-audit.py](degree20-six-support-d-generic-audit.py) independently reproduces the generic case-D quotient-ring calculation: degree-327 elimination polynomial, degree-305 squarefree modulus, one split into degree-2 and degree-303 components, unit gcds after division by \\(X-c\\), the forced relation \\(c=d\\), and the final cubic gcd obstruction. It uses only the Python standard library and is included in the Casas–Alvero CI workflow.

Current proof status:
- The five-support exclusion is established in the research branch, with its (p=19) all-unit normalization now explicitly justified by the simple-root fibre argument.
- The two H3-unit six-support exclusions have independent finite-field arithmetic checks; the valuation/Newton-polygon bridge still needs one consolidated proof.
- Case C's (e=0,d\\ne0) and (d=0,e\\ne0) branches have exact factor-field audits. The (d=e=0) and (d,e\\ne0) branches still need independent closure.
- Case D has exact checks recorded for its special branches and a new reproducible verifier for the generic (e\\ne0,c,d\\ne0,B\\ne0) branch. The remaining task is a consolidated hostile audit of the exceptional-shift reductions and their applicability to an actual degree-20 CA polynomial.

The working six-support exclusion is not yet a fully formalized degree-20 theorem. The unrestricted Casas–Alvero conjecture remains open; no full solution is claimed.


## 2026-12-29 — exact exclusion of five-root degree-20 candidates

The joint p=2, p=5, p=19 residue-fibre sieve, together with the root-multiplicity bound M ≤ 6 and the p=19 simple-centroid obstruction, leaves exactly three possible sorted multiplicity profiles if a degree-20 counterexample has five distinct roots:
(1,3,5,5,6), (1,4,4,5,6), and (1,4,5,5,5).

I added `degree20_five_root_CA_exclusion.py`. For each profile, it places the centroid root at 0, scales a root of multiplicity equal to the second profile entry to 1, and eliminates the final root using the weighted-centroid relation. For each derivative order 6, 12, and 18, the CA property requires one of the five roots to be a witness. All 5^3 = 125 assignments per profile are checked. In every one of the 375 cases, the exact Groebner basis over Q[x,y] is {1}; hence no complex solution exists. I independently reran this computation with exact SymPy arithmetic, and the script is now in the CI workflow.

Consequently, subject to the cited multiplicity and residue-fibre inputs, a degree-20 counterexample must have at least six distinct roots. This does not address six or more roots, and the Groebner computation is not yet Lean-formalized. See `degree20_five_root_CA_exclusion.md` for the full argument and scope.


### Independent r=7 front-end audit (29 Dec 2026)

Added `degree20_m6_r7_mask_audit.py` and included it in `.github/workflows/casas-alvero-lean.yml`. The independent standard-library reconstruction reproduces 135,254 p=5 labels, 494 p=19 first-order masks, and 340 p=5-compatible masks. The first-unit-index histogram is 6:175, 7:80, 8:49, 9:16, 10:11, 11:4, 12:3, 13:1, 14:1. The 80 first-unit-index-7 masks split into four with 6 in J and 76 with 6 outside J. It also verifies that H(z)=6z^13+z-7 factors as 6(z-1)(z-9)(z-14)h_10(z), with h_10 irreducible over F_19.

This independently confirms only the r=7 mask front end and residual-field factorization. The q^2 root correction and the reported 31/43/76-mask exclusions remain unverified by this audit. The corresponding GitHub Actions run was cancelled before any job steps began; this is not a passing CI result.

## Superseding six-support status update — 29 December 2026

The earlier handoff paragraph saying case-C branches remained open is now superseded. Every case-C valuation branch has an independent exact arithmetic checker:
- (d=0,e\ne0): degree20_caseC_d0e1_audit.py;
- (e=0,d\ne0): degree20_caseC_e0d1_audit.py;
- (d=e=0): degree20_caseC_d0e0_audit.py;
- (d,e\ne0,r=1): degree20_caseC_r1_audit.py;
- (d,e\ne0), degree-17 parameter factor: degree20_caseC_degree17_audit.py.

The earlier raw-Taylor objection to the nine \\(H_2\\)-unit exclusions is superseded by [size6_group_diagonal_hensel_lemma.md](size6_group_diagonal_hensel_lemma.md). The lemma proves that equal nonzero leading \\(\\mu_{17}\\)-residues have identical full Hensel lifts, and that zero leading residues are exact zero. Thus each witness vector lies in the corresponding invariant group-diagonal subspace, where the first nonzero restricted homogeneous component of \\(G=f(1)/19\\) is a genuine obstruction. The exact checker [size6_h2_unit_exclusion.py](size6_h2_unit_exclusion.py) excludes all nine \\(H_2\\)-unit supports, conditional on the p-adic integral-model bridge and the separate two-distinct-non-1-witness certificate.

The five \\(H_2\\)-degenerate supports and the full support-size-six applicability chain remain separate. Several of their named valuation branches have independent finite-field checkers, but a consolidated proof must still establish that every characteristic-zero hypothetical CA polynomial enters one of the audited cases, with all Newton-polygon, exceptional-shift, integrality, and Hensel hypotheses verified. The unrestricted Casas–Alvero conjecture remains open; do not claim the degree-20 case solved.

## Additional independent case-C checks (29 December 2026)

Two more alternate-field implementations have been added and wired into CI:
- `degree20_caseC_de_zero_audit.py` uses a different quadratic-field presentation to recheck the (d=e=0) bulk residues. It finds exactly 16 first-order triples: zero and ((\zeta,11\zeta,\zeta)) for the 15th roots of unity. The simple-root Hensel corrections give second-order (G)-residual (3\pmod{19}). This is conditional on the exceptional shifts being exactly zero; it does not prove that valuation subcase.
- `degree20_caseC_de_nonzero_audit.py` independently reconstructs the degree-17 ratio branch in (\mathbb F_{19^{17}}): the residual degree-13 factor is irreducible, the only triple among the four base-field roots and zero satisfying the centroid equation is ((r,r,r)), and the final quadratic obstruction is nonzero. The sparse Frobenius argument is still a separate mathematical lemma, stated in the checkpoint.

The existing (r=1) repeated-root audit had two implementation defects: the degree-six modulus test computed (gcd(X^{19^k},M)) instead of (gcd(X^{19^k}-X,M)), and the constant-field embedding helper was missing. Both have been corrected, and the audit is now included in the workflow. Do not count it as passed until an uncancelled Actions run completes.

The remaining case-C review is therefore concentrated on the exceptional-shift valuation bridge in (d=e=0), the corrected (r=1) repeated-root correction equations, and their derivation from the exact Taylor data. Case D's generic quotient-ring branch now has its own standard-library verifier; the special D branches and the p-adic applicability chain still need a consolidated hostile audit. No degree-20 or unrestricted Casas–Alvero proof is claimed.


### r=7 quadratic-lift audit status

The p=5/p=19 mask census and residual polynomial are now independently reproduced (see `degree20_m6_r7_mask_audit.py`). The subsequent q^2 lift is not yet independently reproducible from the checkpoint as written: the normalization of `B_7,B_8,L_i,Q` relative to the mask recurrence, the q-scaling, and the exact DFS assignment predicates are not defined. A naive identification of `B_7,B_8` with the first-order mask coefficients is inconsistent with the stated `u(0)=0` relation for 73 of the 76 masks, so it is not the intended normalization. Do not treat the reported 31/43/76 exclusions as independently verified until those definitions and the exact verifier are recovered or derived.


### Independent five-root high-order audit (29 Dec 2026)

Added `degree20_five_root_high_derivative_audit.py` to the Casas–Alvero CI workflow. It reconstructs the five-root polynomial independently, computes Hasse derivatives from their coefficient formula, and checks orders 18, 17, and 16. All 375 witness assignments across the three surviving multiplicity profiles again have exact Gröbner basis ({1}). This independently cross-checks the existing orders-6/12/18 computation. The conclusion remains conditional on the degree-20 multiplicity and residue-fibre inputs; cases with six or more distinct roots remain open.


### Degree-20 three-index support: independent rerun and rational cross-check

I independently reran the exact finite-field three-support checker over all \(\binom{18}{3}=816\) triples: 810 are excluded at p=1009 and the remaining six at p=1013, with zero failed triples. The six p=1013 cases are \((2,4,16),(3,6,19),(3,14,15),(4,16,18),(5,6,17),(6,10,14)\). Added `degree20_three_support_rational_groebner.py`; all six corresponding normalized systems have exact lexicographic Groebner basis \(\{1\}\) over \(\mathbb Q\), and the script is included in CI.

The separate exact-rational Groebner timeout mentioned in earlier discussion is not identified in the committed artifacts. It does not create a gap in the current modular certificate, which has no failed triple; if that timeout concerns a different formulation, its triple and run log still need to be reconciled. Scope remains the exactly-three-nonleading-index subclass, not all degree-20 CA polynomials.

## Six-root degree-20 refinement from the p=17 centroid fibre (29 December 2026)

The exact p=2/p=5/p=19 joint-fibre census leaves 13 sorted six-root multiplicity profiles. The new [p=17 centroid-fibre argument](degree20_six_root_p17_centroid_sieve.md) shows that the five non-centroid root multiplicities must contain a nonempty subset summing to 2. It therefore excludes six of the 13 profiles and leaves seven:
[
(1,1,2,5,5,6), (1,2,2,4,5,6), (1,2,2,5,5,5),(1,2,3,3,5,6), (1,2,3,4,4,6), (1,2,3,4,5,5),(1,2,4,4,4,5).
]
The checker [degree20_six_root_p17_centroid_sieve.py](degree20_six_root_p17_centroid_sieve.py) performs the exact finite profile comparison and is included in the Casas–Alvero CI workflow. The profile arithmetic was independently rerun.

This remains a **necessary-condition sieve**, conditional on the p-adic integral-model transfer and the degree-20 maximum-root-multiplicity input (M\le6), which is currently cited as a December 2026 arXiv preprint and requires independent verification. It does not exclude the seven surviving profiles, prove the degree-20 case, or solve the unrestricted characteristic-zero conjecture.


## Case-C closure audit (29 December 2026)

The two previously outstanding case-C branches have now been independently closed:
- **d=e=0**, including the higher-valuation exceptional-shift subcase: [degree20_caseC_d0e0_audit.md](degree20_caseC_d0e0_audit.md), with exact checker [degree20_caseC_d0e0_audit.py](degree20_caseC_d0e0_audit.py). The first-scale centroid fibre is exactly zero plus (x,11x,x) for x in μ15. The raw quadratic value is 14x², but the simple-root Hensel correction contributes 8x², so the complete second-order obstruction is 3x². If all first-scale shifts vanish, the next-scale root equation gives immediate contradictions.
- **d,e both nonzero**: [degree20_caseC_both_nonzero_audit.md](degree20_caseC_both_nonzero_audit.md) supplies the full residue-field census. For d/e=1, the complete second-order exclusion is [degree20_caseC_r1_audit.py](degree20_caseC_r1_audit.py), which includes the simple-root Hensel corrections and repeated-root correction equations; the separate `degree20_caseC_both_nonzero_audit.py` is only a raw quadratic/fibre diagnostic for this branch. The degree-17 ratio branch is checked by [degree20_caseC_degree17_audit.py](degree20_caseC_degree17_audit.py): all four relevant witnesses have the same simple residue and hence the same actual lift, and the final quadratic obstruction 11d²+16d+11 is nonzero.
- The one-zero branches remain covered by [degree20_caseC_d0e1_audit.md](degree20_caseC_d0e1_audit.md) and [degree20_caseC_e0d1_audit.md](degree20_caseC_e0d1_audit.md).

Thus all four case-C branches are now excluded, conditional on the common case-C Newton-polygon/valuation reduction and the cited two-value certificate. This removes support (2,4,10,17,18,19) from the five-support-size-six residual list. Four other supports remain in the support-size-six audit, and the broader degree-20 multiplicity/valuation applicability chain remains open. Do not claim degree 20 or the unrestricted conjecture solved.


### Six-root degree-20 exact witness-system elimination — 29 December 2026

The p=17 centroid-fibre sieve leaves seven sorted six-root multiplicity profiles. The subsequent p=3 centroid-fibre sieve excludes six of these, leaving only \\((1,1,2,5,5,6)\\), conditional on the p=2,5,19,17 modular reductions and the characteristic-zero-to-p-adic transfer. See degree20_six_root_p3_centroid_sieve.md.

For the remaining profile, the verifier degree20_six_root_groebner_exclusion.py normalizes the centroid root to 0 and the other simple root to 1, eliminates the final root using the centroid relation, and tests the four necessary Hasse orders 18, 17, 16, and 15. There are 1296 witness assignments; swapping the two multiplicity-5 roots identifies them in 776 orbits. The verifier computes exact reduced Gröbner bases over \\(\\mathbb Q\\), using SymPy F5B, for all orbit representatives.

The first 34 sampled systems returned the unit ideal. A dedicated four-shard Actions matrix (194 systems per shard) performs the full calculation. **This earlier CI gate is superseded by the compact 24-system cross-prime Groebner certificate recorded below**, which independently excludes the profile at the exact characteristic-zero stage. The four-shard 776-orbit job remains a separate unrestricted witness-assignment audit and should not be reported as passed until all shards finish. The result is exact computer algebra, not yet a Lean formalization; the characteristic-zero/p-adic profile transfer and multiplicity-bound input remain separate proof obligations. See degree20_six_root_groebner_exclusion.md and degree20_six_root_crossprime_groebner_exclusion.md.

## 2026-12-29: p=3 centroid sieve reduces the six-root frontier from seven profiles to one

Starting from the seven profiles left by the p=17 centroid-fibre sieve, I added an independent p=3 block-partition audit:
- Lucas permits p=3 residue-block weights only in \(\{1,2,9,10,11,18,19,20\}\).
- The characteristic-3 root of \(F^{[19]}\) is unique because \(20\equiv2\pmod3\); it is the reduction of the characteristic-zero centroid.
- Exhausting all set partitions of the six labelled multiplicities and imposing the centroid linear relation shows that each of the six profiles other than \((1,1,2,5,5,6)\) forces block weights \((11,9)\), with centroid in the weight-11 block.
- The resulting reduction \(X^{11}(X-1)^9\) is not Hasse-CA: its order-11 Hasse derivative is nonzero at both roots (values 2 and 1 modulo 3).
- The remaining profile admits a centroid block of weight 2 and a block of weight 18; \(X^2(X-1)^{18}\) is Hasse-CA in characteristic 3 by the exact two-block digit criterion, so p=3 does not eliminate it.

Artifacts: degree20_six_root_p3_centroid_sieve.py and degree20_six_root_p3_centroid_sieve.md. The checker is added to the Casas–Alvero research workflow. This is a necessary-condition sieve only; it leaves one six-root multiplicity profile, and it still depends on the provisional degree-20 multiplicity cap M≤6 and the p-adic integral-model transfer. The next mathematical target is to attack the surviving profile (1,1,2,5,5,6) at another prime or with a higher-order local condition.

## 2026-12-29: cross-prime witness labels and the 40-set p=5/p=19 frontier

For the sole remaining six-root profile \((1,1,2,5,5,6)\), I added a cross-prime witness-label sieve. It uses the fixed p=2,5,19 block partitions and the two remaining p=3 and p=17 patterns. For each derivative order it computes the exact Hasse derivative in each residue field, records which original root labels can witness that order, and intersects those label sets across primes.

Only one p=3/p=17 pattern pair remains compatible:
- p=3: centroid and the other simple root form the weight-2 block; the other four roots form weight 18.
- p=17: centroid and the double root form the weight-3 block; the other four roots form weight 17.

The other three pattern pairs have an empty cross-prime witness-label intersection (at orders 18, or 10 and 18). In the surviving pair, order 18 is forced to be witnessed by the centroid root; orders 10 and 11 cannot be witnessed by the centroid. Thus \(18\in J\) and \(10,11\notin J\), and the p=5 witness residues at orders 16,17,18 are forced to zero.

I then specialized the degree-20 preprint's p=5 label equation and p=19 \(E_0(J)\) test to \(m=6,c_0=0\). Exact enumeration leaves:
- 2,368 valid p=5 labels (144 distinct zero masks);
- 53 p=19 sets satisfying the forced positions and \(E_0(J)=0\);
- 40 compatible centroid-witness sets \(J\), of which 22 contain 17.

Artifacts: degree20_six_root_crossprime_witness_sieve.py/.md and degree20_six_root_m6_p5_p19_label_census.py/.md. Both checkers are in the research workflow. The remaining 40-set frontier is not a proof of impossibility; the next target is the higher-order p=17 lift on these cases.

## 2026-12-29: compact cross-prime Groebner exclusion closes the last six-root profile

The 40-set p=5/p=19 label census above is now superseded as the active frontier. The cross-prime witness-label sieve forces the common-root labels at orders 18,17,16,15 to lie in \(\{C\},\{B,C\},\{A,B,C\},\{A,B,C,F\}\), respectively. I used only these 24 possible witness assignments in a separate exact characteristic-zero calculation.

The new verifier degree20_six_root_crossprime_groebner_exclusion.py:
- normalizes the centroid root to 0 and writes the two multiplicity-5 roots through their symmetric sum/product \((s,p)\);
- eliminates the multiplicity-6 root by the centroid equation;
- uses the forced order-18 witness at the centroid to eliminate \(p\);
- computes the exact Hasse evaluations for the remaining orders 17,16,15;
- checks all 24 witness assignments over \(\mathbb Q\).

For every assignment, the equations are homogeneous in \((a,b,s)\), and the grevlex initial ideal contains \(a^3,b^5,s^{10}\). Thus each system is zero-dimensional and its only affine solution is the origin, which makes all six roots coincide. This contradicts the six-distinct-root profile. The compact verifier is added to the main research CI.

**Conclusion:** the sole six-root profile \((1,1,2,5,5,6)\) is now excluded, conditional on the upstream profile classification, p-adic integral-model transfer, and multiplicity bound. The separate 776-orbit unrestricted witness-assignment Groebner job remains as an independent audit; do not report it as passed until its four shards complete.

This does **not** solve the degree-20 Casas–Alvero case or the unrestricted conjecture. The broader support-size/valuation frontier and the applicability proofs recorded above remain open. The p=5/p=19 40-set census remains a reproducible intermediate checkpoint, not the current bottleneck for the six-root profile.


## Frobenius descent of the marked zero-cover — 29 December 2026

Added [frobenius_zero_cover_descent.md](frobenius_zero_cover_descent.md). For every exact prime-power divisor \(q=p^a\parallel n\), the positive-depth \(q\)-mass cluster partition descends the entire original zero-cover at indices \(\ell q\) to a Hasse–Casas–Alvero configuration over the residue field of degree \(n/q\), with quotient deficiency at most \(\lfloor\delta/q\rfloor\). The reduction preserves marked witnesses blockwise. In particular, the original witness at index \(q\) is forced into a unique quotient centroid block; for index \(\ell q\), all possible quotient blocks lie among the roots of an explicit degree-at-most-\(\ell\) polynomial when \(\binom{n/q}{\ell}\not\equiv0\pmod p\).

The note also records the exact obstruction to the shortcut “prime-to-\(p\) quotient degree implies monomial”: \(X^3+X\) is a nonmonomial Hasse–CA polynomial over \(\mathbb F_2\), and \(X^{12}+X^4\) is a degree-12 Hasse–CA example whose deficiency is the largest prime power divisor \(4\). These are finite-characteristic examples, not characteristic-zero counterexamples. The new descent is a stronger cross-prime marked constraint, but the unrestricted characteristic-zero gap remains open; exact lift-level compatibility is still needed.


## Unbounded-root-count reduction (29 December 2026)

Added [unbounded_root_count_quotient_and_load_bounds.md](unbounded_root_count_quotient_and_load_bounds.md).

- **Prime-power quotient theorem:** for every \(q=p^a\parallel n\), a hypothetical characteristic-zero zero-cover descends, after algebraization and \(p\)-adic normalization, to a nonmonomial Hasse–CA polynomial of degree \(n/q\) in characteristic \(p\), with deficiency at most \(\lfloor\delta/q\rfloor\). The proof uses the marked high-order witness \(w_{q\ell}\), not only unmarked cluster masses.
- **First exceptional layer classified:** if \(q\le\delta<2q\), the quotient has deficiency one and hence is \(Y^{m-1}(Y-c)\); this forces \(m=n/q\equiv1\pmod p\). Thus \(\delta\ge2q\) whenever that congruence fails, and the exceptional residue of the original polynomial is \(X^{n-q}(X^q-c)\).
- **All-label witness loads:** the pairwise Pascal/Hermite inequality extends to any pair of distinct root labels (boundary labels have empty high-order witness sets): \(m_i+m_j+|K_i|+|K_j|\le n\). This yields the load estimates in the new note, including \((r-2)|K_*|\le(r-3)\delta\) for a maximum-multiplicity label.
- **Limit / redesign:** it is false that a nonmonomial characteristic-\(p\) Hasse–CA polynomial of degree prime to \(p\) must be monomial; \(X^3+X\) is an explicit degree-three example in characteristic two. Therefore the quotient theorem is a structural reduction, not a contradiction. The next target is the first nonzero \(p\)-adic lift of the non-\(q\)-multiple marked equations, especially in the exceptional \(n/q\equiv1\pmod p\) branch.
- The existing ModularSupport.lean supplies Lucas/expand-contract foundations, but the full quotient theorem, deficiency-one classification, and all-label Pascal extension are not yet Lean-formalized. No unrestricted proof is claimed.

The same note proves a useful low-deficiency sharpening: if \(\delta<2q\), the quotient has exactly two blocks of weights \((m-1,1)\), and its first Hasse equation forces \(m=n/q\equiv1\pmod p\). Thus \(n/q\not\equiv1\pmod p\) implies \(\delta\ge2q\). In the exceptional congruence class, the light block pulls back to an original labelled subset of total multiplicity \(q\) containing the index-\(q\) witness. This still does not eliminate the exceptional case.

## 2026-12-29 — exact derivative run-length lemma and coarse p-adic obstruction

Added [run_length_cluster_obstruction.md](run_length_cluster_obstruction.md).

For the reversed Hasse derivatives \(P_k=f^{[n-k]}\), the exact chain identity is \(P_{k+1}'=(n-k)P_k\). If one fixed root label witnesses every index in an interval \(u,\ldots,v\), then \((X-a_i)^{v-u+1}\mid P_v\). In particular, an initial run of length \(s\) must be the centroid label and forces \(P_s=\binom ns(X-c)^s\), hence vanishing of the first \(s\) centered coefficients/power sums. This is an unconditional characteristic-zero lemma.

The note also gives a sharp *coarse constraint model* with \(\delta=q=p^e\), where \(q\) is the largest prime-power divisor of \(n\): an abstract two-block residue profile of masses \((n-q,q)\), three convex-hull boundary labels, all high-order witness labels interior, a witness set meeting both residue blocks (hence the coarse full-diameter condition), and an allocation satisfying every all-label Pascal budget, but with maximum consecutive witness-label run equal to one. The residue-block profile is stipulated abstractly; no algebraic realization of the combined complex geometry and p-adic partition is claimed. This is not a CA polynomial or a counterexample to the conjecture. It shows that the p-adic block mass, diameter, boundary, and Pascal-count constraints alone cannot force a long run at one original label. The proposed run/pigeonhole bridge must therefore be redesigned to use the exact lift-level equations \(P_k(a_{i_k})=0\) for changing labels inside a cluster, for example via a divided-difference/Hensel invariant.

No unrestricted proof, degree-\(n\) exclusion, or characteristic-zero counterexample is claimed.


## Rank-independent Archimedean variance contraction (29 December 2026)

Added [archimedean_witness_variance.md](archimedean_witness_variance.md). Its central all-degree lemma is
\[
V(P')\le\frac{d-2}{d}V(P)
\]
for the squared variance of the roots of any monic complex degree-\(d\) polynomial. The proof identifies the derivative roots as eigenvalues of the compression of the diagonal root matrix to the orthogonal complement of the constant vector, then bounds their squared moduli by the Frobenius norm of that compression. Iteration gives
\[
V(f^{(n-k)})\le\frac{k(k-1)}{n(n-1)}V(f).
\]

**Audit correction — the original displayed radius is not justified.** The compression variance contraction
\[
V(f^{(n-k)})\le\frac{k(k-1)}{n(n-1)}V(f)
\]
and the root-diameter variance bound remain valid. But direct substitution gives an extra factor \(\sqrt n\) inside the square root compared with equation (5) of `archimedean_witness_variance.md`. The elementary consequence is
\[
|w_k-c|\le
\frac{\delta}{n}
\sqrt{\frac{n(\delta-1)}{n-1}
\left(1-\frac{\delta+1}{2n}\right)}
\,\operatorname{diam}_\infty(\mathrm{Roots}(f)).
\]
A stronger bound follows by using the zero-sum relation among the \(k\) roots of \(f^{(n-k)}\):
\[
\rho_{n,\delta}
=(\delta-1)\sqrt{\frac{\delta}{n(n-1)}
\left(1-\frac{\delta+1}{2n}\right)},\qquad
|w_k-c|\le\rho_{n,\delta}D_{\rm roots}.
\]
Thus the valid skeleton consequence from these variance estimates is
\[
\operatorname{diam}_\infty(W_\alpha)
\le \varepsilon^\#_{n,\delta}D_{\rm roots},\qquad
\varepsilon^\#_{n,\delta}
=\max\left\{\frac{\delta}{n}+\rho_{n,\delta},\,2\rho_{n,\delta}\right\}.
\]
This is a contraction in particular when \(\delta=o(n^{2/3})\), but it does **not** establish the claimed contraction for every \(\delta<n/2\). The exact rational stress test and standard-library checker are in [archimedean_variance_scale_audit_0546.md](archimedean_variance_scale_audit_0546.md) and [archimedean_variance_scale_audit_0546.py](archimedean_variance_scale_audit_0546.py). The stress test is not a CA counterexample; it shows the smaller radius does not follow from the stated variance inputs.

Conditional on the existing finite-place root/skeleton diameter equality, the corrected radius gives only
\[
h_{\rm diam}(\mathrm{Roots}(f))\ge-\log\varepsilon^\#_{n,\delta}
\]
when \(\varepsilon^\#_{n,\delta}<1\). This remains a **lower** bound on root-diameter height, not the upper bound needed for contradiction. The unrestricted gap remains open; neither the corrected variance estimate nor the p-adic lower bounds currently give a contradictory upper bound.

## 2026-12-29 — unbounded prime-to-p quotient deficiencies and the exact lift obstruction

Added [higher_frobenius_deficiency_lift_obstruction.md](higher_frobenius_deficiency_lift_obstruction.md).

For every prime \(p\), \(b\ge1\), and \(s=p^b\), the degree-\(m=1+(p+1)s\) polynomial
\[
H(X)=X^{m-s}(X-1)^s=X^m-X^{m-s}
\quad\text{over }\overline{\mathbb F}_p
\]
is a nontrivial Hasse--Casas--Alvero polynomial of deficiency exactly \(s\), although \(p\nmid m\). Thus the deficiency of the characteristic-\(p\) Frobenius quotient cannot be bounded by a fixed constant.

For every \(q=p^a\), the integer polynomial
\[
F_0(X)=X^{qm}-\binom{qm}{qs}X^{q(m-s)}
\]
reduces to \(H^q\) and its complete normalized Appell sequence has a residue root at every index \(1,\ldots,qs\). In characteristic zero it satisfies every CA common-root condition except the single one at complementary index \(qs\). The failure is the exact scalar mismatch \(1-\binom{qm}{qs}\ne0\), which vanishes modulo \(p\).

This is an exact family of hostile quotient/residue models and near-CA lifts, not a CA counterexample. It rules out both a bounded-quotient-deficiency shortcut and a contradiction using only the first residue plus the all-index Appell root-cover. A continuation must use simultaneous exact lift equations at multiple indices and retain the individual witness labels inside the clusters.

No unrestricted proof or upper bound \(\delta<q_{\max}\) is claimed.


## Deficiency-two Frobenius quotient classification

Added [prime_power_quotient_deficiency_two.md](prime_power_quotient_deficiency_two.md). For a prime-power quotient \(F\) of degree \(m=n/q\), \(p\nmid m\), whose deficiency is exactly two, write \(F=X^{m-2}(X^2+aX+b)\). The two final Hasse derivatives are \(mX+a\) and \(\binom m2X^2+(m-1)aX+b\). Their common-root conditions give, for odd \(p\),
\[
m\bmod p\in E_p=\{1,2,-1\}\cup\{x:x^2-2x-1=0\},
\]
where \(1\) is the already-classified deficiency-one branch; for \(p=2\), the deficiency-two branch forces \(m\equiv3\pmod4\). Hence, when \(p\) is odd and \(n/q\bmod p\notin E_p\), any characteristic-zero CA zero-cover must have \(\delta\ge3q\). In particular, all degrees \(n=3p^a\) with odd \(p\ne3\) are excluded by this argument, since \(3\notin E_p\). The note gives exact characteristic-\(p\) hostile models and explicitly does not claim that the exceptional quotients lift to characteristic zero or that the unrestricted conjecture is solved.

The quotient note also records two infinite degree exclusions: \(n=2p^a\) for every odd prime \(p\), and \(n=3p^a\) for every odd prime \(p\ne3\). In the first case the quotient would be a nonmonomial degree-two Hasse–CA polynomial in odd characteristic, impossible by the deficiency-one centroid equation; in the second, the deficiency-one/two classifications both force \(p=2\).


## Independent all-anchor, witness-capacity, and two-root quotient additions — 29 December 2026

The following independent notes and exact audits were added without modifying existing agent files:

- [all_anchor_witness_diameter.md](all_anchor_witness_diameter.md) sharpens the local witness-diameter argument to every root anchor. At every finite place, the descending Hasse recurrence gives the full root radius from the selected complete witness list, hence equality of root and witness diameters. It also gives an archimedean \(2n/\log(3/2)\) comparison, a product-formula diameter-height comparison, and equality of the root-difference and witness-difference fractional ideals. The note explicitly distinguishes this from the branch's earlier witness-diameter equality: the new part is the arbitrary-anchor coefficient bound and the archimedean/ideal consequences.
- [AllAnchorWitnessDiameter.lean](AllAnchorWitnessDiameter.lean) formalizes the abstract ultrametric coefficient recurrence and root-exclusion lemma. It contains no sorry or added axioms, but it is not yet connected in Lean to the polynomial Hasse-derivative hypotheses or to a concrete p-adic absolute value. Its Lean CI run was still pending at the latest check; do not report successful compilation until a completed workflow says so.
- [nonmax_root_witness_load_bound.md](nonmax_root_witness_load_bound.md) proves an independent sparse-Taylor/Vandermonde capacity inequality: for a chosen maximum root of multiplicity \(M\), any other root label \(b\) of multiplicity \(v\) can witness at most \(\delta-v\) of the \(\delta=n-M\) high derivatives. The later all-label pairwise Pascal inequality already on this branch is stronger, so this is an independent derivation, not a new replacement for that result.
- [boundary_max_witness_load_bound.md](boundary_max_witness_load_bound.md) and [boundary_max_witness_load_audit.py](boundary_max_witness_load_audit.py) record the boundary-maximum Pascal-minor version and an exact rational regression. The regression checks 1,793 square minors through \(\delta=8\), all positive, with minimum determinant 2. This is a finite audit of the indexing/minor construction; the paper proof is the all-degree Pascal-minor lemma.
- [two_root_hasse_ca_classification.md](two_root_hasse_ca_classification.md) classifies the two-root Hasse–CA quotient \(X^{N-s}(X-1)^s\) in characteristic \(p\): it is Hasse–CA exactly when the base-\(p\) digit supports of \(s\) and \(N-s\) are disjoint, equivalently each digit of \(N\) is assigned wholly to one multiplicity. It also determines which endpoint is forced for each marked quotient derivative and shows, when \(p\nmid N\), that both multiplicities are at least \(N\bmod p\). This is restricted to the two-root quotient stratum; it gives no classification for three or more quotient roots.
- [two_root_hasse_ca_audit.py](two_root_hasse_ca_audit.py) checks endpoint Hasse values, the digit criterion, forced marked endpoints, and the units-digit bound over 22,560 exact parameter triples. The hostile \(p=3,N=2,s=1\) example shows that “no carries” alone is not a sufficient criterion. [casas-alvero-independent-audits.yml](../../.github/workflows/casas-alvero-independent-audits.yml) runs this script and the Pascal-minor audit independently of the larger research workflow.

**Verification status:** three exact audit scripts are now recorded: 22,560 two-root quotient parameter triples; 1,793 positive Pascal minors through deficiency 8 (minimum determinant 2); and 162 odd-prime third-band parameter triples with 21,276 exact valuation/index checks. The arithmetic was independently evaluated with exact integer/rational operations. GitHub Actions run 52461640615 for the independent audits remained queued at the latest status check; no CI pass is claimed. The all-anchor Lean file contains no `sorry` or added axioms, but has not yet received a completed compiler run: run 52461699331 was cancelled, while formalization run 52462467745 remained queued. The generating-function sharpening of the archimedean factor is recorded in all_anchor_witness_diameter.md; the layered cluster scale audit was updated and still shows the p-adic lower bound below the resulting loss.

**Exact remaining obstacles:** (i) the witness-diameter height comparison has no contradictory upper bound; the existing layered p-adic lower bound remains below the archimedean loss audited in witness_diameter_height_scale_audit.md; (ii) per-root witness capacities and pairwise Pascal budgets still do not bound the number of distinct roots; (iii) the two-root digit classification does not control quotient polynomials with three or more distinct roots; and (iv) the q+2 marker-shadow model in prime_power_deficiency_q_plus_two_marker_shadow.md prevents a root-by-root extension of the q+1 valuation pinning. The strongest current root-count-independent necessary condition remains the other agent's coefficient-lift theorem \(\delta\ge2p^{v_p(n)}\), conditional on the p-adic cluster/Frobenius quotient setup recorded in its source note. No full unrestricted proof or characteristic-zero counterexample is claimed.


## Odd-prime cofactor-one third-band lift obstruction (29 December 2026)

Added [prime_power_third_band_cofactor_one_lift.md](prime_power_third_band_cofactor_one_lift.md).

For every exact odd-prime power \(q=p^{v_p(n)}\parallel n\), if the cofactor \(N=n/q\) satisfies \(N\equiv1\pmod p\), the combined Frobenius quotient and deficiency-two classification force the prime-to-\(p\) quotient to have deficiency one whenever \(\delta<3q\). Thus the original residue polynomial has exactly the two root classes \(0,1\), with weights \(n-q,q\), and the marked \(q\)-witness is a unit. Normalize that actual witness to \(1\).

The exact subtraction of \(f(1)=0\) and \(f^{[n-q]}(1)=0\) gives the coefficient identity (8) in the new note. With \(e=v_p(N-1)\), all terms in that identity have valuation at least \(e+1\) except the constant and the \(2q\)-coefficient. The binomial product identities force
\[
b_{2q}\equiv2\pmod p.
\]
But the marked witness \(w_{2q}\) reduces to \(0\) or \(1\), and its triangular Hasse recurrence, using \(\binom{2q}{q}\equiv2\pmod p\), forces \(b_{2q}\in\{0,1\}\pmod p\). Since \(p\) is odd this is a contradiction. Hence \(\delta\ge3q\) in the entire cofactor-one branch, with no dependence on the number of distinct roots.

Combining with the existing deficiency-two quotient classification, a hypothetical counterexample with \(2q\le\delta<3q\) can only have
\[
N\bmod p\in\{2,-1\}\cup\{x:x^2-2x-1=0\}
\]
for an odd prime-power divisor \(q\). The exceptional residues are not eliminated; the q+2 marker-shadow example remains an obstruction to rootwise valuation pinning. The new synthesis is not yet formalized in Lean, and the unrestricted conjecture remains open.

An independent exact regression for this all-degree third-band argument is now saved as [prime_power_third_band_lift_audit.py](prime_power_third_band_lift_audit.py) and included in the isolated workflow. It checks 162 parameter triples \((p,a,e,u)\) and 21,276 exact valuation/index inequalities, including the first and third coefficient bands and the odd-prime residue clash. The arithmetic was independently re-executed during this session. This finite audit validates the displayed binomial calculations over its test range; the all-degree theorem rests on the written valuation proof, not on extrapolation from the script.


## Lucas support for quotient root multiplicities

Added to unbounded_root_count_quotient_and_load_bounds.md and formalized the coefficient step in ModularSupport.lean as rootMultiplicity_choose_cast_ne_zero. Every root multiplicity \(\mu\) of a characteristic-\(p\) Hasse–Casas–Alvero polynomial of degree \(m\) satisfies \(\binom m\mu\not\equiv0\pmod p\). By Lucas, each base-\(p\) digit of \(\mu\) is at most the corresponding digit of \(m\). In particular the quotient deficiency \(d_F=m-M_F\) satisfies \(\binom m{d_F}\not\equiv0\pmod p\), so its subtraction from \(m\) is borrow-free in base \(p\). The new Lean lemma is a direct extension of the translated-root coefficient argument in ModularSupport.lean; workflow compilation is pending, not yet verified.


## Rank-independent Archimedean determinant contraction

Extended confluent_hermite_witness_matrix.md. Every nonzero term of the confluent Hermite determinant assigns at least \(MT+\sum_{i<h\in S'}m_im_h\ge2M+1\) units of Taylor order to rows from the maximum-multiplicity root and the actual distinct high-order witness roots, where \(T\) is their total multiplicity and \(S'\) is the nonmaximum witness-label set. Combining this matching exponent with the rank-independent derivative-variance estimate gives
\[
|\det\mathcal H|\le n!\rho^{2M+1}D^B,\qquad
\rho^2=\frac{\delta}{n}\left(1-\frac{\delta}{2n}\right)
\left(1+\frac{\delta^2}{n^2}\right)<1.
\]
This is a genuine all-\(r\) Archimedean determinant contraction. The product-formula combination with the current p-adic matching bounds still gives only a lower bound on root-diameter height; it does not close the global gap.

## Prime-power gap in quotient deficiencies

Extended unbounded_root_count_quotient_and_load_bounds.md. The new Lean theorem in ModularSupport.lean proves that every root multiplicity \(\mu\) of a characteristic-\(p\) Hasse–CA polynomial of degree \(m\) has \(\binom m\mu\ne0\pmod p\). Lucas then makes \(\mu\), and in particular the quotient deficiency \(d_F=m-M_F\), digitwise bounded by \(m\). If \(h=v_p(m-1)\ge1\), the quotient deficiency is therefore either exactly \(1\), or at least \(p^h\). Thus below \(\delta<qp^h\) the only surviving quotient is the exceptional two-root model \(X^{m-1}(X-c)\); its exact lift remains open. The Lean workflow for the new root-multiplicity lemma is pending and is not yet compiler-verified.


## Additional marked-witness lift work (29 December 2026)

The following supplementary arguments were added on this branch. They refine the prime-power lift analysis, but none closes the unrestricted conjecture.

- [prime_power_deficiency_three_cluster_obstruction.md](prime_power_deficiency_three_cluster_obstruction.md) records an independent p-adic proof that the endpoint \(\delta=q+1\) is impossible for every exact prime-power divisor \(q=p^{v_p(n)}\). It is subsumed by the existing stronger bound \(\delta\ge2q\) from critical_witness_coefficient_lift.md, so its role is an independently checkable one-extra-root lift argument.
- [prime_power_deficiency_q_plus_two_marker_shadow.md](prime_power_deficiency_q_plus_two_marker_shadow.md) records an exact rational two-extra-root model at \(n=30,q=5,\delta=7\). It has \(Y_1=Y_5=0\), the prescribed two p-adic cluster masses, and two excess roots of valuation \(1/2\), while their first two elementary symmetric coefficients both have valuation \(1\). It is not a Casas--Alvero example because \(Y_2\ne0\). It disproves the proposed rootwise extension of the one-extra-root valuation pinning.
- The same q+2 note gives an exact symmetric-coefficient expansion for a general excess-root multiset. It also proves a first-moment dichotomy: if the minimum excess-root valuation is greater than \(b/2\), with \(b=v_p(n/q-1)\), then the first elementary symmetric coefficient has valuation \(b\) and its leading residue is fixed by the marked q-witness. The low-depth branch at or below \(b/2\) remains open.
- [dyadic_5q_over_2_lift_audit.md](dyadic_5q_over_2_lift_audit.md) proves the unit-coefficient branch of the dyadic third-band problem: for \(q=2^a\), \(n=Lq\), \(L\equiv3\pmod4\), and \(2q\le\delta<5q/2\), the extra assumption that the normalized coefficient \(a_q\) is a unit leads to \(v_2(b_{2q})=1\) from the q-marker/root equation and \(v_2(b_{2q})\ge2\) from the actual 2q-witness and Newton polygon. The other coefficient branch is not covered. The companion exact-integer regression is saved as [dyadic_5q_over_2_lift_audit.py](dyadic_5q_over_2_lift_audit.py); its current run passes 120 parameter pairs and 10,980 valuation/index checks. This finite audit checks the written identities and does not replace the all-degree proof.
- [conditional_prime_power_gap_branches.md](conditional_prime_power_gap_branches.md) now labels that dyadic unit-coefficient case as proved and retains the complementary nonunit case as unresolved.

The branch also contains the separate odd-prime cofactor-one third-band theorem in [prime_power_third_band_cofactor_one_lift.md](prime_power_third_band_cofactor_one_lift.md), which excludes \(2q\le\delta<3q\) when \(p\) is odd and \(n/q\equiv1\pmod p\). Combined with the quotient deficiency-two classification, the only odd-prime cofactor residues that can remain below \(3q\) are \(2,-1\), and roots of \(x^2-2x-1\) modulo \(p\).

**Current global status:** the strongest general root-count-independent bound recorded here is still \(\delta\ge2p^{v_p(n)}\) for each exact prime-power divisor, with several stronger cofactor/branch-specific exclusions. The new symmetric-moment invariant does not control the low-depth multi-root cluster, and the dyadic result covers only one coefficient branch. There is still no upper bound on \(\delta\), no proof that \(\delta<q_{\max}\), no uniform-in-\(r\) tensor closure, and no proof of the unrestricted Casas--Alvero conjecture. The supplementary p-adic arguments are not formalized as Lean theorems, and no CI pass is claimed for them.


## Four-root minimum from sparse saturation and all-root Pascal loads

Added [four_root_minimum_via_saturation_and_pascal.md](four_root_minimum_via_saturation_and_pascal.md). Combining the sparse-Taylor/Vandermonde bound with the branch's equality-case rigidity (a root with exactly \(M+1\) nonzero Taylor coefficients must be the centroid) gives the strict capacity
\[
m_b+q_b\le\delta-1
\]
for every non-centroid root label \(b\) other than a chosen maximum-multiplicity root. The all-root pairwise Pascal inequality then rules out three distinct roots: if the maximum root is not the centroid, the other non-centroid label would need load plus multiplicity at least \(\delta\), contradicting strict capacity; if the maximum root is the centroid, summing the two pairwise inequalities forces its high-derivative load to be zero, contradicting the \(n-1\) derivative's unique centroid witness. Hence every nontrivial characteristic-zero CA polynomial has at least four distinct roots. This is an all-degree root-count lower bound, not an upper bound, and it does not address \(r\to\infty\).

## Odd-prime cofactor-residue-two third-band lift

The latest branch note [prime_power_third_band_residue_two_lift.md](prime_power_third_band_residue_two_lift.md) closes another all-degree branch of the third-band analysis. If \(q=p^{v_p(n)}\parallel n\), \(p\) is odd and \(n/q\equiv2\pmod p\), then \(\delta\ge3q\) for every \(p\ge5\). For \(p=3\), the same conclusion holds in the nonzero-linear quotient branch; the split-light-root branch \(c=0\) remains open. Together with the cofactor-one lift, for odd \(p\ge5\) a counterexample in \(2q\le\delta<3q\) can only have cofactor residue \(-1\) or a root of \(x^2-2x-1\) modulo \(p\).

The companion audit [prime_power_third_band_residue_two_lift_audit.py](prime_power_third_band_residue_two_lift_audit.py) was independently run with exact integer binomial coefficients and valuations: **114 parameter cases and 14,382 non-special coefficient valuation checks passed**. It is now included in casas-alvero-independent-audits.yml. This validates the tested arithmetic only; the all-degree proof is the written lift argument.

**Updated central obstruction:** these additional restrictions are still local in the cofactor residue and third-band range. The remaining odd-prime cases include cofactor residue \(-1\) and roots of \(x^2-2x-1\), the \(p=3\) split-light-root case, and higher deficiencies \(\delta\ge3q\); the dyadic nonunit branch also remains open. No argument controls the number of distinct roots in these cases. The all-degree four-root minimum does not bound that number from above, and the unrestricted conjecture remains unresolved.


## Higher Lucas markers in the exceptional deficiency-one quotient

Extended [critical_witness_lift_independent_audit.md](critical_witness_lift_independent_audit.md). If the Frobenius quotient is the exceptional \(S(X)=X^{N-1}(X-1)\), write \(N-1=p^s u\), \(p\nmid u\). For every \(r\) with \(\binom ur\not\equiv0\pmod p\),
\[
S^{[N-rp^s]}(X)\equiv\binom urX^{rp^s}\pmod p.
\]
Thus every original witness at index \(q r p^s\le\delta\) is forced into the heavy residue class. Its reduced jet index \(j_r=\delta-q r p^s\) is strictly below the remaining heavy-cluster \(Q\)-mass \(W=\delta-q\). Each such witness therefore gives either an exact zero coefficient at the anchored root or a cluster Pascal-tail cancellation at a nonzero heavy-cluster root. The number of candidate markers is controlled by Lucas digits of \(u\), but their actual witnesses need not be the same root. This is an all-index marked family, especially relevant to the dyadic case \(p=2,s=1\); for odd \(p\) its first index is at least \(3q\), so it does not affect the strict third band.

The attempted shortcut that the \(2q\)-witness must be heavy in every exceptional deficiency-one quotient is false. At the light root \(1\),
\[
S^{[N-\ell]}(1)=\binom{N-1}{\ell},
\]
which vanishes for \(1\le\ell<p^{v_p(N-1)}\); the heavy root \(0\) also witnesses these orders automatically. Hence the quotient often allows both residue roots, and no common-root conclusion follows. This limitation is explicitly recorded in the lift audit.

**Current third-band and global status:** for odd \(p\ge5\), both cofactor residues \(1\) and \(2\pmod p\) are now excluded throughout \(2q\le\delta<3q\); the remaining cofactor residues in that interval are \(-1\) and roots of \(x^2-2x-1\). For \(p=3\), the split-light-root \(N\equiv2\pmod3\) branch remains open; for \(p=2\), only one coefficient branch of \(2q\le\delta<5q/2\) has been excluded by the dyadic Newton-polygon audit. The main growing-\(r\) obstruction remains: there is no uniform upper bound on \(\delta\), no theorem closing the marked heavy-cluster tail cancellations, and no proof that some \(Y_k\ne0\) in every configuration. The newer Lean additions and p-adic lift syntheses remain unverified by a completed CI run.


## New all-degree third-band lift result (29 December 2026)

The new note [third-band cofactor-residue-two lift](prime_power_third_band_residue_two_lift.md) compares the exact root equation and the marked \(2q\)-Hasse equation at the same light-cluster witness. For \(q=p^a\parallel n\), \(N=n/q\equiv2\pmod p\), and \(2q\le\delta<3q\), the quotient-deficiency-two classification gives two marked-root patterns. The coefficient subtraction leaves only the \(i=q\) term modulo \(p^{e+1}\), \(e=v_p(N-2)\). Its leading residue is incompatible for every odd \(p\ge5\); for \(p=3\) it also excludes the nonzero-linear/double-light-root branch. Thus this entire cofactor-residue-two layer is raised to \(\delta\ge3q\) for odd \(p\ge5\), uniformly in the number of original distinct roots. The accompanying exact Python regression passes 114 parameter cases and 14,382 coefficient-valuation checks; it is an arithmetic regression, not the proof.

The appended first-digit audit is deliberately negative: in the remaining odd-prime quotient cases \(N\equiv-1\pmod p,\ c=0\), and \(N^2-2N-1\equiv0\pmod p,\ c\ne0\), the same reduced subtraction identity becomes \(0=0\) or an exact identity, respectively. Hence the first residue digit is exhausted there; further progress needs a higher \(p\)-adic digit or another marked derivative. The \(p=3,\ N\equiv2,\ c=0\) split-light branch also remains. See §6 of the linked note.

This is a stronger necessary deficiency bound in one third-band residue class, **not** a proof of the unrestricted conjecture. The unbounded-\(r\) obstruction and the range \(\delta\ge3q\) remain. The earlier prime_power_q_plus_two_moment_dichotomy.md is a redundant subcritical audit because \(q+2<2q\) for \(q\ge3\); it is not new progress.


## Latest obstruction audits: first nonzero word break and surviving p-adic residues

The newest branch commits add two useful diagnostics to the remaining general cases:

- [ghosh_hypothesis_L_augmented_root_audit_20261229.md](ghosh_hypothesis_L_augmented_root_audit_20261229.md) identifies \(Q_{i,\mathbf c}\) exactly as a Hasse derivative of \((1-c_iX)P(X)\). At \(\mathbf c=\mathbf1\), all conditions use one common appended root \(1\); at a general grid point, the appended roots \(c_i^{-1}\) vary independently. It also proves that zero-valued breaks permit a local word-entry merge, but the first actual change of selected centre necessarily has
  \[
  \Gamma_{n-s+1}(p)=-\binom ns(a-b)^s\ne0.
  \]
  Therefore the merge operation cannot cross the first change of centre. The one-break word theorem is all-degree, but arbitrary switching words are not reduced to it.
- [prime_power_third_band_residue_two_lift.md](prime_power_third_band_residue_two_lift.md) and [prime_power_third_band_residue_two_lift_audit.py](prime_power_third_band_residue_two_lift_audit.py) leave a precisely stated family of possible residues after the cofactor-one and cofactor-two lifts. The first-digit audit in [prime_power_third_band_residue_two_lift.md](prime_power_third_band_residue_two_lift.md) shows the mod-\(p\) equation is tautological in both remaining odd-prime branches: \(N\equiv-1\pmod p\) with split-light witness, and \(N^2-2N-1=0\pmod p\) with nonzero linear quotient. Those cases need a higher \(p\)-adic digit or a different derivative index; the first digit gives no further contradiction.

These do not close the root-count gap. In the p-adic route, exceptional residue classes and higher deficiency remain; in the word route, arbitrary multiple switches remain. Both are exact explanations of why the current reductions do not yet yield a uniform contradiction.


## Verification snapshot — 29 December 2026, 06:25 UTC

The isolated workflow [casas-alvero-all-anchor-lean.yml](../../.github/workflows/casas-alvero-all-anchor-lean.yml) now compiles only the AllAnchorWitnessDiameter.lean file, avoiding the unrelated large degree-20 matrix of jobs. Its GitHub Actions run **52464414575** is queued, not complete. The full Lean-certificate run **52464148022** is pending, the formalization suite **52464147968** is queued, and the independent exact-audit run **52463614985** is queued. Earlier branch runs were cancelled before the compiler/audit jobs completed. Therefore no successful CI result is claimed yet.

A source scan of AllAnchorWitnessDiameter.lean finds no sorry, admit, or declared axiom; it includes #print axioms commands for the four proved abstract lemmas. This is only a source inspection, not a compilation result. The file's abstract hypotheses and the remaining mathematical-to-Lean bridge are described above.


## Appell-level frontier for the exceptional quotient

Extended [critical_witness_lift_independent_audit.md](critical_witness_lift_independent_audit.md), §7. In the exceptional deficiency-one quotient \(S=X^{N-1}(X-1)\), write \(N=1+p^s u\), \(p\nmid u\). The integral normalized Appell polynomials \(P_k=\sum_{j\le k}\binom kjb_jX^{k-j}\) retain information even when \(\binom nk\) vanishes modulo \(p\). For every \(2\le\ell<p^s\), \(\binom N\ell=0\pmod p\), so \(b_{q\ell}\) is invisible in the first residue polynomial. The sequence \(\bar b_{qh}=(-1)^h\) makes the same light residue \(1\) a root of every \(P_{q\ell}\) in this entire lower range. Thus the apparent second-marker localization is not valid.

At the first index \(\ell=p^s\), Lucas instead gives \(\binom N{p^s}=u\ne0\), forcing \(\bar b_{qp^s}=0\). Also \(P_{qp^s}(1)=1\) and \(P_{qp^s}(0)=0\) in the residue field, so the witness must reduce to the heavy class \(0\). The same argument yields the full family \(q r p^s\) for \(\binom ur\ne0\), as detailed in §6. The actual witnesses can still be different original labels; a cluster-level interpolation inequality is needed to combine them.

This precisely explains the frontier between the already-proved \(\delta\ge2q\) and the unresolved higher range. It is a residue/Appell constraint, not a contradiction or a proof of the unrestricted conjecture.


The all-light Appell branch below the first heavy marker is now proved unique: if all \(q\ell\) witnesses for \(1\le\ell<p^s\) reduce to the light residue \(1\), the triangular identities \(P_{q\ell}(1)=0\) force \(\bar b_{q\ell}=(-1)^\ell\). At \(\ell=p^s\), coefficient comparison forces \(\bar b_{qp^s}=0\), so \(P_{qp^s}(1)=1\); the light branch must end and the witness is heavy. Added to §7 of critical_witness_lift_independent_audit.md. Higher p-adic digits and simultaneous interpolation across the resulting heavy-class witnesses remain unresolved.


## Unconditional boundary-root Laguerre reduction (new)

[laguerre_operator_boundary_reduction.md](laguerre_operator_boundary_reduction.md) gives an unconditional normalization at an arbitrary boundary root B of multiplicity m. It constructs a full marked sequence c_s in the open root half-plane for every derivative order m+s, including the initial repeated maximum-root block when the maximum root is interior. With g=f/z^m and h=f^(m), the exact identity is h=prod_{j=1}^m(zD+j)g, and the CA conditions become h^(s)(c_s)=0 with c_s a root of g for every s=0,...,n-m-1. The inverse beta-integral formula is recorded. This is a reduction, not a proof: the remaining all-degree multipoint interpolation nonvanishing statement is explicitly conjectural.

Exact three-node rank diagnostics for the associated generalized confluent-Vandermonde system are recorded in [d=3,4](laguerre_three_node_rank_d3_d4.py), [d=5](laguerre_three_node_rank_d5.py), [d=6](laguerre_three_node_rank_d6.py), and [d=7](laguerre_three_node_rank_d7.py). The d=6 and d=7 scripts reduce assignments by node-label symmetry and certify constant gcds of pairwise resultants. The exact two-node checks [two_interior_matrix_gcd_d9_d10.py](two_interior_matrix_gcd_d9_d10.py) additionally cover m=2, d=9,10, checking all 512 and 1024 assignments by univariate gcd. [two_interior_matrix_gcd_d11.py](two_interior_matrix_gcd_d11.py) covers m=2, d=11, all 2048 assignments. [two_interior_matrix_gcd_d12.py](two_interior_matrix_gcd_d12.py) covers d=12, all 4096 assignments. These checks are finite and do not establish the general interpolation lemma. No Lean formalization or unrestricted proof is claimed.


## Degree-20 M=5: exact p-adic exclusion of mask 16269 (29 December 2026)

The previously live p19 witness mask \(J=16269\) is excluded in [degree20_m5_J16269_p19_phase_exclusion_20261229.md](degree20_m5_J16269_p19_phase_exclusion_20261229.md), with a standard-library exact verifier [degree20_m5_J16269_p19_phase_exclusion_20261229.py](degree20_m5_J16269_p19_phase_exclusion_20261229.py). The key local fact is that, for this mask, \(b_5\equiv16\pmod {19}\); every nonzero root in the zero-residue cluster consequently has valuation \(1/14\) and normalized leading unit with 14th power \(3\). The exact \(E\)-expansion begins \(E_1=12x_6+3x_{11}\); its vanishing would force the ratio of two such root phases to be \(-4\), whose 14th power is \(17\ne1\). The quadratic and cubic initial forms then force \(x_{10}=x_9=0\), contradicting the exact constant \(E(0)=-76919220\).

This closes only the individual mask \(J=16269\), not the whole \(M=5\) case. The remaining \(M=5\) masks, including the \(b_5\equiv0\pmod {19}\) / higher-residue-order branches, remain open; no claim is made for \(M=4,3,2\) or degree 20 as a whole.


## Hostile audit correction: M=5, r=6, mask 467 phase coverage (29 December 2026)

The file degree20_m5_r6_mask467_complete_exclusion_20261229.md claims to cover both the nonzero-active and all-zero-active branches. A coverage audit found that the two accompanying scripts do not enumerate all allowed leading phases of the five inactive free witnesses \(7,14,15,16,17\).

For the nonzero-active phase \((\alpha_8,\alpha_{10},\alpha_{18})=(1,1,1)\), the first-order equation and outer coefficient give \(L=0,c_0=13\), and \(H_0(z)=z-6+5z^{14}\). The five inactive phases do not occur in either \(L\) or \(c_0\), and the recorded individual phase condition \(\alpha_iH_0(\alpha_i)=0\) allows any root of \(H_0\), not only zero. For example, taking \(\alpha_7\) to be a root of the cubic factor \(z^3+18z^2+8z+7\) gives an exact solution of the displayed leading-phase equations which is not among the nonzero-phase recurrence specialisations.

In the all-zero-active branch, \(H_0(z)=z(1-z^{13})\), so thirteen nonzero root phases are also available. The deeper-branch script enumerates only assignments \(y_i\in\{0,t\}\) and does not include those phases. The current Bézout certificates are valid for their specialised assignments, but they do not exclude the omitted mixed-phase branches. See degree20_m5_r6_mask467_phase_coverage_audit_20261229.md and its exact F19 audit script.

**Status correction:** keep \(J=467\) OPEN pending a complete mixed-phase enumeration with the \(p=17,p=5,p=2\) actual witness-root identities retained. The audit does not exhibit a characteristic-zero CA polynomial and is not a counterexample.


## Degree 20 M=5, r=6, mask 1555: nonzero-active phase excluded (29 December 2026)

The exact first and second homogeneous terms of the normalized \(E=f(1)/19\) recurrence have been recomputed for mask \(J=1555\). In the branch with a nonzero active outer phase, the first equation \(8\alpha_8+11\alpha_{18}=0\) forces \(\alpha_8=\alpha_{18}\ne0\); after taking \(q=y_8\), simple-root Hensel uniqueness gives \(y_8=y_{18}=q\). The outer phase polynomial is \(H_0(Z)=Z-6+5Z^{14}\), and the order-\(q^2\) coefficient of \(E\) reduces to
\[
Q(a,b,c)=9a^2+a+3b^2+13b+3c^2+13c+11,\qquad
a,b,c\in\{0\}\cup\{H_0=0\}.
\]
An exact computation in \(\mathbb F_{19^{15}}\) checks the full 15-element phase set and all 3375 triples; the product of all \(Q\)-values is the nonzero scalar \(8\). Thus this branch of \(J=1555\) is excluded by the valuation comparison \(v_{19}(q)=1/13\). The standalone verifier is [degree20_m5_r6_mask1555_nonzero_phase_E2_20261229.py](degree20_m5_r6_mask1555_nonzero_phase_E2_20261229.py), and the proof is [degree20_m5_r6_mask1555_nonzero_phase_E2_20261229.md](degree20_m5_r6_mask1555_nonzero_phase_E2_20261229.md).

**Precise gap:** the all-zero-active branch has \(H_0(Z)=Z(1-Z^{13})\), so zero outer phase may hide a deeper nonzero witness. This certificate does not cover that branch. The other four r=6 centroid-\(y_5\) masks, higher-\(r\) M=5 cases, M=4,3,2, and degree 20 as a whole remain open. No full-mask exclusion is claimed.


## 7. M5 centroid mask 10907: exact five/six-root stratum exclusion (2026-12-29)

New files:
- `degree20_m5_J10907_centroid_rootcount_exclusion_20261229.md`
- `degree20_m5_J10907_centroid_rootcount_exclusion_20261229.py`

For the still-open r=6, centroid-y5 mask J=10907, an exact characteristic-zero Groebner calculation uses only the centroid-witness equations at indices 18, 16, 14, 12 (and only 18, 16, 14 for the five-root case). It excludes every multiplicity profile with exactly five or exactly six distinct roots. The root-profile enumeration uses the simple-centroid input from `degree20-linear-coefficient-obstruction.md`; the new note gives its p-adic proof and the complete profile-by-profile certificate. The remaining J=10907 possibility has at least seven distinct roots. This does **not** close the mask: the seven-or-more-root strata, the other four centroid-y5 masks, the remaining r>=7 M5 masks, and M=2,3,4 remain open.


**Exact certificate handoff (29 December 2026):** The full nonzero-active branch of degree-20 M=5, r=6, J=467 is excluded in [degree20_m5_r6_mask467_nonzero_phase_E2_resultant_20261229.md](degree20_m5_r6_mask467_nonzero_phase_E2_resultant_20261229.md). The proof derives E0/E1/E2 from the exact b-recurrence and uses the degree-30 resultant plus a coefficientwise-verified F19 Bezout identity. The all-zero-active c0=0 branch remains the exact unresolved subcase for this mask. The all-special frontier remains five masks; this branch exclusion must not be counted as a full mask exclusion.


## Degree 20 M=5, r=6, mask 1555: conditional deeper-root branch exclusion (29 December 2026)

The new note [degree20_m5_r6_mask1555_deeper_branch_bezout_20261229.md](degree20_m5_r6_mask1555_deeper_branch_bezout_20261229.md) and standard-library generator/verifier [degree20_m5_r6_mask1555_deeper_branch_bezout_20261229.py](degree20_m5_r6_mask1555_deeper_branch_bezout_20261229.py) exclude the subbranch where all nine free derivative witnesses have zero outer phase. Hensel uniqueness for \(H_0(Z)=Z(1-Z^{13})\) gives one deeper nonzero root \(t\); every free witness in this subbranch is exactly \(0\) or \(t\). The empty assignment is ruled out by \(E=17\,665\,471\,255\ne0\). For each of the 511 nonempty subsets \(S\subseteq\{7,8,10,11,12,13,16,17,18\}\), exact recurrence gives \(E_S(t)\) and \(F_S(t)=f(t)/t^5\); the verifier generates and checks a degree-preserving modular Bézout identity \(U_S E_S+V_SF_S=1\). The selected primes are 7 (226 subsets), 11 (154), 13 (69), 23 (54), and 29 (8).

**Precise residual gap for mask 1555:** the mixed \(c_0=0\) branches in which at least one free witness has nonzero outer phase \(\zeta\) with \(\zeta^{13}=1\) are not covered. The separate nonzero-active note excludes its \(c_0=13\) branch. No whole-mask or degree-20 conclusion is claimed.
