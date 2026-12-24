import Lake
open Lake DSL

package «odd-order-leinster» where

require mathlib from git
  "https://github.com/leanprover-community/mathlib4" @ "v4.38.0-rc2"

lean_lib Leinster
