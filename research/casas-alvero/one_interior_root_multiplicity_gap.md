# One-interior-root multiplicity gap

**Status:** unconditional characteristic-zero necessary condition, in arbitrary degree. This sharpens the one-interior-label Taylor-gap note; it is not a proof of the full conjecture.

Let \(f\in\mathbb C[X]\) be monic, centered, nontrivial and Casas–Alvero of degree \(n\). Let \(M\) be its maximum root multiplicity, \(\delta=n-M\), and suppose exactly one distinct root label \(c\) lies in the relative interior of the convex hull of the root set. Write \(m\) for the multiplicity of \(c\).

The convex-hull witness lemma used in the existing research says that a boundary root of multiplicity \(m_i\le M\) cannot be a common root of \(f\) and \(f^{(n-k)}\) when \(1\le k\le\delta\): indeed \(n-k\ge M\ge m_i\). Since \(c\) is the only interior root label, the CA condition forces
\[
f^{(n-k)}(c)=0\qquad(1\le k\le\delta).
\]
Equivalently, the Taylor coefficients at \(c\) of degrees \(M,M+1,\ldots,n-1\) vanish. As \(f(c)=0\), the exact Taylor form is
\[
f(c+Z)=Z^n+\sum_{j=1}^{M-1}u_jZ^j.
\]
By definition of the multiplicity \(m\), this can be sharpened to
\[
f(c+Z)=Z^n+\sum_{j=m}^{M-1}u_jZ^j,\qquad u_m\ne0.
\]

## Multiplicity-gap conclusion

Necessarily
\[
\boxed{m<M.}
\]
For if \(m=M\), then the multiplicity of \(c\) gives \(f^{(j)}(c)=0\) for every \(1\le j<M\). The forced high-order witnesses above give \(f^{(j)}(c)=0\) for every \(M\le j\le n-1\). Together with \(f(c)=0\), all Taylor coefficients below degree \(n\) vanish, so monicity implies \(f(c+Z)=Z^n\). This contradicts nontriviality.

More precisely, for every \(j\in\{m,\ldots,M-1\}\) with \(u_j\ne0\), we have \(f^{(j)}(c)=j!u_j\ne0\). The CA witness for derivative order \(j\) must therefore be one of the boundary root labels. In particular, the first nonzero low Taylor coefficient \(u_m\) forces a boundary root to be a common root of \(f\) and \(f^{(m)}\).

This is a genuine extra restriction on the one-interior-label branch: its unique interior root is necessarily of nonmaximal multiplicity, and every nonzero coefficient in the remaining low-degree Taylor tail creates a marked boundary-witness requirement.

## Scope and remaining obstacle

The argument does not exclude \(m<M\). In particular it does not prove that the boundary witnesses forced at the nonzero Taylor indices are incompatible with the high-order witness \(c\). That compatibility problem is the next target. Nor does the argument bound the number of interior labels in general.

No conjectural lemma, finite-degree search, or unverified Lean result is used in this proof. The proof is elementary once the existing convex-hull witness lemma is available; it has not yet been formalized in Lean.
