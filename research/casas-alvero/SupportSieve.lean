import Mathlib

/-! Exact finite certificate for the degree-20 coefficient-support sieve.
The proof of its applicability to Casas–Alvero is separate; this theorem
certifies the finite combinatorial calculation, not the whole conjecture. -/

set_option maxRecDepth 100000
set_option maxHeartbeats 0

namespace CasasAlvero

def supportIndices : List Nat := (List.range 18).map (fun i => i + 2)

def smallSupports : List (List Nat) :=
  [[]] ++ supportIndices.flatMap (fun i =>
    [[i]] ++ (supportIndices.filter (fun j => decide (i < j))).flatMap (fun j =>
      [[i,j]] ++ (supportIndices.filter (fun k => decide (j < k))).map
        (fun k => [i,j,k])))

def possibleUnits (n p : Nat) (s : List Nat) : List Nat :=
  s.foldl (fun acc j =>
    if (0 :: acc).any (fun i => (Nat.choose (n-i) (j-i)) % p != 0)
    then acc ++ [j] else acc) []

def admissible (n p : Nat) (s : List Nat) : Bool :=
  match possibleUnits n p s with
  | [] => false
  | [j] => Nat.choose n j % p == 1
  | _ => true

def filterPrime (n p : Nat) (ss : List (List Nat)) : List (List Nat) :=
  ss.filter (admissible n p)

def survivors : List (List Nat) :=
  filterPrime 20 17 (filterPrime 20 5 (filterPrime 20 2 (filterPrime 20 19 smallSupports)))

theorem degree20_small_support_sieve : survivors = [] := by
  decide +kernel

theorem intermediate_two_candidates :
    (filterPrime 20 5 (filterPrime 20 2 (filterPrime 20 19 smallSupports))) =
      [[4,10,19],[10,16,19]] := by
  decide +kernel

#print axioms degree20_small_support_sieve
#print axioms intermediate_two_candidates

end CasasAlvero
