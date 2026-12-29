import Lake
open Lake DSL

package odd_order_leinster where

require mathlib from git
  "https://github.com/leanprover-community/mathlib4" @ "v4.38.0-rc2"

lean_lib Leinster where
  roots := #[`Leinster]

/- Dedicated, isolated library for the Casas–Alvero formalisation. -/
lean_lib CasasAlvero where
  roots := #[`Leinster.CasasAlvero.Basic,
             `Leinster.CasasAlvero.SupportReduction,
             `Leinster.CasasAlvero.TwoWitness]

/- Separate formalisation track; intentionally not imported by Leinster.lean. -/
lean_lib Ultracategories where
  roots := #[`Ultracategories]

/- Separate finite-group centralizer classification project. -/
lean_lib OrderThreeCentralizers where
  roots := #[`OrderThreeCentralizers]
