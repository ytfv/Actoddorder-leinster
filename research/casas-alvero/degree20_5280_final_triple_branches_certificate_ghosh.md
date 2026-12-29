# Degree 20 mask 5280: two final p=17 triple branches

**Scope.** This closes the two previously outstanding p=17 projected triple patterns
`000110011` and `000001011` for mask 5280, under the existing multiplicity-six
normalization and projected-label reduction. Together with the separately audited
other triple and cube exclusions this closes mask 5280. It does NOT establish
the unrestricted Casas–Alvero conjecture.

## Conventions and exact local obstruction

Free labels F=(6,7,8,9,10,12,14,15,17); centroid indices J=(11,13,16,18).
Translate the multiplicity-six root to 0, normalize the actual light root
y17=1. Write the centroid c=1+omega; the other light root is
d=1+2omega+O(omega^2), with v17(omega)=1/2 in both patterns (the
unit constants R1(1) are 4 and 11 respectively).

b20=1, b_i=-sum_{j>i} binom(20-i,j-i)b_j y_i^{j-i}.
Let W_i=(binom(20,i)-binom(3,i-17))/17, treating out-of-range binomial
coefficients as zero. Then f=X^17[(X-c)^3-(1-c)^3]+17R,
E=R(1)=sum W_i b_i=0. All calculations below are in GF(17) unless indicated.
If the outer nonzero heavy-root scale q has v(q)=1/(17-r), write
B_i=q^(i-r)b_i and Y_i=y_i/q; P(z)=sum_{i=6..16} W_i B_i z^(i-6).
The root equations are represented by
G(z)=W(q)P(z)-P(1)z^11 W(qz), W(X)=(X-c)^3-(1-c)^3.
The leading H=P0-P0(1)z^11; multiplying G by -1 makes its q-jet
H+q[-3P0+3P0(1)z^12] plus the coefficient jets. This convention is used
for the r11 numerical matrices. Light shifts first enter at depth 1/2.

Local degree 7/8 exclusion: if H has a zero of multiplicity l=1 or 2
and y6 (and y7 for l=2) are inner, normalize the largest nonzero inner
root radius. The effective residual is degree 6+l with origin
multiplicity at least 6 and all still-needed Hasse witnesses at inner
roots. In degree 7, X^6(X-a) has derivative-6 root a/7, not 0 or a.
In degree 8, X^6(X-a)(X-b), a,b nonzero, derivative-6 witness at a
requires b/a=7/2=12 (or inverse10); derivative-7 root=(a+b)/8 requires
b/a in {16,7,5}. No match. If one of a,b=0, derivative-7 still
cannot meet a root. Thus effective degree 7/8 is impossible. The inner
residual cannot be a monomial after maximal-radius normalization.

## Pattern 000110011, r=9

Heavy y6,y7,y8,y12,y14; light y9,y10,y15,y17. Base b9..20 =
(1,3,10,0,6,0,16,1,16,1,16,1). Leading E1=7y8+4y12+6y14.
At scale q v(q)=1/8, normalize first nonzero low phase to 1.
Use B9=1, W6..9=(2,4,15,3), recurrence B_i=-sum binom(20-i,j-i)
B_jY_i^(j-i). Require H at every nonzero low phase. RGS partitions
(0 denotes zero, labels numbered in order of first nonzero occurrence)
yield exactly 24 finite fields/records, Appendix A. For first six with
y6 phase0, H0 order1 or2 and local degree7/8 obstruction applies.
For the remaining 18, y6=1. If a=y7/q,b=y8/q,p=y12/q,h=y14/q,
E1 yields h=13b+5p in the residue field. Compute gcd(zH(z), (13b+5z)H(13b+5z)).
For every field this gcd is linear p=b, except record 7
Y=(1,0,1), gcd z(z-1), and record18 Y=(1,11,1), gcd (z-1)(z-11).
Every used nonzero phase is simple, except record11 Y=(1,1,0)
where H(1) double but H0 unit.
For common p=h=b, all three labels at b are exactly equal (or exactly
zero by H0 unit). The first frozen-light E coefficients are:
E1=7b+6h+4p;
E2=-6a²-5ab+5b²-5bh+3bp+2h²+6hp.
Thus common E2=-6(a-b)^2; if a=b exact then E3=-3(a-1)^3.
This gives nonzero leading term except all1. The repeated record11
has all b,p,h exactly zero, so E2=11 even if phase1 roots split.
When all1, E4=13, P1=2; 17/q^8=9 and omega²/q^8=15, so omega/q^4=±7.
Light directional gradient13 for each possible choice of the free
light roots; E/q^4=13+13(±7) nonzero.

Three noncommon rational phase tuples [y6,y7,y8,y12,y14]/q:
(1,0,1,0,13), (1,0,1,1,1), (1,11,1,11,0).
All nonzero phases simple, H0 unit. Run exact first q coefficient
of G at the variable nonzero phase. For phase13 T=11,J=4,
correction=10; for phase11 T=15,J=15, correction16 (here G as
displayed without negation). Final E2=15,11,1 respectively.
No outer branch survives.

If all low inner, E1 forces both high marks inner as well (otherwise
the two nonzero heavy outer phases satisfy ratio -4/6=5 in GF17,
which is not a ratio of distinct outer phases in mu8; the outer
residual is z^3 times a binomial in z^8). Effective degree9 CA
classification over alg closure: RGS partitions, monic recurrence
c9=1,c_i=-sum binom(j,i)c_jY_i^(j-i), demand remainder zero modulo
product of distinct nonzero labels. Unique Y=(1,3,9), all roots
simple; y6 phase0 impossible. High marks are actual low roots or zero.
The residual E1 possibilities include (p,h)=(1,3),(9,9).
At inner scale t, perturb normalized low equations at roots 1,a,b.
Jacobian J=[[9,1],[11,4],[14,3]], first higher term T=(5,5,13),
outer term O=(11,9,12). Projected determinant values 9,15 are
nonzero; balance yields vt=1/7 and t^7/17 residue13.
Use L=t^8/17 as third analytic variable: Jacobian [J,O] invertible.
The three normalized root equations solve ratios and L as analytic
functions of t and light shifts, with integral coefficients, by
multivariate Hensel/implicit iteration. This is valid for every high
assignment since high equal-phase roots are exactly equal. Terms from
light changes in ratios contribute only t*omega to E. Pure t powers
have depths integer multiples of1/7, none equal1/2. If any earlier
coefficient is nonzero, E impossible; else at depth1/2 only
nonzero light gradient13*omega survives. Thus all-inner excluded.

## Pattern 000001011, r=11

Heavy y6..10,h=y14. Light marks y12,y15,y17. Base b11..20 =
(15,7,6,0,16,1,16,1,16,1). Light directional E gradient=6 for all
four assignments, at depth1/2.
Frozen-light expansions (homogeneous in the heavy labels):
E1=-2y10+2h.
E2=6y10²+6y10 h+3y10 y9-5h²+7y9².
E3=4y10³+8y10²h+8y10²y9+2y10h²+8y10hy9+5y10y8²+
7y10y8y9+h³-4hy9²+4y8³+5y8y9²+3y9³.
If h=y10, E2=7(y10-y9)^2, and if y9=y10 too then
E3=4(y8-y10)^3.

### All-low-inner
Effective degree11 CA over GF17 alg closure, normalized y6=1:
(1,0,1,0,1),(1,1,0,1,1),(1,0,15,15,1),(1,1,0,0,16),
(1,0,10,10,13),(1,11,4,1,0),(1,9,6,9,0).
Exact RGS enumeration using monic coefficient recurrence as above;
all seven P squarefree, low Jacobian rank4. Projected (T,O)
rows (15,8),(2,3),(7,12),(16,3),(15,6),(10,3),(12,16)
are nonzero, giving balance inner depth1/5. The sole y6 phase0
candidate (0,1,1,1,0) has simple zero, impossible by degree7.
For seven unit-pivot tuples, E1 forces h=y10 exact (simple phase
or exact zero), E2 depth2/5 forces y9=y10 exact, leaving only
(1,1,0,1,1). E1,E2 vanish identically, E3 deeper than1/2.
Light gradient6 contradiction.

### Outer case with y10 nonzero phase: simple or coincident

Normalize q=y10, vq=1/6. If h,y9 both y10 exactly, E3 gives
L=omega/q³=5(b-1)^3, b=y8/q. L²=-11/P1, so
P1(b-1)^6=5. B10=3,B9=9,B8=11b+6b²+15b³,
P=c0+c1z+15B8z²+10z³+15z⁴+11z⁵.
For b nonzero and not1, H(b)=0 and P1 relation solve c0,c1
with denominator (b-1)^7; resultant in y7 of recurrence polynomial
and zH, and similarly y6, have degrees136,147 and gcd factors only
b,b-1. For b=0: P1=5, c0+c1=3. Exact Groebner gives y6=0,y7=4,
c1=3,c0=0, H0 simple, degree7 impossible. b=1 impossible.
This covers simple H(1), since E1 and E2 force actual equalities.

### Outer repeated nonzero phase: generic elimination

If h or y9 distinct but phase1, H'(1)=0. Put
u=y9/q,v=y8/q,w=y7/q,x=y6/q.
B10=3,B9=u+8u²,B8=5B9v+6v²+15v³.
P=c0+c1z+15B8z²+3B9z³+15z⁴+11z⁵.
H=P-P1 z11. H'(1)=0 determines
c0=16u²v+15u²+2uv+4u+6v³+16v²+13c1+3.
After this substitution H(u)=0 gives c1=N/A after cancelling (u-1)²,
where A=3u9+6u8-8u7-5u6-2u5+u4+4u3+7u2-7u-4
(exponents indicated by digits), and N is computed by
A=coeff_c1 H(u)/(u-1)², N=-H(u)|c1=0/(u-1)² (same common scaling).
Hnum=A H|c1=0+N coeff_c1 H. F=Hnum(v) strip factors
u,u-1,v,v-1,v-u maximally. Bidegree(10,11),total11,75 terms.
For generic u,v distinct nonzero from1 and one another, A≠0,
use R=Res_w(4AB7-N,wHnum(w)),
S=Res_x(2AB6-Ac0,xHnum(x)), B6 uses B7=N/(4A).

**Deterministic exact elimination certificate.** Over GF17^3 with
xi³+xi+3=0 evaluate u at all 2456th roots of unity (primitive
element found by testing orders). For A(u)=0 set samples0;
else quotient by monic F in v (leading constant5). Compute c0num
=A*c0|c1=0+13N, Pnum=(c0num,N,15AB8,3AB9,15A,11A).
In quotient, polynomials fw and fx in variable z are
fw=[-N,-4A*C(13,1)B8,-4A*C(13,2)B9,-4A*C(13,3)B10,-4A*C(13,4)B11];
fx=[-c0num,-28*13*N,-2A*C(14,2)B8,-2A*C(14,3)B9,
-2A*C(14,4)B10,-2A*C(14,5)B11].
Normalize monic (lc scalar unit). Compute multiplication matrix
of z Hnum(z) in quotient by fw or fx, via Horner remainder and
columns r,zr,...; determinant subset DP over at most32 masks.
Multiply lc(f)^12 to recover nominal resultant. Sample
A(u)*Res_v(F,R) and A(u)*Res_v(F,S) by Euclidean resultant.
Inverse DFT; all coefficients in GF17, degrees1819,1950.
Monic gcd degree441=A_monic^49 only. Bound: Hnum(u)=0 gives
P1num*u^11=Pnum(u), hence deg_total P1num<=3 because rhs<=14.
Thus zHnum total<=15; fw<=13,fx<=14. Resultants total degrees
<=168,183; outer degree<=9+11*183=2022<2456. No alias.
All generic A≠0 cases excluded.

A0 factors u=5,6, u³-6u²-6u+6, u⁴+2u³-2u²+1.
In each quotient by (factor,N), v(v-1)A(v) is unit (lex GB1 after
adjoining). Solve c1 from H(v), compute same low resultants by
pseudo Horner determinants (all leading scalars units); adjoining
R,S gives lex GB1 in all four cases. For reproducibility, cubic
quotient reduced R=-2u²v²+5u²v-2u²+7uv²-8uv-2u-7v²-8v+6,
S=8u²v²-2u²v-6u²-4uv²+6uv-8u-4v²+2v-3.
Quartic R=-3u³v²+4u³v-3u³-3u²v²-6u²v+3uv²-u-2v²+v+3,
S=-6u³v²+6u³-5u²v²-2u²v+6u²+4uv²+7uv-5.
Here pseudo Horner uses l*z per multiplication; scales result by
unit, not affecting ideal.

### Repeated nonzero phase, degenerate low labels

u=0/1: solve H(v) for c1 as above, y7/y6 univariate resultants
gcd v+4 for u0, unit for u1. Separately v=0,1,6 (u0), v=0,1
(u1), compute resultants in c1. Only Y=(y6..10)/q:
(1,16,6,0,1),(1,0,13,0,1),(14,1,0,1,1),(11,1,0,1,1).
For u0, E1/E2 force h/q=1+5q+o(q). First DD and simple-root
rows full rank force q corrections (8,7,10) for x,w,v first tuple,
(14,12) x,v second. H phase1 mult3/2 respectively. Second tuple
y6 offset14 not0/5 invalid. First has 3 distinct roots offsets
0,5,8; second divided difference q coefficient7+13*8=9 nonzero.
For u1 H phase1 double,H0 unit. If h distinct, E1/E2 force h
offset0, hence y7 offset0. First DD+simple root rows J=[[4,13],[9,6]],
T=(16,16) or J=[[1,8],[11,9]],T=(15,2), yield y7 offset7/13,
contradiction. If h=y10 but y9 distinct, y7 offset0 or D=y9 offset,
add 14D to DD; both linear systems full rank, forcing q-depth,
so E2 deeper than q³. E3 requires P1=5; actual P1=3.

u nonzero not1, v=0 or u: resultant gcd1. v=1 gcd
(u+4)(u+7)^2(u-8)^6, low tuples
(13,1,1,13,1),(0,10,1,10,1),(0,0,1,8,1),(0,2,1,8,1).
First H1 double, h offset6, y7/y8 offsets0 or6, y6=y9
phase13 simple with common shift X. DD slope10 in X nonzero,
all 4*17 first-digit assignments inconsistent. Second H0 simple,
inner degree7 impossible. Third x=w=0 inner degree8 impossible.

**Fourth singular case Y=(0,2,1,8,1).**
q=y10, h/q=1+7q+o(q); y8=y10 or h exact (H1 double).
Set x=y6/q (nonzero inner), w=y7/q,u=y9/q. c2=11.
Subtract normalized root and Hasse6 recurrence, divide x:
-6c1-27c2 x+O(x²)=0, so x comparable c1 (both nonzero).
c1=O(min(v(w-2),v(u-8),vq)); c0 quadratic in these changes.
First outer simple-root/DD rows in w,u columns (5,1,4),(9,12,14)
rank1 kernel (1,7). If fractional change t=w-2 has vt<vq,
then u=8+7t+o(t), c1=3t+o(t), x=2t+o(t).
Write beta=u-8-7t; if vbeta<min(2vt,vq), nonzero linear column
J=(5,1,4) yields contradiction. Otherwise exact jet at
Y=[2t,2+t,1,8+7t,1] with B11=15,B12=0 gives t² rows
Q=(7,1,11) for G(w),G(u),G^[1](1); H0 jet=(0,0,1),
H1 jet=(0,3,1). At q digit use B11=15+6q,scaled B12=7q,
G=H+q[-3P+3P1 z12], y8 offset0 or7, DD adds7 H^[2](1).
T=(11,7,1) or (14,7,5). det[J,Q,T]=5 or1.
Hence projected Q,T independent; if 2vt<vq, >vq, or =vq,
respectively Q alone, T alone, or their nonzero combination
cannot vanish modulo span J. If no fractional t, x=O(q)
by local relation, c0 first correction0, T not span J.
No hidden assumption of integral q exponents.

### Outer y10 phase zero, y9 nonzero phase

Normalize q=y9. E1 h phase0. H0 cannot be unit (otherwise
h=y10=0 and E2 contradiction). B10=0,B9=8,B8=-2v³+6v,
P=c1z+15B8z²+7z³+11z⁵. If H0 simple y6 outer x≠0;
if double c1=0. Solve H(v) for c1=N/A, A=v-v11 after
common v(v-1) strip. Resultants w and x (divide x recurrence
and H(x) by x if x≠0) give gcd factors v-6,(v+4)^2,v^4,
degree8 A factor; c1=0 gcd v²,(v+4)^2,degree8 A factor.
A0 incompatible N≠0. v=0,1,6,13 constant-c1 resultants
produce only:
v0 c1=11,w=±1 or ±sqrt5,x=±sqrt5;
v6 c1=10,w=x=7;
v1 c1=0,w,x=0 or3;
v13 c1=0,w=x=0.
For H0 simple, y10/h distinct one actual0 other sole deeper
root z; E1/E2 gives offsets (0,5) or (12,0), z=5 or12.
v6 q rows (root7,6,z) columns X,V=(9,2,14),(5,12,8),
first2 det13, both scans empty.
v0 choose x=sqrt5 by conjugation; y8 offset0 or z.
Phase x double, w linear correction W, x quadratic correction
K=xi². Rows G(x),G(w),G(z) coefficients W,K rank2 for
each w. Encode GF17² as a+17b with sqrt5:
w1 J=[[90,28],[6,0],[102,51]];
w16 [[216,28],[91,102],[187,51]];
w17 [[213,28],[213,62],[4,51]];
w272 [[93,28],[205,57],[13,51]].
Thus min(vW,2vxi)>=vq. At q digit each of 4 w *2 y10
offset *2 y8 offset assignments inconsistent, via same
q-jet with B11 first0 (h inner), B12=7q.
No fractional x escape.

v1 H0 double,c2=9; H(1),H(3) simple, y8=y9 actual q.
(x,w)=(3,3),(3,0),(0,3); both0 impossible local degree8.
h-y10=5q²+o(q²). Below q digit, if fractional inner
shift t then both nonzero inner roots phase t. For x3 rows
outer root3,c0,c1+18t columns X,t:
w3 (9,7,11),(1,14,2);
w0 actual0 (10,0,0),(15,1,1);
w0=t (10,0,0),(3,0,14).
Full rank forces shifts >=vq. For x0,w3, y6 nonzero inner
must be one of two roots at common t; effective quadratic
double nonzero root contradicts Hasse6 witness (other root
must be 7/2 times it). Thus t>=vq; c1 row11X+2t forces X>=vq.
At q digit enumerate X,A=y10 offset,W=y7 inner offset,
Z=y6 inner offset over GF17; B=h=A+5. Require c0 first=0,
G(3) first=0. If x3, nonzero marked offsets A,B,W (W only
if w0) at most2 distinct, if2 impose c1+9*sum=0.
If x0, use inner quadratic Q=c0_2+c1 z+9z²,
c0_2=-7c1 Z-28*9 Z², demand Q at all nonzero A,B,Z.
All three scans empty.

### Outer y10 and y9 phases both zero
If H0 unit, all zero-phase marks exactly0. If y8 phase0,
E3=0, nonzero light term impossible. If y8 outer1,
E3 requires P1=5, P=(7-c)+cz+4z²+11z⁵, exact resultants
in c (w and x recurrence/root) gcd1.
If H0=0 and y8 phase0: y7 outer1 gives c1=8, H0 simple,
y6 outer nonzero; gcd(B6/x,H(x)/x)=1. If y7 also0 and y6
outer, c0=1 contradicts H0=0. If H0=0,y8 outer1,
P=cz+4z²+11z⁵; nonzero x resultants gcd c only, and at c=0
w,x gcd roots0 only. If x inner, H0 simple impossible; if
double c=0 forces w=0; inner degree8 impossible.

All cases exhausted.

## Appendix A: low outer field records for r=9

These are the exact finite-field records. Coefficient arrays increasing
degree in the displayed generator; f monic irreducible. Y and H are
low phase tuple and residual polynomial. Rational fields use integers.
The classification can be regenerated by the RGS pattern list for
three labels 0/first nonzero1/next free label(s), recurrence, and
univariate or bivariate root equations with collision factors stripped.
The final distinct-label case uses the resultant in last phase and
subsequent gcd over each irreducible first-phase field (degree105
largest). Zero and repeated labels are separate patterns.

```json
[{"lab":[0,0,1],"f":null,"yf":null,"Y":[0,0,1],"H":[0,0,7,3,0,0,0,0,0,0,0,7],"deg":1},{"lab":[0,1,0],"f":null,"yf":null,"Y":[0,1,0],"H":[0,11,0,3,0,0,0,0,0,0,0,3],"deg":1},{"lab":[0,1,1],"f":null,"yf":null,"Y":[0,1,1],"H":[0,6,7,3,0,0,0,0,0,0,0,1],"deg":1},{"lab":[0,1,2],"f":[9,1],"yf":null,"Y":[0,1,8],"H":[0,5,5,3,0,0,0,0,0,0,0,4],"deg":1},{"lab":[0,1,2],"f":[3,16,1],"yf":null,"Y":[[],[1],[0,1]],"H":[[],[11,12],[0,7],[3],[],[],[],[],[],[],[],[3,15]],"deg":2},{"lab":[0,1,2],"f":[15,11,9,1,5,14,0,1],"yf":null,"Y":[[],[1],[0,1]],"H":[[],[11,12],[0,7],[3],[],[],[],[],[],[],[],[3,15]],"deg":7},{"lab":[1,0,0],"f":null,"yf":null,"Y":[1,0,0],"H":[3,0,0,3,0,0,0,0,0,0,0,11],"deg":1},{"lab":[1,0,1],"f":null,"yf":null,"Y":[1,0,1],"H":[11,0,7,3,0,0,0,0,0,0,0,13],"deg":1},{"lab":[1,0,2],"f":[12,2,1],"yf":null,"Y":[[1],[],[0,1]],"H":[[3,8],[],[0,7],[3],[],[],[],[],[],[],[],[11,2]],"deg":2},{"lab":[1,0,2],"f":[6,2,16,1],"yf":null,"Y":[[1],[],[0,1]],"H":[[3,8],[],[0,7],[3],[],[],[],[],[],[],[],[11,2]],"deg":3},{"lab":[1,0,2],"f":[6,2,7,13,6,14,1],"yf":null,"Y":[[1],[],[0,1]],"H":[[3,8],[],[0,7],[3],[],[],[],[],[],[],[],[11,2]],"deg":6},{"lab":[1,1,0],"f":null,"yf":null,"Y":[1,1,0],"H":[11,11,0,3,0,0,0,0,0,0,0,9],"deg":1},{"lab":[1,1,1],"f":null,"yf":null,"Y":[1,1,1],"H":[3,6,7,3,0,0,0,0,0,0,0,15],"deg":1},{"lab":[1,1,2],"f":[8,15,1],"yf":null,"Y":[[1],[1],[0,1]],"H":[[11,9],[11,12],[0,7],[3],[],[],[],[],[],[],[],[9,6]],"deg":2},{"lab":[1,1,2],"f":[15,7,5,6,15,15,16,12,13,1],"yf":null,"Y":[[1],[1],[0,1]],"H":[[11,9],[11,12],[0,7],[3],[],[],[],[],[],[],[],[9,6]],"deg":9},{"lab":[1,2,0],"f":[7,13,16,10,1],"yf":null,"Y":[[1],[0,1],[]],"H":[[3,0,8],[0,0,11],[],[3],[],[],[],[],[],[],[],[11,0,15]],"deg":4},{"lab":[1,2,0],"f":[1,5,3,15,3,2,9,1],"yf":null,"Y":[[1],[0,1],[]],"H":[[3,0,8],[0,0,11],[],[3],[],[],[],[],[],[],[],[11,0,15]],"deg":7},{"lab":[1,2,1],"f":[5,1],"yf":null,"Y":[1,12,1],"H":[2,11,7,3,0,0,0,0,0,0,0,11],"deg":1},{"lab":[1,2,1],"f":[6,1],"yf":null,"Y":[1,11,1],"H":[4,1,7,3,0,0,0,0,0,0,0,2],"deg":1},{"lab":[1,2,1],"f":[5,8,12,5,8,6,14,10,1,5,1],"yf":null,"Y":[[1],[0,1],[1]],"H":[[11,1,8],[0,12,11],[7],[3],[],[],[],[],[],[],[],[13,4,15]],"deg":10},{"lab":[1,2,2],"f":[7,3,7,16,16,16,16,16,16,16,16,2,1],"yf":null,"Y":[[1],[0,1],[0,1]],"H":[[3,8,9],[0,0,6],[0,7],[3],[],[],[],[],[],[],[],[11,2,2]],"deg":12},{"lab":[1,2,3],"f":[2,16,1],"yf":[[5,7],[1]],"Y":[[1],[0,1],[12,10]],"H":[[12,8],[10,3],[16,2],[3],[],[],[],[],[],[],[],[10,4]],"deg":2},{"lab":[1,2,3],"f":[11,16,11,1],"yf":[[2,7,4],[1]],"Y":[[1],[0,1],[15,10,13]],"H":[[14,6,13],[1,13,13],[3,2,6],[3],[],[],[],[],[],[],[],[13,13,2]],"deg":3},{"lab":[1,2,3],"f":[4,0,0,9,13,9,8,6,11,2,3,7,14,11,11,12,9,13,11,13,7,6,14,3,10,11,6,1,8,4,3,0,14,0,10,4,0,10,11,1,3,14,15,5,16,1,8,1,14,11,7,7,8,6,11,12,6,9,3,9,1,5,16,6,14,0,3,9,4,4,15,1,9,1,7,11,16,9,5,4,16,15,3,10,4,10,4,14,11,9,12,5,13,13,14,14,12,5,2,13,8,14,4,15,9,1],"yf":[[11,13,2,7,3,9,13,15,7,9,6,8,9,8,13,14,0,3,0,12,3,10,7,16,15,6,16,6,2,5,15,15,8,8,12,7,2,13,4,1,6,6,16,13,3,3,12,15,3,3,5,11,15,11,7,9,12,2,0,14,12,15,9,0,4,11,12,8,16,0,5,12,12,5,16,7,10,11,1,14,10,8,13,16,1,8,11,5,4,6,16,2,1,15,2,3,4,8,8,14,16,4,14,16,7],[1]],"Y":[[1],[0,1],[6,4,15,10,14,8,4,2,10,8,11,9,8,9,4,3,0,14,0,5,14,7,10,1,2,11,1,11,15,12,2,2,9,9,5,10,15,4,13,16,11,11,1,4,14,14,5,2,14,14,12,6,2,6,10,8,5,15,0,3,5,2,8,0,13,6,5,9,1,0,12,5,5,12,1,10,7,6,16,3,7,9,4,1,16,9,6,12,13,11,1,15,16,2,15,14,13,9,9,3,1,13,3,1,10]],"H":[[11,4,13,5,9,5,11,11,6,3,15,13,1,4,16,10,15,16,6,12,13,10,15,5,2,14,10,11,0,3,15,1,2,13,0,11,11,15,15,12,6,10,5,0,7,14,8,11,8,16,6,7,10,7,10,5,5,1,2,2,16,5,8,16,15,10,16,4,11,12,14,8,6,6,1,5,8,16,16,0,1,14,11,14,4,5,0,13,6,11,1,3,13,4,16,4,15,1,10,5,16,16,14,14,8],[13,4,8,1,5,6,3,8,13,16,8,6,9,0,12,2,10,4,4,4,2,9,2,15,2,13,7,11,5,6,5,7,10,6,13,5,1,0,3,2,2,16,15,7,15,14,7,8,10,4,8,1,13,1,10,6,5,0,7,8,1,4,8,5,3,3,1,0,2,8,2,7,0,8,1,1,2,7,16,1,3,1,3,4,8,12,2,7,14,11,1,7,14,9,10,13,3,15,4,10,11,15,16,4,3],[8,11,3,2,13,5,11,14,2,5,9,12,5,12,11,4,0,13,0,1,13,15,2,7,14,9,7,9,3,16,14,14,12,12,1,2,3,11,6,10,9,9,7,11,13,13,1,14,13,13,16,8,14,8,2,5,1,3,0,4,1,14,5,0,6,8,1,12,7,0,16,1,1,16,7,2,15,8,10,4,15,12,11,7,10,12,8,16,6,9,7,3,10,14,3,13,6,12,12,4,7,6,4,7,2],[3],[],[],[],[],[],[],[],[16,15,10,9,7,1,9,1,13,10,2,3,2,1,12,1,9,1,7,0,6,0,15,7,16,15,10,3,9,9,0,12,10,3,3,16,2,8,10,10,0,16,7,16,16,10,1,1,3,1,4,1,14,1,12,1,6,13,8,3,16,11,13,13,10,13,16,1,14,14,2,1,10,4,8,9,9,3,9,12,15,7,9,9,12,5,7,15,8,3,8,4,14,7,5,4,10,6,8,15,0,14,0,9,4]],"deg":105}]
```

## Verification status

All finite-field operations reported above are exact. The final
singular weighted jet was independently recomputed by another audit
agent; the final r9 rational exceptions were independently rechecked.
This document is a deterministic proof/checkpoint with explicit
arithmetic recipes, not a Lean proof or proof of all degrees.
