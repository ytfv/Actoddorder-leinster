# Projective determinant dispersion in short orbit cylinders

Status: explicit geometric obstruction to building the relative collision's determinant-spread witnesses out of deep separated symbolic cylinders, even when external shear powers are unbounded. It does not prove the missing sublog implication.

Use a fixed finitely generated F with no nonidentity unipotent, as in the short-alternation note. Let M bound the rational heights of all F factors under consideration. For a word-length bound L=o(log n), we have \(M\le(2K)^L=n^{o(1)}\), so assume n large enough that M≪n. For distinct short-block factors, their relative quotients have height≤2M²=o(n) as well.

## 1. Quantitative cone contractions for symbolic blocks

In the shifted basis \(V(-n)\), the starting vector is e₁ and the external shear is U(k). The short F factor is
\[
g_f=V(-n)fV(n)=
D^{-1}\begin{pmatrix}
a+nb&b\\ c+n(d-a)-n^2b&d-nb
\end{pmatrix}.
\]
For slope t∈I=[−3/2,3], let P=A+Bt and Q=C+Et in the notation of the main note. If b≠0 then, for M≤n/8 and large n,
\[
|DQ|\ge(n^2-3n)|b|-(2n+4)M\ge \tfrac12 n^2|b|,
\]
and \(|P/Q|\le 2(M+(n+3)|b|)/(n^2|b|)\le1/4\).
If b=0 then d≠a by NIU and nonscalarity; \(|DQ|\ge n|d-a|-4M\ge n/2\), and \(|P/Q|\le M/(n-4M)\le1/4\). In both cases \(|Q|\ge n/(2M)\).

The slope map of a block is
\[
\Phi_{k,f}(t)=\frac1{k+P/Q}.
\]
Using determinant one, \((P/Q)'=-1/Q^2\), hence
\[
|\Phi_{k,f}'(t)|\le \frac{\lambda}{k^2},\qquad
\lambda=8(M/n)^2,
\]
because \(|k+P/Q|\ge3|k|/4\). The image lies in I and λ→0 in the sublog regime. This contraction estimate is uniform over all nonzero integer k, regardless of their sizes.

## 2. Cross-ratio dispersion from two different first shear exponents

Consider four block words A,B,C,D, evaluated on e₁; denote their resulting shifted slopes by t_A,t_B,t_C,t_D (finite by the cone bound), and actual rational projective vectors by y_A,y_B,y_C,y_D. Suppose A,B share p≥1 initial blocks (the leftmost blocks in the composition), and C,D share q≥1 initial blocks. Suppose the first shear exponent k of the first pair differs from the first exponent l of the second pair.

The common prefixes contract the two pair gaps:
\[
|t_A-t_B|\le |I|\lambda^p/k^2,\qquad
|t_C-t_D|\le |I|\lambda^q/l^2.
\]
On the other hand any slopes from two first blocks with distinct k,l have form \(1/(k+\epsilon)\) and \(1/(l+\delta)\) with \(|\epsilon|,|\delta|\le1/4\). Hence their difference has absolute value at least
\[
\frac{8|k-l|}{25|kl|}.
\]
This applies to the two cross gaps A,C and B,D. Thus
\[
\left|\frac{\det(y_A,y_B)\det(y_C,y_D)}
{\det(y_A,y_C)\det(y_B,y_D)}\right|
=
\left|\frac{(t_A-t_B)(t_C-t_D)}
{(t_A-t_C)(t_B-t_D)}\right|
\le C_0\lambda^{p+q}.
\]
The cross ratio is independent of arbitrary nonzero rescalings of the evaluated vectors. If no projective collision occurs and all nonzero absolute determinants in the family, after any rescalings, range in [a,B], it is at least \((a/B)^2\). Consequently
\[
\boxed{\ B/a\ \ge\ c_0\lambda^{-(p+q)/2}.\ }
\]
The bound is independent of the magnitudes of k,l: their factors cancel in the cross ratio.

For example take full binary cylinders of depth r≥2 using exponents ±1 and any fixed short nontrivial F choices. Choose two words sharing a length-(r−1) prefix in the positive branch, and two in the negative branch; they differ at their last exponent. The cone maps are injective and the opposite-sign branches are disjoint. Here m=2^r but
\[
B/a\ge c_0\lambda^{-(r-1)}
=c_0\left(\frac{n^2}{8M^2}\right)^{r-1}.
\]
With L=o(log n), this is much larger than m for n sufficiently large, uniformly in r≥2. Neither the determinant spread collision test via Chebyshev nor the elementary chart bound below can be met by this standard full binary family.

## 3. Distinct f at the same shear exponent

Even same-k branches corresponding to two different projective F factors f,f' are disjoint in the sublog regime. Put h=f'⁻¹f, of height M'≤2M² and nonscalar. Apply the cone estimate to h (M'=o(n)): its shifted action takes I to slopes of absolute value≥4 or infinity, outside I. Thus \(g_fI\) and \(g_{f'}I\) are disjoint, equivalently so are their images under U(k).

There is also a quantitative lower separation. For x=(1,t) and y=(1,t') with slopes in I,
\[
|\det(g_fx,g_{f'}y)|
=|\det(g_hx,y)|=|P_ht'-Q_h|
\ge |Q_h|/4\ge n/(8M').
\]
Applying U(k) to both vectors preserves their determinant. Their first coordinates after U(k) are bounded in absolute value by \(C |k|n^2M\): use \(|P_f/Q_f|\le1/4\), the elementary upper bound \(|Q_f|\le C n^2M\) from the displayed entries, and similarly for f'. Thus the slopes from same-k distinct-f outer branches differ by at least
\[
c/(k^2 n^3 M^4).
\]

For two pairs of words sharing p,q prefixes respectively but whose first blocks have this same k and different f, repeat the cross-ratio argument. The factors k² cancel (the within-pair bounds have k⁻², the cross bounds k⁻²), giving now
\[
B/a\ge c\,\lambda^{-(p+q)/2}/(n^3M^4).
\]
In particular for full depth-r cylinders with p=q=r−1 and r≥3, even this weaker scale yields \(B/a\ge c\,n^{2r-5}/(8^{r-1}M^{2r+2})\), huge at sublog height. One cannot make deep separated same-exponent cylinders determinant-comparable merely by projective rescaling.

More generally strip any common left prefix of all four words before the test: cross ratios are invariant under a common Möbius transformation. So the bounds can be applied at the first branching location, not just at the outermost letter.

## 4. Stronger elementary spread collision bound

For arbitrary m rational evaluated vectors with distinct projective lines and nonzero absolute determinants in [a,B] after arbitrary real nonzero rescaling, one has the simpler, stronger estimate
\[
\boxed{m\le 2+4B/a.}
\]
Choose two vectors realizing determinant absolute value B, and express all vectors in this basis. Both coordinates of every resulting vector have absolute value≤1, since they are determinant quotients with denominator B. Absolute pairwise determinants in these coordinates are at least a/B.

Partition into the chart \(|x|\ge|y|\) and the chart \(|y|>|x|\). In the first, slopes y/x belong to [−1,1]; any two differ by at least a/B because their difference is determinant divided by xx', and |xx'|≤1. Thus at most \(1+2B/a\) slopes fit in the interval. The other chart uses x/y identically. Add the two bounds. This works over the actual real vectors without a positivity or polynomial approximation assumption.

Hence a short-block word family of m distinct formal right cyclic cosets with \(m>2+4B/a\) would already give a projective line collision by the earlier collision lemma, and ℓ_F(n)≤2L. This is stronger than the Chebyshev sufficient spread criterion. The deep cylinder estimates show why straightforward symbolic branching does not reach even this stronger criterion.

## Conclusion

The determinant-level rank theorem is now separately formalized in Lean (public CI run 52755723219 on SHA c186faac829c979bb18b24d220412b0ebf8aeb37; three standard axioms only). The present additional dispersion estimates are mathematical proofs, not that Lean theorem.

The remaining constructive task is genuinely global: find a fixed F⊂H whose short words break the local NIU cone geometry at sublog word length. Deep standard symbolic cylinders with height n^{o(1)} have scale-invariant determinant dispersion, not concentration. A solution cannot come solely from rescaling such cylinders or choosing huge external shear exponents; no mechanism converting full Springer uniqueness into the required nonlocal relation has been found.
