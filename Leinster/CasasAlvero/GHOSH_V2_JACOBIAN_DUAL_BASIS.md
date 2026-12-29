# Dual-basis formula for the Ghosh v2 projective Jacobian

This supplements `GHOSH_V2_PROJECTIVE_DOMINANCE.md`.

## 1. An adapted basis

Write (I_a f(X)=\int_a^X f(t)\,dt), and let (gamma_0=0), (gamma_i=alpha_{j_i}). For (1\le i\le n), define
```
G_i = I_{gamma_0} I_{gamma_1} ... I_{gamma_{i-1}}(1),
g_i = G_i/X.
```
Then (G_i) has degree i and leading coefficient (1/i!). More importantly,
```
G_j^(i)(gamma_i) = 1 if i=j, and 0 otherwise.
```
Indeed, if j<i the derivative is zero by degree; if j=i it is the i-th derivative of a polynomial with leading term X^i/i!; if j>i, after i derivatives the first remaining integration has lower limit gamma_i, so evaluation at gamma_i gives zero.

Thus (g_1,...,g_n) form a basis of the polynomials of degree at most n-1, dual to the functionals
```
q |-> (Xq)^(i)(gamma_i).
```

## 2. The Jacobian matrix in this basis

Let (Q=F_0-P) and (q=Q/X). The interpolation conditions give
```
Q^(i)(gamma_i) = -P^(i)(gamma_i).
```
Consequently, the coefficient of (g_i) in q is (-P^{(i)}(\gamma_i)).

Differentiating the iterated-integral construction with respect to a root parameter gives
```
dF_0/dalpha_k
  = - sum_{i : j_i=k} F_{i+1}(gamma_i) G_i.
```
Differentiating (Q^{(i)}(\gamma_i)=-P^{(i)}(\gamma_i)), including the derivative of the moving evaluation point, yields
```
(dQ/dalpha_k)^(i)(gamma_i)
  = -(dP/dalpha_k)^(i)(gamma_i)
    - 1_{j_i=k} F_{i+1}(gamma_i).
```
Therefore, up to the harmless sign from basis ordering,
```
Delta_j = (product_{i=1}^n 1/i!) * det(B_j),
```
where B_j is the n-by-n matrix with rows indexed by i=1,...,n, first column
```
B[i,0] = -P^(i)(gamma_i),
```
and columns indexed by k=2,...,n
```
B[i,k] = -(dP/dalpha_k)^(i)(gamma_i)
         - 1_{j_i=k} F_{i+1}(gamma_i).
```
This is a compact exact formula. At the universal test point, (P(X)=X^2\prod_{m=1}^{n-1}(X-m)), so all derivatives of P in this matrix are explicit integers. The word enters through the node sequence (gamma_i), the incidence indicators, and the suffix values (F_{i+1}(gamma_i)).

## 3. Exact value for the constant word

For (j=(1,1,...,1)), every integration node is 1 after the initial integration from 0. Hence
```
F_0(X) = (X-1)^(n+1) - (-1)^(n+1).
```
In this case F_0 is independent of (alpha_2,...,alpha_n), so the derivative columns of q are just the Lagrange polynomials
```
L_k(X) = product_{h != k} (X-alpha_h),   k=2,...,n.
```
Evaluate the n polynomials (q,L_2,...,L_n) at (alpha_1,...,alpha_n). The Lagrange columns become diagonal, and the evaluation determinant is
```
q(alpha_1) * product_{k=2}^n p'(alpha_k),
p(X)=product_{k=1}^n(X-alpha_k).
```
Here (alpha_1=1), (q(1)=F_0(1)=(-1)^n), and the alpha values are a permutation of (0,1,...,n-1). Dividing by the Vandermonde determinant gives
```
|Delta_(1,...,1)| = (n-1)! * product_{k=1}^{n-3} k!.
```

## 4. A stronger conjecture suggested by exact computation

Let
```
C_n = (n-1)! * product_{k=1}^{n-3} k!.
```
Exhaustive exact computations at the universal test point found
```
|Delta_j| >= C_n
```
for every normalized word (j_1=1) in degrees n=3,4,5,6, with equality at the constant word (and one additional word at n=3). The n=7 sample also had minimum exactly (C_7=207360).

The signs vary with the word. Thus the useful conjecture is an absolute-value lower bound, not positivity of the determinant.

If this lower bound holds for all n and all normalized words, it proves the dominance required in the v2 image-intersection step. The dual-basis formula reduces the task to a structured determinant involving a confluent interpolation matrix and the suffix values (F_{i+1}(\gamma_i)).

## 5. Status and cautions

- The basis identity and determinant formula are algebraic identities, not yet formalised in Lean.
- The constant-word determinant formula is proved by the Lagrange evaluation argument above.
- The lower bound for arbitrary words is conjectural; it is only exhaustively checked through n=6 and sampled at n=7.
- Even a proof of this lower bound repairs only the projective-image step. The remainder of the v2 proof must still be audited independently.
