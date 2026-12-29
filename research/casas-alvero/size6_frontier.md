# Degree-20 support-size-six frontier

**Status:** Exact necessary-condition census, now followed by corrected local exclusions of all nine H2-unit supports and the direct p=13 three-index case. Four named hard supports remain; this is not a degree-20 solution.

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

The fourteen supports above are the initial necessary-condition frontier. The direct p=13 triple exclusion and the corrected H2-unit calculation below leave four named hard configurations A--D, detailed in [degree20_six_support_checkpoint.md](degree20_six_support_checkpoint.md).


## Additional exact exclusion: at most two nonzero witness values

For each of the 14 supports, normalize \(r_{19}=1\). The other five support-index witnesses cannot all equal 1 (the exact all-1 obstruction values are nonzero). If they take at most two distinct values, they must lie in \(\{1,x\}\) for some \(x\), and a nonempty subset of the five is assigned \(x\).

The script [size6_two_value.py](size6_two_value.py) checks all \(14\cdot31=434\) nonempty assignments. For each it forms the integer polynomials \(F(x)=f(1)\) and \(J(x)=f(x)\), then finds a prime for which both degrees are preserved and their reductions are coprime. This proves no such assignment can occur over characteristic zero. The certificate primes are 1009 for 433 assignments and 1013 for the remaining one.

Therefore the five remaining support-index witnesses cannot all lie in \(\{1,x\}\) for any single value \(x\). Equivalently, at least **two distinct values other than 1** must occur among those five witnesses. The argument does not prove three distinct non-1 values; that stronger statement would be an overcount. This is a stronger local restriction, but it does not yet eliminate the 14 supports.


## Independent H2-unit Hensel exclusion (29 December 2026)

The older [size6_h2_unit_exclusion.py](size6_h2_unit_exclusion.py) remains exploratory: it omits the first Hensel corrections and is not an exclusion certificate. The corrected independent audit is [degree20_six_support_h2unit_hensel_audit.py](degree20_six_support_h2unit_hensel_audit.py), with its derivation in [degree20_six_support_h2unit_hensel_audit.md](degree20_six_support_h2unit_hensel_audit.md).

The simple-root correction is
\[
\delta(z)=\gamma z(z-1),\qquad
\gamma=\frac{A_3(0)-A_2(0)}{17A_2(0)}\pmod{19}.
\]
It changes the second-order equation to
\[
Q_G(r)+\gamma\sum_i E_i r_i^2=0,
\]
using the first-order relation \(E\cdot r=0\). Exact enumeration in \(\mathbb F_{19^8}\), together with the two-value witness exclusion from [size6_two_value.py](size6_two_value.py), gives no corrected-quadratic patterns in seven supports. The two remaining supports each have 16 patterns; their cubic residuals are \(z(z^2-3)\) and \(14\), respectively, and are nonzero. On these forced coordinate subspaces, the terms involving the next root correction vanish. Thus all nine H2-unit supports are excluded under the stated p=19 root-fibre and two-value hypotheses.

Together with the direct characteristic-13 three-index exclusion, this reduces the initial fourteen-support frontier to the four hard configurations A--D in [degree20_six_support_checkpoint.md](degree20_six_support_checkpoint.md). The other four cases retain separate valuation and applicability proof obligations. This is not a degree-20 proof or a solution of the unrestricted conjecture.
