# Explicit formula triage

Run `python agent_candidate_explicit.py` in this directory. The ten models took roughly 28 seconds together here using the equivalent in-memory inputs. No relation sieve was rerun. The first reference is the certified lower bound for #4239. The following six are checked GRH algebraic upper bounds from descent_results_20261229_1921.json. The last three come from conductor_archive_8762_20261229.json.

## Conditional analytic calculation

Assume GRH for the elliptic curve L-function. Put L = log B. In the explicit formula for the completed function with factor N^(s/2) (2 pi)^(-s) Gamma(s), weight zeros 1+it by sinc²(Lt/2), where sinc x = sin(x)/x. The weights are nonnegative and each central zero contributes one. The Fourier transform in angular frequency is 2 pi/L times the triangle (1-|u|/L)_+. Thus L times analytic rank is bounded above by

    log N - 2 log(2 pi) - 2 EulerGamma
    + 2 integral_0^infty min(u/L,1)/(exp(u)-1) du
    - 2 sum_{p^j <= B} log p (1-j log p/L) b(p^j)/p^j.

The integral term including its factor two is at most pi²/(3L) by integrating u/L against the geometric series. The code uses mpmath interval arithmetic for this expression and exact integer point counts. Intervals enclose the computed majorant, not the rank. Independent verification of the implementation is advisable before relying on a close threshold.

Use the raw absolute discriminant as a conductor multiple by Ogg's formula. Where c4 is a unit at a bad prime the reduction is multiplicative and its conductor exponent is one. Valuation below twelve guarantees minimality. At such primes use b(p^j) = a_p^j for bad reduction, counting all projective points including the singular point to obtain a_p. At good primes use the two Frobenius power sums. At potentially nonminimal primes use the worst sign with magnitude 2 p^(j/2). No complete factorization is needed.

## Decision

At B=100000 the analytic upper bounds on the six excluded controls are 30,32,24,29,31,32. The record control gives 48. At B=30000 the same six gave 32,34,24,31,32,33. For #8762 parameters 6944/3057, 2115/916 and 20515/16438 the larger cutoff gives 38,33,42. None clears the strict below-33 test.

**Do not exclude algebraic candidates on GRH alone using these numbers.** That inference additionally needs the rank inequality from weak BSD. Use these results for ordering only under the current criteria.

A separate score sums -a_p/p at raw good primes 12007 < p <= 100000 to limit reuse of the original selection data. The record scores 6.047 versus 2.802–5.259 for the six exclusions. The three #8762 scores are 3.096, 3.550 and 2.407. All three fall below the strongest excluded control. Prefer candidates exceeding 5.259 for follow-up when available, retaining others. This small calibration sample mixes families and conductors and cannot establish a false-negative rate.
