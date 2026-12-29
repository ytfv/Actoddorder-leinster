# Degree-20 support-size-six frontier

**Status:** Exact necessary-condition census plus a group-diagonal Hensel exclusion of the nine H2-unit supports. Five H2-degenerate supports remain before the separate characteristic-13 and case-specific reductions; this is not a degree-20 solution.

After the size-five candidate proof in [sparse_five_support.md](sparse_five_support.md), support size six is the next case. There are
\[
\binom{18}{6}=18564
\]
six-element supports in \(\{2,\ldots,19\}\).

The same universal Lucas/binomial pruning and exact two-index finite-field gcd test, at \(p=2,3,5,11,13,17,19\), leaves 348 supports. The \(p=19\) simple-root Hensel argument still forces every support-index witness to reduce to 1. Applying the corresponding all-unit first-order recurrence and the necessary condition
\[
\sum_{m\in S\setminus\{19\}}m b_m\equiv1\pmod{19}
\]
leaves 14 supports:
\[
\begin{aligned}
&(2,3,4,10,12,19),\quad (2,4,10,12,18,19),\\
&(2,4,10,17,18,19),\quad (3,4,5,10,13,19),\\
&(3,4,9,10,12,19),\quad (3,4,10,12,15,19),\\
&(3,4,10,13,18,19),\quad (3,6,10,16,17,19),\\
&(3,7,9,10,16,19),\quad (4,10,16,17,18,19),\\
&(6,10,15,16,17,19),\quad (7,8,10,16,17,19),\\
&(9,10,15,16,17,19),\quad (10,12,13,16,17,19).
\end{aligned}
\]

The census is implemented in [size6_filter.js](size6_filter.js) and independently in [size6_filter.py](size6_filter.py). Both assert the exact total, first-stage count, and final ordered list. The GitHub Actions workflow runs both implementations.

The next mathematical step is to exploit the structure of the 14 supports, especially their reductions at 13 and 17, and then extend the \(19\)-adic Taylor/Newton analysis without assuming that distinct witnesses have identical higher-order lifts.


## Additional exact exclusion: at most two nonzero witness values

For each of the 14 supports, normalize \(r_{19}=1\). The other five support-index witnesses cannot all equal 1 (the exact all-1 obstruction values are nonzero). If they take at most two distinct values, they must lie in \(\{1,x\}\) for some \(x\), and a nonempty subset of the five is assigned \(x\).

The script [size6_two_value.py](size6_two_value.py) checks all \(14\cdot31=434\) nonempty assignments. For each it forms the integer polynomials \(F(x)=f(1)\) and \(J(x)=f(x)\), then finds a prime for which both degrees are preserved and their reductions are coprime. This proves no such assignment can occur over characteristic zero. The certificate primes are 1009 for 433 assignments and 1013 for the remaining one.

Therefore the five remaining support-index witnesses cannot all lie in \(\{1,x\}\) for any single value \(x\). Equivalently, at least **two distinct values other than 1** must occur among those five witnesses. The argument does not prove three distinct non-1 values; that stronger statement would be an overcount. This is a stronger local restriction, but it does not yet eliminate the 14 supports.


## H2-unit support exclusion via group-diagonal Hensel invariance

The nine supports with \(H_2(1)/19\ne0\) are excluded by [size6_h2_unit_exclusion.py](size6_h2_unit_exclusion.py), using the group-diagonal Hensel lemma recorded in [size6_group_diagonal_hensel_lemma.md](size6_group_diagonal_hensel_lemma.md).

After centering at the derivative-one witness and scaling a minimum-valuation nonzero witness shift to \(\pi\), the common root equation has reduced polynomial
\[
20Z^2(Z^{17}-1).
\]
Its nonzero roots are simple. Hence two witness shifts with the same nonzero \(\mu_{17}\) residue have the same full Hensel lift. A zero leading residue is an exact zero: if a nonzero shift had higher valuation, the \(19A_2(U)U^2\) term would have uniquely minimal valuation. Thus every actual witness vector lies in the group-diagonal subspace determined by its leading residue pattern.

The script enumerates all active leading-residue patterns and checks the first nonzero homogeneous component of \(G=f(1)/19\) restricted to each corresponding subspace. Where the quadratic restriction vanishes identically (the two cubic subcases), it checks the cubic restriction instead. Since all higher corrections remain in the same subspace, they cannot restore a lower-degree term or cancel the first nonzero restricted component. The exhaustive finite-field checks are over \(\mathbb F_{19^8}\).

The exclusion uses the separate [size6_two_value.py](size6_two_value.py) result that at least two distinct non-1 witness values occur among the five non-19 witnesses. It is conditional on the documented p-adic algebraic-realization/normalization bridge. The five supports with \(H_2(1)/19=0\) are not covered.
