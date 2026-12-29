# Case C: independent exclusion of the branch \(e=0,d\ne0\)

**Status:** exact finite-field exclusion conditional on the case-C initial-form and exceptional-shift reduction in [degree20_m6_lifting_checkpoint.md](degree20_m6_lifting_checkpoint.md).

## Residue equation

For support \(S_C=(2,4,10,17,18,19)\), the five scaled deviations are \((a,b,c,d,e)\). In the branch \(e=0,d\ne0\), the exceptional-shift argument forces \(w_{18}=1\), and we normalize \(d=1\). The nonzero residues \(a,b,c,d\) then satisfy
\[
Q(z)=15z^{16}+5z-1=0,
\qquad 4a-2b-c=1.
\]
A zero entry is also allowed and represents an exact zero deviation. In particular (d=1) is the rational root of (Q).

The factorization over \(\mathbb F_{19}\) is
\[
Q(z)=15(z-1)q_4(z)q_5(z)q_6(z),
\]
where
\[
\begin{aligned}
q_4&=z^4+6z^3+6z^2+4z+9,\\
q_5&=z^5+6z^4-z^3-z^2-8z+2,\\
q_6&=z^6+8z^5-3z^4-z^3-8z^2+2z+5.
\end{aligned}
\]
The checker verifies the factorization and Rabin irreducibility of each factor.

## Why mixed factor degrees cannot occur

A root of \(q_d\) has exact degree \(d\) over \(\mathbb F_{19}\). If entries from more than one of the degrees \(4,5,6\) occurred among \(a,b,c\), some nonrational factor type would occur exactly once. The linear relation, whose coefficient on each variable is nonzero, would force that root into the compositum of the fields containing the other two entries.

For every \(d\in\{4,5,6\}\), the intersection with the compositum of the other two possible factor fields has degree
\[
\gcd(d,\operatorname{lcm}(d_1,d_2))<d.
\]
Explicitly these gcds are 2, 1, and 2 for d=4,5,6 respectively. A root of an irreducible degree-d factor cannot lie in that proper subfield. Thus all nonrational entries must come from one factor degree, or all entries are rational.

## Exhaustive single-field checks

For each factor degree \(d=4,5,6\), the script constructs \(\mathbb F_{19^d}=\mathbb F_{19}[z]/(q_d)\), generates all Frobenius conjugates of its defining root, and exhaustively checks
\[
(a,b,c)\in(\{0,1\}\cup\operatorname{Roots}(q_d))^3,
\qquad 4a-2b-c=1.
\]
The exact counts are:
- degree 4: 216 assignments;
- degree 5: 343 assignments;
- degree 6: 512 assignments.

In each field the only solution is \((a,b,c)=(1,1,1)\). The rational-only case gives the same solution. Hence the only global residue assignment is
\[
(a,b,c,d,e)=(1,1,1,1,0).
\]
All five deviations lie in \(\{0,1\}\), contradicting the exact [size-six two-value exclusion](size6_two_value.py).

Therefore the branch \(e=0,d\ne0\) is excluded, conditional on the initial-form and exceptional-shift reductions stated above.

## Reproduction

```bash
python3 research/casas-alvero/degree20_caseC_e0d1_audit.py
```

This audit does not cover case C with \(d,e\ne0\) or \(d=e=0\), and it does not prove the Newton-polygon reduction itself.
