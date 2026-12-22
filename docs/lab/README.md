# QME-Lab · 0.1.0

[Launch in a browser](https://eurobotics-association.github.io/QME-Exploration/lab/) · [Python source](qme.py) · [Physics specification](../../research/DESIGN.md) · [R08 source record](../../research/SOURCES.md#r08)

Robert Vergnes leads the project. OpenAI Codex (ChatGPT) assisted with development. The initial engine timestamp is 2026-12-21 23:57:07 UTC, equivalent to 22 December 2026 at 00:57:07 in Paris. The code is [MIT licensed](../../LICENSE.md).

[2,000-second results by release phase](../../research/PHASES.md)

## Make a comparison

**Play** replays the saved baseline from [reference.json](reference.json). **Run simulation** sends the current inputs to the Python engine on your computer. The browser downloads Pyodide 0.27.7, NumPy and SciPy from jsDelivr on the first calculation. It needs network access for these assets. A worker runs the computation separately from playback. Stop calculation discards the pending run. The graph and exports belong to the last completed run until a new one succeeds.

The summary compares the current and previous completed runs and lists changed settings. Keep the default inputs, save the events, then repeat with a 180° drive phase. Compare signed work at the first passage. Try the drive-off control. Even a nearly integer ratio in a short run gives insufficient evidence of capture. The nominal drive clock remains available as a reference when the torque is off.

## Run locally

Download [qme.py](qme.py) and [config.json](config.json) into the same folder, or use a configuration saved in the browser. The script includes the MIT notice. In a Python 3.11+ virtual environment run

~~~sh
python -m pip install numpy scipy
python qme.py config.json --out first
python qme.py config.json --out refined --refine
python qme.py config.json --out grid --seconds 120 --sweep
~~~

Each output directory must be new. A sweep makes eight subfolders at 45° intervals. For the native reference environment use Python 3.12.16, NumPy 2.3.5 and SciPy 1.17.0. Browser and native versions can differ. Compare observables with tolerances, especially for sensitive trajectories. The browser limits runs to 120 s, or 8 s under uniform forcing. Native runs allow 2,000 s. Start with short trials. Long uniform or low-amplitude runs can be expensive.

From the repository root, run the control tests and the long phase study with

~~~sh
python -m unittest discover -s tests -v
python analysis/phase_grid.py > grid-local.csv
~~~

Serve the site with `python -m http.server 8000 --bind 127.0.0.1 --directory docs` from the root and open <http://127.0.0.1:8000/lab/>. Workers and local fetches require an HTTP origin.

## Physical scope

The initial speed is zero. Positive angles point right from the downward vertical. Internal angles use radians. The input drive phase is in degrees and the sine drive angular frequency in rad/s. A drive of 314 rad/s is about 49.975 Hz. The squared natural angular frequency, viscous damping, drive frequency and even rectangular gate come from R08, Fig. 2 and eqs. (1)–(3). The 0.755 rad release, 5 rad/s² strength and phases are project choices. The model omits electrical back reaction and useful load. There is no voltage calibration or measured field map. R02's six angles are a different example.

SciPy DOP853 integrates angle, angular speed, signed drive work and positive viscous loss per unit inertia. The sharp gate uses directional events with continuous states at restart. In the field, cap steps at 1/20 of a drive period and 1/20 of a conservative transit estimate. Outside the field the drive vanishes exactly and the step cap is 0.1 s. Refinement halves caps and tightens both tolerances tenfold. Grazing events, rotations and switching close to a boundary require special care. The solver rejects detected rotations and near-zero edge speeds. Do not extrapolate to a rotating pendulum.

The implemented residual divides the absolute energy mismatch by initial energy plus absolute **net** drive work and accumulated loss. This denominator is no larger than the total-variation denominator proposed in the design, so the acceptance test is stricter. The maximum covers solver endpoints, events and display samples. The threshold is 10⁻⁶. Passing it cannot validate an apparatus or establish stability.

## Files and units

- **config.json** stores the complete versioned inputs. Refinement and coupling are explicit. Save this file alongside your outputs.
- **trace.csv** samples the dense solution at 40 Hz for whole seconds. Playback interpolates samples. This interval cannot resolve the high-frequency drive or every gate crossing. Use the event log for transit times.
- **events.csv** records turns including the initial release, centre crossings and active gate edges. Phase wraps to [0, 2π). Direction is the sign of velocity, or zero at a turning point. Exit rows include work since the matching entry. A final incomplete passage contributes to net work only.
- **summary.json** records software versions, tolerances, last complete positive-going return ratio, last turning angle, work, loss and balance. All energies and work are per inertia in s⁻². The graph uses the same convention. In the work and loss view, amber is signed work and mint is damping loss.

This release screens candidates. It does not measure recovery after perturbations or establish conversion efficiency.
