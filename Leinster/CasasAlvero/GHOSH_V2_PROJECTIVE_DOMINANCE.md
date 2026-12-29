# Candidate repair of the projective-image step in Ghosh v2

Date: 2026-12-29

## Why this matters

Ghosh's v2 proof of Lemma 3.7 uses a projective-direction map
```
barTheta : b |-> [Theta(b)] in P^{n-1}.
```
After constructing a nonempty open connected set U' containing the coordinate point [e_{l-1}], the proof says:

> "Such zeroes exist by hypothesis ... [and] Such a b_0 exists since Z is finite and U' is open."

The first assertion concerns the zero set of a projected map. The second does not follow merely from Z being finite and U' being open: one also needs the image of barTheta to meet U'. A sufficient condition is that barTheta be dominant. This note investigates that missing image statement.

The current v3 paper explicitly replaces the unconditional argument by Hypothesis L. I have not established that the image statement below is the precise flaw identified by the author, nor that repairing it would validate every other step of v2.

Source versions:
- v2: https://arxiv.org/pdf/2501.09272v2
- current v3: https://arxiv.org/pdf/2501.09272v3

## 1. The exact map

After relabelling, take j_1=1 and alpha_1=1. The v2 construction has
```
F_{n+1}(X) = (n+1)!,
F_i(X) = integral from alpha_{j_i} to X of F_{i+1}(t) dt,
F_0(X) = integral from 0 to X of F_1(t) dt,
P(X) = X * product_{k=1}^n (X-alpha_k).
```
The coordinates of Theta are the coefficients of
```
r(X) = F_0(X)/X - P(X)/X,
```
a polynomial of degree at most n-1. Write r=(r_0,...,r_{n-1}).

The rational map
```
barTheta(alpha_2,...,alpha_n) = [r_0:...:r_{n-1}]
```
has full differential rank n-1 at a point exactly when
```
Delta_j = det [ r, d r/d alpha_2, ..., d r/d alpha_n ]
```
is nonzero there. Such a point proves dominance of barTheta, and dominance would imply that its image intersects every nonempty Euclidean-open subset U' of P^{n-1}.

## 2. A universal test point

Consider
```
alpha_1 = 1,
alpha_2 = 0,
alpha_k = k-1   for 3 <= k <= n.
```
At this point,
```
P(X) = X^2 (X-1)(X-2)...(X-(n-1)).
```
For every word j=(1,j_2,...,j_n), the interpolation nodes alpha_{j_i} belong to {0,1,...,n-1}. The determinant Delta_j can be computed exactly by propagating values and first derivatives through the iterated-integral recurrence. The script `abel_goncharoff_dominance.py` now uses integer arithmetic, asserts every exact division, and evaluates determinants by Bareiss elimination. Its `--codes` mode independently checks the exceptional modular cases.

## 3. Exact finite computations and modular certificates

Let C_n=(n-1)!*product_{k=1}^{n-3}k!. The exhaustive results at the universal test point are:

| n | words tested | method | minimum |Delta_j| | equality words |
|---:|---:|---|---:|---|
| 3 | 9 | exact integer Bareiss | 2 | (1,1,1), (1,1,2) |
| 4 | 64 | exact integer Bareiss | 6 | constant word only |
| 5 | 625 | exact integer Bareiss | 48 | constant word only |
| 6 | 7,776 | exact integer Bareiss | 1,440 | constant word only |
| 7 | 117,649 | exact integer Bareiss | 207,360 | constant word only |
| 8 | 2,097,152 | two-prime CRT certificate | 174,182,400 | constant word only |
| 9 | 43,046,721 | two-prime CRT plus 42 exact checks | 1,003,290,624,000 | constant word only |

For n=6 the exact sign counts are 4,035 positive and 3,741 negative. The signs are not uniform, so a proof cannot simply be a positivity claim about Delta_j.

For n=7 every normalized word was tested exactly; the minimum is C_7=207,360 and equality occurs only at the constant word.

For n=8, all 2,097,152 words were certified by a two-prime CRT computation, with no ambiguous residues.

For n=9, 43,046,679 words were certified directly and 42 modularly ambiguous words were checked with arbitrary-precision integer Bareiss elimination. The smallest absolute determinant among those 42 is 22,643,600,978,432,559,894,174,720,000, at word (1,8,2,2,4,4,4,4,2).

The modular primes are p_1=2,147,483,647 and p_2=1,000,000,007, with product M=2,147,483,662,032,385,529. For n=8,9 we have M>2C_n. If the centered CRT representative r_j has |r_j|>=C_n, then |Delta_j|>=C_n: if |Delta_j|<C_n, it would itself be the unique centered representative. The 42 degree-9 cases with |r_j|<C_9 are exactly checked separately.

Full commands, the ambiguous code list, and the exact-check procedure are in `ABEL_GONCHAROFF_DEGREE9_CERTIFICATE.md`. The modular checker is `abel_goncharoff_modular.cpp`.

The finite evidence supports the stronger conjecture |Delta_j|>=C_n for all normalized words and all n, with equality only at the constant word for n>=4. This remains a conjecture beyond degree 9.

## 4. What a proof would buy

If one proves
```
Delta_j(1,0,2,3,...,n-1) != 0
```
for every n>=2 and every word j with j_1=1, then barTheta is dominant for every such word. Consequently the image of barTheta is dense and constructible, hence contains a nonempty Zariski-open subset. It must then meet the nonempty Euclidean-open set U' used in the v2 topological-degree argument. This supplies the missing justification for choosing b_0.

This would repair one specific step of v2. It would **not** by itself prove the Casas–Alvero conjecture: the remaining topological-degree argument, all hypotheses used to obtain finite fibres, and the transition from Lemma 3.7 to the global induction still require independent verification.

## 5. Next mathematical target

The determinant has a useful interpolation interpretation. The coefficient vector r can be replaced by the values of r and its derivatives at n fixed points (a confluent Vandermonde change of basis). Differentiating the defining conditions
```
F_0^(i)(alpha_{j_i}) = 0
```
gives
```
(dF_0/dalpha_k)^(i)(alpha_{j_i})
 = -1_{j_i=k} F_0^(i+1)(alpha_{j_i}).
```
On the other hand,
```
d(P/X)/dalpha_k = - product_{h != k} (X-alpha_h).
```
At the test point the latter are the Lagrange polynomials for the distinct nodes 0,1,...,n-1 with the fixed root 1 omitted. The remaining task is to combine this confluent-Vandermonde structure with the Abel–Goncharoff derivative terms and prove the resulting determinant cannot vanish.

Possible routes to investigate:

1. Find a closed determinant formula in terms of the word's occurrence pattern.
2. Express the determinant as a sum with a non-cancellation or total-positivity argument.
3. Identify a real-rootedness/interlacing theorem for the relevant Abel–Goncharoff polynomials that controls the determinant.
4. Check whether the determinant is a known Schur, resultant, or mixed-discriminant expression.

## Status

- [x] Identify the image-intersection assertion in v2 that needs a dominance argument.
- [x] Derive the projective Jacobian determinant whose nonvanishing is sufficient.
- [x] Exhaustively verify the determinant lower bound for all normalized words in degrees 3 through 7 using exact integer arithmetic.
- [x] Certify the lower bound for all normalized words in degree 8 by two-prime CRT.
- [x] Certify the lower bound for all normalized words in degree 9 by two-prime CRT plus 42 exact arbitrary-precision checks.
- [ ] Prove the universal determinant lower bound for all n>=10 and all words.
- [ ] Independently audit every remaining step of the v2 proof.
- [ ] Establish the unconditional Casas–Alvero conjecture.

No unconditional proof is claimed.