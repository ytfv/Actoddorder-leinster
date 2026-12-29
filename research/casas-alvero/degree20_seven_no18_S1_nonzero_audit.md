# Degree 20, seven-support S1: exact nonzero-a residue calculation

**Status:** exact finite-field calculation for the \(a\ne0\) first-order branch. Its promotion to a characteristic-zero exclusion is conditional on a common-integral-root-polynomial Hensel bridge that is not established here. The \(a=0\) branch also remains open.

Let
\[
S_1=(3,4,10,12,14,15,19),
\]
and write the six scaled witness-shift residues in increasing support order as
\((a,b,c,d,e,f)\). We use the first-order normalization and notation of
[degree20_seven_no18_S1_full_audit.py](degree20_seven_no18_S1_full_audit.py).
The nonzero residue equation is
\[
Q(Z)=Z^{17}+Z-2=0,
\]
and zero is also an allowed residue. The exact check constructs
\(\mathbb F_{19^{14}}\), verifies its defining modulus by Rabin's test,
splits \(Q\) into its 17 distinct roots, and checks that every one is simple.

## Centroid fibre

The verified linear equation from \(G=f(1)/19\) is
\[
14a+12c+12d=0.
\]
Exhausting all \(18^3\) triples from \(\{0\}\cup\operatorname{Roots}(Q)\)
shows that its only solutions are
\[
a=c=d.
\]
In the branch under consideration \(a\ne0\), write this common residue as
\(u\). The finite calculation proves that \(u\) is a simple root of
\(Q\). To conclude that the **actual** three witness shifts coincide, one
still needs to prove that they are roots of one and the same integral local
polynomial whose reduction is \(Q\). The script does not construct that
polynomial or establish the required root-cluster correspondence; the
simple-root Hensel uniqueness lemma alone does not supply those hypotheses.
See [the Hensel-bridge audit](degree20_seven_no18_S1_hensel_bridge.md).

## Why the raw quadratic term is valid on this branch

The normalized recurrence gives, modulo 19,
\[
G_1=14a+12c+12d
\]
and
\[
\begin{aligned}
G_2={}&14a^2+3ab+11ac+16ad+8b^2\\
     &+c^2+2cd+17ef+f^2.
\end{aligned}
\]
The exact integer coefficients of the linear terms in \(b,e,f\) are
divisible by 19. **Conditional valuation step.** If the common-polynomial Hensel bridge
holds, the actual \(a,c,d\) shifts are equal, and their combined linear
coefficient is divisible by 19 because
\(14+12+12=38\equiv0\pmod {19}\). The coefficients of the linear terms
in \(b,e,f\) are already divisible by 19. Under that hypothesis, linear
contributions have valuation at least \(1+1/16=17/16\), while the
quadratic term has valuation \(2/16\) and higher terms have valuation at
least \(3/16\). Then the order-\(2/16\) coefficient is exactly \(G_2\).
Without the common-polynomial bridge this valuation comparison is not
justified for the actual lifts.

Substituting \(a=c=d=u\) gives
\[
G_2=6u^2+3ub+8b^2+17ef+f^2.
\]
The audit allows \(b,e,f\) independently to be any of the 18 values in
\(\{0\}\cup\operatorname{Roots}(Q)\); it imposes no extra derivative-root
equations and no two-distinct-residue restriction. Exact arithmetic in
\(\mathbb F_{19^{14}}\) checks all
\[
17\cdot18^3=99\,144
\]
assignments with \(u\ne0\), and the displayed expression is nonzero in
every case. This proves nonvanishing of the **finite-field quadratic residual** on
all 99,144 assignments. It yields a characteristic-zero contradiction
only after the conditional valuation step above is established.

The reproducible checker is
[degree20_seven_no18_S1_nonzero_audit.py](degree20_seven_no18_S1_nonzero_audit.py);
it checks the finite field, the complete residue set, the centroid fibre,
the recurrence-derived \(G_1,G_2\), and all 99,144 values. It does not
construct the shared local polynomial required by the Hensel argument.

## Remaining branch

When \(a=0\), the zero residue of the full initial root polynomial
\(Z^2Q(Z)\) is double. Therefore the simple-root uniqueness argument does
not identify the actual \(a,c,d\) witness shifts. Their higher-order
corrections can contribute to \(G\) at the same order as \(G_2\), and this
audit makes no claim about that branch. S1 remains unresolved until this
double-residue case is treated.

This result is only a partial reduction within one of the two no-index-18
seven-support masks. It does not settle the other mask, the 43 supports
with \(H_2(1)/19\ne0\), any full support-size-seven theorem, or the
Casas–Alvero conjecture.


## Conditional calculation in the zero-residue branch

The same recurrence-derived quadratic form gives, when \(a=c=d=0\),
\[
G_2=8b^2+17ef+f^2.
\]
If one proves that every zero first-order residue is the *exact* normalized
root (so that no higher-order correction remains in \(a,c,d\)), then the
two-value exclusion above forces \(b,e,f\) to contain at least two distinct
nonzero residues. The script now checks all \(5,712\) such assignments in
\(\mathbb F_{19^{14}}\), and \(G_2\) is nonzero in every one.

This is not yet an exclusion of \(a=0\). The missing step is the exact
zero-residue lifting statement: it must be derived from the full scaled
root polynomial after dividing out the known double factor at the
normalized root. Until the quotient's integral reduction and its nonzero
constant term are proved for every hypothetical S1 solution, the zero
residues may have higher-order corrections, and this raw \(G_2\) calculation
cannot be promoted to a characteristic-zero contradiction.
