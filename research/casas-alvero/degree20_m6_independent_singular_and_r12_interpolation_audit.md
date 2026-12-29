# Independent audit: final 5280 and 3776 singular branches, paired r12 resultant interpolation

This is an audit of specified branches in the degree-20, exact multiplicity-six search, not a general Casas–Alvero theorem. All displayed residue coefficients are in the indicated finite field; branch premises and normalizations are those of the respective checkpoints.

## 5280, characteristic 17, triple pattern 000001011

Normalize light y17=1; centroid c=1+omega and remaining light mark 1+2omega with v17(omega)=1/2. q=y10 is outer, v17(q)=1/6. Outer low phases (y6,y7,y8,y9,y10)/q=(0,2,1,8,1). Heavy h=y14. The first E17 term is 2(h-y10); its quadratic frozen coefficient is 3, so h/q=1+7q+o(q).

For i=6..12 let A_i=binom(20,i)/17 mod17, i.e. (2,4,15,3,5,3,15). Scaled coefficients B11=15+6q+O(q²), B12=7q+O(q²); descend B_i=−sum_{j>i}binom(20−i,j−i)B_j Y_i^(j−i). P(z)=sum A_i B_i z^(i−6). The outer root equation through q order is G=P−P(1)z^11+q(−3P+3P(1)z^12). The leading H coefficients are (0,0,11,13,15,11,0,0,0,0,0,1). H0 and H1 double; H'(2)=6,H'(8)=7. Consequently y8 is exactly y10 or h, which occupy both roots in phase1.

Put x=y6/q, w=y7/q, u=y9/q, t=w−2. Since y6 is nonzero, subtracting its Hasse6 condition from its root condition after division gives −6c1−27c2 x+O(x²)=0, c2=11; thus x=12c1+... . The three outer equations G(w),G(u),DD(G;1,h/q) have linear columns J=(5,1,4) for w and (9,12,14)=12J for u. Kernel shift (1,7), hence u=8+7t+o(t), c1=3t+o(t), x=2t+o(t). Independent exact dual recurrence with B11=15,B12=0 gives quadratic vector Q=(7,1,11), c0 jet (0,0,1), c1 jet (0,3,1). q digit, with B11=15+6q,B12=7q and y8/q=1 or1+7q, gives T=(11,7,1) or (14,7,5). In each case determinant[J,Q,T]=5 or1. Weighted Taylor: beta=u−8−7t has depth at least min(2v(t),v(q)), since otherwise J beta is unique leading row. The component x−2t is higher order and has no linear outer-row contribution. Quotient by J: Q t² + T q cannot cancel in any relative depth order, including equality. If no fractional shift, T is not in span J. This eliminates the singular branch without assuming unramifiedness.

## 5280, triple pattern 000110011

All 18 valid outer r9 low fields independently checked by the affine E1 quotient gcd. E1=7y8+4y12+6y14; common phase y8 forced except rational records (y6,y7,y8,y12,y14)/q=(1,0,1,0,13),(1,0,1,1,1),(1,11,1,11,0). In the exceptions H0 unit and all used roots simple, so equal phases are exact equalities, zeros exact zero. Specialist independent replay gives first correction phase13: T=11,J=4⇒10; phase11:T=15,J=15⇒16; E2 residues 15,11,1.

All-low-inner effective degree9 local cubic gives unique nonzero marked phases y6,y7,y8=t(1,3,9). The outer bulk phases are an eighth-root torsor; y12,y14 both outer would require ratio −4/6=5, not an eighth root of unity in F17, so both are inner. For tau=v(t)<1, divide low normalized equations by b9 unit: bare light shifts do not enter at leading order; light perturbations multiply t b10/b9 or higher terms. Fixed p-carries have valuation ≥1. Projection of low root equations has nonzero coefficients for t (b10 unit) and t^8/17, forcing tau=1/7 (otherwise a unique smaller order). At this depth E1 gives only (y12/t,y14/t)=(1,3),(9,9), actual equalities by local simple roots. Independently solving the 3×3 first-digit system gives normalized y7/t=3+5t+..., y8/t=9+11t+..., t^7/17≡13. E2=13 or5 respectively, both nonzero at depth2/7. For tau≥1 all inner heavy shifts have depth≥1, while the centroid light gradient of E17 is 13 omega; individual free light gradients y9,y10,y15,y17 are zero. Thus the depth1/2 term is unique and nonzero. This verifies the remaining inner cases.

## 3776 final k2 branch (also relevant 3680 mixed pattern)

J={12,13,15,16,17}, F=(6,7,8,9,10,11,14,18), pattern 00000101. First unit b11=15; b12=7,b13=6,b14=0,b15=−1,b16=1,b17=−1,b18=1,b19=−1,b20=1 mod17. After the prior finite phase census, only nontrivial P=(0,0,7,13,0,1) remains, the coordinate q=y8=y9 outer, with y10/q=x,y14/q=y both deeper. Normalize c_i=A_i b_i q^(i−11)/(A11 b11), hence c11=1,c12=8q first correction. Pure E1=15(y10−y14), E2=7q² at x,y deeper, so x−y=12q+o(q). Light corrections deeper than q².

Three cases for (y6/q,y7/q): A=(3+v,w), B=(3+v,3+v) (phase3 simple implies exact equality), C=(w,3+v). H=P−P(1)z^11 R(qz)/R(q), with R ratio=1−3q(z−1)+O(q²). Exact symbolic first-degree recurrence independently gives:
- A: c6=14q+14x+3w; c7=12w; H(3+v)=13q+6x+4v+2w.
- B: c6=15q+9x+13v; c7=4q+14x+v; H(3+v)=8q+14x+7v.
- C: c6=0; c7=4q+14x+v; H(3+v)=13q.
Here each displayed equation denotes the linear jet, not the complete polynomial.

H0 double allows exactly two deeper nonzero root slots beyond the fixed zero of multiplicity6. At deeper scale g with v(g)<v(q), E requires x,y identical phase. If nonzero, two distinct marks (as given by the branch's p5 inequality) exhaust the slots: c7=−14x=3x, conflicting with A/B c7=12x (from c6 or H linear relation). If both phase zero, nonzero y10 already consumes at least one deeper slot, leaving only one possible largest nonzero phase; its sum cannot vanish, conflicting with c7=0. In C, if y6 has nonzero phase at g, Hasse6 minus root equation is 6c7+27c8 y6=0, c8=7; the two root phases are y6 and12y6, distinct nonzero. This prevents x,y sharing phase. If y6 phase zero, a remaining nonzero deeper Hasse6 witness in effective degree7 is impossible because Hasse6 minus root at r gives6r. Thus deepest cluster scale is exactly the q digit (cannot be smaller since x−y=12q).

At q digit, B H fixes v=11q−2x then c6 residual5q; C H residual13q. A c6 gives w/q=1+x/q. If w/q!=0, root phases are {w/q,7w/q} by c7=12w and c8=7. Test x/q=0,w/q,7w/q: first gives w/q=1,y/q=5 not allowed, second impossible, third gives x/q=13,w/q=14,y/q=1 not allowed. If w/q=0 then x/q=16,y/q=4, both nonzero with sum3, incompatible with c7=0. This confirms the final k2 lift after the phase census, not the other masks' separate phase censuses.

## Paired 6592/6400 generic repeated outer r12: interpolation audit

Checkpoint p17_r12_outer_generic_fft_verifier.js constructs C=(z−1)^2(z−a)(z−c), R=z^11 mod C, D=R3, Qhigh=z^6+5z^5+c10 z^4 with c10=13a+2a², c9=c³−3c²−10c10 c; N=Qhigh mod C, A=N3+c9, H=D(Qhigh−N)+A(R−z^11). This is the D≠0 branch, generic a,c distinct and neither 0 nor1. Q6,Q7,Q8 are the relevant low Hasse equations; F6=Res(Q6,H)/(ac), F7=Res(Q7,zH), F8=Res(Q8,zH).

Independently at 30 distinct pairs (a,c)=(gen^(131k),gen^(271k)) in the stated GF17^4 field (generator packed17, modulus x^4−7x^3−7x²+6), construct C,R,N,H directly by univariate remainders rather than the symbolic bivariate map. All 90 resulting values match the stored Fi checkpoint exactly. The symbolic H coefficient maximum a-degree vector is (10,10,10,10,10,8,8,−∞,−∞,−∞,−∞,3); c-degree vector (11,11,11,11,8,8,8,−∞,−∞,−∞,−∞,3). Independently applying maximum-weight assignment to the Sylvester determinant supports gives first bounds (156,163),(156,163),(146,152), before removing ac from F6. Thus the 160×174 grid has strict degree margins. Applying the same independent assignment algorithm to actual Fi support gives second a-degree bounds 27736 and25770, both strictly below27840.

Coset3 was independently calculated by direct sparse evaluation of Fi at a=gen^(12k+9), k=0..6959, followed by exact fixed-degree resultant computation (not FFT evaluation of Fi). Both result arrays have length6960, base36 fixed-width4. The checkpoint p17_r12_outer_generic_coset3.json was committed as 0a169274516e3f64e54ee84ffca8e6a24bd3b412. The inverse Fourier combine, factor filtering, and remaining specialization are separate steps; this audit does not claim the generic branch is eliminated until those are completed.

### Final independent generic candidate audit (completed)

Recombined the four exact coset checkpoints independently: both inverse Fourier outputs entirely in F17, degrees 27493 and25584, leading coefficients6 and4. An independently coded naive Euclidean F17 gcd took17945 steps and yielded monic degree6541. Multiplication of the following packed ascending base17 factors with their given multiplicities equals this gcd coefficient-for-coefficient:

- g1^1, 31^2, 91^276, 1e1^1, b01^1, 211^1;
- gg5d511^272, 5f7a33a1^272, e60550a4b71^272.

Every factor is independently irreducible: iterated Frobenius x→x^17 in each monic quotient gives gcd(m,x^(17^j)−x)=1 for every j≤floor(deg(m)/2), and final Frobenius x^(17^deg(m))=x.

Evaluate all three Fi checkpoint arrays in each extension quotient. The c-polynomial joint gcd degrees are respectively 0,0,16,0,0,0,16,16,16. In each of the four degree16 cases, independently compute D(c)=sum_{i+j≤8}(9−i−j)a^i c^j. Repeated gcd-and-exact-division with D removes a linear factor at each of sixteen iterations, leaving a unit. Thus no candidate has D≠0. This proves elimination of the generic repeated-outer branch subject to its stated branch premises, independently of the first specialist’s candidate code.
