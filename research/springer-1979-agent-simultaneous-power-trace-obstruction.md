# Simultaneous power-trace matching: three-scalar collision target and two-root obstruction

Status: a sharper actual simultaneous-trace target extending the moving-power match, with an exact obstruction for the simplest short word family. No projective collision or sublog alternating relation constructed.

Fix a real-dense F≤H with finite alphabet, integral hyperbolic a∈H (available in the ZD integral-intersection branch), and \(v=v_n=(1,n)^t\). Choose a fixed generator f moving this line for all sufficiently large n. Write \(\delta=\det(v,fv)\ne0\). Under NIU this is a nonconstant polynomial in n of degree 1 or 2, hence \(|\delta|\to\infty\). The radius-one root words
\[
X(k,l)=W_n(k) fW_n(l)f^{-1}
\]
have, in basis (v,fv), the matrices \(U(k\delta)V(-l\delta)\). Earlier note constructs k with l=1 so the trace equals that of a moving power a^m.

## 1. Only three scalar trace equalities would suffice for an actual relative relation

Write \(t_m=\operatorname{tr}(a^m)\). Choose positive exponents m,r (distinct, and neither zero). Suppose two actual short words X,Y in \(\Gamma_T=\langle F,W_n\rangle\) satisfy
\[
\operatorname{tr}X=t_m,\qquad
\operatorname{tr}Y=t_r,\qquad
\operatorname{tr}(X^{-1}Y)=t_{r-m}.
\]
Then their trace triple is that of the commuting pair a^m,a^r. Fricke's identity determines \(\operatorname{tr}[X,Y]\) from these three traces (use \(\operatorname{tr}(XY)=\operatorname{tr}X\operatorname{tr}Y-\operatorname{tr}(X^{-1}Y)\)), so \(\operatorname{tr}[X,Y]=2\). The standard rank-two criterion says X,Y preserve a common complex line: diagonalize X (its two eigenvalues are distinct); in that basis tr[X,Y]−2 is a nonzero scalar times the product of off-diagonal entries of Y. Hence one off-diagonal entry is zero.

Here X has the nonsplit quadratic characteristic polynomial of a^m (integral hyperbolic with rational eigenvalues would have eigenvalues ±1, so all positive powers remain nonsplit). Since X,Y are rational, their common eigenline and its nontrivial quadratic Galois conjugate are both preserved. Thus X,Y commute exactly over Q. If their formal lifts in \(\bar F*\langle t\rangle\) do not commute, their formal commutator is a genuine kernel word; after free and cyclic reduction its F-block radius is bounded by a fixed multiple of the original radii (four concatenations, safe bound 8L). Pure-factor nontrivial words cannot evaluate to identity since both factors inject. A sign upon lifting from the projective group is removed by repetition. This supplies the desired alternating relation without lifting an entire pinning tuple.

Thus constructing those **three exact scalar matches with formally noncommuting short words** would suffice. This is much less data than the full multiplication table, but not yet constructed.

## 2. Simultaneous matching via the two-root family is impossible for nonsplit powers, even with rational exponents

For the two-root family \(X_i=X(k_i,l_i)\), one has exact formulas
\[
\operatorname{tr}X_i=2-\delta^2 k_il_i,\qquad
\operatorname{tr}(X_i^{-1}X_j)=2-\delta^2(k_j-k_i)(l_j-l_i).
\]
The second follows by cyclic trace invariance after cancelling the middle U powers:
\(V(l_i\delta)U((k_j-k_i)\delta)V(-l_j\delta)\).

Let α>1 be an eigenvalue of a (replace a by an even power if necessary), so \(K=\mathbb Q(\alpha)\) is real quadratic with nontrivial conjugation α↦α⁻¹. For actual power points with m₀=0,
\[
2-t_{m_j-m_i}=N_{K/\mathbb Q}(\alpha^{m_j}-\alpha^{m_i}).
\]
If X₀=I, two further powers m,r distinct nonzero, and all three trace matches held for arbitrary rational k_i,l_i, their pairwise quadratic distances under the split form \((k,l)\mapsto\delta^2kl\) would equal those under the anisotropic norm form \(N\) on K.

The vectors α^m−1 and α^r−1 are Q-linearly independent. Otherwise their ratio is rational, and applying quadratic conjugation to that ratio multiplies it by α^{r−m}≠1, contradiction. Their norm-form Gram matrix is therefore nondegenerate and anisotropic. Polarizing the three distance equalities implies that the two corresponding split-coordinate vectors have exactly this Gram matrix; they thus form a basis of Q² and give an isometry from the anisotropic norm form to the split form. Impossible, since the latter has nonzero isotropic vectors but a field norm does not.

This is an exact obstruction to extending the primary trace match to a pair of powers using the same two conjugate root directions. It is independent of integral parameter divisibility and does not assume shortness. Additional root layers or different F conjugators are essential.

## 3. A restricted three-layer root test

One might try Y in the longer same-root form \(U(k'\delta)V(-l'\delta)U(s'\delta)\), with integer parameters, keeping the two-layer X as before. If the three scalar matches hold, §1 makes Y commute with X. Since X is nonsplit, Y is in its quadratic centralizer; for the trace of a^r the eigenvalue orientation can be either α^r or α⁻r in the identification taking X to a^m. For 0<r<m in the first orientation,
\[
Y=uI+wX,\qquad
w=b_r/b_m,\quad u=b_{m-r}/b_m,
\]
where \(b_j=(\alpha^j-\alpha^{-j})/(\alpha-\alpha^{-1})\). These are rational, positive and \(u+w<1\) (sinh addition formula).

Comparing lower-left entries in the three-layer matrix gives \(l'=w l\in\mathbb Z\setminus\{0\}\). The lower-right entry then gives
\[
s'=\frac{1-u-w}{l'\delta^2}.
\]
For \(|\delta|>1\) this is nonzero of absolute value<1, impossible for an integer parameter. In the opposite eigenvalue orientation, apply the same argument to Y⁻¹ (its inverse is again a three-layer word in these two roots). Hence a genuine smaller positive power root cannot be realized even by such a three-layer lift with integer parameters. This is a restricted no-go, not a classification of all possible short words with other F factors.

## 4. Simultaneous matching from adelic openness: the exact issue

In the branch of restricted finite-adelic density of H, finite independent scalar trace congruence constraints can be imposed simultaneously via open sets on H^r, provided those adelic conditions have nonempty interior. But that does not force the three exact trace equalities above or the mixed trace equalities of a whole table. For example the equalities of all four linear matrix-coordinate trace tests would force equality of individual rational matrices, a closed equation not an open condition.

A rational parameter section for a many-root word map could in principle convert H-elements in an open region into actual short-root lifts, if its parameters were forced into the diagonal integers by **one restricted adelic open condition**. Standard local smooth sections do not do this: the rational sections have variable denominators, and requiring those denominator polynomials to be S-units at all outside primes is not a restricted-adelic open set. This is the exact membership gap. Choosing independent H points with matching scalar traces does not ensure that their products or pairwise trace coordinates match a short word tuple.

Therefore the three-scalar commuting-power target is concrete and sufficient, but the positive simultaneous matching construction remains missing. It cannot be achieved by the direct two-root ansatz, and the restricted three-layer calculation rules out a straightforward smaller-power root lift. No solution to the requested actual projective collision is asserted.
