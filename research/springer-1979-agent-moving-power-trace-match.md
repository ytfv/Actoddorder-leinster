# Exact moving H-trace matches by two short conjugate roots

Status: positive construction of the primary moving trace variable from actual H (under an integral nonelliptic element hypothesis already available in the infinite integral-intersection branch), but no short lift of the auxiliary pinning tuple. This does not produce projective collision or sublog alternation.

Fix real-dense finitely generated F≤H with fixed alphabet and choose a generator f moving the line of \(v_n=(1,n)^t\). For all sufficiently large n there is such a generator, since a non-scalar rational matrix has at most two fixed projective lines; one fixed nonscalar generator therefore suffices apart from finitely many n. Put
\[
\delta_n=\det(v_n,fv_n)\ne0.
\]
Since F is fixed, δ_n is a nonzero rational polynomial of degree≤2 in n. Under NIU a lower triangular nonscalar f has unequal diagonals, so the polynomial is in fact nonconstant (degree 1 or 2). Thus its absolute value tends to infinity.

Let \(U_v(k)z=z+k\det(v,z)v\), so \(W_n(k)=U_{v_n}(k)\). The determinant-one change of basis implies \(fW_n(l)f^{-1}=U_{fv_n}(l)\). Direct rank-one transvection multiplication gives
\[
\operatorname{tr}(W_n(k) fW_n(l) f^{-1})=2-kl\delta_n^2.
\]
This can also be seen in basis \((v_n,fv_n)\), where the two matrices are \(U(k\delta_n)\) and \(V(-l\delta_n)\). The word has every F-syllable length one, regardless of the sizes of nonzero integers k,l.

## 1. Match an actual H trace exactly, with no adelic density required

Suppose H contains a fixed integral hyperbolic matrix \(a\in H\cap SL_2(\mathbb Z)\). This holds when the integral intersection is Zariski dense (choose any hyperbolic element in that non-elementary discrete group). Write \(\delta_n=A_n/D_n\) in lowest terms with \(D_n>0\), \(A_n\ne0\).

Choose \(m_n>0\) with
\[
a^{m_n}\equiv I\pmod{A_n^2}.
\]
This is always possible by finite order of the reduction of a in the finite group \(SL_2(\mathbb Z/A_n^2\mathbb Z)\); when |A_n|=1 the congruence is vacuous. Since a is hyperbolic of infinite order, \(a^{m_n}\) is nonscalar and has trace different from 2. Define
\[
k_n=\frac{2-\operatorname{tr}(a^{m_n})}{\delta_n^2}.
\]
The congruence makes \(k_n\in D_n^2\mathbb Z\) nonzero. Consequently the **actual H trace of a power of one fixed integral element** is exactly realized by a short word:
\[
\boxed{\quad
\operatorname{tr}X_n=\operatorname{tr}(a^{m_n}),\qquad
X_n=W_n(k_n) fW_n(1)f^{-1}.
\quad}
\]
Maximal F-syllable radius in this lift is one, no bound on k_n or m_n needed. The primary variable of a moving trace-pinning system can thus be given an exact moving trace from H with a genuinely short root lift. Unlike a bounded fixed trace, this trace grows and does not immediately violate the short-cone growth estimates.

There is an alternate trace-matching construction if H is dense in the restricted finite adele product: for any prime r the condition
\[
\operatorname{tr}(h)\in 2-\delta_n^2(1+r\widehat{\mathbb Z})
\]
is nonempty open (contains \(W_n(1) f W_n(1)f^{-1}\) as a rational adelic matrix). Density gives h∈H satisfying it, whence \(\operatorname{tr}(h)=2-k\delta_n^2\) with integer \(k\equiv1\bmod r\), by \(\mathbb Q\cap\widehat{\mathbb Z}=\mathbb Z\). This second version is not available from merely finite-coordinate density. The fixed integral-power version above is stronger in avoiding all such topology and keeping the same a.

## 2. Attempted use of power pinning and why the auxiliary lift is still missing

The trace equality permits the pinning system for the actual element \(a^{m_n}\in H\) to be chosen using a fixed pinning system for a together with multiplication triples realizing powers. But in a group solution of this system it is not enough that X_n has the correct trace: the relevant root variable must be present with the exact root/power relations.

For \(\operatorname{tr}(a)=t\), define the integer Chebyshev recurrence \(b_0=0,b_1=1,b_{j+1}=t b_j-b_{j-1}\). Then \(a^m=b_m a-b_{m-1}I\). Since X_n is rationally GL₂-conjugate to \(a^{m_n}\) (their characteristic polynomial is the same separable quadratic), the rational matrix
\[
Y_n=\frac{X_n+b_{m_n-1}I}{b_{m_n}}
\]
is the corresponding conjugate of a and satisfies \(Y_n^{m_n}=X_n\), with fixed trace t. This is an **exact rational root**, not merely a trace root. However:
* Y_n need not belong to the fixed arithmetic group Γ_T (the integer b_{m_n} can introduce new denominator primes);
* even if it belongs to Γ_T, there is no sublog bound for a lift of Y_n in \(F*\langle W_n\rangle\);
* its bounded nonparabolic trace is itself obstructed in the usual sublog-radius root-conjugate subgroup. Thus claiming a short auxiliary lift from the matrix root formula would assume the desired relation.

Similarly trace equality alone does not assert rational conjugacy via a determinant-one matrix in the fixed Γ_T, membership \(X_n\in H\), or equality of mixed traces with a fixed 4-element basis. It only realizes the primary moving scalar trace exactly.

One attempted torus shortcut is to vary both integer parameters k,l with \(kl\delta_n^2=2-\operatorname{tr}(a^m)\) and look for commuting short words realizing coprime powers of a common torus element. In the basis \((v_n,fv_n)\) the matrices
\[
X(k,l)=\begin{pmatrix}1-kl\delta_n^2&k\delta_n\\-l\delta_n&1\end{pmatrix}
\]
for nonzero k,l commute only when identical: commuting nonscalar trace-free parts must be proportional; their upper/lower entries force the same proportionality on k,l, while the diagonal difference is quadratic in that proportionality, so it is one. Hence this simplest two-root family does not supply two independent torus powers whose Bézout combination gives a short lift of a bounded-trace root. Additional words or directions are necessary.

## 3. Rational word-map interpolation and simultaneous integrality issue

A conceivable way to realize every variable of a finite multiplication table would be a word map made of many fixed conjugate root directions, with rational shear parameters as coordinates. It can have local smooth sections at every finite prime (the local saturation already proved). To exploit H adelic density for actual integer exponents one would need a rational parameter choice whose parameters are simultaneously integral at all primes, so rationality forces them to be integers.

Ordinary Gauss sections introduce variable denominators, e.g. inverse pivot entries. Requiring such a pivot to be a unit outside the fixed finite denominator set is an S-unit condition, not an open condition in the restricted adele product (infinitely many local unit conditions are stronger than full integral-matrix compact factors). Separate local sections do not prove a single rational integral parameter point. This is precisely where local density/strong approximation on the external subgroup fails to transport arbitrary auxiliary witnesses.

In summary the primary moving trace of an actual H power is now matched by a radius-one lift. The remaining requirement is real: a compatible finite family of auxiliary lifts satisfying the pinning relations, or a direct projective collision. Neither follows from the exact trace agreement, the rational matrix root, nor the adelic word-map sections. No sublog alternation or NIU contradiction is asserted.
