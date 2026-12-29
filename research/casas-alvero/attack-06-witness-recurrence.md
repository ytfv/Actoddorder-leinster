# Arbitrary witness words: exact triangular reduction

Status: proved elementary reduction, not a solution or novelty claim.

Let f be monic of degree n over C. Choose a common root w_k for each Hasse derivative D^k f, 0 <= k < n. Translate w_{n-1} to zero. Write f(X)=sum_{j=0}^n a_j X^j, a_n=1. The derivative equations uniquely determine all coefficients by descending recursion:
a_k = -sum_{j=k+1}^n binom(j,k) a_j w_k^(j-k).
In particular a_{n-1}=0. Each a_k is an integer polynomial in the witness variables, homogeneous of degree n-k. The remaining conditions are f(w_k)=0 for every k. Conversely these equations imply the CA property, since the recurrence enforces every derivative equation.

For a fixed partition of derivative orders into witness classes, substitute one variable per class. Set the class of n-1 to zero. Any nontrivial solution has some other witness nonzero: otherwise the recurrence gives f=X^n. Scale that witness to one. Thus the full conjecture is equivalent to emptiness over C of finitely many explicitly defined affine varieties for each n, with no assumption of consecutive blocks or distinct witnesses.

## Sound modular certificate

For each normalized witness system let I be its ideal in Z[variables]. If an integer N != 0 belongs to I, the system has no complex solution. A certificate modulo p alone is NOT enough: e.g. p*x-1 has no solution mod p but has a rational solution. A sound sufficient criterion is instead homogeneous projective exclusion modulo p before normalizing: if the homogeneous equations have only the origin over the algebraic closure of F_p, then they have only the origin over C. Proof: a nonzero characteristic-zero solution can be chosen over a number field by the Nullstellensatz on a normalized chart. Extend a p-adic valuation to that field, scale by a coordinate of minimal valuation, and reduce. All coordinates are integral and one is a unit, contradicting projective exclusion.

This permits checking homogeneous ideals by saturation or explicit pure-power certificates modulo p. It also clarifies why a surviving modular branch cannot simply be discarded. The unresolved task is a uniform certificate or a structural argument across arbitrary degrees and witness partitions. No Lean compilation is claimed for this note.
