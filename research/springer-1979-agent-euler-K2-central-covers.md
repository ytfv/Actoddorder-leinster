# Euler class, rational rank-two Schur multiplier, and torus splitting limitations

**Scope:** The remaining NIU gap under the full Springer uniqueness hypothesis. Let \(H\le S=\mathrm{SL}_2(\mathbb Q)\) be the faithful rational image and let \(P_H\) be its projective image in \(P=\mathrm{PSL}_2(\mathbb Q)\). Both are perfect. This note gives exact central-cover criteria, actual homological countermodels, and the limits of using projective lifting to deduce central torsion.

## 1. Exact Euler parity criterion for the presence of \(-I\)

Let \(\widetilde P_{\mathbb R}\to\mathrm{PSL}_2(\mathbb R)\) be the universal topological covering group, realized as the increasing lifts of the circle action on \(\mathbb{RP}^1\), with deck kernel \(\langle z\rangle\cong\mathbb Z\). The double cover modulo \(2\mathbb Z\) is \(\mathrm{SL}_2(\mathbb R)\). Let \(E\) be the inverse image of \(P_H\). Its central extension defines the integral Euler class
\[
 e\in H^2(P_H,\mathbb Z)
   \cong\operatorname{Hom}(H_2(P_H,\mathbb Z),\mathbb Z),
\]
where the isomorphism is universal coefficients using perfection. Use the generator \(z\) of the projective deck group to normalize this class. Write the image of this homomorphism as \(m\mathbb Z\), \(m\ge0\) (allow \(m=0\)).

Since \(P_H\) is perfect, \(E=E'\langle z\rangle\) and \(E'=[E,E]\) is perfect. The five-term exact sequence identifies
\[
 E'\cap\langle z\rangle=\langle z^m\rangle,\qquad
 E_{\rm ab}\cong\mathbb Z/m\mathbb Z
\]
(with \(\mathbb Z/0\mathbb Z=\mathbb Z\)). The restricted double cover corresponds to reduction of \(e\) modulo 2. By universal coefficients in \(\mathbb Z/2\)-cohomology it splits if and only if the homomorphism \(e\) has even image.

Therefore
\[
 \boxed{-I\notin H\quad\Longleftrightarrow\quad
        e(H_2(P_H,\mathbb Z))\subset2\mathbb Z
        \quad\Longleftrightarrow\quad m\text{ is even or }0.}
\]
Indeed if \(-I\notin H\), its given inclusion provides a section of the restricted double cover. If \(-I\in H\), then \(H\) is the entire determinant-one preimage of \(P_H\), and a split extension would give \(H\cong P_H\times C_2\), contrary to perfectness. Equivalently, \(-I\in H\) if and only if the Euler image contains an odd integer. This is an exact nonabelian integral homology target; proving an odd evaluation would force central torsion, but not immediately a unipotent.

If \(P_H\) contains an element of order \(n>1\), then \(m>0\) and \(\gcd(m,n)=1\). To see this, lift that element into \(E'\), which surjects onto \(P_H\). Any lift of a projective rotation of exact order \(n\) has \(n\)-th power \(z^{k+nj}\) with \(\gcd(k,n)=1\). This element belongs to \(E'\cap\langle z\rangle\), so its exponent is divisible by \(m\). In particular if H is NIU with \(-I\) absent but some order-three torsion, the Euler image is even and not divisible by 3. Such congruence restrictions are mutually compatible.

If \(m=0\), \(E'\) maps isomorphically onto \(P_H\), and the group \(P_H\) lifts faithfully to increasing homeomorphisms of the line, hence is left-orderable. If its real image is dense, it contains an elliptic element of infinite order (use a real trace interval inside \((-2,2)\) avoiding the finite-order trace levels). Its lift has irrational translation number modulo \(\mathbb Z\); the standard homogeneous translation-number quasimorphism on circle lifts therefore restricts nontrivially to \(P_H\). Perfection makes this not a homomorphism. Thus a separate theorem excluding nonzero homogeneous quasimorphisms on the hypothetical group would force \(m\ne0\), not necessarily odd. Complex irreducible-count uniqueness alone has not supplied such a theorem.

## 2. Actual full-Springer group has nonzero primitive Euler class and invisible central extensions

For \(P=\mathrm{PSL}_2(\mathbb Q)\), its full inverse image \(E_P\) in \(\widetilde P_{\mathbb R}\) is perfect. This follows by an explicit root computation:

- Lift the one-parameter real upper and lower unipotent groups continuously from their identities. For rational \(t\), their root lifts lie over \(P\). Conjugation by any lift of \(D(2)=\operatorname{diag}(2,1/2)\) scales the upper root parameter by 4 and the lower by \(1/4\), exactly on the lifted one-parameter groups. Thus upper and lower rational root lifts are commutators (e.g. upper \(E(t)\) is the lifted commutator of \(D(2)\) with \(E(t/3)\)).
- The product of root lifts for \(w=E(1)F(-1)E(1)=\left(\begin{smallmatrix}0&1\\-1&0\end{smallmatrix}\right)\) is in \(E_P'\). It is the lift translating angle by \(-\pi/2\) on the universal covering of the projective circle of period \(\pi\): at angle 0, the rightmost \(E(1)\) fixes the line; the continuous \(F(-1)\) path moves the vector \((1,0)\) to \((1,-1)\) with angle \(-\pi/4\); the leftmost \(E(1)\) path then moves it to \((0,-1)\) with angle \(-\pi/2\), without a deck wrap. Its square is the deck generator \(z^{-1}\).
- Hence \(z\in E_P'\). Since rational \(P\) is perfect, \(E_P=E_P'\langle z\rangle=E_P'\).

The same \(E_P\) maps onto \(S=\mathrm{SL}_2(\mathbb Q)\) with kernel \(\langle z^2\rangle\), and is still perfect. Its central extension gives a surjective Euler homomorphism \(H_2(S,\mathbb Z)\to\mathbb Z\), normalized by the standard (oriented-ray) deck generator \(z^2\). The pullback of the projective Euler class is twice this standard class.

Actual \(S\) satisfies exact full Springer uniqueness. Its nonzero central-extension classes nevertheless are not obstructions to lifting finite-dimensional projective representations, which all lift by the general projective-lifting theorem in the normal-quotient note. The torsion-free perfect group \(E_P\), a subgroup of increasing homeomorphisms of \(\mathbb R\), also has the same finite-dimensional irreducible count, since that theorem makes all irreducibles of perfect central extensions factor through \(S\). But its unique degree-two representation is not faithful. This strengthens the earlier torsion-free abstract countermodel while keeping the faithful rational issue separate.

## 3. A faithful rational torsion-free NIU subgroup with primitive *standard* Euler image

Even within faithful rational rank two, having a nontrivial or primitive Euler image in \(H_2(S)\) itself is not enough to force a unipotent or central torsion.

By K. Takeuchi, [Fuchsian groups contained in SL₂(Q)](https://www.jstage.jst.go.jp/article/jmath1948/23/1/23_1_82/_pdf), J. Math. Soc. Japan 23 (1971), 82–94, theorem §2, the discrete faithful uniformization of a closed orientable genus-two surface has a rational determinant-one realization \(\Gamma\le S\). To justify the lift used in Takeuchi's result, its projective Euler number is the Euler characteristic \(2-2g=-2\), hence even, so the double-cover obstruction vanishes and a real determinant-one lift exists. Takeuchi approximates that discrete faithful compact realization by rational ones. Thus \(\Gamma\) is torsion-free, does not contain \(-I\), has no nontrivial unipotents (compact Fuchsian quotient), and is Zariski dense.

For such a surface uniformization the flat projective circle bundle is isomorphic to the unit tangent circle bundle: at each lifted basepoint of \(\mathbb H^2\), the map from a boundary endpoint to its geodesic's initial unit tangent vector is equivariant. Its Euler number is \(\pm2\) in genus two. The unit-circle bundle of the determinant-one flat rank-two real bundle double covers that projective circle bundle, so its Euler number is \(\pm1\). Hence
\[
 H_2(\Gamma,\mathbb Z)\longrightarrow H_2(S,\mathbb Z)
       \xrightarrow{\,e_{\rm standard}\,}\mathbb Z
\]
is surjective. The inclusion has **primitive image on the universal-cover Euler coordinate**, despite being rational, torsion-free and NIU. Its projective Euler image is instead \(2\mathbb Z\), as required by §1.

This is an actual faithful rank-two countermodel to the inference “primitive Euler image in \(H_2(\mathrm{SL}_2(\mathbb Q))\) forces \(-I\) or a unipotent.” It does not have full Springer uniqueness or no finite quotients.

## 4. Rational toral classes cannot supply the odd Euler obstruction

Consider a rational split or nonsplit torus of the projective rank-two group. Its rational point group is a finite-torsion abelian group times a free abelian group (possibly infinite rank). In the split case this follows from \(\mathbb Q^\times=\{\pm1\}\times\bigoplus_p\mathbb Z\). In the nonsplit case use the norm-one subgroup of a quadratic field \(K^\times\): the principal fractional ideal group is a subgroup of the free abelian group of fractional ideals, hence free, and the kernel \(\mathcal O_K^\times\) is finitely generated with finite roots of unity by the unit theorem. The extension by the free quotient splits as an abelian-group extension. Subgroups and the projective quotient by the finite central signs have the same finite-torsion-plus-free form.

The inverse image of a real projective split torus or compact torus in the universal real cover is abelian: the split projective torus is \(\mathbb R\) additively with a central deck extension that splits continuously, whereas the compact projective circle torus has inverse image the additive real cover. Thus the Euler extension of any rational toral subgroup \(B\) is an abelian extension, split over its free abelian part. If \(B\) is torsion-free, it splits entirely. If its torsion is odd, the induced double-cover extension splits entirely as well, since \(\operatorname{Ext}^1(C_n,C_2)=0\) for odd \(n\). Equivalently every commuting-pair cycle in a torus has Euler value zero.

Therefore torus root relations alone cannot force the odd Euler evaluation in §1 for a torsion-free or odd-torsion subgroup. Any such obstruction is a genuinely nonabelian homology cycle interacting across centralizers.

## 5. Exact rational K-theory and a large torsion image already realized by a NIU torus

The integral Schur multiplier of \(S\) is known:
\[
 H_2(S,\mathbb Z)\cong K_2(2,\mathbb Q)
 \cong K_2^{MW}(\mathbb Q)
 \cong \mathbb Z\ \oplus\!
 \bigoplus_{p\ {\rm prime}}\mathbb F_p^\times.
\]
References: Matsumoto–Moore and the Milnor–Witt identification, as presented in K. Hutchinson, [The second homology of SL₂ of S-integers](https://doi.org/10.1016/j.jnt.2015.07.022), Theorem 3.8 and Proposition 3.12; H. Kolderup, [Number theoretic aspects of Milnor–Witt K-theory](https://arxiv.org/abs/1906.07506), Proposition 2.5. The \(\mathbb Z\) coordinate is the normalized signature (up to sign the primitive standard Euler coordinate above); on its kernel the residue maps identify the torsion group with the indicated direct sum. The \(p=2\) factor \(\mathbb F_2^\times\) is trivial.

The group \(S\)'s **toral homology**, meaning the subgroup generated by images of fundamental classes of tori from commuting pairs, is exactly
\[
 0\oplus \bigoplus_p(\mathbb F_p^\times)^2,
\]
and all this subgroup is already realized by the torsion-free abelian NIU group
\[
 T^+=\{\operatorname{diag}(u,u^{-1}):u\in\mathbb Q_{>0}\}.
\]

Here is the explicit computation for the positive split torus. Its commuting-pair class \(D(u)\wedge D(v)\) maps in the symplectic Steinberg presentation to the commutator of the lifts \(h_{12}(u),h_{12}(v)\), hence \(c(u,v)c(v,u)^{-1}\). Stabilization to ordinary Milnor \(K_2\) maps this to \(2\{u,v\}\). The real Euler value is zero by §4. Its tame residues therefore lie in the square subgroups of \(\mathbb F_p^\times\). Conversely, choose \(v=p\), and \(u\) an integer between \(1\) and \(p-1\) primitive modulo \(p\). The tame residue of \(2\{u,p\}\) at \(p\) is \(u^2\), which generates the square subgroup, and any other nontrivial residue is at a prime dividing \(u\), necessarily smaller than \(p\). Inductively on the increasing primes, subtract already constructed isolated lower-prime coordinates to obtain the desired generator supported only at \(p\). This realizes the entire direct sum of square subgroups.

For the assertion that all toral classes give no larger subgroup than this, see the primary recent result [Tautological characteristic classes II: the Witt class](https://doi.org/10.1007/s00208-024-02851-7), Theorem A (=10.1) and the argument preceding it. That paper identifies the universal equicommutative quotient of \(H_2(\mathrm{SL}_2(K))\) (quotient by the subgroup of all commuting-pair torus classes) with \(I^2(K)\), and proves that it is already obtained by imposing symmetry of the split-torus Steinberg symbols. The symmetrization kernel is exactly the group generated by the split-torus commutators above; negative rational units do not change the classes because \(-I\) is central in the perfect \(S\), and lifts of this central element commute with all lifts in the universal central extension (their commutator gives an abelian character of \(S\)). Over \(\mathbb Q\) the quotient is
\[
 I^2(\mathbb Q)\cong4\mathbb Z\oplus\bigoplus_{p\text{ odd}}\mathbb Z/2.
\]

Thus an elementary rank-two NIU torus already realizes every square-residue direction of the integral torsion multiplier. This shows that even substantial torsion homology transfer does not force unipotents or \(-I\), quite apart from the primitive Euler image of the nonabelian surface example in §3.

The same Witt-class paper proves sharp ranges of Witt classes of *representations* of surface groups into \(\mathrm{SL}_2(\mathbb Q)\), but these results do not assert that the representations attaining arbitrary local Witt coordinates are faithful and unipotent-free. They cannot be silently used to construct the missing faithful rational NIU counterexample to the full Springer hypothesis.

## 6. What projective lifting does and does not imply for homology

For perfect \(H\), \(H^2(H,\mathbb C^\times)\cong\operatorname{Hom}(H_2(H,\mathbb Z),\mathbb C^\times)\). The general projective-lifting result in the normal-quotient note shows that every class represented by a finite-dimensional complex projective representation vanishes. It does **not** show that every abstract central extension class can be represented by such a projective representation; the actual \(S\) and its nonzero primitive Euler class already disprove that inference. Metaplectic and other central extensions may have only infinite-dimensional nontrivial projective realizations.

Nor is it established that full uniqueness makes the map \(H_2(H,\mathbb Z)\to H_2(S,\mathbb Z)\) surjective on specified torsion coordinates or that it forces the projective Euler class to have odd image. Such claims would require a new construction of actual group relations/cycles inside \(H\), and not just manipulation of algebraic characters or Steinberg symbols of ambient elements outside \(H\).

**Status:** exact parity, nontrivial central extensions, torus splitting, and explicit rational NIU homology countermodels delineate the homological route. No proof of odd projective Euler image under full uniqueness, or a passage from these homology conditions to a nonidentity unipotent, is obtained.
