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
