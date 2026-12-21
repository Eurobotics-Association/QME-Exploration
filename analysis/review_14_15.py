"""Targeted checks of R14/R15, not a QME apparatus simulation.

Source pages and scope: research/THEORY.md.
Run from the repository root:
    python analysis/review_14_15.py --output analysis/review_14_15.json
"""

import argparse
import json
import math
import platform
from pathlib import Path

import numpy as np
import scipy
from scipy.integrate import quad
from scipy.special import jnp_zeros, jv, jvp


def astronomy_table():
    # R14 PDF p. 6, Table I. Historical data as printed, not modern ephemerides.
    rows = [
        ("Mercury", 1, 0.39, 0.392),
        ("Venus", 3, 0.72, 0.723),
        ("Earth", 5, 1.00, 1.000),
        ("Mars", 9, 1.52, 1.530),
        ("Asteroids", 19, 2.78, 2.824),
        ("Jupiter", 37, 5.20, 5.132),
        ("Saturn", 71, 9.55, 9.474),
        ("Chiton (Collwell's object), as printed", 104, 13.71, 13.689),
        ("Uranus", 147, 19.18, 19.180),
        ("Neptune", 232, 30.03, 30.035),
        ("Pluto", 307, 39.67, 39.598),
    ]
    roots = jnp_zeros(8, 307)  # Positive roots of J'_8; the origin is excluded.
    residual = float(np.max(np.abs(jvp(8, roots))))
    assert residual < 1e-10, residual
    return {
        "source": "R14 PDF p. 6, Table I; eq. (11)",
        "order": 8,
        "earth_extremum_index": 5,
        "earth_root": float(roots[4]),
        "maximum_derivative_root_residual": residual,
        "asymptotic_spacing_AU": math.pi / float(roots[4]),
        "rows": [
            {
                "body": name,
                "extremum_index": i,
                "source_observed_AU": obs,
                "source_computed_AU": reported,
                "recomputed_AU": float(roots[i - 1] / roots[4]),
                "recomputed_minus_source_computed_AU":
                    float(roots[i - 1] / roots[4] - reported),
            }
            for name, i, obs, reported in rows
        ],
        "table_II_Oberon": {
            "source_distances": [3.919, 1.786],
            "source_normalized_observed": 2.104,
            "recomputed_normalized": 3.919 / 1.786,
        },
    }


def printed_stability():
    # Dimensionless counterexample to the stability conclusion from the
    # signs in R14 eq. (4). It is not a claim about a corrected force model.
    order = 8
    k = omega = drive = 1.0
    amplitude = float(jnp_zeros(order, 1)[0])
    phase = math.pi / (6 * order)
    z = k * amplitude
    j = float(jv(order, z))
    jp = float(jvp(order, z))
    jpp = float(jvp(order, z, 2))
    s, c = math.sin(order * phase), math.cos(order * phase)
    beta = drive * order * j * s / (k * omega * amplitude**2)

    def rhs(state):
        a, alpha = state
        return np.array([
            -beta * a
            + drive * order * jv(order, k * a)
            * np.sin(order * alpha) / (k * omega * a),
            -drive * jvp(order, k * a)
            * np.cos(order * alpha) / (omega * a),
        ])

    jacobian = np.array([
        [
            -beta + drive * order * s / (k * omega)
            * (k * jp / amplitude - j / amplitude**2),
            drive * order**2 * j * c / (k * omega * amplitude),
        ],
        [
            drive * c * (jp - k * amplitude * jpp)
            / (omega * amplitude**2),
            drive * order * jp * s / (omega * amplitude),
        ],
    ])
    state = np.array([amplitude, phase])
    step = 1e-5
    numerical = np.column_stack([
        (rhs(state + step * np.eye(2)[i])
         - rhs(state - step * np.eye(2)[i])) / (2 * step)
        for i in range(2)
    ])
    difference = float(np.max(np.abs(jacobian - numerical)))
    assert np.linalg.norm(rhs(state)) < 1e-12
    assert difference < 1e-7, difference
    assert np.linalg.det(jacobian) < 0
    return {
        "source": "R14 PDF pp. 4-5, signs of eq. (4) as printed",
        "interpretation": "A saddle in the printed averaged system.",
        "parameters": {
            "N": order, "k": k, "omega": omega, "omega0": omega,
            "drive_coefficient": drive, "beta": beta,
            "amplitude": amplitude, "phase": phase,
        },
        "fixed_point_residual": rhs(state).tolist(),
        "analytic_jacobian": jacobian.tolist(),
        "finite_difference_step": step,
        "jacobian_max_abs_difference": difference,
        "trace": float(np.trace(jacobian)),
        "determinant": float(np.linalg.det(jacobian)),
        "eigenvalues": sorted(np.linalg.eigvals(jacobian).tolist()),
    }


def action_and_work():
    # Arbitrary declared parameters for independent integration of identities.
    mass, amplitude, omega = 1.3, 0.7, 2.0
    phase, n, force, beta = 0.4, 3, 1.2, 0.05
    period = 2 * math.pi / omega
    qdot = lambda t: amplitude * omega * math.cos(omega * t + phase)
    area_numerical = quad(lambda t: mass * qdot(t)**2, 0, period)[0]
    area_formula = math.pi * mass * amplitude**2 * omega
    energy = 0.5 * mass * omega**2 * amplitude**2
    # Work uses physical force and damping 2*m*beta, restoring mass explicitly.
    input_numerical = quad(
        lambda t: force * math.sin(omega * t + n * phase) * qdot(t),
        0, period,
    )[0]
    input_formula = (0.5 * force * amplitude * omega * period
                     * math.sin((n - 1) * phase))
    loss_numerical = quad(
        lambda t: 2 * mass * beta * qdot(t)**2, 0, period
    )[0]
    loss_formula = mass * beta * amplitude**2 * omega**2 * period
    for numerical, analytic in [
        (area_numerical, area_formula),
        (input_numerical, input_formula),
        (loss_numerical, loss_formula),
        (energy, omega * area_formula / (2 * math.pi)),
    ]:
        assert math.isclose(numerical, analytic, rel_tol=1e-12, abs_tol=1e-12)
    return {
        "source": "R15 PDF pp. 3-6; harmonic identities checked independently",
        "parameters": {
            "mass_kg": mass, "amplitude_m": amplitude, "omega_rad_per_s": omega,
            "phase_rad": phase, "n": n, "resonant_force_N": force,
            "beta_per_s": beta,
        },
        "note": "A check of integrals; parameters need not define a stationary orbit.",
        "phase_area": {"quadrature": area_numerical, "formula": area_formula},
        "harmonic_energy_J": energy,
        "omega_times_area_divided_by_2pi_J": omega * area_formula / (2 * math.pi),
        "input_work_J": {"quadrature": input_numerical, "formula": input_formula},
        "damping_work_J": {"quadrature": loss_numerical, "formula": loss_formula},
        "energy_ratio_if_amplitude_doubles": 4,
        "hydrogen_source_values": {
            "energy_magnitude_J": 2.18e-18,
            "period_s": 1.5e-16,
            "source_printed_action_J_s": 6.4935e-34,
            "source_displayed_h_J_s": 6.626e-34,
            "recomputed_action_J_s": 2 * 2.18e-18 * 1.5e-16,
            "source_action_relative_error_percent":
                100 * abs(6.4935 - 6.626) / 6.626,
            "recomputed_action_relative_error_percent":
                100 * abs(6.54 - 6.626) / 6.626,
        },
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path)
    args = parser.parse_args()
    result = {
        "scope": "Targeted consistency checks, not experimental validation.",
        "software": {
            "python": platform.python_version(),
            "scipy": scipy.__version__, "numpy": np.__version__,
        },
        "R14_table_I": astronomy_table(),
        "R14_printed_stability": printed_stability(),
        "R15_action_and_work": action_and_work(),
    }
    output = json.dumps(result, indent=2, allow_nan=False) + "\n"
    if args.output:
        args.output.write_text(output, encoding="utf-8")
        print(f"Checks completed; wrote {args.output}")
    else:
        print(output, end="")


if __name__ == "__main__":
    main()
