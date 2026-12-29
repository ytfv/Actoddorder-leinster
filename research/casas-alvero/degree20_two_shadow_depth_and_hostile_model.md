# Degree20 two-shadow bridge: exact proof, deeper obstruction, and hostile model (06:06 UTC)

User supplied independent shadow proof/classification and requested bridge. References: https://arxiv.org/html/2608.14726v1 for support/scenario triangular elimination; https://hexagonmath.org/pdf/2612.04894v1 for degree20 multiplicity restrictions; https://arxiv.org/html/2501.09272v3 for conditional proof. No full conjecture or degree20 closure.

## Shadow lemma
Over algebraic numbers, normalize at a root and scale p-adically all roots integral, some unit. For Q=p^a exact dividing n, Lucas induction on top offsets k forces coefficients at nonmultiples of Q vanish in residue. Hence reduced f=H(X^Q), H monic degree n/Q and nonmonomial; all root-cluster masses multiples of Q. H inherits Hasse derivative witness equations at Q-divisible degree indices. Explicit normalized coefficients b_k=a_k/binom(n,k) integral by triangular witness recurrence (NormalizedCoefficientCertificate.lean). Lucas is also covered by ModularSupport.lean.

For n20,p5,Q5, centered degree4 shadow H=X^4+A X²+B X. Hasse derivative degree2=X²+A; if A=0,B≠0 then first derivative has no root in common (nonzero root X³=−B gives derivative −3B≠0, at0 gives B). If A≠0 scale unit degree2 witness1; A=−1 and H(1)=0 force B=0. So H=X²(X²−1), cluster masses10,5,5. w5,w15 in 0-cluster, w10 in ±1 cluster. For p2,Q4 centered degree5 H=X⁵+A X³+B X²+C X, Hasse derivative order3=A and order2=AX+B, so A=B=0; nontrivial C≠0, scale to H=X(X−1)^4. Cluster masses4,16, w4=0-residue,w16=1-residue, w8,w12 unrestricted by ordinary quotient but constrained by normalized derivative equations.

## Exact depth obstruction
At p5 normalize representatives s∈{0,±1}, centroid0, top10 unit witness1. Write a_k=C(20,k)b_k and power sums Pk. For k2,3,4,6, a_k has valuation≥1. Newton gives P2=−2a2, P6≡−6a6 mod valuation≥2 (a2,a3,a4 multiply P4,P3,P2 each ≥1, a5P1=0). Since 2C(20,2)/5=76≡1 and 6C(20,6)/5=46512≡2, b2+b6≡−(P2+3P6)/5 mod maximal ideal. Normalized derivative degree2, degree6 reduce respectively y²+b2 and y⁶+b6, because b1=0,b5 residue0 and other binomials vanish; residue witnesses 0,±1 force b2,b6∈{0,−1}, sum∈{0,4,3}.
If every root x=s+η with v5 η>1/2, g(x)=x²+3x⁶ differs from g(s) by valuation>1: g'(s)=20s, and every higher term has at least η². Sum g(s)=40, hence b2+b6≈−8≡2, contradiction. Therefore any CA degree20 counterexample has a root deviation depth≤1/2 (thus ramified at5). This rules out naive unramified mod25 lifting.
General cluster e_{s,j} signed elementary correction coefficients for factor (X−s)^m_s+Σ e_{s,j}(X−s)^(m_s−j). f≡H(X⁵) mod ideal5 after normalization by coefficient integrality (actual b5,b15 may only vanish in residue, so if working mod ideal5 first explicitly justify/assume strong coefficient congruence; the explicit hostile model satisfies it). When strong congruence holds Hensel gives e∈5O. Writing a,b,c_j=e_{s,j}/5 mod maximal ideal yields b2+b6≡2(a2+b2+c2−a6)+2, so some relevant correction valuation exactly1 needed. The direct Newton proof above needs no strong mod-ideal5 congruence.

## Exact hostile two-place model (NOT a CA counterexample)
Independent specialist constructed
f=(X²+30X+705)(X²+158X+321)(X²+62X+481)(X−15201)∏_{r∈R}(X−r)
R={0,−130800,2624,3424,8801,10049,10625,11425,12225,13025,13825,14625,15201}.
Local exact SymPy independently reproduced: degree20, centroid coefficient0, absent coefficients only top offsets1 and20. gcd(f,f')=X−15201, so max mult2. Quadratic reductions p2 all (X+1)²; p5 respectively X²,(X−1)²,(X+1)², all quadratic deviations have depth1/2 by Newton polygon. Normalized b_k integrality at both places (rational coefficients with reduced denominators coprime to p).
p2 b residues [1,0,0,0,0,1,1,1,1,0,0,0,0,1,1,1,1,0,0,0,0].
p5 b residues [1,0,0,1,3,0,4,4,4,0,4,2,1,0,0,0,0,0,0,0,0].
Witness labels w1..w4 first four integer roots; w5,w9 roots first quadratic; w6,w7 third; w8,w10 second; w11..w19 last nine integers respectively, w19 genuinely repeated. At p2 their residues [0,0,0,0,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1]; p5 [0,0,4,4,0,-1,-1,1,0,1,1,4,0,0,0,0,0,0,1]. Each of 19 normalized Hasse witness evaluations Σ_{j≤k} C(k,j)b_j w_k^(k−j) is zero in both residue fields; independently verified exactly. Thus same actual label partition, centroid, repeated derivative witness, no extra zero coefficients and all normalized residue tests coexist. It is NOT exact CA in characteristic zero. This directly refutes any proof relying solely on these two first-order shadows, even marked with all normalized derivative labels. Need higher-precision lift or genuinely characteristic-zero constraints.

Reproduce using SymPy:
```python
from sympy import *
from fractions import Fraction
X=symbols('X'); Rs=[0,-130800,2624,3424,8801,10049,10625,11425,12225,13025,13825,14625,15201]
f=Poly((X**2+30*X+705)*(X**2+158*X+321)*(X**2+62*X+481)*(X-15201)*prod(X-r for r in Rs),X)
b=[Fraction(int(v),int(binomial(20,k))) for k,v in enumerate(f.all_coeffs())]
assert f.degree()==20 and f.all_coeffs()[1]==0
assert gcd(f,f.diff()).as_expr()==X-15201
for p in [2,5]:
 vals=[r%p for r in Rs[:4]]+([1]*6 if p==2 else [0,-1,-1,1,0,1])+[r%p for r in Rs[4:]]
 br=[int(v.numerator*pow(v.denominator,-1,p)%p) for v in b]
 assert all(sum(int(binomial(k,j))*br[j]*vals[k-1]**(k-j) for j in range(k+1))%p==0 for k in range(1,20))
```
