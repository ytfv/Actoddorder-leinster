# All-layer long-gap trace obstruction for the odd candidate

Use the explicit candidate and notation of `springer-1979-bounded-A-exponential-cluster-decision.md`: (a=216/46655=6^3/(6^6-1)), (b=1+a^2), (D_n=\operatorname{diag}(6^{-n},6^n)), (A=(a,-1;b,-a)), and (B=(0,1;-1,0)). These are determinant-one lifts. A projective nonidentity unipotent of minimal A-count has a cyclic expression
[
 W=\prod_{i=1}^m A D_{n_i} B^{\epsilon_i},\quad n_i\in\mathbb Z,\quad \epsilon_i\in\{0,1\},
]
and trace ±2 in this lift. Prior exact calculations exclude m≤2; assume m≥3 for the cycle arguments below.

## 1. Every all-long-gap layer is unipotent-free

If every (|n_i|\ge4), then W has nonintegral trace at BOTH 2 and 3, for every m and every sign pattern (epsilon_i). Proof: expand the trace as a cyclic sum over matrix column states (j_i\in\{1,2\}), with (j_0=j_m). Write (s_i=\sigma_{\epsilon_i}(j_i)), where (sigma_0) is identity and (sigma_1) swaps 1,2 (the unique nonzero row of column (j_i) of (B^{\epsilon_i})). For p=2 or3 the term has valuation
[
 \sum_{i=1}^m ((-1)^{s_i}n_i+3\,\mathbf1_{j_{i-1}=s_i}).
]
Indeed diagonal entries of A have valuation 3, offdiagonal entries valuation 0, and the signs from B do not affect valuation. Select the preferred state vector (j^*) by choosing (s_i^*) that minimizes ((-1)^{s_i}n_i), independently of i. Its valuation is
[
 V_*=-\sum_i |n_i|+3k,\quad k=\#\{i:j_{i-1}^*=s_i^*\}\le m.
]
Any other term differing in t states loses at least 8t in diagonal-exponent cost. Each changed state may change at most two neighboring diagonal penalties, saving at most 6t. Its valuation is therefore strictly greater than (V_*). The minimum is unique and (V_*\le -m<0). Thus (v_2(\operatorname{tr}W)=v_3(\operatorname{tr}W)=V_*). This is an all-word theorem for arbitrarily many A factors with large gaps, not a total length bound.

Separately, every word with all (epsilon_i=1) has strictly positive real entries, because (A D_n B=(6^n,a6^{-n};a6^n,b6^{-n})). Its determinant is one and trace strictly greater than two.

## 2. Exact tied-minimum classification when all gaps are at least three

Assume (|n_i|\ge3). The preferred term still minimizes valuation. Let (J) be the set of states flipped from the preferred vector. The valuation change is the sum (sum_{i\in J}2|n_i|) and changes of diagonal penalties. A penalty changes exactly when precisely one of its incident states changes; if both change, equality is preserved. Therefore equality of valuation occurs precisely when:

* (J) contains only indices of (|n_i|=3);
* (J) is independent in the cycle (otherwise its boundary has fewer than (2|J|) edges, hence loses less than the needed (6|J|) in penalties);
* both adjacent original diagonal penalties at each (i\in J) are present.

Call indices meeting the first and third conditions eligible. The minimum terms are exactly independent subsets of the eligible subgraph of the cycle.

For a minimal-A unipotent word, any (i) with (|n_i|=3) must have (epsilon_i=1). Otherwise the known relation ((A D_{\pm3})^3=1) projectively rewrites (A D_{\pm3} A=D_{\mp3} A D_{\mp3}), reducing the A-count (cyclic rotation if needed). This excludes threshold gaps of the other sign in a minimal witness. Also some (epsilon_i=0) necessarily occurs, otherwise positivity excludes U; this index must have (|n_i|>3). Hence the eligible subgraph is a disjoint union of paths, and (V_*<0).

At each p=2,3 strip the p-power valuation from every minimum term. The diagonal normalized unit of A is (a/6^3=(6^6-1)^{-1}\equiv-1\pmod p); the other diagonal is +1; the offdiagonal units are -1, +1. More uniformly, after factoring the indicated powers of 6, normalized A signs are - in row one and + in row two, independently of column. The normalized signs of (B) are + in row one and - in row two. Flipping an eligible state changes the next A row sign AND the B sign at this state (since (epsilon_i=1)), so the sign ratios multiply to +1. All minimum terms have identical normalized coefficient modulo p after factoring the common rational power (6^{V_*}); this factoring is valid simultaneously at 2 and3. Thus the leading coefficient is a unit times the number of independent sets of eligible indices.

If the eligible paths have lengths (ell_1,\dots,\ell_t), that count is (prod_j F_{\ell_j+2}), where (F_0=0,F_1=1) (independent sets satisfy the Fibonacci recurrence). The empty product is one. A trace of valuation at least zero at p demands cancellation of the leading coefficient, so a minimal-A unipotent with every (|n_i|\ge3) requires BOTH:

* at least one eligible path of length (ell_j\equiv1\pmod3) (the Fibonacci number is even);
* at least one eligible path of length (ell_j\equiv2\pmod4) (the Fibonacci number is divisible by 3).

These elementary periodicity conditions follow by recurrence mod2 and mod3. Along every such path the signs of the exponents alternate, because consecutive preferred diagonal penalties and (epsilon_i=1) force (s_{i+1}^*=\sigma_1(s_i^*)).

Consequently every minimal witness must have either a short dihedral gap (|n_i|\le2), or alternating threshold-gap B-runs satisfying both distinct congruence constraints above. Arbitrarily many A factors remain possible with short gaps or both kinds of tied runs; cancellation at higher valuation orders is not controlled. No unrestricted NIU certificate or membership proof follows.

## 3. Second-adic-order refinement

All term valuations differ by even integers: flipping a subset changes the exponent contribution by an even integer, and changes the diagonal penalty on the boundary edges of that subset. The number of such edges in a cycle is even; the signed change of the number of diagonal penalties is therefore even. Thus nonminimum terms have valuation at least V_*+2, at BOTH primes. The normalized A units used above are actually congruent to their indicated signs modulo 4 and modulo 9, since 6^6 is divisible by both. Hence if I=∏ F_(ℓ_j+2) is the number of minimum terms, then

    6^(-V_*) tr(W) ≡ ±I mod 4 and mod 9

with the same sign determined by the preferred term. Since V_*<0 and tr(W)=±2 would force the left side to be divisible by 4, every minimal unipotent in this sector must have 4|I. If V_*≤−2 it must also have 9|I. These strengthen the previous path-length criteria without claiming a valuation bound at every order. For example the combination of just one path of length 1 and one path of length 2, all other paths coprime to 6 in their independent-set counts, yields I with v₂=1 and is impossible regardless of exponent sizes.
