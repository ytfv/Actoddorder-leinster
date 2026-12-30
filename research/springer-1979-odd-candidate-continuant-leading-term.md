# Exact leading continuants at 31 and 43 for mixed candidate words

Continue 23792fa9, with the same candidate matrices and cyclic word W. Fix p=31 or43. Use the normalized factors M_i=a^{-(1+ε_i)}P⁻¹(A D_{n_i}B^{ε_i})P. Call i bad iff ε_i=0 and 3|n_i. Assume there is at least one good factor and every bad n_i is nondivisible by p, so the order-one bad row evaluation computation applies. Let k=#bad. Decompose the cyclic bad indices into consecutive maximal runs, which are paths because a good factor exists.

**Theorem.** For a run with exponents n_i=3t_i (t_i integers), define its integer continuant recursively by K_0=1, K_1=t_1, K_j=t_j K_{j−1}−K_{j−2}. Then

    p^(−k) tr(∏M_i) ≡ (nonzero scalar in F_p) × ∏ K_run mod p.

In particular if all these continuants are nonzero modulo p then v_p(tr W)=−m−∑ε_i+k<0 and W is not unipotent. The isolated-bad case of 23792fa9 is the special case K_1=t_i.

## Proof

Write v=(1,1)^T and M_i=v r_i+R_i as in 23792fa9, so R_i is divisible by p² and each bad row evaluation r_i v has valuation1. For every unflipped factor one has the more precise exact formula

    M_i=v(6^{-n_i},−6^{n_i}) + a^{-2}6^{-n_i} E_{21}.

Put c=(6^6−1)/p, a p-unit. For bad i, 6^{2n_i}=(6^6)^{t_i}, hence

    (r_i v)/p ≡ −6^{-n_i} c t_i mod p.

Also a^{-2}/p² ≡ c² mod p because 6^6≡1. All good scalar r_i v are units.

Multilinearly expand the trace using rank-one or correction at each location. A correction at j removes at most two bad row scalars, indices j−1 and j, yet costs p². Thus every summand has valuation≥k. Equality is possible exactly when every correction removes two bad indices, with the removed pairs disjoint. Indeed if t corrections cover fewer than 2t distinct bad indices, the estimate 2t+(remaining bad count)>k applies. So every potential leading summand corresponds to a matching of adjacent bad pairs along their path runs, with correction at the second index of each selected pair. In these summands the remaining rank-one factors between corrections give exactly the untouched row evaluations. Corrections are isolated by the matching condition. The all-rank-one summand and the trace cyclic wrap-around obey the same formula.

For selected pair (i,j) of adjacent bad indices (j=i+1), the correction contribution replacing their two monomer values is

    r_i R_j v / p² ≡ −c² 6^{n_i−n_j} ≡ −(c 6^{−n_i})(c 6^{−n_j}) mod p,

since 6^{2n_i}=1 mod p. Factor the unit c6^{-n_i} from each bad index and factor every good row unit. An unmatched bad index has weight −t_i and a selected adjacent pair has weight −1. Summing over matchings on a length-ℓ path gives recurrence L_0=1,L_1=−t_1,L_j=−t_j L_{j−1}−L_{j−2}, hence L_j=(−1)^j K_j. The product over runs and all factored units give the formula. ∎

## Scope

A minimal-A witness has at least one good and one bad factor by 23792fa9. At each p=31,43 it must either contain some bad exponent divisible by p (where higher valuation weights intervene), or have a bad-run continuant divisible by p. Exact arithmetic, no general bound on the run lengths or exponent magnitudes. In a minimal word |t_i|≥2 for every bad run, hence the integer continuants themselves never vanish (successive absolute values strictly increase by induction), but they can be divisible by p; e.g. all t_i=2 gives K_j=j+1. Thus this is a precise reduced obstruction rather than an all-word certificate.
