import Witness
import Sine

namespace SmallPolygon

/-- This particular cyclic list passes the strict diameter and supporting-line
tests and has perimeter within the stated one-sided tolerance. -/
theorem witness_gap : Geometry vertices ∧
    256 * Real.sin (Real.pi / 256) - perimeter vertices <
    (3942892261996575 : ℝ) / 10^59 := by
  refine ⟨geometry, lt_of_le_of_lt (sub_le_sub upper_sine length_floor) ?_⟩
  norm_num [B, L, D]

end SmallPolygon
