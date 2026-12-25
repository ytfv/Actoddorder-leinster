# Ordinary ultracategories, representability, and coherence

This is a separate research track in the repository. It does not import or modify the Leinster modules.

## Scope and status

The project studies the virtual ultracategory of points of a topos and asks when it is representable as an ordinary ultracategory. The current claims are research claims, **not yet independently verified or published results**. The original source note explicitly warned that references and attributions had not been checked. Preserve that distinction.

Representability is stronger than merely having a greatest limit for every ultrafilter, but weaker than the Łoś property.

## Definitions

For a topos E with enough points, write P = pt(E) for its virtual ultracategory of points. Its multihom is
[
P(x;(y_i)_{i\in I,\mu})=\operatorname{Nat}\left(x^*,\prod_\mu y_i^*\right).
]

Here an ordinary ultracategory means a **representable** virtual ultracategory:

1. For every ultrafilter-indexed family (y_i)_μ, there is a universal arrow z → (y_i)_μ inducing P(x;(y_i)_μ) ≅ Hom(x,z).
2. Composites of universal arrows are universal for the dependent-sum ultrafilter.

The second condition is essential. Existence of greatest ultrafilter limits alone does not ensure compatibility of iterated limits with dependent sums.

An object A in E is a **Łoś object** if, for every such family and its universal point z, the canonical map
[
z^*A\longrightarrow\prod_\mu y_i^*A
]
is a bijection. Let E^Ł be the full subcategory of Łoś objects.

## Main working claims

### Counterexample to “ordinary implies coherent”

Take E = Sh([0,1]). Its points are the ordinary points of the compact Hausdorff interval. Every ultrafilter has a unique limit, and iterated limits agree with the dependent-sum limit. Thus its point virtual ultracategory is expected to be representable.

But Sh([0,1]) is not coherent: a coherent localic topos is sheaves on a spectral space, whereas the nontrivial connected compact Hausdorff interval is not spectral.

The failure of the Łoś property is visible for y_n = 1/n, a non-principal ultrafilter, and the subterminal sheaf A = (0,1] ⊆ [0,1]:
[
z^*A=\varnothing,\qquad \prod_\mu y_n^*A=1.
]
This separates representability from Łoś exactness.

### Theorem A (proposed localic characterisation)

For sober X, the proposed equivalences are:
1. pt(Sh(X)) is representable as an ordinary ultracategory;
2. X is stably compact;
3. Sh(X) is a retract of a coherent localic topos.

Intended proof route:
- universal arrows give greatest ultrafilter limits (strong sobriety);
- universality of composites gives the relational identity between iterated ultrafilter convergence and convergence along the dependent-sum ultrafilter;
- a Pisani-style criterion identifies this identity with core-compactness;
- sober core-compact spaces are locally compact, and locally compact sober spaces are stably compact;
- stably compact locales are precisely retracts of coherent/spectral locales.

**Critical verification task:** state the relational identity with exact conventions for ultrafilter pushforward, multiplication, and dependent sum, and prove both inclusions. Do not cite the criterion until its hypotheses and orientation have been checked against the original source.

### Theorem B (proposed retract stability)

If a topos E is a retract of a topos E' whose virtual ultracategory of points is representable, then the virtual ultracategory of points of E is representable.

The proposed proof uses induced maps of virtual ultracategories s:P → P' and r:P' → P, with rs ≅ 1. A universal arrow in P' makes each multihom functor of P a retract of a representable functor. The induced idempotent on the representing point must split in the category of points.

The composition part needs a careful typed proof. In particular, the uniqueness argument must explicitly establish p_s r(t_s)=1 from the split-idempotent data; it must not skip this step. A separate lemma is needed that idempotents split in the category of points of a Grothendieck topos.

### Theorem C (proposed coherence criterion)

For a topos E with enough points, the proposed criterion is
[
E\text{ coherent}\quad\Longleftrightarrow\quad
\text{universal points exist and }E^{Ł}\text{ generates }E.
]
In that case E^Ł should be exactly the coherent objects.

The quasi-compactness argument for a Łoś object uses a directed union A = ⋃_a A_a of proper subobjects, enough points to choose witnesses outside each A_a, and an ultrafilter extending the tail filter. The Łoś bijection then forces a witness into some A_b on a large set, contradicting the tail condition.

Details still to prove explicitly:
- closure of E^Ł under finite limits;
- the finite-subcover reduction from a coherent generating cover to a coherent object covering a quasi-compact object;
- coherence of the kernel pair and the quotient argument;
- all uses of enough points and preservation of the relevant colimits.

### General conjecture

For a topos E with enough points:
[
\mathfrak{pt}(E)\text{ is representable}
\quad\Longleftrightarrow\quad
E\text{ is a retract of a coherent topos}.
]
The reverse implication is the proposed Theorem B. The forward implication is proposed only in the localic case via Theorem A. The general non-localic direction remains open in this research note.

## Further test cases

- **Strong sobriety versus stable compactness:** investigate X = Q ∪ {⊥}, with the usual opens of Q plus X itself. The supplied argument claims it is sober and strongly sober but not locally compact, and that composition fails for a suitable dependent-sum ultrafilter. Verify every convergence assertion.
- **Atomic topoi / classifying topoi:** investigate whether BG for an infinite discrete group has representable points. The ultrapower G^I/μ and its orbit decomposition need a fully explicit calculation.
- Compare the definitions with Saadia's zero-dimensional result, Lurie's Ultracategories, work on generalised ultracategories, and representable spaces. No novelty or attribution claim is made here.

## Lean formalisation plan

The initial Lean module formalises only elementary retract infrastructure. It does **not** claim to formalise topoi, points, ultracategories, stable compactness, or Theorems A–C. Build in layers:

1. Split retracts and injectivity.
2. Idempotent splitting in the category of points.
3. Representable functor retract lemma.
4. Representability preserved by retracts (Theorem B).
5. Ultraproducts of sets preserve finite limits.
6. Łoś-object closure and quasi-compactness (Theorem C).
7. Localic convergence identity and stable compactness (Theorem A).

The Lean module is deliberately kept out of the Leinster root module. CI builds it as a separate library.
