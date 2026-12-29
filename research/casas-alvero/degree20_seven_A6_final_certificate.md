# A6 seven-support final specialist certificate (05:36 UTC)
Status: all candidate terminal fibers independently audited; final FFT interpolation candidate completeness not yet independently rerun. Do not claim full degree20 or unrestricted CA.

Remaining A6 [7,10,15,16,17,18,19]. Four distinct terminal nonzero labels c=1,d=z,e=w,f=v; z^17≠1, z≠15; centroid a=0 separately excluded. Rational z and exceptional z^17=1, z=15 independently excluded; all-zero and at most three distinct terminal labels independently audited (research_handoff_0534.md).

## Exact elimination
Use K=F19[u]/(u^6−6u^5−4u^4+5u^3−3u²−7u+9), ascending coefficients [9,12,16,5,15,13,1], irreducible. Choose primitive Nth roots by scanning encoded nonzero field elements, raising to (19^6−1)/N, checking order via prime divisors. Stage1 grid Nz=420,Nw=70.
h5=−6; h4=30z−15z²; h3=−4h4w−10h5w²−20w³.
A(X)=X^4+h5X³+h4X²+h3X.
D=1−z^17, U=A(z)−A(1)z^17, Ptilde=D A(X)−U+(U−D A(1))X^17.
Rv=Res_X(D[-3h3X−6h4X²−10h5X³−15X^4]+U,Ptilde(X)/(X−1)).
Ra=Res_y(W(y),Ptilde(1+y)/y), where Rtilde=X²[D A(X)−U], rk=[Y^k]Rtilde(1+Y), W=10r2+12r3 y+r4 y²+14r5 y³+9r6 y^4.
C=Ptilde(w).
Euclidean scalar resultant recurrence Res(A,B)=(-1)^(mn)lc(B)^(m−k) Res(B,A mod B), k=degree remainder; constant B -> B^m; zero remainder nonconstant ->0. Inverse DFT coefficients N^-1 sum_i values_i ω^(-ik).
Stage1 all coefficients in F19. Rv wdegree60,zdegree350 content z(z−1)^20; Ra wdegree60,zdegree350 content (z−1)^20(z+4)^2; C content z−1. Divide these contents and then C/(w−1)(w−z) degree_w18,degree_z17. Nominal stage1 degree bounds ≤399,63 (≤380,60 after quotient); all degree-drop grid pairs at z=1 both nominal polys zero, scalar resultant correct elsewhere.
Stage2 grid N7560, evaluate w-coefficient z polynomials by FFT. Compute fixed-degree resultant Res(C,Rv), Res(C,Ra) at each z. If degree R drops d<60 and C stays18, multiply scalar Res by lc(C)^(60−d); zero polys ->0. Exactly 39 degree-drop grid points, nonzero patches 33(Rv) and 4(Ra). Nominal bound ≤6942. Inverse FFT yields degrees5956,5938. Gcd degree976 factors: z−12 mult1; H3 ascending [3,18,3,1] mult1; H4 [17,5,4,18,1] mult1; H8 [7,8,12,16,16,15,12,1,1] mult1; both Φ17 degree8 irreducible factors each mult60. Rational z12 and μ17 branches separately closed. Independent auditor is reconstructing this FFT grid; specialist's exact resultant is not yet independently replicated.

## Three nonlinear fibers (independently reconstructed)
Factor Ptilde(w) over each H3,H4,H8 field and for each w factor compute gcd_v(P,V) stripped distinctness. Only w=17+3z, v=8+12z survives in each. Pair gcd=(a−1)(a−w); all terminal roots simple. a=1 gives same actual c and triangular contradiction (G2 excludes d=z≠1). a=w,b=v actual roots. Exact normalized series t, r=(E,F,1,D,E,F), c_m recurrence, g=H6/p=17 -> inverse9, scaled H_k/p/g*t^(k−6), L(t)=−sum Hscaled/(1+t). Solve P_t(D)=P_t(E)=P_t(F)=0 first coefficients; Jacobian nonsingular (independent analytic 3x3 reconstruction; H7/g constant0, base=L(X18−X17)).
H3: (d1,e1,f1)=([10,8,12],[15,3,10],[2,15,13]); G2=[10,3,1] nonzero.
H4: ([0,11,14,8],[8,13,5,17],[11,4,15,4]); G2=[6,8,13,10] nonzero.
H8: ([2,13,12,18,13,18,8,13],[18,0,10,3,2,2,0,8],[6,10,13,9,17,8,11,9]); G2=[16,12,1,7,17,0,6,3] nonzero.
All actual root equation residual coefficients zero. Thus all three candidate fibers excluded independently. Once the independent FFT candidate completeness check passes, all 68 seven-support masks will be audited and a degree20 counterexample must have at least 8 nonleading coefficients (9 terms).
