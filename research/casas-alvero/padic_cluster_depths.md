# Ramification-independent p-adic clustering of CA roots

**Status:** New proof candidate independently reviewed by coordinator; further hostile audit pending. Root separation/height restriction, not an unrestricted solution.

Take a hypothetical characteristic-zero Casas–Alvero polynomial of degree \(n\), algebraize preserving all root/witness incidences, embed in a p-adic algebraic closure, and normalize all roots integral with maximal root radius 1. For any root \(\alpha\) (integral), translate to \(\alpha=0\). The translated coefficients have the form
\[
F(X+\alpha)=\sum_{j=0}^n \binom nj a_{n-j}X^j
\]
with each \(a_i\) integral: \(a_0=1\), and normalized Hasse evaluation at the chosen integral witness for degree \(i\) gives \(a_i=-\sum_{k<i}\binom ik a_k w_i^{i-k}\); for \(i=n\) it is zero since \(\alpha\) is a root. Therefore for the coefficient \(c_j\) of \(X^j\) its valuation is at least \(v_p\binom nj\). Write \(p^a\parallel n\). For \(0<j<n\),
\[
v_p\binom nj\ge a-v_p(j)
\]
by \(\binom nj=(n/j)\binom{n-1}{j-1}\).

Fix \(1\le b\le a\) and let \(t>0\) be a rational valuation radius such that
\[
t<\lambda_b:=\min_{1\le j<n,\ p^b\nmid j}\frac{a-v_p(j)}{n-j}.
\]
If the index set is empty there is no restriction. In the scaled polynomial \(F(\alpha+\pi X)\), \(v(\pi)=t\), the coefficient at index \(j\) not divisible by \(p^b\) has valuation \(v(c_j)+jt>nt\), while the monic highest coefficient has valuation \(nt\). Thus no forbidden index attains the minimum coefficient valuation. Normalize the scaled polynomial by a scalar of its minimum valuation. Its nonzero residue polynomial's degree, which counts exactly the original roots in the closed disk \(v(z-\alpha)\ge t\) including multiplicities, must be divisible by \(p^b\). This disk-count identity follows from multiplicativity of the Gauss norm and reduction of the individual linear factors: roots in the disk contribute linear factors and those outside contribute nonzero constants.

Consequently, for every \(t<\lambda_b\) the ultrametric partition into depth-\(t\) clusters consists entirely of blocks whose total degree-weight is divisible by \(p^b\). Finitely many root distances permit passage to the exact closed threshold \(t=\lambda_b\). In particular \(\lambda_b\ge(a-b+1)/n\); thus \(p^a\)-divisible clusters appear at depth at least \(1/n\), and \(p\)-divisible clusters at depth at least \(a/n\), with nested partitions. For \(b=a\), the coarse threshold improves to at least \(1/(n-p^{a-1})\): indices with \(v_p(j)=a-1\) have \(j\ge p^{a-1}\), while indices with smaller valuation have numerator at least 2 and hence ratio at least \(2/(n-1)\ge 1/(n-p^{a-1})\) (since \(p^a\le n\)).

The bound depends only on \(n,p\), not the ramification degree of the splitting field, and strengthens ordinary residue multiplicity partition restrictions. A possible use is a discriminant/projective-height inequality across primes; no archimedean upper bound sufficient for contradiction has yet been proved.
