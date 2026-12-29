# S1 C=0 boundary: a next-order lift obstruction

**Status:** under the common degree-17 root-cluster construction for
\(S_1=(3,4,10,12,14,15,19)\), this audit eliminates three of the four
valuation-two leading charts left by
[the first mixed-lift census](degree20_seven_S1_C0_mixed_lift_chart.py).
At the stage recorded in this note, mask 14 remained; the follow-up
[fourth-order audit](degree20_seven_S1_C0_mask14_fourth_order_audit.md)
now excludes that final chart as well.

## 1. Setup and leading charts

In the \(C=0\) residual case the first residue calculation gives
\(a=c=d=e=0\), where
\[
(a,b,c,d,e,f)=\pi^{-1}(u_3,u_4,u_{10},u_{12},u_{14},u_{15}),
\qquad \pi^{16}=19.
\]
There is at most one exceptional root \(\Delta\) of valuation greater than
\(1/16\). The earlier valuation analysis reduces the remaining difficult
boundary to
\[
\Delta=\pi^2\eta,\qquad
u_3=\epsilon_a\Delta,\quad
u_{10}=\epsilon_c\Delta,\quad
u_{12}=\epsilon_d\Delta,\quad
u_{14}=\epsilon_e\Delta,
\]
with each \(\epsilon_i\in\{0,1\}\). Write
\[
u_4=\pi B+\pi^2B_1+O(\pi^3),\qquad
u_{15}=\pi F+\pi^2F_1+O(\pi^3).
\]
For the four nontrivial leading charts, \(B\ne0\), \(B^{16}=-1\), and
\(\eta_0=kB^2\). When \(F\ne0\), write \(F=rB\); otherwise \(r=0\).

The first lift-chart audit gives exactly the following four candidates:
\[
\begin{array}{c|c|c|c|c}
\text{mask}&(\epsilon_a,\epsilon_c,\epsilon_d,\epsilon_e)&k&r^2\\ \hline
1&(1,0,0,0)&17&1\\
6&(0,1,1,0)&2&1\\
11&(1,1,0,1)&18&-1\\
14&(0,1,1,1)&6&0
\end{array}
\]
where the final row is the \(F=0\) chart. The script re-imports the preceding
first-order chart census and checks that this list has not changed.

## 2. Taylor data through degree three

Let \(H=h_2/19\) and \(G=f(1)/19\). Rebuilding the triangular recurrence
through total degree three gives the terms needed here:
\[
\begin{aligned}
H_1={}&10a+17c+9d+18e,\\
H_2={}&15b^2+8ab+5ef+\text{terms involving at least two of }a,c,d,e,\\
[H_3]_{b^3}={}&10b^3,\\[2mm]
G_1={}&14a+12c+12d,\\
G_2={}&8b^2+f^2+3ab+17ef
       +\text{terms involving at least two of }a,c,d,e,\\
[G_3]_{b^3}={}&18b^3.
\end{aligned}
\]
Here \(H_j,G_j\) denote homogeneous parts of total degree \(j\), and
\([\,\cdot\,]_{b^3}\) means the pure \(b^3\) coefficient. The exact
all-witnesses-at-1 constants are
\[
\frac{h_2(1)}{19}=122226935590,\qquad
G(0)=-53019368368,
\]
both of 19-adic valuation one. They therefore occur at \(\pi\)-adic order
16 and do not affect the calculations through order three.

Put \(g(1+T)=\sum c_jT^j\). Then
\[
c_1=h_3-h_2,\qquad c_2=h_4-h_3+h_2.
\]
At the all-centre specialization the exact calculation gives
\[
\overline{h_2/19}=0,\quad
\overline{h_3/19}=1,\quad
\overline{h_4/19}=11,\quad
\overline{c_2/19}=10.
\]
Moreover, the linear parts of \(h_3/19\) and \(h_2/19\) have no \(b\)
or \(f\) term. Since \(a,c,d,e=O(\pi^2)\) on the four charts, the common
residual factor has the first-order expansion, for unit \(Z\),
\[
\Phi(Z)=Z^{17}+Z+C+10\pi Z^2+O(\pi^2),
\qquad C=\pi C_1+\pi^2 C_2+O(\pi^3).
\]
The coefficient of \(Z\) is \(1+O(\pi^2)\); coefficients of \(Z^j\)
for \(j\ge3\) are \(O(\pi^2)\). For the small root
\(Z=\pi\eta\), the \(10\pi Z^2\) term starts only at order \(\pi^3\).

## 3. The next-order equations

Set
\[
\alpha=10\epsilon_a+17\epsilon_c+9\epsilon_d+18\epsilon_e,\qquad
\beta=14\epsilon_a+12\epsilon_c+12\epsilon_d.
\]
The preceding first-order equations are
\[
(1+\alpha)\eta_0+15B^2+7F^2=0,\qquad
\beta\eta_0+8B^2+F^2=0.
\]
The simple residual-root derivative is
\[
17B^{16}+1=-16=3\pmod{19}.
\]
Using the first-order expansion of \(\Phi\) at the two unit roots \(B,F\)
gives
\[
B_1=\frac{\eta_0-10B^2}{3},\qquad
F_1=\frac{\eta_0-10F^2}{3}
\quad(F\ne0).
\]
The \(F=0\) row does not require a choice of \(F_1\), since every occurrence
of that correction is multiplied by \(F\).

Write \(\eta=\eta_0+\pi\eta_1+\cdots\). Substituting the degree-three jets
above into the small-root equation \(\Phi(\pi\eta)=0\) and the centroid
equation \(G=0\), then eliminating \(\eta_1\), gives
\[
\delta-\frac{\beta}{1+\alpha}\gamma=0,
\]
where
\[
\begin{aligned}
\gamma={}&30BB_1+14FF_1
 +8\epsilon_a\eta_0B+5\epsilon_e\eta_0F+10B^3,\\
\delta={}&16BB_1+2FF_1
 +3\epsilon_a\eta_0B+17\epsilon_e\eta_0F+18B^3.
\end{aligned}
\]
All coefficients are in characteristic 19. Since \(B\ne0\), divide by
\(B^3\), put \(k=\eta_0/B^2\) and \(r=F/B\), and substitute the unit-root
corrections. The resulting scalar condition is \(c_0+c_1r=0\), with:
\[
\begin{array}{c|c|c|c}
\text{mask}&(c_0,c_1)&\text{allowed }r&\text{consequence}\\ \hline
1&(3,8)&r=\pm1&11\text{ or }14,\ \text{impossible}\\
6&(8,18)&r=\pm1&7\text{ or }9,\ \text{impossible}\\
11&(16,16)&r^2=-1&r=-1\text{ would be forced, contradiction}\\
14&(0,c_1)&r=0&\text{equation vanishes at this order}
\end{array}
\]
For mask 11, \(-1\) has square \(1\), not \(-1\), in characteristic 19.
Thus masks 1, 6, and 11 are eliminated at the next \(\pi\)-adic order.
Mask 14, with
\[
u_3=0,\quad u_{10}=u_{12}=u_{14}=\Delta,\quad F=0,\quad
\eta_0=6B^2,
\]
remains possible at this order.

## 4. Reproduction and scope

Run:
\[
\texttt{python3 research/casas-alvero/degree20\_seven\_S1\_C0\_next\_order\_audit.py}
\]
and
\[
\texttt{python3 -m unittest discover -s research/casas-alvero -p
"test\_degree20\_seven\_S1\_C0\_next\_order\_audit.py" -v}.
\]

The audit reconstructs the Hasse recurrence modulo 19 through degree three,
checks the exact centre constants and \(c_2/19\), calls the prior exhaustive
four-chart census, and verifies the next-order eliminations.

This does **not** yet exclude mask 14. The exact-zero/high-root ambiguity in
the \(F=0\) witness and higher \(\pi\)-adic terms still have to be resolved.
No full S1, degree-20, or unrestricted Casas--Alvero conclusion is claimed.
