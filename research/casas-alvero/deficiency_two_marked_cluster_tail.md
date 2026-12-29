# Marked \(q,2q\) witnesses and a subcritical cluster-tail cancellation in deficiency two

**Status (29 December 2026).** An all-degree marked-witness localization and exact p-adic cancellation condition in the third band \(2q\le\delta<3q\), conditional on the repository's prime-power Frobenius quotient and cluster-jet lemmas. It is not a contradiction and does not solve the unrestricted Casas–Alvero conjecture. The contribution is to identify exactly which quotient-root clusters contain the actual \(q\)- and \(2q\)-witnesses, and when both yield independent low-index tail cancellations.

## 1. Set-up

Let \(f\) be a hypothetical nontrivial characteristic-zero Casas–Alvero polynomial of degree \(n=qN\), where \(q=p^a\parallel n\). Write
\[
M=n-\delta,\qquad \delta=2q+s,\qquad 0\le s<q.
\]
Assume the marked Frobenius quotient \(F\) has deficiency exactly two. Translate the maximum-multiplicity root to zero. Then
\[
F(Y)=Y^{N-2}(Y^2+AY+B),\qquad B\ne0,\qquad p\nmid N.
\tag{1}
\]
Choose actual common-root witnesses \(w_q,w_{2q}\) for the original derivatives \(f^{(n-q)}\) and \(f^{(n-2q)}\). The marked quotient theorem sends their reductions to common roots of \(F\) with, respectively,
\[
R_1=F^{[N-1]}=NY+A,\qquad
R_2=F^{[N-2]}=\binom N2Y^2+(N-1)AY+B.
\tag{2}
\]
This uses the actual selected witnesses, not just existence of an unmarked root in each quotient derivative.

## 2. The complete \(q,2q\) witness-location table

The deficiency-two classification in research/casas-alvero/prime_power_quotient_deficiency_two.md has two shapes.

### Case A: \(A=0\)

The classification forces
\[
\binom N2=1\quad\text{in }\mathbb F_p.
\tag{3}
\]
For odd \(p\), this is \(N\equiv2\) or \(-1\pmod p\); for \(p=2\), it is \(N\equiv3\pmod4\). Equations (1)–(2) become
\[
F=Y^{N-2}(Y^2+B),\quad R_1=NY,\quad R_2=Y^2+B.
\]
Therefore
\[
\boxed{\bar w_q=0,\qquad
\bar w_{2q}\in Z(Y^2+B)\setminus\{0\}.}
\tag{4}
\]
In odd characteristic the two light roots are distinct and simple; in characteristic two there is one light root of multiplicity two.

### Case B: \(A\ne0\)

The classification forces odd \(p\), and either
\[
N\equiv2\pmod p
\quad\text{or}\quad
N^2-2N-1\equiv0\pmod p.
\tag{5}
\]
The unique root of \(R_1\) is nonzero. Normalize the quotient variable by that root, so \(R_1\) has root \(1\). Then
\[
F=Y^{N-2}(Y-1)(Y-t),\qquad t=N-1.
\tag{6}
\]
The second derivative in (2) is now
\[
R_2=\binom N2Y^2-N(N-1)Y+(N-1).
\]
If \(N\equiv2\), then \(t=1\), \(F=Y^{N-2}(Y-1)^2\), and \(R_2=(Y-1)^2\). Thus both witnesses reduce to the same light class:
\[
\boxed{\bar w_q=\bar w_{2q}=1
\quad(N\equiv2,\ A\ne0).}
\tag{7}
\]
If \(N^2-2N-1=0\), then \(t=N-1\ne1\). Direct evaluation gives
\[
R_2(1)=\frac{(N-1)(2-N)}2\ne0.
\]
Since \(R_2(0)=N-1\ne0\) and the Hasse–CA quotient condition requires a common root, the only possible common root is \(t\). Hence
\[
\boxed{\bar w_q=1,\qquad
\bar w_{2q}=N-1
\quad(N^2-2N-1=0).}
\tag{8}
\]
The two witnesses occupy distinct simple light classes.

Equations (4), (7), and (8) exhaust all deficiency-two quotient cases, including \(p=2\).

## 3. The p-adic cluster masses

By the Frobenius quotient theorem, a quotient root of multiplicity \(\mu\) corresponds to a residue cluster of original roots of total multiplicity \(q\mu\). Consequently the quotient labels above lift to the following cluster patterns.

| Quotient shape | Heavy class \(0\) | Light class(es) | \(q\)- and \(2q\)-witnesses |
|---|---:|---:|---|
| \(A=0\), odd \(p\) | \(q(N-2)\) | \(q,q\) | heavy, then one light |
| \(A=0\), \(p=2\) | \(q(N-2)\) | \(2q\) | heavy, then light |
| \(A\ne0,\ N=2\) | \(q(N-2)\) | \(2q\) | same light class, twice |
| \(A\ne0,\ N^2-2N-1=0\) | \(q(N-2)\) | \(q,q\) | first light, then the other |

The heavy class contains the chosen maximum-multiplicity root, whose multiplicity is
\[
M=q(N-2)-s.
\]
Thus, after removing that anchor from \(f=X^M Q\), the total multiplicity in the heavy cluster of \(Q\) is exactly \(s<q\). Every light cluster is wholly contained in the roots of \(Q\), and the cluster containing \(w_{2q}\) has mass
\[
W\in\{q,2q\}.
\tag{9}
\]

This mass statement is stronger than the coarse two-block partition: it distinguishes whether the total light mass \(2q\) is split into two \(q\)-clusters or is one \(2q\)-cluster, and it specifies which actual derivative witness lies in each cluster.

## 4. A subcritical marked jet at the \(2q\)-witness

Write
\[
f(X)=X^M Q(X),\qquad \deg Q=\delta,
\qquad R(X)=H_Mf(X),
\]
where \(H_j\) denotes the \(j\)-th Hasse derivative. The exact composition identity is
\[
H_jR=\binom{M+j}{M}H_{M+j}f.
\tag{10}
\]
Let \(\alpha=w_{2q}\), and let \(\mathcal C\) be its nonzero residue cluster among the roots of \(Q\), of total multiplicity \(W\) from (9). Let \(t_{\mathcal C}>0\) be the depth of that cluster. Since it is a nonzero residue class, \(\alpha\) is a p-adic unit. The coefficientwise cluster-jet estimate in confluent_hermite_witness_matrix.md states
\[
v_p(H_iQ(\alpha))\ge (W-i)t_{\mathcal C}
\qquad(0\le i<W).
\tag{11}
\]
The actual \(2q\)-witness equation gives
\[
H_sR(\alpha)=0,
\qquad
M+s=n-2q.
\tag{12}
\]
Since \(s<q\le W\), this is a zero jet strictly below the cluster mass. It is exactly the range where the cluster estimate controls the low Taylor tail.

The integer Pascal transform from the Euler–beta identity is
\[
\boxed{
\frac{H_jR(X)}{\binom{M+j}{M}}
=\sum_{h=0}^{\delta-j}\binom Mh X^hH_{j+h}Q(X).
}
\tag{13}
\]
It can be checked coefficientwise on \(Q=X^d\), and is already recorded as equation (20) of confluent_hermite_witness_matrix.md.

Apply (13) at \(j=s,X=\alpha\). By (12) the sum vanishes. Split it into
\[
A_s=\sum_{0\le h<W-s}\binom Mh\alpha^hH_{s+h}Q(\alpha),
\]
\[
B_s=\sum_{W-s\le h\le\delta-s}
\binom Mh\alpha^hH_{s+h}Q(\alpha).
\]
Since \(\alpha\) is integral, (11) gives
\[
v_p(A_s)\ge
\nu_s:=
\min_{0\le h<W-s}
\left(
v_p\binom Mh+(W-s-h)t_{\mathcal C}
\right).
\]
But \(A_s+B_s=0\). Therefore
\[
\boxed{\displaystyle
v_p(B_s)\ge\nu_s.
}
\tag{14}
\]
This is an exact cancellation constraint on the high Taylor tail of \(Q\) at the actual \(2q\)-witness. It retains the marked derivative equation and the full light-cluster mass; it is not merely the first-residue divisibility of a coefficient.

### The stronger double-light subcase

When \(A\ne0\) and \(N\equiv2\pmod p\), the two quotient light roots coalesce into a double root. Both actual witnesses \(w_q,w_{2q}\) lie in the same light cluster, of mass \(W=2q\). Let \(\beta=w_q\) and \(\alpha=w_{2q}\). The \(q\)-witness equation is
\[
H_{q+s}R(\beta)=0,
\qquad M+(q+s)=n-q.
\]
Because \(q+s<2q=W\), the same calculation gives an additional tail cancellation:
\[
\boxed{\displaystyle
v_p\!\left(
\sum_{q-s\le h\le q}
\binom Mh\beta^hH_{q+s+h}Q(\beta)
\right)
\ge
\nu_{q+s},
\quad
\nu_{q+s}:=
\min_{0\le h<q-s}
\left(v_p\binom Mh+(q-s-h)t_{\mathcal C}\right).
}
\tag{15}
\]
Thus this subcase carries two marked zeros below the same cluster mass \(2q\), at jet indices \(s\) and \(q+s\). In all other quotient shapes, the \(q\)-witness lies outside the light cluster of \(w_{2q}\), or in the heavy cluster, so (14) is the only currently guaranteed low-index light-cluster cancellation.

## 5. What this does not yet prove

The inequalities (14)–(15) are lower bounds on valuations of sums of uncontrolled Taylor-tail coefficients. They do not by themselves imply that an individual term is too small or too large. In particular, one must not replace the valuation of a sum by the minimum valuation of its terms unless a unique minimal term has been proved. The exact q+2 shadow in prime_power_deficiency_q_plus_two_marker_shadow.md demonstrates that elementary symmetric contributions from several excess roots can cancel at the same valuation.

The next precise target in the double-light case is to combine the two tail sums (14)–(15) through the Appell shift identity
\[
H_kQ(\alpha)
=\sum_{j=k}^{\delta}\binom jk
H_jQ(\beta)(\alpha-\beta)^{j-k},
\tag{16}
\]
where \(v_p(\alpha-\beta)\ge t_{\mathcal C}>0\). The shared cluster gives genuine valuation gain in (16); the two markers provide two different truncation levels. A block-level Pascal minor with these p-adic weights could force a unique lowest-valuation term. No such minor inequality is proved here.

For the split-light and heavy/light cases, the two witnesses reduce to distinct clusters, so \(\alpha-\beta\) is a unit and (16) supplies no valuation gain. There the missing step is instead a cross-cluster relation that uses the exact original witness equations, not only their residue classes.

This refines the precise local obstruction but does not control growing root counts, does not provide an unconditional contradiction in the third band, and does not solve the unrestricted conjecture. No Lean theorem or CI run is claimed.
