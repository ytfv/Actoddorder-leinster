# Degree 20: support-five modular frontier

**Status:** exact exploratory computation. The global minimum-valuation descent from [Attack 07](attack-07-four-support-exclusion.md) applies to any finite centred support, so a hypothetical characteristic-zero support-five counterexample must yield a nontrivial Casas–Alvero polynomial after reduction at every chosen rational prime. This note applies the conservative singleton/pair support sieve to all five-element supports. It does **not** exclude support size five.

## 1. Scope

After translating a root of the first Hasse derivative to zero, write

```
f(X) = X^20 + sum_{m in S} a_m X^(20-m),
S subset {2,...,19}, |S|=5,
```

with every displayed coefficient nonzero. There are
```
binomial(18,5) = 8,568
```
possible supports.

The all-roots valuation argument in Attack 07 has no dependence on |S|=4: choose a root of minimum valuation among all roots, scale it to 1, use Vieta for integrality, and induct through the same triangular Hasse recurrence to obtain
```
b_m = binomial(20,m) c_m
```
with c_m integral. Reduction therefore gives a nontrivial CA polynomial whose support is a nonempty subset of
```
E_p(S) = {m in S : p does not divide binomial(20,m)}.
```
The algebraic-number-field reduction and this descent still need a formal proof-assistant treatment.

## 2. Exact support pruning

For a residual support T over F_p:

- A singleton {a} is possible only when binomial(20,a) = 1 mod p.
- For a pair {a,b}, the exact normalized root and Hasse equations give two univariate polynomials in the second witness y. The implemented necessary test uses the induced power relation between t=y^(b-a) and u=y^b. In the degenerate linear branch it deliberately retains every consistent case, so it may leave false positives but does not reject a possible pair.

For each original five-element support and each prime, the script enumerates every nonempty subset of E_p(S). A support is discarded only when every such subset is ruled out. Residual supports of size at least three are conservatively retained.

The exact survivor counts are:

| Prime applied | Supports retained |
|---:|---:|
| 2 | 4,200 |
| 5 | 1,184 |
| 17 | 415 |
| 19 | 58 |
| 3 | 54 |

The pair test was cross-checked against a separate direct univariate polynomial-gcd formulation for all 107 eligible (prime, pair) combinations with p in {2,3,5,13,17,19}; the regression suite repeats this comparison.

## 3. Characteristic 13: a further 16 exclusions

For the 54 supports remaining after the first five primes, the eligible residual support E_13(S) has:

| Size of E_13(S) | Number of original supports |
|---:|---:|
| 3 | 16 |
| 4 | 38 |

Each of the 16 three-element residual supports is one of
```
{3,4,19}, {3,16,19}, {4,17,19}, {16,17,19}.
```
Every singleton and pair subset is excluded. The full three-witness system is excluded by exact resultant gcds over F_13[x]:

| Residual support | Resultant degrees | GCD degree |
|---|---:|---:|
| {3,4,19} | 361, 136 | 0 |
| {3,16,19} | 361, 352 | 0 |
| {4,17,19} | 361, 357 | 0 |
| {16,17,19} | 361, 357 | 0 |

Thus these 16 original support-five cases are excluded by the valuation descent and the characteristic-13 certificate.

The other **38 supports remain unresolved by this sieve**: four indices are still eligible modulo 13, and this package does not certify the resulting four-witness systems. It also does not claim that every proper subset of those four indices has been excluded.

## 4. Reproduction

With Python 3 and SymPy 1.14.0:

```sh
python research/casas-alvero/degree20_support_five_frontier.py
python -m unittest research/casas-alvero/test_degree20_support_five_frontier.py -v
```

To save the complete candidate lists and per-case data:

```sh
python research/casas-alvero/degree20_support_five_frontier.py --json /tmp/degree20-support-five-frontier.json
```

The implementation and tests are:
- [degree20_support_five_frontier.py](degree20_support_five_frontier.py)
- [test_degree20_support_five_frontier.py](test_degree20_support_five_frontier.py)

## 5. Limits and next target

This is a finite-field support frontier, not a proof that support size five is impossible. On the present route, 8,530 of the 8,568 original supports are eliminated; 38 remain unresolved. The next concrete task is to exclude the residual four-element systems over F_13 (or choose a different prime/normalisation that reduces them further), with explicit, independently checkable certificates.

No result here solves the degree-20 case or the unrestricted Casas–Alvero conjecture.
