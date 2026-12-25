# Discrete conformal subdivision

This is an independent Lean formalisation track for the metric subdivision
construction discussed in connection with Ulrich Bauer's Problem 6 in the
2015 Oberwolfach report.

## Current scope

The module `DiscreteConformal.LocalSubdivision` formalises:

- nondegenerate triangle side-length data;
- the proposed three spoke lengths
  `2bc/(a+b+c)`, `2ca/(a+b+c)`, and `2ab/(a+b+c)`;
- positivity and the triangle inequalities for the three corner triangles;
- the common-factor identity `spokeA = t/a` and its cyclic versions;
- the algebraic vertex-scaling identities that explain why the spokes
  preserve discrete conformal equivalence when old edges are retained.

## Deliberate limitations

This is a first formalisation layer, not yet a formal proof of the complete
surface-level subdivision theorem. In particular, it does not yet define
finite triangulated surfaces, a subdivision operation, or discrete
conformal equivalence globally. It also does not formalise the isometric
pair-dependent construction or the obstruction theorems.

No claim of mathematical novelty is encoded by this Lean development.
