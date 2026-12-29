# Cross-prime strengthening for semiprime degrees

A direct consequence of the December 2026 preprint's Theorem A (https://hexagonmath.org/pdf/2612.04894v1). No novelty claim.

Let n=pq with primes 5≤p<q. Then any nontrivial CA counterexample must have δ=n−M≥max(2q,3p).
Baseline δ≥2q gives result when q≥3p/2. Otherwise set r=q−p (positive even <p/2). Assume δ<3p, hence also δ<3q.
At p, contracted degree q has residue r. If r=2, Theorem A already gives δ≥3p. For r≥3, the table forces p|(r+1)(r²−2r−1), with r+1<p, so p|r²−2r−1.
At q, contracted degree p has residue p≥5. The same table forces q|(p+1)(p²−2p−1), with p+1<q, hence q|r²+2r−1.
Write r²−2r−1=A p, r²+2r−1=B q. Subtract: (4−B)r=(B−A)p. Since 0<r<p, p|(4−B). But 0<B<(p²/4+p)/p=p/4+1, so |4−B|<p. Thus B=4 and A=4. Since r even, r²−2r−1≡3 mod4, contradicting r²−2r−1=4p. Therefore δ≥3p. This does not exclude arbitrary lower multiplicity.
