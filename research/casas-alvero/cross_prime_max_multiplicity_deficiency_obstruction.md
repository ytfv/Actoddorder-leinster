# Independent low-deficiency quotient classification and exact audit

**Status:** An independent root-position derivation and exact finite-field audit of the first two prime-power quotient shells, not a priority or strength claim over the current shared checkpoints. The first-shell two-cluster conclusion is also recorded in prime_power_deficiency_two_cluster_obstruction.md and is sharpened by critical_witness_coefficient_lift.md and prime_power_deficiency_three_cluster_obstruction.md. The second-shell exceptional residue set agrees with prime_power_quotient_deficiency_two.md, which gives the same classification in coefficient coordinates. The contribution here is an alternate derivation in explicit root coordinates, a reproducible 1,613-case exact audit, and its coupling to the separate Frobenius two-term modular family. All characteristic-zero implications remain conditional on the p-adic cluster theorem and algebraic integral-model transfer.

## Theorem

Let \(f\) be a nontrivial characteristic-zero Casas–Alvero polynomial of degree \(n\), with maximum root multiplicity \(M\) and deficiency
\[
\delta=n-M>0.
\]
For any prime power \(\ell^e\parallel n\), write \(L=\ell^e\) and \(N=n/L\). If
\[
\boxed{L\le\delta<2L,\qquad \ell\nmid(N-1),}
\tag{1}
\]
then no such \(f\) exists.

Consequently, combining the existing prime-power deficiency bound with this theorem, every hypothetical counterexample must satisfy, for each prime power \(L=\ell^e\parallel n\),
\[
\boxed{\delta\ge2L\quad\text{or}\quad
\bigl(L\le\delta<2L\ \text{and}\ \ell\mid(n/L-1)\bigr).}
\tag{2}
\]
This is a restriction on the *largest multiplicity deficiency*, not on the arrangement of the remaining multiplicities.

## Proof

Algebraize the finite system consisting of the distinct roots, their specified multiplicities, and one common-root witness for every derivative. Embed its number field into an algebraic closure of \(\mathbb Q_\ell\). Normalize by an affine change so all roots are integral and the maximum distance between two distinct root labels is a unit. Every derivative witness is an original root label, hence integral.

Apply the positive-depth cluster conclusion of padic_cluster_depths.md at exponent \(e\). Choose a positive depth below its threshold and not equal to any root-pair distance. It gives at least two residue clusters, each having total multiplicity divisible by \(L\). At least two occur because some root pair has unit distance.

Choose a root label \(a\) of multiplicity \(M\). Let \(s\) be the *total multiplicity* of all other root labels lying in the same residue cluster as \(a\). Then \(0\le s\le\delta\), and the cluster mass \(M+s\) is divisible by \(L\). Since \(L\mid n=M+\delta\),
\[
\delta-s\equiv0\pmod L.
\]
The integer \(\delta-s\) lies in \([0,\delta]\subset[0,2L)\), so it is either \(0\) or \(L\). The value zero would mean that every root label lies in the cluster of \(a\), contradicting the existence of at least two clusters. Thus \(\delta-s=L\).

The total multiplicity outside the cluster of \(a\) is therefore exactly \(L\). Each outside cluster is nonempty and has positive mass divisible by \(L\), so there is exactly one outside cluster. The reduction has exactly two distinct roots, with multiplicities \(n-L\) and \(L\). Translate and scale them to \(0\) and \(1\):
\[
G(X)=X^{n-L}(X-1)^L.
\tag{3}
\]
Since \(N=n/L\ge2\), we have \(n-L\ge L\). The residue characteristic is \(\ell\), and
\[
D^{[n-L]}G(0)=(-1)^L\ne0.
\]
At the other root,
\[
\begin{aligned}
D^{[n-L]}G(1)
&=[Y^{n-L}](1+Y)^{n-L}Y^L\\
&=\binom{n-L}{L}
=\binom{(N-1)L}{L}
\equiv N-1\pmod\ell.
\end{aligned}
\]
The last congruence is Lucas's theorem: \(L=\ell^e\) has a single base-\(\ell\) digit 1 at position \(e\). By (1), both endpoint evaluations are nonzero. The only roots of \(G\) are 0 and 1, so \(G\) and \(D^{[n-L]}G\) have no common root.

But the original characteristic-zero CA witness for derivative order \(n-L\) is an original root label. Its reduction must be one of these two residue roots, and its Hasse-derivative equation remains zero after reduction. This contradiction proves the theorem. \(\square\)

## Exact cross-prime instance

The characteristic-11 example in frobenius_two_term_residual_family.md is
\[
X^{21}+X^{13}=X^{13}(X^8+1),
\]
a Hasse–CA polynomial over \(\mathbb F_{11}\) with profile \((13,1^8)\). It does not lift to a characteristic-zero CA polynomial with the same profile.

For a putative characteristic-zero degree-21 polynomial with that profile, \(M=13\), \(\delta=8\). Take \(\ell=7\): \(L=7\), \(N=3\), so \(7\le8<14\) and \(7\nmid2\). The theorem forces the two-block reduction
\[
G=X^{14}(X-1)^7=X^{21}-X^{14}\in\mathbb F_7[X].
\]
Exact calculation gives
\[
D^{[14]}G=3X^7-1.
\]
At the only roots of \(G\), its values are \(-1\) and \(2\) in \(\mathbb F_7\). Hence the degree-21 modular Hasse–CA model in characteristic 11 cannot be the reduction pattern of a characteristic-zero CA polynomial with that multiplicity profile. The accompanying verifier confirms \(\gcd(G,D^{[14]}G)=1\) in \(\mathbb F_7[X]\).

## Resonance is genuine

When \(\ell\mid N-1\), the endpoint test vanishes at 1. This is not merely a weakness of the calculation. In characteristic \(\ell\),
\[
G=X^{n-L}-X^n
\]
up to sign, because \((X-1)^L=X^L-1\), and \(\binom nL\equiv N\equiv1\pmod\ell\). For \(1\le j<n-L\), \(D^{[j]}G\) vanishes at 0; for \(j=n-L\), it vanishes at 1; and for \(n-L<j<n\), it again vanishes at 0. Thus this two-block polynomial itself is Hasse–CA in the resonant case. Higher-order or cross-prime information is essential.

For example, the characteristic-17 model with \((p,u,v)=(17,13,4)\) has degree 30 and profile \((21,1^9)\), so \(M=21,\delta=9\). The prime power \(L=5\) lies in the window \(5\le9<10\), but \(N=6\) and \(5\mid N-1\). For \(L=3\) and \(L=2\), the window \(\delta<2L\) fails. This is a precise resonant frontier, not a counterexample.

## Remaining scope

The theorem narrows the deficiency of *every* hypothetical counterexample, regardless of how the nonmaximal multiplicities are distributed. It leaves cases where \(\delta\ge2L\) for each relevant prime power, or every prime power in the window is resonant. It also depends on the p-adic cluster-depth theorem and characteristic-zero integral-model transfer; these remain separate proof obligations to audit and formalize. It does not prove the unrestricted conjecture or provide a characteristic-zero counterexample.


## Second quotient shell: an exact obstruction up to deficiency \(3L\)

The marked Frobenius quotient theorem in frobenius_zero_cover_descent.md yields more when
\[
L\le\delta<3L.
\]
For \(q=L=\ell^e\), it gives a nontrivial Hasse–CA quotient \(H\) of degree \(N=n/L\), with positive deficiency
\[
1\le\widetilde\delta\le\left\lfloor\frac{\delta}{L}\right\rfloor\le2.
\]
Thus only three quotient multiplicity patterns can occur:
\[
(N-1,1),\qquad (N-2,2),\qquad (N-2,1,1),
\]
with the second pattern only when \(N\ge4\). This classification uses the maximum multiplicity of \(H\), not the location of the original maximum root.

The first pattern is Hasse–CA only if
\[
\ell\mid N-1.
\]
Indeed, after normalization \(H=X^{N-1}(X-1)\); its top nonautomatic Hasse derivative has values \(-1\) at 0 and \(N-1\) at 1.

For the two-root second pattern, normalize
\[
H=X^{N-2}(X-1)^2.
\]
The values of \(D^{[N-2]}H\) at \(0,1\) are \(1,\binom{N-2}{2}\), and those of \(D^{[N-1]}H\) are \(-2,N-2\). Hence, for odd \(\ell\), this is Hasse–CA exactly when \(\ell\mid N-2\). For \(\ell=2\), \(N\) is odd and the condition is \(N\equiv3\pmod4\).

For the three-root pattern, normalize
\[
H=X^{N-2}(X-1)(X-a),\qquad a\ne0,1.
\]
For odd \(\ell\), the values of the last two nonautomatic Hasse derivatives are
\[
\begin{array}{c|ccc}
 &0&1&a\\ \hline
D^{[N-1]}H&-(1+a)&N-1-a&(N-1)a-1\\[2pt]
D^{[N-2]}H&a&
\frac{N-2}{2}(N-1-2a)&
\frac{N-2}{2}a((N-1)a-2).
\end{array}
\]
Solving the two common-root requirements, with \(a\ne0,1\), gives the exact necessary and sufficient condition
\[
\ell\mid N-2
\quad\text{or}\quad
\ell\mid N+1
\quad\text{or}\quad
(N-1)^2\equiv2\pmod\ell.
\tag{4}
\]
For completeness: if the order-\(N-1\) derivative is witnessed at 0, then \(a=-1\), and the order-\(N-2\) condition is \(\ell\mid(N-2)(N+1)\). If it is witnessed at 1 or \(a\), then \(a=N-1\) or \(a=(N-1)^{-1}\); the other derivative condition reduces to \((N-1)^2=2\), unless \(a\) degenerates to 0 or 1, which is forbidden. Conversely, each congruence in (4) gives one of these choices of \(a\). Since every possible \(a\) is forced to be \(-1\), \(N-1\), or \((N-1)^{-1}\), passing to an algebraic residue-field extension creates no additional cases.

In characteristic 2, \(N\) is odd. At the three roots \(0,1,a\), the order-\(N-1\) derivative has values \(1+a,a,1\), all nonzero because \(a\ne0,1\). Thus the three-root pattern is impossible in characteristic 2.

Combining the three patterns, a hypothetical counterexample with \(2L\le\delta<3L\) must satisfy, for odd \(\ell\),
\[
\boxed{
\ell\mid N-1\ \text{or}\ 
\ell\mid N-2\ \text{or}\ 
\ell\mid N+1\ \text{or}\ 
(N-1)^2\equiv2\pmod\ell.
}
\tag{5}
\]
For \(\ell=2\), \(N\) is odd. If the quotient deficiency is 1, its pattern \((N-1,1)\) is automatically Hasse–CA. If the quotient deficiency is 2, the three-root pattern is impossible and the two-root pattern requires \(N\equiv3\pmod4\). Since the original \(\delta\ge2L\) does not force the quotient deficiency to be 2, the unconditional union gives no restriction beyond the already-known oddness of \(N\); the conditional deficiency-2 branch does retain the mod-4 constraint.

This is an exact extension of the first-shell obstruction: for \(L\le\delta<2L\), only quotient deficiency 1 is possible and the sharper condition \(\ell\mid N-1\) follows. For \(2L\le\delta<3L\), (5) is the remaining second-shell resonance sieve.

The quotient-pattern classification was also exhaustively checked in 1,613 prime/degree/profile instances by exact polynomial gcds for every admissible \(N<60\) at primes \(2,3,5,7,11,13,17,19,23,29,31\), scanning all \(a\in\mathbb F_\ell\setminus\{0,1\}\) in the three-root case. The check is reproducible with the appended audit in verify_cross_prime_two_term_family.py. This finite audit supplements, but does not replace, the symbolic classification above.
