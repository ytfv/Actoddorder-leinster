# Degree 20, maximum multiplicity 5: exclusion of mask \(J=16269\)

**Status: the individual mask \(J=16269\) is rigorously excluded.** This is a new \(19\)-adic lift argument, not a numerical sieve. It does not yet exclude the whole \(M=5\) stratum.

The standalone verifier is degree20_m5_J16269_p19_phase_exclusion_20261229.py. It uses only the Python standard library and the two existing checkpoint JSON files.

## 1. The unresolved mask and its coordinates

In degree20_m5_r5_signed_gradient_checkpoint.json, \(J=16269\) is one of the 119 live members of the 187-mask \(r=5\) list. It was not among the 68 primary exclusions. It also survives the existing \(E_2/E_3\) phase checkpoint: its recorded phase assignments are the all-zero vectors. The signed linear data are
\[
L=12x_6+3x_{11},
\]
with the four non-centroid witness indices
\[
F=\{6,9,10,11\},\qquad
J=\{5,7,8,12,13,14,15,16,17,18\}.
\]
Here \(x_i=y_i\) for \(i\in F\), while \(y_i=1\) for \(i\in J\).

We use exactly the binomial normalization and the \(p=19\) centroid normalization in the research checkpoint:
\[
f(X)=\sum_{i=5}^{20}\binom{20}{i}b_iX^i,\qquad
b_{20}=1,\quad b_{19}=-1.
\]
The recurrence is
\[
b_i=-\sum_{j=i+1}^{20}\binom{20-i}{j-i}b_jy_i^{\,j-i}.
\]
All witness coordinates are integral in the normalized \(19\)-adic model. Since
\[
\binom{20}{i}\equiv0\pmod {19}\quad(5\le i\le18),
\]
the polynomial reduces to
\[
\bar f(X)=X^{20}-X^{19}=X^{19}(X-1).
\]
The \(19\) roots in the zero-residue disk are precisely the non-centroid roots; the centroid is the unique root reducing to \(1\).

## 2. A root-phase lemma

Specializing the recurrence modulo the maximal ideal, \(y_i=1\) for \(i\in J\) and \(y_i=0\) for \(i\in F\). Exact integer descent gives
\[
b_5\equiv -101178\equiv16\pmod {19}.
\]
In particular \(b_5\) is a unit. Also
\[
\binom{20}{5}=19\cdot816,\qquad 816\cdot16\equiv3\pmod {19}.
\]

Let \(\alpha\ne0\) be any root of \(f\) in the zero-residue disk, and put \(t=v_{19}(\alpha)>0\), with \(v_{19}(19)=1\). Dividing \(f(\alpha)=0\) by \(\alpha^5\), the constant term \(\binom{20}{5}b_5\) has valuation exactly \(1\). The terms with \(6\le i\le18\) have valuation at least \(1+(i-5)t>1\); the \(i=20\) term has valuation \(15t\); and the \(i=19\) term has valuation \(14t\), because \(20b_{19}\) is a unit. Thus cancellation is possible only when
\[
14t=1.
\]
Choose \(\tau\) with \(\tau^{14}=19\), and write \(\alpha=\tau u\), where \(u\) is a unit. Dividing the root equation by \(19\) and reducing gives
\[
816\bar b_5+20\bar b_{19}\bar u^{14}=0,
\qquad\text{hence}\qquad
\boxed{\bar u^{14}=3}.
\]
Consequently, for any two nonzero roots \(\alpha,\beta\) in the zero-residue disk,
\[
\boxed{\overline{\beta/\alpha}^{\,14}=1}.
\]
This statement is in the residue field of a common finite extension; no unramifiedness assumption is used.

## 3. Exact low-degree expansion of \(E\)

For this mask, substitute \(y_i=1\) for \(i\in J\) and \(y_i=x_i\) for \(i\in F\) into the recurrence and form
\[
E=-1+\sum_{i=5}^{18}\frac{\binom{20}{i}}{19}b_i.
\]
Every coefficient is an integer. Write \(E=E_0+E_1+E_2+E_3+\cdots\), where \(E_d\) is homogeneous of total degree \(d\) in \(x_6,x_9,x_{10},x_{11}\). Exact descent gives
\[
E_0=-76919220,\qquad v_{19}(E_0)=1,
\]
and, modulo \(19\),
\[
\begin{aligned}
E_1&=12x_6+3x_{11},\\
E_2&=15x_6^2+4x_6x_{11}
       +15x_{10}^2+8x_{10}x_{11}+7x_{11}^2,\\
E_3&=2x_6x_{10}x_{11}+18x_6x_{10}^2+3x_6x_{11}^2
 +10x_6^2x_{11}\\
&\quad+4x_9x_{10}x_{11}+17x_9x_{10}^2
 +17x_9^2x_{11}+7x_9^3\\
&\quad+6x_{10}x_{11}^2+17x_{10}^3+9x_{11}^3.
\end{aligned}
\]
The file verifier reconstructs these forms by sparse polynomial arithmetic over \(\mathbb Z\), truncated only above total degree three.

## 4. The \(E=0\) equation forces all four free witnesses to be zero

Each \(x_i\) is itself a root of \(f\) in the zero-residue disk. By the root-phase lemma, each \(x_i\) is either exactly zero or has valuation \(1/14\), and any two nonzero \(x_i,x_j\) have leading-unit ratio whose fourteenth power is \(1\).

First take the lowest-valuation part of \(E=0\), namely \(E_1\). If precisely one of \(x_6,x_{11}\) were nonzero, this part could not vanish. If both are nonzero, it gives
\[
\overline{x_{11}/x_6}=-12/3=-4.
\]
But the root-phase lemma requires this ratio to have fourteenth power \(1\), whereas
\[
(-4)^{14}\equiv17\not\equiv1\pmod {19}.
\]
Therefore
\[
x_6=x_{11}=0
\]
exactly.

With these variables zero, the lowest-valuation part is the quadratic term \(15x_{10}^2\). Since \(15\) is a unit modulo \(19\), it forces \(x_{10}=0\). With \(x_6=x_{10}=x_{11}=0\), the cubic initial term is \(7x_9^3\), so \(x_9=0\). These steps are valuation comparisons: the constant \(E_0\) has valuation \(1\), and terms of degree \(d\) in nonzero \(x_i\)'s have valuation at least \(d/14\); terms whose displayed coefficient vanishes modulo \(19\) have strictly higher valuation.

Thus all four free witness coordinates are exactly zero. Substitution into the exact recurrence gives \(E=E_0=-76919220\ne0\), contradicting the necessary equation \(E=0\).

Hence the mask \(J=16269\) is impossible.

## 5. Scope and remaining gap

This settles one previously live \(M=5\), \(r=5\) witness mask. It does **not** settle maximum multiplicity five: the other \(r=5\) masks and, more substantially, the \(r\ge6\) masks are not covered by this argument. In particular, the root-phase lemma above used \(b_5\) a \(19\)-adic unit; when \(b_5\) is divisible by \(19\), the Newton polygon and leading-root phase change, and this certificate makes no claim about those branches.

Run the exact verifier with:
python3 degree20_m5_J16269_p19_phase_exclusion_20261229.py
