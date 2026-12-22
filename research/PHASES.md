# Which releases keep the large swing?

[QME-Lab](https://eurobotics-association.github.io/QME-Exploration/lab/) · [All 32 checks](../analysis/screen.csv) · [Study script](../analysis/phase_grid.py) · [Mechanical model](DESIGN.md)

**Numerical experiment 01 · 22 December 2026.** The initial angle, field and losses are fixed. Only the phase of the drive at release changes. The model comes from [Vainshtein and Yakov Doubochinski, R08, equations (1)–(3) and Figure 2](SOURCES.md#r08). The phase grid, drive strength and release are project choices. The table reports simulations, with no fitting to the six historical amplitudes in R02.

## What changes with phase?

At 0° the field adds mechanical energy on the first passage. At 180° it takes energy away. The sign of a single crossing cannot decide the final outcome. Compare 135° and 270° in the table.

The first-pass column is the signed work divided by inertia in s⁻². The next columns give the mean absolute turning angle in the final 200 s of each 2,000 s run. Phase span is the refined run’s peak-to-peak drift in drive cycles relative to its nearest integer ratio. Screens are standard / refined.

| Release phase | First-pass work / I | Standard mean | Refined mean | Phase span | Screen |
|---:|---:|---:|---:|---:|---|
| 0° | +0.07426 | 43.54859° | 43.54859° | 3.58e-05 | candidate / candidate |
| 45° | +0.04820 | 43.54859° | 43.54859° | 1.435e-05 | candidate / candidate |
| 90° | -0.00636 | 43.54859° | 43.54859° | 2.484e-05 | candidate / candidate |
| 135° | -0.05677 | 43.54859° | 43.54859° | 5.476e-05 | candidate / candidate |
| 180° | -0.07301 | 2.52718° | 2.46269° | 46.6052 | unresolved / unresolved |
| 225° | -0.04628 | 0.00557° | 2.57187° | 41.4893 | unresolved / unresolved |
| 270° | +0.00730 | 0.01827° | 0.00291° | 0.38958 | unresolved / unresolved |
| 315° | +0.05703 | 43.54859° | 43.54859° | 5.396e-05 | candidate / candidate |

**Interpretation.** Five releases approach a candidate with approximately 103 drive cycles per mechanical period and a turning angle near 43.55°. The other three leave the large-amplitude regime. Their small motions are sensitive to numerical settings. When motion stays near the field, rapid small reversals can dominate event counts. The computed mean of absolute local extrema then ceases to describe a slow swing. Do not assign new branches from those ratios or interpret the differing small amplitudes as a prediction of the physical apparatus.

## Screening rule

For each run, examine the 200 s ending at 1,000 s and again at 2,000 s. For successive positive-going centre crossings, count elapsed drive cycles from the first crossing. Divide the total by the number of return intervals to estimate the frequency ratio. Subtract the nearest integer multiple of the return index at every crossing to obtain the unwrapped phase differences.

Label a window a **candidate** only if it has at least 60 positive crossings and 120 turns, phase span below 0.05 drive cycles, absolute turning-angle span below 0.1° and maximum relative energy residual below 10⁻⁶ across the whole run. The two windows are taken from one continuous trajectory per setting. The thresholds are exploratory. Tightening solver tolerances tenfold and halving the step caps tests numerical sensitivity.

The five candidate outcomes are a count on this particular grid. They are insufficient to estimate a capture probability or establish stability. A next test would perturb the speed after settling, observe recovery, then repeat with a smooth measured torque profile.

## Reproduce

Run from the root of [the engine revision](https://github.com/Eurobotics-Association/QME-Exploration/tree/9a7cb128d2db505614f03c6c35ccbedb2aae4778). The native environment was Python 3.12.16 with NumPy 2.3.5 and SciPy 1.17.0.

~~~sh
python -m unittest discover -s tests -v
python analysis/phase_grid.py > grid-local.csv
python docs/lab/qme.py --sweep --out first-pass
~~~

First-pass work is the first exit row in each short run’s events.csv. The long study uses the same inputs apart from duration and refinement. Low-amplitude cases can spend much longer in the driven region and take several minutes to resolve. Compare the classifications and ranges before comparing individual digits. All scripts and data are available independently of the web interface.
