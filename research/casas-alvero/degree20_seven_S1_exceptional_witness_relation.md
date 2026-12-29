# S1 exceptional branch: exact first-order witness compatibility

**Status:** a necessary-condition reduction inside the exceptional
\(C^{16}=15\) branch. This does not exclude that branch.

Let
\[
\overline F(Z)=Z^{17}+Z+C
\]
be the residual polynomial from the common-root-cluster bridge, and suppose
it is not squarefree. The prior discriminant audit gives a unique double
root \(t\) with
\[
t^{16}=10,\qquad C=8t.
\]
After writing \(Z=tW\), every scaled residual root is a root of
\[
Q(W)=10W^{17}+W+8.
\]

The first-order S1 recurrence audit gives, in variable order
\((u_3,u_4,u_{10},u_{12},u_{14},u_{15})\),
\[
\overline{h_2/19}
=10u_3+17u_{10}+9u_{12}+18u_{14}
+O(u^2).
\]
Since \(C=h_2/\pi^{17}\), \(u_m/\pi\) reduces to a root \(z_m\) of
\(\overline F\), and \(C=8t\), division by \(t\) yields the necessary
condition
\[
\boxed{10w_3+17w_{10}+9w_{12}+18w_{14}=8,}
\qquad w_m=z_m/t.
\]
In the exceptional branch none of the six support witnesses can equal 1:
otherwise \(g(1)=0\), hence \(h_2=0\) and \(C=0\), contrary to
\(C^{16}=15\). Each scaled witness residue is therefore one of the roots
of \(Q\).

## The full residue root set

The factorization already recorded in the discriminant note is
\[
\begin{aligned}
Q(W)={}&10(W+9)(W-1)^2
(W^2+3W+13)(W^2+14W+17)\\
&\cdot Q_5(W)R_5(W),
\end{aligned}
\]
where
\[
Q_5(W)=W^5+W^4+7W^3+13W^2+12,
\]
\[
R_5(W)=W^5+13W^4+2W^3+7W^2+18W+4.
\]
The two quadratic factors are irreducible over \(\mathbb F_{19}\). Both
quintics are irreducible by the degree-five Frobenius criterion:
\[
\gcd(H,W^{19}-W)=1,\qquad W^{19^5}\equiv W\pmod H.
\]
Thus the full distinct root set has 16 elements. The attached standard-library
script constructs all 16 in the tower
\[
\mathbb F_{19}\subset\mathbb F_{19^5}\subset\mathbb F_{19^{10}},
\]
checks each root by direct substitution into \(Q\), and independently checks
the two quintic Frobenius criteria. The quadratic extension is obtained by
adjoining a root of \(B^2+3B+13\), whose discriminant 14 remains a nonsquare
over the odd-degree extension \(\mathbb F_{19^5}\).

## Exact tuple census

There are \(16^4=65\,536\) possible ordered values for
\((w_3,w_{10},w_{12},w_{14})\). Exhausting them in the explicit field
representation gives exactly **44** solutions of the boxed linear relation.
Each support witness also differs from both 0 and 1: it cannot be 0
because its own supported Hasse derivative at 0 is
\(\binom{20}{m}b_m\ne0\), and it cannot be 1 because that would make
\(g(1)=h_2=0\), hence \(C=0\). Thus each of the six scaled witness
residues is indeed one of the roots of \(Q\).

The two other support witnesses \(w_4,w_{15}\) do not occur in this first
linear relation, so this filter leaves
\[
44\cdot16^2=11\,264
\]
of the \(16^6=16\,777\,216\) possible six-witness residue assignments.

The computation is exact finite-field arithmetic, not a point search in an
unbounded field: the splitting field and its complete 16-element root set
are explicitly constructed. The checker also imports the first-order
recurrence verifier from the preceding S1 bridge and asserts the exact
coefficient vector used in the boxed equation.

## Reproduction and scope

Run:

    python3 research/casas-alvero/degree20_seven_S1_exceptional_witness_relation.py
    python3 -m unittest discover -s research/casas-alvero -p "test_degree20_seven_S1_exceptional_witness_relation.py" -v

This is an exact necessary-condition filter only. The 44 surviving four-label
tuples are not excluded by this argument; additional higher-order or
higher-precision local equations are still needed to settle the exceptional
S1 branch. No degree-20 or unrestricted Casas–Alvero solution is claimed.
