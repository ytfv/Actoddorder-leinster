# Removing the automatic resultant factors

**Status:** elementary lemma, proved here.

Let
[
P(x)=x^n+sum_{j=1}^{n-2}a_jx^j
]
be the translated, monic normal form, and let
[
R_i=operatorname{Res}_x(P,D^{[i]}P),qquad 1le ile n-2.
]

## Lemma

For every (2le ile n-2), (a_i) divides (R_i). Also (a_1^2) divides (R_1).

### Proof for (ige2)

The constant term of the Hasse derivative is
[
D^{[i]}P(0)=a_i.
]
After setting (a_i=0), both (P) and (D^{[i]}P) are divisible by (x). They therefore have a common root, so their resultant vanishes identically on the coefficient hyperplane (a_i=0). Since the coefficient ring is a polynomial ring over a field, this implies (a_imid R_i).

### Proof for (i=1)

Here (D^{[1]}P=P'), and
[
R_1=operatorname{Res}(P,P')
]
is, up to the standard sign convention, the discriminant of the monic polynomial (P). Write (P=xQ), where
[
Q=x^{n-1}+a_{n-2}x^{n-3}+cdots+a_2x+a_1.
]
The discriminant product formula for (xQ) gives
[
operatorname{Disc}(xQ)=Q(0)^2operatorname{Disc}(Q)
=a_1^2operatorname{Disc}(Q).
]
Thus (a_1^2mid R_1). (square)

## Reduced equations on a support stratum

For a fixed support
[
S={j:a_j
e0}subseteq{1,ldots,n-2},
]
define
[
Q_1=R_1/a_1^2,qquad Q_i=R_i/a_iquad(ige2).
]
On this stratum, the Casas–Alvero conditions are equivalent to
[
Q_i=0quad	ext{for every }iin S.
]
All indices outside (S) are automatic because the corresponding Hasse derivative vanishes at the already-known root (0).

This gives a square system of (|S|) equations in the (|S|) nonzero coefficient variables. It is the natural system to study after the support reduction: the automatic coordinate factors have been removed, and the remaining equations express genuinely nonzero witnesses.

**Important:** square does not imply inconsistent, and a generic-dimension heuristic is not a proof. The task is to show that this reduced system has no point in the algebraic torus ((mathbb C^	imes)^S), for every admissible support (S).

## Computational implications

- Enumerate supports, not arbitrary coefficient vectors.
- For each support, compute the reduced (Q_i) only for (i\in S).
- Use exact rational or modular elimination, with a characteristic-zero lifting/verification argument before drawing a conclusion over \(\mathbb C\).
- Use the published support-size restriction (see [SupportReduction.md](SupportReduction.md)) to begin at \(|S|\ge3\), and investigate \(|S|=4\) as the first not-yet-excluded support size.
- In degree 20 there are \(\binom{18}{4}=3060\) supports of size four. This is finite and potentially amenable to a structured computational campaign, but each case still needs a certified algebraic exclusion.
