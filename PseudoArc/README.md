# Pseudo-arc / sawtooth formalisation track

This is a separate Lean library inside the repository. It does not import
or modify the Leinster formalisation.

## Formalised components

- Finite counting: pairwise relative elements in a subgroup H, together
  with a half-sized walker set, force H.index ≤ 2.
- Discrete separation: a unit-step walker cannot cross a forbidden letter;
  two forbidden boundary letters trap a walker between them.
- Low-height margin: the stated 9ε/8ε inequalities rule out occupation of
  the selected low central letter.
- A₅ group theory: A₅ is simple of order 60 and has no cyclic subgroup of
  index at most two.
- Virtually cyclic stabilizer endpoint: even if the full line stabilizer
  contains reflections, its translation subgroup is cyclic of index at
  most two; the full stabilizer image in A₅ cannot have index at most two.
- Quantitative tree-axis overlap and commutator reduction; see
  AxisArgument.md.

## Remaining geometric obligations

- [ ] Verify from the actual sawtooth definitions that the selected low
      central letter is a separator in the common ordered track, and that
      the height inequality excludes it for every walker throughout I'.
- [ ] Prove the high-central-height trapping statement: preventing crossing
      the one/two central letters forces the lifted path h(I') into a
      finite subtree with at most two vertices.
- [ ] Prove the lifted deck action has trivial vertex stabilizers.
- [ ] Verify the within-period path-length estimate and the period-block
      axis-segment concatenation directly from the parameterisation.
- [ ] Verify the letter inclusion (★) and its endpoint estimates from the
      definitions of N(x) and the walkers.
- [ ] Connect the geometric full-axis stabilizer and its orientation kernel
      to the subgroups D and C in the formal A₅ endpoint theorem.

The original orientation-preservation estimate is no longer needed for the
A₅ contradiction: the full axis stabilizer is enough. The stronger general
claim that every group in the periodic case has a cyclic subgroup of index
at most two would still require that orientation argument.

No sorry or added axioms are used in the Lean files. The formal A₅
endpoint remains conditional on the geometric inputs listed above; the
full sawtooth theorem has not yet been assembled.

Build with:

    lake build PseudoArc
