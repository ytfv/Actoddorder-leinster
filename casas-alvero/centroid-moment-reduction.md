# Casas–Alvero: centroid and moment constraints

Status: rigorous elementary reductions, not a claimed solution or novelty.

Let f be monic of degree n with roots r_i counted with multiplicity. Translate so sum r_i=0. The shared root with derivative n-1 forces 0 to be a root. If there are only two distinct roots a,b with positive multiplicities r,s, their centroid (ra+sb)/(r+s) is neither a nor b, contradiction.

Write P_k=sum_i r_i^k. The normalized derivative f^(n-2)/(n!/2!) equals x^2-P_2/(n(n-1)). Hence some root u satisfies n(n-1)u^2=P_2. If all roots lie on a real affine line, rotate to real roots. If P_2=0 all roots vanish. Otherwise u is nonzero. This moment identity alone does not exclude counterexamples.

More generally the normalized derivative of degree k is sum_{j=0}^k (-1)^j binom(k,j)e_j/binom(n,j) x^(k-j), where e_j is the elementary symmetric polynomial of the n roots. Each must vanish at at least one root of f. For each assignment of witness roots these give homogeneous polynomial equations. Normalize a nonzero root to 1 and use exact ideal membership to test inconsistency. A finite-degree certificate is not a uniform proof.

Open task: obtain a uniform obstruction for all n and all witness assignments. Do not infer the full conjecture from finite computation.
