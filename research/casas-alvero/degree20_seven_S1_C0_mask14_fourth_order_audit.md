# S1 C=0: fourth-order exclusion of the final mask-14 chart

**Status:** this closes the last valuation-two mixed-lift chart left by the
first and third-order C=0 audits, under the root-cluster hypotheses in the
S1 bridge.

## 1. The remaining chart

The previous next-order audit eliminates masks 1, 6, and 11, leaving
\[
u_3=0,\qquad u_{10}=u_{12}=u_{14}=\Delta,\qquad
\Delta=\pi^2\eta,\qquad \eta_0=6B^2,
\]
where
\[
u_4=\pi B+\pi^2B_1+\pi^3B_2+O(\pi^4),\qquad B^{16}=-1.
\]
The \(u_{15}\) witness had zero first residue. By the common-root cluster
description, it has only two possibilities: \(u_{15}=0\), or it is the
same unique higher-valuation root, \(u_{15}=\Delta\). Write
\(\varepsilon_f=0\) or \(1\) accordingly.

## 2. Residual-root and centroid equations

Let \(h_j=H_jf(1)\), and write
\[
f(1+T)=(1+T)T^2g(1+T),\qquad
g(1+T)=\sum_{j=0}^{17}c_jT^j.
\]
Then
\[
c_0=h_2,\quad c_1=h_3-h_2,\quad
c_2=h_4-h_3+h_2,\quad\ldots.
\]
As \(\pi^{16}=19\), define \(C_j=c_j/19\) for \(j\le16\). The scaled
residual polynomial is
\[
\Phi(Z)=\pi^{-17}g(1+\pi Z)
=Z^{17}+\sum_{j=0}^{16}\pi^{j-1}C_jZ^j.
\]
The centroid equation is \(G=f(1)/19=0\), after eliminating \(b_{19}\)
with the order-one witness relation.

The exact recurrence is reconstructed modulo 19 through total degree five.
Substitution of the mask-14 chart into \(\Phi\) gives successive root lifts
\[
\begin{aligned}
B_1&=5B^2,\\
\eta_1&=7B^3,\\
B_2&=-B^3,\\
\eta_2&=
\begin{cases}
7B^4,&u_{15}=0,\\
5B^4,&u_{15}=\Delta.
\end{cases}
\end{aligned}
\]
The \(\eta_2\) distinction matters: the \(u_{15}^2\) term enters the
small-root equation at precisely this order. Thus the two cases cannot
share the same fourth-order lift.

## 3. Fourth-order contradiction

Substitute these lifts into the exact centroid polynomial \(G\). Its
coefficients at \(\pi^0,\pi^1,\pi^2,\pi^3\) vanish, but its \(\pi^4\)
coefficient is
\[
[\pi^4]G=
\begin{cases}
B^4,&u_{15}=0,\\
12B^4,&u_{15}=\Delta.
\end{cases}
\]
Since \(B^{16}=-1\), \(B\) is a unit. Both \(1\) and \(12\) are nonzero
in \(\mathbb F_{19}\), so this coefficient cannot vanish. This contradicts
\(G=0\) in either possible \(u_{15}\) case.

Therefore mask 14 is impossible. Together with the previous audit, all
four valuation-two charts in the C=0 mixed-lift census are excluded.

## 4. Reproduction and scope

Run:

    python3 research/casas-alvero/degree20_seven_S1_C0_mask14_fourth_order_audit.py
    python3 -m unittest discover -s research/casas-alvero -p "test_degree20_seven_S1_C0_mask14_fourth_order_audit.py" -v

The verifier reconstructs the triangular Hasse recurrence over
\(\mathbb F_{19}\), works in
\(\mathbb F_{19}[B]/(B^{16}+1)\), solves both possible fourth-order root
lifts, and verifies the nonzero centroid coefficient. The algebra was also
checked independently by a separate exact symbolic-polynomial expansion.

This closes the remaining C=0 valuation-two chart, not the unrestricted
Casas--Alvero conjecture. The conclusion is conditional on the preceding
root-cluster and valuation reductions in the S1 bridge; all S1 branches and
the full degree-20 case must still be checked before claiming an S1
exclusion. No unrestricted conjecture solution is claimed.
