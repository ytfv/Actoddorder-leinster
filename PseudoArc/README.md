# Pseudo-arc / sawtooth formalisation track

This is a separate Lean library inside the repository. It does not import
or modify the Leinster formalisation.

## Current status

- [x] Formalise the finite counting argument in the closed-periodic case.
- [x] Formalise the finite-subset/equal-cardinality step.
- [x] Formalise the discrete no-crossing principle for a unit-step walker
      avoiding a separating letter.
- [x] Formalise the finite pigeonhole step selecting a side containing at
      least half of all walkers.
- [x] Formalise the finite-group implication that pairwise relative
      stabilizers in H and a half-sized set force H.index ≤ 2.
- [x] Formalise the group-theoretic A₅ contradiction: A₅ is simple of order
      60 and has no cyclic subgroup of index at most two.
- [x] Isolate the quantitative tree-axis overlap and commutator argument;
      see AxisArgument.md.
- [ ] Verify the actual low central letter is a separator in the common
      ordered track and that the height inequality applies to every walker
      throughout I'.
- [ ] Prove the actual lifted deck action has trivial vertex stabilizers.
- [ ] Verify the high-central-height case traps the lifted path in at most
      two vertices.
- [ ] Verify the 2P neighbourhood bound and the first-crossing time bounds
      from the exact parameterisation.
- [ ] Connect the geometric axis stabilizer to the cyclic subgroup H≤A₅.
- [ ] Assemble the periodic-word theorem only after all preceding geometric
      inputs have machine-checked proofs.

The Lean results contain no sorry or added axioms. The current formalised
A₅ endpoint is conditional on the geometric hypotheses that produce H and
the half-sized walker set; it is not yet a formal proof of the
sawtooth/pseudo-arc theorem.

Build with:

    lake build PseudoArc
