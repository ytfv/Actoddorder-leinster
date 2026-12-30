# The second local combination at primes 5 and 7 for opposite orientations

Dec 30 2026. This complements the 31/43 six-leaf tree test for the fixed rational candidate s=6. No full faithfulness claimed.

Let Λ=<A,d | A²=(Ad³)^3=1> abstractly. The original Γ has the alternative exact amalgam
  Γ = Λ *_{<d>} D∞,
  D∞=<d,B|B²=1,BdB=d^-1>.
This follows by presentations; <d> embeds in Λ since the rational diagonal d has infinite order. Its index-two subgroup (kernel of reflection parity) is two copies of Λ amalgamated over common <d>.

Fix p=5 or7. As before U=[[1,0],[a,1]], A=U J U^-1, with v_p(a)=-1; w+=U v0 distance2 from standard vertex v0, w−=B w+ distance4 from w+. This time
   U^-1 d U = [[1/6,0],[36/1333,6]].
All entries are p-integral and d fixes w+. Since B normalizes d it fixes w− as well. Thus Λ fixes w+ and BΛB^-1 fixes w−; d fixes the entire segment between them. In U coordinates at w+, inward direction toward w− is e2 (same midpoint calculation as before).
Projectively modulo BOTH primes, U^-1 d U reduces to V(2)=[[1,0],[2,1]]: at5, 6=1 and 36/1333=1/3=2; at7, 6=−1 and 36/1333=1/3=5, multiply by −1 to get2. A reduces to J. Thus for any Λ nonedge syllable, choose expression with minimal A-count, strip exterior d-powers, and write
    A d^{n1} A ... d^{nk} A.
All n_i nonzero (indeed ±3 also removable, but not needed here). Its upper-right residue entry is a sign times K(2n1,...,2nk). Define it p-good when this integer continuant is nonzero mod p, equivalently moves inward edge. The integer continuant itself is nonzero because each |2n_i|≥2, so absolute values increase by recurrence. A single-A syllable is good at both primes. This criterion is unchanged by the stripped exterior powers.

A cyclic mixed word in Λ*_<d>D has every D-factor outside <d>, so it swaps the two leaves. If all its Λ factors are p-good at one common p, the translated consecutive segments between w+ and w− form a bi-infinite invariant geodesic; length is 4 times number of Λ factors. Precisely the same proof as in six-copy local-tree-combination.md applies (each junction inward edge is moved). Thus it is nonidentity / not parabolic.

For an actual mixed relation, its nonempty closed path needs at least TWO bad Λ-factor junctions at each of p=5 and7. In particular product over all Λ syllables of |K(2n1,...,2nk)| is divisible by 35². If precisely two bad at either prime, the cyclic arcs between them must have EQUAL numbers of segments, because each has length4 and all intervening junctions are good. This is an additional parity/position constraint for opposite-orientation interactions; it does not apply to relations lying entirely in Λ. All single-A orientation changes are harmless at these primes unless coupled to a bad high-complexity Λ syllable. In particular an arbitrary cyclic mixed word in which every Λ syllable contains one A is faithful.

The 31/43 test divides the same word into finer six-copy syllables while this 5/7 test groups all same-orientation interactions, so neither set of continuants replaces the other. They are simultaneous necessary conditions on any extra relation that genuinely mixes Λ and B. Mixed words with multiple bad continuants can still evade both. No assertion of all-word rational specialization faithfulness or original Springer U.
