# Binary high-witness pencil and exact local excess (Ghosh Hypothesis L)

**Proved exact reformulation for binary higher words, conditional local length formula; not full Hypothesis L.**
Fix n>=4, q=n-2, h=n-4, a word whose derivative orders2..n-1 use precisely two labels a,b distinct from order1's repeated zero label. The unused duplicate zero is fixed. Normalize higher centers to0,1 for coefficient polynomials. Let B(Y) be monic degree n with B(0)=B(1)=0 and prescribed higher derivatives at0/1, A(Y) monic degree n+1 with Y^n coefficient zero, A(0)=A(1)=0 and same constraints. Triangular coefficient recurrence determines both uniquely. Every monic degree n+1 polynomial with high constraints equals A+beta B+ell Y+c. B endpoints simple because the successive integrations from endpoints give B'' strict fixed sign on (0,1), hence strict convexity/concavity with zeros0,1.

## Selected local ring
At Q_{u,1}, full polynomial P=(X-1) X² (X-a)(X-b) product_{j=1}^h(X-u_j). High Hasse equations are precisely Q1 (Ghosh v3 eq5.2). Construct Ptilde_{a,b} solving triangular coefficient equations down through X² from free coefficient X^n, with constants/linear zero. Ptilde(1)=0 solves the remaining coefficient analytically near a=b=0 (coefficient of free variable at origin1; free coefficient -1). Thus equation P=Ptilde equivalent to all high constraints. Set R=Ptilde/[X²(X-1)] monic degree q. Requiring divisibility by (X-a)(X-b) amounts to H_q=R(a)=0 and H_(q-1)=(R(b)-R(a))/(b-a)=0, analytic divided difference even on diagonal. The ordered splitting algebra of remaining monic degree h polynomial is free rank h!: successively adjoin a root, divide the monic polynomial by its monic linear factor, adjoin next root. Weierstrass division gives free rank h,h-1,...,1 respectively; fiber over origin all roots0. Hence local Q1 length is h! times selected pair length.

## Blowup
d=b-a, t=-a/d, s=t+1/d. Then d^(-n) Ptilde(a+dY)=d A(Y)+beta B(Y)+ell Y+c. Double root t determines ell=-dA'(t)-beta B'(t), c=-dA(t)-beta B(t)-ell t; far root s yields
```
beta=-d[A(s)-A(t)-A'(t)(s-t)]/[B(s)-B(t)-B'(t)(s-t)].
```
This is analytic at d=0 for finite t with beta(0,t)=-1 (clear d^n). For t!=0,1:
```
H_q/d^q = c/[t²(-1-dt)]
H_(q-1)/d^(q-1) =
(ell+c)/[(1-t)²(-1+d(1-t))] - c/[t²(-1-dt)].
```
Strict ideal equivalent to (dA+beta B,dA'+beta B'). Orders exactly q,q-1 because d=0 gives ell=B',c=B-tB', first expression nonzero; second identically zero would imply (2t-1)B+t(1-t)B'=0, hence B proportional t(1-t), impossible. No lower-degree terms by generic t. At t=0 the leading values are b2,-b1-b2, b1=B'(0)!=0, so no joint zero; t=1 first B'(1)!=0. Other projective direction a=b !=0 cannot solve the homogeneous leading system: rescale a,b by lambda and lambda^-n Ptilde(lambda X), whose limit is degree n (leading coeff -1), double root0, high derivatives all anchored at a and zero at a if H_q,H_(q-1) leading vanish. Up to monic sign this forces f=(X-a)^n+C(X-a), and double0 impossible for a!=0. Thus leading projective zeros equal the repeated nonendpoint B roots.

## Pencil characterization
Q1 nonisolation iff A and B have a common repeated root. For a sequence of nonzero solutions approaching origin with d!=0, roots0,1 in normalized Y force c=ell=0, so pencil A+beta0 B (beta0=beta/d) has double root t and far root s=(1-a)/d->infinity. Then beta0=-A(s)/B(s)~ -s->infinity even if t unbounded. W=A'B-AB' is nonzero; double root with B!=0 lies among finitely many W roots and determines beta0; common A=B=0 gives unique finite beta0 from derivative relation unless A'=B'=0. Thus unbounded beta0 forces a common repeated root. Conversely if t common repeated, for beta0->infinity n bounded pencil roots converge to B roots counting multiplicity, and one s->infinity with s~-beta0 (Rouche/leading coefficient). Scale d=1/(s-t), a=-td,b=a+d: far root1, all other roots->0, double0, exact nonzero Q1 sequence. Diagonal a=b: P=(X-a)^(n+1)+C1(X-a)^n+C2(X-a). Double0 at xi=-a!=0 gives C1=-n xi/(n-1), C2=xi^n/(n-1), so P(1)->1 as a->0 contradicts fixed root1. If a=0 all other coefficients forced P=X^n(X-1), zero configuration.

## Exact local length under isolated Q1 premise
Repeated root t0 of B multiplicity m>=2: if A(t0)!=0, eliminate d using first strict equation, second becomes unit times W/A with order m-1. If A(t0)=0 simple (A,B cannot share repeated root by premise), eliminate d using second, first unit times B-AB'/A' of order m. Standard plane blowup intersection multiplicity formula (sum along parametrized branches, factor initial exceptional power) gives selected length q(q-1)+sum strict local lengths. Therefore
```
mu(Q1)=(n-2)!+(n-4)! sum_{B(t)=B'(t)=0}(mult_t B -1 + 1_{A(t)=0}).
```
The Hypothesis L conclusion is equivalent to B squarefree (Ghosh Theorem5.2), while the premise asserts no common repeated A,B. The exact excess shows why isolatedness by itself does not certify homogeneous regularity. Remaining task: prove squarefreeness of every such degree-n B, or show any repeated B root entails a common repeated pencil root. No general claim. For multiple higher labels, introduce shape coordinates theta_j=(a_j-a)/d; same blowup produces equations dA_theta(theta_j)+beta B_theta(theta_j)=0 on additional centers, plus dA_theta(t)+beta B_theta(t)=dA'_theta(t)+beta B'_theta(t)=0. At d=0 this is exactly the characteristic-zero homogeneous root condition; strict-transform isolated points remain possible. Source https://arxiv.org/html/2501.09272v3.
