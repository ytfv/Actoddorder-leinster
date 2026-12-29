# Independent audit of the degree-20 five-support exclusion

**Current assessment:** the five-candidate modular filter is justified; the subsequent Taylor/Newton argument has been independently checked at the exact-arithmetic level and appears coherent in this pass. The degree-20 conjecture itself remains open.

## Correction to the initial audit

An earlier version of this note objected that the (p=19) recurrence assumed all derivative witnesses had the same residue. That objection missed the simple-root argument and was incorrect.

After valuation normalization and the first support filter,
[
ar f(X)=X^{20}+ar a_{19}X,qquad ar a_{19}
e0.
]
Over the algebraic closure of the residue field, scale the unique nonzero root to (1):
[
ar f(X)=X(X-1)^{19}.
]
The root (0) is simple in the reduction and is already an exact root of (f). Since (f) splits into integral roots, it is the only root reducing to (0). For each (min S), the witness (r_m) is nonzero: the relevant Hasse derivative evaluated at (0) is (a_m
e0). Therefore every witness reduces to (1). The common-residue recurrence is justified, although the witnesses' higher (19)-adic lifts need not be equal.

The corrected [size5_filter.js](size5_filter.js) records this argument and reproduces 54 first-stage supports and the five second-stage candidates:
[
(3,4,10,18,19), (3,10,16,17,19),(4,5,10,17,19), (4,10,12,17,19),(8,10,16,17,19).
]

## Exact-arithmetic verification

I independently executed the current [size5_taylor.py](size5_taylor.py) source. All assertions passed, including:

- the weaker 58-support initial enumeration and the exact five candidates;
- the five exact nonzero values of (f(1)/19) when all witnesses are (1);
- the stated Taylor gradients and low-degree coefficients;
- the finite-field gcd identities over (mathbb F_{19});
- all 75 one-parameter gcd checks over (mathbb F_{1009}).

The last loop is deliberately a restricted lemma, not a full witness search. For each support it tests all 15 nonempty subsets of the four indices below 19 by setting the selected witnesses to one common indeterminate (x) and all other witnesses to (1). Together with the separately checked all-(1) case, this rules out a solution in which all witnesses take at most two values ({1,x}). The fifth mask bit is unset because (r_{19}=1) is fixed by the derivative-witness normalization; exponent zero in the code means the witness value (1), not the root value (0).

This two-value lemma is used in the Taylor proof to force the additional distinct witness roots in the (A/B) and (C,d=0) cases. It should not be described as exhaustive over independent witness lifts.

## Newton-polygon correction in case C

The original wording said that the edge from ((3,1)) to ((19,0)) always accounts for exactly 16 roots of valuation (1/16). The count depends on (d):

- If (d
e0), the linear term (2U_{18}) in (H_2/19) has valuation (s). Thus the point ((2,1+s)) lies on the same lower edge when (s=1/16), and there are 17 shifted roots of valuation (1/16).
- If (d=0), the point ((2,v(H_2))) lies strictly above that edge (or (H_2=0)); there are 16 shifted roots of valuation (1/16), with at most one additional nonzero shifted root of greater valuation.

The proof's later split into (d
e0) and (d=0) is consistent with these two cases. The support proof has been edited to state the split explicitly.

## Remaining hostile-audit obligations

The exact arithmetic checks do not replace a proof of the valuation arguments. The most delicate remaining steps to formalize or independently expand are:

1. The Newton-polygon deductions in case C, including the precise multiplicity count in both (d)-cases.
2. The initial-form equation (e^{17}+12e+2d=0), its simple-root/Hensel implications, and the gcd exclusions used to identify coincident witnesses.
3. The valuation comparison in the (d=0) case after (t=2s=1/8), including the vanishing of every omitted Taylor term after division by (19U^3).
4. The reduction of the final two supports modulo 13 and the exact invocation of the earlier three-/four-support certificates.
5. A Lean formalization of the algebraic-number realization, valuation normalization, Hensel uniqueness, and finite certificates.

No full degree-20 proof or unrestricted Casas–Alvero proof is claimed. The five-support exclusion is a substantial intermediate result; the next degree-20 frontier is support size six.
