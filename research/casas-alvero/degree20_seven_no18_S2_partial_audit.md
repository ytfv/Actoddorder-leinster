# S2 no-index-18 support: partial leading-residue audit

**Status: partial only.** This note records an exact reduction for
\[
S_2=(3,5,6,10,13,16,19),
\]
but does not exclude the support: patterns with four, five, or six distinct
nonzero leading residues have not yet been eliminated.

Write the six non-19 witness shifts as \(a,b,c,d,e,f\), in the displayed
support order. The initial Taylor calculation gives
\[
G_1=11a+8b+5d+e+13f,
\qquad
A_{2,1}=9a+15b+4d+5e+12f,
\]
with \(A_{3,0}=4\) and \(A_{4,0}=0\). Put \(L=A_{2,1}(z)\) for the leading
residue vector \(z\). If \(L\ne0\), the common root equation at the first
Newton scale has reduced form
\[
Z^2\big((L+4)Z^{17}-4Z-L\big)=0.
\]
The nonzero leading residues are therefore roots of
\[
P_L(Z)=(L+4)Z^{17}-4Z-L,
\]
and the normalized reference witness is \(Z=1\).

## The \(L=0\) branch

When \(L=0\), the nonzero roots of the reduced equation are
\(\mu_{16}\), while zero is a triple root. The exact
\(\mathbb F_{19^4}\) meet-in-the-middle check in
[degree20_seven_no18_S2_partial_audit.py](degree20_seven_no18_S2_partial_audit.py)
shows that \(G_1=0\) and \(L=0\) force
\[
a=b=d=e=f=0;
\]
\(c\) is unrestricted. Thus at most one distinct nonzero leading witness
value occurs, contrary to the two-distinct-non-1-witness restriction. This
removes the \(L=0\) branch without assuming that zero-residue shifts lift
uniquely.

## The \(L\ne0\), two- and three-group cases

For a leading group pattern, coordinates in the same group have the same
nonzero residue; zero coordinates are recorded separately. The verifier
enumerates all restricted-growth patterns with two or three nonzero groups.

- With two groups, exactly six patterns survive the first-order equations
  \(G_1=0\) and \(P_L(z_g)=0\). The restricted quadratic \(G_2\) eliminates
  five. The only remaining pattern is
  \[
  (a,b)=(1,1),\qquad(c,d,e,f)=(8,8,8,8),
  \]
  with \(L=2\). Its two nonzero roots \(1,8\) are simple. The restricted
  quadratic is \(5u_1^2+2u_2^2\), which vanishes at \((1,8)\).

- The first Hensel correction for that exceptional pattern is inconsistent.
  Writing the two group corrections as \(w_1,w_2\), the order-\(\pi\) root
  equations reduce modulo 19 to
  \[
  6(w_1+w_2)+14=0,\qquad 10(w_1+w_2)=0.
  \]
  The first requires \(w_1+w_2=4\), while the second requires \(w_1+w_2=0\).
  Hence this apparent leading solution has no p-adic lift.

- With three groups, the only first-order pattern not immediately
  inconsistent has groups \(\{a,b\},\{c\},\{d,e,f\}\). The resultant of
  \(P_L(z)\) with the restricted quadratic leaves only \(w=8\); at that
  value the common root in the other group is \(z=8\) as well. The two
  proposed groups therefore merge, so this is not a genuine three-group
  pattern.

The one two-group pattern with a repeated root is
\((a,b,d,e,f)\) together and \(c\) alone. Its repeated root is \(2\), but
the singleton group has zero \(G_1\)-coefficient and the restricted
quadratic is nonzero there; the repeated lift cannot contribute a
linear correction to \(G\). The other displayed two-group roots are simple.

## Remaining work

The script intentionally stops after the two- and three-group cases.
Patterns with \(t\ge4\) distinct nonzero leading residues remain to be
classified. In addition, any proposed extension of the group-lift argument
must explicitly handle multiple roots of \(P_L\); simple-root uniqueness
cannot be assumed globally.

This is a useful narrowing of S2, not a proof that S2 is impossible.
