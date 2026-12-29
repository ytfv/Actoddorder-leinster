import Mathlib

/-!
# Casas–Alvero: Lean formalisation entry point

This module records the characteristic-zero root formulation using Hasse
 derivatives. It states the target as a proposition and does not postulate
 it as an axiom or use an unproved placeholder.
-/

namespace CasasAlvero

open Polynomial

/-- The root version of the Casas–Alvero hypothesis, using Hasse derivatives. -/
def HasCasasAlveroRootProperty {K : Type*} [Field K] (P : Polynomial K) : Prop :=
  ∀ i ∈ Finset.range P.natDegree,
    ∃ z : K, P.IsRoot z ∧ (P.hasseDeriv i).IsRoot z

/-- The expected conclusion: the polynomial is a power of a linear factor. -/
def IsPowerOfLinear {K : Type*} [Field K] (P : Polynomial K) : Prop :=
  ∃ a : K, P = (X - C a) ^ P.natDegree

/-- The monic characteristic-zero Casas–Alvero statement in a fixed field. -/
def ConjectureInField (K : Type*) [Field K] [CharZero K] : Prop :=
  ∀ P : Polynomial K, P.Monic →
    HasCasasAlveroRootProperty P → IsPowerOfLinear P

/--
The unrestricted Casas–Alvero conjecture, formalised as a proposition.
This is intentionally not an axiom: proving this definition is the research
 goal of this project.
-/
def Conjecture : Prop :=
  ∀ (K : Type*) [Field K] [CharZero K], ConjectureInField K

end CasasAlvero
