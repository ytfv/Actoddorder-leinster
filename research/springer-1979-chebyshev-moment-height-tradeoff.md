# Height–coefficient tradeoff for simultaneous moment witnesses

Partial necessary condition, not existence of a nonidentity unipotent.

Let \(M\in \mathrm{SL}_2(\mathbb Q)\setminus H\). Suppose distinct \(h_i\in H\) and real coefficients \(c_i\) form a degree-\(m\) interpolation witness:
\[
 \sum_i c_i f(h_i)=f(M)
\]
for every polynomial in matrix entries of total degree at most \(m\). In particular \(\sum_i c_i=1\). This hypothesis is the same as matching all matrix coefficients of the symmetric powers of degrees \(0,\ldots,m\); the polynomial coordinate ring decomposes in those degrees by the determinant-one relations.

Write
\[
  \delta=\min_i \|h_i-M\|_F>0,\qquad
  R=\max_i\|h_i-M\|_F,\qquad
  L=\sum_i |c_i| .
\]
Here \(\|\cdot\|_F\) is Euclidean norm of the four entries. If \(R=\delta\), degree two already rules out the witness: \(\|X-M\|_F^2-\delta^2\) vanishes at every support point and is nonzero at \(M\). Assume \(R>\delta\), and set \(k=\lfloor m/2\rfloor\).

**Proposition.**
\[
 L\ \ge\
 \cosh\!\left(2k\,\operatorname{artanh}(\delta/R)\right)
 \ \ge\ \cosh(2k\delta/R).
\]

Proof. Set \(s(X)=\|X-M\|_F^2\) and \(a=\delta^2,b=R^2\). The polynomial
\[
 P(X)=T_k\left(\frac{a+b-2s(X)}{b-a}\right)
\]
has degree \(2k\le m\), with \(T_k\) the Chebyshev polynomial. On the support, its argument belongs to \([-1,1]\), hence \(|P(h_i)|\le1\). At \(M\), its argument equals \((1+(\delta/R)^2)/(1-(\delta/R)^2)>1\) and
\[
 P(M)=\cosh\big(2k\operatorname{artanh}(\delta/R)\big),
\]
using \(\cosh(2\operatorname{artanh}x)=(1+x^2)/(1-x^2)\). Evaluate the witness on \(P\); the triangle inequality gives the bound. QED.

One can moreover control the positive and negative masses separately. Set \(j=\lfloor m/4\rfloor\), and use the square of the analogous degree-\(2j\) polynomial. Its support values lie in \([0,1]\), its value at \(M\) is \(\cosh^2(2j\operatorname{artanh}(\delta/R))\), and the degree is at most \(m\). Thus
\[
 \sum_{c_i>0} c_i
 \ge \cosh^2(2j\operatorname{artanh}(\delta/R)),\qquad
 \sum_{c_i<0}|c_i|
 \ge \sinh^2(2j\operatorname{artanh}(\delta/R)).
\]
This is a positivity bound on **mass**, complementary to the previously verified PSD span bound on **rank**.

## Rational height consequences

Let \(d_M\) be the least positive common denominator of the entries of \(M\), and suppose every support point has least common denominator \(\le D\). Any entry in which \(h_i\) differs from \(M\) differs by at least \(1/(d_M D)\), so \(\delta\ge1/(d_MD)\). Consequently
\[
  L\ge\cosh\!\left(\frac{2\lfloor m/2\rfloor}{d_M D R}\right).
\]
Equivalently, for \(m\ge2\),
\[
  D R \ge \frac{2\lfloor m/2\rfloor}{d_M\,\operatorname{arcosh}(L)}.
\]
The case \(L=1\) is impossible since \(\delta>0\) and \(m\ge2\). If primitive matrix height of every support point is at most \(T\ge1\), then \(D\le T\) and \(R\le (2+\|M\|_F)T\), whence
\[
 L\ge \cosh\!\left(\frac{2\lfloor m/2\rfloor}{d_M(2+\|M\|_F)T^2}\right).
\]
For example, witnesses of uniformly polynomial coefficient mass \(L=O(m^A)\) must have \(DR=\Omega_M(m/\log m)\), hence \(T=\Omega_M(\sqrt{m/\log m})\). Uniformly bounded coefficient mass forces \(DR=\Omega_M(m)\). More generally an all-degree witness sequence with \(DR\log(2L)=o(m)\) for an external fixed rational target is impossible. A witness whose positive coefficients alone have total mass close to 1 must either carry support very close to \(M\) relative to its outer radius, or stop matching moments beyond the indicated degree.

These are actual finite inequalities and do not require NIU, finite generation, local density, or any extra analytic assumptions. In the Springer application they would prove membership of a rational target if the representation rigidity supplied interpolation with the stated subcritical simultaneous bounds. The prior integer span result supplies no such bound. In particular, coefficient cancellation can be arbitrarily costly and supports can escape in height; the new inequalities therefore do not close the unipotent existence gap.


## Trace-level positivity for a missing unipotent

There is an additional finite obstruction specific to the NIU case. Let \(M\ne I\) have trace two and let \(H\) contain no nonidentity unipotent. Then the only support value of trace two can be \(I\). Write \(B,B_+,B_-\) for the sets of distinct traces different from two, respectively in all support points, in positive support, and in negative support.

Choose an entry linear polynomial \(\ell(X)=X_{ij}-I_{ij}\) with \(\ell(M)\ne0\). If \(|B|\le m-1\), the polynomial
\[
 \ell(X)\prod_{t\in B}(\operatorname{tr}X-t)
\]
has degree at most \(m\), vanishes at every support point (including \(I\)) and is nonzero at \(M\). This contradicts interpolation. Thus \(|B|\ge m\), regardless of support multiplicity inside conjugacy classes.

For \(q=\lfloor m/2\rfloor\), one moreover has \(|B_+|\ge q\) and \(|B_-|\ge q\). Indeed if \(|B_+|+1\le q\), take the square of the displayed polynomial with \(B_+\) instead of \(B\). Its degree is at most \(m\); it vanishes on positive support but at \(M\) is strictly positive, impossible in the signed PSD moment identity. If \(|B_-|+1\le q\), take the polynomial \((\operatorname{tr}X-2)\prod_{t\in B_-}(\operatorname{tr}X-t)\) and square it. This vanishes on negative support and at \(M\); thus by positivity it vanishes on all positive support. It follows \(B_+\subseteq B_-\), hence \(|B|=|B_-|<m\), contradicting the previous bound. This proves the sign-specific result.

A bounded trace-value repertoire of interpolating elements is therefore impossible even when arbitrarily many conjugates of those elements are permitted and their entries/height grow without bound. In particular finite-order supports (rational torsion traces in \(\{-2,-1,0,1,2\}\)) alone cannot interpolate a missing nonidentity unipotent through degree five. These conclusions are separate from the height–mass inequality; they still do not derive any restriction on the full actual support from Springer uniqueness.
