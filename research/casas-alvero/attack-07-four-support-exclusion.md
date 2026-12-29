# Attack 07 — exclude every degree-20 support of size four

**Status:** exact computer-assisted exclusion, with a characteristic-zero-to-finite-characteristic descent lemma. This attack excludes every centred degree-20 Casas–Alvero polynomial having exactly four nonleading nonzero coefficients. It does not use the unverified multiplicity bound \(M\leq6\), and it does not use Massri's degree-20 recycled-root theorem.

## Theorem

Let \(f\in\mathbb C[X]\) be monic of degree 20 and suppose that, after translating a root of its first Hasse derivative to 0,
\[
f(X)=X^{20}+\sum_{m\in S}a_mX^{20-m},
\qquad S\subseteq\{2,\ldots,19\},\quad |S|=4,
\]
with every \(a_m\ne0\). Then \(f\) cannot satisfy the Casas–Alvero condition.

The proof has two parts: a valuation argument showing that any such characteristic-zero polynomial would produce nontrivial Casas–Alvero polynomials over the algebraic closures of several finite fields, and exact finite-field obstructions excluding every possible support reduction.

## 1. The coefficient recurrence

Write \(S=\{m_1<m_2<m_3<m_4\}\), set \(m_0=0\), \(a_{m_0}=1\), and choose a common root \(\theta_k\) of \(f\) and \(H_{20-m_k}f\) for each active derivative order. Since
\[
H_{20-m_k}f(0)=a_{m_k}\ne0,
\]
each \(\theta_k\) is nonzero.

Expanding the Hasse derivative gives the triangular recurrence
\[
a_{m_k}
=-\sum_{i=0}^{k-1}
\binom{20-m_i}{m_k-m_i}
a_{m_i}\theta_k^{m_k-m_i}.
\tag{1}
\]
This recurrence is the only structural input needed below. No distinctness assumption is made about the four witnesses.

## 2. Valuation descent: normalize by a root, not by a witness

The point that repairs the earlier specialization argument is to choose a root of minimum valuation among **all** roots of \(f\), not merely among the four selected witnesses.

First, the witness configuration can be taken algebraic. For a fixed support \(S\), the equations
\[
f(\theta_m)=H_{20-m}f(\theta_m)=0\quad(m\in S)
\]
together with \(a_m\ne0\) and \(\theta_m\ne0\) define a finite-type scheme over \(\mathbb Q\): encode each nonzero condition by adjoining an inverse variable. A complex solution makes this scheme nonempty. Hence its coordinate ring is a nonzero finitely generated \(\mathbb Q\)-algebra; by Zariski's lemma it has a closed point with residue field a number field. We may therefore assume that the coefficients and witnesses are algebraic, and put all roots in a finite splitting field \(K/\mathbb Q\).

**Valuation lemma.** For every rational prime \(p\), the polynomial \(f\) gives a nontrivial degree-20 Casas–Alvero polynomial over the algebraic closure of the residue field at some place of \(K\) above \(p\), whose support is a nonempty subset of
\[
E_p=\{m\in S:p\nmid\binom{20}{m}\}.
\]

**Proof.** Choose a place \(v\mid p\) of \(K\). Among all nonzero roots of \(f\), choose \(\rho\) with minimum \(v\)-valuation. Define
\[
g(X)=\rho^{-20}f(\rho X)
=X^{20}+\sum_{m\in S}b_mX^{20-m},
\qquad b_m=a_m\rho^{-m}.
\]
Every root \(\alpha\) of \(f\) has \(v(\alpha/\rho)\geq0\). Thus all roots of \(g\) lie in the valuation ring, and Vieta's formulas show that every \(b_m\) is integral. The normalized witnesses \(\eta_k=\theta_k/\rho\) are integral as well.

Applying (1) to \(g\), induction gives the stronger divisibility
\[
b_m=\binom{20}{m}c_m
\]
with \(c_m\) integral. Indeed, if this holds for the earlier indices, then
\[
c_{m_k}
=-\sum_{i=0}^{k-1}
\binom{m_k}{m_i}c_{m_i}\eta_k^{m_k-m_i},
\]
because
\[
\binom{20-m_i}{m_k-m_i}\binom{20}{m_i}
=\binom{20}{m_k}\binom{m_k}{m_i}.
\]
The right-hand side is integral.

Reduce \(g\) modulo the maximal ideal. The reduction \(\bar g\) is still monic of degree 20. It retains both roots \(0\) and \(1\): \(f(0)=0\), and \(g(1)=0\) by the choice of \(\rho\). These roots remain distinct in every residue characteristic, so \(\bar g\) cannot be a pure power \((X-c)^{20}\). Its support is therefore nonempty and is contained in \(E_p\), because \(p\mid\binom{20}{m}\) forces \(\bar b_m=0\).

It remains to check the Casas–Alvero conditions after reduction. For an inactive order \(i\), the coefficient of \(X^i\) is zero, so \(H_i\bar g(0)=0\). For an active order \(i=20-m\), if \(\bar b_m=0\), again \(H_i\bar g(0)=0\). If \(\bar b_m\ne0\), the reduced integral witness \(\bar\eta_m\) is a common root of \(\bar g\) and \(H_i\bar g\). Thus every order \(1\leq i\leq19\) has a common root over the algebraic closure of the residue field. This proves the lemma. \(\square\)

This is the crucial bridge: it permits us to test **every possible residual support subset** \(T\subseteq E_p\), rather than guessing which original witness should be normalized to 1.

## 3. Exact obstructions for residual supports of size one and two

Let \(p\) be a prime and suppose a nontrivial degree-20 Casas–Alvero polynomial over \(\overline{\mathbb F}_p\) has residual support \(T\).

For \(T=\{a\}\), normalize the nonzero witness for \(H_{20-a}\) to 1. The derivative equation gives the coefficient \(c_a=-A\), where \(A=\binom{20}{a}\bmod p\); the root equation at 1 then forces \(A=1\). Therefore a singleton support is possible only if
\[
\binom{20}{a}\equiv1\pmod p.
\]

For \(T=\{a,b\}\), \(a<b\), put
\[
A=\binom{20}{a},\quad B=\binom{20}{b},\quad K=\binom ba
\quad\text{in }\mathbb F_p.
\]
Both \(A\) and \(B\) are nonzero because both indices survive the binomial divisibility filter. Normalize the witness for \(H_{20-a}\) to 1. The derivative and root equations give the two coefficients \(-A\) and \(A-1\). If \(y\ne0\) is a witness for \(H_{20-b}\), put \(t=y^{b-a}\) and \(u=y^b\). Then
\[
u=At-A+1,\qquad
(K-A)t=\frac{A-1}{B}-A+1.
\tag{2}
\]
Writing \(h=\gcd(b,b-a)\), the fact that \(t=y^{b-a}\) and \(u=y^b\) also forces
\[
t^{b/h}=u^{(b-a)/h}.
\tag{3}
\]
The checker uses (2)–(3). In the degenerate case \(K-A=0\), it retains the pair whenever (2) is consistent, without attempting the extra power test. Thus a negative result is always a valid exclusion; a positive result may be conservative.

## 4. Exhaustive support sieve

There are \(\binom{18}{4}=3060\) four-element supports in \(\{2,\ldots,19\}\). For each prime, the program enumerates every nonempty subset \(T\) of the indices in \(S\) for which \(p\nmid\binom{20}{m}\). It rejects \(S\) only if **all** such subsets are ruled out by the exact singleton or pair tests. Residual supports of size at least three are conservatively retained at this stage.

The exact survivor counts are:

| Prime | Supports retained |
|---:|---:|
| 2 | 1,240 |
| 5 | 252 |
| 17 | 60 |
| 19 | 4 |

The final four original supports are
\[
\{3,4,10,19\},\quad
\{3,10,16,19\},\quad
\{4,10,17,19\},\quad
\{10,16,17,19\}.
\]

At \(p=13\), the eligible part of each of these supports is respectively
\[
\{3,4,19\},\quad
\{3,16,19\},\quad
\{4,17,19\},\quad
\{16,17,19\}.
\]
For each triple, all singleton and pair residual supports are excluded by the tests above. It is therefore enough to rule out the full triple.

## 5. Exact characteristic-13 certificates for the final triples

For a residual support \(T=\{a,b,c\}\), the singleton and pair cases having been excluded, all three coefficients survive. The witness for \(H_{20-a}\) is nonzero, so normalize it to 1 and call the other two witnesses \(x,y\). No distinctness assumptions are imposed: \(x\) and \(y\) may coincide with 1 or with each other.

The triangular recurrence determines the three coefficients in \(\mathbb F_{13}[x,y]\). Substituting each witness into the polynomial and dividing by its nonzero factor \(\theta^{20-c}\) gives three exact equations
\[
F_1(x,y)=F_2(x,y)=F_3(x,y)=0.
\]
Any common solution would force both
\[
R_{12}(x)=\operatorname{Res}_y(F_1,F_2)=0,\qquad
R_{13}(x)=\operatorname{Res}_y(F_1,F_3)=0.
\]
For each triple, both resultants are nonzero and their gcd in \(\mathbb F_{13}[x]\) is 1:

| Residual support | \(\deg R_{12}\) | \(\deg R_{13}\) | gcd degree |
|---|---:|---:|---:|
| \(\{3,4,19\}\) | 361 | 136 | 0 |
| \(\{3,16,19\}\) | 361 | 352 | 0 |
| \(\{4,17,19\}\) | 361 | 357 | 0 |
| \(\{16,17,19\}\) | 361 | 357 | 0 |

Thus none of the four residual triples has a common solution even over \(\overline{\mathbb F}_{13}\). As an independent exact-elimination cross-check, Gröbner-basis computations over \(\mathbb F_{13}\) return the unit ideal for all four three-equation systems.

## 6. Reproduction and scope

The implementation is [degree20_four_support_descent.py](degree20_four_support_descent.py). Its tests are [test_degree20_four_support_descent.py](test_degree20_four_support_descent.py). With Python 3 and SymPy 1.14.0:

\`\`\`sh
python research/casas-alvero/degree20_four_support_descent.py
python -m unittest discover -s research/casas-alvero -p 'test_degree20_four_support_descent.py' -v
\`\`\`

The regression suite checks all 3,060 supports, every nonempty residual subset in the four pruning primes, the exact singleton/pair conditions, all four characteristic-13 resultant certificates, and the independent Gröbner-basis cross-checks. It also verifies the pair-pruning formula against a separate direct univariate-gcd formulation for all 92 eligible prime/pair combinations across p=2,5,13,17,19.

**Conclusion:** no degree-20 Casas–Alvero polynomial can have exactly four nonleading nonzero coefficients in centred form. This result is independent of the disputed \(M\leq6\) claim and independent of Massri's degree-20 type-2 exclusion. It is a finite computer-assisted exclusion, not a Lean formalisation and not a solution of degree 20.
