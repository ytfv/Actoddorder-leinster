# Split inversion: a primitive-root obstruction from two-place length vectors

The split inversion squareclass does not admit the inert-prime integrality argument. Nevertheless an explicit broad Schottky criterion excludes all first primitive-root steps, even after arbitrary Nielsen moves.

## Two-place theorem

Suppose X,Y∈SL₂(Q), and at two primes p,q each of X^±1,Y^±1 has a leading rank-one residue matrix after multiplying by its positive valuation weight p^a or p^b (and respectively q^c or q^d). The inverse letters have the same weights. Suppose at each prime the four image directions are distinct and the kernel direction of each letter is the image direction of its inverse. This is a simple rank-one Schottky condition. Assume a,b,c,d are positive integers and ad-bc=±1.

For any nontrivial cyclically reduced word w, let N_X,N_Y count letters of the indicated generator, without regard to sign. Then

 -v_p tr(w)=a N_X+b N_Y,
 -v_q tr(w)=c N_X+d N_Y.

Indeed after scaling each letter, all consecutive rank-one residue matrices multiply nontrivially because adjacent inverse letters are excluded. The trace of the product of rank-one matrices is the product of the pairing coefficients, including the last-first coefficient, also nonzero because of cyclic reduction. Thus the scaled trace is a unit. This simultaneously proves freeness and NIU, since every nonidentity word has nonintegral trace at both places.

If w is primitive in the rank-two free group, its cyclic representative has all exponents of each generator of consistent sign, so N_X,N_Y are the absolute values of its abelianization coordinates. Those coordinates are relatively prime. This classical rank-two primitive-word theorem follows from Nielsen's classification (primitive conjugacy classes determined by their primitive abelianization vector) and the positive Euclidean representative; see Osborne–Zieschang, Primitives in the free group on two generators, Invent. Math. 63 (1981), 17–24, or the constructive treatment Gilman–Keen, https://arxiv.org/abs/0802.2731.

Suppose W∈SL₂(Q) and W^n=w for n≥2. The trace polynomial P_n is monic, so at any prime where tr(w) is nonintegral, the valuation is n·v(tr W). In particular n divides both displayed positive weights of w. But their gcd equals gcd(N_X,N_Y)=1 by unimodularity. Contradiction!

Thus no primitive member has any nontrivial rational SL₂ root. Any sequence of Nielsen changes in this free pair consists of primitive elements of the original group; hence no first root-enlargement step is possible. This excludes the entire associated root/Nielsen tower without requiring a fixed inverter, and therefore applies in particular to split-inverted pairs satisfying the criterion. For determinant D nonzero but not a unit, the same proof gives the weaker necessary condition n|D for any first primitive root step.

## Explicit split-inverted rational examples

Let p,q be any distinct primes at least five, a=1/(pq), d=1/(p q²), and

 X=[[a,a],[a-a^-1,a]],
 Y=[[d,d/2],[2(d-d^-1),d]].

Both have determinant one and are inverted by J=diag(1,-1). The two products differ by a nonzero scalar multiple of J (off-diagonal ratios differ), so the relevant inversion squareclass is exactly split.

At both primes, multiply X or X^-1 by the reciprocal valuation factor of a, obtaining mod p or q, up to nonzero scalar, [[1,±1],[±1,1]]. Their image/kernel directions are slopes ±1, interchanged for inverse letters. Likewise scaling Y and Y^-1 yields [[1,±1/2],[±2,1]], with directions ±2. These four slopes are distinct at p,q≥5. The valuation weights are (1,1) at p and (1,2) at q, determinant 1. Consequently the theorem applies.

This is a rational, split-inverted, free, NIU two-generator family admitting no primitive root enlargement under any Nielsen change. It does not give a universal exclusion of split chains: the determinant/Schottky hypotheses are additional, and other split pairs can admit root enlargements, as shown in the preceding note.
