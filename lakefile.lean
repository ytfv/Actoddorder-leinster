import Lake
open Lake DSL

package «odd-order-leinster» where

require mathlib from git
  "https://github.com/leanprover-community/mathlib4" @ "master"

lean_lib Leinster
