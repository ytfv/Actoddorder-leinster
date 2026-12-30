# Finite-integral branch and trace-denominator obstruction

30 December 2026. Partial reduction for Springer/Kourovka 19.79; no conjecture closure. All arguments assume the rational reduction H≤SL2(Q) in springer-1979-quotient.md. Let A_f be the finite adeles and K=∏p SL2(Zp), a compact open subgroup of SL2(A_f).

## 1. Exact dichotomy

H∩K=Γ=H∩SL2(Z). If Γ is finite, choose an open identity neighborhood V⊂K with V∩Γ={I}. Then H is discrete in SL2(A_f), and it is closed there. For the latter standard topological fact: shrink V to a symmetric neighborhood W with W^-1W⊂V. Any neighborhood xW meets H in at most one point. If x lies in the closure, this forces x itself to be that unique point (Hausdorffness). In particular a compact subset of SL2(A_f) meets H in finitely many points.

Conversely, if H is discrete in SL2(A_f), its compact-open intersection Γ is finite. Thus Γ finite iff H is adelically discrete, even though H has dense projections to every local factor.

If Γ is infinite, the earlier argument from strong approximation of the Zariski-dense integral subgroup Γ gives full finite-adelic closure of H. This genuinely uses integrality at EVERY prime. If instead only Γ_T=H∩SL2(Z[1/T]) is infinite and discrete at p∈T, strong approximation outside T gives dense/open projection into the integral compact product outside T, but its inverse image in the full adele group need not be compact. In that case no inference of one-place compact subgroups in the full adelic closure is justified. Applying the prior proof of full adelic density to Γ_T alone would falsely force Γ infinite.

## 2. Integral trace forces torsion in the finite-integral branch

Assume Γ finite. Let h∈H with integer trace t. Cayley–Hamilton gives h²−th+I=0 and h^-1=tI−h. All integer powers of h lie in Z I+Z h: induct forwards using h²=th−I and backwards using h^-1=tI−h. For each p, the powers lie in Z_p I+Z_p h, a compact subset of M2(Qp). Intersect it with the determinant-one hypersurface. For all primes outside the denominator support of h, all powers lie in SL2(Zp). Consequently the powers lie in the product of finitely many compact local sets times the remaining full integral compact factors, a compact subset of SL2(A_f).

The intersection of this compact set with H is finite by §1, so h has finite order. Conversely, a finite-order rational determinant-one matrix has integral trace: its eigenvalues are roots of unity, the trace is a rational algebraic integer. In fact its possible traces are −2,−1,0,1,2, giving orders 1,2,3,4,6. Trace 2 forces h=I, trace −2 forces h=−I.

Thus for H adelically discrete (equivalently Γ finite):

    h has infinite order iff tr(h)∈Q\Z.

Any single infinite-order integral-trace element disproves the finite-integral branch, and in particular a nonidentity unipotent does so. This does not prove such an element exists. The observation also gives an obstruction invariant under rational conjugation, since traces are unchanged and conjugating a discrete adelic subgroup retains discreteness.

## 3. Why this is not a contradiction yet

An integral trace cannot be forced by local-density arguments at finitely many places: nonintegral rational numbers can approximate any integral number simultaneously at finitely many completions using denominators outside the chosen places. The key missing step is obtaining a single nontrivial infinite-order element of integral trace using the representation uniqueness hypothesis, or forcing nondiscreteness in the full finite-adelic topology.

I found no new primary theorem ruling out convergence-type minimal sections. Fisher–Mj–van Limbeek, *Commensurators of normal subgroups of lattices* (2024), Theorem 1.3 (https://jep.centre-mersenne.org/item/10.5802/jep.274.pdf), addresses infinite normal subgroups of lattices with dense commensurators; our discrete section is not known normal in the ambient arithmetic lattice, so that theorem is unavailable. The Burger–Mozes divergence argument in springer-1979-divergence-obstruction.md applies only after divergence is shown, not for arbitrary full-limit-set sections.

Hecke averages on the cone of convergence-type conformal densities might yield stationary/eigen-densities, but without a uniqueness/extremality result this does not establish equivariance under individual commensurators. No recurrence or growth lower bound is proved here.

## 4. Equivalent positive target

Under the existing rational-image hypotheses the following are equivalent:

1. There exists an infinite-order element h∈H whose trace is an integer.
2. Γ=H∩SL2(Z) is infinite.
3. H is nondiscrete in SL2(A_f).
4. H is dense in SL2(A_f).

The implications (1)→(2) and (2)⇔(3) were just shown. For (2)→(1), the integral group has a torsion-free subgroup of finite index, e.g. its principal congruence subgroup of level at least 3. Its intersection with infinite Γ is infinite, giving a nonidentity element of infinite order and integral trace. For (2)→(4), use Zariski density of Γ by commensuration and strong approximation exactly as in the prior growth note. Finally (4)→(3) follows because compact open subgroups of the ambient finite adele group are infinite and nondiscrete. Thus ruling out the finite-integral branch is precisely an integral-trace existence problem. It remains weaker than obtaining a nonidentity trace-two element or unit pair.

