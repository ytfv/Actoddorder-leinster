# Degree 20: Taylor data for two unresolved seven-support masks

This checker independently reconstructs the normalized coefficient recurrence, then computes the Taylor data at \(X=1\) for
\[
S_1=(3,4,10,12,14,15,19),\qquad
S_2=(3,5,6,10,13,16,19).
\]
The support variables are ordered increasingly. It verifies the linear part of \(G=f(1)/19\), the linear part of \(H_2(1)/19\), and the constant terms of \(H_3(1)/19\) and \(H_4(1)/19\):

| Quantity | \(S_1\) | \(S_2\) |
|---|---|---|
| \(G_1\) | \(14a+12c+12d\) | \(11a+8b+5d+e+13f\) |
| \((H_2(1)/19)_1\) | \(10a+17c+9d+18e\) | \(9a+15b+4d+5e+12f\) |
| \(H_3(1)/19\) constant | \(1\) | \(4\) |
| \(H_4(1)/19\) constant | \(11\) | \(0\) |

Both masks are therefore in the \(H_2\)-degenerate, \(H_3\)-unit class. The script also prints the quadratic parts of \(G\) and \(H_2(1)/19\), and the linear part of \(H_3(1)/19\), which are needed for the next lift.

**Important correction to the earlier draft of this note:** the recurrence already enforces the derivative-root equations for the support indices. Truncated expansions of those equations must not be reintroduced as independent residue constraints. This artifact records only the Taylor data; it does not claim either support is eliminated.

Run:
```bash
python3 research/casas-alvero/degree20_seven_no18_initial_audit.py
```
