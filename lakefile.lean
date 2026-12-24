import Lake
open Lake DSL

package odd_order_leinster where

require mathlib from git
  "https://github.com/leanprover-community/mathlib4" @ "v4.38.0-rc2"

/-
The supported library entry point is Leinster.lean.  A few exploratory
files under Leinster/ are intentionally not imported by that entry point;
do not make every scratch module an implicit build root.
-/
lean_lib Leinster where
  roots := #[`Leinster]
