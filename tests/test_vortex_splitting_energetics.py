"""Tests for quantized vortex topological winding conservation and splitting energetics."""

from __future__ import annotations

import math
import pytest


def vortex_kinetic_energy_prefactor(windings: list[int], r_outer: float = 100.0, xi_core: float = 1.0) -> float:
    """Leading-order 2D GPE kinetic energy prefactor `pi * ln(R / xi) * sum(q_i^2)`."""
    if r_outer <= xi_core or xi_core <= 0.0:
        raise ValueError("Require 0 < xi_core < r_outer")
    log_factor = math.pi * math.log(r_outer / xi_core)
    return log_factor * float(sum(q * q for q in windings))


def test_doubly_quantized_splitting_lowers_energy_preserving_winding() -> None:
    merged = [2]
    split = [1, 1]
    assert sum(merged) == sum(split) == 2
    e_merged = vortex_kinetic_energy_prefactor(merged)
    e_split = vortex_kinetic_energy_prefactor(split)
    assert math.isclose(e_merged / e_split, 2.0, rel_tol=1e-12)
    assert e_split < e_merged


def test_dipole_zero_winding_and_invalid_core_negative_control() -> None:
    assert sum([3, -3]) == 0
    with pytest.raises(ValueError):
        vortex_kinetic_energy_prefactor([1], r_outer=1.0, xi_core=2.0)
