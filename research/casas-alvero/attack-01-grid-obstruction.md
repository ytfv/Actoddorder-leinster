# Attack 01 — the finite grid obstruction to Hypothesis L

**Status:** research plan, not a theorem.  
**Source:** Soham Ghosh, arXiv:2501.09272v3 (10 November 2026), especially §§5–7.

## 1. Exact reduction

Fix n >= 4, q=n-2, a word j=(j_1,...,j_{n-1}) with entries in [n], and an unused label u not among the j_i. Set z_{j_1}=z_u=0; the remaining q coordinates are y. For c=(c_2,...,c_{n-1}), Ghosh defines

    Q_{i,u,c}(y)
      = (1-c_i z_{j_i}) e_{n-i}((z_k-z_{j_i})_{k=1}^n)
        + c_i e_{n+1-i}((z_k-z_{j_i})_{k=1}^n),

for 2 <= i <= n-1, and Q_{u,c}=(Q_{2,u,c},...,Q_{n-1,u,c}).

The finite rational grid is

    G_n = product_{i=2}^{n-1} { (n+1-i)/r : 1 <= r <= i-1 }.

Hypothesis L says: if 0 is an isolated zero of Q_{u,1}, then there are A,B,epsilon>0 such that

    ||Q_{u,c}(y)|| >= A ||y||^B

whenever ||y||<epsilon and dist(c,G_n)<epsilon.

The constants may depend on (n,j,u), but must be uniform for c in a neighbourhood of the entire finite grid.

Ghosh proves that Hypothesis L implies the full characteristic-zero conjecture (Theorem A, §1.1). Thus proving Hypothesis L is a sufficient route, although not logically necessary for the conjecture.

## 2. What the unconditional part already gives

Let R=Q[c_2,...,c_{n-1}], S_u=Q[y_1,...,y_q], and

    I_{j,u} = (Q_{2,u,c},...,Q_{n-1,u,c}) subset R[y].

Write m=(y_1,...,y_q) and b_n=(n-1)!.

Ghosh proves:

- The universal Q_i form a regular sequence in R[y] (Proposition 7.3).
- There is a nonempty Zariski-open coefficient set on which all fibres are finite and a uniform estimate with exponent b_n holds on compact subsets (Theorem 7.4).
- The maximal admissible open set is described by explicit ideals (Theorem 7.8).

For each (j,u), define

    b^0_{j,u} = ev_{y=0}( I_{j,u} : m^{b_n} ) subset R.

There is also an explicitly described fibre-obstruction ideal b^fib_{j,u}, obtained by introducing b_n independent points y^(1),...,y^(b_n), imposing Q(y^(s))=0, saturating by the product of all pairwise diagonals (including y^(s)=0), and eliminating all y-variables:

    b^fib_{j,u} = (J : D^infinity) intersect R.

Set

    b_n^CA = intersection_{(j,u)} (b^0_{j,u} intersect b^fib_{j,u}).

Then the maximal admissible open is U = A^q_C minus V(b_n^CA). For a real coefficient vector c^0, uniform local Łojasiewicz estimates near c^0 are equivalent to c^0 not lying in V(b^0_{j,u}); admissibility also requires finite fibres. Theorem 7.8 packages both conditions and shows that the principal open constructed there is admissible.

**Important:** Ghosh does not prove that every point of G_n lies in U. The paper explicitly quantifies the maximal fraction of the grid that can lie in an admissible open, by a finite-dimensional quotient calculation (Corollary 7.9 for a restricted grid slice). Nonemptiness of U, or the existence of positive rational points in U, is not enough for Hypothesis L.

## 3. The concrete first target — distinguish the two obstructions

There are two different requirements in Ghosh's maximal admissible open set:

- The local-uniformity obstruction, controlled by b^0_{j,u}.
- The global positive-dimensional-fibre obstruction, controlled by b^fib_{j,u}.

Hypothesis L asks only for the first. It does **not** require every coefficient fibre to be finite-dimensional globally. Thus b^fib is useful for understanding the full admissible open, but must not be imposed as a necessary condition for Hypothesis L.

For each pair (j,u) for which the premise that 0 is an isolated zero of Q_{u,1} holds, the exact first target is

    G_n intersect V(b^0_{j,u}) = empty.

Lemma 7.6 says that a grid point c^0 avoids V(b^0_{j,u}) if and only if a local estimate holds in a neighbourhood of c^0, with the explicit exponent b_n=(n-1)!. Since G_n and the set of pairs (j,u) are finite, if this holds for every relevant pair and every grid point, finitely many neighbourhoods can be combined by taking minima of constants and radii. This proves Hypothesis L in degree n.

A stronger sufficient target is to prove G_n is contained in the maximal admissible open U from Theorem 7.8, equivalently that all grid points avoid both types of obstruction for every pair. That is not necessary for Hypothesis L, because b^fib only detects positive-dimensional fibres away from the origin.

If a grid point lies in V(b^0_{j,u}) for a pair satisfying the isolated-zero premise, the uniform estimate in Hypothesis L genuinely fails there. If the isolated-zero premise fails, that pair is irrelevant to Hypothesis L. Keep these cases separate.

## 4. Structural compression before computation

A direct enumeration of all words j in [n]^(n-1) is wasteful. First quotient by relabelling symmetry. A word together with an unused label can be represented by a set partition of the positions {1,...,n-1} into blocks labelled by the selected values, with one distinguished unused label. Establish the exact equivalence relation and stabilizers before reducing the number of cases.

Further reductions to investigate:

1. Permute the q free coordinates and the derivative indices only where the defining equations are genuinely equivariant.
2. Use the number of distinct selected labels and the pattern of first appearances. Ghosh's §7.1 identifies a smaller set of distinguished grid slices F_nu for a given word.
3. Use the common universal coefficient ring and the fact that all relevant ideals are defined over Q.
4. Avoid expanding the full product ideal b_n^CA until symmetry reduction and elimination bounds are understood.

## 5. Exact computational pipeline to build

For a fixed (n,j,u):

1. Construct the Q_i exactly over Q[c,y].
2. Verify the universal regular-sequence and degree hypotheses needed for the saturation exponent b_n=(n-1)!.
3. Compute I:m^{b_n}; verify saturation stabilisation independently on small cases.
4. Evaluate at y=0 to obtain b^0_{j,u}.
5. Independently construct the fibre obstruction via the incidence ideal, diagonal saturation and elimination.
6. Reduce the resulting ideals modulo the grid ideal of each rational grid point, using exact rational arithmetic.
7. Record whether each point lies in either obstruction variety.
8. Cross-check small n by direct elimination / Gröbner bases and numerical continuation only as a diagnostic, never as proof.

A crucial complexity warning: b_n=(n-1)! and the incidence construction uses b_n independent q-tuples. This literal construction becomes infeasible very quickly. We need prove sharper degree bounds, exploit the structure of Q, or find a more efficient certificate before attempting moderate n.

## 6. Formalisation plan

Do not yet modify the root lakefile or import anything into Leinster. After the algebraic definitions and a small verified case are stable, create a separate CasasAlvero Lean namespace and separate library target. Formalise in this order:

1. Hasse derivative and equivalence with ordinary derivatives in characteristic zero.
2. Translation and monic normalisation.
3. The word/witness encoding and the regular-sequence reformulation (Ghosh Proposition 1.1).
4. The finite grid and the Q-family.
5. The algebraic certificate for a fixed coefficient point.
6. The uniform estimate from the certificate.
7. The induction theorem reducing the full conjecture to Hypothesis L.

Lean formalisation of a theorem with a hidden analytic premise is not a proof of that premise. Keep Hypothesis L explicit until separately discharged.

## 7. Immediate open questions

- Can the ideals b^0_{j,u} be computed without the factorial saturation exponent?
- Can the fibre obstruction b^fib be shown redundant at the grid points relevant to Hypothesis L?
- Does the special rational grid G_n force simplifications in Q_{i,u,c} that are invisible for generic coefficients?
- Can the distinguished slices F_nu from Corollary 7.2 and §7.3 cover all possible obstruction patterns by induction on the number of distinct witness labels?
- Is there a direct algebraic criterion for the grid points to avoid the obstruction ideal, avoiding full elimination?

No answer is currently claimed for these questions.
