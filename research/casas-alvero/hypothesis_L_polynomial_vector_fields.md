# Polynomial root-vector-field identities for the Hypothesis L Jacobian (08:36 UTC)
Exact necessary identities at any actual hypothetical characteristic-zero CA configuration, not a proof of L. Extend the quadratic Möbius tangent calculation to arbitrary polynomial root velocity.

Let f(X)=∏(X−a_i)^{m_i}, n=Σm_i, choose witness b_j=a_{i(j)} with H_j f(b_j)=0. Move every root a_i at velocity P(a_i), preserving equal root labels. Then
  δf=−f Σ_i m_i P(a_i)/(X−a_i)=−P(X) f'(X)+Q_P(X) f(X),
  Q_P=Σ_i m_i (P(X)−P(a_i))/(X−a_i),
a polynomial of degree≤deg P−1. The marked equation derivative includes the witness movement:
  D_j(P)=H_j(δf)(b_j)+(j+1)P(b_j)H_{j+1}f(b_j).
Hasse Leibniz cancels the shift term, and the coefficients of H_j f vanish by the witness condition, giving the exact formula
  D_j(P)=Σ_{k=1}^j [H_k Q_P(b_j)−(j−k)H_{k+1}P(b_j)] H_{j−k}f(b_j).
For P=X², Q=nX+S1 and D_j=(n−j+1)H_{j−1}f at the mark. For P=X³, Q=nX²+S1 X+S2:
  D_j=[(2n−3j+3)b_j+S1] H_{j−1}f(b_j)+(n−j+2)H_{j−2}f(b_j),
where H_{negative} is zero. Here S_k=Σ_i m_i a_i^k. A left-cokernel vector λ of the actual marked Jacobian annihilates these D_j for every P respecting fixed zero-coordinate gauge; for centered two fixed coordinates at zero, P(0)=0 suffices. In particular P=X^d for d≥1. If S1,..,S_{d−1} vanish, Q_P=nX^{d−1} and the full identity takes the sparse form
  Σ_j λ_j Σ_{k=1}^j [n binom(d−1,k)−(j−k)binom(d,k+1)] b_j^(d−1−k) H_{j−k}f(b_j)=0
with summands only k<d. This recovers the known weighted Γ identity at d2 and gives explicit higher identities combining the same actual root configuration. Polynomial interpolation P at the distinct roots spans their joint velocity directions (with P(0)=0 when fixed). Therefore this is not by itself additional independent constraints beyond the marked Jacobian; its value is the exact coefficient structure, which could be used to derive the unweighted λ·Γ=0 or higher strict-transform conditions. At present neither implication is proved. It must not be treated as resolving Hypothesis L.
