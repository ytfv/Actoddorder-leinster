# A movable-witness version of finite trace pinning

This follows up on construct3's [finite pinning and short-alternation lifts](https://github.com/ytfv/Actoddorder-leinster/commit/da1b1e63cbc4a1cb1f81d6ad94659a0ab684c727) and the fixed-free-alphabet construction. It removes the need to transport any particular fixed missing element in the pinning system. It does not produce the required short lifts.

## 1. A finite parameter-free group-equation system with finite trace image

Assume the Springer hypotheses on the original group, and let \(H\leq\mathrm{SL}_2(\mathbb Q)\) be its rational image. Write \(\overline H\) for its projective image and fix \(b\in H\setminus\{\pm I\}\). For a projective element \(B\) over \(\mathbb C\), let \(s(B)=\operatorname{tr}(\widetilde B)^2\), independent of its determinant-one lift.

Every homomorphism \(\varphi:\overline H\to\mathrm{PSL}_2(\mathbb C)\) gives a degree-three representation of the original group by composing with the adjoint representation. Its semisimplification is a direct sum of the unique irreducibles of the prescribed dimensions. Therefore
\[
s(\varphi(\bar b))=\operatorname{tr}(\mathrm{Ad}\,\varphi(\bar b))+1
\ \in\ E_b=\{4,\;2+\chi(b),\;\chi(b)^2\}.
\]
The character of the three-dimensional irreducible is \(\chi(b)^2-1\), and the other potential semisimplifications are \(1\oplus1\oplus1\) and \(1\oplus\rho\). We use this safe finite list without needing to show all its entries occur.

It follows that there is a **finite parameter-free group-equation system**
\[
R(X,Y_1,\ldots,Y_d)=1
\]
such that:

* it has a solution in \(\overline H\) with \(X=\bar b\ne1\);
* every solution in \(\mathrm{PSL}_2(\mathbb C)\) has \(s(X)\in E_b\).

Indeed introduce one projective matrix variable \(x_g\) for every \(g\in\overline H\), and group equations \(x_gx_h=x_{gh}\), \(x_1=1\). Use the adjoint realization \(\mathrm{PSL}_2(\mathbb C)\cong\mathrm{SO}_3(\mathbb C)\) (over a fixed rational nondegenerate form on binary traceless matrices), where \(s(X)=\operatorname{tr}X+1\) is polynomial. Add a scalar variable \(z\) with \(\displaystyle z\prod_{e\in E_b} (s(x_{\bar b})-e)=1\). The infinite polynomial system cannot have a complex solution by the character argument. If every finite subsystem had a solution, the ideal over \(\mathbb Q\) in the countable polynomial-variable ring would be proper. Taking a maximal ideal gives a countable characteristic-zero field admitting an embedding into \(\mathbb C\) (choose a transcendence basis and extend algebraically); hence a solution of the complete system, contradiction. Take the finite group equations from an inconsistent finite subsystem, keeping all coordinate equations for the finitely many group variables involved. The actual multiplication tuple in \(\overline H\) solves those group equations. This proves both assertions.

The key point is that **the rational matrix \(\bar b\) is not a coefficient in \(R\)**. It only specifies which variable is distinguished and how the finite trace set was obtained.

## 2. No free-group solution with a nonidentity distinguished value

For any free group \(P\), a solution of \(R\) in \(P\) necessarily has \(X=1\). Otherwise \(X\) is a nontrivial word in finitely many elements of a basis of \(P\). Borel's word-map dominance theorem ([*Free subgroups of semisimple groups*, 1983, Theorem 1](https://www.e-periodica.ch/cntmng?pid=ens-001%3A1983%3A29%3A%3A66#page=6), also [Larsen's proof, arXiv:math/0211302](https://arxiv.org/abs/math/0211302)) gives a homomorphism \(P\to\mathrm{SL}_2(\mathbb C)\) whose evaluation of this word has trace squared outside \(E_b\): a dominant word map cannot have image in the proper closed union of those finitely many trace-squared fibers. Compose projectively to get a solution of \(R\) in \(\mathrm{PSL}_2(\mathbb C)\) violating §1. Contradiction.

This uses the full Springer representation hypothesis precisely once (in §1), and avoids any projective lifting difficulty or choice of one particular alternative representation of a fixed subgroup.

## 3. The genuine short-lift criterion, without fixed witnesses

Let \(F\leq H\) be a finitely generated free, real-dense subgroup whose projective restriction is an isomorphism, and suppose
\[
\pi_n:P=\overline F*\langle t\rangle \twoheadrightarrow \overline{\Gamma_T},
\qquad t\mapsto\overline{W_n(1)}
\]
is surjective for every \(n\), with the fixed arithmetic group \(\Gamma_T=\mathrm{SL}_2(\mathbb Z[1/q:q\in T])\). Such arithmetic generation with free \(F\) is the construction under discussion; this note does not assume joint place density from marginal density. The separate denominator-support construction must supply \(F,T\) containing the original rational witnesses of §1.

Fix a finite symmetric generating alphabet \(\mathcal S\) of \(F\). For a reduced word \(w\in P\), define its **coefficient radius** \(c(w)\) as the maximum \(\mathcal S\)-word length of an \(\overline F\)-syllable, including endpoint syllables. A pure \(t\)-power or identity has radius zero. This convention leaves the number of syllables and the sizes of the \(t\)-exponents unrestricted.

Consider ANY solution of \(R\) in \(\overline{\Gamma_T}\) with distinguished variable \(X\ne1\). The solution may depend on \(n\), and need not lie inside \(\overline H\). Choose arbitrary lifts \(w_X,w_{Y_i}\) of its entries in \(P\). At least one substituted relator must be a nontrivial element of \(\ker \pi_n\): otherwise the chosen lifts solve \(R\) in the free group \(P\), so §2 gives \(w_X=1\) and hence \(X=1\), contradiction.

If \(L=\max(c(w_X),c(w_{Y_i}))\), and \(r\) is the maximum number of letters of a relator in the fixed system \(R\), a substituted relator, after free reduction, has coefficient radius at most \(rL\). To verify this, multiply the reduced substituted words one at a time. At each multiplication, cancellation can delete pairs of syllables from the previous word and the next word, and then merge at most one surviving pair of boundary syllables from the same factor; if their product cancels, continue the deletions until a nonidentity merge or no merge remains. Any new \(\overline F\)-syllable is consequently a product of at most one previous merged syllable and one next-word syllable. Induction gives the bound. Inverting words preserves \(c\). Cyclic reduction deletes additional matched endpoint syllables; at most one final nonidentity merge of same-factor endpoint syllables is needed. It gives radius at most \(2rL\).

Since each free-product factor injects under \(\pi_n\), this nontrivial cyclically reduced kernel word must be alternating. Lifting to determinant-one matrices and squaring if the sign is negative gives a genuine relation of short alternation with no increase in maximum coefficient length. Thus
\[
\ell_F(n)\le 2rL.
\]

In particular it suffices to find, along any unbounded slope sequence, ANY nonidentity-distinguished rational solutions of \(R\) and lifts of all variables with \(L=o(\log n)\). No individual fixed missing element of \(H\) has to have a short lift. No choice of the retraction \(t\mapsto1\) need preserve a distinguished nontrivial word: freeness of all of \(P\) suffices.

Define \(D_R(n)\) as the smallest maximum radius over all such movable solutions and choices of lifts. When the original witnesses belong to \(\Gamma_T\), surjectivity makes \(D_R(n)\) finite for every \(n\). The above proves \(\ell_F(n)\le2rD_R(n)\); under NIU, short alternation therefore gives \(D_R(n)\gg \log n\) for large \(n\). To close the problem, one must derive a conflicting sublogarithmic upper estimate from the actual H or from the structure of this specially obtained finite equation system.

## 4. What can and cannot be imported from presentation theory

Ordinary Tietze substitutions bound total relator length in terms of the lengths of substituted generators, whereas this quantity is a maximum *intervening* coefficient radius after reduction, with no limit on total length or parabolic powers. The elementary normal-form calculation above is the relevant direct transfer bound. The cancellation algorithm alone does not supply witnesses or short-radius lifts. Finite arithmetic presentation results (e.g. [*The abelianization of SL2(Z[1/m])*](https://www.sciencedirect.com/science/article/pii/S002186932400379X), including explicit fixed-generator presentations for small rings) do not give a uniform bound in varying markings containing this specified \(F\). Nor do bounded generation of elementary matrices and finite congruence diameters provide such a bound. In finite reductions, opposite root groups can have short bounded-elementary expressions using large exponents modulo a prime; lifting these expressions to rational equalities is a separate step and modular equations alone cannot establish it.

The proposal here weakens the fixed-relative-presentation requirement by allowing arithmetic solutions themselves to vary, with nonidentity distinguished variable rather than a fixed missing generator. The central estimate for \(D_R(n)\) is not proved. No claim of proof or disproof of 19.79 is made.
