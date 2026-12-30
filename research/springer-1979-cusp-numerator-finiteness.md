# Cusp numerator finiteness (2026-12-30)

Assume the rational degree-two image H is a proper candidate, satisfying the earlier no-finite-quotient and local density reductions. Conditional only on the existence of one nonidentity unipotent, conjugate rationally so H ∩ U(Q)=U(Z), by the established noncyclic-root criterion.

## Lemma
For each R>0 there is D_R<infinity such that every g∈H having minimal common denominator D(g), and integer numerator matrix D(g)g=[[A,B],[C,E]] with 0<|C|≤R, satisfies D(g)≤D_R.

Proof: the rational point stabilizer H_infty has matrices [[lambda,x],[0,lambda^-1]]. Since conjugating U(Z) by a stabilizer element preserves U(Z) exactly, lambda² Z=Z, hence lambda=±1. When lambda=1 the parameter is integral. When lambda=-1 its square is U(-2x), hence x∈(1/2)Z. Thus H_infty ⊂ ±U((1/2)Z).

The cusp g∞=A/C has only finitely many possible residues modulo integer translations when |C|≤R. Choose one representative g_j∈H for each occurring residue. For any g in the same residue class we have g∞=U(k)g_j∞ for some k∈Z. Consequently g=U(k)g_j h with h∈H_infty. Left multiplication by the integer unimodular U(k) preserves minimal common denominators; right multiplication by h introduces at most a factor 2. Therefore D(g)≤2 max_j D(g_j). (If -I∈H, h actually belongs to ±U(Z), giving the factor 1.)

This proves the lemma. It also proves that there are finitely many double cosets U(Z) g H_infty with 0<|C|≤R (for representatives with the bound).

## Precise consequence
To force H=S after finding a nonidentity unipotent it now suffices to exhibit matrices g_n with unbounded common denominators D(g_n) but uniformly bounded **common-denominator lower-left numerators** 0<|D(g_n)(g_n)_{21}|≤R.

In the special case that g_n has only p-power denominators and its lower-left entry has maximal denominator among all entries, the bounded numerator is simply the reduced numerator of that entry. Unlike the earlier divisor-product congruence criterion this finiteness statement works with arbitrary denominator primes, including one large prime at a time. It does not require Ω(D)→∞. It does not apply to a bounded *reduced* numerator alone where other entries have larger denominators.

No existence claim: local density and additive trace-span saturation do not supply this bounded-numerator sequence, and the argument still assumes existence of a nonidentity unipotent. No solution of 19.79 is claimed.
