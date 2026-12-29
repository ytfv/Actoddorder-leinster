# Degree 20: four-coefficient support frontier

This file records an intermediate exact census for the elementary modular support filter. The stronger follow-on argument in [sparse_four_support.md](sparse_four_support.md) goes further and excludes **all** four-index supports. The resulting current bound is at least five nonleading nonzero coefficients for a nontrivial centered degree-20 Casas–Alvero polynomial.

There are $\binom{18}{4}=3060$ four-element supports in $\{2,\ldots,19\}$. Applying the elementary necessary filter successively at the primes 19, 2, 5, and 17 gives:

| Stage | Remaining supports |
|---|---:|
| Initial | 3060 |
| Modulo 19 | 680 |
| Modulo 2 | 225 |
| Modulo 5 | 31 |
| Modulo 17 | 8 |

The eight intermediate survivors are
$$
\begin{aligned}
&\{2,4,10,19\},\quad \{2,10,16,19\},\\
&\{3,4,10,19\},\quad \{3,10,16,19\},\\
&\{4,10,17,19\},\quad \{4,10,18,19\},\\
&\{10,16,17,19\},\quad \{10,16,18,19\}.
\end{aligned}
$$

These eight are not survivors of the full argument. The stronger two-index compatibility test at $p=17$ reduces them to four cases, and the subsequent reduction at $p=13$ plus exact finite-field gcd certificates excludes those four cases; see [sparse_four_support.md](sparse_four_support.md) and [sparse_four_support.js](sparse_four_support.js).

The simple census is independently reproducible with:

```sh
python3 research/casas-alvero/degree20-four-support-census.py
```

The current four-support exclusion is a finite subclass result, not a degree-20 solution and not a proof of the full conjecture. The next degree-20 support size to attack is five.
