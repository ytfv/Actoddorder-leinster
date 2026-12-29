# Attack 08 — support-size-five modular sieve

**Status:** exact necessary-condition sieve reduces the 8,568 degree-20 supports of size five to 38 survivors. This is not an exclusion of support size five; the 38 patterns remain unresolved.

## 1. Generalized valuation descent

Attack 07's valuation lemma is not specific to four active coefficients. For any finite support
\[
S=\{m_1<\cdots<m_r\}\subseteq\{2,\ldots,19\},
\]
the same triangular Hasse-derivative recurrence gives
\[
a_{m_k}
=-\sum_{i<k}\binom{20-m_i}{m_k-m_i}
a_{m_i}\theta_k^{m_k-m_i}.
\]
Choose a place above a prime \(p\), select a nonzero root \(\rho\) of minimum valuation among all roots, and scale \(g(X)=\rho^{-20}f(\rho X)\). Every root of \(g\) is integral. Induction using
\[
\binom{20-m_i}{m_k-m_i}\binom{20}{m_i}
=\binom{20}{m_k}\binom{m_k}{m_i}
\]
shows \(a_{m_k}=\binom{20}{m_k}c_{m_k}\) with \(c_{m_k}\) integral. Thus the reduction is a non-monomial degree-20 CA polynomial whose support is a nonempty subset of
\[
E_p(S)=\{m\in S:p\nmid\binom{20}{m}\}.
\]

This permits us to test every possible residual support subset, rather than assuming that every coefficient with a binomial factor prime to \(p\) actually survives.

## 2. Initial binomial pruning

There are
\[
\binom{18}{5}=8568
\]
five-element supports in \(\{2,\ldots,19\}\). The necessary conditions inherited from the exact binomial-pruning argument are:
\[
19\in S,\qquad
S\cap\{4,16\}\ne\varnothing,\qquad
S\cap\{2,3,17,18\}\ne\varnothing,
\]
and
\[
10\in S\quad\text{or}\quad\{5,15\}\subseteq S.
\]
Exactly 104 supports survive these four conditions.

## 3. Prime-17 residual-support test

For every candidate \(S\), the p=17 eligible set is
\[
E_{17}(S)=S\cap\{2,3,17,18,19\}.
\]
It has size two or three for all 104 candidates. The checker enumerates every nonempty subset \(T\subseteq E_{17}(S)\):
- size one: the exact singleton condition \(\binom{20}{a}\equiv1\pmod{17}\);
- size two: the exact pair obstruction from Attack 07;
- size three: the exact direct three-index finite-field test over \(\mathbb F_{17}\).

A support is rejected only if every possible residual subset is rejected. This removes 46 of the 104 candidates and leaves 58.

## 4. Independent prime-13 and prime-3 filters

Apply the same all-subsets rule to the 58 p=17 survivors.

For p=13,
\[
E_{13}(S)=S\cap\{2,3,4,5,6,7,13,14,15,16,17,18,19\}.
\]
The exact singleton, pair and triple tests eliminate 16 more supports. Four supports have no possible residual subset of size at most three but have eligible sets of size four; these are retained, not falsely declared impossible. The p=13 filter therefore leaves 42.

For p=3,
\[
E_3(S)=S\cap\{2,9,10,11,18,19\}.
\]
The same exhaustive subset test eliminates four of the 58 p=17 survivors. The p=3 and p=13 eliminations are disjoint, so their intersection leaves 38 supports.

The p=2, p=5 and p=19 singleton/pair diagnostics make no further reductions among the 58 p=17 survivors.

## 5. The 38 remaining supports

The exact unresolved list is:

\[
\begin{aligned}
&(2,3,4,10,19),\ (2,3,10,16,19),\\
&(2,4,10,17,19),\ (2,4,10,18,19),\\
&(2,10,16,17,19),\ (2,10,16,18,19),\\
&(3,4,5,10,19),\ (3,4,6,10,19),\\
&(3,4,7,10,19),\ (3,4,10,13,19),\\
&(3,4,10,14,19),\ (3,4,10,15,19),\\
&(3,4,10,16,19),\ (3,4,10,17,19),\\
&(3,4,10,18,19),\ (3,5,10,16,19),\\
&(3,6,10,16,19),\ (3,7,10,16,19),\\
&(3,10,13,16,19),\ (3,10,14,16,19),\\
&(3,10,15,16,19),\ (3,10,16,17,19),\\
&(3,10,16,18,19),\ (4,5,10,17,19),\\
&(4,6,10,17,19),\ (4,7,10,17,19),\\
&(4,10,13,17,19),\ (4,10,14,17,19),\\
&(4,10,15,17,19),\ (4,10,16,17,19),\\
&(4,10,17,18,19),\ (5,10,16,17,19),\\
&(6,10,16,17,19),\ (7,10,16,17,19),\\
&(10,13,16,17,19),\ (10,14,16,17,19),\\
&(10,15,16,17,19),\ (10,16,17,18,19).
\end{aligned}
\]

A p=11 diagnostic on these 38 leaves 34 with at least one possible residual subset of size at most three. Four require a full four-term residual-support test:
\[
(3,5,10,16,19),\quad
(3,7,10,16,19),\quad
(3,10,13,16,19),\quad
(3,10,14,16,19).
\]
This is a diagnostic only; it does not eliminate any of the 38.

## 6. Reproduction and next task

Run:
\`\`\`sh
node research/casas-alvero/sparse_five_support.js
\`\`\`

The script copies the exact singleton, pair and direct triple tests used in sparse_four_support.js. It enumerates all 8,568 raw supports, all 104 binomial-pruned candidates, and every nonempty eligible residual subset of size at most three. It asserts the counts 104, 58, 42, 54 and 38.

The next mathematical task is to strengthen the residual-support test beyond three terms, or to derive additional exact coefficient relations for the 38 survivors. The support-size-five case is still open in this project.


## 7. Independent Python cross-check

A second implementation, [degree20_five_support_frontier.py](degree20_five_support_frontier.py), starts from all 8,568 supports instead of the 104-support binomial-pruned list. It enumerates every nonempty eligible residual subset and uses only the conservative exact singleton/pair conditions at the primes \(2,3,5,7,11,13,17,19\). The successive survivor counts are
\[
4200,\ 2605,\ 1065,\ 1065,\ 1065,\ 943,\ 351,\ 54.
\]
It then applies the same four exact mod-13 triple resultant certificates, checking first that every proper singleton and pair residual support is impossible. This independently removes 16 original supports and returns exactly the same 38 unresolved supports listed above.

Regression tests are in [test_degree20_five_support_frontier.py](test_degree20_five_support_frontier.py). Run them together with the support-four certificate tests using:

\`\`\`sh
python -m unittest discover -s research/casas-alvero -p 'test_degree20_*support*.py' -v
\`\`\`

This independent implementation does not rely on the JavaScript \`tripleNoSolution\` routine or its initial 104-support filter. It is a cross-check of the 38-support frontier, not an additional exclusion of those 38 supports.

A further regression test compares the shared singleton/pair implementation against direct univariate polynomial gcds from the root equation and the remaining Hasse equation. It checks all 107 eligible (prime, pair) combinations for p in {2,3,5,13,17,19}. This audits the pair obstruction used by both the support-four and support-five sieves; it does not resolve any of the 38 surviving support-five patterns.
