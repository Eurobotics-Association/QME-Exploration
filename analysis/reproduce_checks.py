#!/usr/bin/env python3
"""Reproduce the limited mathematical checks in the QME synthesis.

Python standard library only. This calculates free-pendulum timing candidates
and an algebraic response ratio; it is not a simulation or an experimental
replication of a driven argumental pendulum. Run from any directory:

    python analysis/reproduce_checks.py > analysis/checks.json

R02: Table 2, article page 11 (printed page 60).
R07: equations (24)-(26), PDF pages 4-5 (printed pages 645-646).
"""

import json
import math


def period_ratio(amplitude_rad):
    """T(A)/T(0) = 1/AGM(1, cos(A/2)), for 0 <= A < pi."""
    if not 0 <= amplitude_rad < math.pi:
        raise ValueError("The libration amplitude must satisfy 0 <= A < pi.")
    arithmetic, geometric = 1.0, math.cos(amplitude_rad / 2)
    for _ in range(100):
        arithmetic, geometric = (
            (arithmetic + geometric) / 2,
            math.sqrt(arithmetic * geometric),
        )
        if abs(arithmetic - geometric) <= 1e-15 * arithmetic:
            return 1 / arithmetic
    raise ArithmeticError("AGM did not converge.")


def timing_candidate(drive_hz, small_amplitude_hz, integer_ratio):
    """Solve drive_hz * T(A) = integer_ratio by bisection."""
    target = integer_ratio * small_amplitude_hz / drive_hz
    if target < 1:
        raise ValueError("A free simple pendulum cannot have T(A)/T(0) < 1.")
    low, high = 0.0, math.pi - 1e-12
    for _ in range(80):
        middle = (low + high) / 2
        if period_ratio(middle) < target:
            low = middle
        else:
            high = middle
    return (low + high) / 2


def calculate():
    drive_hz, natural_hz = 50.0, 0.5
    integers = [101, 103, 105, 107, 109, 111]
    # Transcribed reported values, not new experimental measurements.
    observed_deg = [30.0, 43.2, 53.2, 59.9, 68.0, 74.2]
    source_calculated_deg = [22.8, 39.1, 50.0, 58.6, 65.9, 72.1]
    rows = []
    for integer, observed, source_calculated in zip(
        integers, observed_deg, source_calculated_deg
    ):
        amplitude = timing_candidate(drive_hz, natural_hz, integer)
        exact_deg = math.degrees(amplitude)
        rows.append({
            "integer_frequency_ratio": integer,
            "source_reported_observed_deg": observed,
            "source_reported_calculated_deg": source_calculated,
            "exact_free_pendulum_timing_candidate_deg": round(exact_deg, 6),
            "reported_observed_minus_timing_candidate_deg": round(observed - exact_deg, 6),
            "timing_equation_residual_cycles": round(
                drive_hz / natural_hz * period_ratio(amplitude) - integer, 12
            ),
        })
    return {
        "scope": "Mathematical checks only; no forced-system stability or efficiency validation.",
        "pendulum_timing_check": {
            "source": "R02, Table 2, article page 11; see research/SOURCES.md.",
            "assumptions": [
                "Ideal simple pendulum, sinusoidal gravitational restoring torque.",
                "Fixed drive frequency 50 Hz and small-amplitude natural frequency 0.5 Hz.",
                "Frequency-ratio integers copied from the source; no parameters fitted.",
                "Forcing, spatial field profile, damping, and load omitted from period calculation.",
                "Candidate timing conditions do not prove existence, capture, or stability.",
            ],
            "drive_hz": drive_hz,
            "small_amplitude_natural_hz": natural_hz,
            "rows": rows,
        },
        "response_enhancement_check": {
            "source": "R07, equations (24)-(26), PDF pages 4-5.",
            "formula": "E/epsilon = W/w = (4/pi^2)*(omega_slow/beta)^2 = (16/pi^2)*Q^2",
            "quality_factor_convention": "Q = omega_slow/(2*beta), damping term 2*beta*x_dot",
            "illustrative_Q": 100.0,
            "illustrative_response_ratio": round(16 * 100.0**2 / math.pi**2, 6),
            "interpretation": "Enhancement over the paper's off-resonance reference response, not output/input efficiency.",
        },
    }


if __name__ == "__main__":
    print(json.dumps(calculate(), indent=2, ensure_ascii=False))
