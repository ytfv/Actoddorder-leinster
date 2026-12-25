# Cube-core route: a sharper odd-order infinitude target

This note records an alternative to the earlier (C_7\rtimes C_3) module
candidate. It improves the arithmetic shape of the correction equation but
does **not** solve that equation.

## 1. A core with divisor sum a cube

Let
\[
H=C_{31}\rtimes C_3=\langle a,b\mid a^{31}=b^3=1,\;bab^{-1}=a^5\rangle.
\]
The congruence (5^3\equiv1\pmod{31}) and (5\not\equiv1\pmod{31})
make the action have exact order three. The normal subgroups of (H) are
(1,\langle a\rangle,H), of orders (1,31,93). Therefore
\[
D(H)=1+31+93=125=5^3.
\]

## 2. A faithful irreducible module of dimension three

For a prime (q\equiv1\pmod{31}), choose (z\in\mathbb F_q^\times)
of order 31. On (V=\mathbb F_q^3), set
\[
A=\operatorname{diag}(z,z^5,z^{25}),
\]
and let (B) be the coordinate cycle
(e_0\mapsto e_2\mapsto e_1\mapsto e_0).
Then
\[
A^{31}=B^3=1,\qquad BA=A^5B.
\]
The eigenvalues of (A) are distinct, and (B) permutes their
eigenspaces transitively. Thus the representation is absolutely
irreducible. It is faithful: (A) and (B) have exact orders 31 and 3,
and the resulting subgroup has order 93.

Let (E_q=V\rtimes H). For (N\triangleleft E_q), irreducibility gives
(N\cap V=0) or (V). In the first case, commutators with (V) force
the image of (N) in (H) to act trivially; faithfulness then gives
(N=1). In the second case, (N/V\triangleleft H). Hence the normal
subgroups of (E_q) are exactly
\[
1,\quad V,\quad V\rtimes C_{31},\quad E_q.
\]
Consequently
\[
|E_q|=93q^3,\qquad D(E_q)=1+125q^3.
\]

## 3. Exact correction equation

If (n) is coprime to (93q), normal subgroups split in
(E_q\times C_n), and
\[
D(E_q\times C_n)=D(E_q)\sigma(n).
\]
Thus this product is Leinster exactly when
\[
\boxed{\frac{\sigma(n)}n=\frac{186q^3}{125q^3+1}},
\qquad n\text{ odd},\quad \gcd(n,93q)=1.
\]

There are infinitely many prime parameters in the progression
\[
q\equiv125\pmod{744}
\]
by Dirichlet's theorem, since (\gcd(125,744)=1). This progression
ensures
\[
q\equiv1\pmod{31},\quad q\equiv2\pmod3,\quad q\equiv5\pmod8.
\]
Writing (D_q=125q^3+1=(5q+1)(25q^2-5q+1)), these congruences give
(v_2(D_q)=1), (3\nmid D_q), (31\nmid D_q), and (q\nmid D_q).
Therefore
\[
\gcd(186q^3,D_q)=2,
\]
and the target in lowest terms is
\[
\frac{93q^3}{d_q},\qquad d_q=\frac{125q^3+1}{2}.
\]
In particular (d_q) is odd and coprime to (93q). Any correction
(n) must satisfy (d_q\mid n).

There is also a parity restriction. Since (n) is odd and the reduced
numerator (93q^3) is odd, the equation forces (\sigma(n)) to be odd.
For odd (n=\prod p^{e_p}), multiplicativity of (\sigma) shows that
(\sigma(n)) is odd exactly when every (e_p) is even. Thus **every
possible correction (n) is an odd square**, and
\[
\operatorname{rad}(d_q)^2\mid n.
\]

## 4. What remains open

The Dirichlet progression supplies infinitely many eligible (q), but it
does not supply even one (n) solving the exact abundancy equation for
those (q). The remaining task is to find infinitely many pairs ((q,n))
with
\[
q\equiv125\pmod{744},\qquad
\frac{\sigma(n)}n=\frac{186q^3}{125q^3+1},\qquad
n\text{ an odd square},\qquad \gcd(n,93q)=1.
\]
A finite search or a proof of the module and normal-subgroup calculations
alone would not establish infinitude. No infinitude theorem is claimed
here.


## 6. Coprime factorisation of the forced denominator

For the Dirichlet progression (q\equiv125\pmod{744}), write
\[
d_q=\frac{125q^3+1}{2}
=\underbrace{\frac{5q+1}{2}}_{a_q}
 \underbrace{(25q^2-5q+1)}_{b_q}.
\]
This factorisation is more informative than the single denominator (d_q).

First, (q\equiv5\pmod8) gives
\[
5q+1\equiv2\pmod8,\qquad
25q^2-5q+1\equiv1\pmod8.
\]
Thus both (a_q) and (b_q) are odd, and (v_2(125q^3+1)=1).

Second, the two factors are coprime. If an integer (g) divides both
(5q+1) and (b_q), then
\[
g\mid (5q+1)^2-b_q=15q.
\]
But ((gcd(5q+1,q)=1)), so (g\mid15). Also
(q\equiv2\pmod3) gives (5q+1\not\equiv0\pmod3), and
(5q+1\not\equiv0\pmod5). Hence (g=1), and in particular
\[
\gcd(a_q,b_q)=1.
\]

The reduced correction equation is
\[
\frac{\sigma(n)}n=\frac{93q^3}{d_q},
\qquad \gcd(93q^3,d_q)=1.
\]
Therefore (d_q\mid n). The numerator and denominator are odd, so
(sigma(n)) is odd; for odd (n), this forces (n) to be a square.
Combining these facts gives the sharper necessary condition
\[
\boxed{\operatorname{rad}(a_q)^2\operatorname{rad}(b_q)^2\mid n.}
\]
This does not solve the correction equation, but it isolates two coprime
integer factors whose prime supports must both occur to even exponent in
every correction. It may be useful for a factor-support sieve or for
ruling out restricted factorisation patterns. No claim is made that either
factor is prime or squarefree.


## 7. A monotone lower-bound sieve from the square condition

For any positive integer (d), let
\[
M(d)=\prod_{p^e\parallel d}p^{2\lceil e/2\rceil}
\]
be the least perfect square divisible by (d). If (n) is a square and
(d\mid n), then (M(d)\mid n), and (n/M(d)) is also a square.

The abundancy ratio is multiplicative on coprime factors. For a fixed
prime (p), the local factor
\[
\frac{\sigma(p^{2e})}{p^{2e}}
=1+\frac1p+\cdots+\frac1{p^{2e}}
\]
strictly increases with (e). Adding new prime factors also increases
the ratio. Consequently
\[
d\mid n,\quad n\text{ a square}
\quad\Longrightarrow\quad
\frac{\sigma(M(d))}{M(d)}
\le\frac{\sigma(n)}n.
\]
For the cube-core correction, every solution must therefore satisfy the
exact necessary inequality
\[
\boxed{
\frac{\sigma(M(d_q))}{M(d_q)}
\le \frac{93q^3}{d_q}.
}
\]
If the left side exceeds the right side for a particular (q), that
parameter is ruled out without searching over any larger correction
(n). This gives a factorisation-based exact prefilter: factor (d_q),
construct its least square multiple, and compare the two rational
numbers by cross multiplication. It is only a necessary condition; if
the inequality holds, the correction equation still has to be solved.
