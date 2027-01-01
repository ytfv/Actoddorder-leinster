# Borromean research notes

- **ConvexBorromean.pdf** — a proof of the convex branch of Howards' planar conjecture, for arbitrary prescribed compact convex bodies with nonempty interior, not all round disks. No scaling or smoothness assumption. Uses Howards' 2006 link-pattern classification.
- **BoundedScaleBorromean.pdf** — a bounded-relative-scale extension of Henriksson's 2026 rigid-motion obstruction, relying on his detour construction. The curve may depend on the bound.
- **ChordNesting.lean** — 13 component theorems, including the combined weighted cyclic nesting statement, scalar similarity bounds and strict first-order transfer. Compiled locally with Lean 4.19.0 and Mathlib v4.19.0 (commit c44e0c8ee63ca166450922a373c7409c5d26b00b). See `lean.log` for checked axioms; no sorry or custom axioms.
- The LaTeX sources are included. On a standard TeX Live setup, run pdflatex twice on each manuscript.

To replay the Lean file, use a Mathlib v4.19.0 checkout with its dependencies and caches installed, then run `lake env lean /absolute/path/to/ChordNesting.lean` from that checkout.

**Scope:** the analytic existence of common regular asymmetric chords, geometric endpoint limits, the cited topological identification, and the full detour construction are not formalized in Lean here. Unrestricted nonconvex planar and arbitrary independent scaling questions are not settled. No claim of established publication priority; Howards' unpublished manuscript was unavailable.

The PDFs have been losslessly re-encoded with ASCII85 stream filters for committing via a text-only GitHub API; their page count and extracted text were checked against the generated originals.
