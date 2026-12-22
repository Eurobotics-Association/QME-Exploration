"""Run from the repository root with python -m unittest discover -s tests."""
import json
import math
import sys
import unittest
from pathlib import Path

from scipy.special import ellipk

sys.path.insert(0, str(Path(__file__).resolve().parents[1]/"docs"/"lab"))
from qme import BASE, simulate, validate


class TestLab(unittest.TestCase):
    def test_free(self):
        r = simulate(dict(BASE, coupling="off", damping_s=0))
        peaks = [e for e in r["events"] if e[0] == "turn"]
        exact = 4*ellipk(math.sin(0.755/2)**2)/math.sqrt(10)
        self.assertAlmostEqual(peaks[2][1], exact, places=8)
        self.assertLess(r["summary"]["max_relative_residual"], 1e-8)

    def test_ringdown(self):
        a, b = 0.001, 0.03
        r = simulate(dict(BASE, initial_rad=a, coupling="off", damping_s=2*b))
        w = math.sqrt(10-b*b)
        prev = math.inf
        for t, theta, v, energy, work, loss in r["trace"]:
            exact = a*math.exp(-b*t)*(math.cos(w*t)+b/w*math.sin(w*t))
            self.assertLess(abs(theta-exact), 2e-9)
            self.assertLessEqual(energy, prev+1e-13)
            prev = energy

    def test_uniform_linear_limit(self):
        a, f, w, d = .001, .01, math.sqrt(10), 30
        r = simulate(dict(BASE, initial_rad=a, coupling="uniform", strength_rad_s2=f,
                          damping_s=0, drive_rad_s=d))
        for t, theta, *_ in r["trace"]:
            exact = a*math.cos(w*t)+f/(10-d*d)*(math.sin(d*t)-d/w*math.sin(w*t))
            self.assertLess(abs(theta-exact), 3e-9)

    def test_gate_and_refinement(self):
        r, s = simulate(BASE), simulate(dict(BASE, refined=True))
        self.assertTrue(r["summary"]["balance_pass"])
        self.assertEqual(r["summary"]["completed_passages"], 8)
        self.assertEqual([e[0] for e in r["events"][:5]], ["turn","entry","centre","exit","turn"])
        for x,y in zip(r["events"],s["events"],strict=True):
            self.assertEqual(x[0],y[0])
            self.assertLess(abs(x[1]-y[1]), 1e-7)
            self.assertLess(abs(x[5]-y[5]), 1e-6)
        self.assertAlmostEqual(sum(e[9] for e in r["events"] if e[0]=="exit"),
                               r["summary"]["work_per_I"], places=10)
        json.dumps(r, allow_nan=False)

    def test_invalid_inputs(self):
        for c in [dict(hz=50),dict(phase_deg=float("nan")),dict(duration_s=-1),
                  dict(initial_rad=0.01),dict(refined=1)]:
            with self.assertRaises(ValueError):
                validate(dict(BASE, **c))

    def test_published_replay(self):
        lab = Path(__file__).resolve().parents[1]/"docs"/"lab"
        example = json.loads((lab/"reference.json").read_text())
        self.assertEqual(example["config"], json.loads((lab/"config.json").read_text()))
        self.assertEqual(example["config"], BASE)
        r = simulate(BASE)
        for key in ["last_turn_deg","last_ratio","work_per_I","loss_per_I"]:
            self.assertAlmostEqual(r["summary"][key], example["summary"][key], places=6)
        self.assertEqual(len(r["trace"]),len(example["trace"]))

    def test_phase_changes_work_sign(self):
        cases = [simulate(dict(BASE, duration_s=1, phase_deg=p)) for p in (0,180)]
        work = [next(e[9] for e in r["events"] if e[0]=="exit") for r in cases]
        self.assertGreater(work[0],0)
        self.assertLess(work[1],0)
