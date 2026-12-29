# Degree-20 support-size-six frontier

**Status:** Exact necessary-condition census. It is not an exclusion of the 14 supports and not a degree-20 solution.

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
