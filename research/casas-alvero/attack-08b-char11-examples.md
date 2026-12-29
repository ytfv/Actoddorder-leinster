# Attack 08B — explicit characteristic-11 residual Casas–Alvero polynomials

**Status:** exact positive-characteristic examples; deliberately not promoted to characteristic-zero counterexamples.

The p-adic support-five sieve leaves four residual four-term patterns to check at \(p=11\):
\[
(3,5,16,19),\quad(3,7,16,19),\quad(3,13,16,19),\quad(3,14,16,19).
\]
Three of these are genuinely Casas–Alvero supports over \(\overline{\mathbb F}_{11}\). This explains why a naive attempt to eliminate all four residuals by checking support four in characteristic 11 cannot work.

The following explicit examples are verified by exact Hasse-derivative gcds in \(\mathbb F_{11}[X]\):

\[
\begin{aligned}
f_1(X)&=X^{20}+4X^{17}+4X^{15}+8X^4+5X,\\
f_2(X)&=X^{20}+4X^{17}+8X^7+7X^4+2X,\\
f_3(X)&=X^{20}+4X^{17}+6X^6+4X^4+7X.
\end{aligned}
\]
Their supports are respectively
\[
(3,5,16,19),\quad(3,13,16,19),\quad(3,14,16,19).
\]
For every \(i=1,\ldots,19\), the exact gcd \(\gcd(f_j,H_i(f_j))\) has positive degree. The active derivative witnesses are:

| Support | Witnesses for active orders \(20-m\), in increasing \(m\) |
|---|---|
| \((3,5,16,19)\) | \((1,8,1,8)\) |
| \((3,13,16,19)\) | \((1,1,1,3)\) |
| \((3,14,16,19)\) | \((1,7,7,9)\) |

In all three cases \(H_{10}(f_j)=0\) identically. This is because every exponent of \(f_j\) that is at least 10 has its binomial coefficient \(\binom{r}{10}\) divisible by 11; all other exponents are below 10. Thus the derivative condition at order 10 is automatic in characteristic 11.

The examples are generated and checked by [degree20_char11_examples.py](degree20_char11_examples.py); tests are in [test_degree20_char11_examples.py](test_degree20_char11_examples.py). Reproduce with:

\`\`\`sh
python research/casas-alvero/degree20_char11_examples.py
python -m unittest discover -s research/casas-alvero -p 'test_degree20_char11_examples.py' -v
\`\`\`

## What this does and does not imply

These polynomials are over characteristic 11. They are not counterexamples over \(\mathbb C\), and they do not show that a degree-20 characteristic-zero polynomial with support size five exists. The p-adic descent only says that a hypothetical characteristic-zero example must reduce to one of these finite-characteristic configurations (or another admissible residual support). To exclude the original support, one needs a higher-valuation/lifting obstruction, not merely the first reduction modulo 11.

The remaining fourth support \((3,7,16,19)\) is not addressed by these examples. It still requires an all-witness-pattern check over \(\overline{\mathbb F}_{11}\), or a different prime / higher-order descent argument.
