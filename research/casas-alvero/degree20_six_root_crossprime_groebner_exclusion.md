# Degree 20: compact characteristic-zero exclusion of the final six-root profile

**Status:** exact symbolic exclusion of the profile \((1,1,2,5,5,6)\), using the cross-prime witness restrictions and only Hasse orders 15 through 19.

Let the six roots be \(C,A,B,D,E,F\), with multiplicities \(1,1,2,5,5,6\), and take \(C\) to be the centroid root. The cross-prime witness sieve gives the exact restrictions
\[
\begin{array}{c|c}
k&\text{possible common-root labels for }f^{[k]}\\\hline
19&C\\
18&C\\
17&B,C\\
16&A,B,C\\
15&A,B,C,F.
\end{array}
\]
These are the only conditions from the full Casas–Alvero property used below.

Translate \(C=0\). Write
\[
A=a,\quad B=b,\quad D,E\text{ as the roots of }X^2-sX+p,
\quad F=z.
\]
The centroid condition is
\[
a+2b+5s+6z=0,
\qquad z=-\frac{a+2b+5s}{6}.
\]
The forced order-18 witness at \(C=0\) gives \(f^{[18]}(0)=0\), which is linear in \(p\) and yields
\[
p=\frac{7a^2}{60}+\frac{ab}{15}+\frac{as}{6}
 +\frac{4b^2}{15}+\frac{bs}{3}+\frac{11s^2}{12}.
\]

After this substitution:
- \(f^{[17]}(C)\) and \(f^{[17]}(B)\) are homogeneous cubics;
- \(f^{[16]}(C),f^{[16]}(A),f^{[16]}(B)\) are homogeneous quartics;
- \(f^{[15]}(C),f^{[15]}(A),f^{[15]}(B),f^{[15]}(F)\) are homogeneous quintics.

There are exactly \(2\cdot3\cdot4=24\) possible assignments of witnesses for orders 17, 16 and 15. For each assignment, the checker computes the exact Hasse-evaluation polynomials over \(\mathbb Q[a,b,s]\) and a grevlex Groebner basis over \(\mathbb Q\). Every one of the 24 initial ideals contains
\[
a^3,\qquad b^5,\qquad s^{10}.
\]
Thus every system is zero-dimensional. Since its equations are homogeneous, its only affine solution is the origin \((a,b,s)=(0,0,0)\). The formula for \(p\) then gives \(p=0\), and the centroid equation gives \(z=0\); hence all six roots coincide, contradicting the six-distinct-root profile.

Therefore \((1,1,2,5,5,6)\) is impossible. Combined with the upstream profile classification, this closes the degree-20 six-root case. The separate 776-orbit Groebner checker remains as an independent, stronger witness-assignment audit.

Run:
```bash
python3 research/casas-alvero/degree20_six_root_crossprime_groebner_exclusion.py
```
