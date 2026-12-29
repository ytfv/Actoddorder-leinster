# Degree 20: four-coefficient support frontier

The existing modular support filter can be applied to all four-element supports, not just supports of size at most three. The exact enumeration is implemented in [degree20-four-support-census.py](degree20-four-support-census.py).

There are $\binom{18}{4}=3060$ four-element supports in $\{2,\ldots,19\}$. Applying the necessary filter successively at the primes already used by the Lean small-support certificate gives:

| Stage | Remaining supports |
|---|---:|
| Initial | 3060 |
| Modulo 19 | 680 |
| Modulo 2 | 225 |
| Modulo 5 | 31 |
| Modulo 17 | 8 |

The eight survivors are
$$
\begin{aligned}
&\{2,4,10,19\},\quad \{2,10,16,19\},\\
&\{3,4,10,19\},\quad \{3,10,16,19\},\\
&\{4,10,17,19\},\quad \{4,10,18,19\},\\
&\{10,16,17,19\},\quad \{10,16,18,19\}.
\end{aligned}
$$

This is a necessary-condition census only. It does not assert that any of the eight supports is realizable, and it does not exclude them. The next concrete target is to add a further prime or a stronger witness relation that eliminates these eight cases, or to derive exact equations for one of them and show that its witness system has no characteristic-zero solution.

Reproduce with:

```sh
python3 research/casas-alvero/degree20-four-support-census.py
```

No publication-novelty claim is made.
