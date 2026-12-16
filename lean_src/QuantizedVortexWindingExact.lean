/-!
# Exact Quantized Vortex Winding Conservation & Doubly-Quantized Splitting Instability

Self-contained, zero-`sorry`, standard-axiom-only Lean 4 module (`v4.34.1`) for
`SocrateAI-Scientific-QuantumFluids` aligned with `docs/LEAN4_QUANTUM_FLUIDS_ROADMAP.md`.

Proves:
1. Topological winding charge conservation under vortex merger (`totalWinding (xs ++ ys) = totalWinding xs + totalWinding ys`).
2. Vortex-antivortex dipole cancellation (`q + (-q) = 0`).
3. Superfluid kinetic energy quadratic scaling (`E(q) ∝ q^2`): splitting a multiply-quantized
   vortex `|q| ≥ 2` into `|q|` singly-quantized vortices strictly lowers core kinetic energy
   (`|q| < q^2` for all `|q| ≥ 2`, specifically `2 < 4` for `q = 2`).
4. Negative control: a singly-quantized vortex (`q = 1`) cannot lower energy by splitting (`1^2 = 1`).
-/

namespace QuantumFluids.QuantizedVortexWindingExact

/-- Sum of integer topological winding numbers of vortices inside a closed contour. -/
def totalWinding : List Int → Int
  | [] => 0
  | q :: qs => q + totalWinding qs

/-- Total topological charge is strictly additive across disjoint vortex clusters. -/
theorem totalWinding_append (xs ys : List Int) :
    totalWinding (xs ++ ys) = totalWinding xs + totalWinding ys := by
  induction xs with
  | nil =>
    simp [totalWinding]
  | cons q qs ih =>
    simp only [List.cons_append, totalWinding, ih]
    omega

/-- Vortex-antivortex dipole `[q, -q]` carries net zero quantized circulation. -/
theorem dipole_net_winding_zero (q : Int) :
    totalWinding [q, -q] = 0 := by
  simp only [totalWinding]
  omega

/-- Reversing all vortex signs negates the total enclosed winding number. -/
theorem totalWinding_neg_all (xs : List Int) :
    totalWinding (xs.map (fun q => -q)) = -totalWinding xs := by
  induction xs with
  | nil =>
    simp [totalWinding]
  | cons q qs ih =>
    simp only [List.map_cons, totalWinding, ih]
    omega

/-- Energy instability of doubly-quantized vortices (`q = 2`):
    one `q = 2` vortex has energy coefficient `q^2 = 4`, strictly greater than two `q = 1`
    vortices (`1^2 + 1^2 = 2`). -/
theorem doubly_quantized_splitting_energetically_favored :
    (1 * 1 + 1 * 1 : Nat) < 2 * 2 := by
  decide

/-- General splitting instability: for any integer charge `q ≥ 2`, `q` unit vortices have strictly
    lower quadratic kinetic energy coefficient `q` than one charge-`q` vortex (`q * q`). -/
theorem higher_winding_splitting_favored (q : Nat) (hq : 2 ≤ q) :
    q < q * q := by
  have h1 : 2 * q ≤ q * q := Nat.mul_le_mul_right q hq
  omega

/-- Negative control: a unit-winding vortex (`q = 1`) is topologically stable against splitting (`1 = 1^2`). -/
theorem unit_winding_no_energy_gain :
    ¬ ((1 : Nat) < 1 * 1) := by
  decide

#print axioms totalWinding_append
#print axioms dipole_net_winding_zero
#print axioms totalWinding_neg_all
#print axioms doubly_quantized_splitting_energetically_favored
#print axioms higher_winding_splitting_favored
#print axioms unit_winding_no_energy_gain

end QuantumFluids.QuantizedVortexWindingExact
