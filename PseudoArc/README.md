# Pseudo-arc / sawtooth formalisation track

This is a separate Lean library inside the repository. It does not import
or modify the Leinster formalisation.

## Current status

- [x] Formalise the finite counting argument in the closed-periodic case:
      pairwise relative translates of walkers in a subgroup of order at most
      two imply that a set containing at least half the group has at most two
      elements.
- [x] Formalise the finite-subset/equal-cardinality step.
- [x] Isolate a quantitative tree-axis overlap argument conditional on the
      path-neighbourhood and inclusion estimates; see AxisArgument.md.
- [ ] Formalise the actual lifted tree action and prove every nonidentity
      deck transformation fixes no vertex.
- [ ] Prove the finite-tree centre stabilizer has order at most two for the
      relevant action.
- [ ] Prove the low-central-letter separation lemma yielding the half-sized
      walker set.
- [ ] Derive the ordered-axis-time comparison needed to exclude orientation
      reversal.
- [ ] Verify the within-period 2P neighbourhood bound from the exact
      parameterisation.
- [ ] Assemble the periodic-word theorem only after all preceding items
      have machine-checked proofs.

No sorry, axiom, or unproved geometric assertion is used in the current
Lean file. The closed-case theorem is explicitly conditional on the
relative-stabilizer and half-cardinality hypotheses; it is not yet the
sawtooth theorem. The axis note is a paper-level conditional derivation, not
a Lean proof of the missing geometric inputs.

Build with:

    lake build PseudoArc
