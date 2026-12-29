# S1 specialist exclusion report — pending independent reconstruction

**Status: NOT A PROVED EXCLUSION IN THIS BRANCH.** This file records a specialist's reported S1 calculations as a research lead. The current repository does not contain a self-contained executable verifier for the reported exceptional-root enumeration, the order-three correction elimination, and the prime-17 endpoint argument. The reported conclusions must not be used as a theorem or as support for closing S1.

The tracked files establish a narrower position:

- `degree20_seven_no18_S1_nonzero_audit.py` exactly checks the finite-field residue field, the 17 simple roots of (Z^{17}+Z-2), the first centroid fibre, and the 99,144 quadratic residual evaluations. It explicitly does **not** prove that the actual witness shifts are roots of one common integral local polynomial, so it does not complete the nonzero-residue Hensel argument.
- `degree20_seven_no18_S1_full_audit.py` is an exploratory raw quadratic check. Its own header warns that first Hensel corrections can contribute at the same order as the raw quadratic term; it is not an exclusion certificate.
- `degree20_seven_S1_two_value_audit.py` proves the separate exact two-value restriction (the all-one case plus 63 ({1,x}) assignments). That result does not cover general witness assignments.

## Specialist claims retained as targets

The report received by the project asserts the following calculations. They are recorded here for audit planning only, not as verified results.

### Nonzero first-residue branch

The report claims an exact-coincidence argument for three normalized witness shifts (a,c,d), followed by a quadratic residual and three degree-17 field gcd checks. The crucial assertion is that the actual shifts are roots of one common integral local polynomial and are the same simple Hensel lift. The tracked finite-field script does not establish that correspondence. A future verifier must derive the common polynomial from the normalized Casas–Alvero polynomial, prove the relevant root-cluster factorization, and check that all three shifts belong to its domain before invoking simple-root uniqueness.

### Zero first-residue branch

The report claims an eight-pattern enumeration over (mathbb F_{19^4}), an order-(t^3) correction identity eliminating the unknown next lift coefficient, residuals (0,0,12,1,5+5i,17,4,5-5i), and a prime-17 endpoint exclusion for the first two patterns. No tracked script currently regenerates all eight patterns, derives those residuals coefficient-by-coefficient, and verifies the two endpoint reductions from the original recurrence. The zero-residue branch therefore remains open in this repository.

## Acceptance criteria before changing the status

1. Add an exact, deterministic program that reconstructs the residue equations and enumerates all eight zero-residue patterns without hard-coded output.
2. Independently derive and verify the order-(t^3) correction elimination, including every omitted-term valuation bound.
3. Verify the prime-17 endpoint polynomial and its contradiction by exact arithmetic.
4. For the nonzero branch, exhibit the common integral root polynomial and prove the three normalized shifts are roots of it in the same chart; then verify the simple-root Hensel argument applies.
5. Run the scripts in CI and keep the characteristic-zero-to-(p)-adic normalization hypotheses explicit.

Until these obligations are discharged, **S1 is not excluded by this repository**. No degree-20 or unrestricted Casas–Alvero conclusion follows from the reported specialist calculations.
