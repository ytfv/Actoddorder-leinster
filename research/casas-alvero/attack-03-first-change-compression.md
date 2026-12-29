# Attack 03 — first-change compression of the rational grid

**Status:** exact implementation of a reduction already proved in Ghosh's v3 preprint; not a proof of the Casas–Alvero conjecture and not a new theorem.

**Primary source:** Soham Ghosh, *A conditional proof of the Casas-Alvero conjecture*, arXiv:2501.09272v3, Theorem 7.1 and Corollary 7.2.

## 1. The reduction

Fix a degree \(n\geq4\), a normalized word
\[
\mathbf j=(j_1,\ldots,j_{n-1}),\qquad j_1=1,
\]
and unused label \(u=n\). Put \(q=n-2\), and define the first-change set
\[
\mathscr B_{\mathbf j}
=\{1\leq h<q:
j_{n-h-1}\notin\{j_{n-h},\ldots,j_{n-1}\}\}.
\]
For every \(\nu\) with \(\nu-1\in\mathscr B_{\mathbf j}\), define
\[
\mathscr F_\nu
=\left\{\mathbf c\in\mathscr G_n:
c_{n-h}=\frac{h+1}{\nu-h}
\text{ for }1\leq h<\nu\right\}.
\]
Ghosh's Theorem 7.1 and Corollary 7.2 prove that, for the fixed word and unused label, the uniform-isolation test in Theorem 5.2 may be restricted from all of \(\mathscr G_n\) to
\[
\bigcup_{\nu-1\in\mathscr B_{\mathbf j}}\mathscr F_\nu.
\]
The sets \(\mathscr F_\nu\) are pairwise disjoint and
\[
|\mathscr F_\nu|=(q-\nu+1)!.
\]
In particular, if \(\mathscr B_{\mathbf j}=\varnothing\), the homogeneous forms
\(\bar f_2,\ldots,\bar f_{n-1}\) have no nonzero common zero: this word is disposed of unconditionally by Corollary 7.2(1).

This is stronger than merely fixing one distinguished coordinate as in Theorem 5.5: it handles arbitrary words and retains every possible first-change index. It is still a reduction of the test set, not an independent proof of the homogeneous common-zero condition.

## 2. Exact indexing for computation

The coefficient grid is
\[
\mathscr G_n=\prod_{i=2}^{n-1}
\left\{\frac{n+1-i}{r}:1\leq r\leq i-1\right\}.
\]
Use zero-based grid indices \(k_i=r_i-1\). The condition defining \(\mathscr F_\nu\) fixes, for each \(1\leq h<\nu\), the component \(i=n-h\) to
\[
r_i=\nu-h,\qquad k_i=\nu-h-1.
\]
All other components retain their full range. The number of remaining independent choices is
\[
\prod_{i=2}^{n-\nu}(i-1)=(n-\nu-1)!=(q-\nu+1)!.
\]

The module grid_reduction.py implements this indexing with exact Fraction values. It also enumerates normalized restricted-growth words, computes \(\mathscr B_{\mathbf j}\), and yields exactly the reduced centres expected by Corollary 7.2. test_grid_reduction.py checks the formula and disjointness for every normalized set-partition word through degree eight.

## 3. What this changes in the local-fibre workflow

The previous local_fibre.sage accepts one full-grid index tuple. The new enumerator supplies only the centre tuples that can obstruct uniform isolation. A future batch driver can therefore:

1. enumerate each normalized word once;
2. discard words with empty \(\mathscr B_{\mathbf j}\), since their homogeneous obstruction is absent;
3. enumerate only \(\mathscr F_\nu\) for \(\nu-1\in\mathscr B_{\mathbf j}\);
4. pass the exact index tuple to local_fibre.sage;
5. retain the separate premise check at \(\mathbf c=\mathbf1\).

The exact local-fibre computation remains equivalent to the homogeneous obstruction by Theorem 5.2. The reduction saves redundant coefficient specializations and identifies which first-change event controls a possible obstruction; it does not by itself lower the underlying algebraic difficulty.

## 4. Small-degree regression checks

For \(n=4\), the normalized word \((1,1,2)\) has \(\mathscr B_{\mathbf j}=\{1\}\), and the only reduced centre is \((3,2)\). The word \((1,2,2)\) has empty first-change set and no reduced centres.

For \(n=5\), the word \((1,1,2,3)\) has \(\mathscr B_{\mathbf j}=\{1,2\}\). Its two slices have sizes
\[
|\mathscr F_2|=2!,\qquad |\mathscr F_3|=1!,
\]
so the reduced test set has three points instead of the six points of \(\mathscr G_5\).

The regression suite checks all restricted-growth words for \(4\leq n\leq8\), verifies the factorial slice counts, and verifies that no centre is duplicated across slices.

## 5. Mathematical status

- **Proved source result:** Theorem 7.1 and Corollary 7.2 of Ghosh v3.
- **Implemented here:** exact enumeration and index conversion for the reduced grid.
- **Not proved here:** absence of homogeneous common zeros for words with nonempty first-change set.
- **Not claimed:** Hypothesis L in any new degree, or the unrestricted Casas–Alvero conjecture.

The next substantive step is to combine the reduced-grid enumeration with a structural analysis of the first-change forms \(\bar\gamma_{n-h}\), rather than merely running the same primary decomposition on fewer parameter points.


## 6. Aggregate size of the reduced test set

Summing over all normalized restricted-growth words (one per set-partition pattern), the exact enumerator gives:

| Degree n | Word patterns | Empty first-change set | Full-grid specializations | Reduced specializations | Reduced/full |
|---:|---:|---:|---:|---:|---:|
| 4 | 5 | 2 | 10 | 3 | 30.0% |
| 5 | 15 | 2 | 90 | 27 | 30.0% |
| 6 | 52 | 2 | 1,248 | 296 | 23.7% |
| 7 | 203 | 2 | 24,360 | 4,549 | 18.7% |
| 8 | 877 | 2 | 631,440 | 96,785 | 15.3% |
| 9 | 4,140 | 2 | 20,865,600 | 2,723,316 | 13.1% |
| 10 | 21,147 | 2 | 852,647,040 | 97,229,499 | 11.4% |

These are exact counts of coefficient specializations over normalized word patterns, not counts of geometrically distinct obstruction systems after all possible automorphisms. The two empty-first-change words are precisely the patterns with all entries \(j_2,\ldots,j_{n-1}\) equal; they are the one- and two-selected-root cases. The table measures the size of the input reduction only and makes no claim about Gröbner or primary-decomposition runtime.


## 7. Combinatorial meaning of the first-change set

There is exactly one element of \(\mathscr B_{\mathbf j}\) for each distinct label among \(j_2,\ldots,j_{n-1}\), other than the terminal label \(j_{n-1}\): it is the last position at which that label occurs. Hence
\[
|\mathscr B_{\mathbf j}|=|\{j_2,\ldots,j_{n-1}\}|-1.
\]
Consequently \(\mathscr B_{\mathbf j}\) is empty exactly when all entries \(j_2,\ldots,j_{n-1}\) are equal. Under restricted-growth normalization there are exactly two such words (the constant word 1 and the word with first entry 1 followed by constant 2s). This identifies precisely which witness patterns are removed by the empty-set clause; all words with at least three selected labels still require further analysis.
