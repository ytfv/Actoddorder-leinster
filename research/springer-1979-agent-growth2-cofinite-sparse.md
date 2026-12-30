# Springer 19.79: arbitrarily sparse height growth with cofinite joint density

**Scope.** This is an exact obstruction, not a counterexample to Springer. The constructed subgroup is free and has abundant finite-dimensional representations and finite quotients. It is discrete at one deliberately omitted prime. All-word NIU and all estimates below are unconditional. In particular, no lower bound on the rational height exponent can follow just from cofinite joint local density, real density, Zariski density, or finite-adelic discreteness.

## Theorem

Fix a prime \(q\) and a real number \(\epsilon>0\). There exists a countable free subgroup \(F\leq SL_2(\mathbb Q)\) of infinite rank with the following properties:

1. For the restricted product away from \(q\), including the archimedean place, the diagonal image of \(F\) is dense in
   \[
   SL_2(\mathbb R)\times\prod_{p\ne q}' SL_2(\mathbb Q_p).
   \]
2. The projection of \(F\) into \(SL_2(\mathbb Q_q)\) is discrete, and \(F\cap SL_2(\mathbb Z_q)=1\). Hence \(F\cap SL_2(\mathbb Z)=1\), and \(F\) is discrete in the full finite adeles.
3. \(F\) has no nonidentity unipotents.
4. With the primitive rational matrix height \(\operatorname{ht}(g)=\max(d,\max_{ij}|A_{ij}|)\) for \(g=A/d\), \(d\) the least positive common denominator,
   \[
   \#\{f\in F:\operatorname{ht}(f)\le T\}\ll_\epsilon T^\epsilon
   \]
   (the implicit constant can in fact be bounded numerically by choosing the weights below appropriately).

The density conclusion alone, without the quantitative height control, is closely related to Breuillard--Gelander, *A topological Tits alternative*, Ann. Math. **166** (2007), Proposition 1.7 (https://annals.math.princeton.edu/wp-content/uploads/annals-v166-n2-p04.pdf). Here we give direct elementary construction for \(SL_2(\mathbb Q)\) which controls the omitted-prime norm of every reduced word. We neither use countable generic rational specialization nor presume an all-word freeness test.

## Elementary approximation away from q

Every basic open set in the restricted product contains a rational determinant-one matrix. For completeness, let \(P\) be the finite set of specified finite primes other than \(q\); integrality is imposed at all unspecified finite primes. First approximate the finitely many target matrices by matrices whose lower-left entry is nonzero, over each local field. A common three-factor Gauss decomposition
\[
\begin{pmatrix}a&b\\c&d\end{pmatrix}
=E((a-1)/c)\,F(c)\,E((d-1)/c),\qquad c\ne0,
\]
where \(E(x)=I+xe_{12}\), \(F(x)=I+xe_{21}\), reduces the approximation to three scalar tuples. The localization \(\mathbb Z[1/(q\prod_{p\in P}p)]\) is dense diagonally in \(\mathbb R\times\prod_{p\in P}\mathbb Q_p\). In fact choose an integer \(D_0\) supported on \(P\) clearing the given local denominators, and approximate by \(m/(D_0q^n)\). At each \(p\in P\), the prescribed congruence of \(m\) has a fixed modulus (depending on desired precision and \(D_0\), not \(n\)); CRT gives an arithmetic progression of \(m\)'s with fixed spacing. As \(n\) increases, choosing the appropriate \(m\) in this progression approximates the real target arbitrarily closely. Each scalar is integral outside \(P\cup\{q\}\), so the same holds for the product of elementary matrices.

Enumerate a countable basis of the restricted product away from \(q\), and take one rational target \(h_i\) in each basic open set \(\mathcal O_i\).

## Omitted-prime ping-pong with arbitrary weights

Equip \(\mathbb P^1(\mathbb Q_q)\) with the usual projective metric
\[
 d_q([v],[w])=\frac{|\det(v,w)|_q}{\|v\|_q\|w\|_q},\qquad
 \|(v_1,v_2)\|_q=\max(|v_1|_q,|v_2|_q).
\]
Choose countably many pairwise disjoint small open-and-closed balls, all contained in a fixed proper open affine subset of the projective line. For example the affine balls \(q^k+q^{k+1}\mathbb Z_q\), \(k=1,2,\ldots\), suffice.

For every \(i\), designate two of the balls \(B_i^+\), \(B_i^-\) and choose rational directions \(\alpha_i\in B_i^+\), \(\beta_i\in B_i^-\) so that \(h_i\beta_i\ne\alpha_i\). This is possible by density of rational directions and because each ball contains infinitely many of them. Let \(a_i,b_i\in\mathbb Z^2\) be primitive integer columns in the two directions. Both have q-norm 1. For a primitive column \(a\), write
\[
 \ell_a(v)=\det(a,v),\qquad N_a=a\ell_a.
\]
Then \(N_a\) is an integral matrix, trace 0, \(N_a^2=0\), and \(\det(I+sN_a)=1\) for all rational \(s\).

Choose an integer \(M_i\ne0\) divisible by sufficiently high powers of the finitely many finite primes mentioned in \(\mathcal O_i\), and set \(s_{i,n}=M_i/q^n\). Define the rational matrices
\[
 g_{i,n}=(I+s_{i,n}N_{a_i})h_i(I+s_{i,n}N_{b_i}).
\]
For large enough \(n\) these are in \(\mathcal O_i\): the factors converge to the identity at the real place; at each specified \(p\ne q\), the \(p\)-valuation of \(s_{i,n}\) is fixed and can be chosen large enough via \(M_i\); at every unspecified \(p\ne q\) the factors are integral. This does not assert convergence outside \(q\) as \(n\to\infty\) at fixed \(M_i\), only membership in the chosen basic open set.

At \(q\), put \(s=s_{i,n}\). The dominant term of the matrix expansion is
\[
 s^2N_{a_i}h_iN_{b_i}
 =s^2\ell_{a_i}(h_i b_i)\,a_i\ell_{b_i}.
\]
Its coefficient \(\ell_{a_i}(h_i b_i)\) is nonzero by the choice of the directions. The other terms have operator norm \(O_i(\max(1,|s|_q))\). If \([v]\notin B_i^-\), then \(|\ell_{b_i}(v)|_q\ge c_i\|v\|_q\) for some \(c_i>0\): this follows directly from the projective metric, since \(B_i^-\) is an open neighborhood of \([b_i]\) and \(\|b_i\|_q=1\). Hence the leading term dominates the errors uniformly over all these inputs as \(n\to\infty\); more precisely their norm ratio is \(O_i(|s|_q^{-1})\). The ultrametric inequality gives exact dominance for large \(n\), and the output direction approaches \([a_i]\) uniformly. The inverse has the same property with the roles swapped, as its dominant term is \(s^2N_{b_i}h_i^{-1}N_{a_i}\), also nonzero.

Consequently, for **any independently specified weight** \(L_i>0\), take \(n_i\) large enough, and put \(g_i=g_{i,n_i}\), so that both:
\[
\begin{array}{ll}
[v]\notin B_i^-:
 & [g_i v]\in B_i^+,\ \|g_i v\|_q\ge q^{L_i}\|v\|_q,\\
[v]\notin B_i^+:
 & [g_i^{-1}v]\in B_i^-,\ \|g_i^{-1}v\|_q\ge q^{L_i}\|v\|_q.
\end{array}
\]
Here we used only quantitative rank-one matrix multiplication, and retain \(g_i\in\mathcal O_i\).

Choose a fixed nonzero vector \(v_0\) outside the union of all the designated balls, which is possible because the balls were placed in a proper affine subset. For any nonempty reduced word
\[
 w=g_{i_1}^{\sigma_1}\cdots g_{i_m}^{\sigma_m},
 \qquad \sigma_j\in\{+1,-1\},
\]
apply the letters from right to left to \(v_0\). The current direction is always in the attracting ball of the preceding letter and hence outside the repelling ball of the next, because the balls are pairwise disjoint and the word is reduced. The inequalities multiply:
\[
 \|w\|_q\ge\frac{\|w v_0\|_q}{\|v_0\|_q}\ge q^{\sum_{j=1}^m L_{i_j}}.
\]
This is an all-word statement. In particular the generators freely generate a countable free group \(F\), and every generator belongs to its designated open set, proving the required joint density away from \(q\).

Taking all \(L_i>0\), with \(\inf_i L_i>0\), gives \(F\cap SL_2(\mathbb Z_q)=1\). Thus \(F\) is a discrete subgroup of \(SL_2(\mathbb Q_q)\). To see NIU directly, write a nontrivial element as a conjugate of a cyclically reduced nonempty word. Powers of that word have q-norm tending to infinity by the same inequality. But for a nonidentity unipotent \(u=I+N\), \(N^2=0\), the powers are \(I+kN\) for integers \(k\), which have uniformly bounded q-norm. Rational conjugation changes norms only by a fixed multiplicative factor. This excludes unipotents without any appeal to the Wang bridge.

## Arbitrarily small exponent

For \(g=A/d\) rational, \(\|g\|_q\le d\le \operatorname{ht}(g)\), as the numerator entries are integers. Thus every word of height at most \(T\) has \(q^{\sum L_{i_j}}\le T\).

Choose \(L_i\) to be positive integers growing sufficiently fast that
\[
 \sum_i 2q^{-\epsilon L_i}\le\frac12.
\]
The weighted sum over all (including unreduced) words in the alphabet \(g_i^{\pm1}\), including the empty word, is at most
\[
 \sum_{m\ge0}\Big(\sum_i2q^{-\epsilon L_i}\Big)^m\le2.
\]
Each reduced word with height at most \(T\) contributes at least \(T^{-\epsilon}\) to that weighted sum, and its group element is distinct. Therefore \(N_F(T)\le 2T^\epsilon\).

## Consequence for the Springer height programme

This gives **arbitrarily small positive height exponents despite full simultaneous density at every completion except a single finite place**, already with trivial integral section. The example is stronger than finite-list weak approximation examples: it is jointly dense in the entire restricted product away from one prime, not merely each factor separately. In particular a theorem relying only on cofinite joint local density (the finite-core feature established in the finite-adelically discrete branch), and a hope that this forces an exponent greater than 2, cannot work. Even an exponent bounded below by any fixed positive constant fails.

There are two essential distinctions from a genuine Springer candidate. First the omitted place \(q\) is discrete, not dense; a Springer candidate is dense at every prime. Second \(F\) is free and therefore has many finite quotients and flexible finite-dimensional characters, unlike Springer. The proof does not provide a VIable route to remove either distinction. The arithmetic height-growth central gap is still open.
