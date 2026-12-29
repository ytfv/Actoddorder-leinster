# Near-prime multiplicity surplus dichotomy for arbitrary CA polynomials
29 Dec 2026, 08:09 UTC. Exact characteristic-zero necessary condition, independent of distinct-root count. Generalizes the earlier binary-word near-prime Wronskian bound to all root configurations. It is not full CA or Hypothesis L.

Let f be a monic characteristic-zero CA polynomial of degree n, r distinct roots with multiplicities m_i, and p prime with n/2<p<n. Write u=n-p. Translate a root to zero and take p-adic valuation-ring normalization with all roots integral and at least one nonzero root a unit, as in the proved PrimePowerResidue normalization. Let a_j denote coefficients in descending order and b_j=a_j/binom(n,j). For every j=1,...,n-1 the Hasse witness at complementary index j implies
  b_j = -sum_{i<j} binom(j,i)b_i w_j^(j-i).
Since b_0=1 and all witnesses integral, every b_j is integral; b_n=a_n=0 by the translation. Lucas then gives
  fbar = X^p A + B, A monic degree u, deg B ≤ u.
The residue field is not required to be F_p itself. If A,B are not proportional, write D=gcd(A,B), d=deg D, A0=A/D, B0=B/D, G=X^p A0+B0. Then A0 and B0 coprime, and W=A0 B0'−A0' B0 is nonzero: otherwise B0/A0 is a pth-power rational function, impossible for nonconstant coprime numerator/denominator of degrees<p (equivalently every nonzero root/pole order would be divisible by p). If one polynomial constant the same conclusion is immediate. By cancellation of leading terms at equal degree, deg W≤2(u−d)−2. At any G-root a, A0(a) nonzero by coprimality. The identity A0G'−A0'G=W gives mult_a W≥mult_a G−1. Since fbar=DG, its total excess multiplicity, i.e. degree minus number of distinct residue roots, is ≤deg D+deg W≤2u−d−2. Reduction cannot increase the number of distinct roots: every actual integral root reduces to a residue root. Therefore
  n−r = sum_i(m_i−1) ≤ 2u−d−2.
In particular max m_i≤2u−d−1. The stronger quantity n−r, not just one repeated factor's degree, is controlled.

Contrapositive: if n−r>2(n−p)−2 then A and B proportional. Writing B=−β^p A over algebraic closure of residue field,
  fbar = (X−β)^p A(X).
Thus a single p-adic residue cluster has total multiplicity ≥p and all others together ≤n−p. For j≥p, H_j fbar = H_{j−p} A (degree <p), so the high-order marked CA witnesses must reduce to a root of A or the heavy-cluster center β. In particular modulo p the smaller polynomial A has each nonconstant proper derivative sharing a root with A or β. This is an exact dichotomy valid for arbitrary complex root positions; it does not rule out either branch globally. Uniform control would need to contradict a heavy residue cluster at sufficiently many near-n primes, or exclude the almost-squarefree branch. Cross-prime partitions alone do not yet do this.
