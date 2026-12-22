"""QME-Lab | Eurobotics Association
Project lead: Robert Vergnes • AI development assistant: OpenAI Codex (ChatGPT)
Reference model: Vainshtein & Ya. B. Duboshinskii, 1978, equations 1–3, Fig. 2.
Run: python qme.py --out run1     Requires Python 3.11+, NumPy and SciPy.
"""
VERSION = "0.1.0"
RELEASE_UTC = "2026-12-21T23:57:07Z"  # initial engine timestamp

import csv
import json
import math
import platform
from pathlib import Path

import numpy as np
import scipy
from scipy.integrate import solve_ivp

BASE = dict(version=VERSION, coupling="gate", initial_rad=0.755, omega_sq_s2=10.0,
            damping_s=0.01, drive_rad_s=314.0, strength_rad_s2=5.0,
            half_width_rad=0.012, phase_deg=0, duration_s=8, refined=False)
LIMITS = dict(initial_rad=(0.001, 1.5), omega_sq_s2=(5, 20), damping_s=(0, 0.1),
              drive_rad_s=(20, 630), strength_rad_s2=(0, 10),
              half_width_rad=(0.003, 0.06), phase_deg=(0, 360), duration_s=(1, 2000))
TRACE = ["t_s", "angle_rad", "speed_rad_s", "energy_per_I", "work_per_I", "loss_per_I"]
EVENT = ["kind", *TRACE, "phase_rad", "direction", "pass_work_per_I", "relative_residual"]


def validate(cfg):
    if not isinstance(cfg, dict) or set(cfg) != set(BASE) or cfg["version"] != VERSION:
        raise ValueError("Expected a complete QME-Lab " + VERSION + " configuration")
    if cfg["coupling"] not in ("gate", "off", "uniform") or type(cfg["refined"]) is not bool:
        raise ValueError("Invalid coupling or refinement")
    for key, (lo, hi) in LIMITS.items():
        x = cfg[key]
        if type(x) not in (int, float) or not lo <= x <= hi:
            raise ValueError(f"{key} must be between {lo} and {hi}")
    if cfg["coupling"] == "gate" and cfg["initial_rad"] <= cfg["half_width_rad"]:
        raise ValueError("Release the pendulum outside the field region")


def boundary(index, value, direction=0, terminal=False):
    def event(t, y):
        return y[index] - value
    event.direction, event.terminal = direction, terminal
    return event


def simulate(cfg, progress=None):
    """Integrate one release from rest. The branch number is never prescribed."""
    validate(cfg)
    g, damping = cfg["omega_sq_s2"], cfg["damping_s"]
    omega, width = cfg["drive_rad_s"], cfg["half_width_rad"]
    strength = 0 if cfg["coupling"] == "off" else cfg["strength_rad_s2"]
    gate = cfg["coupling"] == "gate" and strength > 0
    phase, end = math.radians(cfg["phase_deg"]), cfg["duration_s"]
    refinement = 2 if cfg["refined"] else 1
    rtol = 1e-10 if cfg["refined"] else 1e-9
    y = np.array([cfg["initial_rad"], 0., 0., 0.])
    t, region = 0., 1  # -1 left, 0 inside, +1 right
    times = np.linspace(0, end, int(math.ceil(end * 40)) + 1)
    samples = np.empty((len(times), 4))
    cursor, events, entered = 0, [], None
    e0 = 2*g*math.sin(y[0]/2)**2
    worst, last_update = 0., 0.

    def measure(state):
        nonlocal worst
        a, v, w, loss = state
        e = v*v/2 + 2*g*np.sin(a/2)**2
        residual = np.abs(e - e0 - w + loss) / (e0 + np.abs(w) + loss)
        worst = max(worst, float(np.max(residual)))
        return e, residual

    while t < end:
        active = strength if not gate or region == 0 else 0.

        def rhs(time, state):
            a, v, _, _ = state
            torque = active * math.sin(omega*time + phase)
            return v, torque - damping*v - g*math.sin(a), torque*v, damping*v*v

        stops = [boundary(0, 0), boundary(1, 0)]
        if gate:
            if region:
                stops.append(boundary(0, region*width, -region, True))
            else:
                stops.extend([boundary(0, width, 1, True), boundary(0, -width, -1, True)])
        # Outside a sharp gate the exact drive is zero. Only gravity and damping
        # remain. Inside, resolve the drive and a conservative crossing time.
        cap = 0.1
        if active:
            cap = math.tau / omega / 20
            if gate:
                speed_bound = math.sqrt(y[1]**2 + 4*width*(strength+g))
                cap = min(cap, 2*width/speed_bound/20)
        sol = solve_ivp(rhs, (t, end), y, method="DOP853", events=stops, dense_output=True,
                        rtol=rtol, atol=rtol/100, max_step=cap/refinement)
        if not sol.success or sol.t[-1] <= t:
            raise RuntimeError("Integration stalled at a field edge or failed")
        if np.max(np.abs(sol.y[0])) >= math.pi:
            raise ValueError("Rotation outside this libration model. Reduce the drive.")
        measure(sol.y)
        t, y = float(sol.t[-1]), sol.y[:, -1]
        cut = int(np.searchsorted(times, t, side="right"))
        if cut > cursor:
            samples[cursor:cut] = sol.sol(times[cursor:cut]).T
            cursor = cut
        hits = sorted((float(te), i, ye) for i in range(len(stops))
                      for te, ye in zip(sol.t_events[i], sol.y_events[i]))
        for te, i, state in hits:
            a, v, work, loss = map(float, state)
            energy, error = measure(state)
            passage = None
            if i == 0:
                kind = "centre"
            elif i == 1:
                kind = "turn"
            elif abs(v) < 1e-8:
                raise RuntimeError("Grazing contact. Refine or change the release.")
            elif region:
                kind, entered, region = "entry", work, 0
            else:
                kind, passage, region = "exit", work - entered, (1 if a > 0 else -1)
            events.append([kind, te, a, v, float(energy), work, loss,
                           (omega*te + phase) % math.tau, 0 if i == 1 else (1 if v > 0 else -1),
                           passage, float(error)])
        if progress and t-last_update >= end/20:
            progress(int(t/end*100))
            last_update = t
    if cursor != len(times):
        raise RuntimeError("Incomplete output")
    energies, _ = measure(samples.T)
    trace = np.column_stack((times, samples[:, :2], energies, samples[:, 2:]))
    positive = [e[1] for e in events if e[0] == "centre" and e[8] == 1]
    turns = [abs(e[2]) for e in events if e[0] == "turn"]
    summary = dict(version=VERSION, engine_timestamp=RELEASE_UTC, python=platform.python_version(),
                   scipy=scipy.__version__, numpy=np.__version__, method="DOP853",
                   rtol=rtol, atol=rtol/100, max_relative_residual=worst,
                   balance_pass=worst < 1e-6, energy_unit="per inertia, s^-2",
                   last_turn_deg=math.degrees(turns[-1]) if turns else None,
                   last_ratio=(positive[-1]-positive[-2])*omega/math.tau if len(positive)>1 else None,
                   work_per_I=float(y[2]), loss_per_I=float(y[3]),
                   completed_passages=sum(e[0]=="exit" for e in events))
    return dict(config=cfg, summary=summary, trace=trace.tolist(), events=events,
                trace_fields=TRACE, event_fields=EVENT)


def save(result, path):
    path.mkdir(parents=True, exist_ok=False)
    for name in ("config", "summary"):
        (path / (name+".json")).write_text(json.dumps(result[name], indent=2)+"\n", encoding="utf-8")
    for name, fields in [("trace", TRACE), ("events", EVENT)]:
        with (path / (name+".csv")).open("w", newline="", encoding="utf-8") as file:
            csv.writer(file).writerows([fields, *result[name]])


def main():
    import argparse
    parser = argparse.ArgumentParser(description="QME-Lab v"+VERSION)
    parser.add_argument("config", nargs="?", type=Path)
    parser.add_argument("--out", type=Path, default=Path("qme-run"))
    parser.add_argument("--seconds", type=float)
    parser.add_argument("--refine", action="store_true")
    parser.add_argument("--sweep", action="store_true", help="eight phases spaced by 45 degrees")
    args = parser.parse_args()
    cfg = json.loads(args.config.read_text(encoding="utf-8")) if args.config else BASE.copy()
    validate(cfg)
    if args.seconds is not None:
        cfg["duration_s"] = args.seconds
    if args.refine:
        cfg["refined"] = True
    for phase in range(0,360,45) if args.sweep else [cfg["phase_deg"]]:
        case = dict(cfg, phase_deg=phase)
        path = args.out / f"phase-{phase:03}" if args.sweep else args.out
        result = simulate(case)
        save(result, path)
        print(path, json.dumps(result["summary"]), flush=True)


if __name__ == "__main__":
    main()

# MIT License
#
# Copyright (c) 2026 Eurobotics Association and QME contributors
#
# Permission is hereby granted, free of charge, to any person obtaining a copy
# of this software and associated documentation files (the "Software"), to deal
# in the Software without restriction, including without limitation the rights
# to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
# copies of the Software, and to permit persons to whom the Software is
# furnished to do so, subject to the following conditions:
#
# The above copyright notice and this permission notice shall be included in all
# copies or substantial portions of the Software.
#
# THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
# IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
# FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
# AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
# LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
# OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
# SOFTWARE.
