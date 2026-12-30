# Reduced representation schemes versus existential closure in rational rank two

**Scope:** Remaining NIU gap for the faithful rational image \(H\leq S=\mathrm{SL}_2(\mathbb Q)\) under the full Springer uniqueness hypothesis. This investigates what universal representation schemes determine, and why a converse existential transfer is not automatic. It gives faithful rational rank-two countermodels to any bounded-degree scheme argument, not a counterexample to full Springer.

## 1. Exact reduced universal degree-two representation scheme under full uniqueness

Let \(R_H\) be the universal \(\mathbb Q\)-coordinate ring of \(\operatorname{Hom}(H,\mathrm{SL}_2)\): introduce matrix entries \(X_h\) for every \(h\in H\), with determinant-one, identity, and multiplication equations \(X_{gh}=X_g X_h\). This is a countably generated \(\mathbb Q\)-algebra since \(H\subset S\) is countable. Its complex points parametrize all complex determinant-one representations, without quotienting by conjugation.

**Proposition.**
\[
 \boxed{(R_H)_{\mathrm{red}}\ \cong\
 \mathbb Q\times\mathbb Q[\mathrm{PGL}_2].}
\]
The first component evaluates at the trivial representation; the second is the family of all conjugates of the inclusion.

**Proof.** Under the full hypothesis, every 2-dimensional complex representation is either the trivial representation or isomorphic to the standard one. In the reducible case its two composition factors are trivial by degree-one uniqueness; it can be put in an upper triangular unipotent group, and perfection of \(H\) makes this representation trivial. In the irreducible case uniqueness gives conjugacy to inclusion. Thus every complex point of \(R_H\) is among precisely these two sets.

Define the algebra map
\[
 R_H \longrightarrow \mathbb Q\times\mathbb Q[\mathrm{PGL}_2]
\]
by evaluating the matrices on the trivial representation and on the universal conjugation \(h\mapsto P h P^{-1}\). Its kernel is exactly the nilradical. Indeed any element \(a\in R_H\) that vanishes on all complex points is nilpotent: if not, \(R_H[1/a]\ne0\) has a maximal ideal. Its residue field is a countable field of characteristic zero, hence admits an embedding into \(\mathbb C\) (choose a countable transcendence basis over \(\mathbb Q\) and extend to its algebraic extension). The resulting complex point of \(R_H\) does not vanish on \(a\), contradiction. Conversely nilpotents vanish at every field-valued point; \(\mathbb Q\times\mathbb Q[\mathrm{PGL}_2]\) is reduced, and its regular functions are determined by complex points.

To prove surjectivity, choose \(h\in H\) with \(\chi(h)\ne2\), for example a real hyperbolic element. The image of \((\operatorname{tr}X_h-\chi(h))/(2-\chi(h))\) is the idempotent \((1,0)\). Thus the two components can be separated in the image. The rational span of \(H\) equals \(M_2(\mathbb Q)\) by Zariski density, so the images of universal matrix coordinates on finitely many elements of \(H\) linearly generate the matrix entries of conjugation on every rational matrix unit. Those generate the coordinate ring of \(\mathrm{PGL}_2\): the conjugation action identifies \(\mathrm{PGL}_2\) with the algebra automorphism group of \(M_2\), a closed subgroup of \(\mathrm{GL}_4\); its determinant on the matrix algebra is 1, so no additional determinant-inverse generator is needed. This proves the claimed surjectivity. \(\square\)

This gives a precise characteristic-zero scheme statement: every homomorphism \(H\to\mathrm{SL}_2(K)\), for any characteristic-zero field \(K\), is trivial or obtained from the rational inclusion by a \(K\)-point of \(\mathrm{PGL}_2\). For a connected reduced \(\mathbb Q\)-algebra as base, the same statement holds in terms of the \(\mathrm{PGL}_2\)-action (one need not lift a projective group-scheme point to an invertible matrix over an arbitrary ring). For disconnected reduced bases, the idempotent separates the components. Nothing here rules out nilpotents of \(R_H\) or infinitesimal deformations.

**Logical distinction:** this describes maps *from* \(H\) to algebraic groups. It does not describe which tuples of rational matrices belong to \(H\) or solve equations *in* \(H\). The latter is an existential/definable closure assertion about the inclusion \(H\subset S\), not the universal property above.

## 2. Faithful rational bounded-degree countermodels with exactly the same reduced representation schemes

For an odd prime \(q\), let
\[
 R_q=\mathbb Z_{(q)}=\{a/b\in\mathbb Q:q\nmid b\},\quad
 H_q=\mathrm{SL}_2(R_q)<S.
\]
This is a proper Zariski-dense faithful rational rank-two subgroup. It has finite quotients, so it is not a full Springer subgroup.

**Proposition.** If \(d<(q-1)/2\), every complex \(d\)-dimensional representation of \(H_q\) is the restriction of a unique algebraic representation of \(\mathrm{SL}_2(\mathbb C)\). Consequently \(H_q\) has exactly the prescribed unique irreducibles in every such dimension. More strongly, the **entire reduced representation schemes** of \(H_q\) and \(S\) in these dimensions are identical under restriction, not just their irreducible counts.

Proof, without congruence subgroup or superrigidity theorems. Write \(E(t)=I+t e_{12}\), \(F(t)=I+t e_{21}\), \(D(a)=\operatorname{diag}(a,a^{-1})\). Let \(\rho:H_q\to\mathrm{GL}_d(\mathbb C)\).

1. \(D(2)\) conjugates \(E(t)\) to \(E(4t)\). Thus fourth powering permutes the finite set of eigenvalues of \(\rho(E(t))\). Their orders divide the common integer \(L_d=\operatorname{lcm}_{j=1,\ldots,d}(4^j-1)\). Write \(L_d=q^a m\) with \(q\nmid m\). Since \(t/m\in R_q\), the eigenvalues of \(\rho(E(t))=\rho(E(t/m))^m\) are \(q\)-power roots of unity.
2. If an eigenvalue has order \(q^k>1\), conjugating \(E(t)\) by \(D(u)\) for integers \(u\not\equiv0\pmod q\) shows its entire orbit under powering by squares \(u^2\bmod q^k\) occurs among the eigenvalues. That orbit has cardinality \(\varphi(q^k)/2\ge(q-1)/2>d\). This is impossible. Hence all \(\rho(E(t))\) are unipotent. Use \(D(2)^{-1}\) and the same argument for \(F(t)\).
3. The logarithms of these commuting unipotents are additive in \(t\). Because \(R_q\subset\mathbb Q\), for \(t=a/b\) with \(q\nmid b\), additivity gives \(b\log\rho(E(t))=a\log\rho(E(1))\). Thus
\[
 \rho(E(t))=\exp(tX),\qquad
 \rho(F(t))=\exp(tY)
\]
for fixed nilpotent \(X,Y\), with finite polynomial exponentials. The same formulas define regular maps for complex \(t\).
4. On the algebraic big cell \(a\ne0\), write
\[
 \begin{pmatrix}a&b\\c&d'\end{pmatrix}
 =F(c/a)D(a)E(b/a),\quad
 D(a)=w(a)w(-1),\quad
 w(a)=E(a)F(-1/a)E(a).
\]
Substituting the polynomial exponentials gives a regular map on this cell agreeing with \(\rho\) at its \(R_q\)-points with \(a\) a unit. The multiplication law holds on the nonempty open set where both factors and product are in the big cell: the \(R_q\)-points congruent to identity mod \(q\) in the big-cell parameters, for both factors, are Zariski dense there (take \(a\in1+q\mathbb Z,\ b,c\in q\mathbb Z\)), and their products have top-left unit too. Thus multiplicativity holds identically by density.
5. The big-cell map extends algebraically to the entire group. For any \(g\) choose \(b_0\) in the intersection of the big cell and its translate \(g^{-1}\) times the big cell; set \(\bar\rho(g)=\rho_{\rm cell}(g b_0)\rho_{\rm cell}(b_0)^{-1}\). Independence follows by comparing two choices through a third generic point in the intersection of the finitely many requisite big cells; use the established multiplicativity wherever all three matrices lie in the cell. Keeping \(b_0\) fixed locally gives regularity, and choosing \(b_0,h b_0,g h b_0\) in the cell proves the group law. The extension agrees on \(E(R_q)\) and \(F(R_q)\). These generate \(\mathrm{SL}_2(R_q)\): over the local ring at least one entry of the first column is a unit, use \(w(-1)\) if necessary and the same Gaussian factorization. Thus it extends the original representation. Uniqueness follows from density.

This proves algebraic extension, complete reducibility, and the claimed counts by the usual symmetric-power classification. The identical extension result for \(S\) follows from the same proof: its additive root parameters are divisible by every nonzero integer (thus step 2 is unnecessary), and its root subgroups generate \(S\).

To verify the stronger reduced-scheme assertion, consider either universal rational coordinate algebra for \(\operatorname{Hom}(-,\mathrm{GL}_d)\) (include determinant inverses where necessary). On every complex representation point, each root matrix is a polynomial in the two matrices \(\rho(E(1))\), \(\rho(F(1))\) using the finite logarithm/exponential series. Every element of either group is a word in its two rational root subgroups, hence every evaluation matrix coordinate is a polynomial in those same coordinates; inverses use the root formulas as well. Determinants are 1 because the extension is algebraic on \(\mathrm{SL}_2\). By the countable Nullstellensatz argument of §1, these identities hold in the reduced coordinate algebra. Consequently both reduced algebras are generated by the two common root-matrix coordinates. Their presented polynomial relations coincide, since restrictions give a bijection of complex points and radical ideals are characterized by these points. Thus restriction is an isomorphism of reduced representation schemes in every stated degree.

## 3. Rational existential and definable closure nevertheless fail

For \(q\) odd, the equation
\[
 x^q=E(1)
\]
has exactly one solution even in \(\mathrm{SL}_2(\mathbb C)\): a solution commutes with \(E(1)\), whose determinant-one centralizer is \(\{\pm E(t):t\in\mathbb C\}\). Since \(q\) is odd the sign is positive and \(qt=1\). Thus the unique solution is \(E(1/q)\in S\), absent from \(H_q\). This rational matrix is uniquely definable by a group equation over a parameter of \(H_q\), despite the low-degree reduced representation schemes agreeing exactly with those of \(S\).

There is also a parameter-free existential sentence true in \(S\) and false in \(H_q\):
\[
 \exists x,y\quad(x^{12}\ne1\ \land\ yxy^{-1}=x^{q^2}).
\]
It is true in \(S\) using \(x=E(1), y=D(q)\). For a solution in \(H_q\), conjugacy of \(x\) and \(x^{q^2}\) forces the eigenvalue multiset \(\{\lambda,\lambda^{-1}\}\) to be invariant under \(q^2\)-powering. Hence \(\lambda\) is a root of unity. If \(x\) is semisimple, rational trace restricts its order to \(1,2,3,4,6\), contradicting \(x^{12}\ne1\). Otherwise the nontrivial Jordan block has eigenvalue \(+1\) or \(-1\), so \(x=\epsilon(I+N)\), \(N\ne0\) nilpotent, \(\epsilon=\pm1\). As \(q\) is odd the conjugacy equation is \(yNy^{-1}=q^2N\). This makes \(y\) preserve the rational line \(\ker N=\operatorname{im}N\). If its eigenvalue on that line is \(a\), its determinant-one condition gives the other eigenvalue \(a^{-1}\), so conjugation scales \(N\) by \(a^2\). Thus \(a=\pm q\), and \(y\) has trace \(\pm(q+1/q)\notin R_q\), contradiction.

For any fixed degree bound \(D\), choose \(q>2D+1\): every reduced representation scheme of degrees \(\le D\) coincides with that of \(S\), while existential/definable closure of the subgroup in \(S\) fails. **Scope:** the existential sentence here varies with \(q\). Any fixed finite system of equations and inequations with a rational witness uses only finitely many denominators and is witnessed in \(H_q\) for all but finitely many primes \(q\) when its fixed parameters are also present. Hence this family does not refute a fixed particular parameter-free existential transfer (such as the fixed unipotent sentence) from an a priori bounded degree condition, and does not satisfy all-degree uniqueness.

## 4. A fixed universal-existential separation, independent of the prime

In contrast to the preceding varying existential sentence, there is a *single fixed universal-existential group sentence* true in \(S\) and false in every \(H_q\), even when their representation schemes agree through an arbitrarily high degree.

**Claim:** every \(x\in S\) with \(x^2\ne I\) normally generates all of \(S\) using uniformly at most 36 conjugates of \(x\) or \(x^{-1}\) for each element.

Proof: conjugate \(x\) in \(S\) so its lower-left entry \(c\) is nonzero (choose a rational line not preserved by the nonscalar matrix). For \(t=3/(2c)\),
\[
 \operatorname{tr}[x,E(t)] = 2+c^2t^2 = 17/4.
\]
The equality follows by multiplying the two elementary rank-one nilpotent terms in \(xE(t)x^{-1}E(-t)\). Its eigenvalues are \(4,1/4\), so it is rationally conjugate within \(S\) to \(D(4)\) (scale one rational eigenbasis vector to make determinant 1). The commutator is a product of two conjugates of \(x^{\pm1}\). Since
\[
 [D(4),E(u/15)]=E(u),
\]
every upper elementary matrix is a product of at most four conjugates of \(x^{\pm1}\); the lower ones are conjugate to upper ones. Any rational determinant-one matrix is a product of at most nine upper/lower elementary matrices by the big-cell factorization in §2 (eight if the top-left entry is nonzero; otherwise first multiply by \(E(1)\)). Thus at most 36 conjugates suffice. \(\square\)

The sentence asserts for all \(x,y\) with \(x^2\ne1\) that \(y\) is one of the finite disjunction of words of lengths at most 36 in conjugates of \(x,x^{-1}\), existentially quantifying the conjugators. In \(H_q\), take \(x=E(q)\) and \(y=E(1)\). All conjugates and products of \(x^{\pm1}\) belong to the proper normal mod-\(q\) congruence kernel, whereas \(y\) does not. This falsifies the sentence for every prime \(q\).

Thus complete reduced representation data through any finite degree bound cannot imply even this fixed rational group sentence. It is a faithful rank-two obstruction; it does not assert that all-degree uniqueness fails to force the sentence.

## 5. Exact logical gap under full uniqueness

For the hypothetical proper \(H\) of the full Springer problem, the reduced degree-two universal scheme is completely controlled by §1. Its semisimple higher-dimensional character points are likewise determined by the multiplicities of the symmetric powers. For any noncentral \(h\in H\), the normal closure of \(h\) has no nontrivial finite-dimensional irreducible representation of the quotient \(H/\langle\!\langle h\rangle\!\rangle\): any such irreducible would pull back to a nontrivial symmetric power of the standard representation of \(H\), whose kernel is contained in the center. This conclusion says the quotient is invisible to finite-dimensional characters, not that the quotient is trivial. Accordingly bounded normal generation or existential closure does not follow merely by interpreting all irreducibles as matrices.

The exact existential transfer needed is one asserting existence in \(H\) of a rational solution of a specific finite system of group equations and inequations known solvable in \(S\). All the scheme rigidity above concerns homomorphisms from \(H\) into external coefficient rings. The opposite-direction statement about the subgroup itself is not supplied by the universal property. The faithful rank-two \(H_q\) family proves that complete reduced schemes in arbitrarily many initial degrees do not automatically solve this logical gap. I found no theorem using **all** degrees of the faithful rational Springer hypothesis to obtain existential closure or the needed specific transfer.


## 6. Upgrade: the **unreduced** representation functors also agree in the bounded-degree countermodel

The reduced qualification in §§2–4 is not actually needed for the comparison between \(H_q\) and \(S\). One can make the elementary extension proof work over arbitrary commutative \(\mathbb Q\)-algebras, including nonreduced and non-Noetherian bases.

**Proposition.** For every commutative unital \(\mathbb Q\)-algebra \(A\), and every \(d<(q-1)/2\), restriction gives a natural bijection
\[
 \operatorname{Hom}(S,\mathrm{GL}_d(A))
 \ \xrightarrow{\sim}\
 \operatorname{Hom}(H_q,\mathrm{GL}_d(A)).
\]
Thus their actual universal coordinate rings in these degrees are isomorphic by Yoneda, not merely their reduced quotients.

**Proof.** Let \(\rho:H_q\to\mathrm{GL}_d(A)\). For every prime ideal \(\mathfrak p\subset A\), pass to the fraction field of \(A/\mathfrak p\) and its algebraic closure. The eigenvalue argument of §2 works over any characteristic-zero algebraically closed field (it uses only roots of unity and finite permutation of eigenvalues). Thus \(T=\rho(E(t))-I\) is nilpotent modulo every prime ideal. Its characteristic polynomial has all coefficients except the leading coefficient in the nilradical of \(A\). Let \(J\) be the ideal generated by these finitely many nilpotent coefficients. Since \(A\) is commutative, \(J^n=0\) for some \(n\). Cayley–Hamilton gives \(T^d\in M_d(J)\), hence \(T^{dn}=0\). Similarly every \(\rho(F(t))-I\) is actually nilpotent over \(A\). This does not assume nilpotence of the entire nilradical.

The finite logarithm series is therefore defined. For any two commuting such unipotents, their nilpotent differences generate a nilpotent ideal in the commutative subalgebra of matrices they generate; the formal identities \(\log(UV)=\log U+\log V\) and \(\exp\log U=U\) apply as finite polynomial identities there. Thus \(X=\log\rho(E(1))\), \(Y=\log\rho(F(1))\) are nilpotent and
\[
 \rho(E(t))=\exp(tX),\qquad \rho(F(t))=\exp(tY)
\]
for all \(t\in R_q\), by the same additivity and rational linearity argument as before.

The big-cell formula now gives a map \(R_{\rm cell}\) on rational big-cell matrices with values in \(\mathrm{GL}_d(A)\). Its multiplication identity can be checked on the Zariski-dense rational parameters for which the matrices and product have top-left unit in \(R_q\), as in §2, **even though \(A\) is not reduced**. Indeed, after clearing rational-function denominators in the polynomial formulas, every entry of the difference of the two sides is a polynomial in rational coordinates with finitely many coefficients in \(A\). Choose a rational basis of the finite-dimensional \(\mathbb Q\)-span of those coefficients; each basis coefficient is a rational polynomial vanishing on the dense set of rational parameters and is therefore zero. This verifies the identity for all rational big-cell pairs and their big-cell products.

Extend to all rational matrices by the same big-cell-translate argument, using rational choices of translates. It gives a homomorphism \(S\to\mathrm{GL}_d(A)\) agreeing on the two elementary \(R_q\)-subgroups and hence on \(H_q\). Uniqueness holds because for representations of \(S\) the same nilpotence/log argument applies (the root parameters now divide by every nonzero integer), and the two values \(\rho(E(1))\), \(\rho(F(1))\) determine every rational elementary matrix, which generate \(S\). The zero base ring has the trivial bijection. All constructions are natural under base-ring homomorphisms. \(\square\)

Thus the bounded-degree countermodel is stronger than merely matching algebraic character varieties or all semisimple representations: it matches every representation functor in those degrees over arbitrary characteristic-zero bases, including all nilpotent infinitesimal deformation parameters. It still fails the rational definable-closure and fixed universal-existential tests of §§3–4. Full uniqueness of \(H\) in every dimension remains a different hypothesis; this argument does not furnish an all-degree counterexample.
