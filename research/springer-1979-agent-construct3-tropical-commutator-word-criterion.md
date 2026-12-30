# General word/commutator-width tropical arithmetic

This note concerns a finite rational generating tuple and arbitrary free-group words in it, allowing nonfree image. It gives a precise local combinatorial sufficient condition excluding a proposed bounded-width relation, and an exact limitation of finite leading-residue methods. It does not prove NIU or nonperfectness for arbitrary rational groups.

## Denominator content and local leading products

For g∈SL₂(Q), let q_g be the least positive integer clearing matrix-entry denominators, and M_g=q_g g. Then M_g has primitive integer entries: if their content c>1, c² divides det M_g=q_g², hence c|q_g, contradicting minimality. The inverse has the same q_g. For any product xy,

 M_x M_y = c(M_x M_y) M_(xy),
 q_(xy)=q_x q_y/c(M_x M_y),

where c denotes positive gcd of the entries (follows by dividing to primitive entries and comparing determinants). Thus denominator cancellation measures the content of the normalized integer product exactly.

At a prime p, equivalently normalize a letter with p^a where a=v_p(q_g)=max(0,-min v_p(g_ij)). The normalized local matrix has nonzero residue. For a>0 the residue has rank one (determinant valuation 2a); for a=0 it is invertible. Call these active/inactive letters at p. Write an active residue as vφ, with vector v and linear functional φ (image and kernel direction). Intervening inactive blocks act by invertible residue matrices R.

For a cyclically reduced word with at least one active letter, the trace of the product of normalized residues is the product of the pairings φ_i(R_i v_(i+1)) over the cyclic sequence of active letters (indices cyclic, R_i is the intervening inactive residue product). This is immediate by multiplying rank-one matrices and taking the trace at the last-first join. If every pairing is nonzero, then

 -v_p tr(w)= sum of a_p over all letter occurrences,

strictly positive. Hence w cannot be identity or finite-projective-order. The test also works if some active residue has zero trace; it checks only the actual interposed pairings, not every self-pairing.

The possible inactive interpositions and directions are finite at a fixed p, so this leading-product condition is recognized by a finite-state automaton: keep the preceding active kernel/image and the accumulated inactive residue matrix, plus the first active data for the cyclic join. This is an exact language test, not bounded word enumeration.

## Bounded commutator-width relation criterion

Suppose a proposed relation is

 g = Π_{j=1}^r [u_j,v_j].

Use the formal word g^-1Π commutators, substituting all these elements as letters from the finite tuple (identify coincident letters/inverses if desired), and cyclically reduce. It has length at most 4r+1, and its formal exponent of the target g is -1 if g is kept as an independent formal symbol. Consider a set T of primes at which all letters of the resulting word are active. If the evaluated relation holds, for every p∈T at least one cyclic adjacent pair of its normalized rank-one residues must have zero product; otherwise the trace has negative valuation, not trace 2.

For any ordered pair of letters (x,y), the collision primes where both active and their leading product vanishes are precisely the active primes dividing every entry of M_x M_y, equivalently its content. Thus T must be covered by the collision sets of at most 4r+1 cyclic ordered pairs. In particular a sufficient condition to exclude the relation is:

 |T| > B(4r+1), while every possible occurring ordered pair has at most B collision primes in T.

One can replace this maximum bound by the sum over actual cyclic pair collision counts. The version with inactive letters uses interposed residue-block pairings rather than adjacent pair contents, with the same necessity of at least one failed pairing at every prime with an active letter. These are exact arithmetic/combinatorial conditions for a finite commutator-width expression. They are not asserted for arbitrary Springer candidates, which may have uncontrolled supports and collisions.

## Limitation: any finite collection of internal failures can be combined into a bounded-width formal relation

Let the abstract free alphabet have rank at least two, and let J be a finite collection of primes. Suppose that at every p∈J there exists a nonempty reduced internal subword s_p whose normalized residue matrix product is zero at p. (It need not be the same subword at different places.) Then first-leading tests at these primes cannot exclude all formal relations asserting that a fixed generator b is a product of |J| commutators.

Proof: choose a distinct generator a. Pad each s_p with short reduced connectors to make a reduced word V_p beginning and ending in the positive letter a, and containing s_p internally. Explicitly take V_p=a c s_p d a, choosing c not inverse to a or the first letter of s_p, and d not inverse to the last letter of s_p or to a. With at least four signed letters these choices always exist. Then V_p has zero normalized product at p, and V_p^N is reduced and has normalized product divisible by p^N (the normalization of the product here means scale by the sum of weights of its individual letters, not by the actual smaller product denominator).

Define W_N=Π_{p∈J}[V_p^N,b]. This is freely reduced as written: each padded word starts/ends a, commutator joins use b or b^-1, and consecutive commutators meet b^-1,a. It starts a and ends b^-1. Thus W_N b^-1 is also cyclically reduced, and has abelianization vector exactly -[b]. It is the formal relation b=Π[V_p^N,b] of width |J|, independent of N. At every p∈J its normalized local product is divisible by p^N thanks to the internal V_p^N subword and integrality of all other normalized letters. In particular every first-leading test at those primes fails, and even every fixed finite truncation depth can be defeated by increasing N.

This does NOT say the evaluated word is identity, nor that its actual trace is integral: the predicted total tropical weight also grows with N. It shows that a finite package of leading-coefficient tests (even any fixed finite depth of losses) cannot, by itself, certify that the indicated generator has nonzero abelian class in all words if every tested place permits some internal cancellation. In a free Schottky example the displayed candidate relations are nonidentity despite these failures.

## Why internal failures arise in the difficult local regimes

If an active letter has integral trace, its normalized residue has trace zero and rank one, hence square zero. Its square is an immediate reduced bad subword. If a place has both an active letter h and an inactive letter g belonging to an infinite cyclic compact subgroup, take a nonzero exponent k with the residue of g^k equal to identity (finite residue group). Then h g^k h^-1 is a reduced internal bad subword (for distinct formal generators), since its scaled residue includes the product of the normalized h and h^-1, which is zero: the actual product hh^-1 has lost the positive sum of their valuation weights. This occurs in many overlapping-support or individually nondiscrete examples.

The all-word NIU split-support pair of springer-1979-agent-construct3-integral-commutator-power-obstruction.md is one example in which the normalized letter h has zero trace leading residue in the displayed rational basis at both 2 and 3, despite actual traces and denominators being different; internal h² witnesses both failures. More generally even if one changes local bases to put an infinite compact generator in standard integral form, the inactive-block mechanism remains available whenever another generator is active.

The desired general obstruction would have to control the FULL cancellation depth relative to growing tropical weights, or impose additional exact word identities. Mere first-order rank-one noncancellation, bounded commutator width, and finite support do not supply that control.
