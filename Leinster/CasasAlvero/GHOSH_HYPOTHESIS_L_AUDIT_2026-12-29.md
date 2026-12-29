# Algebraic audit of Hypothesis L — 2026-12-29

## Executive finding

The analytic hypothesis in Ghosh's conditional proof can be replaced, for each fixed degree, word, and unused label, by an exact algebraic test. This is the most promising global attack currently visible in the literature because it converts the missing uniform Łojasiewicz estimate into a finite family of saturation/elimination certificates.

This note audits the reduction in Soham Ghosh, *A conditional proof of the Casas-Alvero conjecture*, arXiv:2501.09272v3 (10 November 2026), especially Theorems 5.2 and 5.5, Corollary 7.2, and Lemma 7.6. It does **not** claim that the remaining algebraic tests have been discharged.

Source: https://arxiv.org/html/2501.09272v3

## 1. Exact form of the missing condition

Fix a degree n >= 4, a word j = (j_1,...,j_{n-1}) in [n]^(n-1), and an unused label u not among the j_i. Put q=n-2. In Ghosh's coordinates, set z_{j_1}=z_u=0 and let y be the remaining q coordinates.

For c=(c_2,...,c_{n-1}) in C^q, Ghosh defines a polynomial map
Q_{u,c}: C^q -> C^q with components
```
Q_{i,u,c}(y)
  = (1 - c_i z_{j_i}) e_{n-i}(z_k-z_{j_i})
      + c_i e_{n+1-i}(z_k-z_{j_i}),
      2 <= i <= n-1.
```
Here e_r is the elementary symmetric polynomial in the indicated n entries.

The finite coefficient set is
```
G_n = product_{i=2}^{n-1}
      { (n+1-i)/r : 1 <= r <= i-1 }.
```

Hypothesis L asks for a uniform local lower bound
```
||Q_{u,c}(y)|| >= A ||y||^B
```
for y near 0 and c near every point of G_n, assuming 0 is an isolated zero of Q_{u,1}.

Theorem 5.2 of the paper proves that, for this particular family, this analytic condition is equivalent to the purely algebraic condition
```
V( f_2|_{z_u=0}, ..., f_{n-1}|_{z_u=0} ) = {0}
```
in C^q. It is also equivalent to uniform isolation of the zero y=0 for Q_{u,c}(y)=0 near the specified finite coefficient set.

**Consequence:** the missing input is not an arbitrary analytic estimate. It is a concrete common-zero/regular-sequence problem for q homogeneous forms in q variables, for every relevant (j,u).

## 2. A rigorous reduction of the finite coefficient set

Let W_j be the set of labels used by the word, and define
```
B_j = { h : 1 <= h < q and
        j_{n-h-1} notin {j_{n-h},...,j_{n-1}} }.
```
Thus B_j records the degrees at which the selected label is new.

Ghosh's Theorem 7.1 proves a quantitative lower bound involving the forms f_i and additional forms gamma_{n-h} for h in B_j. Corollary 7.2 then gives two useful reductions:

1. If B_j is empty, the required isolated-zero condition follows unconditionally. These words require no further Hypothesis-L computation.
2. If the induction hypothesis C(n,w-1) is available and w=|W_j|>=3, only the first change of selected label matters. Let nu be the first h>=2 with j_{n-h} != j_{n-1}. The coefficient set can be reduced from G_n to the smaller finite set F_nu, where
   ```
   F_nu = { c in G_n :
            c_{n-h} = (h+1)/(nu-h), 1 <= h < nu }.
   ```
   Its cardinality is (q-nu+1)!.

Theorem 5.5 gives the corresponding hyperplane reduction, and Corollary 7.2 sharpens the limiting coefficient set to F_nu.

This is a real reduction, but not a proof: for words with B_j nonempty, the remaining finite set may still be large.

## 3. Exact saturation criterion

Let R=Q[c_2,...,c_{n-1}], S=R[y_1,...,y_q], and let
```
I_{j,u} = (Q_{2,u,c}, ..., Q_{n-1,u,c}) in S,
m = (y_1,...,y_q),
b_n = (n-1)!.
```

By Proposition 7.3, the universal q generators form a regular sequence in S. Lemma 7.6 defines
```
b^0_{j,u} = ev_{y=0}( I_{j,u} : m^(b_n) )  subset R.
```
It proves the equivalence, for a coefficient point c0:

- c0 is outside V(b^0_{j,u});
- there are A,epsilon>0 such that
  ```
  ||Q_{u,c}(y)|| >= A ||y||^(b_n)
  ```
  whenever y and c-c0 are sufficiently small;
- the same local estimate holds with some positive exponent B.

Thus, for a fixed pair (j,u), the required local uniform estimate at a specified rational centre c0 is certified by finding a polynomial g in I_{j,u}:m^(b_n) with g(0,c0) != 0.

This gives an exact computational certificate route:

1. Construct the q polynomials Q_{i,u,c} over Q.
2. Compute the saturation I_{j,u}:m^(b_n), or a verifiable Gröbner/elimination certificate for the relevant part of it.
3. Evaluate the resulting generators at y=0 and at each c0 in F_nu.
4. For each required c0, exhibit one generator with nonzero rational value.
5. Record the exact certificate and independently verify it.

The exponent b_n is explicit, so this is a bounded algebraic problem in each fixed degree. It is not computationally cheap: b_n=(n-1)! and the saturation has q parameter variables plus q geometric variables.

## 4. Why generic openness is not enough

Theorem 7.4 proves that there is a nonempty Zariski-open coefficient set on which the relevant fibres are finite and uniform estimates hold on compact subsets. This does not imply Hypothesis L: Hypothesis L requires the estimate at every point of the particular finite rational grid G_n (or the reduced F_nu), and a nonempty Zariski-open set need not contain a prescribed rational point.

Theorem 7.8 identifies the largest admissible open set using both the local bad ideals b^0_{j,u} and the positive-dimensional-fibre bad ideals b^fib_{j,u}. Corollary 7.9 turns the number of good points in the reduced grid into an exact quotient-dimension calculation.

For the local estimate at a fixed grid point, Lemma 7.6 shows that b^0_{j,u} is the direct test. The fibre ideal is needed for the separate global admissibility statement; it should not be confused with the local obstruction.

## 5. Immediate attack plan

The next mathematical task is to discharge the finite local tests, not to re-prove the analytic inequality.

1. **Exploit label symmetry.** Canonicalise words under relabelling of [n], and classify them by the pattern of first appearances of labels. The relevant data should be the equality pattern of the selected labels, not their literal names.
2. **Discard the easy class.** If B_j is empty, use Corollary 7.2(1); do not spend elimination effort there.
3. **Use the first-change reduction.** For each remaining word, compute nu and enumerate F_nu, rather than all of G_n.
4. **Build exact certificates.** Test c0 in F_nu by the b^0 saturation criterion. Prefer rational linear-algebra certificates for membership/non-membership over opaque solver output.
5. **Search for a structural theorem.** The finite computations should reveal whether the bad-grid intersection is always empty, or identify a precise exceptional pattern that can be attacked algebraically.
6. **Formalise only verified statements.** In Lean, first formalise the combinatorial indexing, rational coefficient grids, and certificate checker. Do not encode Hypothesis L as an axiom or mark it solved merely because a generic open set exists.

## 6. Relationship to the repository's resultant route

The existing centred-normal-form/resultant approach and this route address different presentations of the same geometric obstruction:

- the resultant route asks whether the centred coefficient locus has a nonzero point;
- Ghosh's route encodes each derivative witness by a selected root label and asks for regularity of a corresponding homogeneous sequence;
- the local saturation route isolates exactly where the uniform estimate can fail.

A useful next comparison is to identify the resultant ideal of each fixed witness-assignment stratum with the corresponding Ghosh ideal after eliminating the root coordinates. If this elimination can be made explicit, the existing automatic resultant factors and support stratification may substantially reduce the saturation calculations.

## Status ledger

- [x] Identify the precise uniform local hypothesis in the 2026 v3 paper.
- [x] Record the equivalence between that hypothesis and the isolated-zero condition (Theorem 5.2).
- [x] Record the first-new-label reduction to F_nu (Corollary 7.2).
- [x] Record the exact saturation criterion and exponent (Lemma 7.6).
- [ ] Prove the required saturation evaluations are nonzero for every relevant word and grid point.
- [ ] Establish the unconditional Casas–Alvero theorem from the resulting algebraic certificates.
- [ ] Formalise the verified algebraic argument in Lean.

No unconditional solution is claimed.
