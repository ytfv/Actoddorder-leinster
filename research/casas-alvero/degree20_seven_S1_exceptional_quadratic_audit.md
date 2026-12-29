# S1 exceptional double-root branch: second-order exclusion

**Result.** The exceptional discriminant branch \(C^{16}=15\) from the S1 root-cluster analysis is incompatible with the exact equation \(f(1)=0\). The exclusion is conditional only on the local root-cluster hypotheses already stated in [degree20_seven_S1_root_cluster_bridge.md](degree20_seven_S1_root_cluster_bridge.md): the common monic degree-17 factor \(g\), the radius \(1/16\), and the residual polynomial \(\bar F(Z)=Z^{17}+Z+C\). It does **not** by itself exclude the entire seven-support S1 chart or prove degree 20.

The standard-library verifier is [degree20_seven_S1_exceptional_quadratic_audit.py](degree20_seven_S1_exceptional_quadratic_audit.py). It reconstructs the \(f(1)/19\) Taylor jet from the triangular Hasse recurrence, intersects the two first-order equations, and checks the remaining quadratic obstruction over the complete residual root set.

## 1. Residual roots in the exceptional case

Suppose \(C^{16}=15\). The residual polynomial
\[
\bar F(Z)=Z^{17}+Z+C
\]
has a unique double root \(\rho\), with
\[
\rho^{16}=10,\qquad C=8\rho.
\]
Put \(Z=\rho W\). Since \(\rho^{16}=10\), the scaled residual equation is
\[
10W^{17}+W+8=0,
\]
or equivalently
\[
H(W):=W^{17}+2W+16=0.
\]
The distinct nonzero residual root set \(\mathcal R\) has 16 elements: one
double root value \(W=1\) and fifteen simple values. The preceding
[exceptional-witness relation checker](degree20_seven_S1_exceptional_witness_relation.py)
constructs all 16 values in \(\mathbb F_{19^{10}}\), verifies the factorization
and Frobenius irreducibility checks, and exhausts the witness labels.

A support witness may equal the normalized root \(1\). Its displacement is
then exactly zero, which is not a root of \(\bar F\) because \(C\ne0\).
Thus the correct label set for each witness is
\[
\mathcal R_0:=\{0\}\cup\mathcal R,
\]
with 17 values. This zero sentinel is included in every complete census
below. Repeated labels are allowed; the six support witnesses need not be
pairwise distinct.

Write
\[
(a,b,c,d,e,f)=
\frac{1}{\pi}(u_3,u_4,u_{10},u_{12},u_{14},u_{15}),
\qquad \pi^{16}=19.
\]
A support witness may equal \(1\), in which case its displacement is
exactly zero. Otherwise its displacement is a nonzero root of the common
factor \(g\), and its scaled reduction lies in \(\mathcal R\). Thus the
complete label set is
\[
\mathcal R_0:=\{0\}\cup\mathcal R,
\]
where \(0\) records the exact-zero displacement and \(\mathcal R\) is the
16-element nonzero residual root set. We may write
\[
(a,b,c,d,e,f)=\rho(A,B,C_1,D,E,F),
\qquad A,B,C_1,D,E,F\in\mathcal R_0.
\]
Here \(C_1\) is a root label, not the constant term \(C\) of \(\bar F\).

The \(H_2\)-constant equation from the root-cluster bridge is
\[
10A+17C_1+9D+18E=8. \tag{1}
\]
The nonzero-only subscan found 44 ordered quadruples in
\(\mathcal R^4\). Including exact-zero labels, there are 49 ordered
quadruples in \(\mathcal R_0^4\) satisfying (1).
## 2. The additional first-order equation from \(f(1)=0\)

The normalized order-one witness is \(1\), and it is a common root of \(f\); hence \(f(1)=0\). Eliminating its coefficient \(b_{19}\) from the triangular recurrence gives the integral polynomial
\[
G(u):=\frac{f(1)}{19}
=-1+\sum_{m\in\{3,4,10,12,14,15\}}
\frac{\binom{20}{m}-20\binom{19}{m}}{19}\,b_m(u).
\]
The independent degree-two jet reconstruction gives
\[
G_1(u)=14u_3+12u_{10}+12u_{12}.
\]
Every nonzero displacement has valuation \(1/16\); an exact-zero
displacement contributes zero. Dividing \(G=0\) by \(\pi\rho\) and reducing
gives the second residue equation
\[
14A+12C_1+12D=0. \tag{2}
\]
Exhausting (1) and (2) over the full 17-element set
\(\mathcal R_0\) leaves exactly one ordered quadruple:
\[
\boxed{A=C_1=D=E=10.}
\]
This is the simple root \(W=10=-9\) of \(H\), since
\[
H'(10)=17\cdot10^{16}+2=13\ne0\pmod{19}.
\]
All four corresponding support witnesses are roots of the same monic factor \(g\). Hensel uniqueness at this simple residual root therefore makes their *actual characteristic-zero witnesses equal*:
\[
u_3=u_{10}=u_{12}=u_{14}. \tag{3}
\]
The conclusion is exact equality, not merely equality of their first residues.

## 3. The corrected second-order equation

The same recurrence reconstructs the quadratic jet of \(G=f(1)/19\) over \(\mathbb F_{19}\):
\[
\begin{aligned}
G_1={}&14u_3+12u_{10}+12u_{12},\\
G_2={}&8u_4^2+3u_3u_4+u_{10}^2+11u_3u_{10}
+14u_3^2+u_{15}^2\\
&+16u_3u_{12}+2u_{10}u_{12}+17u_{14}u_{15}.
\end{aligned}
\]
All omitted terms have total degree at least three and integral
coefficients. The exact constant term is
\[
G(0)=-53019368368,
\]
which has 19-adic valuation exactly \(1\). It is therefore also of higher
valuation than the quadratic scale \(\pi^2\).

Normally, substituting \(u_m=\pi r_m+O(\pi^2)\) into \(G=0\) would make the unknown first Hensel corrections contribute through \(G_1\) at order \(\pi^2\). Here (3) removes that issue. The three variables occurring in \(G_1\) are the *same actual shift*, and their coefficient sum is
\[
14+12+12=38\equiv0\pmod{19}.
\]
Thus the complete linear contribution has valuation at least \(1+1/16=17/16\), strictly higher than the quadratic scale \(2/16\). The constant term has valuation \(1\), also strictly higher than \(2/16\). The degree-three-and-higher terms also have valuation at least \(3/16\). Dividing \(G=0\) by \(\pi^2\) and reducing therefore forces
\[
G_2(\rho A,\rho B,\rho C_1,\rho D,\rho E,\rho F)=0. \tag{4}
\]

Substituting \(A=C_1=D=E=10\) into (4), and dividing by \(\rho^2\ne0\), leaves the very small equation
\[
\boxed{8B^2+11B+F^2+18F+11=0.} \tag{5}
\]
The two remaining witness labels \(B,F\) may be any elements of
\(\mathcal R_0\), including zero and the double-root value \(1\), and they
may coincide.

The exact verifier checks (5) over every ordered pair
\[
(B,F)\in\mathcal R_0^2.
\]
There are \(17^2=289\) pairs, including the cases where either or both
remaining witnesses are exactly \(1\). None makes the left side zero in
\(\mathbb F_{19^{10}}\).

Consequently (4) cannot hold, contradicting \(f(1)=0\). The \(C^{16}=15\) non-squarefree residual branch is excluded under the stated S1 local hypotheses.

## 5. Scope

The companion discriminant audit showed that \(C^{16}=15\) is the *only* possible non-squarefree locus for \(Z^{17}+Z+C\). This note removes that locus. Together with the already-treated \(C=0\) branch, the root-cluster polynomial is therefore squarefree in every remaining realizable local case covered by the bridge, so the simple-root Hensel uniqueness step is available throughout those cases.

This is a local S1 branch exclusion and a strengthened common-root lifting result. The remaining S1 residue configurations and their full characteristic-zero applicability still require their own proof audit. No full S1, degree-20, or unrestricted Casas–Alvero proof is claimed.
