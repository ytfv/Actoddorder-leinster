# Single-interior-label reduction: exact Taylor gap and hostile model

**Status:** proved necessary condition plus an exact test model; not a proof of unrestricted Casas–Alvero. This is an independent follow-up to the interior-witness tensor reduction. No existing file was edited.

## Setup

Let (finmathbb C[X]) be monic, nontrivial, centered, and Casas–Alvero of degree (n). Write its distinct root labels as (a_1,ldots,a_r), with multiplicities (m_i), and put
[
M=max_i m_i,qquad delta=n-M.
]
Let (t) be the number of root labels in the relative interior of the convex hull of all root labels (relative interior is taken in the affine span, so this includes the collinear case).

The convex-hull witness lemma in the current research checkpoint says that a boundary label (a_i) cannot be a root of (f^{(q)}) when (qge m_i). Since (q=n-kge Mge m_i) for (1le kledelta), every CA witness for the derivatives of degrees (1,ldots,delta) must be one of the (t) interior labels.

## Proposition: the one-interior-label Taylor gap

If (t=1), and (c) is the unique interior root label, then
[
f^{(n-k)}(c)=0quad(1le kledelta),qquad f(c)=0.
]
Consequently, in the Taylor expansion at (c),
[
f(c+Z)=Z^n+sum_{j=1}^{M-1}u_j Z^j.
]
In particular the coefficients of (Z^0) and of every (Z^j) for (Mle j<n) vanish. This is an exact identity over (mathbb C), not a residue-field statement.

**Proof.** For each (k) in the indicated range, a CA witness for (f^{(n-k)}) must be an interior root label by the boundary lemma. There is only one such label, (c), so the displayed derivative vanishes at (c). Taylor's formula identifies the coefficient of (Z^{n-k}) with (f^{(n-k)}(c)/(n-k)!). As (k) ranges from (1) to (delta), the exponents (n-k) range from (M) to (n-1). Also (f(c)=0), giving the constant coefficient. Monicity supplies the (Z^n) coefficient. ∎

## Hostile test: the Taylor gap and convex geometry alone do not contradict

The polynomial
[
g(Z)=Z^4-Z=Z(Z^3-1)
]
has four distinct roots: (0) and the three cube roots of unity. The origin is strictly inside the equilateral triangle formed by the other three roots; the other three labels are on its boundary. It is centered, and its Taylor expansion at the unique interior root has precisely the one-interior-label shape (Z^4+u_1Z) (here (M=1), (delta=3)).

It is **not** a Casas–Alvero polynomial: (g'(Z)=4Z^3-1), and (g) and (g') have no common root. Thus it is a hostile model only for the proposed inference “one interior label plus the forced Taylor gap is already impossible.” That inference is false. The full higher-derivative witness equations are essential.

## What this does and does not add

The proposition isolates a sharply constrained geometric branch. For (t=1), the high Taylor coefficients vanish in a whole interval, leaving a polynomial with a potentially long low-degree tail. For (t>1), the same convex-hull argument gives a finite witness alphabet of size (t), which is the dimension parameter in the interior-root tensor construction already recorded in `effective_deficiency_bound.md`.

The exact remaining obstacle is to use the simultaneous CA equations for derivative degrees (1,ldots,delta) to rule out (or tightly bound) the low-degree tail in the one-interior-label case, and then to obtain a bound uniform in (t). The example above rules out using only convex-hull geometry and the Taylor gap. No unrestricted theorem or counterexample is claimed.
