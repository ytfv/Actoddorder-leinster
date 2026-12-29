# Three-index support certificates (degrees 20 and 24)

Status: **finite subclass exclusion**, not a full degree-20 or degree-24 solution.

For a centered hypothetical CA polynomial of degree \(n\) with exactly three nonleading coefficient indices \(2\le a<b<c<n\), scale the nonzero witness for the derivative of order \(n-c\) to 1. Let the nonzero witnesses of the two other orders be \(x,y\). They need not be distinct. Write
\[
f(t)=t^{n-c}(t^c+A u t^{c-a}+Bv t^{c-b}+Cw),
\]
where \(A=\binom na,\ B=\binom nb,\ C=\binom nc,\ K=\binom ba,\ L=\binom ca,\ M=\binom cb\).
The normalized Hasse-derivative recurrence gives
\[
u=-x^a,\quad v=-y^b+Kx^a y^{b-a},\quad w=-1+Lx^a-Mv.
\]
All three witnesses satisfy the parenthesized polynomial. Write
\[
D=CL-A,\ E=B-CM,\ D_0=D+EKy^{b-a},\ R=C-1+Ey^b,
\quad L_0=(1-B)y^c+By^b-1,\ L_1=(BK-A)y^{c-a}-BKy^{b-a}+A.
\]
The equations at 1 and \(y\), with the former subtracted from the latter, imply
\[
D_0 x^a=R,\qquad F_y:=L_0D_0+L_1R=0.
\]
The leading coefficient of \(F_y\) in degree \(c+b-a\) is \(E(K-A)\). Further put \(V_0=-y^bD_0+Ky^{b-a}R\). Subtracting the equation at 1 from that at \(x\) gives
\[
Q(x,y):=D_0[(1-A)x^c+Ax^a-1]+BV_0(x^{c-b}-1)=0.
\]

For a prime \(p>n+c\) at which \(E(K-A)\), \(EK\), and \(1-A\) are nonzero, the first equation \(F_y=0\) makes \(y\) integral over \(\mathbb Z_p\). In the original equation at \(x\), before multiplication by \(D_0\), substituting \(v=-y^b+Kx^ay^{b-a}\) leaves leading coefficient \(1-A\) in degree \(c\), since \(a+c-b<c\). It makes \(x\) integral as well. Thus any characteristic-zero solution has a reduction to the algebraic closure of \(\mathbb F_p\). It is safe to exclude *all* points of this modular system, including solutions that are zero or have collapsed witnesses.

The checker [sparse_three_support.js](sparse_three_support.js) checks the coprimality of \(D_0\) and \(R\); removes repeated factors of \(F_y\) over the finite field; then computes the gcd in the variable \(x\) of \(D_0x^a-R\) and \(Q\), over the quotient algebra in \(y\) modulo the squarefree part of \(F_y\). If a leading coefficient is not invertible, gcd with the modulus splits that algebra and the checker recurses on its factors. A constant invertible gcd on every component certifies the absence of a common root.

Execution with Node, using exact safe integer modular arithmetic:
- \(n=20\): all 816 possible triples excluded (810 at 1009, 6 at 1013).
- \(n=24\): all 1540 possible triples excluded (1511 at 1009, 29 at 1013).

Both runs returned no failed triples. Reproduce with \`node research/casas-alvero/sparse_three_support.js\`. The verifier is not itself Lean formalized. The degree-20 exclusion also follows from the simpler support sieve; degree 24 is covered here by a different certificate. Novelty relative to the literature is not certified.


## Exact-rational cross-check of the six p=1013 cases

Added `degree20_three_support_rational_groebner.py` and wired it into CI. The six triples for which the modular checker needs p=1013 rather than p=1009 are

`(2,4,16), (3,6,19), (3,14,15), (4,16,18), (5,6,17), (6,10,14)`.

For each triple, the script reconstructs the three normalized equations `D_0 x^a-R=0`, `F_y=0), and `Q(x,y)=0) over `QQ`, and computes the lexicographic Gröbner basis with SymPy's exact `f5b` algorithm. All six bases are exactly `{1}`; the independent run completed in approximately 0.02s, 0.69s, 1.07s, 0.15s, 5.83s, and 0.25s respectively.

This is a rational-arithmetic cross-check of the six hardest modular cases, not a replacement for the all-816 finite-field certificate. A separate previously reported Gröbner timeout is not identified by the committed artifacts; the existing modular checker reports no failed triples, so that timeout must be reconciled with its original triple/run log rather than treated as an outstanding modular case.
