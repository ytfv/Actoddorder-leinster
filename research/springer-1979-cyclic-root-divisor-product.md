# Divisor-product strengthening of the cyclic-root denominator obstruction
30 Dec 2026. Elementary finite arithmetic witness; not a proof that the witness exists.

Assume rational image H is a proper Springer candidate with a nonidentity unipotent, and normalize its primitive upper root intersection to U(Z), using the noncyclic-root theorem. For any g∈H with lower-left c=r/b≠0 in lowest terms, b>0, rational upper conjugation preserving U(Z) gives U(1), L(q) in H' with q=r²/b² (change signs by inversion if necessary).

**Stronger necessary condition.** If there is ANY divisor T>1 of b² with T≡±1 (mod r²), then H=S. In particular no such divisor may occur in a proper candidate.

Proof: use L(q)^(b²/T)=L(r²/T). Set R=r². If T≡−1 mod R, let m=(T+1)/R and n=Tm; if T≡1 mod R, let m=(T−1)/R and n=−Tm. These nonzero integers satisfy 1/m+1/n=R/T. With q'=R/T,

    L(q')^m U(−1) L(q')^n
      = [[1−nq',−1],[q'(m+n−mnq'),1−mq']]
      = ±[[T, ∓1],[0,T^−1]].

Hence H' contains an upper triangular element conjugating U(1) to U(T²). Its inverse conjugation produces U(1/T²), contradicting the primitive U(Z) hypothesis for a proper H. The noncyclic-root theorem then gives H=S. QED.

## Explicit prime-factor bound

For |r|>=2, set A_R=(Z/RZ)^×/{±1}, a finite group of order φ(R)/2 (R>=4). Write b² as a product of Ω(b²)=2Ω(b) primes, allowing repetitions. Every prime factor is a unit mod R since gcd(r,b)=1. If 2Ω(b) >= |A_R|, then among the partial products of the first |A_R| primes in A_R including the empty product, two coincide. Their quotient is a nonempty divisor T>1 of b² congruent to ±1 mod R. Thus in any proper candidate every nonintegral c=r/b has

    2Ω(b) < φ(r²)/2,   hence 4Ω(b) < φ(r²) <= r².

Here Ω counts prime factors with multiplicity. The sharper condition is no nonempty subproduct in the quotient; the displayed order bound is deliberately elementary and not a claim of optimality. For |r|=1 any b>1 immediately forces closure.

In particular if p^k divides b and 2k is at least the order of p mod r² up to sign, closure follows by choosing T a suitable power of p. More generally any sequence of nonintegral lower-left entries whose reduced numerator is bounded but whose Ω(b) is unbounded suffices. The same is true if one fixed prime occurs to unbounded depth with bounded numerator. Thus Lean's result that every fixed nonidentity trace difference has unbounded denominator depth at each prime would close the cyclic-root case if one could additionally bound the corresponding numerators along even one such sequence (in a primitive-root basis). For proper H, such numerators must escape at least on the order of √Ω(b), and satisfy a much stronger divisor-free residue constraint.

No such numerator bound has been proved. The result requires an existing nonidentity unipotent; forcing trace two remains open. It uses only elementary matrix arithmetic and the earlier classical noncyclic-root criterion, not Wang or the new Hao preprint.
