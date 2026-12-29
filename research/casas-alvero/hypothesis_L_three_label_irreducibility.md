# Three-label irreducibility obstruction for arbitrary witness words

**Proved conditional exclusion of a complete all-degree class, not general Hypothesis L.** For Ghosh's normalized homogeneous word, assume there are exactly three distinct labelled witness centers, 0 (the repeated root), a,b. Let n>=4, q=n-2, r=n-3, and a_1,...,a_q in {0,a,b} with both nonzero labels used. Set D_0=U_0=1, U_{-1}=0 and
```
D_d=-sum_{e<d} binom(n-e,d-e)(-a_d)^(d-e) D_e,
U_d=D_d-(a+b)U_{d-1}-ab U_{d-2}.
```
Here D_d are signed coefficients from the triangular Hasse conditions and U_d are the coefficients of the formal quotient D(T)/[(1+aT)(1+bT)]. Because both nonzero labelled roots occur and 0 is repeated, actual homogeneous obstruction implies U_r=U_q=0: after removing a,b there are at most n-4 further nonzero roots. **Any common projective root of U_r,U_q forces BOTH binary forms to be reducible over Q.** Thus irreducibility of either form, in arbitrary degree and independent of how many switches occur, suffices for exclusion.

## Pascal inequalities
For J subset {m,...,n-1}, m>=2, define monic P_J supported on J union {n}, with Hasse derivatives of orders in J zero at1. Strict positivity of admissible Pascal minors (row indices componentwise <= column indices, via nonintersecting lattice paths) means the coefficient signs alternate and P_J(1) has sign (-1)^|J|. For Hasse order l below m, P^[l](1)/P(1) equals the quotient of appended-row Pascal determinants. More generally the determinant obtained by appending row w_j=binom(j-s,l) above rows binom(j,k), k in J, is strictly positive for 0<=s<=m-l, l<m. Proof: s=0 ordinary Pascal. Otherwise factor via B_(h,j)=binom(j-s,h) and A first row delta_(h,l), lower rows binom(s,k-h). Lower rows vanish for h<l, so A minors nonnegative by first-row expansion and total nonnegativity of the binomial Toeplitz matrix (I+shift)^s. One positive term in Cauchy–Binet selects h=l and h_k=k-s+1, common Toeplitz shift s-1, with positive B minor because next exponent >=k+1. Thus the appended row evaluation divided by P_J(1) is positive.

For J subset {3,...,n-1}, let x(J)=P'_J(1)/P_J(1), y(J)=P_J^[2](1)/P_J(1). Shifted row s=2,l=1 gives x>2. Strict monotonicity y(J union {k})<y(J) for k notin J: let A_l(J) be Pascal determinant with rows {l} union J, columns J union {n}. The determinant Pluecker identity gives
```
A_2(J+k) A_0(J)-A_0(J+k) A_2(J)
=-det Pascal(rows {0,2}+J, cols J+k+n) * det Pascal(rows J+k, cols J+n)<0.
```
All minors on RHS positive. Thus y(J)>=y(full)=n/(n-2)>1 (full set polynomial obtained by thrice integrating the shifted power).

## Collapse nonvanishing
At (a,b)=(1,0),(0,1),(1,1), the truncated signed D_e coefficients give P_J with J equal to derivative orders n-e at selected center1, m=n-d>=2. At single1, U_d=(-1)^d P_J(1) nonzero. At double1, U_d=(-1)^d sum (j-m+1)c_j nonzero by s=m-1,l=1 shifted-row positivity. Thus U_r,U_q and U_(r-1) are nonzero at all three collapses. Exact degrees r,q. If U_q irreducible, degrees alone exclude common projective root. If U_r irreducible and shares a root then U_q=(alpha a+beta b)U_r. Ratios R_xy=U_q(x,y)/U_r(x,y) must obey R11=R10+R01 and the derivative of R(1,z) everywhere must be R01.

## All cases for U_r irreducible
A. Final center0: D_q=0 implies R10=R01=-1, R11=-2-U_(r-1)(1,1)/U_r(1,1) != -2. Contradiction.

B. Final center a (rename b if needed). Let J,K be derivative orders >=3 whose centers are a,b, J*=J union K. From the generating quotient and final order2 at a, R10=-1+y(J), R01=-1, R11=-2+L(J*), L=(y+x-3)/(x-2). Hence L(J*)=y(J) necessary.

B1. If order3 center0, J* uses orders>=4. Shifted row s=3,l=1 gives x>3, so L-y=(x-3)(1-y)/(x-2)<0; L(J*)<y(J*)<=y(J).

B2. If order3 center b, put J0=J* without 3, x=x(J0), y=y(J0), d=P_J0^[3](1)/P_J0(1). Adding derivative row3 gives P_J*=P_J0-d P_J0(1)X³. Therefore x*=(x-3d)/(1-d), y*=(y-3d)/(1-d). Sign reversal of P(1) and x*>2 imply x-2-d<0. Shifted rows s=3,l=1 and s=2,l=2 give x-3>0 and y-2x+3>0. Thus
```
L(J*)-y = [(d-x+3)(y-3)-2(x-3)]/(x-2-d)<0
```
because d-x+3>1 and y-3>2(x-3)>0. So L(J*)<y(J0)<=y(J).

B3. If order3 center a, normalize a=1,b=z. R(z)=U_q/U_r would be linear of slope -1. Let P_z(X)=sum_{e<=r}(-1)^e D_e(1,z)X^(n-e), P=P_0=P_J, A=P(1), C=P^[2](1), y=C/A, A4=sum of coefficients of P of powers >=4=P_(J without 3)(1). Thus A4/A<0. Dots denote parameter derivatives at0. Generating quotient gives U_r(0)=(-1)^r A, dot U_r=(-1)^r(dot A+A4), U_(r-1)(0)=(-1)^(r-1) A4, D_q=(-1)^r P_z^[2](1). Hence
```
R'(0)+1=(dot C A-C dot A)/A²-(y-1) A4/A.
```
Differentiating Hasse rows in parameter z at0 gives dot P=sum_{k in K} lambda_k Q_k, with Q_k monic degree k supported on {k} union (J below k), derivative rows J below k at1 zero, lambda_k=-(k+1)c_(k+1)(P). This identity follows by matching coefficient rows at0 and derivative rows at1. For nonzero lambda, alternating cofactor signs imply lambda_k Q_k(1)/A<0: if H=#J above k,T=#J below k, c_(k+1) sign (-1)^H, Q_k(1) sign (-1)^T, A sign (-1)^(H+T). Also y(Q_k)<y(P): P_(J+k)=P-P^[k](1) Q_k, and y_new<y_P by strict monotonicity. The coefficient -P^[k](1) times Q_k(1)/P_new(1) is positive (appended row k sign (-1)^T relative to row0, Q_k(1) sign (-1)^T, P_new(1) opposite P(1)). So strict monotonicity forces y_Q<y_P. Every sensitivity term lambda_k Q_k(1)/A*(y_Q-y_P)>0, whence (dot C A-C dot A)/A²>=0. Since y>1 and A4/A<0, R'(0)+1>0, contradicting slope -1.

All cases exclude common roots if either form irreducible.

## Independent finite checks and limitations
Coordinator exact BigInt recurrence independently replayed all words containing both nonzero labels, counts n4..12: 2,12,50,180,602,1932,6050,18660,57002. ZERO satisfy the necessary collapse ratio identity R11=R10+R01. Specialist exact SymPy factorization through n10 gives no words with BOTH forms reducible; U_r alone sometimes reducible (n6 word 0102 gives U_r(1,z)=-(z+1)(z²-14)). The all-degree obstruction is rigorous, but does not prove that both forms cannot be reducible or cannot have a common proper factor. This remains a genuine algebraic gap even in the three-label class. No claim that unrestricted Hypothesis L is closed. Ghosh v3: https://arxiv.org/html/2501.09272v3.


## General adjacent nondivisibility, any affine origin
For every d with 1<=d<=n-2, arbitrary centers a_1,...,a_(d+1) in {0,a,b}, U_d does not divide U_(d+1). Proof repeats the previous argument with m=n-d, J,K orders >=m, y=P^[m-1](1)/P(1), x=P'(1)/P(1). Shifted row s=m-1,l=1 gives x>m-1; monotonicity of y uses Pascal Pluecker rows0,m-1, and full J gives y=n/(n-m+1)>1 when m>=2. Collapse denominator U_d nonzero at all three points (m>=2), numerator nonzero at both axes. For m>=3 and final center nonzero, ratio identity necessary L(J*)=y(J), L=(y+x-m)/(x-m+1). If previous center0, min exponent m+1 implies x>m so L-y=(x-m)(1-y)/(x-m+1)<0. If previous center opposite, take J0 without m, d0=P^[m](1)/P(1); adding row m gives x*=(x-m d0)/(1-d0), y*=(y-m d0)/(1-d0). Sign reversal and x*>m-1 give denominator x-m+1-d0<0. Difference L(J*)-y has numerator
```
(d0-x+m)(y-m)-(m-1)(x-m).
```
It is positive: shifted positivity gives x>m and y-m>(m-1)(x-m), since for j=m+u
```
binom(j,m-1)=m+(m-1)u+sum_{l=2}^{m-1}(m-l)binom(u+l-1,l)
```
and each shifted appended row s=m+1-l,l is positive (min exponent>=m+1). Also d0-x+m>1. Thus L(J*)<y(J0)<=y(J). If same previous center, repeat sensitivity proof verbatim with A_{m+1}=P_(J without m)(1), Hasse evaluation m-1 replacing order2; its sign is opposite A, and variation polynomial at k in K has degree k>m, so monotonicity proof of y_Q<y_P still holds. Final center0 ratio proof unchanged.

For m=2, y=x. Final nonzero center a forces R11=-2+(y+x-2)/(x-1)=0, R10=-1+x(J), R01=-1; linear identity would force x(J)=2. If order2 not marked a, min exponent>=3 gives x>2 by shifted row positivity. If order2 marked a, same Pascal identity with evaluation row1 and monotonicity gives x(J)<=x({2})=(n-2 binom(n,2))/(1-binom(n,2))<2. Final center0 as before. Thus all adjacent forms nondivisible, including last pair without a repeated zero label.

Choose any of the three distinct selected labels as affine origin and use complete derivative word length n-1. Then actual CA forces U_(n-2)=U_(n-1)=0 because after removing two nonzero selected roots and one zero root the leftover elementary coefficient series has degree <=n-3. Common factor cannot be a or b (axis collapses nonzero); nondivisibility gives that if either form is irreducible in any origin choice, no candidate exists.

If final zero run has length L>=1 in word length q=r+1, recurrence U_j=-(a+b)U_(j-1)-ab U_(j-2) throughout that run. Axis nonvanishing makes gcd(U_j,U_(j-1)) equal gcd(U_(j-1),U_(j-2)) up to scalar. Thus gcd(U_q,U_r)=gcd(U_(r+1-L),U_(r-L)); for r-L>=1 its degree <=r-L-1 by adjacent nondivisibility, while r-L=0 gives gcd1. This is a genuine bound for trailing repeated-zero blocks, not all words.

Specialist exact irreducibility census extended through n12 (57002 words, 182 U_r reducible, none both reducible); all lower n also no both-reducible. Independent ratio replay through n12 recorded above. No proof of general disjoint reducibility: possible common proper factors still need exclusion.


## Hostile example: both reducible really can occur
Specialist structured search at n16, q14 word (0,0,0,0,0,1,0,0,0,0,0,2,0,0), produces dehomogenized
```
U_r=(z+1)(1819z^12-z^10-z^8-1673673z^6+8007z^4+8007z²+8007)
U_q=-(z²+z+1)(1819z^12-z^9-1673673z^6+8007z³+8007).
```
Exact gcd=1. Thus blanket disjoint reducibility is FALSE, although both-reducible remains necessary and not sufficient for a common root. Census through n13 no both-reducible (n13 all 173052 words U_r irreducible). This is not a CA counterexample; trailing zero-run propagation also applies.

For the complete derivative word, full forced polynomial f_0 having f_0(0)=0 can be divided by S=X(X-a)(X-b): f_0=S Q + A X²+B X. Then U_(n-2)=(-1)^(n-2) A, U_(n-1)=(-1)^(n-1)[B+(a+b)A]. Translating origin to c in {a,b}, subtract f_0(c), remainder has quadratic coefficient unchanged, linear coefficient B+2cA, and new selected-root sum a+b-3c. Thus higher form becomes (-1)^(n-1)[B+(a+b-c)A] and lower form invariant up to GL2 variable change. Common factor divides every pencil member U_(n-1)+ell(a,b)U_(n-2) for homogeneous linear ell. Consequently a single irreducible pencil member rules out common roots even if both original forms reducible. No proof of universal existence of such a member; that would require substantive new coprimality proof.

Rotational special case: if f(omega X)=omega^n f(X) and every nonzero witness is in a single primitive omega-orbit, rotate them to1; coefficient support contains only degrees congruent n mod ord(omega), and every remaining nonzero support derivative order must be witnessed at1 (cannot be witnessed0 because its coefficient nonzero). f(1)=0 together with precisely those Hasse constraints gives square strictly positive Pascal minor, contradiction. For n even and all odd complementary-order centers0, U_r(1,-1)=0 as D_odd=0 and denominator1-T², but z+1 cannot be a common factor when full word forces evenness. This explains some symmetry-induced reducibility.
